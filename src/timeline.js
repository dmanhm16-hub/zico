// Turns the scene list into absolute timing (shared by the renderer and the audio mixer).
const fs = require('fs'); const scenes = require('./scenes');
module.exports = voicePath => {
  const V = JSON.parse(fs.readFileSync(voicePath)), out = []; let T = 0;
  for (const s of scenes) {
    const c = { t: 0, m: {}, L: {}, ev: [], musicEnd: null,
      wait(x) { this.t += x; }, mark(n, at) { this.m[n] = at ?? this.t; }, stopMusic() { this.musicEnd = this.t; },
      sfx(n, o = {}) { this.ev.push({ type: 'sfx', name: n, vol: 1, ...o, at: o.at ?? this.t }); },
      say(id, o = {}) { const v = V[id], a = o.at ?? this.t; if (!v) throw Error('no voice ' + id); const d = Math.min(v.dur, o.len || 1e9); this.L[id] = { t0: a, t1: a + d, who: v.who, text: v.text }; this.ev.push({ type: 'voice', name: id, at: a, len: o.len }); if (!o.hold) this.t = a + d + (o.gap ?? .15); },
      lineEnv(id, t) { const l = this.L[id]; if (!l || t < l.t0 || t >= l.t1) return 0; return V[id].env[Math.floor((t - l.t0) * 30)] || 0; },
      talk(who, t) { for (const k in this.L) if (this.L[k].who === who) { const e = this.lineEnv(k, t); if (e) return e; } return 0; } };
    s.build(c, V); c.d = Math.round(c.t * 30) / 30; out.push({ s, c, t0: T, t1: T + c.d }); T += c.d;
  }
  return { list: out, total: T, V };
};
if (require.main === module) { const tl = module.exports(process.argv[2]); fs.writeFileSync(process.argv[3], JSON.stringify({ total: tl.total, scenes: tl.list.map(x => ({ name: x.s.name, music: x.s.music, t0: x.t0, t1: x.t1, musicEnd: x.c.musicEnd, ev: x.c.ev, m: x.c.m })) })); console.log('total', tl.total.toFixed(1), tl.list.map(x => `${x.s.name}:${x.c.d.toFixed(1)}`).join(' ')); }

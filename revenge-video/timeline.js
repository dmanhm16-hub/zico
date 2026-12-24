// Ghép thời gian các cảnh theo độ dài giọng đọc; xuất sự kiện âm thanh + phụ đề
const fs = require('fs'), path = require('path');
const PROJ = path.resolve(process.env.PROJ || __dirname); // PROJ: thư mục chứa script.json, voices.json, scenes.js của từng video
const J = require(path.join(PROJ, 'script.json')); const FPS = 24;
module.exports = function (lang, WORK) {
  const S = require(path.join(PROJ, fs.existsSync(path.join(PROJ, 'scenes.js')) ? 'scenes.js' : 'scenes2.js')); const A = JSON.parse(fs.readFileSync(path.join(WORK, 'voice', lang + '.json')));
  let t0 = 0; const out = [];
  for (const sc of J.scenes) {
    const d = S[sc.id]; let t = d.pre ?? .3; const T = { s: {}, e: {}, lines: [], tr: (en, vi) => lang === 'vi' ? vi : en, now: 0 };
    sc.lines.forEach((l, i) => { const a = A[sc.id + '.' + l.id]; if (i) t += l.gap ?? .24; T.s[l.id] = t; T.e[l.id] = t + a.dur; T.lines.push({ ...l, key: sc.id + '.' + l.id, s: t, e: t + a.dur, env: a.env, txt: l[lang] }); t += a.dur; });
    T.dur = Math.ceil((t + (d.post ?? .5)) * FPS) / FPS; T.at = (id, k) => T.s[id] + (T.e[id] - T.s[id]) * k;
    T.m = (who) => { for (const l of T.lines) if (l.who === who && T.now >= l.s && T.now < l.e) return l.env[Math.floor((T.now - l.s) * 24)] || 0; return 0; };
    T.t0 = t0; T.all = out; out.push({ id: sc.id, t0, T, d, mus: sc.mus }); t0 += T.dur;
  }
  for (const o of out) o.T.total = t0;
  return { colors: J.colors, scenes: out, dur: t0, frames: Math.round(t0 * FPS), FPS };
};
const chunk = module.exports.chunk = (l) => { // chia phụ đề thành cụm ngắn
  const parts = l.txt.replace(/B\.C\./g, 'B\u2024C\u2024 ').match(/[^,.!?]+[,.!?]*["”]?\s*/g) || [l.txt], r = []; let c = '';
  for (const p of parts) { if (c && (c + p).trim().length > 52) { r.push(c.trim()); c = p; } else c += p; if (/[.!?]\s*$/.test(c) && c.trim().length > 14) { r.push(c.trim()); c = ''; } }
  if (c.trim()) { if (r.length && c.trim().length < 8) r[r.length - 1] += ' ' + c.trim(); else r.push(c.trim()); }
  const tot = r.reduce((a, b) => a + b.length + 4, 0); let t = l.s; return r.map((x) => { const d = (l.e - l.s) * (x.length + 4) / tot; const o = { s: t, e: t + d, x: x.replace(/\u2024/g, '.').replace(/ +/g, ' ') }; t += d; return o; });
};
if (require.main === module) {
  const [, , lang, WORK] = process.argv; const TL = module.exports(lang, WORK); const ev = { dur: TL.dur, voice: [], sfx: [], scenes: [], cues: [] }; let n = 0, srt = '';
  const f = (t) => { const m = Math.round(t * 1000), p = (a, k = 2) => String(a).padStart(k, '0'); return `${p(Math.floor(m / 3600000))}:${p(Math.floor(m / 60000) % 60)}:${p(Math.floor(m / 1000) % 60)},${p(m % 1000, 3)}`; };
  for (const { id, t0, T, d, mus } of TL.scenes) { ev.scenes.push([id, t0, T.dur, mus || null]); if (d.cue) { const bad = [...d.cue(T), ...(d.sfx ? d.sfx(T) : [])].filter((q) => !Number.isFinite(q[0])); if (bad.length) throw Error(id + ': mốc thời gian hỏng ' + JSON.stringify(bad)); const c = d.cue(T).map(([t, n, k]) => [t0 + Math.max(0, t), n, k || 1]).sort((a, b) => a[0] - b[0]); ev.cues.push(...c); } for (const l of T.lines) { ev.voice.push([t0 + l.s, l.key]); for (const c of chunk(l)) srt += `${++n}\n${f(t0 + c.s)} --> ${f(t0 + c.e)}\n${c.x}\n\n`; } for (const [t, name, v] of (d.sfx ? d.sfx(T) : [])) ev.sfx.push([t0 + Math.max(0, t), name, v ?? .8]); }
  fs.writeFileSync(path.join(WORK, lang + '.events.json'), JSON.stringify(ev)); fs.writeFileSync(path.join(WORK, lang + '.srt'), srt); console.log(lang, 'dài', TL.dur.toFixed(1), 'giây,', TL.frames, 'khung hình');
}

// node render.js frames <a> <b> <out.mp4>  |  node render.js still <out.png|jpg> <time> [scale]  |  node render.js sheet <out.jpg> t1,t2,...
const fsy = require('fs'), path = require('path'), { spawn } = require('child_process');
const L = require('./lib'), SH = require(process.env.EP ? path.join(process.env.EP, 'shots.js') : './shots'); const { W, H, WORK, createCanvas, clamp, seg, finish, text } = L;
const TL = JSON.parse(fsy.readFileSync(path.join(WORK, 'timeline.json'))), FPS = TL.fps, N = Math.round(TL.total * FPS);
// shots that dissolve in from the previous one (sec); everything else is a hard cut
const XF = SH.XF || { tree: 1, title: .8, office_wide: 1, past_door: .8, drop_letter: .8, office_rule: .5, town_walk: 1, tome: .5, mike: .5, windows: .8, last_letter: .8, office_back: .7, run_hill: .5, haru_wait: .8, fb_storm: 1.2, fb_leaf: .6, fb_bridge: .8, haru_after: 1.2, forest: .8, fading: .5, bridge_wind: .7, memory: .4, reveal: .9, letter_open: .7, rainbow: .7, epi_office: 1.2, epi_walk: 1, epi_window: 1.2, closing: 1.2, credits: 1.4 };
const cv = createCanvas(W, H), cx = cv.getContext('2d'), cv2 = createCanvas(W, H), cx2 = cv2.getContext('2d');
const env = (sh, t) => ({ L: sh.lines, m: who => { for (const l of sh.lines) if (l.who === who && t >= l.a && t < l.b) return l.env[Math.floor((t - l.a) * FPS)] || 0; return 0; } });
const draw = (ctx, i, t) => { const sh = TL.shots[i]; ctx.save(); ctx.globalAlpha = 1; SH[sh.id](ctx, t, sh.d, env(sh, t)); ctx.restore(); };
const COL = { N: '#2c3557', PO: '#7a3f22', KY: '#2f5f2c', HA: '#a22f3a', GE: '#27456f', TO: '#6a4386', MI: '#8a5316', YU: '#1f6147', SA: '#9c2f2c', ...(SH.COL || {}) };
function wrap(ctx, s, max) { if (ctx.measureText(s).width <= max) return [s]; let best = null; for (let i = 1; i < s.length; i++) if ('、。！？　 '.includes(s[i - 1]) && !'、。！？'.includes(s[i])) { const d = Math.abs(ctx.measureText(s.slice(0, i)).width - ctx.measureText(s.slice(i)).width); if (!best || d < best[0]) best = [d, i]; } const i = best ? best[1] : Math.ceil(s.length / 2); return [s.slice(0, i).trim(), s.slice(i).trim()]; }
function subs(ctx, sh, t) { for (const l of sh.lines) { const a = clamp((t - l.a + .08) / .12) * clamp((l.b + .3 - t) / .15); if (a <= 0) continue; ctx.font = '54px ZenB'; const R = wrap(ctx, l.ja, 1500); R.forEach((r, i) => text(ctx, r, W / 2, 1010 - (R.length - 1 - i) * 72, 54, 'ZenB', '#fffdf5', { stroke: COL[l.who], sw: 15, a })); return; } }
function frame(n) {
  const T = n / FPS; let i = TL.shots.findIndex(s => T < s.t0 + s.d - 1e-6); if (i < 0) i = TL.shots.length - 1; const sh = TL.shots[i], t = T - sh.t0, xf = i ? XF[sh.id] || 0 : 0;
  cx.setTransform(1, 0, 0, 1, 0, 0); draw(cx, i, t);
  if (t < xf) { const p = TL.shots[i - 1]; draw(cx2, i - 1, p.d + t); cx.save(); cx.globalAlpha = 1 - seg(t, 0, xf); cx.drawImage(cv2, 0, 0); cx.restore(); }
  finish(cx); if (T < 1.5) L.tint(cx, '#0b1030', 1 - seg(T, 0, 1.5)); if (!process.env.NOSUB) subs(cx, sh, t); return cv;
}
module.exports = { frame, TL, FPS, N, cx, cv };
if (require.main === module) (async () => {
  const [, , mode, a, b, c] = process.argv;
  if (mode === 'frames') {
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', FPS, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-threads', '1', c], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let n = +a; n < Math.min(+b, N); n++) { const f = frame(n), buf = Buffer.from(f.data()); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise((r, j) => ff.on('close', q => q ? j(new Error('ffmpeg ' + q)) : r()));
  } else if (mode === 'still') { frame(Math.round(+b * FPS)); fsy.writeFileSync(a, cv.toBuffer(a.endsWith('png') ? 'image/png' : 'image/jpeg', 92)); }
  else { const T = b.split(',').map(q => q.includes(':') ? (([id, k]) => { const s = TL.shots.find(z => z.id === id); return s.t0 + s.d * +k; })(q.split(':')) : +q), cols = 3, w = 640, h = 360, o = createCanvas(cols * w, Math.ceil(T.length / cols) * h), g = o.getContext('2d'); T.forEach((q, i) => { try { frame(Math.round(q * FPS)); } catch (e) { console.error(q, e.stack.split('\n').slice(0, 3).join('|')); } g.drawImage(cv, (i % cols) * w, Math.floor(i / cols) * h, w, h); }); fsy.writeFileSync(a, o.toBuffer('image/jpeg', 88)); }
})();

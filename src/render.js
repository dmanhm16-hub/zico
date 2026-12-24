// node render.js <voices.json> clip <scene> <out.mp4>   |   node render.js <voices.json> sheet <out.jpg> <cols> scene:mark+offset ...
const path = require('path'), { spawn } = require('child_process'), fs = require('fs');
const { createCanvas, GlobalFonts } = require('@napi-rs/canvas');
GlobalFonts.registerFromPath(path.join(__dirname, '../assets/fonts/LuckiestGuy.ttf'), 'Luckiest Guy');
const I = require('./ink'), C = require('./cast'), { W, H, clamp, E } = I;
const CAST = JSON.parse(fs.readFileSync(path.join(__dirname, 'script.json'))).cast;
const tl = require('./timeline')(process.argv[2]), FPS = 30, cv = createCanvas(W, H), ctx = cv.getContext('2d');
function words(ws, active, col, y, k) { // two-line karaoke captions
  ws = ws.map(w => w.toUpperCase()); const size = 68; ctx.font = `${size}px "Luckiest Guy"`; const sp = 28, rows = [[]], tot = ws.reduce((a, s) => a + ctx.measureText(s).width + sp, 0), max = tot > 1720 ? tot / 2 + 90 : 1720; let w = 0; // balance two-row captions
  ws.forEach((s, i) => { const l = ctx.measureText(s).width; if (w + l > max && rows[rows.length - 1].length) { rows.push([]); w = 0; } rows[rows.length - 1].push([s, l, i]); w += l + sp; });
  ctx.save(); ctx.translate(W / 2, y - (rows.length - 1) * 80); ctx.scale(k, k);
  rows.forEach((r, j) => { let x = -(r.reduce((a, b) => a + b[1] + sp, -sp)) / 2; for (const [s, l, i] of r) { I.text(s, x + l / 2, j * 80, i === active ? size * 1.08 : size, { fill: i <= active ? col : '#fff', stroke: I.BLACK, lw: 20 }); x += l + sp; } });
  ctx.restore();
}
function caption(c, t) {
  const Y = 1014;
  if (c.L.sing_bob && t >= c.L.sing_bob.t0 && t < c.L.sing_bob.t1 && !(c.L.c1 && t > c.L.c1.t0)) { const s = t - c.L.sing_bob.t0, W2 = tl.V._song.words, ph = [[0, 6], [6, 12], [12, 18], [18, 22]].find(([a, b]) => s < W2[b - 1][2]); if (ph) return words(W2.slice(...ph).map(w => w[0]), W2.slice(...ph).findIndex(w => s < w[2]), '#ffd23f', Y, 1); }
  let best = null; for (const k in c.L) { const l = c.L[k]; if (l.text && t >= l.t0 && t < l.t1 + .12 && (!best || l.t0 > best.t0)) best = l; } if (!best) return;
  const ws = best.text.split(' '), tot = ws.reduce((a, w) => a + w.length + 2, 0), p = clamp((t - best.t0) / (best.t1 - best.t0)); let a = 0, i = 0; for (; i < ws.length - 1; i++) { a += ws[i].length + 2; if (p < a / tot) break; }
  words(ws, i, CAST[best.who].color, Y, E.back(clamp((t - best.t0) / .16 * .6 + .4)));
}
function frame(T) {
  const x = tl.list.find(q => T < q.t1 - 1e-6) || tl.list[tl.list.length - 1], t = T - x.t0;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.clearRect(0, 0, W, H); I.begin(ctx, T); C.setTime(T); ctx.translate(W / 2, H / 2); ctx.scale(.95, .95); ctx.translate(-540, -898); // stage -> 16:9 frame
  x.s.draw(t, x.c, tl.V);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; caption(x.c, t);
}
module.exports = { frame, tl, cv };
(async () => {
  const [mode, ...a] = process.argv.slice(3);
  if (mode === 'sheet') {
    const [out, cols, ...ts] = a, n = +cols, w = 480, h = 270, S = createCanvas(n * w, Math.ceil(ts.length / n) * h), sc = S.getContext('2d');
    ts.forEach((v, i) => { let T = +v; if (v.includes(':')) { const [s, m] = v.split(':'), [mk, off] = m.split('+'), x = tl.list.find(q => q.s.name === s); T = x.t0 + (x.c.m[mk] ?? (x.c.L[mk] ? x.c.L[mk].t0 : +mk)) + (+off || 0); } frame(T); sc.drawImage(cv, i % n * w, (i / n | 0) * h, w, h); sc.fillStyle = '#000'; sc.fillRect(i % n * w, (i / n | 0) * h, 150, 24); sc.fillStyle = '#fff'; sc.font = '18px sans-serif'; sc.fillText(v, i % n * w + 4, (i / n | 0) * h + 18); });
    fs.writeFileSync(out, S.toBuffer('image/jpeg', 85));
  } else if (mode === 'clip') {
    const x = tl.list.find(q => q.s.name === a[0]), f0 = x ? Math.round(x.t0 * FPS) : +a[0], f1 = x ? Math.round(x.t1 * FPS) : +a[1]; // a scene name, or frame numbers
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', FPS, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '26', '-pix_fmt', 'yuv420p', '-threads', '1', a[a.length - 1]], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = f0; f < f1; f++) { frame(f / FPS); if (!ff.stdin.write(cv.data())) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }
})();

// node render.js <lang> <WORK> video <phần i> <tổng phần>  |  node render.js <lang> <WORK> sheet <file.png> <cảnh...>  |  ... frame <giây> <file.png>
const fs = require('fs'), path = require('path'), { spawn } = require('child_process'); const L = require('./lib'); const { W, H, G } = L;
const [, , lang, WORK, mode, ...a] = process.argv; const TL = require('./timeline')(lang, WORK); const { chunk } = require('./timeline');
const COL = { N: '#ffffff', ST: '#7ff0df', PI: '#ffc06e', CA: '#ffe45c', PO: '#ffb3b3', JE: '#ffa3c4', KI: '#b9ceff', GK: '#ffd08a', GO: '#ffc49a', SH: '#ddb8ff', DR: '#c8ec92', OL: '#ff9fae', ...TL.colors };
for (const s of TL.scenes) for (const l of s.T.lines) l.ch = chunk(l);
function captions(c, T, t) {
  for (const l of T.lines) for (const k of l.ch) if (t >= k.s && t < k.e + .05) {
    c.save(); c.font = '58px Mali'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; const words = k.x.split(' '); let rows = [k.x];
    if (c.measureText(k.x).width > 1560) { let best = 1, bd = 1e9; for (let i = 1; i < words.length; i++) { const d = Math.abs(c.measureText(words.slice(0, i).join(' ')).width - c.measureText(words.slice(i).join(' ')).width); if (d < bd) { bd = d; best = i; } } rows = [words.slice(0, best).join(' '), words.slice(best).join(' ')]; }
    const p = L.clamp((t - k.s) / .12), z = .86 + .14 * L.out(p); c.translate(W / 2, 1008 - (rows.length - 1) * 34); c.scale(z, z);
    rows.forEach((r, i) => { c.strokeStyle = '#1b1a1f'; c.lineWidth = 17; c.strokeText(r, 0, i * 68); c.fillStyle = COL[l.who]; c.fillText(r, 0, i * 68); }); c.restore(); return;
  }
}
function draw(c, tg) {
  let s = TL.scenes[0]; for (const q of TL.scenes) if (tg >= q.t0 - 1e-6) s = q; const t = tg - s.t0; s.T.now = t;
  c.setTransform(c.canvas.width / W, 0, 0, c.canvas.height / H, 0, 0); c.clearRect(0, 0, W, H); L.begin(c, t); c.save(); s.d.draw(t, s.T); c.restore(); captions(c, s.T, t);
  const f = TL.dur - tg; if (f < .5) { c.fillStyle = `rgba(0,0,0,${1 - f / .5})`; c.fillRect(0, 0, W, H); }
}
module.exports = { draw, TL };
if (mode === 'video') {
  const [i, n] = a.map(Number), f0 = Math.floor(TL.frames * i / n), f1 = Math.floor(TL.frames * (i + 1) / n), cv = L.createCanvas(W, H), c = cv.getContext('2d');
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', '24', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-threads', '1', '-pix_fmt', 'yuv420p', '-g', '48', path.join(WORK, `${lang}.part${i}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
  (async () => { for (let k = f0; k < f1; k++) { draw(c, k / 24); if (!ff.stdin.write(Buffer.from(cv.data()))) await new Promise((r) => ff.stdin.once('drain', r)); if ((k - f0) % 400 === 0) console.log(i, k - f0, '/', f1 - f0); } ff.stdin.end(); ff.on('close', (x) => console.log('phần', i, 'xong', x)); })();
} else if (mode === 'sheet') { // bảng xem thử: 6 khung mỗi cảnh
  const [file, ...ids] = a, cw = 480, ch = 270, n = 5, S = TL.scenes.filter((s) => ids.includes(s.id)), sh = L.createCanvas(cw * n, ch * S.length), sc = sh.getContext('2d'), cv = L.createCanvas(960, 540), c = cv.getContext('2d');
  S.forEach((s, r) => { for (let i = 0; i < n; i++) { const t = s.T.dur * [.12, .34, .55, .76, .95][i]; draw(c, s.t0 + t); sc.drawImage(cv, i * cw, r * ch, cw, ch); sc.fillStyle = '#000'; sc.fillRect(i * cw, r * ch, 92, 20); sc.fillStyle = '#fff'; sc.font = '15px sans-serif'; sc.fillText(`${s.id} ${t.toFixed(1)}`, i * cw + 4, r * ch + 15); } }); fs.writeFileSync(file, sh.toBuffer('image/png'));
} else if (mode === 'frame') { const cv = L.createCanvas(W, H); const [id, dt] = a[0].split(':'); const s = TL.scenes.find((x) => x.id === id); draw(cv.getContext('2d'), s.t0 + (+dt)); fs.writeFileSync(a[1], cv.toBuffer('image/png')); }

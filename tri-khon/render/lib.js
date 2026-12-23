// Công cụ vẽ chung: nét mực, mảng màu phẳng, giấy điệp — theo tinh thần tranh Đông Hồ.
const { createCanvas, GlobalFonts } = require('@napi-rs/canvas');
const path = require('path');
const W = 1080, H = 1920;
const F = path.join(__dirname, '..', 'fonts');
GlobalFonts.registerFromPath(path.join(F, 'DelaGothicOne.ttf'), 'Dela');
GlobalFonts.registerFromPath(path.join(F, 'BeVietnamPro-ExtraBold.ttf'), 'BVX');
GlobalFonts.registerFromPath(path.join(F, 'BeVietnamPro-Bold.ttf'), 'BVB');

const K = {
  ink: '#2a1a16', paper: '#f5e6c4', cream: '#fcefd0', red: '#c93f2a', redD: '#9c2b1e', yellow: '#efb02f', gold: '#f0a42a',
  goldD: '#d9861c', teal: '#2d7264', tealD: '#1d4a45', green: '#7f9b3f', greenD: '#55762f', greenL: '#a9b957', indigo: '#2f4a68',
  brown: '#8a4c2b', brownD: '#5f321f', soil: '#c08a4c', soilD: '#9b6a37', skin: '#edb680', slate: '#5b5a66', slateD: '#44434e', slateL: '#8d8a92',
  white: '#fffaf0', mouth: '#7c1f1c', tongue: '#e2705a',
};
const TAU = Math.PI * 2, { sin, cos, abs, min, max, PI } = Math;
const clamp = (x, a = 0, b = 1) => min(b, max(a, x));
const seg = (t, a, b) => clamp((t - a) / (b - a));
const lerp = (a, b, u) => a + (b - a) * u;
const eio = u => u < .5 ? 4 * u * u * u : 1 - (-2 * u + 2) ** 3 / 2;
const eo = u => 1 - (1 - u) ** 3;
const ei = u => u * u * u;
const back = u => u <= 0 ? 0 : 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2;
const elastic = u => u <= 0 ? 0 : u >= 1 ? 1 : 2 ** (-9 * u) * sin((u * 9 - .75) * TAU / 3) + 1;
const rnd = s => { const x = sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

function at(c, x, y, o, fn) {
  if (typeof o === 'function') { fn = o; o = {}; }
  c.save(); c.translate(x, y); if (o.r) c.rotate(o.r);
  const s = o.s ?? 1; c.scale(s * (o.sx ?? 1) * (o.flip ? -1 : 1), s * (o.sy ?? 1));
  if (o.a != null) c.globalAlpha *= o.a;
  fn(c); c.restore();
}
// mảng màu + nét mực
function P(c, fill, lw, fn) {
  c.beginPath(); fn(c);
  if (fill) { c.fillStyle = fill; c.fill(); }
  if (lw) { c.strokeStyle = K.ink; c.lineWidth = lw; c.stroke(); }
}
function blob(c, p, k = 1 / 6) {
  const n = p.length; c.moveTo(p[0][0], p[0][1]);
  for (let i = 0; i < n; i++) {
    const a = p[(i - 1 + n) % n], b = p[i], d = p[(i + 1) % n], e = p[(i + 2) % n];
    c.bezierCurveTo(b[0] + (d[0] - a[0]) * k, b[1] + (d[1] - a[1]) * k, d[0] - (e[0] - b[0]) * k, d[1] - (e[1] - b[1]) * k, d[0], d[1]);
  }
  c.closePath();
}
const sym = p => [...p, ...p.slice().reverse().filter(q => abs(q[0]) > .01).map(q => [-q[0], q[1]])];
function curve(c, p) {
  c.moveTo(p[0][0], p[0][1]);
  for (let i = 0; i < p.length - 1; i++) {
    const a = p[max(0, i - 1)], b = p[i], d = p[i + 1], e = p[min(p.length - 1, i + 2)];
    c.bezierCurveTo(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6, d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, d[0], d[1]);
  }
}
const line = (c, p, w = 7, col = K.ink) => { c.beginPath(); curve(c, p); c.strokeStyle = col; c.lineWidth = w; c.stroke(); };
function limb(c, p, w, col, lw = 7) { line(c, p, w + lw * 2, K.ink); line(c, p, w, col); }
const ell = (x, y, rx, ry = rx, r = 0) => c => c.ellipse(x, y, rx, ry, r, 0, TAU);
function ik(a, b, l1, l2, dir = 1) {
  let dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy) || 1; const m = l1 + l2 - 1;
  if (d > m) { b = [a[0] + dx / d * m, a[1] + dy / d * m]; dx = b[0] - a[0]; dy = b[1] - a[1]; d = m; }
  const q = (l1 * l1 - l2 * l2 + d * d) / (2 * d), h = Math.sqrt(max(0, l1 * l1 - q * q)) * dir;
  return [a, [a[0] + dx / d * q - dy / d * h, a[1] + dy / d * q + dx / d * h], b];
}
function wedge(c, x0, y0, x1, y1, w, bend = 0) { // vằn: gốc to, ngọn nhọn
  const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, mx = (x0 + x1) / 2 + nx * bend, my = (y0 + y1) / 2 + ny * bend;
  c.moveTo(x0 + nx * w / 2, y0 + ny * w / 2); c.quadraticCurveTo(mx + nx * w * .42, my + ny * w * .42, x1, y1);
  c.quadraticCurveTo(mx - nx * w * .42, my - ny * w * .42, x0 - nx * w / 2, y0 - ny * w / 2); c.closePath();
}
function text(c, s, x, y, size, o = {}) {
  c.font = `${size}px ${o.font || 'Dela'}`; c.textAlign = o.align || 'center'; c.textBaseline = 'alphabetic';
  if (o.maxW) { const w = c.measureText(s).width; if (w > o.maxW) { size *= o.maxW / w; c.font = `${size}px ${o.font || 'Dela'}`; } }
  if (o.stroke !== 0) { c.strokeStyle = o.sc || K.ink; c.lineWidth = o.stroke || size * .22; c.lineJoin = 'round'; c.strokeText(s, x, y); }
  c.fillStyle = o.fill || K.white; c.fillText(s, x, y);
}
let grain;
function paper(c) { // giấy điệp: thớ giấy, ánh điệp, mực in lốm đốm
  if (!grain) {
    grain = createCanvas(W, H); const g = grain.getContext('2d'); const im = g.createImageData(W, H);
    for (let i = 0; i < W * H; i++) { const v = 255 - rnd(i * .7131) ** 3 * 26; im.data[i * 4] = v; im.data[i * 4 + 1] = v - 2; im.data[i * 4 + 2] = v - 7; im.data[i * 4 + 3] = 255; }
    g.putImageData(im, 0, 0);
    for (let i = 0; i < 900; i++) {
      const x = rnd(i) * W, y = rnd(i + .5) * H, a = rnd(i + .2) * TAU, l = 14 + rnd(i + .8) * 46;
      g.strokeStyle = i % 3 ? 'rgba(150,105,55,.13)' : 'rgba(255,255,255,.5)'; g.lineWidth = 1 + rnd(i + .3) * 1.4;
      g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + cos(a) * l * .5 + 6, y + sin(a) * l * .5 - 6, x + cos(a) * l, y + sin(a) * l); g.stroke();
    }
  }
  c.save(); c.globalCompositeOperation = 'multiply'; c.drawImage(grain, 0, 0); c.restore();
}
module.exports = { createCanvas, W, H, K, TAU, sin, cos, abs, min, max, PI, clamp, seg, lerp, eio, eo, ei, back, elastic, rnd, at, P, blob, sym, curve, line, limb, ell, ik, wedge, text, paper };

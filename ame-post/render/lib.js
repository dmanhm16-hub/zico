// Drawing helpers. Everything is a pure function of time so frames can be rendered in any order.
const path = require('path');
const WORK = process.env.WORK || path.join(__dirname, '..', 'work');
const { createCanvas, GlobalFonts } = require(require.resolve('@napi-rs/canvas', { paths: [__dirname, WORK] }));
for (const [f, n] of [['Kiwi', 'Kiwi'], ['Klee', 'Klee'], ['Yusei', 'Yusei'], ['Zen700', 'Zen'], ['Zen900', 'ZenB'], ['Zen900', 'Maru'], ['Kiwi', 'KiwiB']])
  GlobalFonts.registerFromPath(path.join(WORK, 'fonts', f + '.ttf'), n);
const W = 1920, H = 1080, TAU = Math.PI * 2;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const ease = k => { k = clamp(k); return k * k * (3 - 2 * k); };
const seg = (t, a, b) => ease((t - a) / (b - a));
const back = k => { k = clamp(k) - 1; return k * k * (2.7 * k + 1.7) + 1; };
const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const noise = (t, s = 0) => { const i = Math.floor(t), f = ease(t - i); return lerp(hash(i + s * 57), hash(i + 1 + s * 57), f) * 2 - 1; };
const store = new Map();
const cache = (key, w, h, fn) => {
  if (!store.has(key)) { const c = createCanvas(w, h); fn(c.getContext('2d'), c); store.set(key, c); }
  return store.get(key);
};
const lin = (ctx, y0, y1, stops, x0 = 0, x1 = 0) => {
  const g = ctx.createLinearGradient(x0, y0, x1, y1); stops.forEach((c, i) => g.addColorStop(Array.isArray(c) ? c[0] : i / (stops.length - 1), Array.isArray(c) ? c[1] : c)); return g;
};
const el = (ctx, x, y, rx, ry = rx, rot = 0) => { ctx.beginPath(); ctx.ellipse(x, y, Math.max(0, rx), Math.max(0, ry), rot, 0, TAU); };
const rr = (ctx, x, y, w, h, r) => { ctx.beginPath(); ctx.roundRect(x, y, w, h, r); };
const poly = (ctx, pts) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath(); };
const fs = (ctx, f, s, w = 3) => { if (f) { ctx.fillStyle = f; ctx.fill(); } if (s) { ctx.strokeStyle = s; ctx.lineWidth = w; ctx.lineJoin = 'round'; ctx.stroke(); } };
const line = (ctx, pts, c, w) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.strokeStyle = c; ctx.lineWidth = w; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke(); };
const glowSprite = c => cache('glow' + c, 256, 256, g => {
  const r = g.createRadialGradient(128, 128, 0, 128, 128, 128);
  r.addColorStop(0, `rgba(${c},1)`); r.addColorStop(.25, `rgba(${c},.5)`); r.addColorStop(.55, `rgba(${c},.14)`); r.addColorStop(1, `rgba(${c},0)`);
  g.fillStyle = r; g.fillRect(0, 0, 256, 256);
});
const glow = (ctx, x, y, r, a = 1, c = '255,205,120') => {
  if (a <= 0.004) return; ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha *= clamp(a); ctx.drawImage(glowSprite(c), x - r, y - r, r * 2, r * 2); ctx.restore();
};
const tint = (ctx, c, a, mode = 'source-over') => { if (a <= 0) return; ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = a; ctx.globalCompositeOperation = mode; ctx.fillStyle = c; ctx.fillRect(0, 0, ctx.canvas.width, ctx.canvas.height); ctx.restore(); };
// run fn inside a camera looking at (cx,cy)
const cam = (ctx, cx, cy, z, fn, rot = 0) => { ctx.save(); ctx.translate(W / 2, H / 2); ctx.rotate(rot); ctx.scale(z, z); ctx.translate(-cx, -cy); fn(); ctx.restore(); };
// soft cloud sprite
const cloud = (seed, col) => cache(`cl${seed}${col}`, 900, 420, g => {
  g.filter = 'blur(16px)'; g.fillStyle = col;
  for (let i = 0; i < 16; i++) { const k = i / 15; el(g, 180 + k * 540, 270 - Math.sin(k * Math.PI) * 90 * hash(seed + i) - 10, 60 + 60 * Math.sin(k * Math.PI) * hash(seed * 3 + i), 40 + 50 * Math.sin(k * Math.PI) * hash(seed * 5 + i)); g.fill(); }
});
const clouds = (ctx, t, y, col, n = 6, sp = 8, a = 1, sc = 1.3, spread = 160) => {
  ctx.save(); ctx.globalAlpha *= a;
  for (let i = 0; i < n; i++) { const w = 900 * sc, span = W + w * 1.4; const x = ((hash(i + 9) * span + t * sp * (0.6 + hash(i))) % span) - w; ctx.drawImage(cloud(i % 4, col), x, y + (hash(i * 7) - .5) * spread, w, 420 * sc); }
  ctx.restore();
};
// layered rain in screen space
const rain = (ctx, t, amt = 1, { slant = .12, a = .5, col = '215,232,255', len = 1, speed = 1 } = {}) => {
  if (amt <= 0) return; ctx.save(); ctx.lineCap = 'round';
  [[150, 900, 26, 1.3, .35], [110, 1350, 46, 2, .55], [46, 2100, 90, 3.2, .7]].forEach(([n, v, l, w, al], L) => {
    ctx.beginPath(); const m = Math.floor(n * amt); v *= speed; l *= len;
    for (let i = 0; i < m; i++) {
      const s = i * 3.7 + L * 999, span = H + 300, k = hash(s) * span + t * v * (0.85 + .3 * hash(s + 1)), cyc = Math.floor(k / span), y = k % span - 150;
      const x = hash(s + cyc * 13.1) * (W + 600 * Math.abs(slant) + 200) - 100 - (slant > 0 ? 0 : 600 * -slant) - y * slant + (slant > 0 ? 300 * slant : 0);
      ctx.moveTo(x, y); ctx.lineTo(x + slant * l, y - l);
    }
    ctx.strokeStyle = `rgba(${col},${al * a})`; ctx.lineWidth = w; ctx.stroke();
  }); ctx.restore();
};
// drifting snow, three depths; pure function of t like the rain
const snow = (ctx, t, amt = 1, { wind = 18, a = .95, size = 1 } = {}) => {
  if (amt <= 0) return; ctx.save(); ctx.fillStyle = '#fff';
  [[120, 60, 2.4, .5], [80, 95, 4.2, .75], [34, 150, 8, .9]].forEach(([n, v, r, al], L) => { for (let i = 0; i < Math.floor(n * amt); i++) { const s = i * 3.7 + L * 777, k = hash(s) * 1200 + t * v * (.8 + .4 * hash(s + 1)), cyc = Math.floor(k / 1200), y = k % 1200 - 60, x = (((hash(s * 1.9 + 91.3 + cyc * 7.7) * 2200 + t * wind * (L + 1) * .6 + Math.sin(t * (.6 + hash(s)) + s) * 34) % 2200) + 2200) % 2200 - 140; ctx.globalAlpha = al * a * (.6 + .4 * hash(s + 5)); ctx.beginPath(); ctx.arc(x, y, r * size * (.6 + .7 * hash(s + 3)), 0, TAU); ctx.fill(); } }); ctx.restore();
};
const bulbs = (ctx, pts, t, sag = 30, n = 9, r = 7) => { // string of fairy lights through pts
  const C = ['255,110,100', '255,214,110', '120,225,150', '130,190,255', '255,160,215']; let q = 0; ctx.save(); for (let i = 0; i < pts.length - 1; i++) { const [a, b] = [pts[i], pts[i + 1]]; ctx.beginPath(); for (let k = 0; k <= 12; k++) { const u = k / 12; ctx.lineTo(lerp(a[0], b[0], u), lerp(a[1], b[1], u) + Math.sin(u * Math.PI) * sag); } ctx.strokeStyle = '#26402f'; ctx.lineWidth = r * .45; ctx.stroke(); for (let k = 0; k < n; k++) { const u = (k + .5) / n, x = lerp(a[0], b[0], u), y = lerp(a[1], b[1], u) + Math.sin(u * Math.PI) * sag + r * .8, c = C[q++ % 5], on = .65 + .35 * Math.sin(t * 2.4 + q * 1.9); ctx.fillStyle = `rgb(${c})`; el(ctx, x, y, r * .8, r); ctx.fill(); glow(ctx, x, y, r * 6, .6 * on, c); } } ctx.restore();
};
const splashes = (ctx, t, n, x0, y0, w, h, a = .5, sc = 1) => {
  ctx.save(); for (let i = 0; i < n; i++) {
    const p = t * 1.9 + hash(i * 5.3) * 9, c = Math.floor(p), k = p - c, x = x0 + hash(i * 1.7 + c * 9.1) * w, y = y0 + hash(i * 2.9 + c * 4.3) * h;
    ctx.globalAlpha = (1 - k) * a; el(ctx, x, y, (4 + 26 * k) * sc, (1.5 + 8 * k) * sc); fs(ctx, null, '#dcecff', 2);
    if (k < .5) { ctx.fillStyle = '#eaf4ff'; el(ctx, x - 9 * k * 2 * sc, y - Math.sin(k * TAU) * 20 * sc, 2.4 * sc); ctx.fill(); el(ctx, x + 11 * k * 2 * sc, y - Math.sin(k * TAU) * 15 * sc, 2 * sc); ctx.fill(); }
  } ctx.restore();
};
const motes = (ctx, t, n, x, y, w, h, c = '255,225,150', a = .8, r = 14, rise = 30) => {
  for (let i = 0; i < n; i++) { const p = (t * .12 * (0.6 + hash(i)) + hash(i * 3)) % 1; glow(ctx, x + hash(i * 11) * w + Math.sin(t * .8 + i) * 24, y + hash(i * 7) * h - p * rise * 8, r * (0.5 + hash(i * 13)), a * Math.sin(p * Math.PI) * (.6 + .4 * Math.sin(t * 3 + i)), c); }
};
const paper = () => cache('paper', W, H, g => {
  const im = g.createImageData(W, H); for (let i = 0; i < W * H; i++) { const v = 128 + (Math.random() - .5) * 46; im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 255; }
  const c = createCanvas(W, H); c.getContext('2d').putImageData(im, 0, 0); g.filter = 'blur(.8px)'; g.drawImage(c, 0, 0);
});
const vignette = () => cache('vig', W, H, g => { const r = g.createRadialGradient(W / 2, H * .47, H * .5, W / 2, H / 2, W * .64); r.addColorStop(0, 'rgba(10,12,35,0)'); r.addColorStop(1, 'rgba(10,12,35,.5)'); g.fillStyle = r; g.fillRect(0, 0, W, H); });
const finish = ctx => { ctx.save(); ctx.globalCompositeOperation = 'soft-light'; ctx.globalAlpha = .3; ctx.drawImage(paper(), 0, 0); ctx.restore(); ctx.drawImage(vignette(), 0, 0); };
const text = (ctx, s, x, y, size, font, fill, { stroke, sw = 8, align = 'center', a = 1 } = {}) => {
  ctx.save(); ctx.globalAlpha *= a; ctx.font = `${size}px ${font}`; ctx.textAlign = align; ctx.textBaseline = 'middle';
  if (stroke) { ctx.strokeStyle = stroke; ctx.lineWidth = sw; ctx.lineJoin = 'round'; ctx.strokeText(s, x, y); } ctx.fillStyle = fill; ctx.fillText(s, x, y); ctx.restore();
};
module.exports = { W, H, TAU, WORK, createCanvas, clamp, lerp, ease, seg, back, hash, noise, cache, lin, el, rr, poly, fs, line, glow, tint, cam, clouds, rain, snow, bulbs, splashes, motes, finish, text };

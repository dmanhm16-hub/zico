// Hand-drawn "boiling line" primitives on top of a canvas 2D context.
const W = 1920, H = 1080, BLACK = '#1b1b22';
let ctx = null, boil = 0, sid = 0, OUT = false;
const begin = (c, t) => { ctx = c; boil = Math.floor(t * 8) % 5; sid = 0; OUT = false; };
const g = () => ctx;
const hash = (a, b = 0, c = 0) => { let x = Math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return x - Math.floor(x); };
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, k) => Array.isArray(a) ? a.map((v, i) => v + (b[i] - v) * k) : a + (b - a) * k;
const E = {
  lin: k => k, io: k => k * k * (3 - 2 * k), in: k => k * k, out: k => 1 - (1 - k) ** 2,
  back: k => 1 + 2.70158 * (k - 1) ** 3 + 1.70158 * (k - 1) ** 2,
  elastic: k => k <= 0 ? 0 : k >= 1 ? 1 : 2 ** (-9 * k) * Math.sin((k * 9 - .75) * 2.094) + 1,
  bounce: k => { const n = 7.5625, d = 2.75; if (k < 1 / d) return n * k * k; if (k < 2 / d) return n * (k -= 1.5 / d) * k + .75; if (k < 2.5 / d) return n * (k -= 2.25 / d) * k + .9375; return n * (k -= 2.625 / d) * k + .984375; },
};
const seg = (t, a, b, e = 'io') => E[e](clamp((t - a) / (b - a)));
// keyframes: [[time, value, ease-into], ...]
const kf = (t, ks) => {
  if (t <= ks[0][0]) return ks[0][1];
  for (let i = 1; i < ks.length; i++) if (t < ks[i][0]) return lerp(ks[i - 1][1], ks[i][1], seg(t, ks[i - 1][0], ks[i][0], ks[i][2] || 'io'));
  return ks[ks.length - 1][1];
};
// --- geometry -> point lists
const L = (x1, y1, x2, y2) => { const n = Math.max(2, Math.ceil(Math.hypot(x2 - x1, y2 - y1) / 26)); return Array.from({ length: n + 1 }, (_, i) => [lerp(x1, x2, i / n), lerp(y1, y2, i / n)]); };
const P = (...p) => { let o = []; for (let i = 0; i < p.length - 1; i++) { const s = L(...p[i], ...p[i + 1]); o.push(...(i ? s.slice(1) : s)); } return o; };
const poly = (...p) => P(...p, p[0]).slice(0, -1);
const O = (x, y, rx, ry = rx, a0 = 0, a1 = Math.PI * 2) => { const n = Math.max(10, Math.ceil(Math.max(rx, ry) * Math.abs(a1 - a0) / 22)), full = Math.abs(a1 - a0) > 6.28; return Array.from({ length: full ? n : n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [x + Math.cos(a) * rx, y + Math.sin(a) * ry]; }); };
const Q = (a, c, b, n = 12) => Array.from({ length: n + 1 }, (_, i) => { const k = i / n, m = 1 - k; return [m * m * a[0] + 2 * m * k * c[0] + k * k * b[0], m * m * a[1] + 2 * m * k * c[1] + k * k * b[1]]; });
const R = (x, y, w, h) => poly([x, y], [x + w, y], [x + w, y + h], [x, y + h]);
// --- the pen. o: {c stroke, lw, fill, closed, amp, sharp}
function ink(pts, o = {}) {
  const s = ++sid, amp = o.amp ?? 2.2, closed = o.closed ?? !!o.fill, lw = o.lw ?? 9;
  const p = pts.map(([x, y], i) => [x + (hash(s, i, boil) - .5) * 2 * amp, y + (hash(s, i, boil + 9) - .5) * 2 * amp]);
  ctx.beginPath();
  if (o.sharp) { p.forEach((q, i) => i ? ctx.lineTo(...q) : ctx.moveTo(...q)); if (closed) ctx.closePath(); }
  else if (closed) {
    const n = p.length, mid = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
    ctx.moveTo(...mid(p[n - 1], p[0])); for (let i = 0; i < n; i++) ctx.quadraticCurveTo(...p[i], ...mid(p[i], p[(i + 1) % n])); ctx.closePath();
  } else {
    ctx.moveTo(...p[0]); for (let i = 1; i < p.length - 1; i++) ctx.quadraticCurveTo(...p[i], (p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2); ctx.lineTo(...p[p.length - 1]);
  }
  ctx.lineCap = ctx.lineJoin = 'round';
  if (OUT) { ctx.strokeStyle = ctx.fillStyle = '#fff'; if (o.fill) ctx.fill(); ctx.lineWidth = Math.max(lw, 2) + 18; ctx.stroke(); return; }
  if (o.fill) { ctx.fillStyle = o.fill; ctx.fill(); }
  if (o.c !== null) { ctx.strokeStyle = o.c || BLACK; ctx.lineWidth = lw; ctx.stroke(); }
}
// draw something twice: first as a fat white silhouette, then for real (sticker look, reads on any background)
const sticker = fn => { if (OUT) return fn(); const s = sid; OUT = true; fn(); OUT = false; sid = s; fn(); };
const at = (x, y, fn, { rot = 0, sx = 1, sy = sx, a = 1 } = {}) => { ctx.save(); ctx.translate(x, y); if (rot) ctx.rotate(rot); ctx.scale(sx || 1e-4, sy || 1e-4); if (a !== 1) ctx.globalAlpha *= clamp(a); fn(); ctx.restore(); };
function text(s, x, y, size, o = {}) {
  if (OUT) return;
  ctx.font = `${size}px "${o.font || 'Luckiest Guy'}"`; ctx.textAlign = o.align || 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  if (o.stroke) { ctx.strokeStyle = o.stroke; ctx.lineWidth = o.lw ?? size * .22; ctx.strokeText(s, x, y); }
  ctx.fillStyle = o.fill || BLACK; ctx.fillText(s, x, y);
}
const fillRect = (c, x = -1200, y = -800, w = 3600, h = 3600) => { ctx.fillStyle = c; ctx.fillRect(x, y, w, h); };
const grad = (y0, y1, ...cs) => { const q = ctx.createLinearGradient(0, y0, 0, y1); cs.forEach((c, i) => q.addColorStop(i / (cs.length - 1), c)); return q; };
const glow = (x, y, r, c, a = 1) => { const q = ctx.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, c); q.addColorStop(1, c.slice(0, 7) + '00'); ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = q; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore(); };
module.exports = { W, H, BLACK, begin, g, hash, clamp, lerp, E, seg, kf, L, P, poly, O, Q, R, ink, sticker, at, text, fillRect, grad, glow, isOut: () => OUT };

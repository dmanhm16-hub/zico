// Helpers for the stand-alone films. Every film here has its own form: own look, cast, length, pacing and score. Only the theme is shared.
import * as E from '../engine.js'; import { GlobalFonts, createCanvas } from '@napi-rs/canvas'; import { readdirSync } from 'node:fs';
export * from '../engine.js'; export { createCanvas };
const { g, W, H, clamp, lerp, hash, SC } = E, D = new URL('./fonts/', import.meta.url).pathname;
for (const f of readdirSync(D)) if (f.endsWith('.woff2')) GlobalFonts.registerFromPath(D + f);
export const font = (f, size, w = 400) => `${w} ${size}px ${f.split(',').map(s => `"${s}"`).join(',')}`;
export function text(s, x, y, size, o = {}) { // o: f font, w weight, c colour, al align, a alpha, rot, ls letter spacing (em), st stroke [col, width], ba baseline
  g.save(); g.translate(x, y); if (o.rot) g.rotate(o.rot); if (o.k) g.scale(o.k, o.k); g.globalAlpha *= clamp(o.a ?? 1); g.font = font(o.f || 'Inter', size, o.w || 400); g.letterSpacing = `${(o.ls || 0) * size}px`; g.textAlign = o.al || 'center'; g.textBaseline = o.ba || 'alphabetic';
  if (o.st) { g.lineJoin = 'round'; g.strokeStyle = o.st[0]; g.lineWidth = o.st[1]; g.strokeText(s, 0, 0); } g.fillStyle = o.c || '#fff'; g.fillText(s, 0, 0); g.restore();
}
export const width = (s, size, f = 'Inter', w = 400, ls = 0) => { g.font = font(f, size, w); g.letterSpacing = `${ls * size}px`; const m = g.measureText(s).width; g.letterSpacing = '0px'; return m; };
export function wrap(s, size, max, f, w) { const L = []; let c = ''; for (const x of s.split(' ')) { const n = c ? c + ' ' + x : x; if (width(n, size, f, w) > max && c) { L.push(c); c = x; } else c = n; } L.push(c); return L; }
export function balance(s, size, max, f, w) { const n = wrap(s, size, max, f, w).length; let m = max; while (m > 200 && wrap(s, size, m - 20, f, w).length === n) m -= 20; return wrap(s, size, m, f, w); } // even line lengths
export const fill = (c, x = 0, y = 0, w = W, h = H) => { g.fillStyle = c; g.fillRect(x, y, w, h); };
export const rr = (x, y, w, h, r, c, st, lw = 4) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (c) { g.fillStyle = c; g.fill(); } if (st) { g.strokeStyle = st; g.lineWidth = lw; g.stroke(); } };
export const disc = (x, y, r, c, st, lw = 4) => { g.beginPath(); g.arc(x, y, Math.max(0, r), 0, 7); if (c) { g.fillStyle = c; g.fill(); } if (st) { g.strokeStyle = st; g.lineWidth = lw; g.stroke(); } };
export const path = (p, c, st, lw = 4, close = true) => { g.beginPath(); p.forEach((q, i) => i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1])); if (close) g.closePath(); if (c) { g.fillStyle = c; g.fill(); } if (st) { g.lineJoin = g.lineCap = 'round'; g.strokeStyle = st; g.lineWidth = lw; g.stroke(); } };
export function spline(P, n = 14) { // Catmull-Rom through P; a doubled point makes a corner
  const o = []; for (let i = 0; i < P.length - 1; i++) { const a = P[Math.max(0, i - 1)], b = P[i], c = P[i + 1], d = P[Math.min(P.length - 1, i + 2)]; if (b[0] === c[0] && b[1] === c[1]) continue; const f = (k, u) => .5 * (2 * b[k] + (c[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * u * u + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * u * u * u); for (let j = 0; j < n; j++) o.push([f(0, j / n), f(1, j / n)]); }
  o.push(P[P.length - 1]); return o;
}
let GR; export function grain(f, a = .1, mode = 'overlay') { // film grain / paper tooth
  if (!GR) { GR = createCanvas(512, 512); const c = GR.getContext('2d'), d = c.createImageData(512, 512); let s = 9; for (let i = 0; i < d.data.length; i += 4) { s = (s * 16807) % 2147483647; const v = s % 256; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } c.putImageData(d, 0, 0); }
  g.save(); g.globalAlpha = a; g.globalCompositeOperation = mode; const ox = Math.floor(hash(f) * 512), oy = Math.floor(hash(f + .5) * 512); for (let x = -ox; x < W; x += 512) for (let y = -oy; y < H; y += 512) g.drawImage(GR, x, y); g.restore();
}
export const ease = u => { u = clamp(u); return u < .5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2; }; export const out3 = u => 1 - (1 - clamp(u)) ** 3; export const in3 = u => clamp(u) ** 3;
export const keys = (t, K, e = x => x) => { if (t <= K[0][0]) return K[0][1]; for (let i = 1; i < K.length; i++) if (t < K[i][0]) return lerp(K[i - 1][1], K[i][1], (K[i][2] || e)((t - K[i - 1][0]) / (K[i][0] - K[i - 1][0]))); return K[K.length - 1][1]; };

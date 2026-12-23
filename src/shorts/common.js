// Shared pieces for the 36-unit shorts. Scene time: 0-12 routine, 12-16.8 doubt, 16.8-28.8 break-out, 28.8-36 freedom.
import * as E from '../engine.js';
export * from '../engine.js';
const { g, W, H, PI, SC, clamp, lerp, smooth, seg, sseg, hash, mix, rgba, pr, poly, polyPath, glow, glow3, toCam, cam, pose, runPose, walkPose, mixPose, skeleton, figure, PAL, palMix, rays, label } = E;

export const STAND = pose({ eL: .25, eR: .25 });
export const CROUCH = pose({ lean: .75, neck: -.2, hL: 1.75, kL: 2.35, hR: .55, kR: 2.0, sL: .35, eL: .3, aL: .5, sR: 1.0, eR: .2, aR: .3 });
export const READY = pose({ lean: .55, neck: -.25, hL: .9, kL: 1.35, hR: .85, kR: 1.3, sL: -.9, eL: .2, sR: -.8, eR: .2 });
export const PUSH = pose({ lean: .3, neck: -.1, hL: 1.35, kL: 1.3, hR: -.6, kR: .25, sL: 2.2, eL: .4, sR: -.8, eR: .6 });
export const AIR = pose({ lean: .16, neck: -.1, hL: 1.25, kL: 1.35, hR: -.45, kR: .8, sL: 2.3, eL: .5, aL: .4, sR: 1.6, eR: .7, aR: .5 });
export const KNEES = pose({ lean: .7, neck: .4, hL: .3, kL: 1.75, hR: .2, kR: 1.7, sL: .5, eL: .1, aL: .2, sR: .45, eR: .1, aR: .2 });
export const CHEER = pose({ lean: -.1, neck: -.3, sL: 2.75, sR: 2.75, eL: .1, eR: .1, aL: .5, aR: .5, hL: .06, hR: -.1 });
export const fall = k => pose({ lean: -.12, neck: .1, hL: .75 + .15 * Math.sin(k * 7), kL: .95, hR: .15 - .2 * Math.sin(k * 7), kR: .75, sL: 2.5 + .3 * Math.sin(k * 11), eL: .4, aL: .5, sR: 2.2 + .3 * Math.cos(k * 10), eR: .5, aR: .6 });
export function jump(t, t0, t1, x0, y0, x1, y1, G = 9) { const T = t1 - t0, s = t - t0, v = (y1 - y0) / T + G * T / 2; return [lerp(x0, x1, s / T), y0 + v * s - G * s * s / 2]; }
export const jumpPose = u => mixPose(mixPose(PUSH, AIR, u * 3), pose({ ...PUSH, lean: .2, hL: .7, kL: .5 }), sseg(u, .7, 1));
export const track = (t, k) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t < k[i][0]) return lerp(k[i - 1][1], k[i][1], (t - k[i - 1][0]) / (k[i][0] - k[i - 1][0])); return k[k.length - 1][1]; }; // piecewise linear
export const bump = (t, t0, k = 6) => t < t0 ? 0 : Math.exp(-(t - t0) * k);
export const shake = (t, hits, amp = 18) => { let s = 0; for (const h of hits) s += bump(t, Array.isArray(h) ? h[0] : h) * (Array.isArray(h) ? h[1] : 1); return [Math.sin(t * 71) * s * amp, Math.cos(t * 83) * s * amp]; };

export function hero(p, yaw, q, o = {}) { // p = [x, groundY, z]
  const sk = skeleton(p, yaw, q, o.S || 1, o.hang ? null : p[1]), wind = o.wind || [-.4 * Math.cos(yaw), 0, -.4 * Math.sin(yaw)];
  if (!o.air && !o.hang) shadow(p, o.sh);
  figure(sk, { ...(o.pal || PAL.hero), rim: o.rim }, { mood: o.mood, hat: o.hat, noFace: o.noFace, ...(o.noScarf ? {} : { shoe: o.col || '#e8303a', scarf: { wind, t: o.t, col: o.col, lo: o.lo } }) }); return sk;
}
export function shadow(p, a = .38, r = .5) { const c = toCam(p); if (c[2] < .5) return; const q = pr(p[0], p[1] + .01, p[2]); g.fillStyle = `rgba(0,0,10,${a})`; g.beginPath(); g.ellipse(q[0], q[1], r * q[2], r * q[2] * Math.max(.1, Math.abs((cam.p[1] - p[1]) / c[2])), 0, 0, 7); g.fill(); }
export const person = (p, yaw, q, fogCol, fog, o = {}) => { const c = toCam([p[0], p[1] + 1, p[2]]); if (c[2] < .6) return null; const s = pr(p[0], p[1] + 1, p[2]); if (s[0] < -2 * s[2] || s[0] > W + 2 * s[2] || s[1] < -2 * s[2] || s[1] > H + 2 * s[2]) return null; const sk = skeleton(p, yaw, q, o.S || 1, o.hang ? null : p[1]); figure(sk, palMix(o.pal || PAL.crowd, fogCol, fog), { mood: o.mood, noFace: o.noFace, ...(o.scarf ? { scarf: o.scarf } : {}) }); return sk; };

export function bg(stops, y0 = 0, y1 = H) { const q = g.createLinearGradient(0, y0, 0, y1); stops.forEach(([a, c]) => q.addColorStop(a, c)); g.fillStyle = q; g.fillRect(0, 0, W, H); }
export const blend = (A, B, u) => A.map(([a, c], i) => [lerp(a, B[i][0], u), mix(c, B[i][1], u)]);
export const NIGHT = [[0, '#04060d'], [.3, '#0a0f1f'], [.55, '#111a33'], [.75, '#1a2543'], [1, '#26304f']];
export const DAWN = [[0, '#2b2a6b'], [.28, '#7a3f8f'], [.52, '#e8617a'], [.74, '#ff9d5c'], [1, '#ffe08a']];
export function sky(t, hor, k, o = {}) { // k: 0 night .. 1 sunrise; hor = horizon line in px
  bg(blend(NIGHT, o.stops || DAWN, k), 0, Math.max(60, hor)); const sx = W * (o.sx ?? .6), sy = hor - (o.up ?? 95) * k + 120 * (1 - k);
  for (let i = 0; i < 70; i++) { g.fillStyle = `rgba(255,255,255,${.65 * hash(i + .3) * (.6 + .4 * Math.sin(t * 3 + i)) * (1 - .6 * k) * (o.stars ?? 1)})`; g.beginPath(); g.arc(hash(i) * W, hash(i + .1) * hor * .6, 1.4 + hash(i + .7) * 1.6, 0, 7); g.fill(); }
  if (k > .05) {
    glow(sx, sy, 950, '#ffd070', .5 * k); glow(sx, sy, 330, '#fff0b0', .85 * k); if (k > .5) { g.fillStyle = rgba('#fffbe2', seg(k, .5, .8)); g.beginPath(); g.arc(sx, sy, 84, 0, 7); g.fill(); } rays(sx, sy, 1700, 14, t * .04, '#ffdc8c', .16 * k);
    for (let i = 0; i < 9; i++) { const y = hor * (.3 + .058 * i), x = ((hash(i + (o.sd || 0)) * 1500 + t * (10 + 4 * i)) % 1700) - 300, w = 260 + 260 * hash(i + .4); g.fillStyle = rgba(mix('#ffb0a0', '#ffe2b0', i / 9), .5 * k); for (let j = 0; j < 6; j++) { const m = Math.sin((j + .5) / 6 * PI); g.beginPath(); g.ellipse(x + (j - 2.5) * w * .16, y - m * 16, w * .16, 9 + 15 * m * hash(i * 6 + j), 0, 0, 7); g.fill(); } }
  }
  return [sx, sy];
}
export function mountains(hor, k, shift = 0, sd = 0, hs = 1) { for (const [c, d, a, b, s] of [['#b5567f', '#121a30', 170, 1, 3], ['#7d3f78', '#0c1224', 105, 1.4, 8]]) { g.fillStyle = mix(d, c, k); g.beginPath(); g.moveTo(0, hor + 2); for (let x = 0; x <= W; x += 12) { const X = x + shift * b; g.lineTo(x, hor - a * hs * Math.max(.05, .42 + .34 * Math.sin(X * .0052 * b + s + sd) + .2 * Math.sin(X * .0131 * b + s * 2 + sd) + .05 * Math.sin(X * .05))); } g.lineTo(W, hor + 2); g.fill(); } }
export function birds(t, y = .26, n = 7, col = '#3b1f4a') { for (let i = 0; i < n; i++) { const X = ((hash(i) * 900 + t * 55 + i * 60) % 1300) - 100, Y = H * (y + .1 * hash(i + .3)) + Math.sin(t + i) * 10, f = Math.sin(t * 7 + i * 2) * 9, s = .7 + hash(i + .6) * .6; g.strokeStyle = col; g.lineWidth = 3.4 * s; g.lineCap = 'round'; g.beginPath(); g.moveTo(X - 21 * s, Y - f); g.quadraticCurveTo(X - 8 * s, Y - 9 * s, X, Y); g.quadraticCurveTo(X + 8 * s, Y - 9 * s, X + 21 * s, Y - f); g.stroke(); } }
export function rain(t, a, slant = .05) { if (a <= 0) return; g.strokeStyle = `rgba(165,185,245,${a})`; g.lineWidth = 2; g.beginPath(); for (let i = 0; i < 90; i++) { const x = hash(i) * 1500 - 60, L = 34 + 50 * hash(i + .1), y = (t * (1500 + 700 * hash(i + .2)) + hash(i + .3) * 2200) % (H + 200) - 100; g.moveTo(x - y * slant, y); g.lineTo(x - (y + L) * slant, y + L); } g.stroke(); }
export function mist(t, col, a, y0 = .62, n = 9) { for (let i = 0; i < n; i++) { const x = ((hash(i) * 2200 + t * (14 + 20 * hash(i + .2)) - cam.p[0] * 40) % 1900 + 1900) % 1900 - 400; glow(x, H * (y0 + (1 - y0) * hash(i + .4)), 330 + 260 * hash(i + .6), col, a); } }
export function motes(t, col, n = 60, a = .5) { for (let i = 0; i < n; i++) { const X = (hash(i) * W + t * 26 * (1 + hash(i + .1))) % W, Y = (hash(i + .2) * H - t * 30 * hash(i + .3) + H * 9) % H; glow(X, Y, 8 + 10 * hash(i + .5), col, a * (.5 + .5 * Math.sin(t * 2 + i))); } }
export function sparks(t, t0, p, n, col, v = 3, sd = 0, life = .9) { const a = t - t0; if (a < 0 || a > life) return; g.lineCap = 'round'; for (let i = 0; i < n; i++) { const b = hash(i + sd) * 6.28, u = v * (.4 + hash(i + sd + .3)), f = s => pr(p[0] + Math.cos(b) * u * s, p[1] + (Math.sin(b) * .6 + .5) * u * s - 5 * s * s, p[2] + (hash(i + .7) - .5) * u * s * .5), q = f(a), r = f(Math.max(0, a - .05)); g.strokeStyle = rgba(col, 1 - a / life); g.lineWidth = Math.max(1.5, .03 * q[2]); g.beginPath(); g.moveTo(q[0], q[1]); g.lineTo(r[0], r[1]); g.stroke(); } }

// strip of land following y = fn(x); top surface z0..z1 plus a front cliff
export function land(fn, x0, x1, z0, z1, top, front, step = 1.2, deep = 14, edge = null) {
  const n = Math.max(1, Math.ceil((x1 - x0) / step)); let ya = null, yb = null;
  for (let i = 0; i < n; i++) { const a = lerp(x0, x1, i / n), b = lerp(x0, x1, (i + 1) / n) + .02; const p = pr(a, fn(a), z0), q = pr(b, fn(b), z0); if (q[0] < -200 || p[0] > W + 200) continue; const u = pr(a, fn(a), z1), l = g.createLinearGradient(0, u[1], 0, Math.max(p[1], u[1] + 1)); l.addColorStop(0, top[1]); l.addColorStop(1, top[0]); poly([[a, fn(a), z0], [b, fn(b), z0], [b, fn(b), z1], [a, fn(a), z1]], l, null); const m = pr(a, fn(a) - deep, z0), f = g.createLinearGradient(0, p[1], 0, m[1]); f.addColorStop(0, front[0]); f.addColorStop(1, front[1]); poly([[a, fn(a), z0], [b, fn(b), z0], [b, fn(b) - deep, z0], [a, fn(a) - deep, z0]], f, null); if (edge) { g.strokeStyle = edge; g.lineWidth = 3; g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke(); } }
  for (const [d, a] of [[.55, .5], [1.5, .34], [2.9, .24], [4.8, .16]]) { g.strokeStyle = rgba(mix(front[0], '#ffffff', .22), a); g.lineWidth = 5; g.lineJoin = 'round'; g.beginPath(); for (let i = 0; i <= n * 2; i++) { const x = lerp(x0, x1, i / n / 2), p = pr(x, fn(x) - d - .22 * Math.sin(x * 1.1 + d * 5) - .12 * Math.sin(x * 2.7 + d), z0); i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1]); } g.stroke(); }
  for (let X = Math.ceil(x0 / .9) * .9; X < x1 - .3; X += .9) { const h = hash(X * 3.7), x = X + h * .5, d = .8 + 6 * hash(X * 1.3), p = pr(x, fn(x) - d, z0), r = (.07 + .2 * hash(X * 5.1)) * p[2]; if (p[0] < -r || p[0] > W + r || p[1] > H + r || x > x1 - .3) continue; g.fillStyle = rgba(mix(front[0], h > .5 ? '#ffffff' : '#000000', .16), .75 * (1 - d / 9)); g.beginPath(); g.ellipse(p[0], p[1], r, r * .62, h * 2, 0, 7); g.fill(); }
}
const BL = Array.from({ length: 5200 }, (_, i) => [hash(i), hash(i + .13), .2 + .4 * hash(i + .5), hash(i + .8)]);
export function grass(t, fn, x0, x1, z0, z1, n, dark, light, flowers = 0, ok = null) { // back-to-front blades in a rectangle, z1 = far
  n = Math.min(n, BL.length); for (let i = 0; i < n; i++) { const b = BL[(i * 7) % BL.length], z = lerp(z1, z0, (i + .5) / n), x = lerp(x0, x1, b[0]), h = b[2], r = b[3]; if (ok && !ok(x, z)) continue; const c = toCam([x, fn(x), z]); if (c[2] < 1.2) continue; const p = pr(x, fn(x), z); if (p[0] < -40 || p[0] > W + 40 || p[1] > H + 260 || p[1] < -20) continue; const s = p[2], w = Math.sin(t * 2.1 + x * .55 + z * .3) * .16 + .12, L = h * s, X = p[0] + (w + (r - .5) * .5) * L; g.strokeStyle = mix(dark, light, r * .55 + (r > .82 ? .3 : 0)); g.lineWidth = Math.max(1.3, .035 * s); g.lineCap = 'round'; g.beginPath(); g.moveTo(p[0], p[1]); g.quadraticCurveTo(p[0] + w * L * .3, p[1] - L * .6, X, p[1] - L); g.stroke(); if (flowers && r > 1 - .05 * flowers) { const R = Math.max(2, .055 * s); g.fillStyle = r > .985 ? '#fff3e0' : '#f0384a'; g.beginPath(); g.arc(X, p[1] - L, R, 0, 7); g.fill(); g.fillStyle = '#4a2410'; g.beginPath(); g.arc(X, p[1] - L, R * .4, 0, 7); g.fill(); } }
}
// HUD caption: pops in, holds, fades
export function cap(t, a, b, txt, y = 480, size = 84, col = '#ffffff', sub = null) {
  if (t < a || t > b) return; const u = seg(t, a, a + .22), al = Math.min(u * 1.4, 1 - seg(t, b - .22, b)), s = lerp(1.35, 1, 1 - (1 - u) ** 3); if (al <= 0) return;
  g.save(); g.translate(W / 2, y); g.scale(s, s); g.globalAlpha = clamp(al); let fs = size; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `800 ${fs}px Inter`; g.letterSpacing = `${fs * .08}px`; const w = g.measureText(txt).width; if (w > 960) { fs *= 960 / w; g.font = `800 ${fs}px Inter`; g.letterSpacing = `${fs * .08}px`; }
  g.shadowColor = 'rgba(0,0,0,.95)'; g.shadowBlur = 34 * SC; g.shadowOffsetY = 6 * SC; g.fillStyle = col; g.fillText(txt, fs * .04, 0); g.shadowBlur = 8 * SC; g.fillText(txt, fs * .04, 0);
  if (sub) { g.font = '700 42px Inter'; g.letterSpacing = '5px'; g.fillStyle = '#ffd86a'; g.fillText(sub, 2, fs * .5 + 46); } g.restore();
}
export function neon(txt, p, size, col, a = 1, board = true) { // glowing sign facing the camera
  const c = toCam(p); if (c[2] < 1) return; const q = pr(...p), fs = size * q[2]; if (q[0] < -9 * fs || q[0] > W + 9 * fs) return; g.save(); g.font = `800 ${fs}px Inter`; g.letterSpacing = `${fs * .06}px`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; const w = g.measureText(txt).width;
  glow(q[0], q[1], w * .95, col, .34 * a); if (board) { g.fillStyle = '#0c0a10'; g.strokeStyle = '#2b2531'; g.lineWidth = fs * .05; g.beginPath(); g.roundRect(q[0] - w / 2 - fs * .35, q[1] - fs * .75, w + fs * .7, fs * 1.5, fs * .14); g.fill(); g.stroke(); }
  g.globalAlpha = a; g.shadowColor = col; for (const [b, k, lw] of [[40, col, .09], [14, col, .07], [0, '#fff4ee', .026]]) { g.shadowBlur = b * SC; g.strokeStyle = k; g.lineWidth = lw * fs; g.strokeText(txt, q[0] + fs * .03, q[1] + fs * .03); } g.restore();
}
export function local(x, y, z, rot, fn) { const c = toCam([x, y, z]); if (c[2] < .5) return; const p = pr(x, y, z); g.save(); g.translate(p[0], p[1]); g.scale(p[2], p[2]); g.rotate(-rot); fn(p[2]); g.restore(); }
export const P2 = (pts, c, st, lw = .05) => { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], -p[1]) : g.moveTo(p[0], -p[1])); g.closePath(); if (c) { g.fillStyle = c; g.fill(); } if (st) { g.strokeStyle = st; g.lineWidth = lw; g.lineJoin = 'round'; g.stroke(); } };
export const veil = (a, col = '255,252,240') => { if (a > 0) { g.fillStyle = `rgba(${col},${clamp(a)})`; g.fillRect(0, 0, W, H); } };

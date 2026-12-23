// THE CIRCLE: everyone follows the line. The line goes nowhere.
import * as C from './common.js';
const { g, W, H, PI, clamp, lerp, smooth, seg, sseg, kf, hash, mix, rgba, look, pr, toCam, cam, poly, box, glow, glow3, pose, mixPose, poseKeys, runPose, walkPose, PAL, palMix, word3, rays, flare, hero, person, cap, STAND, READY, PUSH, CROUCH, KNEES, CHEER, jump, jumpPose, sky, mountains, birds, motes, mist, rain, veil, bump, shake, land, grass, track, sparks, shadow } = C;
export const bpm = 100, blur = [[8.4, 11], [12.0, 13.2], [20.1, 21]], day = 99, bright = t => sseg(t, 29, 32);
const RR = 26, V = 1.5, OM = V / RR, BGC = '#090d18', HILL = 44;
const fn = x => x < HILL ? 0 : 5.6 * smooth((x - HILL) / 24) + .15 * Math.sin(x) * seg(x, HILL, HILL + 4);
const aH = t => -PI / 2 + OM * (Math.min(t, 12.6) - 12.6);
const HX = t => track(t, [[14.9, 0], [16.6, 2.2], [16.8, 2.4], [20.2, 20.6], [20.9, 25.4], [22.5, 34.0], [23.1, 36.0], [24.6, 36.0], [25.0, 36.8], [29.0, 62.5], [30.0, 65.4], [36, 65.4]]);
const HZ = t => lerp(-RR, -RR - 7, sseg(t, 14.9, 18.5));
const GAP = [21.4, 24.6];
const FIRE = [68.6, -RR - 7 + .2];
function crowd(t, fogK) { const N = 118, L = []; const hs = aH(t); for (let i = 0; i < N; i++) for (let l = 0; l < 3; l++) { let a = i / N * 2 * PI + OM * t + l * .019 + hash(i + l * 200) * .012; if (l === 1 && t < 12.6 && Math.abs(Math.atan2(Math.sin(a - hs), Math.cos(a - hs))) < .04) continue; let r = RR + (l - 1) * 1.05; if (l === 1 && t >= 12.6 && t < 17) { const d = Math.atan2(Math.sin(a - hs), Math.cos(a - hs)); r -= .7 * Math.exp(-((d / .035) ** 2)) * (1 - seg(t, 15.4, 17)); } if (l === 2 && t > 12.2 && t < 16 && Math.abs(Math.atan2(Math.sin(a - hs), Math.cos(a - hs)) + .02) < .13) continue; L.push([Math.cos(a) * r, Math.sin(a) * r, a, i * 3 + l]); }
  for (const e of L) e[4] = toCam([e[0], 1, e[1]])[2]; L.sort((a, b) => b[4] - a[4]); return L; }
function drawP(e, t, fogK) { if (e[4] < 1.2) return; const f = clamp((e[4] - 7) / 24) * fogK; if (f > .96) return; const near = pr(e[0], 1, e[1])[2]; person([e[0], 0, e[1]], e[2] + PI / 2, walkPose(t * 6.3 + e[3] * 1.7, .9), BGC, Math.min(f, .95)); }
export function draw(t) {
  const up = kf(t, [[7.2, 0], [9.6, .55], [10.8, 1], [11.9, 1], [13.1, 0]]), fogK = 1 - up, solo = t >= 14.9, a = aH(t), x = solo ? HX(t) : Math.cos(a) * RR, z = solo ? HZ(t) : Math.sin(a) * RR; let y = fn(x), air = 0; const k = sseg(t, 28.5, 32.5), pull = sseg(t, 30.4, 33.6);
  if (t > 20.2 && t < 20.9) { y = jump(t, 20.2, 20.9, 20.6, 0, 25.4, 0, 14)[1]; air = seg(t, 20.2, 20.9); }
  const [sa, sb] = shake(t, [[16.8, .5], [20.9, .5], [22.7, 1.2]], 18);
  if (t < 14.9) { const e = up; look([lerp(x + kf(t, [[0, -.3], [7, .6], [13, .3]]), 0, e), lerp(kf(t, [[0, 1.5], [3, 1.7], [13, 1.5]]), 0, e), lerp(z, 0, e)], lerp(kf(t, [[0, 4.4], [2.4, 7.4], [7, 8.4], [13, 5.8], [14.9, 6.2]]), 84, e ** 1.6), kf(t, [[0, .16], [7, -.12], [12, .5], [13.1, 0]]) * (1 - 0 * e), lerp(-.05, -1.45, smooth(e)), 1500, [sa, sb]); }
  else look([x + kf(t, [[14.9, .3], [17.4, 2.0], [22, 2.2], [23.2, .6], [24.6, .6], [25.6, 2.2], [28.6, 2.2], [30.2, 1.6], [33.6, .4]]), y * (air ? .3 : 1) + kf(t, [[14.9, 1.5], [18, 2.7], [22.4, 2.5], [23.4, 1.2], [24.6, 1.3], [26, 2.6], [30, 2.4], [33.6, 4.2]]), z], kf(t, [[14.9, 6.2], [17.4, 10], [22.2, 9.4], [23.6, 5.0], [24.6, 5.2], [26, 9.6], [28.8, 8.6], [30.4, 8.2], [33.8, 14.5], [36, 15.5]]), kf(t, [[14.9, 0], [17.6, .3], [20, .1], [23, -.15], [26, .22], [29, .05], [30.6, 0]]), kf(t, [[14.9, -.05], [18, -.1], [23, -.12], [26, -.06], [30, -.05], [33.6, -.09]]), 1500, [sa, sb]);
  // sky + ground
  const level = cam.fw[1] > -.6; let S = [W * .6, H * .4]; if (level) { const d = 600, p = pr(cam.p[0] + cam.fw[0] * d, k * 0, cam.p[2] + cam.fw[2] * d), hor = clamp(p[1], -200, H); if (hor > 60) { S = sky(t, hor, k, { sx: .66 - cam.fw[0] * .4, up: 110 }); if (solo) mountains(hor + 3, k, cam.p[0] * 5, 4, 1.35); } const q = g.createLinearGradient(0, hor, 0, H); q.addColorStop(0, mix('#0c1120', '#c98a52', k)); q.addColorStop(1, mix('#161d30', '#4a3018', k)); g.fillStyle = q; g.fillRect(0, hor, W, H); } else { const q = g.createRadialGradient(W / 2, H / 2, 100, W / 2, H / 2, 1300); q.addColorStop(0, '#1a2236'); q.addColorStop(1, '#05070d'); g.fillStyle = q; g.fillRect(0, 0, W, H); }
  // worn track
  if (!solo || cam.p[0] < 50 || k > 0) { const n = 96; for (let i = 0; i < n; i++) { const b = i / n * 2 * PI, c = (i + 1.05) / n * 2 * PI, P = (r, a) => [Math.cos(a) * r, 0, Math.sin(a) * r], dep = toCam([Math.cos(b) * RR, 0, Math.sin(b) * RR])[2]; if (dep < .3) continue; const f = clamp((dep - 7) / 26) * fogK; poly([P(RR - 1.9, b), P(RR + 1.9, b), P(RR + 1.9, c), P(RR - 1.9, c)], rgba(mix('#39445f', '#0f1524', f), solo ? .5 : .85)); if (up > .3) { poly([P(RR - 2.1, b), P(RR - 1.9, b), P(RR - 1.9, c), P(RR - 2.1, c)], rgba('#ff5a5f', up * .8)); poly([P(RR + 1.9, b), P(RR + 2.1, b), P(RR + 2.1, c), P(RR + 1.9, c)], rgba('#ff5a5f', up * .8)); } } }
  const people = crowd(t, fogK), zc = z, front = [], back = []; if (!solo || t < 21 ) for (const e of people) (e[4] > toCam([x, 1, z])[2] ? back : front).push(e);
  if (solo) scenery(t, k, x, z);
  if (level && fogK > .5) mist(t, mix('#3b4d86', '#ffb98a', k), .15, .5, 10);
  // footprints of light
  if (t > 16.8) for (let X = 3; X < Math.min(x, 64); X += .62) { if (X > GAP[0] - .2 && X < GAP[1] + .2) continue; const tt = when(X), zz = HZ(tt), p = pr(X, fn(X) + .015, zz + (Math.round(X / .62) % 2 ? .1 : -.1)), age = t - tt, dim = lerp(1, .22, sseg(t, 22.8, 23.6) * (1 - sseg(t, 24.2, 25))), al = (.45 + .55 * Math.exp(-age * 1.4)) * dim * (1 - .6 * k); if (toCam([X, 0, zz])[2] < 1) continue; glow(p[0], p[1], .55 * p[2], '#ffc24a', .55 * al); g.fillStyle = rgba('#ffe9a8', al); g.beginPath(); g.ellipse(p[0], p[1], .15 * p[2], .045 * p[2], 0, 0, 7); g.fill(); }
  for (const e of back) drawP(e, t, fogK);
  // hero
  if (up > .2) { glow3([x, 1, z], 5, '#ff5a5f', .6 * up); } if (!solo) { const wk = 1 - sseg(t, 12.5, 12.9), q0 = walkPose(t * 6.3, .9), q = mixPose(poseKeys(t, [[12.6, STAND], [13.3, pose({ ...STAND, neck: -.1 })], [14.0, pose({ ...STAND, neck: .1 })], [14.6, STAND]]), q0, wk), yaw = t < 12.6 ? a + PI / 2 : kf(t, [[12.6, 0], [13.2, 0], [13.6, -1.0], [14.9, -.8]]); hero([x, 0, z], yaw, q, { t, rim: '#93a6ff', wind: [-1.5 * Math.cos(yaw) * wk - .3, 0, -1.5 * Math.sin(yaw) * wk] }); }
  else soloHero(t, x, y, z, air, k);
  for (const e of front) drawP(e, t, fogK);
  if (!solo || k < 1) rain(t, .17 * (1 - k) * seg(t, 16, 18), .1);
  for (const [a, b, w] of [[17.2, 18.7, ['COME BACK']], [19.0, 20.4, ["YOU'LL", 'GET LOST']], [21.0, 22.5, ['NOBODY', 'MAKES IT']]]) { const al = Math.min(seg(t, a, a + .15), 1 - seg(t, b - .25, b)); if (al > 0) word3(w, [cam.p[0] + cam.fw[0] / cam.fw[2] * (z + 5 - cam.p[2]) + .5 - seg(t, a, b), 6.0, z + 5], 1.1, '#98a3cc', al * .85, t, 1); }
  if (k > .5) { birds(t, .18); motes(t, '#fff0c8', 40, .5 * k); flare(S[0], S[1], .7 * k); }
}
const when = X => { let a = 16.8, b = 30; for (let i = 0; i < 16; i++) { const m = (a + b) / 2; HX(m) < X ? a = m : b = m; } return a; };
function scenery(t, k, x, z) {
  // the hill glow you can see from anywhere
  glow3([FIRE[0], fn(FIRE[0]) + 1.2, FIRE[1]], 16, '#ff9a3a', .34 * (1 - .7 * k)); { const p = pr(W, 0, 0); if (cam.p[0] < 44 && t > 13) { glow(W * 1.02, pr(cam.p[0] + 20, 5, z)[1], 620, '#ff9a3a', .42 * seg(t, 14, 16)); } }
  for (let i = 0; i < 26; i++) { const X = -10 + i * 4.4 + hash(i) * 2, Z = z + 7 + 9 * hash(i + .3), c = toCam([X, 0, Z]); if (Math.hypot(X, Z) < RR + 3 && Math.hypot(X, Z) > RR - 3) continue; const p = pr(X, fn(X), Z), s = p[2]; if (p[0] < -4 * s || p[0] > W + 4 * s) continue; g.strokeStyle = mix(mix('#1c2438', '#0c1120', clamp(c[2] / 30)), '#4a2a38', k); g.lineCap = 'round'; const br = (X0, Y0, a, L, w, d) => { const X1 = X0 + Math.sin(a) * L, Y1 = Y0 - Math.cos(a) * L; g.lineWidth = Math.max(1, w); g.beginPath(); g.moveTo(X0, Y0); g.lineTo(X1, Y1); g.stroke(); if (d) { br(X1, Y1, a - .35 - .3 * hash(i + d), L * .68, w * .62, d - 1); br(X1, Y1, a + .3 + .35 * hash(i + d * 2), L * .72, w * .62, d - 1); } }; br(p[0], p[1], .1 * (hash(i) - .5), (.9 + .6 * hash(i + .6)) * s, .15 * s, 4); }
  const A = [mix('#1b2338', '#7d5428', k), mix('#131a2c', '#c88a4a', k)], B = [mix('#232c44', '#6a4030', k), '#030509'], x0 = cam.p[0] - 14, x1 = cam.p[0] + 16; for (const [a, b] of [[-60, GAP[0]], [GAP[1], 140]]) if (b > x0 && a < x1) land(fn, Math.max(a, x0), Math.min(b, x1), z - 2.4, z + 6, A, B, 1.2, 12, mix('#5a6890', '#f0b870', k));
  const ok = X => X < GAP[0] || X > GAP[1]; grass(t, fn, x0, x1, z + .4, z + 6, 420, mix('#111828', '#4f3618', k), mix('#33405e', '#e0a050', k), k, ok);
}
function soloHero(t, x, y, z, air, k) {
  const pal = k > .5 ? { hi: '#fff6e4', mid: '#ecd9d8', lo: '#a583a8', ol: '#23131c' } : PAL.hero, rim = t > 26 ? '#ffb050' : '#93a6ff', DOWN = pose({ lean: 1.42, neck: .1, hL: -1.35, kL: .25, hR: -1.5, kR: .1, sL: 1.75, eL: .1, sR: 1.45, eR: .25 }), TRIP = pose({ lean: .95, neck: -.2, sL: 2.0, sR: 1.6, eL: .2, eR: .3, hL: -.6, kL: .9, hR: .3, kR: .6 }); let q, wind = [-.4, 0, 0];
  if (t < 16.8) { q = mixPose(walkPose(x * 4.2, .7), PUSH, sseg(t, 16.5, 16.8)); if (t < 15.2) q = mixPose(STAND, q, seg(t, 14.9, 15.2)); } else if (air) { q = jumpPose(air); wind = [-6, 0, 0]; } else if (t < 22.4) { q = mixPose(PUSH, runPose(x * 3.2), seg(t, 16.8, 17)); wind = [-6, .3, 0]; }
  else if (t < 25.1) q = poseKeys(t, [[22.4, runPose(34 * 3.2)], [22.65, TRIP], [22.95, DOWN], [23.8, DOWN], [24.25, pose({ ...KNEES, lean: 1.0, neck: -.1, sL: .7, sR: .6 })], [24.6, pose({ ...KNEES, lean: .5, neck: -.45 })], [25.1, PUSH]]); else if (t < 29.2) { q = mixPose(PUSH, runPose(x * 3.0), seg(t, 25.1, 25.3)); wind = [-6, .3, 0]; }
  else { q = poseKeys(t, [[29.2, runPose(x * 3.0)], [29.7, walkPose(x * 4, .7)], [30.1, STAND], [30.7, pose({ ...STAND, sR: 1.45, eR: .15 })], [31.6, pose({ ...STAND, sR: 1.45, eR: .15 })], [32.3, CHEER]]); wind = [-2.4, .4, 0]; }
  sparks(t, 22.75, [35.6, .1, z - .1], 26, '#8f9cc4', 3, 4, .8);
  if (x > 40) camp(t, k); y -= .16 * sseg(t, 22.7, 22.95) * (1 - sseg(t, 23.8, 24.2)); const sk = hero([x, y, z], 0, q, { t, air, pal, rim, wind }); grass(t, fn, cam.p[0] - 12, cam.p[0] + 14, z - 2.3, z - .4, 380, mix('#0b111e', '#38260f', k), mix('#2a3550', '#c98a3e', k), 1.4 * k, X => X < GAP[0] || X > GAP[1]);
}
function camp(t, k) { // those who left before
  const [X, Z] = FIRE, Y = fn(X), wv = sseg(t, 27.6, 28.2), cols = [['#2ec4b6', '#0f5a58'], ['#ffb627', '#8a5208'], ['#8f7bff', '#3a2a8a'], ['#5ad06a', '#1c5a30']], pal = { hi: '#fff0dc', mid: '#dcc4c0', lo: '#8f6f86', ol: '#1c1018' };
  const wave = i => pose({ ...STAND, sR: 2.5 + .3 * Math.sin(t * 9 + i), eR: .5, aR: .3 }), up = sseg(t, 31.8, 32.6);
  const who = [[X - 1.1, Z + 1.6, PI, mixPose(STAND, wave(0), wv)], [X + .4, Z + 2.0, PI, mixPose(STAND, wave(2), wv)], [X + 1.7, Z + .9, PI, mixPose(STAND, wave(4), wv)], [X - 1.85, Z + .1, PI, mixPose(STAND, pose({ ...STAND, sR: 1.45, eR: .15 }), sseg(t, 30.0, 30.6))]];
  who.forEach(([a, b, yaw, q], i) => { hero([a, fn(a), b], yaw, mixPose(q, CHEER, up * (i % 2 ? 1 : .9)), { t: t + i, pal, rim: '#ffb050', col: cols[i][0], lo: cols[i][1], wind: [-1.8, .3, 0] }); });
  const p = pr(X, Y, Z - .2), s = p[2]; g.lineCap = 'round'; for (const [a, c] of [[-.45, '#5a3420'], [.45, '#6d4028'], [0, '#4a2a1a']]) { g.strokeStyle = c; g.lineWidth = .13 * s; g.beginPath(); g.moveTo(p[0] - .5 * s, p[1] - .04 * s + a * .1 * s); g.lineTo(p[0] + .5 * s, p[1] - .16 * s - a * .3 * s); g.stroke(); } glow(p[0], p[1] - .5 * s, 5 * s, '#ff8a2a', .5 * (1 - .5 * k) * (.9 + .1 * Math.sin(t * 13)));
  for (const [w, h, c] of [[.42, 1.35, '#ff6a1a'], [.3, 1.0, '#ffa52a'], [.17, .62, '#fff0a8']]) { g.fillStyle = c; g.beginPath(); const j = Math.sin(t * 11 + h * 9) * .1; g.moveTo(p[0] - w * s, p[1] - .1 * s); g.quadraticCurveTo(p[0] - w * 1.1 * s, p[1] - h * .5 * s, p[0] + j * s, p[1] - h * (1 + .12 * Math.sin(t * 17 + w * 20)) * s); g.quadraticCurveTo(p[0] + w * 1.1 * s, p[1] - h * .5 * s, p[0] + w * s, p[1] - .1 * s); g.fill(); }
  for (let i = 0; i < 26; i++) { const a = (t * (.35 + .3 * hash(i)) + hash(i + .3)) % 1; glow(p[0] + (Math.sin(t * 2 + i * 3) * .35 + (hash(i) - .5) * .5 - a * .5) * s, p[1] - (.6 + a * 3.6) * s, .07 * s, '#ffb040', 1 - a); }
}
export function hud(t) { cap(t, .3, 3.0, 'JUST FOLLOW', 400, 92); cap(t, 3.2, 5.0, 'EVERYONE ELSE.', 400, 92); cap(t, 5.4, 7.4, 'WHERE TO?', 400, 100); cap(t, 9.7, 12.0, 'NOWHERE.', 330, 120, '#ff5a5f'); cap(t, 24.3, 26.2, 'GET UP.', 400, 110, '#ffd76a'); }

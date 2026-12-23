// Part 1 (0 - 24 s): the building. Employees in hamster wheels -> management -> CEO, then the RISK door.
import * as E from './engine.js';
import { createCanvas } from '@napi-rs/canvas';
const { g, W, H, PI, clamp, lerp, smooth, seg, sseg, kf, hash, mix, rgba, look, pr, poly, polyPath, line3, box, glow, glow3, coin, pose, mixPose, poseKeys, runPose, walkPose, skeleton, figure, PAL, palMix, label, reflect, cone, rays, SC } = E;

const FZ = -2.4, L1 = 12, L2 = 22.2; // front plane, floor heights
const C0 = 10.4, C1 = 20.7, C2 = 33;
// --- coin pile sprite (peak at top-centre) ---
const PW = 1500, PH = 1000, pile = createCanvas(PW, PH), pg = pile.getContext('2d');
{
  const prof = x => { const u = Math.abs(x - PW / 2) / (PW / 2); return PH - 8 - (PH - 60) * Math.pow(Math.max(0, 1 - Math.pow(u, 1.25)), 1.15) * (1 + .03 * Math.sin(x * .021) + .02 * Math.sin(x * .053)); };
  const path = (dx, sy) => { pg.beginPath(); pg.moveTo(0, PH); for (let x = 0; x <= PW; x += 10) pg.lineTo(x + dx * (1 - Math.abs(x - PW / 2) / (PW / 2)), PH - (PH - prof(x)) * sy); pg.lineTo(PW, PH); pg.closePath(); };
  path(0, 1); pg.fillStyle = '#8a5a0c'; pg.fill(); pg.save(); pg.clip();
  for (let i = 0; i < 700; i++) { const x = hash(i) * PW, y = PH - hash(i + .3) * PH; pg.fillStyle = ['#a87213', '#c08a1c', '#6f4708'][i % 3]; pg.beginPath(); pg.ellipse(x, y, 17, 9, hash(i + .7) * 3, 0, 7); pg.fill(); } pg.restore();
  path(-20, .93); const gr = pg.createLinearGradient(0, 60, 0, PH); gr.addColorStop(0, '#ffe45c'); gr.addColorStop(.45, '#ffc42a'); gr.addColorStop(1, '#d9780c'); pg.fillStyle = gr; pg.fill(); pg.save(); pg.clip();
  for (let i = 0; i < 1700; i++) {
    const x = hash(i + .11) * PW, y = PH - hash(i + .41) * PH, a = hash(i + .77) * 3, w = 9 + 7 * hash(i + .2), dk = y / PH;
    pg.fillStyle = mix('#8f5a08', '#7a3f04', dk); pg.beginPath(); pg.ellipse(x + 1.5, y + 3, 19, w, a, 0, 7); pg.fill();
    pg.fillStyle = mix(['#fff08a', '#ffd84a', '#ffc21f', '#ffe36b'][i % 4], '#e58a10', dk * .75); pg.beginPath(); pg.ellipse(x, y, 18, w - 1, a, 0, 7); pg.fill();
    pg.strokeStyle = rgba('#a8660a', .55); pg.lineWidth = 1.6; pg.beginPath(); pg.ellipse(x, y, 12, (w - 1) * .65, a, 0, 7); pg.stroke();
  } pg.restore();
}
function drawPile(x, y, z, w, h, t, sd = 0) {
  const p = pr(x, y, z), s = p[2]; g.drawImage(pile, p[0] - w * s / 2, p[1] - h * s, w * s, h * s);
  for (let i = 0; i < 7; i++) { const u = hash(sd + i * 3.1) * 1.2 - .6, v = hash(sd + i * 7.7) * .75 * (1 - Math.abs(u) * 1.35), k = Math.max(0, Math.sin(t * 2.6 + i * 2.1 + sd)) ** 6; star(p[0] + u * w * s / 2, p[1] - v * h * s, .22 * s * k * Math.min(1, w / 3)); }
}
function star(x, y, r) { if (r < 1) return; g.fillStyle = '#fffbe0'; g.beginPath(); for (let i = 0; i < 8; i++) { const a = i * PI / 4, q = i % 2 ? r * .16 : r; g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } g.closePath(); g.fill(); }

// --- glass tube along a 3D path with coins travelling through it ---
function pathAt(P, d) { for (let i = 1; i < P.length; i++) { const L = Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1], P[i][2] - P[i - 1][2]); if (d <= L) { const u = d / L; return P[i].map((v, k) => lerp(P[i - 1][k], v, u)); } d -= L; } return null; }
const plen = P => P.slice(1).reduce((s, p, i) => s + Math.hypot(p[0] - P[i][0], p[1] - P[i][1], p[2] - P[i][2]), 0);
export function tube(P, w, fog = 0) {
  const q = P.map(p => pr(...p)), s = q[0][2], c = mix('#8ea6c8', '#0a0e16', fog); if (q.every(p => p[0] < -60) || q.every(p => p[0] > W + 60)) return;
  g.lineCap = 'butt'; g.lineJoin = 'round'; const st = (dx, col, lw) => { g.beginPath(); q.forEach((p, i) => i ? g.lineTo(p[0] + dx, p[1]) : g.moveTo(p[0] + dx, p[1])); g.strokeStyle = col; g.lineWidth = lw; g.stroke(); };
  st(0, rgba(c, .5), w * s); st(0, rgba(mix('#1a2130', '#070a10', fog), .8), w * s * .86); st(-w * s * .27, rgba(c, .3), w * s * .1);
}
function flow(P, r, t, o) { // coins enter the path at rate `n`/s with speed v while on(tEnter) is true; `drop` = free fall height after the end
  const L = plen(P), v = o.v || 3, n = o.n || 2, tot = L / v + (o.drop ? Math.sqrt(o.drop / 5) : 0), k1 = Math.floor((t - (o.ph || 0)) * n);
  for (let k = k1; k > k1 - tot * n - 1; k--) {
    const te = k / n + (o.ph || 0), a = t - te; if (a < 0 || !o.on(te)) continue; const d = a * v;
    if (d < L) { const p = pathAt(P, d); if (p) coin(p, r, a * 7 + k, o.lit ?? 1); }
    else if (o.drop) { const b = (d - L) / v, e = P[P.length - 1], y = 5 * b * b; if (y < o.drop) coin([e[0] + (hash(k) - .5) * .5 * b + (o.vx || 0) * b, e[1] - y, e[2]], r, a * 9 + k); }
  }
}

// ---------------- employees ----------------
const R = 1.28, CY = 1.42, ROWS = 11;
const upOn = te => te < 10.2 || te > 17.9;
const wheelStop = 16.1;
export function heroSpin(t) { const w = 3.1 / R; if (t < wheelStop) return t * w; const u = Math.min(t - wheelStop, .9); return (wheelStop + u - u * u / 1.8) * w; }
const GRAB = 16.8;
const P_IN = pose({ sR: 1.15, eR: .55, aR: 0, sL: .1, eL: .4, neck: .45, lean: .06 });
const P_UP = pose({ sR: 1.0, eR: 1.25, aR: 0, sL: .05, eL: .25, neck: .3, lean: .02 });
const P_REACH = pose({ sR: 1.9, eR: .35, aR: 0, sL: .1, eL: .35, neck: -.3, lean: -.03 });
const P_STAND = pose({ eL: .25, eR: .25 });
const P_FIST = pose({ sR: .55, eR: 1.75, aR: 0, sL: .05, eL: .3, neck: .05, lean: .04 });
export function heroAt(t) {
  if (t < wheelStop) return { x: 0, z: 0, y: .16, yaw: 0, q: runPose(t * 6.1, .82), run: 1 };
  const base = poseKeys(t, [[wheelStop, runPose(wheelStop * 6.1, .82)], [16.5, P_REACH], [16.8, P_REACH], [17.3, P_IN], [18.1, P_IN], [18.6, P_UP], [19.0, P_UP], [19.4, P_FIST]]);
  if (t < 19.5) return { x: 0, z: 0, y: .16, yaw: 0, q: base, run: 0 };
  const u = t - 19.5, x = u < .6 ? 1.0 * u * u : .36 + (u - .6) * 1.75, k = sseg(t, 19.5, 20), w = walkPose(2 + x * 4.3, 1); w.sR = lerp(w.sR, .5, .8); w.eR = 1.7; w.neck = .02;
  return { x, z: -1.45 * sseg(t, 19.5, 20.4), y: lerp(.16, 0, sseg(t, 19.7, 20.2)), yaw: -.55 * Math.sin(PI * seg(t, 19.5, 20.5)), q: mixPose(base, w, k), run: 0 };
}
function wheelFace(x, y, z, rot, r, col, lw, spokes) {
  const c = pr(x, y, z), Rr = r * c[2]; g.strokeStyle = col; g.lineWidth = lw * c[2]; g.beginPath(); g.arc(c[0], c[1], Rr, 0, 7); g.stroke();
  if (spokes) { g.lineWidth = lw * c[2] * .55; g.beginPath(); for (let i = 0; i < 6; i++) { const a = rot + i * PI / 3; g.moveTo(c[0], c[1]); g.lineTo(c[0] + Math.cos(a) * Rr, c[1] + Math.sin(a) * Rr); } g.stroke(); g.fillStyle = col; g.beginPath(); g.arc(c[0], c[1], .11 * c[2], 0, 7); g.fill(); }
}
function station(cx, z, row, id, t, hero) {
  const fog = clamp(row / ROWS * 1.05 + (hero ? 0 : .06)), c = pr(cx, 1.4, z); if (c[0] < -c[2] * 1.7 || c[0] > W + c[2] * 1.7) return;
  const F = '#0a101b', ste = mix(hero ? '#9aa6cc' : '#6c78a0', F, fog), ph = hash(id) * 6.28, far = row > 6;
  // generator + tube
  const T = [[cx, 2.0, z + .75], [cx, 13, z + .75]];
  box(cx - .42, cx + .42, 0, 2.0, z + .55, z + 1.0, { front: mix('#2b3247', F, fog), side: mix('#1b2130', F, fog), top: mix('#3d4663', F, fog), edge: mix('#4d587c', F, fog) });
  tube(T, .28, fog * .85); if (hero && t < 24) { const b = pr(cx, 2.1, z + .75), a = pr(cx, 12, z + .75); g.save(); g.globalCompositeOperation = 'lighter'; const gr = g.createLinearGradient(0, b[1], 0, a[1]); gr.addColorStop(0, 'rgba(150,180,255,.2)'); gr.addColorStop(1, 'rgba(150,180,255,0)'); g.fillStyle = gr; g.fillRect(b[0] - .17 * b[2], a[1], .34 * b[2], b[1] - a[1]); g.restore(); }
  flow(T, far ? .1 : .115, t, { v: 3.1, n: hero ? 2.4 : 1.9, ph: hash(id + .4), on: te => hero ? te < 10.2 : upOn(te), lit: 1 - fog * .45 });
  if (hero ? t < 10.4 : upOn(t)) glow3([cx, 2.3, z + .75], .8, '#ffc23a', .3 * (1 - fog * .7));
  // the single wage coin coming down
  const dn = t - (14.55 + hash(id + .9) * .35 + row * .02), y = 11.5 - dn * 4.3; if (dn > 0 && y > 2.2) { glow3([cx, y, z + .6], .75, '#ffd36a', .85 * (1 - fog * .6)); coin([cx, y, z + .6], .12, dn * 8); }
  // wheel
  const spin = hero ? heroSpin(t) : t * 2.4 + ph; if (!far) wheelFace(cx, CY, z + .32, spin, R, ste, .05, true);
  else wheelFace(cx, CY, z + .2, spin, R, ste, .05, true);
  if (row < 5) { const n = 18; g.lineCap = 'butt'; for (let i = 0; i < n; i++) { const a = spin + i * 2 * PI / n, X = cx + Math.cos(a) * R, Y = CY - Math.sin(a) * R; line3([X, Y, z + .32], [X, Y, z - .32], mix(ste, F, .25), .035 * c[2]); } }
  const hz = hero ? heroAt(t) : null;
  const P = hero ? PAL.heroDim : palMix(PAL.crowd, F, fog * .9);
  if (hero) { if (hz.z > -.3) drawHero(hz, t); }
  else figure(skeleton([cx, 0, z], 0, runPose(t * 6 + ph, .8), 1, .16), P);
  if (row < 5) wheelFace(cx, CY, z - .32, spin, R, ste, .06, false);
  // stand
  g.lineCap = 'round'; for (const s of [-1, 1]) line3([cx, CY, z + .36], [cx + s * .95, 0, z + .36], mix('#3a4360', F, fog), .07 * c[2]);
}
function steam(t) { // vents breathing between the rows
  for (let v = 0; v < 4; v++) for (let i = 0; i < 9; i++) { const a = (t * .55 + i / 9 + v * .23) % 1, x = [-4.4, 1.6, 4.9, 8.2][v], p = pr(x + (hash(v * 9 + i) - .5) * .5 + a * .7, .2 + a * 3.6, -.7), r = (.18 + a * .75) * p[2]; const q = g.createRadialGradient(p[0], p[1], 0, p[0], p[1], r); q.addColorStop(0, `rgba(150,172,215,${.13 * Math.sin(a * PI)})`); q.addColorStop(1, 'rgba(150,172,215,0)'); g.fillStyle = q; g.fillRect(p[0] - r, p[1] - r, 2 * r, 2 * r); }
}
function foreground() { // out-of-focus pipes sliding past the lens
  for (let i = -3; i <= 4; i++) { const x = 1.98 + i * 4.0, p = pr(x, 0, -4.6); if (E.toCam([x, 0, -4.6])[2] < .7) continue; const w = .34 * p[2]; if (p[0] < -w || p[0] > W + w) continue; const q = g.createLinearGradient(p[0] - w, 0, p[0] + w, 0); q.addColorStop(0, 'rgba(2,4,8,0)'); q.addColorStop(.3, 'rgba(3,5,10,.93)'); q.addColorStop(.55, 'rgba(22,30,48,.95)'); q.addColorStop(.7, 'rgba(3,5,10,.93)'); q.addColorStop(1, 'rgba(2,4,8,0)'); g.fillStyle = q; g.fillRect(p[0] - w, 0, 2 * w, H); }
}
export function drawHero(h, t, pal = PAL.heroDim) {
  const sp = h.run ? 3.4 : (h.x > .05 ? 1.7 : .5), sk = skeleton([h.x, 0, h.z], h.yaw, h.q, 1, h.y), c = pr(h.x, 0, h.z);
  g.fillStyle = 'rgba(0,0,0,.35)'; g.beginPath(); g.ellipse(c[0], c[1], .5 * c[2], .09 * c[2], 0, 0, 7); g.fill();
  const hd = sk.AR[2], hasCoin = t >= GRAB; const before = hasCoin && t < 19.3;
  figure(sk, pal, { scarf: { wind: [-sp * Math.cos(h.yaw), 0, -sp * Math.sin(h.yaw)], t } });
  if (before) { const p = [hd[0] + .07, hd[1] + .06, hd[2] - .06]; glow3(p, .8, '#ffcf55', .75); coin(p, .12, t * 1.2); }
  if (t > 16.1 && t < GRAB) { const u = seg(t, 16.35, GRAB); if (u > 0) { const p = [lerp(0, hd[0] + .05, u), lerp(3, hd[1] + .06, u * u), lerp(.5, hd[2] - .06, u)]; glow3(p, .8, '#ffcf55', .9); coin(p, .12, t * 9); } }
}
function clipOpen(y0, y1) { const a = pr(-60, y1, FZ), b = pr(60, y0, FZ); g.save(); g.beginPath(); g.rect(0, a[1], W, b[1] - a[1]); g.clip(); return b[1] > 0 && a[1] < H; }
function room(y0, y1, zb, wall, floorA, floorB) {
  const a = pr(0, y1, zb), b = pr(0, y0, zb), f = pr(0, y0, FZ); let gr = g.createLinearGradient(0, a[1], 0, b[1]); gr.addColorStop(0, '#030407'); gr.addColorStop(1, wall); g.fillStyle = gr; g.fillRect(0, a[1] - 400, W, b[1] - a[1] + 400);
  gr = g.createLinearGradient(0, b[1], 0, Math.max(f[1], b[1] + 1)); gr.addColorStop(0, floorB); gr.addColorStop(1, floorA); g.fillStyle = gr; g.fillRect(0, b[1], W, H * 2);
}
function employees(t, redK) {
  if (!clipOpen(0, C0)) { g.restore(); return; }
  room(0, C0, 28, '#0f1724', '#2a3142', '#0c121c');
  g.fillStyle = '#05070c'; for (let i = 0; i < 9; i++) { const z = 24 - i * 3; const a = pr(0, 9.9, z), b = pr(0, 10.2, z); g.fillRect(0, b[1], W, a[1] - b[1]); }
  for (let row = ROWS; row >= 0; row--) {
    const z = row * 2.35; if (E.toCam([0, 0, z])[2] < .8) continue;
    if (row % 2 === 0 && row > 0) for (let i = -3; i <= 3; i++) { const p = pr(i * 5.2 + 2, 9.3, z), a = (1 - row / ROWS) * .8 + .2; glow(p[0], p[1], 1.9 * p[2], '#7fa3d8', .17 * a); g.fillStyle = rgba('#dbe8ff', a); g.beginPath(); g.ellipse(p[0], p[1], .55 * p[2], .07 * p[2], 0, 0, 7); g.fill(); cone(p[0], p[1], .5 * p[2], 1.9 * p[2], 6.5 * p[2], '#9dbdf2', .11 * a); }
    const off = row % 2 ? 1.6 : 0, n = Math.ceil(3 + row * .75), cxCam = Math.round(E.cam.p[0] / 3.2);
    const ids = []; for (let i = -n - 1; i <= n + 1; i++) ids.push(i + cxCam); ids.sort((a, b) => Math.abs(b - cxCam) - Math.abs(a - cxCam));
    for (const i of ids) station(i * 3.2 + off, z, row, row * 57 + i + 9, t, row === 0 && i === 0);
    g.fillStyle = 'rgba(16,26,44,.10)'; if (row > 0) g.fillRect(0, 0, W, H);
  }
  reflect(pr(0, .12, -.3)[1], 620, .30, 3);
  // key light on the hero
  const hp = heroAt(t); if (hp.z > -2) { const a = pr(hp.x, 0, hp.z - .4); g.save(); g.globalCompositeOperation = 'lighter'; g.translate(a[0], a[1]); g.scale(1, .2); glowLocal(2.4 * a[2], '#8fa6d8', .28); g.restore(); }
  steam(t); if (hp.z <= -.3) drawHero(hp, t, { ...PAL.heroDim, rim: redK > .1 ? mix('#c4ccff', '#ff3a48', redK) : undefined }); foreground();
  if (redK > 0) { g.save(); g.globalCompositeOperation = 'lighter'; const gr = g.createLinearGradient(W, 0, W * .2, 0); gr.addColorStop(0, rgba('#c0101c', .55 * redK)); gr.addColorStop(1, 'rgba(192,16,28,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, H); g.restore(); }
  g.restore();
}
function glowLocal(r, col, a) { const gr = g.createRadialGradient(0, 0, 0, 0, 0, r); gr.addColorStop(0, rgba(col, a)); gr.addColorStop(1, rgba(col, 0)); g.fillStyle = gr; g.fillRect(-r, -r, 2 * r, 2 * r); }
const arc = (x0, x1, yB, yT, z, yE) => { const P = [[x0, yB, z]], r = Math.abs(x1 - x0) / 2, c = (x0 + x1) / 2, s = Math.sign(x1 - x0); P.push([x0, yT, z]); for (let i = 1; i < 12; i++) { const a = PI - i * PI / 12; P.push([c + Math.cos(a) * r * s, yT + Math.sin(a) * r, z]); } P.push([x1, yT, z], [x1, yE, z]); return P; };

// ---------------- management ----------------
const mgrOn = te => te < 11.2;
const DN1 = 12.7; // coins from the CEO reach the hopper
function managers(t) {
  if (!clipOpen(L1, C1)) { g.restore(); return; }
  room(L1, C1, 9, '#251f2a', '#4a3b34', '#1b151a');
  const y = L1; for (let i = -4; i <= 4; i++) line3([i * 1.9, y, 8.9], [i * 1.9, C1, 8.9], 'rgba(160,120,80,.16)', 2);
  screens(t, y);
  for (const x of [-3.4, 0, 3.4]) { const p = pr(x, y + 7.2, 5); glow(p[0], p[1], 3.4 * p[2], '#e8b070', .20); g.fillStyle = '#ffe9c4'; g.beginPath(); g.ellipse(p[0], p[1], .5 * p[2], .07 * p[2], 0, 0, 7); g.fill(); line3([x, y + 7.2, 5], [x, C1, 5], '#57483c', 3); cone(p[0], p[1], .45 * p[2], 2.1 * p[2], 6.6 * p[2], '#f0bd7c', .13); }
  // through-pipes to the CEO
  for (const x of [-3.0, -2.3, 2.3, 3.0]) { const T = [[x, y - 1, 6.5], [x, C1 + 1, 6.5]]; tube(T, .34, .25); flow(T, .12, t, { v: 3.2, n: 2.3, ph: hash(x), on: mgrOn }); }
  // centre: glass pipe + hopper fed from above
  tube([[0, y + 4.6, 3.4], [0, C1 + 1, 3.4]], .42, 0);
  const seat = (x, z, dir, k) => {
    const f = dir > 0 ? 0 : PI, dx = x + dir * 1.25, fog = clamp(z / 11), T = arc(dx + dir * .95, dx + dir * .05, y - .5, y + 3.0 + k * .12, z + .25, y + 2.7 + k * .12);
    tube(T, .27, fog * .7); flow(T, .1, t, { v: 3, n: 2.6, ph: hash(k), on: mgrOn, drop: 1.0 });
    box(x - .33, x + .33, y + .1, y + .55, z - .3, z + .3, { front: '#17131a', side: '#100d13', top: '#2a2230' }); box(x - dir * .42 - .08, x - dir * .42 + .08, y + .1, y + 1.75, z - .3, z + .3, { front: '#1d1721', side: '#120e15', top: '#2a2230', edge: '#3a2f3f' });
    const gr = Math.max(0, Math.sin(clamp((t - DN1 - .35 - k * .09) / .85) * PI)), idle = .08 * Math.sin(t * 5 + k * 2);
    let q = pose({ lean: -.05, neck: .1, hL: 1.5, kL: 1.45, hR: 1.42, kR: 1.4, sL: .9 + idle, eL: .75, sR: .8 - idle, eR: .85 }); q = mixPose(q, pose({ ...q, lean: .32, sL: 1.75, eL: .1, sR: 1.6, eR: .15, neck: .15 }), gr);
    const sk = skeleton([x, y + .66, z], f, q, 1.02); figure(sk, palMix(PAL.mgr, '#150f16', fog * .55));
    box(dx - .75, dx + .75, y + .92, y + 1.02, z - .55, z + .45, { front: '#5a3a26', side: '#38241a', top: mix('#6d4932', '#241a18', fog), edge: '#8a6242' }); box(dx + dir * .3 - .3, dx + dir * .3 + .3, y, y + .92, z - .3, z + .3, { front: '#2c1e18', side: '#1e1511', top: '#222' });
    drawPile(dx + dir * .08, y + 1.02, z - .1, 1.15, .85 + .05 * k, t, k); if (gr > 0) for (const h of [sk.AL[2], sk.AR[2]]) if (t > DN1 + .75 + k * .09) coin([h[0], h[1] + .08, h[2] - .08], .1, k);
  };
  seat(-3.35, 4.4, 1, 0); seat(3.35, 4.4, -1, 1);
  { const b = pr(0, y, 1.6)[1]; reflect(b, 420, .16, 4); } hopper(t, y); seat(-2.75, 1.5, 1, 2); seat(2.75, 1.5, -1, 3);
  g.restore();
}
function screens(t, y) { // wall monitors: profit only ever goes up
  for (const [x, sd] of [[-3.75, 1], [3.75, 2], [0, 3]]) { const a = pr(x - 1.35, y + 6.1, 8.8), b = pr(x + 1.35, y + 4.2, 8.8), w = b[0] - a[0], h = b[1] - a[1]; glow((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, w * 1.1, '#2f8f7a', .14); g.fillStyle = '#071412'; g.strokeStyle = '#4b5a58'; g.lineWidth = 4; g.beginPath(); g.roundRect(a[0], a[1], w, h, 8); g.fill(); g.stroke(); g.save(); g.clip();
    g.strokeStyle = 'rgba(90,200,170,.16)'; g.lineWidth = 1.5; for (let i = 1; i < 6; i++) { g.beginPath(); g.moveTo(a[0], a[1] + h * i / 6); g.lineTo(b[0], a[1] + h * i / 6); g.moveTo(a[0] + w * i / 6, a[1]); g.lineTo(a[0] + w * i / 6, b[1]); g.stroke(); }
    if (sd === 2) for (let i = 0; i < 8; i++) { const v = .12 + .085 * i + .06 * Math.sin(t * 3 + i * 1.7); g.fillStyle = i > 5 ? '#ffce4a' : '#3fbf98'; g.fillRect(a[0] + w * (.07 + i * .11), b[1] - h * v, w * .075, h * v); }
    else { g.strokeStyle = sd === 1 ? '#54e0b0' : '#ffce4a'; g.lineWidth = 5; g.lineJoin = 'round'; g.beginPath(); for (let i = 0; i <= 22; i++) { const u = i / 22, v = .12 + .66 * u ** 1.5 + .1 * Math.sin(i * 1.3 + Math.floor(i + t * 5) * 2.1 + sd) * .55; g.lineTo(a[0] + w * u, b[1] - h * v); } g.stroke(); }
    g.restore(); }
}
function hopper(t, y) {
  const z = 2.6, c = pr(0, y + 3.4, z), s = c[2]; g.fillStyle = 'rgba(150,175,215,.12)'; g.strokeStyle = 'rgba(190,210,240,.75)'; g.lineWidth = 3;
  // falling handful -> most is taken, one line drips through
  for (let i = 0; i < 16; i++) {
    const t0 = DN1 - .55 + i * .035, yT = y + 9 - (t - t0) * 9; if (t < t0) continue; const rest = y + 2.75 + (i % 5) * .14 + Math.floor(i / 5) * .13, X = ((i * 7) % 5 - 2) * (.09 + .05 * Math.floor(i / 5));
    if (yT > rest) coin([X * .5, yT, z], .11, t * 9 + i); else if (i < 13) { const take = DN1 + .45 + (i % 4) * .09 + i * .02, u = seg(t, take, take + .28); if (u < 1) { const sd = i % 2 ? 1 : -1; coin([lerp(X, sd * 1.7, u), lerp(rest, y + 2, u) + Math.sin(u * PI) * .5, z - u * .5], .11, i + t * 8 * u); } }
    else if (t < DN1 + 1.1) coin([X * .3, y + 2.7 + (i - 13) * .13, z], .11, i);
  }
  const f = t - DN1 - 1.1; if (f > 0) { for (let i = 0; i < 3; i++) { const Y = y + 2.6 - (f - i * .12) * 5; if (Y > y - .5 && f > i * .12) { coin([0, Y, z], .11, f * 9); glow3([0, Y, z], .5, '#ffcf55', .6); } } }
  g.beginPath(); g.moveTo(c[0] - .85 * s, c[1] - .65 * s); g.lineTo(c[0] + .85 * s, c[1] - .65 * s); g.lineTo(c[0] + .17 * s, c[1] + .75 * s); g.lineTo(c[0] - .17 * s, c[1] + .75 * s); g.closePath(); g.fill(); g.stroke();
  tube([[0, y + 2.65, z], [0, y - .5, z]], .3, 0);
}
// ---------------- CEO ----------------
const ceoOn = te => te < 11.0;
const TOSS = 11.35;
function ceo(t) {
  if (!clipOpen(L2, C2)) { g.restore(); return; }
  room(L2, C2, 9, '#2b1c33', '#5b3d57', '#1d1226');
  const y = L2; for (let i = -3; i <= 3; i++) { const p = pr(i * 2.6, y, 8.9), q = pr(i * 2.6, y + 9.4, 8.9); } skyline(t, y);
  chandelier(t, y); { const p = pr(0, y + 5, 7); glow(p[0], p[1], 6 * p[2], '#c98a3a', .25); }
  const T = [arc(-3.5, -1.5, y - 1, y + 6.2, 4.6, y + 6.0), arc(3.5, 1.5, y - 1, y + 6.2, 4.6, y + 6.0), arc(-2.9, -2.2, y - 1, y + 4.2, 3.2, y + 4.0), arc(2.9, 2.2, y - 1, y + 4.2, 3.2, y + 4.0)];
  T.forEach((P, i) => { tube(P, .36, .1); flow(P, .13, t, { v: 3.8, n: 4.2, ph: i * .17, on: ceoOn, drop: [3.4, 3.4, 3.0, 3.0][i] }); });
  { const p = pr(0, y + 5.4, 4); rays(p[0], p[1], 900, 16, t * .12, '#ffcf6a', .09); }
  // mountain and throne
  drawPile(0, y - .02, 3.6, 7.6, 4.0 + .12 * seg(t, 8, 11), t, 31);
  const yT = y + 3.15, z = 3.0;
  const c = pr(-.12, yT, z), s = c[2] * 1.4; // throne back
  g.fillStyle = '#5c1424'; g.strokeStyle = '#d6a033'; g.lineWidth = .07 * s; g.beginPath(); g.moveTo(c[0] - .1 * s, c[1] + .3 * s); g.lineTo(c[0] - .1 * s, c[1] - 1.75 * s); g.quadraticCurveTo(c[0] + .42 * s, c[1] - 2.45 * s, c[0] + .94 * s, c[1] - 1.75 * s); g.lineTo(c[0] + .94 * s, c[1] + .3 * s); g.closePath(); g.fill(); g.stroke();
  g.fillStyle = '#ffd34a'; for (const dx of [-.1, .42, .94]) { g.beginPath(); g.arc(c[0] + dx * s, c[1] - (dx === .42 ? 2.17 : 1.8) * s, .1 * s, 0, 7); g.fill(); }
  box(-.42, 1.32, yT - .5, yT + .38, z - .4, z + .4, { front: '#7a1c30', side: '#4a0f1c', top: '#97283f', edge: '#d6a033' });
  const idle = Math.sin(t * 2.2) * .07, sit = pose({ lean: -.16, neck: .14 + idle * .5, hL: 1.45, kL: 1.15, hR: 1.35, kR: 1.05, sL: .55 + idle, eL: 1.4, sR: .5, eR: 1.3 + idle });
  const q = poseKeys(t, [[10.7, sit], [11.05, pose({ ...sit, sR: .3, eR: .5, lean: .12 })], [TOSS - .1, pose({ ...sit, sR: 1.0, eR: 1.6 })], [TOSS + .12, pose({ ...sit, sR: 1.7, eR: .1, lean: .05 })], [11.9, pose({ ...sit, sR: 1.4, eR: .2 })], [12.4, sit]]);
  const sk = skeleton([.45, yT + .58, z - .1], PI, q, 1.55); figure(sk, { ...PAL.ceo, rim: '#e0a848' }); cigar(t, sk);
  if (t > 11 && t < TOSS) { const h = sk.AR[2]; for (let i = 0; i < 5; i++) coin([h[0] - .05 + (i % 3) * .07, h[1] + .08 + (i % 2) * .07, h[2] - .1], .1, i); }
  drawPile(-1.9, y - .1, 1.6, 3.6, 1.5, t, 77); drawPile(2.3, y - .1, 1.4, 3.4, 1.7, t, 55);
  reflect(pr(0, y, 1.1)[1], 520, .3, 4);
  // small drain
  const f = pr(-.1, y + .95, -.2), k = f[2]; const gr = g.createLinearGradient(f[0] - .6 * k, 0, f[0] + .6 * k, 0); gr.addColorStop(0, '#6d5a35'); gr.addColorStop(.4, '#c9ab64'); gr.addColorStop(1, '#4c3d22');
  for (let i = 0; i < 9; i++) { const u = seg(t, TOSS + i * .04, TOSS + .62 + i * .04); if (u > 0 && u < 1) { const h = [-.95, yT + 1.7, z - .5]; coin([lerp(h[0], -.1 + (i % 3 - 1) * .15, u), lerp(h[1], y + 1.0, u) + Math.sin(u * PI) * 1.3, lerp(h[2], -.2, u)], .11, u * 12 + i); } }
  g.fillStyle = gr; g.strokeStyle = '#0a0806'; g.lineWidth = 3; g.beginPath(); g.moveTo(f[0] - .55 * k, f[1]); g.lineTo(f[0] + .55 * k, f[1]); g.lineTo(f[0] + .13 * k, f[1] + .62 * k); g.lineTo(f[0] + .13 * k, f[1] + 1.1 * k); g.lineTo(f[0] - .13 * k, f[1] + 1.1 * k); g.lineTo(f[0] - .13 * k, f[1] + .62 * k); g.closePath(); g.fill(); g.stroke(); g.fillStyle = '#f0c95a'; g.fillRect(f[0] - .6 * k, f[1] - .05 * k, 1.2 * k, .09 * k);
  g.restore();
}
const SKY = Array.from({ length: 46 }, (_, i) => [hash(i + .6) * 20 - 10, .55 + hash(i + .1) * 1.0, 1.4 + hash(i + .2) ** 2 * 5.2, i]);
function skyline(t, y) { // floor-to-ceiling windows over the night city
  const a = pr(-7.6, y + 8.6, 8.9), b = pr(7.6, y + .9, 8.9), s = a[2]; g.save(); g.beginPath(); g.rect(a[0], a[1], b[0] - a[0], b[1] - a[1]); g.clip();
  const q = g.createLinearGradient(0, a[1], 0, b[1]); q.addColorStop(0, '#0b1030'); q.addColorStop(.55, '#33265c'); q.addColorStop(1, '#8a4a63'); g.fillStyle = q; g.fillRect(a[0], a[1], b[0] - a[0], b[1] - a[1]);
  for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(255,255,255,${.6 * hash(i) * (.6 + .4 * Math.sin(t * 2 + i))})`; g.fillRect(hash(i + .2) * W, a[1] + hash(i + .4) * (b[1] - a[1]) * .5, 2.5, 2.5); }
  { const m = pr(-2.7, y + 7.6, 8.9); glow(m[0], m[1], 2.4 * s, '#c9d4ff', .4); g.fillStyle = '#f2f0ff'; g.beginPath(); g.arc(m[0], m[1], .5 * s, 0, 7); g.fill(); }
  for (const lay of [0, 1]) for (const [x, w, h, i] of SKY) { if (i % 2 !== lay) continue; const p = pr(x, y + .9, 8.9), W_ = w * s, H_ = h * s * (lay ? .72 : 1); g.fillStyle = lay ? '#140f24' : '#241a3d'; g.fillRect(p[0] - W_ / 2, p[1] - H_, W_, H_); const nx = Math.max(2, Math.floor(w * 4)), ny = Math.floor(H_ / s * 4); for (let k = 0; k < nx * ny; k++) if (hash(i * 97 + k) > .62) { g.fillStyle = hash(i + k * .7) > .3 ? 'rgba(255,205,120,.75)' : 'rgba(150,190,255,.6)'; g.fillRect(p[0] - W_ / 2 + ((k % nx) + .3) * W_ / nx, p[1] - H_ + (Math.floor(k / nx) + .3) * H_ / ny, W_ / nx * .4, H_ / ny * .42); } }
  g.fillStyle = 'rgba(12,6,16,.38)'; g.fillRect(a[0], a[1], b[0] - a[0], b[1] - a[1]); g.restore();
  for (let i = -3; i <= 3; i++) { const p = pr(i * 2.2, y, 8.8), w = (i % 3 === 0 ? .22 : .09) * s, r = g.createLinearGradient(p[0] - w, 0, p[0] + w, 0); r.addColorStop(0, '#3a2414'); r.addColorStop(.4, '#c08a3c'); r.addColorStop(1, '#2a180c'); g.fillStyle = r; g.fillRect(p[0] - w, a[1] - 40, 2 * w, p[1] - a[1] + 40); } g.fillStyle = '#7a5426'; g.fillRect(a[0], a[1] - 12, b[0] - a[0], 14); g.fillRect(a[0], b[1], b[0] - a[0], 10);
}
function chandelier(t, y) { const c = pr(0, y + 8.15, 5), s = c[2]; glow(c[0], c[1] + .3 * s, 3.4 * s, '#ffcf80', .5); g.strokeStyle = '#c8963e'; g.lineWidth = .06 * s; for (const [r, d] of [[1.5, .5], [.95, 0], [.45, -.45]]) { g.beginPath(); g.ellipse(c[0], c[1] + d * s, r * s, .16 * s, 0, 0, 7); g.stroke(); const n = Math.round(r * 10); for (let i = 0; i < n; i++) { const a = i / n * 2 * PI + t * .1, x = c[0] + Math.cos(a) * r * s, Y = c[1] + d * s + Math.sin(a) * .16 * s, k = .75 + .25 * Math.sin(t * 6 + i * 2); g.fillStyle = `rgba(255,244,205,${k})`; g.beginPath(); g.ellipse(x, Y - .07 * s, .045 * s, .085 * s, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(190,215,255,.5)'; g.beginPath(); g.moveTo(x - .03 * s, Y); g.lineTo(x + .03 * s, Y); g.lineTo(x, Y + .2 * s); g.fill(); } } g.beginPath(); g.moveTo(c[0], c[1] - .5 * s); g.lineTo(c[0], c[1] - 4 * s); g.stroke(); }
function cigar(t, sk) { const h = sk.AL[2], p = pr(h[0] - .05, h[1] + .06, h[2] - .1), s = p[2]; g.lineCap = 'round'; g.strokeStyle = '#6b3d20'; g.lineWidth = .06 * s; g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(p[0] - .26 * s, p[1] - .1 * s); g.stroke(); const e = [p[0] - .28 * s, p[1] - .11 * s]; glow(e[0], e[1], .3 * s, '#ff7a2a', .6 + .3 * Math.sin(t * 5)); g.fillStyle = '#ffb060'; g.beginPath(); g.arc(e[0], e[1], .035 * s, 0, 7); g.fill();
  for (let i = 0; i < 12; i++) { const a = (t * .33 + i / 12) % 1, x = e[0] + Math.sin(a * 7 + t) * .16 * s * a - a * .2 * s, y = e[1] - a * 1.9 * s, r = (.04 + a * .24) * s, q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, `rgba(225,215,235,${.3 * (1 - a)})`); q.addColorStop(1, 'rgba(225,215,235,0)'); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); } }
function slab(y0, y1) {
  const a = pr(0, y1, FZ), b = pr(0, y0, FZ); if (b[1] < 0 || a[1] > H) return; const gr = g.createLinearGradient(0, a[1], 0, b[1]); gr.addColorStop(0, '#1a2130'); gr.addColorStop(.12, '#0d121b'); gr.addColorStop(1, '#090c13'); g.fillStyle = gr; g.fillRect(0, a[1], W, b[1] - a[1]);
  g.fillStyle = '#39445e'; g.fillRect(0, a[1] - 2, W, 4); g.fillStyle = '#1b2333'; g.fillRect(0, b[1] - 2, W, 3); for (let i = -6; i <= 6; i++) { const p = pr(i * 1.35 + .4, y0, FZ); g.fillStyle = i % 3 ? 'rgba(80,95,130,.25)' : 'rgba(205,140,60,.4)'; g.fillRect(p[0], a[1] + 8, 3, b[1] - a[1] - 16); }
}
export function building(t, S) {
  g.fillStyle = '#04060a'; g.fillRect(0, 0, W, H);
  const h = heroAt(t);
  const ty = kf(t, [[0, 2.6], [1.8, 3.7], [4.0, 3.9], [4.75, L1 + 3.3], [7.7, L1 + 3.2], [8.4, L2 + 4.1], [10.8, L2 + 4.2], [11.3, L2 + 4.1], [12.0, L2 + 3.6], [12.65, L1 + 3.3], [13.9, L1 + 3.1], [14.6, 4.2], [15.9, 3.8], [17.2, 2.1], [18.3, 1.95], [19.6, 2.5], [21.6, 2.8]]);
  const d = kf(t, [[0, 7.2], [2.2, 10.4], [4.2, 10.4], [4.75, 8.9], [7.7, 8.2], [8.4, 10.0], [10.8, 9.2], [11.3, 8.6], [12.0, 9.2], [12.65, 8.7], [13.9, 8.1], [14.6, 10.6], [15.9, 9.6], [17.2, 5.3], [18.4, 4.9], [19.8, 7.6], [21.6, 7.4]]);
  const tx = t < 19.5 ? kf(t, [[0, .3], [3, 0], [16, 0], [17.4, .15]]) : lerp(.15, h.x + .8, sseg(t, 19.6, 20.6));
  const inF = 1 - Math.max(sseg(ty, 5, 9) , 0); look([tx, ty, 0], d, 0, -.2 * inF * (1 - .45 * sseg(t, 15.9, 17.2)), 1500);
  if (ty > 14) ceo(t); if (ty > 5 && ty < 25) managers(t); if (ty < 15) employees(t, sseg(t, 19.0, 21.5));
  slab(-6, 0); slab(C0, L1); slab(C1, L2);
}
export function buildingLabels(t, S) {
  for (const [s, y, a, b, n] of [[S.emp, 6.6, .4, 4.3, 1], [S.mgr, L1 + 6.75, 4.7, 7.9, 100], [S.ceo, L2 + 8.75, 8.3, 11.0, 1000000]]) { const al = Math.min(seg(t, a, a + .3), 1 - seg(t, b - .3, b)); if (al > 0) { const p = pr(0, y, 0); const Y = clamp(p[1], -400, H + 400); label(s, W / 2, Y, 80, al); const k = 1 - (1 - seg(t, a + .15, a + 1.5)) ** 3, v = Math.max(1, Math.round(n * k)).toLocaleString('en-US'); g.save(); g.globalAlpha = al; const txt = v + ' ' + (n > 1 ? S.coins : S.coin); g.font = '700 40px Inter'; const w = g.measureText(txt).width + 4 * txt.length; g.fillStyle = '#ffcb30'; g.strokeStyle = '#8a5a0c'; g.lineWidth = 4; g.beginPath(); g.arc(W / 2 - w / 2 - 10, Y + 76, 17, 0, 7); g.fill(); g.stroke(); g.restore(); g.save(); g.globalAlpha = al; g.font = '700 40px Inter'; g.letterSpacing = '4px'; g.textBaseline = 'middle'; g.shadowColor = 'rgba(0,0,0,.9)'; g.shadowBlur = 14 * SC; g.fillStyle = '#ffd86a'; g.fillText(txt, W / 2 - w / 2 + 20, Y + 77); g.restore(); } }
}

// ---------------- RISK door (21.6 - 24) ----------------
export function riskDoor(t, S) {
  const u = t - 21.6, open = smooth(seg(t, 22.75, 23.3)), dive = seg(t, 23.3, 24) ** 2;
  look([.15, lerp(2.5, 1.35, dive), 0], lerp(lerp(9.6, 7.6, smooth(u / 1.7)), .3, dive), 0, lerp(.03, 0, dive), 1500, [Math.sin(t * 40) * 2 * dive, 0]);
  g.fillStyle = '#0c1019'; g.fillRect(0, 0, W, H);
  const fl = t < 21.75 ? .4 : (hash(Math.floor(t * 24)) > .93 ? .55 : 1) * (.94 + .06 * Math.sin(t * 50));
  poly([[-14, 0, 0], [14, 0, 0], [14, 14, 0], [-14, 14, 0]], '#1a202d'); for (let i = -4; i < 5; i++) line3([i * 2.6 + 1.3, 0, 0], [i * 2.6 + 1.3, 12, 0], '#10141d', 5);
  for (const y of [5.9, 6.2]) line3([-14, y, -.1], [14, y, -.1], '#38425a', 12); poly([[2.6, 0, -.05], [3.5, 0, -.05], [3.5, 14, -.05], [2.6, 14, -.05]], '#252d3f', '#0a0d14', 3);
  poly([[-14, 0, 0], [14, 0, 0], [14, 0, -12], [-14, 0, -12]], '#1d2330');
  for (const x of [-3, -1, 1, 3]) line3([x, 0, 0], [x, 0, -8], '#151a25', 3);
  glow3([0, 4.35, -.3], 5.2, '#ff1f2d', .62 * fl); { const p = pr(0, .02, -1.2); g.save(); g.translate(p[0], p[1]); g.scale(1, .22); g.globalCompositeOperation = 'lighter'; glowLocal(3.4 * p[2], '#ff2433', .5 * fl); g.restore(); }
  // frame with hazard stripes
  const hw = .95, hh = 2.75, b = .27; g.save(); polyPath([[-hw - b, 0, -.06], [hw + b, 0, -.06], [hw + b, hh + b, -.06], [-hw - b, hh + b, -.06]]); g.fillStyle = '#ffb21a'; g.fill(); g.clip(); for (let i = -10; i < 24; i++) { const y = i * .32; poly([[-2, y - 2, -.06], [2, y + 2, -.06], [2, y + 2.16, -.06], [-2, y - 1.84, -.06]], '#15120d'); } g.restore();
  poly([[-hw, 0, -.07], [hw, 0, -.07], [hw, hh, -.07], [-hw, hh, -.07]], '#000000', '#0a0a0c', 6);
  // door leaf swings away on its left hinge
  const a = open * 1.95, cx = Math.cos(a), sz = Math.sin(a), D = (v, y) => [-hw + 2 * hw * v * cx, y, -.08 + 2 * hw * v * sz];
  if (open < .98) {
    g.save(); polyPath([[-hw, 0, -.07], [hw, 0, -.07], [hw, hh, -.07], [-hw, hh, -.07]]); g.clip();
    poly([D(0, 0), D(1, 0), D(1, hh), D(0, hh)], mix('#4a3440', '#0c090c', open), '#120c10', 4); poly([D(.1, .2), D(.9, .2), D(.9, hh - .2), D(.1, hh - .2)], null, 'rgba(255,110,110,.25)', 3); line3(D(.12, 1.2), D(.88, 1.2), '#e6c9cc', 12);
    for (const v of [.06, .94]) for (const y of [.12, hh / 2, hh - .12]) { const p = pr(...D(v, y)); g.fillStyle = '#c69aa0'; g.beginPath(); g.arc(p[0], p[1], 5, 0, 7); g.fill(); }
    g.restore();
  }
  if (open > 0) glow3([0, 1.4, 0], 1.6, '#203050', .25 * open);
  // sign
  const p = pr(0, 4.3, -.35), s = p[2], n = S.risk.length, fs = (n > 4 ? .84 : 1.12) * s; g.fillStyle = '#12080b'; g.strokeStyle = '#2f1218'; g.lineWidth = 5; const bw = 1.95 * s, bh = .72 * s; g.beginPath(); g.roundRect(p[0] - bw, p[1] - bh, 2 * bw, 2 * bh, .1 * s); g.fill(); g.stroke();
  g.save(); g.font = `800 ${fs}px Inter`; g.letterSpacing = `${fs * .06}px`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.shadowColor = '#ff1a2a'; g.globalAlpha = fl;
  for (const [bl, c, lw] of [[60, '#ff2030', .075], [25, '#ff3a45', .06], [0, '#ffd0cf', .022]]) { g.shadowBlur = bl * SC; g.strokeStyle = c; g.lineWidth = lw * s; g.strokeText(S.risk, p[0] + fs * .03, p[1] + fs * .03); } g.restore();
  reflect(pr(0, 0, -.1)[1], 900, .42, 3);
  { const e = (t * .9) % 1; for (let k = 0; k < 3; k++) { const t0 = [21.95, 22.55, 23.1][k], a = t - t0; if (a > 0 && a < .7) for (let i = 0; i < 16; i++) { const q = pr(1.7 + (hash(i + k * 20) - .2) * 1.6 * a, 4.7 + 1.2 * hash(i) * a - 5 * a * a, -.6 - hash(i + .4) * a), l = 10 * (1 - a / .7); g.strokeStyle = `rgba(255,${170 + 80 * hash(i)},110,${1 - a / .7})`; g.lineWidth = 3; g.beginPath(); g.moveTo(q[0], q[1]); g.lineTo(q[0] + l * (hash(i) - .5), q[1] + l * 1.6); g.stroke(); } } }
  // coworker in the foreground keeps running
  if (u < 1.9) { const X = -3.0, Z = -3.3; wheelFace(X, CY, Z + .3, t * 2.4, R, '#2b3245', .05, true); figure(skeleton([X, 0, Z], 0, runPose(t * 6, .8), 1, .16), palMix(PAL.crowd, '#07090e', .55)); wheelFace(X, CY, Z - .3, t * 2.4, R, '#39425a', .06, false); }
  // hero walks in, seen from behind
  const zh = lerp(-4.0, -.75, smooth(u / 1.35)) + Math.max(0, t - 23.2) * 1.1, mv = 1 - sseg(t, 22.6, 22.85) + sseg(t, 23.15, 23.3), q = mixPose(pose({ sR: .2 }), walkPose(zh * 4.3, .9), clamp(mv));
  if (t > 22.45 && t < 23.3) { const r = Math.sin(seg(t, 22.45, 23.2) * PI); q.sR = lerp(q.sR, 1.45, r); q.eR = lerp(q.eR, .1, r); }
  const sk = skeleton([0, 0, zh], PI / 2, q, 1, 0); if (zh > E.cam.p[2] + .9) figure(sk, { ...palMix(PAL.hero, '#401018', .2), rim: '#ff4a58' }, { scarf: { wind: [.25, 0, -1.5 * mv - .2], t } });
  if (dive > 0) { g.fillStyle = `rgba(0,0,0,${smooth(dive * 1.15)})`; g.fillRect(0, 0, W, H); }
}

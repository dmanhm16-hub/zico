// Mini 3D engine on top of Canvas 2D: camera, boxes, tubes, coins, 3D stick figures.
import { createCanvas, GlobalFonts } from '@napi-rs/canvas';
GlobalFonts.loadFontsFromDir('/usr/share/fonts/opentype/inter');
export const W = 1080, H = 1920, PI = Math.PI, SC = Math.round(1080 * (process.env.SC || 1)) / 1080; // SC = output scale
export const reset = () => { g.setTransform(SC, 0, 0, SC, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; };
export const clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v;
export const lerp = (a, b, u) => a + (b - a) * u;
export const smooth = u => { u = clamp(u); return u * u * (3 - 2 * u); };
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const sseg = (t, a, b) => smooth(seg(t, a, b));
export const outBack = u => { u = clamp(u); const c = 1.6; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2; };
export const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export function kf(t, keys) { // [[time, value], ...] smooth-interpolated
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) if (t < keys[i][0]) {
    const [t0, a] = keys[i - 1], [t1, b] = keys[i], u = smooth((t - t0) / (t1 - t0));
    return Array.isArray(a) ? a.map((v, j) => lerp(v, b[j], u)) : lerp(a, b, u);
  }
  return keys[keys.length - 1][1];
}
export const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const cache = new Map();
export function mix(a, b, u) {
  u = Math.round(clamp(u) * 40) / 40; const k = a + b + u; let r = cache.get(k);
  if (!r) { const A = hex(a), B = hex(b); r = '#' + A.map((v, i) => Math.round(lerp(v, B[i], u)).toString(16).padStart(2, '0')).join(''); cache.set(k, r); }
  return r;
}
export const rgba = (h, a) => { const c = hex(h); return `rgba(${c[0]},${c[1]},${c[2]},${a})`; };

export const cv = createCanvas(W * SC, H * SC);
export const g = cv.getContext('2d');
export const cam = { f: 1500, p: [0, 0, 0] };
export function look(tg, dist, yaw = 0, pitch = 0, f = 1500, shake = [0, 0], roll = 0) {
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch), sp = Math.sin(pitch);
  cam.fw = [sy * cp, sp, cy * cp]; cam.rt = [cy, 0, -sy]; cam.up = [-sy * sp, cp, -cy * sp];
  cam.p = tg.map((v, i) => v - cam.fw[i] * dist); cam.f = f; cam.sh = shake; cam.roll = roll;
}
export function toCam(p) {
  const d = [p[0] - cam.p[0], p[1] - cam.p[1], p[2] - cam.p[2]], D = a => d[0] * a[0] + d[1] * a[1] + d[2] * a[2];
  return [D(cam.rt), D(cam.up), D(cam.fw)];
}
const scr = c => { const s = cam.f / c[2]; return [W / 2 + c[0] * s + cam.sh[0], H / 2 - c[1] * s + cam.sh[1], s, c[2]]; };
export const NEAR = 0.25;
export function pr(x, y, z) { const c = toCam([x, y, z]); if (c[2] < NEAR) c[2] = NEAR; return scr(c); }
export function polyPath(pts) { // near-plane clipped polygon path; false if invisible
  const c = pts.map(toCam), o = [];
  for (let i = 0; i < c.length; i++) {
    const a = c[i], b = c[(i + 1) % c.length], ia = a[2] > NEAR, ib = b[2] > NEAR;
    if (ia) o.push(a);
    if (ia !== ib) { const u = (NEAR - a[2]) / (b[2] - a[2]); o.push([lerp(a[0], b[0], u), lerp(a[1], b[1], u), NEAR]); }
  }
  if (o.length < 3) return false;
  g.beginPath(); o.forEach((p, i) => { const s = scr(p); i ? g.lineTo(s[0], s[1]) : g.moveTo(s[0], s[1]); }); g.closePath(); return true;
}
export function poly(pts, fill, stroke, lw = 1.5) {
  if (!polyPath(pts)) return; if (fill) { g.fillStyle = fill; g.fill(); } if (stroke) { g.strokeStyle = stroke; g.lineWidth = lw; g.stroke(); }
}
export function line3(a, b, col, w) { const p = pr(...a), q = pr(...b); g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke(); }
// box: x0..x1, y0..y1, z0..z1. c = {top, front, side, edge}; fade = metres over which vertical faces fade into `dark`
export function box(x0, x1, y0, y1, z0, z1, c, fade = 0, dark = '#000000') {
  const P = cam.p, F = [];
  if (P[0] < x0) F.push([[[x0, y0, z1], [x0, y0, z0], [x0, y1, z0], [x0, y1, z1]], c.side]);
  if (P[0] > x1) F.push([[[x1, y0, z0], [x1, y0, z1], [x1, y1, z1], [x1, y1, z0]], c.side]);
  if (P[2] < z0) F.push([[[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0]], c.front]);
  if (P[2] > z1) F.push([[[x1, y0, z1], [x0, y0, z1], [x0, y1, z1], [x1, y1, z1]], c.front]);
  for (const [q, col] of F) {
    let fill = col;
    if (fade) { const a = pr(q[2][0], y1, q[2][2]), b = pr(q[2][0], y1 - fade, q[2][2]); fill = g.createLinearGradient(0, a[1], 0, Math.max(b[1], a[1] + 1)); fill.addColorStop(0, col); fill.addColorStop(1, dark); }
    poly(q, fill, fade ? null : c.edge);
    if (fade && c.edge) line3(q[2], q[3], c.edge, 2);
  }
  if (P[1] > y1) poly([[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], c.top, c.edge, 2);
  if (P[1] < y0) poly([[x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1]], c.side, null);
}
export function glow(x, y, r, col, a) {
  if (r < 1 || a <= 0.003 || x + r < 0 || x - r > W || y + r < 0 || y - r > H) return;
  const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, rgba(col, a)); gr.addColorStop(.35, rgba(col, a * .42)); gr.addColorStop(1, rgba(col, 0));
  const o = g.globalCompositeOperation; g.globalCompositeOperation = 'lighter'; g.fillStyle = gr; g.fillRect(x - r, y - r, 2 * r, 2 * r); g.globalCompositeOperation = o;
}
export function glow3(p, r, col, a) { const c = toCam(p); if (c[2] < .4) return; const s = scr(c); glow(s[0], s[1], r * s[2], col, a); }
export function coin(p, r, spin, lit = 1) {
  const c = toCam(p); if (c[2] < .4) return; const [x, y, s] = scr(c), R = r * s; if (x < -R || x > W + R || y < -R || y > H + R) return;
  const w = Math.max(.22, Math.abs(Math.cos(spin)));
  if (R < 7) { g.fillStyle = mix('#5a4210', '#ffd23f', lit); g.beginPath(); g.ellipse(x, y, R, R * w * .75 + .6, spin * .3, 0, 7); g.fill(); return; }
  g.save(); g.translate(x, y); g.rotate(Math.sin(spin) * .4);
  g.fillStyle = '#7a4c05'; g.beginPath(); g.ellipse(0, R * .1, R * 1.06, R * w * 1.02 + 2, 0, 0, 7); g.fill();
  const gr = g.createLinearGradient(-R, -R * w, R, R * w); gr.addColorStop(0, '#fff2a0'); gr.addColorStop(.45, '#ffcb30'); gr.addColorStop(1, '#e08d10');
  g.fillStyle = gr; g.beginPath(); g.ellipse(0, 0, R, R * w, 0, 0, 7); g.fill();
  g.strokeStyle = '#b87410'; g.lineWidth = R * .09; g.beginPath(); g.ellipse(0, 0, R * .7, R * .7 * w, 0, 0, 7); g.stroke();
  g.restore();
}

// ---------- 3D stick figure ----------
// Angles: 0 = straight down, + = forward. e/k = elbow / knee flex. a = sideways spread. lean = torso forward tilt.
const D0 = { lean: 0, neck: 0, sL: 0.05, eL: .15, aL: .12, sR: .05, eR: .15, aR: .12, hL: .03, kL: .03, hR: -.03, kR: .03, sp: .05, dy: 0 };
export const pose = o => ({ ...D0, ...o });
export function mixPose(a, b, u) { u = clamp(u); const r = {}; for (const k in D0) r[k] = lerp(a[k], b[k], u); return r; }
export function poseKeys(t, keys) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 1; i < keys.length; i++) if (t < keys[i][0]) return mixPose(keys[i - 1][1], keys[i][1], smooth((t - keys[i - 1][0]) / (keys[i][0] - keys[i - 1][0]))); return keys[keys.length - 1][1]; }
export function runPose(ph, k = 1) {
  const s = Math.sin(ph), c = Math.cos(ph), kn = v => .3 + 1.45 * Math.max(0, v) * k;
  return pose({ lean: .2 * k, neck: .05, hL: .22 * k + .78 * k * s, kL: kn(Math.cos(ph + .25)), hR: .22 * k - .78 * k * s, kR: kn(-Math.cos(ph + .25)), sL: -.85 * k * s, eL: 1.55, sR: .85 * k * s, eR: 1.55, aL: .1, aR: .1, dy: .07 * k * Math.abs(c) });
}
export function walkPose(ph, k = 1) {
  const s = Math.sin(ph), c = Math.cos(ph);
  return pose({ lean: .05, hL: .46 * k * s, kL: .08 + .75 * k * Math.max(0, c), hR: -.46 * k * s, kR: .08 + .75 * k * Math.max(0, -c), sL: -.5 * k * s, eL: .3, sR: .5 * k * s, eR: .3, aL: .08, aR: .08 });
}
export const PAL = {
  hero: { hi: '#f6f8ff', mid: '#c6cee8', lo: '#7480b0', ol: '#0a0c14' },
  heroDim: { hi: '#f4f6ff', mid: '#aeb7d2', lo: '#5c668a', ol: '#07090f' },
  crowd: { hi: '#93a3d6', mid: '#58658f', lo: '#2a3250', ol: '#05070c' },
  mgr: { hi: '#8088ba', mid: '#535a84', lo: '#2c3050', ol: '#06070c', head: ['#f3dcc0', '#cfae8c', '#7f6450'], suit: 1 },
  ceo: { hi: '#66657e', mid: '#3a394c', lo: '#1e1d29', ol: '#050508', head: ['#f6e0c4', '#d5b491', '#83664f'], suit: 1, fat: 1 },
};
export function palMix(p, col, u) { const r = { ...p }; for (const k of ['hi', 'mid', 'lo', 'ol']) r[k] = mix(p[k], col, u); if (p.head) r.head = p.head.map(c => mix(c, col, u)); return r; }
const add = (a, b, s = 1) => [a[0] + b[0] * s, a[1] + b[1] * s, a[2] + b[2] * s];
export function skeleton(root, yaw, q, S = 1, ground = null) { // root = pelvis pos, or ground contact point when ground != null
  const F = [Math.cos(yaw), 0, Math.sin(yaw)], N = [-Math.sin(yaw), 0, Math.cos(yaw)];
  const dir = (a, b, side) => { const cb = Math.cos(b), sb = Math.sin(b); return [F[0] * Math.sin(a) * cb + N[0] * sb * side, -Math.cos(a) * cb, F[2] * Math.sin(a) * cb + N[2] * sb * side]; };
  const build = pel => {
    const T = [F[0] * Math.sin(q.lean), Math.cos(q.lean), F[2] * Math.sin(q.lean)], ch = add(pel, T, .5 * S);
    const hd = q.lean + q.neck, HD = [F[0] * Math.sin(hd), Math.cos(hd), F[2] * Math.sin(hd)], leg = (h, k, sd) => {
      const a = add(pel, N, .075 * S * sd), b = add(a, dir(h, q.sp, sd), .43 * S), c = add(b, dir(h - k, q.sp * .5, sd), .43 * S), f = clamp((h - k) * .8, -1.3, .5) + 1.5; return [a, b, c, add(c, dir(f, 0, sd), .17 * S)];
    }, arm = (s, e, ab, sd) => { const a = add(ch, N, .15 * S * sd), b = add(a, dir(s, ab, sd), .29 * S), c = add(b, dir(s + e, ab * .6, sd), .29 * S); return [a, b, c]; };
    return { pel, ch, hd, HD, head: add(ch, HD, .29 * S), neck: add(ch, HD, .07 * S), L: leg(q.hL, q.kL, 1), R: leg(q.hR, q.kR, -1), AL: arm(q.sL, q.eL, q.aL, 1), AR: arm(q.sR, q.eR, q.aR, -1), S, F, N };
  };
  if (ground === null) return build(root);
  const s0 = build([root[0], 0, root[2]]), low = Math.min(s0.L[2][1], s0.L[3][1], s0.R[2][1], s0.R[3][1]) - .05 * S;
  return build([root[0], ground - low + q.dy, root[2]]);
}
function limb(pts, w, P, lod) {
  const q = pts.map(p => { const c = toCam(p); return c[2] < NEAR ? null : scr(c); }); if (q.includes(null)) return;
  const s = q[0][2], L = w * s, path = (dx, dy) => { g.beginPath(); q.forEach((p, i) => i ? g.lineTo(p[0] + dx, p[1] + dy) : g.moveTo(p[0] + dx, p[1] + dy)); };
  path(0, 0); g.strokeStyle = P.ol; g.lineWidth = L + Math.max(1.2, .034 * s); g.stroke();
  g.strokeStyle = lod > 1 ? P.mid : P.lo; g.lineWidth = L; g.stroke(); if (lod > 1) return;
  path(-L * .1, -L * .08); g.strokeStyle = P.mid; g.lineWidth = L * .72; g.stroke();
  path(-L * .17, -L * .13); g.strokeStyle = P.hi; g.lineWidth = L * .28; g.stroke();
  if (P.rim) { path(L * .36, L * .02); g.strokeStyle = P.rim; g.lineWidth = L * .2; g.stroke(); }
}
export function figure(sk, P, o = {}) {
  const { S } = sk, z = p => toCam(p)[2], s0 = scr(toCam(sk.ch)); if (z(sk.ch) < .5 || s0[0] < -300 || s0[0] > W + 300) return;
  const lod = s0[2] < 45 ? 2 : 1; g.lineCap = g.lineJoin = 'round';
  const av = a => a.reduce((s, p) => s + z(p), 0) / a.length, lw = .1 * S, G = [
    [av(sk.L), () => { limb(sk.L, lw * 1.05, P, lod); shoe(sk.L); }], [av(sk.R), () => { limb(sk.R, lw * 1.05, P, lod); shoe(sk.R); }],
    [av(sk.AL), () => { limb(sk.AL, lw * .92, P, lod); hand(sk.AL[2]); }], [av(sk.AR), () => { limb(sk.AR, lw * .92, P, lod); hand(sk.AR[2]); }],
    [(z(sk.pel) + z(sk.ch)) / 2, torso]];
  function shoe(l) { if (!STYLE.on || !o.shoe || STYLE.bare || lod > 1) return; const a = pr(...l[2]), b = pr(...l[3]), w = lw * 1.62 * a[2]; g.lineCap = 'round'; for (const [c, k, dy] of [[P.ol, w + .036 * a[2], 0], ['#ffffff', w * .98, 0], [o.shoe, w * .8, -w * .17]]) { g.strokeStyle = c; g.lineWidth = k; g.beginPath(); g.moveTo(a[0], a[1] + dy); g.lineTo(b[0], b[1] + dy); g.stroke(); } }
  function hand(p) { if (STYLE.on && lod < 2 && !P.head) { const c = pr(...p), r = .07 * S * c[2]; g.fillStyle = P.ol; g.beginPath(); g.arc(c[0], c[1], r + .017 * c[2], 0, 7); g.fill(); g.fillStyle = P.mid; g.beginPath(); g.arc(c[0], c[1], r, 0, 7); g.fill(); g.fillStyle = P.hi; g.beginPath(); g.arc(c[0] - r * .22, c[1] - r * .25, r * .6, 0, 7); g.fill(); } if (!P.head || lod > 1) return; const c = pr(...p); g.fillStyle = P.ol; g.beginPath(); g.arc(c[0], c[1], .072 * S * c[2], 0, 7); g.fill(); g.fillStyle = P.head[1]; g.beginPath(); g.arc(c[0], c[1], .055 * S * c[2], 0, 7); g.fill(); }
  function torso() {
    limb([sk.ch, sk.head], lw * .7, P, lod);
    limb([sk.pel, sk.ch], lw * (P.suit ? 2.2 : 1.7), P, lod);
    if (P.suit && lod < 2) {
      const a = pr(...sk.ch), b = pr(...sk.pel), f = pr(...add(sk.ch, sk.F, .1 * S)), dx = f[0] - a[0], m = P.fat ? .5 : .62, u = a[2] * S;
      if (P.fat) { const cx = lerp(a[0], b[0], .62) + dx * 1.25, cy = lerp(a[1], b[1], .62); g.fillStyle = P.ol; g.beginPath(); g.ellipse(cx, cy, u * .25, u * .27, 0, 0, 7); g.fill(); g.fillStyle = P.mid; g.beginPath(); g.ellipse(cx, cy, u * .233, u * .253, 0, 0, 7); g.fill(); g.fillStyle = '#ece6da'; g.beginPath(); g.ellipse(cx + dx * .55, cy - u * .03, u * .11, u * .2, 0, 0, 7); g.fill(); }
      g.fillStyle = '#e9e4da'; g.beginPath(); g.moveTo(a[0] + dx * .2 - u * .05, a[1] - u * .04); g.lineTo(a[0] + dx * .7 + u * .05, a[1] - u * .03); g.lineTo(lerp(a[0], b[0], m) + dx * .8, lerp(a[1], b[1], m)); g.fill();
      g.strokeStyle = P.fat ? '#d9a520' : '#8c2f3c'; g.lineWidth = u * .035; g.beginPath(); g.moveTo(a[0] + dx * .55, a[1]); g.lineTo(lerp(a[0], b[0], m * .85) + dx * .85, lerp(a[1], b[1], m * .85)); g.stroke();
    }
  }
  G.sort((a, b) => b[0] - a[0]); for (const e of G) e[1]();
  if (o.scarf) scarf(sk, o.scarf);
  const h = scr(toCam(sk.head)), R = .165 * S * h[2], C = P.head || [P.hi, P.mid, P.lo];
  g.fillStyle = P.ol; g.beginPath(); g.arc(h[0], h[1], R + Math.max(.6, .017 * h[2]), 0, 7); g.fill();
  if (lod > 1) g.fillStyle = C[1]; else { const gr = g.createRadialGradient(h[0] - R * .35, h[1] - R * .42, R * .1, h[0], h[1], R * 1.05); gr.addColorStop(0, C[0]); gr.addColorStop(.5, C[1]); gr.addColorStop(1, C[2]); g.fillStyle = gr; }
  g.beginPath(); g.arc(h[0], h[1], R, 0, 7); g.fill();
  if (P.rim && lod < 2) { g.strokeStyle = P.rim; g.lineWidth = R * .16; g.lineCap = 'round'; g.beginPath(); g.arc(h[0], h[1], R * .9, -1.0, 1.15); g.stroke(); }
  if (STYLE.on && lod < 2) { if (!o.noFace) face(sk, P, h, R, o); if (o.hat !== undefined) hat(sk, o.hat, h, R, o.shoe || '#e8404a', P.ol); }
  if (P.fat) { // top hat
    g.fillStyle = '#0b0a10'; g.save(); g.translate(h[0], h[1] - R * .75); g.rotate(-.08); g.fillRect(-R * 1.25, -R * .1, R * 2.5, R * .2); g.fillRect(-R * .8, -R * 1.35, R * 1.6, R * 1.35); g.fillStyle = '#d9a520'; g.fillRect(-R * .8, -R * .38, R * 1.6, R * .24); g.restore();
  }
}
// ---------- faces (only when STYLE.on) ----------
export const STYLE = { on: 0, t: 0, mood: 'calm', crowd: 'flat', closed: 0 };
// eye: height, brow: [tilt (+ = worried, - = angry), height], m: [curve, open, width]
const MOODS = { flat: { eye: .55, brow: null, m: [0, 0, .2] }, calm: { eye: 1, brow: [0, .46], m: [.08, 0, .2] }, bored: { eye: .6, brow: [.02, .4], m: [-.07, 0, .2] }, sad: { eye: .85, brow: [.13, .46], m: [-.17, 0, .22] }, worried: { eye: 1.1, brow: [.15, .52], m: [-.12, .06, .2], sweat: 1 }, scared: { eye: 1.35, brow: [.18, .6], m: [-.1, .2, .2], sweat: 1, pin: 1 }, determined: { eye: .95, brow: [-.16, .4], m: [.05, 0, .24] }, happy: { eye: 1.1, brow: [.03, .54], m: [.22, .1, .28], cheek: 1 }, joy: { eye: 0, brow: [.05, .56], m: [.26, .24, .34], cheek: 1 }, grin: { eye: 1, brow: [-.07, .5], m: [.2, .15, .34], cheek: 1 } };
const lum = c => { const q = hex(c); return (q[0] * .3 + q[1] * .6 + q[2] * .1) / 255; };
function face(sk, P, h, R, o) {
  if (R < 7) return; const M = MOODS[o.mood || (o.scarf ? STYLE.mood : STYLE.crowd)] || MOODS.calm, F = sk.F; let v = [cam.p[0] - sk.head[0], 0, cam.p[2] - sk.head[2]]; const vl = Math.hypot(...v) || 1; v = v.map(x => x / vl); const d = F[0] * v[0] + F[2] * v[2]; if (d < -.6) return;
  let f = [F[0] + v[0] * .85, 0, F[2] + v[2] * .85]; const fl = Math.hypot(...f) || 1; f = f.map(x => x / fl); const n = [-f[2], 0, f[0]], a = clamp(sk.hd, -.7, .8) * .6, ca = Math.cos(a), sa = Math.sin(a), rr = .165 * sk.S;
  const at = (x, y) => { const z = Math.sqrt(Math.max(.05, 1 - x * x - y * y)); return pr(...[0, 1, 2].map(i => sk.head[i] + rr * ((f[i] * ca - (i === 1 ? sa : 0)) * z + n[i] * x + ((i === 1 ? ca : 0) + f[i] * sa) * y))); };
  const dark = lum((P.head || [0, P.mid])[1]) < .42, K = dark ? '#eef2ff' : mix(P.ol, '#000008', .3), sd = Math.floor(sk.S * 91 + (o.hat || 0) * 7 + (o.scarf ? 3 : sk.N[0] * 5 + 2)), bt = (STYLE.t * .9 + hash(sd) * 4) % (2.6 + hash(sd + .5)), bl = bt < .13 ? .12 : 1;
  g.save(); g.lineCap = g.lineJoin = 'round'; g.strokeStyle = g.fillStyle = K;
  if (M.cheek && !dark) { g.fillStyle = 'rgba(255,110,130,.38)'; for (const s of [-1, 1]) { const p = at(s * .62, -.2); g.beginPath(); g.ellipse(p[0], p[1], R * .17, R * .11, 0, 0, 7); g.fill(); } }
  for (const s of [-1, 1]) {
    const p = at(s * .34, .08), sq = clamp(.55 + .45 * (1 - Math.abs(p[0] - h[0]) / R), .5, 1);
    if (!M.eye || (M.eye < 1.2 && bl < 1 && M.cheek)) { g.strokeStyle = K; g.lineWidth = R * .09; g.beginPath(); g.moveTo(p[0] - R * .14, p[1] + R * .06); g.quadraticCurveTo(p[0], p[1] - R * .16, p[0] + R * .14, p[1] + R * .06); g.stroke(); }
    else { const ry = R * .2 * M.eye * bl, rx = R * .125 * sq * (M.pin ? 1.25 : 1); if (M.pin && !dark) { g.fillStyle = '#ffffff'; g.strokeStyle = K; g.lineWidth = R * .05; g.beginPath(); g.ellipse(p[0], p[1], rx * 1.25, ry, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = K; g.beginPath(); g.arc(p[0], p[1], R * .075 * (bl < 1 ? .5 : 1), 0, 7); g.fill(); } else { g.fillStyle = K; g.beginPath(); g.ellipse(p[0], p[1], rx, Math.max(R * .035, ry), 0, 0, 7); g.fill(); if (!dark && R > 14 && bl === 1) { g.fillStyle = '#ffffff'; g.beginPath(); g.arc(p[0] - rx * .25, p[1] - ry * .4, R * .05, 0, 7); g.fill(); } } }
    if (M.brow && R > 12) { const i = at(s * .16, M.brow[1] + M.brow[0]), e = at(s * .5, M.brow[1] - M.brow[0] * .6); g.strokeStyle = K; g.lineWidth = R * .085; g.beginPath(); g.moveTo(i[0], i[1]); g.lineTo(e[0], e[1]); g.stroke(); }
  }
  const [cu, op, w] = M.m, l = at(-w, -.42 + cu * .5), r = at(w, -.42 + cu * .5), m = at(0, -.42 - cu * .7), b = at(0, -.42 - cu * .7 - op * 2.1); g.strokeStyle = K; g.lineWidth = R * .075; g.beginPath(); g.moveTo(l[0], l[1]); g.quadraticCurveTo(m[0], m[1], r[0], r[1]);
  if (op) { g.quadraticCurveTo(b[0], b[1], l[0], l[1]); g.closePath(); g.fillStyle = dark ? '#9aa2c0' : '#7a1c30'; g.fill(); if (cu > .1 && !dark && R > 20) { g.save(); g.clip(); g.fillStyle = '#ff7a8a'; g.beginPath(); g.ellipse((b[0] + m[0]) / 2, (b[1] * .7 + m[1] * .3) + R * .06, R * .16, R * .1, 0, 0, 7); g.fill(); g.restore(); } } g.stroke();
  if (M.sweat && R > 12) { const u = (STYLE.t * .8 + sd * .3) % 1, p = at(-.62, .5 - .7 * u); g.fillStyle = `rgba(120,200,255,${.9 * (1 - u)})`; g.beginPath(); g.moveTo(p[0], p[1] - R * .2); g.quadraticCurveTo(p[0] + R * .16, p[1] + R * .1, p[0], p[1] + R * .12); g.quadraticCurveTo(p[0] - R * .16, p[1] + R * .1, p[0], p[1] - R * .2); g.fill(); } g.restore();
}
function hat(sk, i, h, R, c, ol) { const u = pr(...add(sk.head, sk.HD, .1 * sk.S)), an = Math.atan2(u[0] - h[0], h[1] - u[1]), s = sk.F[0] < -.2 ? -1 : 1; g.save(); g.translate(h[0], h[1]); g.rotate(an); g.scale(R * s, R); g.strokeStyle = ol; g.lineWidth = .11; g.lineJoin = g.lineCap = 'round'; g.fillStyle = c; const F = () => { g.fill(); g.stroke(); };
  const k = i % 6; if (k === 0) { g.beginPath(); g.arc(0, -.28, .98, PI, 0); g.lineTo(1.75, -.24); g.quadraticCurveTo(1.7, -.02, .9, -.12); g.lineTo(-.98, -.28); g.closePath(); F(); } else if (k === 1) { g.fillStyle = '#5a3420'; g.beginPath(); g.arc(-.35, -1.2, .42, 0, 7); F(); g.beginPath(); g.arc(0, -.12, 1.03, PI * 1.02, PI * 1.92); g.quadraticCurveTo(.2, -.75, -1.0, -.1); g.closePath(); F(); } else if (k === 2) { g.beginPath(); g.arc(0, -.3, .98, PI, 0); g.closePath(); F(); g.fillStyle = '#ffffff'; g.beginPath(); g.roundRect(-1.08, -.5, 2.16, .36, .16); F(); g.beginPath(); g.arc(0, -1.38, .27, 0, 7); F(); } else if (k === 3) { g.fillStyle = '#2a1c18'; g.beginPath(); g.moveTo(-1.05, .1); for (let j = 0; j <= 8; j++) { const a = PI + j / 8 * PI * .98; g.lineTo(Math.cos(a) * 1.02, Math.sin(a) * 1.02 - .05); g.lineTo(Math.cos(a + .19) * 1.36, Math.sin(a + .19) * 1.36); } g.quadraticCurveTo(.4, -.7, -.7, -.55); g.closePath(); F(); } else if (k === 4) { g.beginPath(); g.arc(0, -.05, 1.12, PI * 1.05, PI * 1.95); g.lineWidth = .3; g.stroke(); g.strokeStyle = c; g.lineWidth = .16; g.stroke(); g.strokeStyle = ol; g.lineWidth = .1; g.beginPath(); g.roundRect(-.42, -.3, .5, .75, .2); F(); } else { g.fillStyle = '#e8a040'; g.beginPath(); g.arc(0, -.12, 1.04, PI * .92, PI * 1.9); g.quadraticCurveTo(.1, -.7, -1.0, .3); g.closePath(); F(); g.beginPath(); g.moveTo(-.85, -.35); g.quadraticCurveTo(-2.0, -.5, -1.75, .95); g.quadraticCurveTo(-1.3, .5, -.95, .05); g.closePath(); F(); g.fillStyle = c; g.beginPath(); g.arc(-.95, -.3, .2, 0, 7); F(); } g.restore(); }
function scarf(sk, o) { // o: {wind:[x,y,z], t, col, lo}
  const { S } = sk, w = o.wind, n = pr(...sk.neck), col = o.col || '#e8303a', lo = o.lo || '#8d1420';
  const wl = Math.hypot(...w), amt = clamp(wl / 5), d = [w[0], w[1] - 1.6, w[2]], dl = Math.hypot(...d) || 1, dd = d.map(v => v / dl);
  for (let r = 0; r < 2; r++) {
    let p = add(sk.neck, sk.F, -.07 * S), P = [p]; const L = (.115 - .02 * r) * S;
    for (let i = 1; i < 8; i++) { const a = Math.sin(o.t * (5 + 8 * amt) - i * .85 + r * 1.3) * (.18 + .3 * amt) * (i / 7 + .3); p = [p[0] + (dd[0] + dd[1] * a * -.7) * L, p[1] + (dd[1] + (Math.abs(dd[0]) + Math.abs(dd[2])) * a) * L, p[2] + dd[2] * L + a * .02]; P.push(p); }
    const q = P.map(v => pr(...v)); g.lineCap = 'round';
    for (const [c, ex] of [['#12060a', .03], [r ? lo : col, 0]]) for (let i = 1; i < q.length; i++) { g.strokeStyle = c; g.lineWidth = (.085 + .035 * i / 7 + ex) * S * q[i][2]; g.beginPath(); g.moveTo(q[i - 1][0], q[i - 1][1]); g.lineTo(q[i][0], q[i][1]); g.stroke(); }
  }
  const u = n[2] * S; g.lineCap = 'round'; for (const [c, h, dy] of [['#12060a', .125, 0], [lo, .095, 0], [col, .06, -.014]]) { g.strokeStyle = c; g.lineWidth = h * u; g.beginPath(); g.moveTo(n[0] - .075 * u, n[1] + dy * u); g.lineTo(n[0] + .075 * u, n[1] + (dy + .012) * u); g.stroke(); }
}

// ---------- post ----------
const bs = createCanvas(W / 4, H / 4), bg = bs.getContext('2d'), b2 = createCanvas(W / 4, H / 4), bg2 = b2.getContext('2d');
const grain = createCanvas(512, 512); { const c = grain.getContext('2d'), d = c.createImageData(512, 512); for (let i = 0; i < d.data.length; i += 4) { const v = Math.floor(hash(i * .37 + 5) * 255); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } c.putImageData(d, 0, 0); }
export function post(frame, bloom = .8, vig = .55, thresh = true) {
  reset();
  if (bloom > 0) {
    bg.globalCompositeOperation = 'copy'; bg.drawImage(cv, 0, 0, W / 4, H / 4);
    if (thresh) { bg2.globalCompositeOperation = 'copy'; bg2.drawImage(bs, 0, 0); bg.globalCompositeOperation = 'multiply'; bg.drawImage(b2, 0, 0); }
    g.save(); g.globalCompositeOperation = 'lighter';
    for (const [r, a] of [[5, .38], [18, .46]]) { bg2.globalCompositeOperation = 'copy'; bg2.filter = `blur(${r}px)`; bg2.drawImage(bs, 0, 0); bg2.filter = 'none'; g.globalAlpha = a * bloom; g.drawImage(b2, 0, 0, W, H); }
    g.restore();
  }
  const v = g.createRadialGradient(W / 2, H * .5, H * .28, W / 2, H * .5, H * .66); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, `rgba(0,0,0,${vig})`); g.fillStyle = v; g.fillRect(0, 0, W, H);
  g.save(); g.globalCompositeOperation = 'overlay'; g.globalAlpha = .04; const ox = Math.floor(hash(frame) * 512), oy = Math.floor(hash(frame + .5) * 512);
  for (let x = -ox; x < W; x += 512) for (let y = -oy; y < H; y += 512) g.drawImage(grain, x, y); g.restore();
}
export function label(txt, x, y, size, a, track = .14, weight = 700) {
  if (a <= 0) return; g.save(); g.globalAlpha = a; g.font = `${weight} ${size}px Inter`; g.letterSpacing = `${size * track}px`; g.textAlign = 'left'; g.textBaseline = 'middle';
  const w = g.measureText(txt).width - size * track; g.shadowColor = 'rgba(0,0,0,.9)'; g.shadowBlur = size * .4 * SC; g.shadowOffsetY = size * .08 * SC; g.fillStyle = '#fff'; g.fillText(txt, x - w / 2, y); g.shadowBlur = size * .1 * SC; g.fillText(txt, x - w / 2, y); g.restore();
}

// ---------- atmosphere helpers ----------
const rf = createCanvas(W / 2, 480), rg = rf.getContext('2d');
export function reflect(y, h, a, blur = 3) { // wet-floor mirror of what is already drawn above screen line y
  if (y < 40 || y > H - 4) return; h = Math.min(h, y, 960);
  rg.globalCompositeOperation = 'copy'; rg.filter = `blur(${blur}px)`; rg.save(); rg.translate(0, h / 2); rg.scale(1, -1); rg.drawImage(cv, 0, (y - h) * SC, W * SC, h * SC, 0, 0, W / 2, h / 2); rg.restore(); rg.filter = 'none';
  rg.globalCompositeOperation = 'destination-in'; const m = rg.createLinearGradient(0, 0, 0, h / 2); m.addColorStop(0, 'rgba(0,0,0,1)'); m.addColorStop(1, 'rgba(0,0,0,0)'); rg.fillStyle = m; rg.fillRect(0, 0, W / 2, 480);
  g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = a; g.drawImage(rf, 0, 0, W / 2, h / 2, 0, y, W, h); g.restore();
}
export function cone(x, y, w0, w1, h, col, a) { // volumetric lamp cone (screen space)
  const q = g.createLinearGradient(0, y, 0, y + h); q.addColorStop(0, rgba(col, a)); q.addColorStop(1, rgba(col, 0)); g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = q;
  for (const k of [1, .62]) { g.beginPath(); g.moveTo(x - w0 * k, y); g.lineTo(x + w0 * k, y); g.lineTo(x + w1 * k, y + h); g.lineTo(x - w1 * k, y + h); g.fill(); } g.restore();
}
export function rays(x, y, r, n, rot, col, a) { g.save(); g.translate(x, y); g.globalCompositeOperation = 'lighter'; const q = g.createRadialGradient(0, 0, r * .04, 0, 0, r); q.addColorStop(0, rgba(col, a)); q.addColorStop(1, rgba(col, 0)); g.fillStyle = q;
  for (let i = 0; i < n; i++) { const b = i / n * 2 * PI + rot * (i % 2 ? 1 : -.7), w = .04 + .09 * hash(i + n); g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(b - w) * r, Math.sin(b - w) * r); g.lineTo(Math.cos(b + w) * r, Math.sin(b + w) * r); g.fill(); } g.restore(); }
export function word3(lines, p, size, col, a, t, glitch = 1) { // text standing in the world
  if (a <= 0) return; const c = toCam(p); if (c[2] < 1) return; const [x, y, s] = scr(c), fs = size * s; g.save(); g.font = `900 ${fs}px Inter`; g.letterSpacing = `${fs * .04}px`; g.textAlign = 'center'; g.textBaseline = 'middle';
  lines.forEach((l, i) => { const Y = y + (i - (lines.length - 1) / 2) * fs * 1.08, j = glitch && hash(Math.floor(t * 18) + i) > .72 ? (hash(Math.floor(t * 18) + .5) - .5) * fs * .16 : 0;
    if (glitch) { g.globalAlpha = a * .45; g.fillStyle = '#ff2436'; g.fillText(l, x + j + fs * .035, Y); g.fillStyle = '#2f5cff'; g.fillText(l, x + j - fs * .035, Y); }
    g.globalAlpha = a; g.shadowColor = col; g.shadowBlur = (glitch ? 14 : 46) * SC; g.fillStyle = col; g.fillText(l, x + j, Y); g.shadowBlur = 0; }); g.restore();
}
export function flare(x, y, a) { const dx = W / 2 - x, dy = H / 2 - y; for (const [k, r, c, b] of [[.35, 46, '#ffb070', .16], [.62, 90, '#ff7aa0', .09], [1.1, 34, '#fff0b0', .2], [1.45, 130, '#7aa0ff', .07], [1.9, 60, '#ffc070', .12]]) { g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = rgba(c, b * a); g.beginPath(); g.arc(x + dx * k, y + dy * k, r, 0, 7); g.fill(); g.restore(); } const q = g.createLinearGradient(x - 700, 0, x + 700, 0); q.addColorStop(0, 'rgba(255,220,160,0)'); q.addColorStop(.5, `rgba(255,240,200,${.5 * a})`); q.addColorStop(1, 'rgba(255,220,160,0)'); g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = q; g.fillRect(x - 700, y - 3, 1400, 6); g.restore(); }

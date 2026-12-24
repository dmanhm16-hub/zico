// Toy-box world for "The Cat & The Sun": sets, cast and props. No animation here - film.js poses everything from t.
import * as THREE from './assets/vendor/three.module.js';
import { RoundedBoxGeometry } from './assets/vendor/RoundedBoxGeometry.js';

export const clamp01 = v => Math.max(0, Math.min(1, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const ss = (a, b, x) => { const t = clamp01((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const outBack = x => 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2);
export const outCubic = x => 1 - Math.pow(1 - clamp01(x), 3);
export const inCubic = x => Math.pow(clamp01(x), 3);
export function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const mat = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.38, metalness: 0.02, ...o });
const glow = (color, k = 1, o = {}) => new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: k, roughness: 0.6, ...o });
export function mesh(geo, m, x = 0, y = 0, z = 0, cast = true) {
  const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = cast; o.receiveShadow = true; return o;
}
const rb = (w, h, d, r = 0.08, s = 3) => new RoundedBoxGeometry(w, h, d, s, Math.min(r, w / 2.01, h / 2.01, d / 2.01));
const cyl = (a, b, h, n = 20) => new THREE.CylinderGeometry(a, b, h, n);
const sph = (r, a = 24, b = 16) => new THREE.SphereGeometry(r, a, b);
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
const grp = (x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); return g; };
export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}

// ---------- textures ----------
const INK = '#19191b';
function faceTex(name) {
  return canvasTex(512, 512, g => {
    g.lineCap = g.lineJoin = 'round';
    const L = 160, R = 352, Y = 218;
    const eye = (x, y, r, p, dx = 0, dy = 0) => {
      g.fillStyle = '#fff'; g.strokeStyle = INK; g.lineWidth = 9; g.beginPath(); g.ellipse(x, y, r, r * 1.12, 0, 0, 7); g.fill(); g.stroke();
      g.fillStyle = INK; g.beginPath(); g.arc(x + dx, y + dy, p, 0, 7); g.fill();
      g.fillStyle = '#fff'; g.beginPath(); g.arc(x + dx - p * .35, y + dy - p * .4, p * .34, 0, 7); g.fill();
    };
    const line = (w, ...p) => { g.strokeStyle = INK; g.lineWidth = w; g.beginPath(); g.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) g.lineTo(p[i], p[i + 1]); g.stroke(); };
    const arc = (x, y, r, a, b, w = 13) => { g.strokeStyle = INK; g.lineWidth = w; g.beginPath(); g.arc(x, y, r, a * Math.PI, b * Math.PI); g.stroke(); };
    const mouth = (x, y, rx, ry) => { g.fillStyle = '#7a1c2e'; g.strokeStyle = INK; g.lineWidth = 10; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill(); g.stroke(); g.save(); g.clip(); g.fillStyle = '#f0637a'; g.beginPath(); g.ellipse(x, y + ry * .75, rx * .8, ry * .5, 0, 0, 7); g.fill(); g.restore(); };
    const grin = (y, r) => { g.fillStyle = '#7a1c2e'; g.strokeStyle = INK; g.lineWidth = 10; g.beginPath(); g.arc(256, y, r, 0, Math.PI); g.closePath(); g.fill(); g.stroke(); g.save(); g.clip(); g.fillStyle = '#fff'; g.fillRect(256 - r, y, 2 * r, r * .28); g.fillStyle = '#f0637a'; g.beginPath(); g.ellipse(256, y + r, r * .7, r * .42, 0, 0, 7); g.fill(); g.restore(); };
    const f = {
      happy() { arc(L, 236, 36, 1.12, 1.88, 15); arc(R, 236, 36, 1.12, 1.88, 15); grin(296, 58); },
      smile() { eye(L, Y, 38, 20); eye(R, Y, 38, 20); arc(256, 284, 50, .15, .85); },
      talk() { eye(L, Y, 38, 20); eye(R, Y, 38, 20); grin(302, 42); },
      shock() { eye(L, 208, 52, 11); eye(R, 208, 52, 11); line(12, 112, 124, 190, 112); line(12, 400, 124, 322, 112); mouth(256, 346, 42, 56); },
      gasp() { eye(L, 214, 44, 17); eye(R, 214, 44, 17); mouth(256, 336, 27, 34); },
      wonder() { eye(L, 212, 46, 26, 0, -8); eye(R, 212, 46, 26, 0, -8); mouth(256, 330, 22, 24); },
      sad() { eye(L, Y, 36, 18, 0, 8); eye(R, Y, 36, 18, 0, 8); line(13, 116, 178, 184, 152); line(13, 396, 178, 328, 152); arc(256, 366, 42, 1.15, 1.85); },
      worried() { eye(L, Y, 38, 16); eye(R, Y, 38, 16); line(12, 118, 166, 186, 146); line(12, 394, 166, 326, 146); g.lineWidth = 12; g.strokeStyle = INK; g.beginPath(); g.moveTo(204, 332); g.quadraticCurveTo(230, 312, 256, 332); g.quadraticCurveTo(282, 352, 308, 332); g.stroke(); },
      deadpan() { eye(L, Y, 36, 17); eye(R, Y, 36, 17); g.fillStyle = this.skin; g.fillRect(L - 48, 160, 96, 56); g.fillRect(R - 48, 160, 96, 56); line(13, L - 42, 217, L + 42, 217); line(13, R - 42, 217, R + 42, 217); line(13, 212, 326, 300, 326); },
      smug() { eye(L, Y, 36, 18, 8); eye(R, Y, 36, 18, 8); g.fillStyle = this.skin; g.fillRect(L - 48, 160, 96, 46); g.fillRect(R - 48, 160, 96, 46); line(13, L - 42, 208, L + 42, 208); line(13, R - 42, 192, R + 42, 206); g.lineWidth = 13; g.beginPath(); g.moveTo(210, 318); g.quadraticCurveTo(268, 350, 312, 298); g.stroke(); },
      blink() { arc(L, 206, 36, .15, .85, 14); arc(R, 206, 36, .15, .85, 14); arc(256, 290, 34, .2, .8, 13); },
      frozen() { eye(L, Y, 40, 9); eye(R, Y, 40, 9); g.fillStyle = '#fff'; g.strokeStyle = INK; g.lineWidth = 9; g.beginPath(); g.roundRect(196, 304, 120, 48, 12); g.fill(); g.stroke(); line(6, 226, 306, 226, 350); line(6, 256, 306, 256, 350); line(6, 286, 306, 286, 350); line(6, 200, 328, 312, 328); },
    };
    f.skin = 'rgba(245,207,168,1)'; f[name]();
    if (['happy', 'smile', 'talk', 'wonder', 'smug', 'blink'].includes(name)) { g.fillStyle = 'rgba(240,110,110,.32)'; for (const x of [104, 408]) { g.beginPath(); g.ellipse(x, 290, 34, 20, 0, 0, 7); g.fill(); } }
  });
}
export const FACES = {};
export function loadFaces() { for (const n of ['happy', 'smile', 'talk', 'shock', 'gasp', 'wonder', 'sad', 'worried', 'deadpan', 'smug', 'blink', 'frozen']) FACES[n] = faceTex(n); }

const glowTex = () => canvasTex(256, 256, g => { const r = g.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.25, 'rgba(255,255,255,.55)'); r.addColorStop(.6, 'rgba(255,255,255,.12)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 256, 256); });
const rayTex = () => canvasTex(64, 256, g => { const r = g.createLinearGradient(0, 0, 0, 256); r.addColorStop(0, 'rgba(255,255,255,.95)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 256); const s = g.createLinearGradient(0, 0, 64, 0); s.addColorStop(0, 'rgba(0,0,0,1)'); s.addColorStop(.5, 'rgba(0,0,0,0)'); s.addColorStop(1, 'rgba(0,0,0,1)'); g.globalCompositeOperation = 'destination-out'; g.fillStyle = s; g.fillRect(0, 0, 64, 256); });
const knitTex = (a = '#ffce3a', b = '#e08a12', c = '#fff0a0') => { const t = canvasTex(256, 256, g => {
  g.fillStyle = b; g.fillRect(0, 0, 256, 256); g.lineCap = 'round';
  for (let y = -1; y < 5; y++) for (let x = 0; x < 4; x++) { const X = x * 64 + 32, Y = y * 64;
    for (const s of [-1, 1]) { g.strokeStyle = a; g.lineWidth = 25; g.beginPath(); g.moveTo(X + s * 21, Y + 8); g.lineTo(X + s * 7, Y + 58); g.stroke(); g.strokeStyle = c; g.lineWidth = 5; g.beginPath(); g.moveTo(X + s * 24, Y + 10); g.lineTo(X + s * 11, Y + 50); g.stroke(); } }
}); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t; };

export function sign(lines, { w = 4, h = 2.4, bg = '#9a6235', fg = '#fff6dc', edge = '#5d3517', post = 2.2, px = 220, sizes } = {}) {
  const g = grp(), tex = canvasTex(Math.round(w * px), Math.round(h * px), (c, W, H) => {
    c.fillStyle = bg; c.fillRect(0, 0, W, H); c.strokeStyle = 'rgba(0,0,0,.14)'; c.lineWidth = 5;
    for (let i = 1; i < 4; i++) { c.beginPath(); c.moveTo(0, H * i / 4); c.lineTo(W, H * i / 4); c.stroke(); }
    c.textAlign = 'center'; c.textBaseline = 'middle';
    const sz = sizes || lines.map(() => 1), tot = sz.reduce((a, b) => a + b, 0); let y = H * .07;
    lines.forEach((l, i) => { const lh = H * .86 * sz[i] / tot; let fs = lh * .82; const [txt, col] = Array.isArray(l) ? l : [l, fg];
      c.font = `700 ${fs}px Fredoka`; const m = c.measureText(txt).width; if (m > W * .88) { fs *= W * .88 / m; c.font = `700 ${fs}px Fredoka`; }
      c.lineJoin = 'round'; c.lineWidth = fs * .16; c.strokeStyle = 'rgba(40,18,4,.75)'; c.strokeText(txt, W / 2, y + lh / 2); c.fillStyle = col; c.fillText(txt, W / 2, y + lh / 2); y += lh; });
  });
  g.add(mesh(rb(w + .24, h + .24, .22, .08), mat(edge), 0, post + h / 2, 0));
  const f = mesh(new THREE.PlaneGeometry(w, h), mat(0xffffff, { map: tex, roughness: .6, emissive: 0xffffff, emissiveMap: tex, emissiveIntensity: .22 }), 0, post + h / 2, .115, false); g.add(f);
  if (post > 0) for (const s of [-1, 1]) g.add(mesh(rb(.22, post + .3, .22, .05), mat(edge), s * w * .34, post / 2, -.02));
  return g;
}

// ---------- cast ----------
const headGeo = (() => { const p = [[0, -.55], [.44, -.55], [.55, -.52], [.61, -.44], [.63, -.3], [.63, .3], [.61, .44], [.55, .52], [.44, .55], [0, .55]].map(a => new THREE.Vector2(...a)); return new THREE.LatheGeometry(p, 32); })();
const decalGeo = new THREE.CylinderGeometry(.642, .642, 1.12, 24, 1, true, -.92, 1.84);
export function person({ skin = 0xf5cfa8, shirt = 0x4dabf7, sleeve, pants = 0x2b3a67, shoe = 0xf4f4f4, hair = 'swoop', hairColor = 0x23263a, dress = false, glasses = false, emblem = null, beard = null, hat = null, scale = .55 } = {}) {
  const root = grp(), body = grp(); root.add(body); root.scale.setScalar(scale);
  const sk = mat(skin, { roughness: .42 }), sh = mat(shirt), sl = mat(sleeve ?? shirt), pa = mat(pants), so = mat(shoe), hm = mat(hairColor, { roughness: .45 });
  const torso = mesh(rb(1.5, 1.5, .8, .1), sh, 0, 2.25, 0); body.add(torso);
  if (emblem) body.add(mesh(new THREE.PlaneGeometry(1.0, 1.0), mat(0xffffff, { map: emblem, transparent: true }), 0, 2.28, .407, false));
  if (dress) { const d = mesh(cyl(.82, 1.12, 1.5, 24), sh, 0, 1.15, 0); d.scale.z = .72; body.add(d); body._dress = d; }
  const neck = grp(0, 3.0, 0), head = mesh(headGeo, sk, 0, .56, 0); neck.add(head); body.add(neck);
  const fm = new THREE.MeshBasicMaterial({ map: FACES.smile, transparent: true, depthWrite: false, toneMapped: false });
  const face = new THREE.Mesh(decalGeo, fm); face.position.y = .54; neck.add(face);
  const H = grp(0, .56, 0); neck.add(H);
  const cap = (r = .7, a = .5, y = .12) => H.add(mesh(new THREE.SphereGeometry(r, 24, 12, 0, 6.3, 0, Math.PI * a), hm, 0, y, -.03));
  if (hair === 'swoop') { cap(.76, .5, .1); const tuft = (x, y, z, sx, sy, sz, rx, ry, rz) => { const m = mesh(sph(1, 16, 12), hm, x, y, z); m.scale.set(sx, sy, sz); m.rotation.set(rx, ry, rz); H.add(m); };
    for (const [x, y, rz, k] of [[-.5, .48, .6, .9], [-.22, .54, .45, 1], [.1, .56, .3, 1], [.4, .53, -.1, .95], [.6, .42, -.35, .8]]) tuft(x, y, .5 - Math.abs(x) * .32, .17 * k, .3 * k, .16, -.25, x * .8, rz);
    for (const [x, y, z, rx, rz, l] of [[-.3, .84, .12, .2, .55, .5], [.02, .94, .05, .1, .15, .62], [.34, .86, .02, 0, -.4, .52], [.1, .82, -.34, -.7, -.1, .5]]) { const c = mesh(new THREE.ConeGeometry(.27, l, 14), hm, x, y, z); c.rotation.set(rx, 0, rz); H.add(c); } }
  if (hair === 'bun') { cap(.76, .5, .1); H.add(mesh(sph(.36), hm, 0, .92, -.12)); for (const s of [-1, 1]) H.add(mesh(sph(.22), hm, s * .58, .18, .14)); }
  if (hair === 'bowl') { cap(.77, .53, .08); H.add(mesh(rb(1.12, .24, .2, .08), hm, 0, .34, .54)); }
  if (hair === 'pigtails') { cap(.76, .5, .1); for (const s of [-1, 1]) { H.add(mesh(sph(.29), hm, s * .82, .22, -.08)); H.add(mesh(sph(.12), mat(0xff5fa2), s * .66, .3, -.04)); } }
  if (hair === 'bald') for (const s of [-1, 1]) H.add(mesh(rb(.16, .34, .5, .07), hm, s * .62, -.02, -.12));
  if (hair === 'long') { cap(.76, .52, .1); H.add(mesh(rb(1.3, 1.2, .4, .16), hm, 0, -.3, -.46)); }
  if (hat === 'top') { H.add(mesh(cyl(.92, .92, .1, 28), mat(0x23232b), 0, .52, 0)); H.add(mesh(cyl(.6, .62, .85, 28), mat(0x23232b), 0, .98, 0)); H.add(mesh(cyl(.635, .635, .18, 28), mat(0xd92f3a), 0, .66, 0)); }
  if (hat === 'beanie') { H.add(mesh(new THREE.SphereGeometry(.73, 24, 12, 0, 6.3, 0, 1.6), mat(0x3b82f6), 0, .16, 0)); H.add(mesh(sph(.2), mat(0xffffff), 0, .95, 0)); }
  if (glasses) { const gm = mat(0x3a2b55); for (const s of [-1, 1]) { const r = mesh(new THREE.TorusGeometry(.215, .032, 8, 24), gm, s * .235, .06, .645); r.rotation.y = s * .32; H.add(r); } H.add(mesh(box(.14, .035, .035), gm, 0, .07, .7)); }
  if (beard) { const bm = mat(beard, { roughness: .7 }), B = grp(0, -.34, .52); B.name = 'beard'; H.add(B); const c = mesh(new THREE.ConeGeometry(.5, 2.0, 12), bm, 0, -.92, .1); c.rotation.x = Math.PI; c.scale.z = .5; B.add(c); for (const s of [-1, 1]) { const m = mesh(sph(.2), bm, s * .2, .13, .1); m.scale.set(1.3, .6, .6); m.rotation.z = -s * .3; B.add(m); } }
  if (hair === 'bald' && !beard) for (const s of [-1, 1]) { const m = mesh(sph(.16), hm, s * .15, -.1, .66); m.scale.set(1.3, .55, .5); m.rotation.z = -s * .35; H.add(m); }
  const arm = s => { const p = grp(s * 1.1, 2.86, 0); p.add(mesh(rb(.66, 1.0, .7, .1), sl, 0, -.34, 0)); p.add(mesh(rb(.6, .66, .64, .12), sk, 0, -1.04, 0)); body.add(p); return p; };
  const leg = s => { const p = grp(s * .38, 1.5, 0); p.add(mesh(rb(.7, 1.3, .74, .08), pa, 0, -.64, 0)); p.add(mesh(rb(.74, .3, .96, .1), so, 0, -1.35, .09)); body.add(p); return p; };
  const P = { root, body, neck, H, armL: arm(-1), armR: arm(1), legL: leg(-1), legR: leg(1), face(n) { fm.map = FACES[n]; } };
  P.reset = () => { root.visible = true; body.position.set(0, 0, 0); body.rotation.set(0, 0, 0); body.scale.set(1, 1, 1); neck.rotation.set(0, 0, 0); neck.position.set(0, 3, 0); for (const k of ['armL', 'armR', 'legL', 'legR']) P[k].rotation.set(0, 0, 0); P.armL.rotation.z = -.06; P.armR.rotation.z = .06; root.rotation.set(0, 0, 0); };
  P.at = (x, y, z, ry = 0) => { root.position.set(x, y, z); root.rotation.set(0, ry, 0); return P; };
  P.run = (ph, k = 1) => { const s = Math.sin(ph); P.legL.rotation.x = s * .95 * k; P.legR.rotation.x = -s * .95 * k; P.armL.rotation.x = -s * 1.1 * k; P.armR.rotation.x = s * 1.1 * k; body.position.y = Math.abs(Math.cos(ph)) * .22 * k; body.rotation.x = .16 * k; };
  P.sit = () => { P.legL.rotation.x = P.legR.rotation.x = -1.5; };
  return P;
}

export function duck() {
  const g = grp(), y = mat(0xffd43b, { roughness: .35 }), o = mat(0xff8a1f), b = grp(); g.add(b);
  const bd = mesh(sph(.4), y, 0, .34, 0); bd.scale.set(1, .82, 1.15); b.add(bd);
  const tail = mesh(new THREE.ConeGeometry(.16, .34, 8), y, 0, .5, -.46); tail.rotation.x = -.9; b.add(tail);
  const h = grp(0, .78, .14); b.add(h); h.add(mesh(sph(.36), y));
  for (const s of [-1, 1]) { h.add(mesh(sph(.15), mat(0xffffff, { roughness: .1 }), s * .17, .1, .25)); h.add(mesh(sph(.088), mat(0x111111, { roughness: .05 }), s * .165, .1, .345)); h.add(mesh(sph(.026), new THREE.MeshBasicMaterial({ color: 0xffffff }), s * .145, .145, .425)); }
  const up = mesh(sph(.17), o, 0, -.06, .38); up.scale.set(1.15, .38, 1.05); h.add(up); const lo = mesh(sph(.14), o, 0, -.11, .35); lo.scale.set(1.05, .3, 1); h.add(lo);
  const tuft = mesh(new THREE.ConeGeometry(.06, .26, 6), y, 0, .42, 0); tuft.rotation.z = .3; h.add(tuft);
  const w = [-1, 1].map(s => { const p = grp(s * .38, .42, 0), m = mesh(sph(.2), y, 0, -.08, -.04); m.scale.set(.35, .8, 1.2); p.add(m); b.add(p); return p; });
  const scarf = mesh(new THREE.TorusGeometry(.27, .085, 10, 24), glow(0xffc233, .5), 0, .56, .08); scarf.rotation.x = 1.45; b.add(scarf); scarf.visible = false;
  return { root: g, b, h, wL: w[0], wR: w[1], scarf, quack(k) { lo.position.y = -.11 - .12 * k; up.position.y = -.06 + .03 * k; }, reset() { g.visible = true; b.position.set(0, 0, 0); b.rotation.set(0, 0, 0); b.scale.set(1, 1, 1); h.rotation.set(0, 0, 0); w[0].rotation.z = w[1].rotation.z = 0; this.quack(0); scarf.visible = false; } };
}

export function giantCat() {
  const g = grp(0, 0, -60), O = mat(0xff9a3d, { roughness: .5 }), D = mat(0xe06a1c, { roughness: .5 }), W = mat(0xfff3e0, { roughness: .5 }), K = mat(0x17171c, { roughness: .12 }), P = mat(0xff8fa8);
  const body = mesh(rb(21, 27, 16, 5, 5), O, 0, 13, 0); g.add(body);
  g.add(mesh(rb(11, 17, 3, 1.4), W, 0, 13, 7.4));
  for (const [y, s] of [[20, 1], [15.5, 1.1], [11, 1]]) for (const x of [-1, 1]) g.add(mesh(rb(4.2 * s, 1.7, 9, .8), D, x * 9.1, y, 2.5));
  for (const s of [-1, 1]) { g.add(mesh(rb(8.5, 5.5, 11, 2.4, 4), O, s * 9.5, 2.6, 7)); g.add(mesh(rb(7.4, 3.6, 3, 1.4, 4), W, s * 9.5, 1.9, 12)); }
  const tail = grp(9, 3, -5), seg = []; let p = tail; for (let i = 0; i < 7; i++) { const j = grp(0, i ? 5 : 0, 0); j.add(mesh(new THREE.CapsuleGeometry(2.1 - i * .1, 4.6, 6, 14), i > 5 ? W : i % 2 ? D : O, 0, 2.5, 0)); p.add(j); seg.push(j); p = j; } g.add(tail);
  const head = grp(0, 27, 2); g.add(head);
  head.add(mesh(rb(25, 18.5, 17, 5.2, 6), O, 0, 8, 1));
  for (const s of [-1, 1]) { const e = mesh(new THREE.ConeGeometry(5.4, 9.5, 4), O, s * 8, 19.4, 0); e.rotation.set(0, Math.PI / 4, -s * .14); e.scale.z = .7; head.add(e); const i = mesh(new THREE.ConeGeometry(3.1, 6.2, 4), P, s * 8, 18.7, 2.1); i.rotation.set(0, Math.PI / 4, -s * .14); i.scale.z = .5; head.add(i);
    for (const [y, a] of [[4.6, .1], [2.8, -.06]]) { const w = mesh(cyl(.13, .13, 9, 6), W, s * 13.2, y, 8.4, false); w.rotation.z = Math.PI / 2 + s * a; head.add(w); }
    for (const y of [9.8, 6.6]) head.add(mesh(rb(3.2, 1.5, 7, .7), D, s * 11.6, y, 2.5)); }
  for (const [x, h] of [[-4, 4.4], [0, 6], [4, 4.4]]) head.add(mesh(rb(1.9, h, 5, .8), D, x, 17.2 - h / 2 + .4, 7.6));
  const muz = mesh(rb(10.5, 6.2, 4, 2, 5), W, 0, 2.9, 9.4); head.add(muz);
  head.add(mesh(rb(2.6, 1.6, 1.2, .55), P, 0, 5.2, 11.4));
  const eyes = [], lids = [];
  for (const s of [-1, 1]) { const e = grp(s * 5.9, 9.4, 9.3); head.add(e);
    const w = mesh(sph(3.35, 32, 24), mat(0xf6ffd0, { roughness: .08 }), 0, 0, 0, false); w.scale.set(1, 1.12, .36); e.add(w);
    const ir = grp(0, 0, 0); e.add(ir); const i = mesh(sph(2.55, 28, 20), mat(0x56d364, { roughness: .08 }), 0, 0, .55, false); i.scale.set(1, 1.1, .3); ir.add(i);
    const pu = mesh(sph(1.9, 24, 18), K, 0, 0, .98, false); pu.scale.set(.75, 1.15, .3); ir.add(pu);
    const hl = new THREE.Mesh(sph(.62, 12, 10), new THREE.MeshBasicMaterial({ color: 0xffffff })); hl.position.set(-.8, 1.35, 1.4); hl.scale.z = .3; ir.add(hl); eyes.push([ir, pu]);
    const lg = rb(7.4, 8.2, 2.8, 1); lg.translate(0, -4.1, 0); const l = mesh(lg, O, 0, 4.3, .5); e.add(l); lids.push(l); }
  const mS = grp(0, 2.6, 11.5); for (const s of [-1, 1]) { const a = mesh(new THREE.TorusGeometry(1.35, .25, 8, 16, Math.PI), K, s * 1.35, .6, 0, false); a.rotation.z = Math.PI; mS.add(a); } head.add(mS);
  const mO = mesh(sph(1.8), mat(0x7a1c2e), 0, 1.9, 11.0, false); mO.scale.set(1, 1.15, .35); head.add(mO);
  const mkArm = s => { const a = grp(s * 8.6, 23, 5); a.add(mesh(rb(7, 19, 7.4, 3, 5), O, 0, -7.5, 0)); a.add(mesh(rb(7.3, 1.6, 7.7, .7), D, 0, -5, 0)); a.add(mesh(rb(7.3, 1.6, 7.7, .7), D, 0, -9, 0)); const pw = grp(0, -17.5, .4); pw.add(mesh(rb(8, 6.4, 8.6, 2.9, 5), W)); pw.add(mesh(sph(1.7), P, 0, -2.4, 1.6)); for (const x of [-2.3, 0, 2.3]) pw.add(mesh(sph(.95), P, x, -2.2, 3.6)); a.add(pw); g.add(a); return a; };
  const aL = mkArm(-1), aR = mkArm(1);
  // glowing sweater (hidden until the ending)
  const kt = knitTex(); kt.repeat.set(5, 6); const kt2 = knitTex(); kt2.repeat.set(2, 3);
  const km = new THREE.MeshStandardMaterial({ map: kt, emissive: 0xffb52e, emissiveMap: kt, emissiveIntensity: .3, roughness: .8, toneMapped: false }), km2 = new THREE.MeshStandardMaterial({ map: kt2, emissive: 0xffb52e, emissiveMap: kt2, emissiveIntensity: .3, roughness: .8, toneMapped: false });
  const sw = grp(); g.add(sw); sw.add(mesh(rb(23.4, 24, 19.6, 5.5, 5), km, 0, 15.2, .3)); sw.add(mesh(rb(17, 4.6, 15, 2.2, 4), km2, 0, 27.2, 1)); sw.add(mesh(rb(24, 3.2, 20.2, 1.5), km2, 0, 4.4, .3));
  const slv = [aL, aR].map(a => { const m = mesh(rb(8.4, 15.5, 8.8, 3, 5), km2, 0, -5.6, 0); a.add(m); return m; });
  return { root: g, head, tail, seg, aL, aR, eyes, lids, sw, slv,
    sweater(on) { sw.visible = on; slv.forEach(m => m.visible = on); }, mouth(k) { mO.visible = k > 0; mS.visible = k <= 0; mO.scale.set(k, 1.15 * k, .35); },
    look(x, y, k = 1) { eyes.forEach(([i, p]) => { i.position.set(x * 1.0, y * 1.0, 0); p.scale.x = .75 * k; }); }, lid(k) { lids.forEach(l => { l.scale.y = Math.max(.01, k); l.visible = k > .02; }); },
    reset() { g.visible = true; g.position.set(0, 0, -60); g.scale.setScalar(1); g.rotation.set(0, 0, 0); head.rotation.set(0, 0, 0); head.position.set(0, 27, 2); aL.rotation.set(0, 0, 0); aR.rotation.set(0, 0, 0); this.sweater(false); this.mouth(0); this.look(0, 0); this.lid(0); },
    wag(t, a = 1) { tail.rotation.z = -.95; seg.forEach((s, i) => { if (i) s.rotation.z = (.2 + Math.sin(t * 2.2 - i * .55) * .13 * a); }); } };
}

export function yarnBall(base, wind, em, seed = 5, r = 5) {
  const g = grp(), core = new THREE.Mesh(sph(r, 40, 28), new THREE.MeshStandardMaterial({ color: base, emissive: base, emissiveIntensity: em, roughness: .8, toneMapped: false })); g.add(core);
  const wm = new THREE.MeshStandardMaterial({ color: wind, emissive: wind, emissiveIntensity: em, roughness: .8, toneMapped: false }), R = rng(seed), sets = 9;
  for (let s = 0; s < sets; s++) { const G = grp(); G.rotation.set(R() * 6, R() * 6, R() * 6); for (let i = -2; i <= 2; i++) { const o = i * r * .115, tr = new THREE.Mesh(new THREE.TorusGeometry(Math.sqrt(r * r - o * o) * (1.0 + s * .0025), r * .034, 6, 56), wm); tr.position.z = o; G.add(tr); } g.add(G); }
  return { root: g, core: core.material, wind: wm };
}

// ---------- world ----------
export function buildWorld(scene) {
  loadFaces();
  const W = { snowables: [], t: {} }, gt = glowTex(), rt = rayTex();
  const snowMat = (c, s = 0xeaf4ff, o = {}) => { const m = mat(c, o); W.snowables.push([m, new THREE.Color(c), new THREE.Color(s)]); return m; };
  W.sprite = (color, s, o = 1) => { const p = new THREE.Sprite(new THREE.SpriteMaterial({ map: gt, color, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: o, fog: false })); p.scale.setScalar(s); return p; };
  // sky dome
  W.sky = new THREE.Mesh(new THREE.SphereGeometry(420, 32, 24), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { a: { value: new THREE.Color() }, b: { value: new THREE.Color() } }, vertexShader: 'varying float h;void main(){h=normalize(position).y;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform vec3 a,b;varying float h;void main(){gl_FragColor=vec4(mix(b,a,smoothstep(-.02,.55,h)),1.);\n#include <colorspace_fragment>\n}' })); scene.add(W.sky);
  { const R = rng(3), p = []; for (let i = 0; i < 700; i++) { const a = R() * 6.283, y = .03 + R() * .95, q = Math.sqrt(1 - y * y); p.push(Math.cos(a) * q * 390, y * 390, Math.sin(a) * q * 390); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); W.stars = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xfff8dc, size: 5, sizeAttenuation: false, transparent: true, fog: false, map: gt, depthWrite: false })); scene.add(W.stars); }
  // ---- town ----
  const T = W.town = grp(); scene.add(T);
  const grass = snowMat(0x5cc93f, 0xe6f0fb, { roughness: .85 }), leaf = [snowMat(0x37a845, 0xd8e8f5), snowMat(0x4cc255, 0xe4f0fa), snowMat(0x2f9150, 0xc9dcec)];
  const gnd = mesh(new THREE.CircleGeometry(260, 48), grass, 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; T.add(gnd);
  const R = rng(11), road = snowMat(0xd9c7a0, 0xdbe6f3, { roughness: .8 }), st = [snowMat(0xcdb98e, 0xd2dfee), snowMat(0xe4d5b2, 0xe6eef8)];
  T.add(mesh(rb(8.4, .12, 66, .05), road, 0, .02, -10, false));
  for (let i = 0; i < 130; i++) { const s = mesh(rb(.7 + R() * .6, .1, .55 + R() * .4, .05, 1), st[i % 2], (R() - .5) * 7.4, .07, 22 - R() * 62, false); s.rotation.y = R() * .5; T.add(s); }
  for (const [x, z, r, h] of [[-52, -58, 34, 15], [50, -64, 36, 17], [-30, -96, 38, 20], [34, -104, 44, 22], [-80, -30, 34, 12], [82, -34, 36, 13]]) { const m = mesh(sph(1, 36, 20), leaf[0], x, -1, z, false); m.scale.set(r, h, r); T.add(m); }
  const roofs = [0xe2483d, 0x3b7ddd, 0xf08c1a, 0x8b5cf6, 0x17a589].map(c => snowMat(c, 0xf4f9ff)), glass = W.glass = new THREE.MeshStandardMaterial({ color: 0x9fdcff, emissive: 0xffc94d, emissiveIntensity: 0, roughness: .12 }), white = mat(0xfffaf0), wood = mat(0x8a5a33), brick = mat(0xb5533c);
  const house = (x, z, col, ri, { s = 1, chimney = true, door = 0xb5472f } = {}) => { const g = grp(x, 0, z); g.scale.setScalar(s); T.add(g);
    g.add(mesh(rb(6.2, 5, 5.6, .14), mat(col), 0, 2.5, 0)); g.add(mesh(rb(6.5, .5, 5.9, .1), white, 0, .22, 0));
    const rf = mesh(cyl(.0, 4.95, 3.6, 4), roofs[ri], 0, 6.75, 0); rf.geometry = new THREE.ConeGeometry(4.95, 3.6, 4); rf.rotation.y = Math.PI / 4; rf.scale.z = .94; g.add(rf); g.add(mesh(rb(7, .34, 6.5, .1), roofs[ri], 0, 5.0, 0));
    if (chimney) { g.add(mesh(rb(1, 2.8, 1, .08), brick, 1.9, 7.2, -.4)); g.add(mesh(rb(1.25, .35, 1.25, .08), snowMat(0x8f3f2c, 0xffffff), 1.9, 8.6, -.4)); }
    for (const wx of [-1.85, 1.85]) { g.add(mesh(rb(1.6, 1.7, .2, .06), white, wx, 3.05, 2.8)); g.add(mesh(rb(1.26, 1.36, .2, .04), glass, wx, 3.05, 2.85, false)); g.add(mesh(box(.1, 1.36, .1), white, wx, 3.05, 2.95, false)); g.add(mesh(box(1.26, .1, .1), white, wx, 3.05, 2.95, false)); g.add(mesh(rb(1.7, .34, .5, .08), wood, wx, 2.02, 3.0)); for (const f of [-.5, 0, .5]) g.add(mesh(sph(.17, 10, 8), mat([0xff5d8f, 0xffe066, 0xff7b3d][Math.round(f * 2 + 1)]), wx + f, 2.3, 3.05)); }
    const dp = grp(-.7, .4, 2.86); g.add(mesh(rb(1.8, 2.9, .2, .06), white, 0, 1.7, 2.76)); dp.add(mesh(rb(1.4, 2.5, .16, .06), mat(door), .7, 1.25, 0)); dp.add(mesh(sph(.11), mat(0xffd43b, { metalness: .5 }), 1.2, 1.2, .14)); g.add(dp); g.add(mesh(rb(2.2, .3, 1.1, .08), mat(0xbfb6a5), 0, .15, 3.3)); g.door = dp; return g; };
  const tree = (x, z, s = 1, k = 0) => { const g = grp(x, 0, z); g.scale.setScalar(s); g.add(mesh(rb(.7, 2.4, .7, .12), wood, 0, 1.2, 0)); g.add(mesh(rb(3.4, 2.4, 3.4, .75, 4), leaf[k], 0, 3.2, 0)); g.add(mesh(rb(2.4, 1.9, 2.4, .65, 4), leaf[(k + 1) % 3], 0, 4.9, 0)); T.add(g); };
  W.gHouse = house(8.6, 3, 0xb794f6, 3, { door: 0x6d3fc0 });
  W.doorGlow = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 2.5), new THREE.MeshBasicMaterial({ color: 0xffe28a, toneMapped: false })); W.doorGlow.position.set(0, 1.65, 2.875); W.gHouse.add(W.doorGlow);
  house(-9, 5, 0xff8787, 1); house(-9.4, -14, 0xffe066, 0); house(9.2, -8, 0x74c0fc, 0, { chimney: false }); house(9.6, -19, 0xff922b, 4); house(-9.6, -25, 0x63e6be, 2, { chimney: false }); house(17.5, -13, 0xffa8c5, 1, { s: 1.05 }); house(-18, -8, 0xa5d8ff, 2); house(-17.6, -20, 0xffc9c9, 3); house(18.4, -26, 0xffec99, 2); house(8.4, -31, 0xf783ac, 3); house(-8.2, -36, 0x91a7ff, 0); house(18, 2, 0x8ce99a, 0); house(-18.5, 4, 0xffd8a8, 4);
  for (const [x, z, s, k] of [[-14, 11, 1, 0], [14.2, 10, 1.1, 1], [-14, -2, .9, 2], [14, -3, .95, 0], [-13.6, -20, 1, 1], [14, -23, 1, 2], [-24, -14, 1.3, 0], [25, -8, 1.3, 1], [-25, 2, 1.2, 1], [25, -20, 1.4, 0], [-14, -31, 1.1, 0], [14, -34, 1.1, 1], [5.4, -40, 1, 2], [-26, -30, 1.5, 2], [27, -36, 1.6, 2]]) tree(x, z, s, k);
  for (const [x, z] of [[-4.9, 9], [4.9, -2.5], [-4.9, -10], [4.9, -16], [-4.9, -24], [4.9, -28]]) { T.add(mesh(cyl(.12, .17, 4.4, 10), mat(0x2f3b52), x, 2.2, z)); T.add(mesh(sph(.42), W.lamp = W.lamp || new THREE.MeshStandardMaterial({ color: 0xfff3c4, emissive: 0xffd070, emissiveIntensity: 0 }), x, 4.6, z)); }
  { const fl = [0xff5d8f, 0xffffff, 0xffe066, 0xb197fc].map(c => mat(c)), g1 = new THREE.ConeGeometry(.14, .6, 5), g2 = sph(.17, 8, 6), n = 420, tuft = new THREE.InstancedMesh(g1, leaf[1], n), fls = fl.map(m => new THREE.InstancedMesh(g2, m, 60)), M = new THREE.Matrix4(); let i = 0; while (i < n) { const x = (R() - .5) * 60, z = 24 - R() * 60; if (Math.abs(x) < 4.6) continue; M.makeTranslation(x, .25, z); tuft.setMatrixAt(i++, M); } T.add(tuft); W.flowers = grp(); T.add(W.flowers); fls.forEach(f => { let j = 0; while (j < 60) { const x = (R() - .5) * 54, z = 24 - R() * 50; if (Math.abs(x) < 4.8) continue; M.makeTranslation(x, .42, z); f.setMatrixAt(j++, M); } W.flowers.add(f); }); }
  W.clouds = grp(); scene.add(W.clouds); W.cloudMat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 1, emissive: 0xffffff, emissiveIntensity: .25 });
  for (const [x, y, z, s] of [[-32, 54, -96, 2.6], [30, 62, -110, 3], [-14, 78, -130, 3.4], [44, 40, -92, 2.2], [-50, 36, -90, 2.4], [6, 92, -140, 3]]) { const c = grp(x, y, z); for (const [a, b, r] of [[-2.7, 0, 1.6], [-.9, .8, 2.1], [1.2, .5, 2.3], [3, -.1, 1.5]]) c.add(mesh(sph(r, 18, 14), W.cloudMat, a, b, 0, false)); c.scale.set(s, s * .8, s); W.clouds.add(c); }
  // sun + thread
  const sb = yarnBall(0xffd23a, 0xffbf24, .9); W.sun = sb.root; W.sunM = sb; scene.add(W.sun); W.sunGlow = W.sprite(0xffb938, 34, .75); W.sun.add(W.sunGlow);
  W.threadM = new THREE.MeshStandardMaterial({ color: 0xffc62e, emissive: 0xffae1a, emissiveIntensity: .8, roughness: .6, toneMapped: false }); W.thread = new THREE.Mesh(new THREE.BufferGeometry(), W.threadM); W.thread.frustumCulled = false; scene.add(W.thread);
  W.setThread = (pts, r = .075, seg = 60) => { W.thread.visible = true; W.thread.geometry.dispose(); W.thread.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => V(...p))), seg, r, 6); };
  W.chimney = [10.5, 8.8, 2.6];
  // signs
  const put = (s, x, y, z, ry = 0) => { s.position.set(x, y, z); s.rotation.y = ry; scene.add(s); return s; };
  W.sYears = put(sign([['YEARS: 300', '#ffe066'], 'MISSES: 0'], { w: 6, h: 3.4, post: 2.4 }), -2, 0, 6, .12);
  W.sSchool = put(sign(['SCHOOL', ['OPENS WHEN CAT WAKES UP', '#ffe066']], { w: 5.4, h: 2.1, post: 0, bg: '#2d6a4f', edge: '#f1e3c4', sizes: [1.35, .8] }), -30, 0, 0);
  W.sDays = put(sign(['DAYS WITHOUT SUN', ['9', '#ff6b6b']], { w: 4.6, h: 3, post: 1.9, sizes: [.8, 1.5] }), 2.6, 0, 4, -.2);
  const cal = d => sign([d], { w: 1.7, h: 1.6, post: 1.5, bg: '#ffffff', fg: '#ff5a4f', edge: '#d6453b' }); W.cal = ['MON', 'WED'].map(d => put(cal(d), 1.9, 0, 9, -.15));
  // school set (own spot on the left meadow)
  const S = W.school = grp(-60, 0, 40); scene.add(S); { const f = mesh(new THREE.CircleGeometry(70, 32), grass, 0, .0, 0, false); f.rotation.x = -Math.PI / 2; S.add(f); S.add(mesh(rb(15, 9, 7, .2), mat(0xe8574a), 0, 4.5, -6)); S.add(mesh(rb(15.8, .8, 7.8, .15), white, 0, 9.2, -6)); const rf = mesh(new THREE.ConeGeometry(4.4, 4, 4), roofs[1], 0, 13.6, -5); rf.rotation.y = Math.PI / 4; S.add(mesh(rb(5, 3.4, 5, .15), mat(0xe8574a), 0, 10.4, -5)); S.add(rf); const ck = mesh(cyl(1.15, 1.15, .22, 28), white, 0, 10.7, -2.45); ck.rotation.x = Math.PI / 2; S.add(ck); S.add(mesh(box(.12, .8, .1), mat(0x222222), 0, 11.0, -2.3)); S.add(mesh(box(.6, .12, .1), mat(0x222222), .25, 10.7, -2.3));
    for (const x of [-5.6, -3.4, 3.4, 5.6]) for (const y of [2.6, 6.2]) { S.add(mesh(rb(1.5, 1.8, .2, .05), white, x, y, -2.5)); S.add(mesh(rb(1.2, 1.5, .2, .04), glass, x, y, -2.44, false)); } S.add(mesh(rb(3.4, 3.8, .3, .1), white, 0, 1.9, -2.5)); for (const s of [-1, 1]) S.add(mesh(rb(1.45, 3.4, .2, .05), mat(0x2f5fb3), s * .75, 1.7, -2.36)); S.add(mesh(rb(.7, .5, .3, .1), mat(0xffd43b), 0, 1.7, -2.15));
    const c = mesh(rb(3.6, .1, .14, .04), mat(0x666c7a), 0, 1.9, -2.14); c.rotation.z = .32; S.add(c); const c2 = c.clone(); c2.rotation.z = -.32; S.add(c2); W.sSchool.position.set(-60, 5.05, 37.72); S.add(mesh(rb(5, .1, 16, .04), road, 0, .03, 6, false)); S.add(mesh(rb(6.4, .3, 1.1, .1), wood, 0, 1.05, 2.2)); for (const x of [-2.6, 2.6]) S.add(mesh(rb(.3, 1, .9, .06), wood, x, .5, 2.2)); for (const [x, z] of [[-9.5, 0], [9.5, -1]]) { S.add(mesh(rb(.7, 2.4, .7, .12), wood, x, 1.2, z)); S.add(mesh(rb(3.6, 2.8, 3.6, .8, 4), leaf[0], x, 3.6, z)); } }
  // grandma's room
  const I = W.room = grp(200, 0, 0); scene.add(I); { const wall = mat(0xc98ab0, { roughness: .9, map: canvasTex(256, 256, g => { g.fillStyle = '#ffffff'; g.fillRect(0, 0, 256, 256); g.fillStyle = 'rgba(120,40,110,.13)'; for (let i = 0; i < 4; i++) g.fillRect(i * 64, 0, 30, 256); }) }); wall.map.wrapS = wall.map.wrapT = THREE.RepeatWrapping; wall.map.repeat.set(5, 1);
    const fl = mesh(rb(20, .4, 22, .05), mat(0xa9713f, { roughness: .6 }), 0, -.2, 2, false); I.add(fl); for (let i = -9; i < 10; i += 1.4) I.add(mesh(box(.06, .02, 22), mat(0x7a4e28), i, .01, 2, false)); I.add(mesh(box(20, 24, .4), wall, 0, 12, -7, false)); for (const s of [-1, 1]) { const w = mesh(box(.4, 24, 22), wall, s * 9, 12, 2, false); I.add(w); } I.add(mesh(rb(18, .8, .3, .06), white, 0, .4, -6.7));
    const rug = mesh(cyl(4.4, 4.4, .1, 40), mat(0x5f3dc4, { roughness: .9 }), 0, .05, 1); I.add(rug); I.add(mesh(cyl(3.6, 3.6, .12, 40), mat(0xf783ac, { roughness: .9 }), 0, .06, 1)); I.add(mesh(cyl(2.4, 2.4, .14, 40), mat(0xffe8cc, { roughness: .9 }), 0, .07, 1));
    const F = grp(-5.6, 0, -5.8); I.add(F); F.add(mesh(rb(4, 4.4, 1.8, .12), brick, 0, 2.2, 0)); F.add(mesh(rb(4.6, .5, 2.3, .1), wood, 0, 4.5, .1)); F.add(mesh(rb(2.4, 2.5, .5, .1), mat(0x1c1210), 0, 1.3, .75)); F.add(mesh(rb(2.4, 20, 1.3, .1), brick, 0, 14, -.2)); for (const x of [-.5, 0, .5]) { const f = mesh(new THREE.ConeGeometry(.36, 1.1 + Math.abs(x) * -.6, 8), glow(0xff8a1f, 1.4), x, .75, 1.05, false); F.add(f); }
    const fr = grp(3.4, 4.9, -6.7); I.add(fr); fr.add(mesh(rb(3.1, 2.5, .2, .08), mat(0xd9a520, { metalness: .4 }), 0, 0, 0)); fr.add(mesh(new THREE.PlaneGeometry(2.7, 2.1), new THREE.MeshStandardMaterial({ map: canvasTex(540, 420, g => { g.fillStyle = '#fff4dc'; g.fillRect(0, 0, 540, 420); g.fillStyle = '#d6336c'; g.textAlign = 'center'; g.font = '700 74px Fredoka'; g.fillText('MY', 270, 88); g.fillText('SWEET BOY', 270, 392); g.fillStyle = '#ff9a3d'; g.beginPath(); g.roundRect(180, 140, 180, 150, 44); g.fill(); g.beginPath(); g.moveTo(186, 170); g.lineTo(200, 104); g.lineTo(246, 146); g.moveTo(354, 170); g.lineTo(340, 104); g.lineTo(294, 146); g.fill(); g.fillStyle = '#222'; g.beginPath(); g.arc(234, 208, 15, 0, 7); g.arc(306, 208, 15, 0, 7); g.fill(); }) }), 0, 0, .12, false)); W.frame = fr;
    I.add(mesh(cyl(.08, .08, 4.6, 10), mat(0x7a4e28), 5.4, 2.3, -3)); I.add(mesh(cyl(.6, 1.15, 1.2, 24), W.shade = glow(0xffd9a0, .9), 5.4, 4.8, -3, false)); I.add(mesh(cyl(.8, .8, .16, 20), mat(0x7a4e28), 5.4, .1, -3));
    const bk = mesh(cyl(1, .8, .9, 20), mat(0xc58b4e), 2.6, .5, 2.2); I.add(bk); }
  W.chair = () => { const g = grp(), m = mat(0x7b4a24); g.add(mesh(rb(1.9, .2, 1.7, .08), m, 0, 1.5, 0)); g.add(mesh(rb(1.9, .25, 1.7, .12), mat(0xe64980), 0, 1.68, 0)); for (const x of [-.8, -.4, 0, .4, .8]) g.add(mesh(rb(.16, 2.5, .16, .05), m, x, 2.8, -.86)); g.add(mesh(rb(2, .4, .22, .1), m, 0, 4.05, -.86)); for (const s of [-1, 1]) { g.add(mesh(rb(.2, .16, 1.7, .06), m, s * 1.02, 2.55, -.05)); for (const z of [-.7, .65]) g.add(mesh(rb(.18, 2.3, .18, .05), m, s * .95, 1.4, z)); const r = mesh(new THREE.TorusGeometry(3, .1, 8, 24, 1.1), m, s * .95, 3.1, 0); r.rotation.set(0, Math.PI / 2, 0); r.rotation.order = 'YXZ'; r.rotation.set(0, Math.PI / 2, -Math.PI / 2 - .55); g.add(r); } return g; };
  // sweater on the wall
  { const s = new THREE.Shape(), p = [[-1.6, 5], [-3.2, 4.6], [-6.6, .4], [-4.9, -.9], [-3.1, 1.5], [-3.1, -5], [3.1, -5], [3.1, 1.5], [4.9, -.9], [6.6, .4], [3.2, 4.6], [1.6, 5]]; s.moveTo(...p[0]); p.slice(1).forEach(a => s.lineTo(...a)); s.quadraticCurveTo(0, 3.7, -1.6, 5); const k = knitTex(); k.repeat.set(.42, .42); W.knitM = new THREE.MeshStandardMaterial({ map: k, emissive: 0xffb52e, emissiveMap: k, emissiveIntensity: .4, roughness: .85, toneMapped: false }); W.sweater = mesh(new THREE.ExtrudeGeometry(s, { depth: .5, bevelSize: .3, bevelThickness: .3, bevelSegments: 4 }), W.knitM, 200, 10.6, -5.9); scene.add(W.sweater); for (const [y, w] of [[-5.1, 6.9]]) W.sweater.add(mesh(rb(w, .9, 1.2, .3), W.knitM, 0, y, .25)); }
  W.lapM = new THREE.MeshStandardMaterial({ map: (() => { const k = knitTex(); k.repeat.set(3, 3); return k; })(), emissive: 0xffa51e, emissiveIntensity: .35, roughness: .85 });
  const nb = yarnBall(0xffb91f, 0xffe07a, .55, 9, 1); W.ball = nb.root; W.ballM = nb; W.ballGlow = W.sprite(0xffb938, 5.5, .6); W.ball.add(W.ballGlow); scene.add(W.ball);
  // god rays
  W.rays = grp(); scene.add(W.rays); W.rayM = new THREE.MeshBasicMaterial({ map: rt, color: 0xffd060, transparent: true, opacity: .4, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, fog: false }); for (let i = 0; i < 14; i++) { const g = new THREE.PlaneGeometry(1.6 + (i % 3), 18); g.translate(0, -9, 0); const m = new THREE.Mesh(g, W.rayM); m.rotation.z = i / 14 * Math.PI * 2; W.rays.add(m); }
  // moon hill (finale)
  const Mh = W.hill = grp(-200, 0, 0); scene.add(Mh); { const h = mesh(sph(1, 48, 24), mat(0x2f8f55, { roughness: .9 }), 0, -9, 0); h.scale.set(20, 10, 14); Mh.add(h); const f = mesh(new THREE.CircleGeometry(200, 40), mat(0x23704a, { roughness: .9 }), 0, -6, -30, false); f.rotation.x = -Math.PI / 2; Mh.add(f); const mb = yarnBall(0xe9ecf5, 0xb9c1d8, .55, 21, 11); W.moon = mb.root; W.moon.position.set(0, 17, -34); Mh.add(W.moon); W.moonGlow = W.sprite(0xa9c1ff, 50, .55); W.moon.add(W.moonGlow); }
  // ice block for That Guy
  W.ice = mesh(rb(2.35, 3.0, 1.5, .16, 3), new THREE.MeshStandardMaterial({ color: 0x9fdcff, transparent: true, opacity: .42, roughness: .04, metalness: .1, emissive: 0x3f8fd0, emissiveIntensity: .25, depthWrite: false }), 0, 0, 0); scene.add(W.ice); { const e = new THREE.MeshBasicMaterial({ color: 0xe6f7ff, transparent: true, opacity: .8 }); for (const [a, b] of [[-1.12, .7], [1.12, .7], [-1.12, -.7], [1.12, -.7]]) { W.ice.add(new THREE.Mesh(cyl(.03, .03, 2.8, 6), e).translateX(a).translateZ(b)); } for (const y of [-1.42, 1.42]) for (const z of [-.7, .7]) { const m = new THREE.Mesh(cyl(.03, .03, 2.2, 6), e); m.rotation.z = Math.PI / 2; m.position.set(0, y, z); W.ice.add(m); } for (const [x, y, l] of [[-.8, .95, .9], [-.62, .8, .6], [.7, -.6, .8], [.88, -.45, .5]]) { const m = new THREE.Mesh(cyl(.035, .035, l, 6), e); m.rotation.z = -.6; m.position.set(x, y, .77); W.ice.add(m); } const cap = mesh(rb(2.5, .3, 1.65, .14), mat(0xf4f9ff), 0, 1.55, 0); W.ice.add(cap); }
  // particles
  { const n = 900, g = new THREE.BufferGeometry(); W.pBase = []; const r = rng(77); for (let i = 0; i < n; i++) W.pBase.push([r(), r(), r(), r()]); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); W.parts = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: .3, map: gt, transparent: true, depthWrite: false, opacity: .95 })); W.parts.frustumCulled = false; scene.add(W.parts);
    W.particles = (t, c, box3, { speed = 3, size = .3, color = 0xffffff, sway = .6, count = n, opacity = .95 } = {}) => { W.parts.visible = true; const a = g.attributes.position; for (let i = 0; i < n; i++) { const b = W.pBase[i], y = ((b[1] - t * speed * (.6 + b[3] * .8) / box3[1]) % 1 + 1) % 1; a.setXYZ(i, i < count ? c[0] + (b[0] - .5) * box3[0] + Math.sin(t * 1.3 + b[3] * 20) * sway : 9999, c[1] + (y - .5) * box3[1], c[2] + (b[2] - .5) * box3[2]); } a.needsUpdate = true; W.parts.material.size = size; W.parts.material.color.setHex(color); W.parts.material.opacity = opacity; }; }
  W.snow = k => { for (const [m, a, b] of W.snowables) m.color.lerpColors(a, b, k); W.flowers.visible = k < .5; };
  // flashback huts
  W.huts = grp(); scene.add(W.huts); for (const [x, z, s] of [[-7, -6, 1], [7, -9, 1.1], [-8, -20, 1.2], [8, -24, 1.2], [-2, -30, 1], [14, 2, 1.1], [-14, 0, 1.1]]) { const h = grp(x, 0, z); h.scale.setScalar(s); h.add(mesh(cyl(2.4, 2.6, 3, 14), mat(0xb98a55), 0, 1.5, 0)); h.add(mesh(new THREE.ConeGeometry(3.6, 3.4, 14), mat(0xe0b75e, { roughness: .9 }), 0, 4.6, 0)); h.add(mesh(rb(1.3, 2, .3, .08), mat(0x4a2e18), 0, 1, 2.45)); W.huts.add(h); }
  // cast
  const emblem = canvasTex(256, 256, g => { g.fillStyle = '#fff'; g.beginPath(); for (const [x, y, r] of [[84, 150, 40], [128, 118, 54], [176, 146, 42]]) { g.moveTo(x + r, y); g.arc(x, y, r, 0, 7); } g.fill(); g.fillRect(84, 140, 92, 50); });
  W.nico = person({ shirt: 0xf03e4d, pants: 0x27355f, shoe: 0xffffff, hairColor: 0x2b2440, emblem });
  W.guy = person({ skin: 0xf0bd8e, shirt: 0x38b2ac, pants: 0x8a6d4b, hair: 'bald', hairColor: 0x6b3f22 });
  W.gran = person({ skin: 0xf7d3b5, shirt: 0x9b5de5, sleeve: 0xc39bff, dress: true, hair: 'bun', hairColor: 0xe9ebf2, glasses: true, pants: 0xf7d3b5, shoe: 0xd6336c });
  W.teacher = person({ shirt: 0x2f9e44, pants: 0x444a5a, hair: 'long', hairColor: 0x7b3f1d, glasses: true, skin: 0xc98d5f });
  W.kids = [person({ shirt: 0xffd43b, hair: 'bowl', hairColor: 0x3b2417, beard: 0xf4f4f4, scale: .42 }), person({ shirt: 0xff6fb1, hair: 'pigtails', hairColor: 0xd9862b, beard: 0xf4f4f4, skin: 0xffdcc0, scale: .42 }), person({ shirt: 0x4dabf7, hair: 'swoop', hairColor: 0x111111, beard: 0xf4f4f4, skin: 0x9b643c, scale: .42 })];
  W.mayor = person({ shirt: 0x30343f, pants: 0x30343f, hair: 'bald', hairColor: 0xffffff, hat: 'top' });
  W.lady = person({ shirt: 0xff922b, pants: 0x1c7ed6, hair: 'long', hairColor: 0x2b1a12, skin: 0x8d5a3b });
  W.duck = duck(); W.duck.root.scale.setScalar(.8); W.cat = giantCat();
  const nd = d => { const n = mesh(cyl(.05, .035, 1.7, 8), mat(0xdfe6f2, { metalness: .6, roughness: .2 }), d * .34, -1.62, .3); n.rotation.set(.35, 0, d * .85); n.add(mesh(sph(.12), mat(0xff4d6d), 0, .85, 0)); return n; }; W.needles = [nd(1), nd(-1)]; W.gran.armL.add(W.needles[0]); W.gran.armR.add(W.needles[1]);
  W.lap = mesh(rb(1.5, 1.5, .22, .1), W.lapM, 0, 1.35, 1.45); W.lap.rotation.x = -.25; W.gran.body.add(W.lap);
  W.gchair = W.chair(); W.gchair.scale.setScalar(.62); scene.add(W.gchair);
  W.people = [W.nico, W.guy, W.gran, W.teacher, ...W.kids, W.mayor, W.lady]; W.people.forEach(p => scene.add(p.root)); scene.add(W.duck.root, W.cat.root);
  return W;
}

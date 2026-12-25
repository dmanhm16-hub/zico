// The cast. Proportions are averages measured on 23 front-facing characters of the reference channel:
// head 0.58, arms 0.50 and legs 0.50 of the torso width, torso as tall as wide, solid limbs without elbows or knees,
// no drawn outline on the body, solid black oval eyes, mouth lines about 4.5% of the head width, painted clothes.
import * as THREE from './assets/vendor/three.module.js';
import { mat, mesh, rb, cyl, sph, box, grp, canvasTex, rng } from './world.js';

const INK = '#060606', PI = Math.PI, HEAD = .69, hex = c => typeof c === 'string' ? c : '#' + c.toString(16).padStart(6, '0');

// ---------- faces ----------
function paintFace(name, closed) {
  return canvasTex(512, 512, g => {
    g.lineCap = g.lineJoin = 'round'; const A = 200, B = 312, Y = 206;
    const line = (w, ...p) => { g.strokeStyle = INK; g.lineWidth = w; g.beginPath(); g.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) g.lineTo(p[i], p[i + 1]); g.stroke(); };
    const q = (w, a, b, c, d, e, f) => { g.strokeStyle = INK; g.lineWidth = w; g.beginPath(); g.moveTo(a, b); g.quadraticCurveTo(c, d, e, f); g.stroke(); };
    const shut = (x, up = 1) => q(15, x - 32, Y + 8 * up, x, Y + 34 * up, x + 32, Y + 8 * up);
    const eye = (x, y = Y, rx = 20, ry = 41) => { if (closed) return shut(x); g.fillStyle = INK; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill(); };
    const eyes = (y, rx, ry) => { eye(A, y, rx, ry); eye(B, y, rx, ry); };
    const brow = (k, y = 142) => { line(15, A - 32, y + k, A, y - 4, A + 28, y - k); line(15, B + 32, y + k, B, y - 4, B - 28, y - k); };           // k > 0: worried, k < 0: angry
    const smile = (w = 24) => q(w, 148, 312, 256, 512, 364, 312);
    const grin = () => { g.fillStyle = INK; g.beginPath(); g.moveTo(136, 300); g.quadraticCurveTo(256, 356, 376, 300); g.quadraticCurveTo(344, 462, 256, 462); g.quadraticCurveTo(168, 462, 136, 300); g.fill(); line(14, 128, 306, 146, 294); line(14, 384, 306, 366, 294); g.save(); g.clip(); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(170, 330); g.quadraticCurveTo(256, 366, 342, 330); g.lineTo(330, 362); g.quadraticCurveTo(256, 398, 182, 362); g.fill(); g.fillStyle = '#e9687c'; g.beginPath(); g.ellipse(256, 462, 48, 30, 0, 0, 7); g.fill(); g.restore(); };
    const F = {
      smile() { eyes(); smile(); },
      happy() { brow(10, 130); eyes(); grin(); },
      talk() { eyes(); g.fillStyle = '#5b1420'; g.strokeStyle = INK; g.lineWidth = 20; g.beginPath(); g.moveTo(192, 318); g.lineTo(320, 318); g.bezierCurveTo(322, 392, 300, 428, 256, 428); g.bezierCurveTo(212, 428, 190, 392, 192, 318); g.closePath(); g.fill(); g.stroke(); g.fillStyle = '#fff'; g.fillRect(204, 328, 104, 22); },
      talk2() { eyes(); g.fillStyle = '#5b1420'; g.strokeStyle = INK; g.lineWidth = 19; g.beginPath(); g.ellipse(256, 358, 40, 26, 0, 0, 7); g.fill(); g.stroke(); },
      shock() { brow(8, 112); eyes(200, 25, 52); g.fillStyle = '#5b1420'; g.strokeStyle = INK; g.lineWidth = 20; g.beginPath(); g.ellipse(256, 384, 38, 56, 0, 0, 7); g.fill(); g.stroke(); },
      gasp() { brow(16, 130); eyes(); g.fillStyle = INK; g.beginPath(); g.moveTo(174, 420); g.quadraticCurveTo(196, 306, 256, 306); g.quadraticCurveTo(316, 306, 338, 420); g.quadraticCurveTo(256, 446, 174, 420); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(204, 412); g.quadraticCurveTo(256, 388, 308, 412); g.quadraticCurveTo(256, 430, 204, 412); g.fill(); },
      wonder() { brow(6, 122); eyes(200, 21, 45); g.strokeStyle = INK; g.lineWidth = 19; g.beginPath(); g.ellipse(256, 370, 27, 33, 0, 0, 7); g.stroke(); },
      sad() { brow(22, 140); eyes(212, 19, 36); g.fillStyle = INK; g.beginPath(); g.moveTo(156, 420); g.quadraticCurveTo(200, 312, 256, 312); g.quadraticCurveTo(312, 312, 356, 420); g.quadraticCurveTo(306, 346, 256, 346); g.quadraticCurveTo(206, 346, 156, 420); g.fill(); },
      worried() { brow(22, 134); eyes(); line(18, 160, 384, 186, 350, 210, 392, 234, 350, 258, 392, 282, 350, 306, 392, 330, 350, 352, 384); },
      deadpan() { if (closed) eyes(); else { g.save(); g.beginPath(); g.rect(0, 206, 512, 200); g.clip(); eyes(210, 22, 36); g.restore(); line(17, A - 34, 206, A + 34, 206); line(17, B - 34, 206, B + 34, 206); } line(21, 196, 366, 316, 366); },
      smug() { brow(-14, 146); eyes(212, 19, 35); q(20, 190, 366, 286, 402, 354, 322); line(16, 340, 312, 366, 332); },
      blink() { shut(A); shut(B); smile(20); },
      wink() { brow(4, 130); eye(A); shut(B); smile(); },
      frozen() { eyes(206, 14, 14); g.fillStyle = '#fff'; g.strokeStyle = INK; g.lineWidth = 16; g.beginPath(); g.roundRect(186, 326, 140, 56, 12); g.fill(); g.stroke(); line(9, 186, 354, 326, 354); for (const x of [221, 256, 291]) line(9, x, 328, x, 380); },
    }; F[name]();
  });
}
const SET = {}, SHUT = {}, NAMES = ['smile', 'happy', 'talk', 'talk2', 'shock', 'gasp', 'wonder', 'sad', 'worried', 'deadpan', 'smug', 'blink', 'wink', 'frozen'];
function faces() { if (SET.smile) return; for (const n of NAMES) { SET[n] = paintFace(n); if (!['blink', 'frozen'].includes(n)) SHUT[n] = paintFace(n, true); } }

// ---------- painted cloth ----------
const shade = (g, W, H, k = .2) => { let q = g.createLinearGradient(0, 0, W, 0); q.addColorStop(0, `rgba(0,0,0,${k})`); q.addColorStop(.13, 'rgba(0,0,0,0)'); q.addColorStop(.87, 'rgba(0,0,0,0)'); q.addColorStop(1, `rgba(0,0,0,${k})`); g.fillStyle = q; g.fillRect(0, 0, W, H); };
const ribs = (g, x, y, w, h, n = 34, a = .1) => { g.fillStyle = `rgba(0,0,0,${a})`; for (let i = 0; i < n; i++) g.fillRect(x + (i + .5) * w / n, y, w / n * .38, h); };
const P_ = {
  plain: c => (g, W, H) => { g.fillStyle = hex(c); g.fillRect(0, 0, W, H); ribs(g, 0, 0, W, H, 40, .05); },
  stripes: (a, b, n = 7) => (g, W, H) => { g.fillStyle = hex(a); g.fillRect(0, 0, W, H); g.fillStyle = hex(b); for (let i = 0; i < n; i += 2) g.fillRect(0, (i + 1) * H / (n + 1), W, H / (n + 1)); ribs(g, 0, 0, W, H, 40, .1); },
  vert: (a, b, n = 6) => (g, W, H) => { g.fillStyle = hex(a); g.fillRect(0, 0, W, H); g.fillStyle = hex(b); for (let i = 0; i < n; i++) g.fillRect((i + .25) * W / n, 0, W / n * .5, H); },
  plaid: (a, b, c = 'rgba(255,255,255,.55)') => (g, W, H) => { g.fillStyle = hex(a); g.fillRect(0, 0, W, H); const u = 64; g.globalAlpha = .55; g.fillStyle = hex(b); for (let x = 0; x < W; x += u) g.fillRect(x, 0, u / 2, H); for (let y = 0; y < H; y += u) g.fillRect(0, y, W, u / 2); g.globalAlpha = 1; g.fillStyle = c; for (let x = u * .72; x < W; x += u) g.fillRect(x, 0, 4, H); for (let y = u * .72; y < H; y += u) g.fillRect(0, y, W, 4); },
  floral: (bg, cols, seed = 3, n = 46, s = 1) => (g, W, H) => { g.fillStyle = hex(bg); g.fillRect(0, 0, W, H); const R = rng(seed); for (let i = 0; i < n; i++) { const x = R() * W, y = R() * H, r = (6 + R() * 8) * s * W / 256, c = cols[i % cols.length], a = R() * 6; g.fillStyle = '#3f9d58'; g.beginPath(); g.ellipse(x + r * 1.5, y + r, r, r * .42, a, 0, 7); g.fill(); g.fillStyle = c; for (let k = 0; k < 5; k++) { g.beginPath(); g.arc(x + Math.cos(a + k * 1.257) * r * .8, y + Math.sin(a + k * 1.257) * r * .8, r * .62, 0, 7); g.fill(); } g.fillStyle = '#ffe37a'; g.beginPath(); g.arc(x, y, r * .45, 0, 7); g.fill(); } },
  knit: c => (g, W, H) => { g.fillStyle = hex(c); g.fillRect(0, 0, W, H); g.strokeStyle = 'rgba(0,0,0,.2)'; g.lineWidth = 3; for (let x = 0; x < W; x += 26) { for (let y = -10; y < H; y += 16) { g.beginPath(); g.moveTo(x, y); g.lineTo(x + 13, y + 10); g.lineTo(x + 26, y); g.stroke(); } } g.strokeStyle = 'rgba(255,255,255,.28)'; g.lineWidth = 7; for (const x of [W * .25, W * .75]) for (const s of [-1, 1]) { g.beginPath(); for (let y = 0; y <= H; y += 6) g.lineTo(x + s * Math.sin(y / 17) * 13, y); g.stroke(); } },
  denim: c => (g, W, H) => { g.fillStyle = hex(c); g.fillRect(0, 0, W, H); const R = rng(9); for (let i = 0; i < 900; i++) { g.fillStyle = R() < .5 ? 'rgba(255,255,255,.09)' : 'rgba(0,0,0,.1)'; g.fillRect(R() * W, R() * H, 2, 9); } g.fillStyle = 'rgba(255,255,255,.13)'; g.beginPath(); g.ellipse(W / 2, H * .42, W * .26, H * .2, 0, 0, 7); g.fill(); g.strokeStyle = '#d9a441'; g.lineWidth = 3; g.setLineDash([9, 6]); g.beginPath(); g.moveTo(W * .06, 0); g.lineTo(W * .06, H); g.stroke(); g.setLineDash([]); },
};
const cloth = { roughness: .72 };
// six materials for a box: +x -x top bottom front back
const six = (side, top, bottom, front, back, o = cloth) => { const m = t => t.isTexture ? mat(0xffffff, { map: t, ...o }) : mat(t, o), s = m(side); return [s, s, m(top), m(bottom), front ? m(front) : s, back ? m(back) : s]; };

const neckline = {
  crew: c => (g, W) => { g.strokeStyle = hex(c); g.lineWidth = 15; g.beginPath(); g.ellipse(W / 2, -8, W * .24, 42, 0, 0, PI); g.stroke(); },
  skin: (s, rim) => (g, W) => { g.fillStyle = hex(s); g.beginPath(); g.ellipse(W / 2, 0, W * .25, 40, 0, 0, PI); g.fill(); g.strokeStyle = hex(rim); g.lineWidth = 9; g.stroke(); },
  shirt: (tie, vest) => (g, W, H) => { g.fillStyle = '#fbfbfb'; g.beginPath(); g.moveTo(W * .24, 0); g.lineTo(W * .5, H * (vest ? .46 : .3)); g.lineTo(W * .76, 0); g.fill(); g.fillStyle = hex(tie); g.beginPath(); g.moveTo(W * .46, 8); g.lineTo(W * .54, 8); g.lineTo(W * .565, H * .28); g.lineTo(W * .5, H * .36); g.lineTo(W * .435, H * .28); g.fill(); g.fillStyle = '#fff'; g.strokeStyle = 'rgba(0,0,0,.3)'; g.lineWidth = 3; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(W * .5, 6); g.lineTo(W * (.5 + s * .2), 0); g.lineTo(W * (.5 + s * .15), 42); g.closePath(); g.fill(); g.stroke(); } },
};
const hem = (c, k = .1) => (g, W, H) => { g.fillStyle = hex(c); g.fillRect(0, H * (1 - k), W, H * k); ribs(g, 0, H * (1 - k), W, H * k, 30, .22); };

const headGeo = (() => { const p = [[0, -.55], [.4, -.55], [.52, -.53], [.6, -.45], [.63, -.32], [.63, .32], [.6, .45], [.52, .53], [.4, .55], [0, .55]].map(a => new THREE.Vector2(...a)); return new THREE.LatheGeometry(p, 40); })();
const decalGeo = new THREE.CylinderGeometry(.642, .642, 1.12, 24, 1, true, -.92, 1.84);

export function person({ skin = 0xf2c99c, shirt = 0x4dabf7, sleeve, top, front = [], pants = 0x2b3a67, leg, shoe = 0xf4f4f4, cuff = .74, hemC, legSkin = 0, hair = 'swoop', hairColor = 0x23263a, dress = false, glasses = false, emblem = null, beard = null, hat = null, sash = false, pj = null, scale = .575, extras = null } = {}) {
  faces(); const root = grp(), body = grp(); root.add(body); root.scale.setScalar(scale); const HX = hex(skin);
  const sk = mat(skin, { roughness: .5 }), hm = mat(hairColor, { roughness: .32 });
  const tp = top || (pj ? P_.vert(pj, '#fff', 5) : P_.plain(shirt)), st = sleeve ? (typeof sleeve === 'function' ? sleeve : P_.plain(sleeve)) : tp, lg = leg || (pj ? P_.vert(pj, '#fff', 3) : P_.plain(pants));
  const T = (w, h, ...d) => canvasTex(w, h, g => { d.forEach(f => { g.save(); f(g, w, h); g.restore(); }); shade(g, w, h); });
  const hm2 = hemC === undefined ? [] : [hem(hemC)], back = T(256, 256, tp, ...hm2);
  body.add(mesh(rb(1.5, 1.5, .75, .045), six(T(128, 256, tp, ...hm2), pj || shirt, pants, T(256, 256, tp, ...hm2, ...front), back), 0, 2.25, 0));
  if (emblem) { const cg = new THREE.CircleGeometry(.4, 40), uv = cg.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, .5 + (uv.getX(i) - .5) * .56, .492 + (uv.getY(i) - .5) * .56); body.add(mesh(cg, mat(0xffffff, { map: emblem, roughness: .6 }), 0, 2.2, .381, false)); }
  body._dress = grp(); body.add(body._dress);
  const neck = grp(0, 3.0, 0), head = mesh(headGeo, sk, 0, .55, 0); neck.scale.setScalar(HEAD); neck.add(head); body.add(neck);
  const fm = new THREE.MeshBasicMaterial({ map: SET.smile, transparent: true, depthWrite: false, toneMapped: false }), face = new THREE.Mesh(decalGeo, fm); face.position.y = .54; neck.add(face);
  const H = grp(0, .56, 0); neck.add(H);
  hairdo(H, hm, hair, hat, glasses, beard);
  const shades = grp(0, .1, 0); shades.visible = false; H.add(shades); { const k = mat(0x111118, { roughness: .1 }); for (const s of [-1, 1]) { const l = mesh(rb(.42, .28, .1, .06), k, s * .22, 0, .66, false); l.rotation.y = s * .3; shades.add(l); } shades.add(mesh(box(.2, .06, .06), k, 0, .06, .7, false)); }
  const ncap = grp(0, .35, 0); ncap.visible = false; H.add(ncap); { const m = mat(0x5b8def), w = mat(0xffffff); ncap.add(mesh(cyl(.72, .74, .22, 24), w, 0, 0, 0)); const c = mesh(new THREE.ConeGeometry(.68, 1.15, 20), m, .12, .6, 0); c.rotation.z = -.22; ncap.add(c); ncap.add(mesh(sph(.17), w, .38, 1.15, 0)); }
  if (sash) { const m = mesh(rb(.3, 1.9, .04, .02), mat(0xe03131, { roughness: .5 }), 0, 2.25, .39); m.rotation.z = .72; body.add(m); const b = mesh(rb(.3, 1.9, .04, .02), mat(0xe03131, { roughness: .5 }), 0, 2.25, -.39); b.rotation.z = -.72; body.add(b); body.add(mesh(new THREE.CylinderGeometry(.15, .15, .06, 20), mat(0xffd43b, { metalness: .6 }), .44, 1.78, .43).rotateX(PI / 2)); }
  // limbs are single blocks: sleeve, cuff and hand are painted on
  const hand = (g, W, h) => { g.fillStyle = HX; g.fillRect(0, h * cuff, W, h); g.fillStyle = 'rgba(0,0,0,.22)'; g.fillRect(0, h * cuff, W, 6); }, cuffs = (g, W, h) => { if (hemC !== undefined && cuff > .5) { g.fillStyle = hex(hemC); g.fillRect(0, h * (cuff - .09), W, h * .09); ribs(g, 0, h * (cuff - .09), W, h * .09, 16, .22); } };
  const aT = T(128, 256, st, cuffs, hand), sc = sleeve && typeof sleeve !== 'function' ? sleeve : pj || shirt, aM = six(aT, sc, skin);
  const shoes = side => (g, W, h) => { const s = hex(shoe), y = h * .82; if (legSkin) { g.fillStyle = HX; g.fillRect(0, h * legSkin, W, h); } g.fillStyle = s; g.fillRect(0, y, W, h); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(0, y, W, 5); g.fillStyle = '#fafafa'; g.fillRect(0, h * .955, W, h); if (side === 'f') { g.fillStyle = '#fff'; for (let i = 0; i < 3; i++) g.fillRect(W * .3, y + 9 + i * 10, W * .4, 5); } };
  const lM = six(T(128, 256, lg, shoes('s')), pj || pants, 0xf4f4f4, T(128, 256, lg, shoes('f')));
  const arm = s => { const p = grp(s * 1.13, 2.86, 0); p.add(mesh(rb(.735, 1.5, .735, .045), aM, 0, -.61, 0)); body.add(p); return p; };
  const legs = s => { const p = grp(s * .375, 1.5, 0); p.add(mesh(rb(.735, 1.5, .735, .04), lM, 0, -.75, 0)); body.add(p); return p; };
  const P = { root, body, neck, H, shades, ncap, armL: arm(-1), armR: arm(1), legL: legs(-1), legR: legs(1), set: SET, cur: 'smile', lids: {}, tint() {}, face(n) { P.cur = n; fm.map = P.lids[n] || P.set[n] || SET[n]; },
    // small signs of life: a blink of 0.1 s every 2.6 to 3.6 s, and a mouth that moves while talking
    live(t, seed, speaking) { if (P.set !== SET) return; let n = P.cur; if (n === 'talk') n = speaking ? ['talk', 'talk2', 'talk', 'smile', 'talk2'][Math.floor(t * 8.5) % 5] : 'smile'; const c = 2.6 + (seed * .37) % 1; fm.map = ((t + seed * 1.31) % c < .1 && SHUT[n]) || SET[n]; } };
  if (extras) extras(P, { body, H, neck, T, sk });
  P.reset = () => { root.visible = true; shades.visible = ncap.visible = false; body.position.set(0, 0, 0); body.rotation.set(0, 0, 0); body.scale.set(1, 1, 1); neck.rotation.set(0, 0, 0); neck.position.set(0, 3, 0); for (const k of ['armL', 'armR', 'legL', 'legR']) P[k].rotation.set(0, 0, 0); P.armL.rotation.z = -.05; P.armR.rotation.z = .05; root.rotation.set(0, 0, 0); };
  P.at = (x, y, z, ry = 0) => { root.position.set(x, y, z); root.rotation.set(0, ry, 0); return P; };
  P.run = (ph, k = 1) => { const s = Math.sin(ph); P.legL.rotation.x = s * .95 * k; P.legR.rotation.x = -s * .95 * k; P.armL.rotation.x = -s * 1.1 * k; P.armR.rotation.x = s * 1.1 * k; body.position.y = Math.abs(Math.cos(ph)) * .22 * k; body.rotation.x = .12 * k; body.rotation.z = Math.cos(ph) * .035 * k; };
  P.sit = () => { P.legL.rotation.x = P.legR.rotation.x = -1.5; };
  return P;
}

// chunky glossy hair, a bit wider than the head
function hairdo(H, hm, hair, hat, glasses, beard) {
  const cap = (r = .7, a = .5, y = .12) => H.add(mesh(new THREE.SphereGeometry(r, 28, 14, 0, 6.3, 0, PI * a), hm, 0, y, -.03));
  const lock = (x, y, z, sx, sy, sz, rx, ry, rz) => { const m = mesh(sph(1, 14, 10), hm, x, y, z); m.scale.set(sx, sy, sz); m.rotation.set(rx, ry, rz); H.add(m); };
  const spikes = L => { for (const [x, y, z, rx, rz, l, r] of L) { const c = mesh(new THREE.ConeGeometry(r, l, 7), hm, x, y, z); c.rotation.set(rx, 0, rz); H.add(c); } };
  if (hair === 'swoop') { cap(.79, .5, .2); for (const [x, y, rz, k] of [[-.52, .52, .6, 1], [-.24, .6, .45, 1.1], [.1, .62, .3, 1.1], [.4, .58, -.1, 1.05], [.62, .48, -.35, .9]]) lock(x, y, .52 - Math.abs(x) * .3, .2 * k, .3 * k, .2, -.25, x * .8, rz); for (const s of [-1, 1]) lock(s * .66, .16, .1, .12, .34, .26, 0, 0, s * .1);
    spikes([[-.46, .82, .2, .5, .7, .72, .3], [-.2, 1.0, .26, .6, .3, .85, .32], [.14, 1.04, .24, .55, -.12, .9, .32], [.44, .88, .18, .4, -.6, .74, .3], [-.68, .56, -.06, -.1, 1.15, .56, .26], [.68, .58, -.06, -.1, -1.15, .56, .26], [-.2, .92, -.3, -.7, .3, .74, .32], [.26, .9, -.3, -.7, -.3, .74, .32], [0, .55, -.62, -1.5, 0, .5, .3]]); }
  if (hair === 'bun') { cap(.78, .5, .14); H.add(mesh(sph(.4, 20, 14), hm, 0, 1.0, -.12)); for (let i = 0; i < 7; i++) lock((i - 3) * .19, .42 + .06 * (3 - Math.abs(i - 3)), .5 - Math.abs(i - 3) * .06, .13, .24, .13, -.5, 0, (3 - i) * .16); for (const s of [-1, 1]) H.add(mesh(sph(.24), hm, s * .6, .2, .12)); }
  if (hair === 'bowl') { cap(.8, .53, .1); for (let i = 0; i < 7; i++) lock((i - 3) * .2, .33, .56 - Math.abs(i - 3) * .07, .13, .2, .12, 0, (i - 3) * .3, 0); }
  if (hair === 'pigtails') { cap(.78, .5, .14); lock(-.25, .5, .5, .34, .18, .16, 0, 0, .4); lock(.3, .5, .5, .34, .18, .16, 0, 0, -.4); for (const s of [-1, 1]) { lock(s * .95, .1, -.05, .24, .46, .24, 0, 0, s * .3); H.add(mesh(sph(.15), mat(0xff5fa2), s * .76, .38, -.04)); } }
  if (hair === 'bald') for (const s of [-1, 1]) for (let i = 0; i < 3; i++) lock(s * (.64 - i * .05), -.02 + (i % 2) * .08, .1 - i * .22, .1, .2, .15, 0, 0, 0);
  if (hair === 'long') { cap(.8, .52, .12); H.add(mesh(rb(1.42, 1.5, .5, .22, 4), hm, 0, -.32, -.46)); for (const s of [-1, 1]) { lock(s * .66, -.22, .12, .16, .72, .24, 0, 0, s * .05); lock(s * .3, .5, .48, .4, .17, .18, 0, s * .3, -s * .45); } }
  if (hat === 'top') { H.add(mesh(cyl(.98, .98, .1, 32), mat(0x1b1b22), 0, .5, 0)); H.add(mesh(cyl(.7, .66, 1.0, 32), mat(0x1b1b22), 0, 1.02, 0)); H.add(mesh(cyl(.675, .67, .22, 32), mat(0xd92f3a), 0, .66, 0)); H.add(mesh(rb(.22, .26, .06, .03), mat(0xffd43b, { metalness: .6 }), 0, .66, .68)); }
  if (glasses) { const gm = mat(0xc2571a, { roughness: .3 }), ln = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: .1, depthWrite: false }); for (const s of [-1, 1]) { const r = mesh(new THREE.TorusGeometry(.19, .022, 8, 30), gm, s * .205, .1, .665); r.rotation.y = s * .26; const l = new THREE.Mesh(new THREE.CircleGeometry(.19, 28), ln); l.position.z = -.012; r.add(l); H.add(r); const a = mesh(box(.03, .035, .6), gm, s * .6, .12, .3); a.rotation.y = s * .2; H.add(a); } }
  if (beard) { const bm = mat(beard, { roughness: .7 }), B = grp(0, -.34, .52); B.name = 'beard'; H.add(B); const c = mesh(new THREE.ConeGeometry(.5, 2.0, 12), bm, 0, -.92, .1); c.rotation.x = PI; c.scale.z = .5; B.add(c); for (const s of [-1, 1]) { const m = mesh(sph(.2), bm, s * .2, .13, .1); m.scale.set(1.3, .6, .6); m.rotation.z = -s * .3; B.add(m); } }
  if (hair === 'bald' && !beard) for (const s of [-1, 1]) { const m = mesh(sph(.16), hm, s * .16, -.08, .66); m.scale.set(1.25, .5, .5); m.rotation.z = -s * .35; H.add(m); }
}

// ---------- who wears what ----------
export function dressCast(W, star) {
  const gold = mat(0xffd43b, { metalness: .65, roughness: .25 }), ring = (r, t, c, y, z = 0) => { const m = mesh(new THREE.TorusGeometry(r, t, 10, 36), c, 0, y, z); m.rotation.x = PI / 2; return m; };
  const wristwatch = (P, c) => { P.armL.add(mesh(rb(.79, .13, .79, .04), mat(c), 0, -.92, 0)); P.armL.add(mesh(cyl(.13, .13, .05, 18), gold, 0, -.92, .41).rotateX(PI / 2)); };
  // Nico: blue hoodie with the star, jeans, red scarf, orange backpack
  W.nico = person({ shirt: 0x1e90ff, top: P_.plain(0x1e90ff), sleeve: (g, w, h) => { P_.plain(0x1e90ff)(g, w, h); g.fillStyle = '#fff'; g.fillRect(0, h * .3, w, h * .07); g.fillRect(0, h * .43, w, h * .07); }, hemC: 0x1466c4, leg: P_.denim(0x2b4a86), pants: 0x2b4a86, shoe: 0xe02828, hairColor: 0x7a3f1d, emblem: star,
    front: [(g, w, h) => { g.fillStyle = 'rgba(0,0,0,.16)'; g.beginPath(); g.moveTo(w * .22, h * .9); g.lineTo(w * .3, h * .74); g.lineTo(w * .7, h * .74); g.lineTo(w * .78, h * .9); g.fill(); }],
    extras(P, { body }) { const k = mat(0xff3b3b, { roughness: .85 }), y = mat(0xffd43b, { roughness: .85 }), sc = mesh(rb(1.02, .2, .86, .09, 4), k, 0, 2.95, .02); body.add(sc); const tl = grp(.44, 2.94, .42); for (let i = 0; i < 5; i++) tl.add(mesh(rb(.27, .17, .09, .03), i % 2 ? y : k, 0, -.08 - i * .16, 0)); body.add(tl); const o = mat(0xff922b, { roughness: .6 }), bp = grp(0, 2.3, -.58); bp.add(mesh(rb(1.12, 1.2, .44, .16, 4), o, 0, 0, 0)); bp.add(mesh(rb(.84, .5, .16, .08, 3), mat(0xe8590c, { roughness: .6 }), 0, -.24, -.24)); bp.add(mesh(rb(1.14, .1, .46, .04), y, 0, .22, 0)); body.add(bp); for (const s of [-1, 1]) body.add(mesh(rb(.16, 1.2, .05, .02), o, s * .56, 2.35, .385)); P.pack = bp; } });
  // that guy: hawaiian shirt, khaki shorts, gold chain, watch
  W.guy = person({ skin: 0xe9b684, shirt: 0x12a594, top: P_.floral(0x12a594, ['#ffffff', '#ffd43b', '#ff7f50'], 4, 30, 1.35), front: [neckline.skin(0xe9b684, 0x0b7f71), (g, w, h) => { g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(w * .495, 40, 4, h); g.fillStyle = '#fff'; for (let i = 0; i < 4; i++) { g.beginPath(); g.arc(w * .5, 70 + i * 48, 6, 0, 7); g.fill(); } }], cuff: .42, pants: 0xcaa671, leg: P_.plain(0xcaa671), legSkin: .5, shoe: 0x8a5a33, hair: 'bald', hairColor: 0x5b3419,
    extras(P, { body }) { const c = ring(.36, .035, gold, 2.96, .18); c.rotation.x = 1.05; body.add(c); wristwatch(P, 0x343a40); } });
  // Grandma: floral dress, lace collar, pearls, knitted shawl, brooch
  const gd = P_.floral(0x8e44d6, ['#ffd6f0', '#ffffff', '#ffb3c7'], 7, 44, .95);
  W.gran = person({ skin: 0xf3cda6, shirt: 0x8e44d6, top: gd, sleeve: P_.knit(0xd0a6ff), hemC: 0xf4e9ff, front: [(g, w) => { g.fillStyle = '#fff'; for (let i = 0; i < 11; i++) { const a = PI * i / 10; g.beginPath(); g.arc(w / 2 + Math.cos(a) * w * .27, Math.sin(a) * 48, 15, 0, 7); g.fill(); } g.fillStyle = '#f3cda6'; g.beginPath(); g.ellipse(w / 2, 0, w * .2, 34, 0, 0, PI); g.fill(); }], leg: gd, pants: 0x8e44d6, legSkin: .56, shoe: 0xe0407a, hair: 'bun', hairColor: 0xe9ebf2, glasses: true,
    extras(P, { body }) { const pl = mat(0xffffff, { roughness: .15 }); for (let i = 0; i < 11; i++) { const a = -.15 + PI * 1.1 * i / 10; body.add(mesh(sph(.062, 12, 10), pl, Math.cos(a) * .4, 2.98 - Math.max(0, Math.sin(a)) * .2, .3 + Math.sin(a) * .12)); } const sh = mat(0xff8fb8, { roughness: .9 }); for (const s of [-1, 1]) { const m = mesh(rb(.5, .24, .84, .1, 3), sh, s * .6, 3.03, 0); m.rotation.z = -s * .16; body.add(m); const d = mesh(rb(.3, .8, .06, .03), sh, s * .58, 2.62, .39); d.rotation.z = s * .1; body.add(d); } body.add(mesh(sph(.09), gold, .4, 2.66, .43)); } });
  // teacher: cable-knit jumper over shirt and tie, plaid trousers, badge, pencil
  W.teacher = person({ skin: 0xb9804f, shirt: 0x2f9e44, top: P_.knit(0x2f9e44), hemC: 0x237a35, front: [neckline.shirt(0xe8590c)], leg: P_.plaid(0x5c4a72, 0x3b2f4d), pants: 0x5c4a72, shoe: 0x7a4524, hair: 'long', hairColor: 0x6b3216, glasses: true,
    extras(P, { body, H }) { for (const s of [-1, 1]) { const l = mesh(rb(.05, .75, .03, .01, 1), mat(0x4dabf7), s * .2, 2.66, .4); l.rotation.z = s * .36; body.add(l); } body.add(mesh(rb(.34, .42, .04, .02), mat(0xffffff), 0, 2.14, .41)); body.add(mesh(rb(.16, .16, .05, .02), mat(0xffa94d), 0, 2.2, .42)); const p = mesh(cyl(.045, .045, .75, 6), mat(0xffd43b), .74, .3, .1); p.rotation.x = 1.2; H.add(p); } });
  // the mayor: pinstripe suit, bow tie, sash, medals, monocle
  W.mayor = person({ skin: 0xf4cfae, shirt: 0x23252f, top: (g, w, h) => { P_.plain(0x23252f)(g, w, h); g.fillStyle = 'rgba(255,255,255,.2)'; for (let x = 14; x < w; x += 26) g.fillRect(x, 0, 2, h); }, front: [(g, w, h) => { g.fillStyle = '#fbfbfb'; g.beginPath(); g.moveTo(w * .28, 0); g.lineTo(w * .5, h * .5); g.lineTo(w * .72, 0); g.fill(); g.fillStyle = '#0f1016'; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(w * (.5 + s * .22), 0); g.lineTo(w * (.5 + s * .36), h * .2); g.lineTo(w * (.5 + s * .26), h * .24); g.lineTo(w * .5, h * .56); g.fill(); } g.fillStyle = '#ffd43b'; for (const y of [.66, .8]) { g.beginPath(); g.arc(w * .5, h * y, 9, 0, 7); g.fill(); } }], cuff: .78, pants: 0x23252f, shoe: 0x111111, hair: 'bald', hairColor: 0xffffff, hat: 'top', sash: true,
    extras(P, { body, H }) { const r = mat(0xe03131, { roughness: .5 }); for (const s of [-1, 1]) { const b = mesh(new THREE.ConeGeometry(.15, .3, 4), r, s * .15, 2.9, .44); b.rotation.z = s * PI / 2; body.add(b); } body.add(mesh(sph(.07), r, 0, 2.9, .47)); const m = mesh(new THREE.TorusGeometry(.17, .028, 8, 26), gold, .18, .1, .67); m.rotation.y = .22; H.add(m); for (let i = 0; i < 2; i++) { body.add(mesh(rb(.13, .16, .03, .01, 1), mat(i ? 0x4dabf7 : 0x69db7c), -.52 + i * .2, 2.62, .4)); body.add(mesh(sph(.075, 12, 10), gold, -.52 + i * .2, 2.48, .4)); } } });
  // the lady: plaid flannel over a tee, jeans, headband, hoops, shoulder bag
  W.lady = person({ skin: 0x8d5a34, shirt: 0xff7a1a, top: P_.plaid(0xff7a1a, 0x7a1f0a), front: [(g, w, h) => { g.fillStyle = '#fdf6e8'; g.fillRect(w * .33, 0, w * .34, h); g.fillStyle = 'rgba(0,0,0,.25)'; g.fillRect(w * .32, 0, 5, h); g.fillRect(w * .665, 0, 5, h); g.fillStyle = '#ff5d8f'; g.beginPath(); g.moveTo(w * .5, h * .6); g.bezierCurveTo(w * .36, h * .46, w * .44, h * .34, w * .5, h * .44); g.bezierCurveTo(w * .56, h * .34, w * .64, h * .46, w * .5, h * .6); g.fill(); g.fillStyle = '#8d5a34'; g.beginPath(); g.ellipse(w / 2, 0, w * .15, 26, 0, 0, PI); g.fill(); }], leg: P_.denim(0x3f86d8), pants: 0x3f86d8, shoe: 0xffd43b, hair: 'long', hairColor: 0x24140c,
    extras(P, { body, H }) { const b = mesh(new THREE.TorusGeometry(.8, .09, 10, 40, PI), mat(0x20c997), 0, .16, .02); H.add(b); for (const s of [-1, 1]) H.add(mesh(new THREE.TorusGeometry(.13, .03, 8, 20), gold, s * .68, -.36, .3)); const st = mesh(rb(.09, 2.0, .04, .01, 1), mat(0x8a5a33), 0, 2.25, .4); st.rotation.z = -.62; body.add(st); body.add(mesh(rb(.3, .56, .56, .1, 3), mat(0x9b5de5), -.86, 1.5, .28)); } });
  // three pupils
  W.kids = [person({ skin: 0xf2c99c, shirt: 0xf2b705, top: P_.stripes(0xf2b705, 0xffffff), front: [neckline.crew(0xb98500)], leg: P_.denim(0x33415c), pants: 0x33415c, shoe: 0x37b24d, hair: 'bowl', hairColor: 0x3b2417, scale: .44, extras(P, { H }) { const c = mat(0x3b82f6); H.add(mesh(new THREE.SphereGeometry(.84, 24, 12, 0, 6.3, 0, 1.5), c, 0, .2, 0)); H.add(mesh(rb(.9, .08, .5, .04), mat(0x1c5fd1), 0, .3, .86)); } }),
    person({ skin: 0xf7d6b8, shirt: 0xff6fb1, top: P_.plain(0xffffff), sleeve: P_.stripes(0xffffff, 0xff9fcb, 9), front: [(g, w, h) => { g.fillStyle = '#ff5fa2'; g.fillRect(w * .2, h * .34, w * .6, h); g.fillRect(w * .24, 0, w * .11, h * .4); g.fillRect(w * .65, 0, w * .11, h * .4); g.fillStyle = '#ffe37a'; for (const x of [.295, .705]) { g.beginPath(); g.arc(w * x, h * .37, 11, 0, 7); g.fill(); } g.fillStyle = '#fff'; g.fillRect(w * .36, h * .5, w * .28, h * .2); }], leg: P_.plain(0xff5fa2), pants: 0xff5fa2, shoe: 0xffffff, hair: 'pigtails', hairColor: 0xd9822b, scale: .44 }),
    person({ skin: 0x8f5a34, shirt: 0x1c7ed6, top: P_.plain(0x1c7ed6), sleeve: P_.plain(0xfff3d6), hemC: 0xffffff, front: [(g, w, h) => { g.fillStyle = '#fff'; g.font = `700 ${h * .5}px Fredoka`; g.textAlign = 'center'; g.fillText('7', w * .5, h * .68); }], leg: P_.plain(0x495057), pants: 0x495057, shoe: 0xff3b3b, hair: 'swoop', hairColor: 0x111111, scale: .44, extras(P, { H }) { const k = mat(0xff3b3b); const a = mesh(new THREE.TorusGeometry(.82, .07, 10, 40, PI), k, 0, .08, 0); H.add(a); for (const s of [-1, 1]) H.add(mesh(cyl(.24, .24, .18, 20), k, s * .76, .02, 0).rotateZ(PI / 2)); } })];
  // the two high-fivers in pyjamas, with sleep masks pushed up
  const mask = c => (P, { H }) => { const m = mesh(new THREE.CylinderGeometry(.83, .83, .26, 32, 1, true), mat(c, { side: THREE.DoubleSide }), 0, .5, 0); H.add(m); };
  W.pj = [person({ pj: '#4dabf7', skin: 0xdca674, shoe: 0xffffff, hair: 'bowl', hairColor: 0x3b2417, extras: mask(0x364fc7) }), person({ pj: '#ff6b9d', skin: 0xf2c99c, shoe: 0xffd6e8, hair: 'long', hairColor: 0xb5571d, extras: mask(0xc2255c) })];
}

// ---------- episode "Same Powers Cancel Out": the ones with powers ----------
const bolt = (g, w, h, c = '#ffd43b') => { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(w * .5, h * .46, w * .27, h * .25, 0, 0, 7); g.fill(); g.fillStyle = c; g.strokeStyle = 'rgba(0,0,0,.35)'; g.lineWidth = 5; g.beginPath(); for (const [x, y] of [[.57, .26], [.38, .5], [.49, .5], [.43, .68], [.63, .42], [.52, .42]]) g.lineTo(w * x, h * y); g.closePath(); g.fill(); g.stroke(); };
const belt = c => (g, w, h) => { g.fillStyle = c; g.fillRect(0, h * .86, w, h * .14); g.fillStyle = '#fff'; g.fillRect(w * .42, h * .85, w * .16, h * .15); };
const flameArt = (g, w, h) => { for (const [c, k] of [['#ff5a1f', 1], ['#ffd43b', .6]]) { g.fillStyle = c; g.beginPath(); g.moveTo(w * .5, h * (.5 - .3 * k)); g.bezierCurveTo(w * (.5 + .34 * k), h * .46, w * (.5 + .26 * k), h * (.62 + .1 * k), w * .5, h * (.62 + .1 * k)); g.bezierCurveTo(w * (.5 - .26 * k), h * (.62 + .1 * k), w * (.5 - .34 * k), h * .46, w * .5, h * (.5 - .3 * k)); g.fill(); } };
const flakeArt = (g, w, h) => { g.strokeStyle = '#fff'; g.lineWidth = 9; g.lineCap = 'round'; g.translate(w * .5, h * .5); for (let i = 0; i < 6; i++) { g.rotate(PI / 3); g.beginPath(); g.moveTo(0, 0); g.lineTo(0, -h * .24); g.moveTo(0, -h * .15); g.lineTo(h * .06, -h * .21); g.moveTo(0, -h * .15); g.lineTo(-h * .06, -h * .21); g.stroke(); } };
const knitScarf = (body, c1, c2) => { const a = mat(c1, { roughness: .85 }), b = mat(c2, { roughness: .85 }); body.add(mesh(rb(1.02, .2, .86, .09, 4), a, 0, 2.95, .02)); for (let i = 0; i < 4; i++) body.add(mesh(rb(.27, .17, .09, .03), i % 2 ? b : a, -.44, 2.84 - i * .16, .42)); };
const capeOf = (P, body, c) => { const g = grp(0, 2.96, -.4), geo = new THREE.PlaneGeometry(1.7, 2.5, 14, 10), p = geo.attributes.position; for (let i = 0; i < p.count; i++) { const v = (1.25 - p.getY(i)) / 2.5; p.setXYZ(i, p.getX(i) * (.72 + .42 * v), p.getY(i) - 1.25, -.05 - v * .3 + Math.sin(p.getX(i) * 7) * .09 * v); } geo.computeVertexNormals(); g.add(mesh(geo, mat(c, { side: THREE.DoubleSide, roughness: .55 }), 0, 0, 0)); body.add(mesh(rb(1.3, .16, .84, .07), mat(c, { roughness: .55 }), 0, 2.98, 0)); body.add(g); P.cape = g; };
export function dressPowers(W) {
  const suit = (o, c, cape) => person({ shirt: c, top: P_.plain(c), front: [(g, w, h) => bolt(g, w, h), belt('#ffd43b')], leg: P_.plain(c), pants: c, ...o, extras(P, a) { capeOf(P, a.body, cape); o.more?.(P, a); } });
  W.flyM = suit({ skin: 0xe9b684, shoe: 0xffd43b, hair: 'swoop', hairColor: 0x1c1a24, more(P, { body }) { const b = P.tie = grp(0, 2.9, .44), k = mat(0x111118); for (const s of [-1, 1]) { const m = mesh(new THREE.ConeGeometry(.15, .3, 4), k, s * .15, 0, 0); m.rotation.z = s * PI / 2; b.add(m); } b.visible = false; body.add(b); } }, 0x1c6fe0, 0xe02828);
  W.flyF = suit({ skin: 0xf4cfae, shoe: 0xffffff, hair: 'long', hairColor: 0xf0b429, more(P, { H, body }) { const v = P.veil = grp(), m = new THREE.MeshStandardMaterial({ color: 0xffffff, transparent: true, opacity: .62, side: THREE.DoubleSide, roughness: .6, emissive: 0xffffff, emissiveIntensity: .12 }), geo = new THREE.CylinderGeometry(.86, 1.35, 2.5, 28, 1, true, PI * .62, PI * .76); v.add(mesh(geo, m, 0, -.6, 0, false)); const ring = mesh(new THREE.TorusGeometry(.82, .06, 8, 36), mat(0xffffff), 0, .58, 0); ring.rotation.x = PI / 2; v.add(ring); for (let i = 0; i < 9; i++) { const a = i / 9 * 2 * PI; v.add(mesh(sph(.13, 10, 8), mat(i % 2 ? 0xff8fc7 : 0xffffff), Math.cos(a) * .82, .6, Math.sin(a) * .82)); } v.visible = false; H.add(v); } }, 0xf0479a, 0xffffff);
  const ice = (c, o, a, b) => person({ skin: 0x9ddcff, shirt: c, top: P_.knit(c), hemC: 0xffffff, front: [flakeArt], leg: P_.plain(0x33527a), pants: 0x33527a, shoe: 0xf1f8ff, hairColor: 0xdff6ff, ...o, extras(P, { body }) { knitScarf(body, a, b); } });
  W.iceA = ice(0x1c7ed6, { hair: 'swoop' }, 0xffffff, 0x74c0fc); W.iceB = ice(0x7048e8, { hair: 'bowl', skin: 0xb8e4ff }, 0xff922b, 0xffffff);
  const fire = (c, o) => person({ shirt: c, top: P_.plain(c), hemC: 0x2b1a14, front: [flameArt], leg: P_.plain(0x3a2620), pants: 0x3a2620, shoe: 0xff7a1a, ...o });
  W.fireA = fire(0xc92a2a, { skin: 0xf2c99c, hair: 'long', hairColor: 0xff5a1f }); W.fireB = fire(0x9c2f10, { skin: 0xa86c42, hair: 'swoop', hairColor: 0xffa51f });
  const gd = P_.floral(0x1f9d6b, ['#fff3a8', '#ffffff', '#ffd0d8'], 17, 44, .95);
  W.sis = person({ skin: 0xf0c49c, shirt: 0x1f9d6b, top: gd, sleeve: P_.knit(0xffe08a), hemC: 0xfff6dc, front: [neckline.skin(0xf0c49c, 0xffffff)], leg: gd, pants: 0x1f9d6b, legSkin: .56, shoe: 0xf08c1a, hair: 'bun', hairColor: 0xcdb4f6, glasses: true, extras(P, { body }) { const pl = mat(0xff6b6b, { roughness: .2 }); for (let i = 0; i < 11; i++) { const a = -.15 + PI * 1.1 * i / 10; body.add(mesh(sph(.07, 12, 10), pl, Math.cos(a) * .4, 2.98 - Math.max(0, Math.sin(a)) * .2, .3 + Math.sin(a) * .12)); } } });
  // the twins: only their clothes stay visible, so everything but the skin lives outside the "ghost" list
  const twin = (c, hc) => person({ skin: 0xf2c99c, shirt: 0x2b2f3a, top: P_.stripes(0xffffff, c, 9), cuff: 1, hemC: 0xffffff, leg: P_.denim(0x33415c), pants: 0x33415c, shoe: c, hair: 'swoop', hairColor: 0xb5571d, scale: .5, extras(P, { H, neck }) { const ghost = [neck.children[0], neck.children[1], ...H.children.filter(o => o !== P.shades && o !== P.ncap)]; const m = mat(c), cap = mesh(new THREE.SphereGeometry(.86, 26, 12, 0, 6.3, 0, 1.45), m, 0, .22, 0); H.add(cap); H.add(mesh(cyl(.88, .88, .2, 28), mat(0xffffff), 0, .3, 0)); H.add(mesh(sph(.2), mat(0xffffff), 0, 1.12, 0)); const k = mat(0x16161c, { roughness: .1 }); P.specs = grp(0, .1, .64); for (const s of [-1, 1]) { const r = mesh(new THREE.TorusGeometry(.19, .04, 8, 26), k, s * .22, 0, 0); P.specs.add(r); } P.specs.add(mesh(box(.1, .05, .05), k, 0, .03, 0)); H.add(P.specs); P.ghost = on => ghost.forEach(o => { o.visible = !on; }); } });
  W.twins = [twin(0xe03131, 0), twin(0x2f9e44, 1)];
  return [W.flyM, W.flyF, W.iceA, W.iceB, W.fireA, W.fireB, W.sis, ...W.twins];
}

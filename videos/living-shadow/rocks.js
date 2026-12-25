// Stone for "Everyone Gets One Punch": faceted boulders, the rock monster's body, and the mountains.
import * as THREE from './assets/vendor/three.module.js';
import { mat, glow, mesh, rb, cyl, sph, box, grp, rng, clamp01, FACES, faceTex } from './world.js';

const PI = Math.PI, C = h => new THREE.Color(h), hash = (x, y, z, s) => { const v = Math.sin(x * 127.1 + y * 311.7 + z * 74.7 + s * 53.3) * 43758.5453; return v - Math.floor(v); };
export const STONE = [0xa3968c, 0x92867f, 0xb3a698, 0x857a78], MOSS = [0x6cc644, 0x55ad38, 0x84d65a];
const stoneMat = (o = {}) => new THREE.MeshStandardMaterial({ color: 0xffffff, vertexColors: true, flatShading: true, roughness: .92, ...o });
const shared = stoneMat();

// flat-shades a geometry and paints every facet: colour(centre, normal, random) -> THREE.Color
function paint(geo, colour, seed = 1) {
  const g = geo.index ? geo.toNonIndexed() : geo; g.computeVertexNormals(); const p = g.attributes.position, n = p.count, col = new Float32Array(n * 3), a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), N = new THREE.Vector3(), M = new THREE.Vector3();
  for (let i = 0; i < n; i += 3) { a.fromBufferAttribute(p, i); b.fromBufferAttribute(p, i + 1); c.fromBufferAttribute(p, i + 2); M.copy(a).add(b).add(c).divideScalar(3); N.copy(b).sub(a).cross(c.sub(a)).normalize(); const k = colour(M, N, hash(M.x, M.y, M.z, seed)); for (let j = 0; j < 3; j++) { col[(i + j) * 3] = k.r; col[(i + j) * 3 + 1] = k.g; col[(i + j) * 3 + 2] = k.b; } }
  g.setAttribute('color', new THREE.BufferAttribute(col, 3)); return g;
}
// a chipped boulder that fills w x h x d
export function rock(w, h, d, seed = 1, { n = 3, j = .15, round = .5, c = STONE, moss = 0, m = shared } = {}) {
  const g = new THREE.BoxGeometry(1, 1, 1, n, n, n), p = g.attributes.position, v = new THREE.Vector3(), s = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const q = [v.x, v.y, v.z].map(e => Math.round(e * 100)); s.copy(v).normalize().multiplyScalar(.62); v.lerp(s, round); v.x += (hash(...q, seed) - .5) * j; v.y += (hash(...q, seed + 9) - .5) * j; v.z += (hash(...q, seed + 17) - .5) * j; p.setXYZ(i, v.x * w, v.y * h, v.z * d); }
  const pal = c.map(C), gr = MOSS.map(C); return new THREE.Mesh(paint(g, (M, N, r) => (moss && N.y > .62 && r < moss ? gr[Math.floor(r * 97) % 3] : pal[Math.floor(r * 89) % pal.length]).clone().multiplyScalar(.86 + .26 * ((r * 13) % 1)), seed), m).translateX(0);
}
const put = (o, x, y, z, rx = 0, ry = 0, rz = 0) => { o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.castShadow = o.receiveShadow = true; return o; };

// a fist of stone, knuckles down, same layout as fistMesh
export function rockFist(s = 1, { m = shared, c = STONE, seed = 3, gap = LAVA() } = {}) {
  const g = grp(), o = { m, c, round: .3, j: .12, n: 2 }; g.scale.setScalar(s); g.add(put(rock(.86, .6, .8, seed, { ...o, n: 3 }), 0, .04, 0));
  for (let i = 0; i < 4; i++) { const x = (i - 1.5) * .215; const q = { ...o, c: [c[i % c.length]], round: .22, j: .07 }; g.add(put(rock(.185, .42, .66, seed + i, q), x, -.3, .04)); g.add(put(rock(.18, .36, .28, seed + 5 + i, q), x, -.17, .42)); if (i) g.add(mesh(box(.05, .36, .66), gap, x - .108, -.27, .1, false)); }
  g.add(put(rock(.28, .6, .28, seed + 11, o), -.12, 0, .52, 0, 0, 1.15)); return g;
}
export const LAVA = () => new THREE.MeshBasicMaterial({ color: 0xff7a12, toneMapped: false });
// a glowing crack that follows the surface of `on` (pts in x,y; the ray comes from +z)
const ray = new THREE.Raycaster();
const front = (on, x, y) => { on.updateMatrixWorld(true); ray.set(new THREE.Vector3(x, y, 9), new THREE.Vector3(0, 0, -1)); const h = ray.intersectObject(on, false)[0]; return h ? h.point.z : null; };
function crackOn(on, pts, m, w = .055) {
  const g = grp(), P = []; for (let i = 0; i < pts.length - 1; i++) for (let k = 0; k < 5; k++) { const u = k / 5; P.push([pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u]); } P.push(pts.at(-1));
  const V = P.map(([x, y]) => { const z = front(on, x, y); return z === null ? null : new THREE.Vector3(x, y, z); });
  for (let i = 0; i < V.length - 1; i++) { if (!V[i] || !V[i + 1]) continue; const a = V[i], b = V[i + 1], L = a.distanceTo(b), q = w * (1 - .6 * i / V.length), s = new THREE.Mesh(box(q, L * 1.25, .05), m); s.position.copy(a).lerp(b, .5); s.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), b.clone().sub(a).normalize()); g.add(s); }
  return g;
}
const pine = (s, leaf, trunk) => { const t = grp(); t.add(mesh(cyl(.13, .18, .6, 6), trunk, 0, .3, 0)); for (let i = 0; i < 3; i++) t.add(mesh(new THREE.ConeGeometry(.75 - i * .18, 1.0, 7), leaf, 0, .95 + i * .55, 0)); t.scale.setScalar(s); return t; };
const shroom = (s, c) => { const t = grp(); t.add(mesh(cyl(.09, .12, .34, 8), mat(0xfff3dc), 0, .17, 0)); t.add(mesh(new THREE.SphereGeometry(.26, 14, 8, 0, 6.3, 0, 1.6), mat(c), 0, .3, 0)); for (const [x, y, z] of [[.1, .5, .12], [-.12, .47, .1], [0, .53, -.08]]) t.add(mesh(sph(.045, 6, 6), mat(0xffffff), x, y, z, false)); t.scale.setScalar(s); return t; };

// swaps the blocky body of person() for stone; keeps its joints and its painted face
export function petrify(P, W) {
  const kill = []; P.root.traverse(o => { if (o.isMesh && !(o.material.isMeshBasicMaterial && o.material.map)) kill.push(o); }); kill.forEach(o => o.parent.remove(o));
  const b = P.body, H = P.H, lava = P.lava = LAVA(), leaf = W.leaf, tr = W.wood; P.armL.position.x = -1.45; P.armR.position.x = 1.45; P.legL.position.x = -.48; P.legR.position.x = .48;
  const chest = put(rock(2.25, 1.5, 1.35, 21, { n: 4, moss: .5 }), 0, 2.55, 0), belly = put(rock(1.75, 1.0, 1.15, 22, { n: 4 }), 0, 1.72, .02); chest.updateMatrixWorld(); belly.updateMatrixWorld();
  b.add(crackOn(chest, [[-.08, 3.0], [.1, 2.72], [-.12, 2.5], [.06, 2.2]], lava, .085)); b.add(crackOn(chest, [[.1, 2.72], [.42, 2.78], [.62, 2.55]], lava, .06)); b.add(crackOn(chest, [[-.12, 2.5], [-.45, 2.42], [-.66, 2.62]], lava, .06)); b.add(crackOn(belly, [[-.36, 1.98], [-.16, 1.76], [-.3, 1.5]], lava, .055)); b.add(crackOn(belly, [[.4, 1.95], [.28, 1.7], [.44, 1.52]], lava, .05));
  b.add(chest, belly, put(rock(1.5, .55, 1.0, 23), 0, 1.36, 0), put(rock(1.9, 1.1, .95, 24, { moss: .8 }), 0, 3.0, -.5));
  // moss, mushrooms, crystals, a little forest and a moon flag
  for (const [x, y, z, s, k] of [[-.55, 2.9, .5, .5, 1], [.72, 2.1, .52, .42, 2], [-.75, 1.75, .4, .4, 3]]) b.add(put(rock(s, s * .55, .26, 30 + k, { c: MOSS, n: 2 }), x, y, z, .3, 0, x * .3));
  const cr = new THREE.MeshStandardMaterial({ color: 0x5ef0ff, emissive: 0x18b7e0, emissiveIntensity: .75, roughness: .15, flatShading: true }); for (const [x, y, z, l, rz] of [[-1.35, 3.5, -.2, .75, .45], [-1.1, 3.55, -.35, .5, .15], [-1.6, 3.35, -.1, .45, .8], [.5, 3.6, -.75, .7, -.2], [.2, 3.65, -.8, .45, .15]]) b.add(put(new THREE.Mesh(new THREE.ConeGeometry(.13, l, 5), cr), x, y, z, 0, 0, rz));
  const sh = s => { const r = put(rock(1.05, .92, 1.1, 40 + s, { moss: .75 }), s * 1.3, 2.98, 0); b.add(r); }; sh(-1); sh(1);
  const t1 = pine(.34, leaf[0], tr); t1.position.set(1.4, 3.36, -.12); t1.rotation.z = -.12; b.add(t1); const t2 = pine(.24, leaf[1], tr); t2.position.set(1.12, 3.36, -.3); b.add(t2); const s1 = shroom(.5, 0xff5a5a); s1.position.set(1.62, 3.3, .22); s1.rotation.z = -.25; b.add(s1); const s2 = shroom(.36, 0xffa94d); s2.position.set(1.36, 3.36, .34); b.add(s2);
  const fl = grp(-1.02, 3.35, .2); fl.rotation.z = .16; fl.add(mesh(cyl(.02, .02, .9, 6), mat(0xe9ecef), 0, .45, 0)); fl.add(mesh(rb(.42, .27, .02, .01, 1), mat(0xffffff), .22, .74, 0)); fl.add(mesh(sph(.075, 12, 8), mat(0xffd43b), .22, .74, .01, false)); b.add(fl);
  for (const [A, s] of [[P.armL, -1], [P.armR, 1]]) { const up = put(rock(.8, .8, .86, 50 + s), 0, -.28, 0), fo = put(rock(.98, .84, 1.0, 54 + s, { moss: .3 }), 0, -.84, .02); A.add(crackOn(fo, [[-.24, -.6], [.0, -.82], [-.1, -1.08]], lava, .06)); A.add(up, fo); const f = rockFist(1.16, { seed: 60 + s }); f.position.y = -1.36; A.add(f); }
  for (const [L, s] of [[P.legL, -1], [P.legR, 1]]) { const th = put(rock(.86, .74, .92, 70 + s), 0, -.24, 0), kn = put(rock(.98, .72, 1.05, 74 + s, { moss: .35 }), 0, -.8, .02); L.add(crackOn(kn, [[.2, -.58], [.04, -.8], [.18, -1.0]], lava, .05)); L.add(th, kn, put(rock(1.1, .44, 1.4, 78 + s, { n: 4, moss: .3 }), 0, -1.29, .14)); for (let i = 0; i < 3; i++) L.add(put(rock(.32, .26, .34, 82 + i + s, { n: 2 }), (i - 1) * .33, -1.38, .82)); }
  // head: a faceted boulder just under the painted face, with jaw, tusks, ears and a mossy top
  const prof = [[.02, -.6], [.42, -.58], [.58, -.46], [.625, -.26], [.63, 0], [.625, .28], [.58, .46], [.4, .58], [.02, .62]].map(a => new THREE.Vector2(...a)), hg = new THREE.LatheGeometry(prof, 16), hp = hg.attributes.position; for (let i = 0; i < hp.count; i++) { const x = hp.getX(i), y = hp.getY(i), z = hp.getZ(i), k = 1 - .05 * hash(Math.round(x * 50), Math.round(y * 50), Math.round(z * 50), 5); hp.setXYZ(i, x * k, y, z * k); }
  const pal = STONE.map(C); H.add(put(new THREE.Mesh(paint(hg, (M, N, r) => pal[Math.floor(r * 71) % 4].clone().multiplyScalar(N.z > .5 ? 1.02 : .86 + .26 * ((r * 13) % 1)), 6), shared), 0, 0, 0));
  H.add(put(rock(1.18, .42, .72, 91), 0, -.62, .2)); for (const s of [-1, 1]) { const tk = mesh(new THREE.ConeGeometry(.075, .26, 6), mat(0xfff3dc), s * .36, -.4, .56); tk.rotation.z = -s * .15; H.add(tk); H.add(put(rock(.34, .5, .46, 93 + s), s * .72, .02, -.05, 0, 0, s * .15)); }
  H.add(put(rock(1.36, .46, 1.3, 95, { c: MOSS, n: 4, j: .2 }), 0, .56, -.06)); for (const [x, y, z, s, r] of [[-.42, .84, .1, .4, .3], [-.08, .92, -.1, .5, 0], [.3, .84, .08, .36, -.3]]) H.add(put(rock(s * .8, s * 1.5, s * .8, 97 + Math.round(x * 10), { n: 2, moss: .4 }), x, y, z, 0, 0, r));
  for (const [x, z, l] of [[-.52, .5, .24], [-.3, .58, .34], [.12, .62, .2], [.44, .52, .3]]) H.add(put(rock(.16, l, .1, 101 + Math.round(x * 20), { c: MOSS, n: 2 }), x, .42 - l * .2, z));
  const nest = grp(-.42, 1.14, .1); nest.add(mesh(new THREE.TorusGeometry(.17, .07, 8, 16), mat(0x9b6b3d), 0, 0, 0)); nest.children[0].rotation.x = PI / 2; nest.add(mesh(sph(.13, 12, 10), mat(0xffd43b), 0, .1, 0)); nest.add(mesh(sph(.09, 12, 10), mat(0xffd43b), 0, .25, .04)); const bk = mesh(new THREE.ConeGeometry(.035, .1, 6), mat(0xff922b), 0, .24, .15); bk.rotation.x = PI / 2; nest.add(bk); for (const s of [-1, 1]) nest.add(mesh(sph(.016, 6, 6), mat(0x111111), s * .04, .28, .115, false)); H.add(nest); P.nest = nest;
  P.neck.scale.setScalar(1); P.set = FACES; P.lids = { deadpan: faceTex('deadpan', '#8f8279'), smug: faceTex('smug', '#8f8279') }; P.brows = []; for (const s of [-1, 1]) { const e = put(rock(.46, .17, .24, 110 + s, { n: 2, c: [0x6f6563, 0x7b706c] }), s * .27, .3, .6, 0, s * .35, 0); H.add(e); P.brows.push([e, s]); }
}

// ---------- mountains ----------
const vn = (x, y, s) => { const a = Math.floor(x), b = Math.floor(y), f = x - a, g = y - b, u = f * f * (3 - 2 * f), v = g * g * (3 - 2 * g), h = (i, j) => hash(i, j, 0, s); return (h(a, b) * (1 - u) + h(a + 1, b) * u) * (1 - v) + (h(a, b + 1) * (1 - u) + h(a + 1, b + 1) * u) * v; };
const fbm = (x, y, s) => vn(x, y, s) * .55 + vn(x * 2.1, y * 2.1, s + 3) * .3 + vn(x * 4.3, y * 4.3, s + 7) * .15, sst = (a, b, x) => { const t = clamp01((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export function mountain(W, seed, { rockc = [0x8f8296, 0x7d7186, 0xa0929f, 0x6f6579], strata = 0xb79a86, decor = false, seg = 104, rings = 46 } = {}) {
  const g = grp(), Rm = 23, R = rng(seed * 31 + 5);
  const Ht = (x, z) => { const r = Math.hypot(x, z), q = clamp01(1 - r / Rm), a = Math.atan2(x, z), w = fbm(x * .13 + 9, z * .13 + 4, seed) * 3.2, rd = 1 - Math.abs(Math.sin(a * 2.5 + seed + w)), env = Math.min(1, r / 5) * sst(0, .3, q); let h = 30.5 * Math.pow(q, 1.22); h += (rd - .45) * 6.4 * env; h += 9 * Math.exp(-((x - 8.2) ** 2 + (z - 2) ** 2) / 15) + 6.5 * Math.exp(-((x + 9.5) ** 2 + (z - 3) ** 2) / 13); h += (Math.abs(fbm(x * .42, z * .42, seed + 20) * 2 - 1) * -5 + 1.2) * env; h += Math.sin(h * 2.1) * .34 * env; return Math.max(0, h * sst(0, .06, q)); };
  g.H = Ht; const pos = [], idx = []; for (let i = 0; i <= rings; i++) for (let j = 0; j <= seg; j++) { const r = Rm * Math.pow(i / rings, .9), a = (j % seg) / seg * 2 * PI + (i % 2) * PI / seg, x = Math.sin(a) * r, z = Math.cos(a) * r; pos.push(x, Ht(x, z), z); }
  for (let i = 0; i < rings; i++) for (let j = 0; j < seg; j++) { const a = i * (seg + 1) + j, b = a + 1, c = a + seg + 1, d = c + 1; if (i % 2) idx.push(a, c, d, a, d, b); else idx.push(a, c, b, b, c, d); }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); geo.setIndex(idx);
  const rc = rockc.map(C), st = C(strata), snow = [0xffffff, 0xeaf3ff, 0xd8e7fb].map(C), gr = [0x62c23f, 0x4fae34, 0x79d152].map(C), k = new THREE.Color();
  const face = paint(geo, (M, N, r) => { const n = fbm(M.x * .3, M.z * .3, seed + 40), up = N.y; if (M.y > 16.5 + n * 7 && up > .3 + (24 - M.y) * .018) return k.copy(snow[Math.floor(r * 61) % 3]); if (M.y < 3.2 + n * 7.5 && up > .5) return k.copy(gr[Math.floor(r * 61) % 3]).multiplyScalar(.9 + .2 * r); const band = Math.floor((M.y + n * 3) / 1.15) % 5 === 0; k.copy(band ? st : rc[Math.floor(r * 61) % 4]); return k.multiplyScalar((.82 + .24 * ((r * 17) % 1)) * (up < .35 ? .82 : 1)); }, seed);
  g.add(put(new THREE.Mesh(face, stoneMat()), 0, 0, 0));
  for (let i = 0, n = 0; i < 700 && n < (decor ? 84 : 26); i++) { const a = R() * 6.283, r = 8 + R() * 15, x = Math.sin(a) * r, z = Math.cos(a) * r, y = Ht(x, z), sl = Math.abs(Ht(x + .6, z) - y) + Math.abs(Ht(x, z + .6) - y); if (y > 10.5 || sl > 1.5 || (decor && x > 4.6 && x < 9.2 && z > 3)) continue; const t = pine(.75 + R() * .75 - y * .03, W.leaf[n % 3], W.wood); t.position.set(x, y - .15, z); g.add(t); n++; }
  for (let i = 0; i < 16; i++) { const a = R() * 6.283, r = 17.5 + R() * 6, x = Math.sin(a) * r, z = Math.cos(a) * r, s = .8 + R() * 1.6; g.add(put(rock(s, s * .8, s, i + seed, { c: rockc, n: 2, moss: .4 }), x, Ht(x, z) + s * .2, z, 0, R() * 6, 0)); }
  // summit: flag; ring of cloud
  const top = Ht(0, 0), F = grp(0, top - .2, 0); F.add(mesh(cyl(.09, .09, 3.2, 8), mat(0xffffff), 0, 1.6, 0)); const fg = new THREE.Shape(); fg.moveTo(0, 0); fg.lineTo(2.1, -.62); fg.lineTo(0, -1.24); F.add(mesh(new THREE.ExtrudeGeometry(fg, { depth: .07, bevelEnabled: false }), mat(0xff3b4e, { emissive: 0xff3b4e, emissiveIntensity: .25 }), .08, 3.15, 0)); g.add(F);
  if (decor) {
    const at = (x, z, dy = 0) => [x, Ht(x, z) + dy, z];
    // a winding footpath with little posts
    const sand = mat(0xe8cf9a, { roughness: 1 }), pt = []; for (let i = 0; i <= 150; i++) { const u = i / 150; pt.push([-4.5 + Math.sin(u * 11) * (6.2 - u * 4), 20.5 - u * 13.5]); } for (let i = 0; i < pt.length; i++) { const [x, z] = pt[i], s = mesh(rb(1.0, .16, .74, .06, 1), sand, ...at(x, z, .1)); s.rotation.y = i * .7; g.add(s); if (i % 15 === 7) g.add(mesh(rb(.12, .9, .12, .03, 1), W.white, ...at(x + .7, z, .45))); }
    // hut at the end of the path, smoke and lit window
    { const [x, z] = pt.at(-1), h = grp(...at(x, z, -.25)); h.scale.setScalar(1.05); h.add(mesh(rb(2.3, 1.7, 1.9, .06), W.wood, 0, .95, 0)); const rf = mesh(new THREE.ConeGeometry(2.0, 1.4, 4), mat(0xff5a4a), 0, 2.45, 0); rf.rotation.y = PI / 4; h.add(rf); h.add(mesh(rb(.55, 1.0, .1, .04), mat(0x2f6fed), -.45, .6, .97)); h.add(mesh(rb(.6, .5, .1, .04), glow(0xffd98a, 1.3), .55, 1.05, .97)); h.add(mesh(rb(.35, 1.0, .35, .04), W.brick, .7, 2.6, -.2)); g.add(h); }
    // waterfall into a small lake
    const wm = W.fallM = new THREE.MeshStandardMaterial({ color: 0x9fe3ff, emissive: 0x4cc3ff, emissiveIntensity: .35, roughness: .15 }), wf = mat(0xffffff, { emissive: 0xffffff, emissiveIntensity: .25 }); W.foamBits = []; let pr = null; for (let i = 0; i <= 26; i++) { const u = i / 26, x = 6.6 + Math.sin(u * 5) * .5, z = 5.2 + u * 14.2, y = Ht(x, z) + .22, q = new THREE.Vector3(x, y, z); if (pr) { const L = pr.distanceTo(q), s = mesh(rb(1.5 + u * .6, .22, L * 1.25, .08, 1), wm, 0, 0, 0, false); s.position.copy(pr).lerp(q, .5); s.lookAt(q.x + g.position.x, q.y, q.z); g.add(s); const f = mesh(rb(.3, .12, L * .6, .05, 1), wf, 0, 0, 0, false); f.userData = { a: pr.clone(), b: q.clone(), i }; W.foamBits.push(f); g.add(f); } pr = q; }
    const lk = mesh(new THREE.CylinderGeometry(3.6, 3.6, .16, 28), wm, 6.6, .12, 21, false); lk.scale.z = .6; g.add(lk); for (let i = 0; i < 9; i++) { const a = i * .7; g.add(put(rock(.9, .6, .9, 200 + i, { n: 2, moss: .4 }), 6.6 + Math.sin(a) * 3.8, .2, 21 + Math.cos(a) * 2.3)); }
    // a cave with someone in it
    { const [x, y, z] = at(-10.2, 8.6), c = grp(x, y + .7, z + .5); c.add(put(rock(3.4, 3.0, 1.8, 221, { c: rockc, n: 3 }), 0, .2, -.4)); const h = mesh(sph(.95, 18, 14), new THREE.MeshBasicMaterial({ color: 0x17111f }), 0, .1, .35, false); h.scale.z = .35; c.add(h); for (const s of [-1, 1]) c.add(mesh(sph(.17, 10, 8), new THREE.MeshBasicMaterial({ color: 0xffe14a, toneMapped: false }), s * .3, .2, .68, false)); g.add(c); }
    // goats on the ledges
    for (const [x, z, r] of [[2.6, 9.4, .6], [-1.8, 12.4, -.7], [11.2, 6.6, .3]]) { const c = grp(...at(x, z, .1)), w = mat(0xffffff), d = mat(0x5b4a45); c.rotation.y = r; c.scale.setScalar(1.25); c.add(mesh(rb(1.1, .62, .55, .2, 3), w, 0, .75, 0)); c.add(mesh(rb(.42, .42, .38, .1, 2), w, .66, 1.18, 0)); for (const s of [-1, 1]) { const hn = mesh(new THREE.ConeGeometry(.07, .42, 6), d, .58, 1.5, s * .12); hn.rotation.z = .5; c.add(hn); for (const e of [-1, 1]) c.add(mesh(cyl(.06, .06, .5, 6), d, e * .36, .25, s * .17)); } g.add(c); }
    const cl = mat(0xffffff, { roughness: 1, transparent: true, opacity: .9 }), ring = W.mtnClouds = grp(0, 19.5, 0); for (let i = 0; i < 5; i++) { const a = i / 5 * 6.283 + .5, q = grp(Math.sin(a) * 11.5, Math.sin(i * 2.1) * 1.6, Math.cos(a) * 11.5); for (let k = 0; k < 5; k++) { const s = mesh(sph(1, 16, 12), cl, (k - 2) * 1.05, k % 2 * .35, 0, false); s.scale.setScalar(.75 + (2 - Math.abs(k - 2)) * .3); q.add(s); } q.rotation.y = a; ring.add(q); } g.add(ring);
  }
  return g;
}

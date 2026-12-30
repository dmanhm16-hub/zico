// Limbs that bend: a rounded block with two bones, so sleeves, jeans and skin fold at the elbow and the knee.
// Also the mouth shapes: the letters of the word being said decide what the lips do.
import * as THREE from './assets/vendor/three.module.js';
const grp = (x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); return g; };
const axis = (len, r, n) => { const a = []; for (let i = 0; i <= 3; i++) a.push(-len / 2 + r * (1 - Math.cos(i / 3 * Math.PI / 2))); for (let i = 1; i < n; i++) a.push(-len / 2 + r + (len - 2 * r) * i / n); for (let i = 3; i >= 0; i--) a.push(len / 2 - r * (1 - Math.cos(i / 3 * Math.PI / 2))); return a; };
// a rounded box with plenty of rows along y; v follows the painted cloth (top of the picture = uvTop)
export function softBox(w, h, d, r, rows, cy, uvTop, uvLen) {
  const X = axis(w, r, 2), Y = axis(h, r, rows), Z = axis(d, r, 2), g = new THREE.BoxGeometry(1, 1, 1, X.length - 1, Y.length - 1, Z.length - 1), p = g.attributes.position, n = g.attributes.normal, uv = g.attributes.uv, q = new THREE.Vector3(), c = new THREE.Vector3();
  const pick = (A, v) => A[Math.round((v + .5) * (A.length - 1))], cl = (v, m) => Math.max(-m, Math.min(m, v));
  for (let i = 0; i < p.count; i++) { q.set(pick(X, p.getX(i)), pick(Y, p.getY(i)), pick(Z, p.getZ(i))); c.set(cl(q.x, w / 2 - r), cl(q.y, h / 2 - r), cl(q.z, d / 2 - r)); const N = q.clone().sub(c); if (N.lengthSq() < 1e-9) N.set(n.getX(i), n.getY(i), n.getZ(i)); N.normalize(); const side = Math.abs(n.getY(i)) < .5, u = Math.abs(n.getX(i)) > .5 ? -Math.sign(n.getX(i)) * q.z / d + .5 : (n.getZ(i) < 0 ? -1 : 1) * q.x / w + .5; q.copy(c).addScaledVector(N, r); p.setXYZ(i, q.x, q.y + cy, q.z); n.setXYZ(i, N.x, N.y, N.z); if (side) uv.setXY(i, u, 1 - (uvTop - q.y - cy) / uvLen); }
  return g;
}
export function limb(geo, mats, jy, band = .2, fy = 0) {
  const p = grp(), a = new THREE.Bone(), b = new THREE.Bone(), P = geo.attributes.position, I = new Uint16Array(P.count * 4), Wt = new Float32Array(P.count * 4); b.position.y = jy; a.add(b); p.add(a); const c = fy ? new THREE.Bone() : null; if (c) { c.position.y = fy - jy; b.add(c); }
  for (let i = 0; i < P.count; i++) { const t = Math.max(0, Math.min(1, (jy + band - P.getY(i)) / (2 * band))), k = t * t * (3 - 2 * t); I[i * 4 + 1] = 1; Wt[i * 4] = 1 - k; Wt[i * 4 + 1] = k; if (c) { const e = Math.max(0, Math.min(1, (fy + .08 - P.getY(i)) / .16)), j = e * e * (3 - 2 * e); I[i * 4 + 2] = 2; Wt[i * 4 + 1] = k * (1 - j); Wt[i * 4 + 2] = k * j; } }
  geo.setAttribute('skinIndex', new THREE.BufferAttribute(I, 4)); geo.setAttribute('skinWeight', new THREE.BufferAttribute(Wt, 4)); const m = new THREE.SkinnedMesh(geo, mats); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; p.add(m); p.updateMatrixWorld(true); m.bind(new THREE.Skeleton(c ? [a, b, c] : [a, b])); p.low = b; p.foot = c; p.jy = jy; p.skin = m;
  p.hang = o => { if (c && (o.position.y < fy + .03 || o.position.z > .35)) { o.position.y -= fy; c.add(o); return o; } o.position.y -= jy; b.add(o); return o; };    // fasten something to the lower half, in the coordinates of the whole limb
  return p;
}
// ---------- lips ----------
// 0 shut, 1 wide with teeth, 2 half open, 3 wide open, 4 round, 5 lip under teeth
const SHAPE = { a: 3, e: 2, i: 1, o: 4, u: 4, y: 1, w: 4, m: 0, b: 0, p: 0, f: 5, v: 5, s: 1, z: 1, t: 1, d: 2, n: 2, l: 2, r: 4, k: 2, g: 2, h: 3, c: 1, j: 1, q: 4, x: 1 };
export function visemes(word) { const w = word.toLowerCase().replace(/[^a-z]/g, '').replace(/ee|ea/g, 'i').replace(/oo|ou|ow/g, 'o').replace(/th/g, 'l').replace(/sh|ch/g, 'u').replace(/ght/g, 't').replace(/(.)\1/g, '$1').replace(/([^aeiou])e$/, '$1'); const o = []; for (const c of w) { const v = SHAPE[c] ?? 2; if (o[o.length - 1] !== v) o.push(v); } return o.length ? o : [2]; }
export function lips(words, segs) { // -> t => shape, or -1 in silence
  const L = words.map(([s, w], i) => { const g = segs.find(q => s >= q.s - .002 && s <= q.e + .001), e = Math.min(words[i + 1]?.[0] ?? 1e9, g ? g.e : s + .4, s + .75); return { s, e, v: visemes(w) }; });
  return t => { for (const q of L) if (t >= q.s && t < q.e) { const u = (t - q.s) / (q.e - q.s) * (q.v.length + .35); return q.v[Math.min(q.v.length - 1, Math.floor(u))]; } return -1; };
}

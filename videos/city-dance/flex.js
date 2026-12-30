// A spine that bends, ankles that turn, and dances taken from real dancers (moves.js).
import * as THREE from './assets/vendor/three.module.js';
import { CLIP, FPS, W } from './moves.js';
const Q = (x = 0, y = 0, z = 0, w = 1) => new THREE.Quaternion(x, y, z, w), V = (x, y, z) => new THREE.Vector3(x, y, z), Y0 = 1.5, Y1 = 3, ST = .1, ID = Q();
// cut every triangle at the same heights, so a flat board of a chest can become a curve
function slice(geo, M) {
  const g = geo.index ? geo.toNonIndexed() : geo, names = Object.keys(g.attributes).filter(k => ['position', 'normal', 'uv', 'color'].includes(k)), size = names.map(k => g.attributes[k].itemSize), tot = size.reduce((a, b) => a + b, 0), out = [], groups = [], N3 = new THREE.Matrix3().getNormalMatrix(M), v = V(0, 0, 0), n = g.attributes.position.count;
  const read = i => { const o = []; names.forEach((k, a) => { const A = g.attributes[k]; if (k === 'position') { v.fromBufferAttribute(A, i).applyMatrix4(M); o.push(v.x, v.y, v.z); } else if (k === 'normal') { v.fromBufferAttribute(A, i).applyMatrix3(N3).normalize(); o.push(v.x, v.y, v.z); } else for (let c = 0; c < size[a]; c++) o.push(A.getComponent(i, c)); }); return o; };
  const pi = names.slice(0, names.indexOf('position')).reduce((a, _, i) => a + size[i], 0) + 1, mix = (a, b, t) => a.map((x, i) => x + (b[i] - x) * t);
  const half = (poly, y, up) => { const o = []; for (let i = 0; i < poly.length; i++) { const a = poly[i], b = poly[(i + 1) % poly.length], da = (a[pi] - y) * up, db = (b[pi] - y) * up; if (da >= 0) o.push(a); if ((da > 1e-7 && db < -1e-7) || (da < -1e-7 && db > 1e-7)) o.push(a[pi] < b[pi] ? mix(a, b, (y - a[pi]) / (b[pi] - a[pi])) : mix(b, a, (y - b[pi]) / (a[pi] - b[pi]))); } return o; };
  const gs = geo.groups.length ? geo.groups : [{ start: 0, count: n, materialIndex: 0 }];
  for (const G of gs) { const s0 = out.length; for (let i = G.start; i < Math.min(n, G.start + G.count); i += 3) { let p = [read(i), read(i + 1), read(i + 2)]; const lo = Math.min(p[0][pi], p[1][pi], p[2][pi]), hi = Math.max(p[0][pi], p[1][pi], p[2][pi]); for (let k = Math.floor((lo - Y0) / ST) + 1; Y0 + k * ST < hi - 1e-5 && p.length > 2; k++) { const y = Y0 + k * ST; if (y <= lo + 1e-5) continue; const a = half(p, y, -1); p = half(p, y, 1); for (let j = 1; j + 1 < a.length; j++) out.push(a[0], a[j], a[j + 1]); } for (let j = 1; j + 1 < p.length; j++) out.push(p[0], p[j], p[j + 1]); } groups.push([s0, out.length - s0, G.materialIndex]); }
  const r = new THREE.BufferGeometry(); let o = 0; names.forEach((k, a) => { const A = new Float32Array(out.length * size[a]); out.forEach((q, i) => { for (let c = 0; c < size[a]; c++) A[i * size[a] + c] = q[o + c]; }); r.setAttribute(k, new THREE.BufferAttribute(A, size[a])); o += size[a]; }); if (geo.groups.length) groups.forEach(q => r.addGroup(...q)); return r;
}
export function flexible(P) {
  const B = P.body, skip = new Set([P.armL, P.armR, P.legL, P.legR, P.neck]), K = 30, C = Array.from({ length: K + 1 }, () => V(0, 0, 0)), R = Array.from({ length: K + 1 }, () => Q()), at = { c: V(0, 0, 0), q: Q() }; let parts = null, bent = false; const n0 = P.neck.position.y;
  const build = () => { parts = []; B.updateWorldMatrix(true, true); const inv = B.matrixWorld.clone().invert(); (function go(o) { for (const c of o.children) { if (skip.has(c)) continue; if (c.isMesh && !c.isInstancedMesh && !c.isSkinnedMesh) { const M = inv.clone().multiply(c.matrixWorld), g = slice(c.geometry, M), back = M.clone().invert(); parts.push({ o: c, g0: c.geometry, g, P: g.attributes.position.array.slice(), N: g.attributes.normal.array.slice(), back, bn: new THREE.Matrix3().setFromMatrix4(back) }); } go(c); } })(B); };
  const frame = y => { const u = Math.max(0, Math.min(1, (y - Y0) / (Y1 - Y0))) * K, i = Math.min(K - 1, Math.floor(u)), f = u - i; at.q.copy(R[i]).slerp(R[i + 1], f); at.c.copy(C[i]).lerp(C[i + 1], f); if (y > Y1) at.c.add(V(0, y - Y1, 0).applyQuaternion(R[K])); else if (y < Y0) at.c.y += y - Y0; return at; };
  // q: how the chest is turned against the hips. The rest of the back follows in a curve
  P.spine = (q, carry = true) => {
    if (!parts) build(); bent = true; const h = (Y1 - Y0) / K, a = V(0, 0, 0); C[0].set(0, Y0, 0); R[0].identity();
    for (let i = 1; i <= K; i++) { const u = i / K, s = u * u * (3 - 2 * u); R[i].copy(ID).slerp(q, s); a.set(0, h, 0).applyQuaternion(R[i - 1].clone().slerp(R[i], .5)); C[i].copy(C[i - 1]).add(a); }
    for (const [L, s] of [[P.armL, -1], [P.armR, 1]]) { const f = frame(2.86); L.position.copy(f.c).add(V(s * 1.13, 0, 0).applyQuaternion(f.q)); if (carry) L.quaternion.premultiply(f.q); }
    { const f = frame(n0); P.neck.position.copy(f.c); if (carry) P.neck.quaternion.premultiply(R[K]); }
    const v = V(0, 0, 0);
    for (const p of parts) { const A = p.g.attributes.position, N = p.g.attributes.normal; for (let i = 0; i < A.count; i++) { const j = i * 3, f = frame(p.P[j + 1]); v.set(p.P[j], 0, p.P[j + 2]).applyQuaternion(f.q).add(f.c).applyMatrix4(p.back); A.array[j] = v.x; A.array[j + 1] = v.y; A.array[j + 2] = v.z; v.set(p.N[j], p.N[j + 1], p.N[j + 2]).applyQuaternion(f.q).applyMatrix3(p.bn).normalize(); N.array[j] = v.x; N.array[j + 1] = v.y; N.array[j + 2] = v.z; } A.needsUpdate = N.needsUpdate = true; p.o.geometry = p.g; }
  };
  P.chest = y => frame(y ?? 2.86);
  const r0 = P.reset; P.reset = () => { r0(); for (const [L, s] of [[P.armL, -1], [P.armR, 1]]) L.position.set(s * 1.13, 2.86, 0); for (const L of [P.legL, P.legR]) L.foot?.rotation.set(0, 0, 0); if (bent) { P.neck.position.set(0, n0, 0); parts.forEach(p => { p.o.geometry = p.g0; }); bent = false; } };
  return P;
}
// ---------- the dancers ----------
const data = {}; for (const k in CLIP) { const s = atob(CLIP[k].d), u = new Uint8Array(s.length); for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i); data[k] = new Int16Array(u.buffer); }
export const tempo = { v: 120 };
export function perform(q, name, b, { off = 0, mir = false, rate = 0, amp = 1 } = {}) {
  const c = CLIP[name], D = data[name]; let r = rate; if (!r) { r = c.bt * tempo.v / 60; while (r < .85) r *= 2; while (r > 1.7) r /= 2; off = c.t0 + Math.round((off - c.t0) / c.bt) * c.bt; }
  const m = c.n - 1.001; let f = (off + b * 60 / tempo.v * r) * FPS; f = ((f % (2 * m)) + 2 * m) % (2 * m); if (f > m) f = 2 * m - f; const i = Math.floor(f), u = f - i, g = k => (D[i * W + k] * (1 - u) + D[(i + 1) * W + k] * u) / 32000, X = mir ? -1 : 1, quat = k => Q(g(k), X * g(k + 1), X * g(k + 2), g(k + 3)).normalize();
  q.body.position.set(X * g(0) * 4, g(1) * 4, g(2) * 4); q.body.quaternion.copy(quat(3)); q.spine(quat(7), false); q.neck.quaternion.copy(q.chest(3).q).multiply(quat(11));
  const [aL, aR, lL, lR] = mir ? [q.armR, q.armL, q.legR, q.legL] : [q.armL, q.armR, q.legL, q.legR];
  [[aL, 15], [aR, 20]].forEach(([L, k]) => { L.quaternion.copy(quat(k)); L.low.rotation.set(g(k + 4) * 4, 0, 0); }); [[lL, 25], [lR, 31]].forEach(([L, k]) => { L.quaternion.copy(quat(k)); L.low.rotation.set(g(k + 4) * 4, 0, 0); if (L.foot) L.foot.rotation.x = g(k + 5) * 4; });
}
// for people who only stand and sway: hips one way, chest the other, always a little late
export function sway(q, b, k = 1) { const s = Math.sin(Math.PI * b), l = Math.sin(Math.PI * b - .7), e = new THREE.Euler(.05 * k * Math.cos(Math.PI * 2 * b), .22 * k * l, .26 * k * l); q.body.position.y -= .03 * k; q.body.rotation.z += -.07 * k * s; q.body.position.x += .10 * k * s; q.legL.rotation.z += .07 * k * s; q.legR.rotation.z += .07 * k * s; q.spine(Q().setFromEuler(e)); q.neck.rotation.z -= .12 * k * s; }

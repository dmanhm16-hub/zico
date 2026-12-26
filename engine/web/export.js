// Runs inside the film's page. Turns whatever the film shows at time t into blocks for robox-rt.
// It only uses the objects of the film itself (window.film = { scene, cam, renderer, W, renderAt }), so any episode works.
(() => {
  const TRI = 28, enc = { still: 0x54415453, text: 0x54584554, fram: 0x4d415246 }, lum = c => c.r * .2126 + c.g * .7152 + c.b * .0722;
  const mats = new Map(), list = [], texs = new Map(), geos = new WeakMap(); let out = [], stillSig = '', stillSet = new Map(), nTex = 0; const screens = new Map();
  const block = (kind, id, ...parts) => { const n = parts.reduce((a, p) => a + p.byteLength, 0), h = new DataView(new ArrayBuffer(16)); h.setUint32(0, kind, true); h.setUint32(4, id, true); h.setUint32(8, n, true); out.push(h.buffer, ...parts); };
  const srgb = v => { v = Math.max(0, Math.min(1, v)); return Math.round(255 * (v <= .0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - .055)); }, pack = (r, g, b) => (srgb(r) | srgb(g) << 8 | srgb(b) << 16 | 255 << 24) >>> 0;

  // ---- pictures on surfaces ----
  const cv = document.createElement('canvas'), cx = cv.getContext('2d', { willReadFrequently: true });
  function texture(t) {
    if (t && t.isFramebufferTexture) return screens.get(t.uuid) ?? -1; if (!t || !t.image || t.isRenderTargetTexture) return -1; const im = t.image, w = im.width, h = im.height; if (!w || !h) return -1; let e = texs.get(t.uuid); if (e && e.v === t.version) return e.id; if (!e) texs.set(t.uuid, e = { id: nTex++ }); e.v = t.version; let px;
    if (im.data) { if (im.data.length !== w * h * 4 || !(im.data instanceof Uint8Array || im.data instanceof Uint8ClampedArray)) throw new Error('texture data of an unknown kind'); px = new Uint8Array(im.data); } else { cv.width = w; cv.height = h; cx.clearRect(0, 0, w, h); cx.drawImage(im, 0, 0); px = new Uint8Array(cx.getImageData(0, 0, w, h).data.buffer); }
    block(enc.text, e.id, new Int32Array([w, h, (t.colorSpace === 'srgb' ? 1 : 0) | (t.wrapS === 1000 ? 2 : 0) | (t.flipY ? 0 : 4)]).buffer, px.buffer); return e.id;
  }
  // ---- materials ---- the film patches some shaders; ask the patch what it would do
  const probe = m => { if (m.userData.rt) return m.userData.rt; const r = {}, key = m.customProgramCacheKey ? m.customProgramCacheKey() : ''; if (typeof key === 'string' && (key === 'fur' || key.startsWith('wrap'))) { const s = { uniforms: {}, vertexShader: '#include <begin_vertex>', fragmentShader: '#include <opaque_fragment>' }; m.onBeforeCompile(s, film.renderer); if (key === 'fur') r.fur = s.uniforms; else { const q = s.fragmentShader.match(/, ([\d.]+)\); outgoingLight \+= vec3\(([\d.]+), ([\d.]+), ([\d.]+)\) \* wr \* ([\d.]+)/); if (q) r.sheen = q.slice(1).map(Number); } } else if (m.onBeforeCompile && /mvPosition\.xy \+= position\.xy/.test(m.onBeforeCompile.toString())) r.board = true; m.userData.rt = r; return r; };
  function material(m, o) {
    const tinted = !!(o.isInstancedMesh && o.instanceColor), k = m.uuid + (o.castShadow ? 'c' : '') + (tinted ? 't' : ''); let i = mats.get(k); if (i === undefined) { mats.set(k, i = list.length); list.push({ m, cast: o.castShadow, tinted }); } return i;
  }
  const opt = { skip: () => false, unlit: m => m.blending === 2 || !m.map, street: null };
  function table() {
    const A = new Float32Array(list.length * 24), I = new Int32Array(A.buffer);
    list.forEach(({ m, cast, tinted }, i) => {
      const o = i * 24, r = probe(m), basic = !m.isMeshStandardMaterial, src = m.userData.src || m, see = m.transparent, add = m.blending === 2, e = m.emissive, ei = m.emissiveIntensity ?? 0; const flat = basic && opt.unlit(m);
      A.set([m.color.r, m.color.g, m.color.b, see ? m.opacity : 1, e ? e.r * ei : 0, e ? e.g * ei : 0, e ? e.b * ei : 0, m.roughness ?? .55, m.metalness ?? 0], o); I[o + 9] = texture(m.map); I[o + 10] = texture(m.normalMap); A[o + 11] = m.normalScale ? m.normalScale.x : 1; I[o + 12] = texture(m.emissiveMap);
      I[o + 13] = (flat ? 1 : 0) | (see && !cast ? 2 : 0) | (add || flat || m.userData.noShadow ? 2 : 0) | (see && !add ? 4 : 0) | (m.fog === false ? 8 : 0) | (m.vertexColors || tinted || r.fur ? 16 : 0) | (add ? 64 : 0) | (m.side === 0 ? 128 : m.side === 1 ? 256 : 0) | (opt.street && (src === opt.street) ? 512 : 0) | (src.userData.keep || m.userData.keep ? 1024 : 0); A[o + 14] = m.alphaTest || 0;
      if (r.sheen) { A[o + 15] = r.sheen[4]; A.set(r.sheen.slice(1, 4), o + 16); A[o + 19] = r.sheen[0]; }
    }); return A;
  }
  // ---- shapes ----
  function flat(g) { // corners in drawing order
    const v = g.attributes.position.version + (g.index ? g.index.count : 0); let e = geos.get(g); if (e && e.v === v && e.p === g.attributes.position.array) return e; const a = g.attributes, n = g.index ? g.index.count : a.position.count, idx = g.index ? g.index.array : null; const get = (q, s) => { if (!q) return null; const o = new Float32Array(n * s); for (let i = 0; i < n; i++) { const j = idx ? idx[i] : i; o[i * s] = q.getX(j); if (s > 1) o[i * s + 1] = q.getY(j); if (s > 2) o[i * s + 2] = q.getZ(j); } return o; };
    e = { v, p: a.position.array, n: n - n % 3, P: get(a.position, 3), N: get(a.normal, 3), U: get(a.uv, 2), C: get(a.color, 3), idx, groups: g.groups }; geos.set(g, e); return e;
  }
  const mul = (a, b) => { const o = new Float64Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3]; return o; };
  const fract = x => x - Math.floor(x);
  class Pile { constructor() { this.f = new Float32Array(1 << 20); this.u = new Uint32Array(this.f.buffer); this.n = 0; } room(k) { const need = (this.n + k) * TRI; if (need > this.f.length) { const g = new Float32Array(Math.max(need, this.f.length * 2)); g.set(this.f.subarray(0, this.n * TRI)); this.f = g; this.u = new Uint32Array(g.buffer); } } bytes() { return this.f.buffer.slice(0, this.n * TRI * 4); } }
  function put(pile, G, M, mi, um, col, a, b, P = G.P, N = G.N, C = G.C) { // corners a..b through matrix M
    const { U } = G, k = (b - a) / 3; if (k <= 0) return; pile.room(k); const f = pile.f, u = pile.u; const m0 = M[0], m1 = M[1], m2 = M[2], m4 = M[4], m5 = M[5], m6 = M[6], m8 = M[8], m9 = M[9], ma = M[10], X = M[12], Y = M[13], Z = M[14];
    const c0 = m5 * ma - m6 * m9, c1 = m6 * m8 - m4 * ma, c2 = m4 * m9 - m5 * m8, c4 = m2 * m9 - m1 * ma, c5 = m0 * ma - m2 * m8, c6 = m1 * m8 - m0 * m9, c8 = m1 * m6 - m2 * m5, c9 = m2 * m4 - m0 * m6, ca = m0 * m5 - m1 * m4, det = m0 * c0 + m1 * c1 + m2 * c2, sg = det < 0 ? -1 : 1, white = col ? pack(...col) : 0xffffffff;
    for (let t = 0; t < k; t++) { const o = (pile.n + t) * TRI; for (let j = 0; j < 3; j++) { const q = a + t * 3 + (sg < 0 ? [0, 2, 1][j] : j), i = q * 3, x = P[i], y = P[i + 1], z = P[i + 2], d = o + j * 3; f[d] = m0 * x + m4 * y + m8 * z + X; f[d + 1] = m1 * x + m5 * y + m9 * z + Y; f[d + 2] = m2 * x + m6 * y + ma * z + Z;
      if (N) { const nx = N[i], ny = N[i + 1], nz = N[i + 2]; let gx = (c0 * nx + c4 * ny + c8 * nz) * sg, gy = (c1 * nx + c5 * ny + c9 * nz) * sg, gz = (c2 * nx + c6 * ny + ca * nz) * sg; const l = 1 / (Math.hypot(gx, gy, gz) || 1); f[d + 9] = gx * l; f[d + 10] = gy * l; f[d + 11] = gz * l; }
      if (U) { const s = U[q * 2], v = U[q * 2 + 1]; f[o + 18 + j * 2] = um ? um[0] * s + um[3] * v + um[6] : s; f[o + 19 + j * 2] = um ? um[1] * s + um[4] * v + um[7] : v; } else { f[o + 18 + j * 2] = 0; f[o + 19 + j * 2] = 0; }
      u[o + 24 + j] = C ? (col ? pack(C[i] * col[0], C[i + 1] * col[1], C[i + 2] * col[2]) : pack(C[i], C[i + 1], C[i + 2])) : white; }
      if (!N) { const e = o, ax = f[e + 3] - f[e], ay = f[e + 4] - f[e + 1], az = f[e + 5] - f[e + 2], bx = f[e + 6] - f[e], by = f[e + 7] - f[e + 1], bz = f[e + 8] - f[e + 2], nx = ay * bz - az * by, ny = az * bx - ax * bz, nz = ax * by - ay * bx, l = 1 / (Math.hypot(nx, ny, nz) || 1); for (let j = 0; j < 3; j++) { f[o + 9 + j * 3] = nx * l; f[o + 10 + j * 3] = ny * l; f[o + 11 + j * 3] = nz * l; } }
      u[o + 27] = mi; }
    pile.n += k;
  }
  const uvm = m => { const t = m.map || m.normalMap || m.emissiveMap; if (!t) return null; if (t.matrixAutoUpdate) t.updateMatrix(); const e = t.matrix.elements; return e[0] === 1 && e[4] === 1 && !e[6] && !e[7] && !e[1] ? null : e; };
  const Q = { P: new Float32Array([-.5, -.5, 0, .5, -.5, 0, .5, .5, 0, -.5, -.5, 0, .5, .5, 0, -.5, .5, 0]), N: new Float32Array([0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1]), U: new Float32Array([0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1]), n: 6 };
  function facing(cam, x, y, z, sx, sy, rot = 0) { const e = cam.matrixWorld.elements, c = Math.cos(rot), s = Math.sin(rot); return [(e[0] * c + e[4] * s) * sx, (e[1] * c + e[5] * s) * sx, (e[2] * c + e[6] * s) * sx, 0, (e[4] * c - e[0] * s) * sy, (e[5] * c - e[1] * s) * sy, (e[6] * c - e[2] * s) * sy, 0, e[8], e[9], e[10], 0, x, y, z, 1]; }
  function add(pile, o, cam, time) {
    const W = o.matrixWorld.elements;
    if (o.isSprite) { const m = o.material, sx = Math.hypot(W[0], W[1], W[2]), sy = Math.hypot(W[4], W[5], W[6]); put(pile, Q, facing(cam, W[12], W[13], W[14], sx, sy, m.rotation), material(m, o), uvm(m), null, 0, 6); return; }
    if (o.isPoints) { const m = o.material, p = o.geometry.attributes.position, c = m.vertexColors && o.geometry.attributes.color, mi = material(m, o), s0 = m.size, n = Math.min(p.count, o.geometry.drawRange.count), k = Math.tan(cam.fov * Math.PI / 360) / (cam.zoom || 1); for (let i = 0; i < n; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), X = W[0] * x + W[4] * y + W[8] * z + W[12], Y = W[1] * x + W[5] * y + W[9] * z + W[13], Z = W[2] * x + W[6] * y + W[10] * z + W[14]; let s = s0 * k; if (!m.sizeAttenuation) s = s0 * 2 * k * Math.hypot(X - cam.position.x, Y - cam.position.y, Z - cam.position.z) / 1920; put(pile, Q, facing(cam, X, Y, Z, s, s), mi, null, c ? [c.getX(i), c.getY(i), c.getZ(i)] : null, 0, 6); } return; }
    const G = flat(o.geometry), ms = Array.isArray(o.material) ? o.material : null, parts = ms ? G.groups.map(g => [ms[g.materialIndex], g.start, Math.min(G.n, g.start + g.count)]) : [[o.material, 0, G.n]]; let P = G.P, N = G.N, C = G.C;
    if (o.isSkinnedMesh) { const sk = o.skeleton; sk.update(); const B = sk.boneMatrices, bi = o.geometry.attributes.skinIndex, bw = o.geometry.attributes.skinWeight, pre = o.bindMatrix.elements, post = o.bindMatrixInverse.elements, T = sk.bones.map((_, i) => mul(post, mul(B.subarray(i * 16, i * 16 + 16), pre))); P = new Float32Array(G.P.length); N = new Float32Array(G.N.length); for (let i = 0; i < G.n; i++) { const j = G.idx ? G.idx[i] : i, q = i * 3, x = G.P[q], y = G.P[q + 1], z = G.P[q + 2], a = G.N[q], b = G.N[q + 1], c = G.N[q + 2]; for (let k = 0; k < 4; k++) { const w = bw.getComponent(j, k); if (!w) continue; const m = T[bi.getComponent(j, k)]; P[q] += w * (m[0] * x + m[4] * y + m[8] * z + m[12]); P[q + 1] += w * (m[1] * x + m[5] * y + m[9] * z + m[13]); P[q + 2] += w * (m[2] * x + m[6] * y + m[10] * z + m[14]); N[q] += w * (m[0] * a + m[4] * b + m[8] * c); N[q + 1] += w * (m[1] * a + m[5] * b + m[9] * c); N[q + 2] += w * (m[2] * a + m[6] * b + m[10] * c); } } }
    if (!o.isInstancedMesh) { for (const [m, a, b] of parts) if (m && m.visible !== false) put(pile, G, W, material(m, o), uvm(m), null, a, b, P, N, m.vertexColors ? C : null); return; }
    const im = o.instanceMatrix.array, ic = o.instanceColor?.array, m = o.material, r = probe(m), mi = material(m, o), um = uvm(m); const fur = r.fur, F = fur && [fur.fa.value, fur.fb.value]; let D, CC; if (fur) { D = new Float32Array(P.length); CC = new Float32Array(P.length); }
    for (let i = 0; i < o.count; i++) { const M = mul(W, im.subarray(i * 16, i * 16 + 16)); if (Math.abs(M[0]) + Math.abs(M[1]) + Math.abs(M[2]) + Math.abs(M[4]) + Math.abs(M[5]) + Math.abs(M[6]) < 1e-6) continue; const col = ic ? [ic[i * 3], ic[i * 3 + 1], ic[i * 3 + 2]] : null;
      if (r.board) { const s = Math.hypot(M[0], M[1], M[2]); put(pile, G, facing(cam, M[12], M[13], M[14], s, s), mi, um, col, 0, G.n); continue; }
      if (fur) { const q = fract(Math.sin(i * 12.9898) * 43758.5453), sx = Math.sin(time * 3.1 + q * 6.3) * .13, sz = Math.sin(time * 2.3 + q * 9) * .1, l = .82 + .36 * q; for (let j = 0; j < G.n; j++) { const h = C[j * 3], k = h ** .8, e = j * 3; D[e] = P[e] + sx * h * h; D[e + 1] = P[e + 1]; D[e + 2] = P[e + 2] + sz * h * h; CC[e] = (F[0].r + (F[1].r - F[0].r) * k) * l; CC[e + 1] = (F[0].g + (F[1].g - F[0].g) * k) * l; CC[e + 2] = (F[0].b + (F[1].b - F[0].b) * k) * l; } put(pile, G, M, mi, um, null, 0, G.n, D, N, CC); continue; }
      put(pile, G, M, mi, um, col, 0, G.n, P, N, m.vertexColors ? C : null); }
  }
  // ---- one picture ----
  const seen = s => { const L = []; (function go(o) { if (!o.visible) return; if ((o.isMesh || o.isSprite || o.isPoints) && !opt.skip(o)) L.push(o); o.children.forEach(go); })(s); return L; };
  const sig = o => o.uuid + [...o.matrixWorld.elements].map(v => v.toFixed(4)).join() + (o.geometry ? o.geometry.uuid + (o.geometry.attributes.position?.version || 0) : '') + (o.isInstancedMesh ? o.instanceMatrix.version + ',' + o.count : '') + (Array.isArray(o.material) ? '' : o.material.uuid);
  const fixed = o => o.isMesh && !o.isSkinnedMesh && !probe(Array.isArray(o.material) ? {} : o.material).fur && !probe(Array.isArray(o.material) ? { userData: {} } : o.material).board;
  function picture(t, id, look, w, h, into) {
    const { scene, cam } = film; scene.updateMatrixWorld(true); cam.updateMatrixWorld(); const L = seen(scene), S = L.filter(o => stillSet.has(o) && sig(o) === stillSet.get(o)), T = new Set(S); for (const o of [...stillSet.keys()]) if (!T.has(o)) stillSet.delete(o);
    const k = S.map(o => stillSet.get(o)).join('|'); if (k !== stillSig) { const p = new Pile(); S.forEach(o => add(p, o, cam, t)); block(enc.still, 0, p.bytes()); stillSig = k; }
    const p = new Pile(); for (const o of L) if (!T.has(o)) add(p, o, cam, t);
    const l = look(t), e = cam.matrixWorld.elements, P = cam.projectionMatrix.elements, C = new Float32Array([e[12], e[13], e[14], e[0], e[1], e[2], e[4], e[5], e[6], -e[8], -e[9], -e[10], 1 / P[0], 1 / P[5], 0, 1]), A = table(), E = new Float32Array(l.env); if (E.length !== 83) throw new Error('env ' + E.length); l.look[7] = into;
    block(enc.fram, id, new Int32Array([w, h, list.length, p.n]).buffer, new Float32Array(l.look).buffer, C.buffer, E.buffer, A.buffer, p.bytes());
  }
  window.rtx = {
    opt,
    // looks at a few moments of a shot and keeps what never moves as the still set
    survey(times) { let keep = null; for (const t of times) { film.renderAt(t); film.scene.updateMatrixWorld(true); const m = new Map(seen(film.scene).filter(o => !Array.isArray(o.material) && fixed(o)).map(o => [o, sig(o)])); if (!keep) keep = m; else for (const [o, s] of keep) if (m.get(o) !== s) keep.delete(o); } stillSet = keep; },
    grab(t, id, look, w = 1080, h = 1920) {
      out = []; screens.clear();
      // a phone or a television that shows the film itself: draw that picture first, straight into its texture
      this.inner = tex => { const keep = stillSet; stillSet = new Map(); let e = texs.get(tex.uuid); if (!e) { texs.set(tex.uuid, e = { id: nTex }); nTex++; } picture(t, 1e6 + id, look, w, h, e.id + 1); stillSet = keep; screens.set(tex.uuid, e.id); };
      film.renderAt(t); this.inner = null; picture(t, id, look, w, h, 0); return new Blob(out);
    },
  };
})();

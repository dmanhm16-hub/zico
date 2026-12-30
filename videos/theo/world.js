// The new town: a round square closed on every side, so the camera can look in any direction. No animation here - film.js poses everything from t.
import * as THREE from './assets/vendor/three.module.js';
import { createFrogMascot } from './world-3d.js'; // skill template kit
import { RoundedBoxGeometry } from './assets/vendor/RoundedBoxGeometry.js';
import { dressCast, person } from './cast.js';
import { normalOf, shingles, siding, bricks, woodTex, leafTex, lawnTex, clump, tuftGeo, pyramid, houseParts } from './solid.js';
import { buildTown } from './town.js';
import { addEffects } from './effects.js';
export { person };

export const clamp01 = v => Math.max(0, Math.min(1, v));
export const lerp = (a, b, t) => a + (b - a) * t;
export const ss = (a, b, x) => { const t = clamp01((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const outBack = x => 1 + 2.70158 * Math.pow(x - 1, 3) + 1.70158 * Math.pow(x - 1, 2);
export const outCubic = x => 1 - Math.pow(1 - clamp01(x), 3);
export const inCubic = x => Math.pow(clamp01(x), 3);
export function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

const V = (x, y, z) => new THREE.Vector3(x, y, z);
export const mat = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.8, metalness: 0, ...o });
export const glow = (color, k = 1, o = {}) => new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: k, roughness: 0.6, ...o });
export function mesh(geo, m, x = 0, y = 0, z = 0, cast = true) {
  const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.castShadow = cast; o.receiveShadow = true; return o;
}
export const rb = (w, h, d, r = 0.08, s = 3) => new RoundedBoxGeometry(w, h, d, s, Math.min(r, w / 2.01, h / 2.01, d / 2.01));
const RB1 = (w, h, d, r) => rb(w, h, d, r, 1);
export const cyl = (a, b, h, n = 20) => new THREE.CylinderGeometry(a, b, h, n);
export const sph = (r, a = 24, b = 16) => new THREE.SphereGeometry(r, a, b);
export const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
export const grp = (x = 0, y = 0, z = 0) => { const g = new THREE.Group(); g.position.set(x, y, z); return g; };
export function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}

const glowTex = () => canvasTex(256, 256, g => { const r = g.createRadialGradient(128, 128, 0, 128, 128, 128); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.25, 'rgba(255,255,255,.55)'); r.addColorStop(.6, 'rgba(255,255,255,.12)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 256, 256); });
const rayTex = () => canvasTex(64, 256, g => { const r = g.createLinearGradient(0, 0, 0, 256); r.addColorStop(0, 'rgba(255,255,255,.95)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 256); const s = g.createLinearGradient(0, 0, 64, 0); s.addColorStop(0, 'rgba(0,0,0,1)'); s.addColorStop(.5, 'rgba(0,0,0,0)'); s.addColorStop(1, 'rgba(0,0,0,1)'); g.globalCompositeOperation = 'destination-out'; g.fillStyle = s; g.fillRect(0, 0, 64, 256); });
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
export function frog() {
  const g = grp(), b = grp(); g.add(b); const f = createFrogMascot(THREE, { crown: true }); f.scale.setScalar(1.25); b.add(f); const G = mat(0x46d254, { roughness: .42 }), Dk = mat(0x141014), Dks = mat(0x259a3a);
  f.traverse(o => { if (o.isMesh) { o.castShadow = true; if (o.geometry.parameters.radius === .12) o.scale.set(1.15, 1.2, .8); if (o.geometry.parameters.radius === .065) o.scale.set(.72, 1.35, .6); if (o.geometry.parameters.radius === .36 || o.geometry.parameters.radius === .16) o.material = G; if (o.geometry.parameters.radiusTop === .13) o.visible = false; } });
  for (const s of [-1, 1]) { const hl = new THREE.Mesh(sph(.026, 8, 8), new THREE.MeshBasicMaterial({ color: 0xffffff })); hl.position.set(s * .19 - .03, .62, .35); hl.scale.z = .3; f.add(hl); const leg = mesh(sph(.17, 14, 10), G, s * .33, .13, .04); leg.scale.set(.9, .75, 1.3); f.add(leg); const ft = mesh(sph(.1, 10, 8), G, s * .3, .04, .26); ft.scale.set(1.3, .45, 1.3); f.add(ft); const ck = mesh(sph(.05, 8, 8), mat(0xff8fa8), s * .27, .33, .24); ck.scale.set(1, .7, .5); f.add(ck); }
  const sm = mesh(new THREE.TorusGeometry(.15, .018, 6, 20, Math.PI * .8), Dk, 0, .43, .352, false); sm.rotation.set(0, 0, Math.PI * 1.1); f.add(sm); for (const s of [-1, 1]) { const rim = mesh(new THREE.TorusGeometry(.133, .008, 8, 34), mat(0x141014), s * .19, .572, .262, false); rim.scale.y = 1.05; f.add(rim); for (const [a, b, c, r] of [[.27, .43, .13, .05], [.32, .3, .1, .035], [.2, .5, -.14, .06]]) { const sp = mesh(sph(r, 10, 8), Dks, s * a, b, c, false); sp.scale.set(1, 1, .5); f.add(sp); } } const mo = mesh(sph(.1, 14, 10), mat(0x7a1c2e), 0, .32, .31, false); mo.scale.set(1.2, .01, .5); f.add(mo);
  { const gd = mat(0xffc425, { metalness: .6, roughness: .24, emissive: 0x7a4a00, emissiveIntensity: .35 }), cr = grp(0, .69, .02); cr.add(mesh(cyl(.17, .155, .09, 28), gd, 0, 0, 0), mesh(new THREE.TorusGeometry(.165, .018, 8, 30).rotateX(Math.PI / 2), gd, 0, -.04, 0)); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3 + Math.PI / 6, c = mesh(new THREE.ConeGeometry(.066, .15, 4), gd, Math.sin(a) * .148, .1, Math.cos(a) * .148); c.rotation.y = a + Math.PI / 4; cr.add(c, mesh(sph(.026, 10, 8), gd, Math.sin(a) * .148, .185, Math.cos(a) * .148)); cr.add(mesh(sph(.024, 10, 8), mat(i % 2 ? 0xe8304a : 0x2f8fff, { roughness: .12 }), Math.sin(a) * .172, 0, Math.cos(a) * .172)); } f.add(cr);
    for (const s of [-1, 1]) { const l = mesh(new THREE.SphereGeometry(.15, 22, 10, 0, Math.PI * 2, 0, 1.12), G, s * .19, .585, .215); l.rotation.x = .12; l.scale.set(1.02, 1.03, .95); f.add(l); f.add(mesh(sph(.014, 8, 6), Dk, s * .045, .475, .335, false)); } const be = mesh(sph(.3, 26, 18), mat(0xdcf7a0, { roughness: .55 }), 0, .2, .13); be.scale.set(.95, .72, .78); f.add(be); }
  // he grows as tall as the tower later on, so every ball gets a fine mesh
  f.traverse(o => { const q = o.geometry?.parameters; if (o.geometry?.type === 'SphereGeometry' && q.radius > .05) o.geometry = new THREE.SphereGeometry(q.radius, 56, 38, q.phiStart, q.phiLength, q.thetaStart, q.thetaLength); });
  const w = [-1, 1].map(s => { const p = grp(s * .4, .42, .12); const m = mesh(new THREE.CapsuleGeometry(.055, .22, 4, 8), G, 0, -.13, .04); p.add(m); p.add(mesh(sph(.085, 10, 8), G, 0, -.27, .05)); b.add(p); return p; });
  const scarf = mesh(new THREE.TorusGeometry(.37, .075, 10, 24), glow(0xffc233, .4), 0, .44, .06); scarf.rotation.x = 1.45; b.add(scarf); scarf.visible = false;
  return { root: g, b, h: b, wL: w[0], wR: w[1], scarf, frown(k) { sm.rotation.z = Math.PI * (k ? .1 : 1.1); sm.position.y = k ? .33 : .43; }, quack(k) { mo.scale.y = .01 + .9 * k; sm.visible = k < .1; }, reset() { g.visible = true; b.position.set(0, 0, 0); b.rotation.set(0, 0, 0); b.scale.set(1, 1, 1); w.forEach(p => p.rotation.set(0, 0, 0)); this.quack(0); this.frown(0); scarf.visible = false; } };
}

// ---------- world ----------
export function buildWorld(scene, more) {
  const W = { extra: [], doors: [], people: [] }, gt = glowTex(); W.gt = gt; W.rayTex = rayTex();
  const snowMat = (c, s, o = {}) => mat(c, o); W.scene = scene;
  W.sprite = (color, s, o = 1) => { const p = new THREE.Sprite(new THREE.SpriteMaterial({ map: gt, color, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: o, fog: false })); p.scale.setScalar(s); return p; };
  // sky dome
  W.sky = new THREE.Mesh(new THREE.SphereGeometry(420, 32, 24), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { a: { value: new THREE.Color() }, b: { value: new THREE.Color() } }, vertexShader: 'varying float h;void main(){h=normalize(position).y;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform vec3 a,b;varying float h;void main(){gl_FragColor=vec4(mix(b,a,smoothstep(-.02,.55,h)),1.);\n#include <colorspace_fragment>\n}' })); scene.add(W.sky);
  { const R = rng(3), p = []; for (let i = 0; i < 700; i++) { const a = R() * 6.283, y = .03 + R() * .95, q = Math.sqrt(1 - y * y); p.push(Math.cos(a) * q * 390, y * 390, Math.sin(a) * q * 390); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); W.stars = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xfff8dc, size: 5, sizeAttenuation: false, transparent: true, fog: false, map: gt, depthWrite: false })); scene.add(W.stars); }
  const T = W.town = grp(); scene.add(T);
  const rel = (tx, k, o = {}) => ({ map: tx, normalMap: normalOf(tx, k, 512), ...o }), wdT = woodTex(), lfT = leafTex(), brT = bricks(), shT = shingles(), sdT = siding(), grass = snowMat(0x66d646, 0xe6f0fb, { roughness: .95, ...rel(lawnTex(), 1.6) }), leaf = [snowMat(0x37a845, 0xd8e8f5), snowMat(0x4cc255, 0xe4f0fa), snowMat(0x2f9150, 0xc9dcec)], leafy = W.leafy = [[0x55d95f, 0xd8e8f5], [0x74e06a, 0xe4f0fa], [0x43bd68, 0xc9dcec]].map(([a, b]) => snowMat(a, b, { roughness: .8, ...rel(lfT, 3) }));
  const gnd = mesh(new THREE.CircleGeometry(260, 48), grass, 0, 0, 0, false); gnd.rotation.x = -Math.PI / 2; gnd.position.y = -.05; gnd.userData.far = 1; T.add(gnd);
  { const p = W.lawn = mesh(new THREE.PlaneGeometry(84, 84), grass.clone(), 0, 0, 0, false); p.material.map = p.material.map.clone(); p.material.normalMap = p.material.normalMap.clone(); p.material.map.repeat.set(44, 44); p.material.normalMap.repeat.set(44, 44); p.rotation.x = -Math.PI / 2; p.position.y = -.02; T.add(p); }
  { const cg = clump(1, 3, 13, 8); W.hillTrees = (g, x, z, r, h, n = 60, s = 1) => { const q = rng(Math.abs(x * 31 + z * 7 | 0) + 5), M = new THREE.Matrix4(), I = [0, 1].map(k => new THREE.InstancedMesh(cg, leafy[k * 2], n)); I.forEach(o => { for (let i = 0; i < n; i++) { const a = q() * 6.283, y = .12 + q() * .82, c = Math.sqrt(1 - y * y), v = (.75 + q() * .95) * s; M.makeRotationY(a).scale(V(v, v * 1.15, v)).setPosition(x + Math.cos(a) * c * r, -1 + y * h + v * .35, z + Math.sin(a) * c * r); o.setMatrixAt(i, M); } o.frustumCulled = false; o.userData.far = 1; g.add(o); }); }; }
  const roofs = [0xe2483d, 0x3b7ddd, 0xf08c1a, 0x8b5cf6, 0x17a589].map(c => snowMat(c, 0xf4f9ff, { roughness: .75, ...rel(shT, 3) })), glass = W.glass = new THREE.MeshStandardMaterial({ color: 0x9fdcff, emissive: 0xffc94d, emissiveIntensity: 0, roughness: .12 }), white = mat(0xfffaf0), wood = mat(0xa06a3c, { roughness: .8, ...rel(wdT, 2.2) }), brick = mat(0xd0664a, { roughness: .9, ...rel(brT, 3) }), wall = {}, wallOf = c => wall[c] ??= mat(c, { roughness: .85, ...rel(sdT, 2.4) });
  const house = (x, z, col, ri, { s = 1, rb = (a, b, c, r = .08) => RB1(a, b, c, r), chimney = true, door = 0xb5472f } = {}) => { const g = grp(x, 0, z); g.scale.setScalar(s); T.add(g);
    g.add(mesh(rb(6.2, 5, 5.6, .14), wallOf(col), 0, 2.5, 0)); g.add(mesh(rb(6.5, .5, 5.9, .1), white, 0, .22, 0));
    g.add(mesh(pyramid(3.62, 3.6, 3.4), roofs[ri], 0, 6.95, 0)); houseParts(g, { col, white, wood, brick, roof: roofs[ri], leafy: leafy[ri % 3], glass }); g.add(mesh(rb(7, .34, 6.5, .1), roofs[ri], 0, 5.0, 0));
    if (chimney) { g.add(mesh(rb(1, 2.8, 1, .08), brick, 1.9, 7.2, -.4)); g.add(mesh(rb(1.25, .35, 1.25, .08), snowMat(0x8f3f2c, 0xffffff), 1.9, 8.6, -.4)); }
    for (const wx of [-1.85, 1.85]) { g.add(mesh(rb(1.6, 1.7, .2, .06), white, wx, 3.05, 2.8)); g.add(mesh(rb(1.26, 1.36, .2, .04), glass, wx, 3.05, 2.85, false)); g.add(mesh(box(.1, 1.36, .1), white, wx, 3.05, 2.95, false)); g.add(mesh(box(1.26, .1, .1), white, wx, 3.05, 2.95, false)); g.add(mesh(rb(1.7, .34, .5, .08), wood, wx, 2.02, 3.0)); for (const f of [-.5, 0, .5]) g.add(mesh(sph(.17, 10, 8), mat([0xff5d8f, 0xffe066, 0xff7b3d][Math.round(f * 2 + 1)]), wx + f, 2.3, 3.05)); }
    const dp = grp(-.7, .4, 2.86); g.add(mesh(rb(1.8, 2.9, .2, .06), white, 0, 1.7, 2.76)); dp.add(mesh(rb(1.4, 2.5, .16, .06), mat(door), .7, 1.25, 0)); dp.add(mesh(sph(.11), mat(0xffd43b, { metalness: .5 }), 1.2, 1.2, .14)); g.add(dp); (W.doors ??= []).push(dp); g.add(mesh(rb(2.2, .3, 1.1, .08), mat(0xbfb6a5), 0, .15, 3.3)); g.door = dp; return g; };
  const clumps = [1, 2, 3, 4].map(q => clump(1, q * 2.3, 20, 13));
  W.crown = (g, k = 0, sd = 0) => { g.add(mesh(cyl(.26, .46, 2.6, 12), wood, 0, 1.2, 0)); for (let i = 0; i < 4; i++) { const a = i * 1.57 + .6, q = mesh(cyl(.06, .2, .8, 8), wood, Math.cos(a) * .4, .18, Math.sin(a) * .4); q.rotation.set(Math.sin(a) * -.9, 0, Math.cos(a) * .9); g.add(q); } [[0, 3.6, 0, 1.55], [1.0, 3.0, .45, 1.1], [-1.05, 3.05, .3, 1.12], [.1, 2.95, 1.0, 1.05], [-.1, 3.0, -1.0, 1.1], [.45, 4.7, .1, 1.05], [-.5, 4.5, .25, .95], [0, 5.35, 0, .7]].forEach(([x, y, z, r], i) => { const m = mesh(clumps[i % 4], leafy[(k + (i > 4 ? 1 : 0)) % 3], x, y, z); m.scale.setScalar(r); m.rotation.y = i * 1.3 + sd; g.add(m); }); };
  const tree = (x, z, s = 1, k = 0) => { const g = grp(x, 0, z); (W.trees ??= []).push(g); g.scale.setScalar(s); W.crown(g, k, x + z); T.add(g); };
  Object.assign(W, { house, tree, grass, leaf, leafy, roofs, wood, white, brick, glass, sign, person, shT, sdT, brT, wdT, rel });
  W.clouds = grp(); scene.add(W.clouds); W.cloudMat = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 1, emissive: 0xffffff, emissiveIntensity: .25 });
  for (const [x, y, z, s] of [[-32, 54, -96, 2.6], [30, 62, -110, 3], [-14, 78, -130, 3.4], [44, 40, -92, 2.2], [-50, 36, -90, 2.4], [6, 92, -140, 3], [-24, 30, -100, 1.6], [22, 34, -100, 1.7], [-44, 70, -120, 2.4], [48, 74, -120, 2.6]]) { const c = grp(x, y, z); for (const [a, b, r] of [[-2.7, 0, 1.6], [-.9, .8, 2.1], [1.2, .5, 2.3], [3, -.1, 1.5], [-1.9, 1.7, 1.1], [.3, 2.2, 1.35], [2.3, 1.6, 1.15], [-3.9, -.35, .9], [4.2, -.45, .85], [-.2, -.5, 1.5]]) c.add(mesh(sph(r, 22, 16), W.cloudMat, a, b, Math.sin(a * 3) * .7, false)); c.scale.set(s, s * .8, s); W.clouds.add(c); }
  { const g = [...W.clouds.children]; for (const r of [2.2, 4.0]) { const k = grp(); k.rotation.y = r; g.forEach((c, i) => { if (i % 3 !== r % 2 | 0) k.add(c.clone()); }); W.clouds.add(k); } }
  { const n = 900, g = new THREE.BufferGeometry(); W.pBase = []; const r = rng(77); for (let i = 0; i < n; i++) W.pBase.push([r(), r(), r(), r()]); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); W.parts = new THREE.Points(g, new THREE.PointsMaterial({ color: 0xffffff, size: .3, map: gt, transparent: true, depthWrite: false, opacity: .95 })); W.parts.frustumCulled = false; scene.add(W.parts); W.extra.push(W.parts);
    W.particles = (t, c, box3, { speed = 3, size = .3, color = 0xffffff, sway = .6, count = n, opacity = .95 } = {}) => { W.parts.visible = true; const a = g.attributes.position; for (let i = 0; i < n; i++) { const b = W.pBase[i], y = ((b[1] - t * speed * (.6 + b[3] * .8) / box3[1]) % 1 + 1) % 1; a.setXYZ(i, i < count ? c[0] + (b[0] - .5) * box3[0] + Math.sin(t * 1.3 + b[3] * 20) * sway : 9999, c[1] + (y - .5) * box3[1], c[2] + (b[2] - .5) * box3[2]); } a.needsUpdate = true; W.parts.material.size = size; W.parts.material.color.setHex(color); W.parts.material.opacity = opacity; }; }
  W.tuftGeo = tuftGeo; buildTown(W, T); addEffects(W, scene);
  W.people = W.people || []; dressCast(W); W.frogOf = frog; W.duck = frog(); W.duck.root.scale.setScalar(.8);
  more?.(W, scene); W.people.push(W.nico, W.guy, W.gran, W.teacher, ...W.kids, W.mayor, W.lady, ...W.pj, W.girl, W.bro, W.driver, W.baker); W.people.forEach(q => scene.add(q.root)); scene.add(W.duck.root); return W;
}

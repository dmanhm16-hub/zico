// Theo, the host of the What If channel. Everything that makes him Theo is in this file.
// Three things are never changed: the violet lock in the shape of a sign, the yellow puffer jacket with the crash test mark, two odd shoes.
import * as THREE from './assets/vendor/three.module.js';
import { mat, mesh, rb, sph, cyl, grp, person, canvasTex, rng } from './world.js';
import { hairMat } from './toon.js';
const PI = Math.PI, V = (x, y, z = 0) => new THREE.Vector3(x, y, z);
const YEL = 0xffc814, INKY = 0x20222e, HAIR = 0x7a35e0, PINK = 0xff3f8e, CYAN = 0x18c7d8;

const puffer = (g, W, H) => { g.fillStyle = '#ffc814'; g.fillRect(0, 0, W, H); const n = H > W ? 7 : 5, h = H / n; for (let i = 0; i < n; i++) { const y = i * h, q = g.createLinearGradient(0, y, 0, y + h); q.addColorStop(0, 'rgba(150,70,0,.42)'); q.addColorStop(.16, 'rgba(255,255,255,0)'); q.addColorStop(.34, 'rgba(255,255,255,.34)'); q.addColorStop(.6, 'rgba(255,255,255,0)'); q.addColorStop(1, 'rgba(170,80,0,.34)'); g.fillStyle = q; g.fillRect(0, y, W, h); g.fillStyle = 'rgba(110,50,0,.5)'; g.fillRect(0, y, W, 2.5); } };

// the lock: four signs, one at a time
function signs(H) {
  const m = hairMat(HAIR), top = grp(0, .98, -.04), S = {}; H.add(top);
  const tube = (pts, r) => { const c = new THREE.CatmullRomCurve3(pts), g = grp(), T = new THREE.TubeGeometry(c, 70, r, 18), u = T.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getY(i), u.getX(i) * .9); g.add(mesh(T, m)); for (const p of [pts[0], pts[pts.length - 1]]) g.add(mesh(sph(r, 18, 14), m, p.x, p.y, p.z)); return g; };
  const add = (n, ...o) => { const g = grp(); g.add(...o); S[n] = g; top.add(g); };
  const dot = (r = .22, x = 0, y = .1) => mesh(sph(r, 26, 18), m, x, y, 0);
  add('ask', dot(), tube([V(0, .5), V(.02, .72), V(.2, .92), V(.42, 1.14), V(.45, 1.42), V(.24, 1.66), V(-.06, 1.69), V(-.33, 1.52), V(-.4, 1.28)], .19));
  add('bang', dot(), mesh(new THREE.CylinderGeometry(.27, .13, 1.15, 28), m, 0, 1.02, 0), mesh(sph(.27, 26, 18), m, 0, 1.6, 0), mesh(sph(.13, 20, 14), m, 0, .45, 0));
  add('dots', dot(.2, -.5, .3), dot(.22, 0, .3), dot(.2, .5, .3), mesh(rb(.9, .1, .1, .05), m, 0, .12, 0));
  const z = [V(0, .1), V(-.3, .42), V(.26, .62), V(-.24, .92), V(.3, 1.12), V(-.1, 1.42), V(.16, 1.7)], zig = grp(); for (let i = 0; i < z.length - 1; i++) { const a = z[i], b = z[i + 1], d = b.clone().sub(a), k = .15 - i * .016, q = mesh(new THREE.CylinderGeometry(k - .014, k, d.length(), 14), m); q.position.copy(a).add(b).multiplyScalar(.5); q.quaternion.setFromUnitVectors(V(0, 1), d.normalize()); zig.add(q, mesh(sph(k, 14, 10), m, a.x, a.y, a.z)); }
  add('zap', zig);
  const o = { top, S, set(n) { for (const k in S) S[k].visible = k === n; } }; o.set('ask'); return o;
}

// black and yellow quarters: the mark on crash test dummies
function mark() { const b = grp(0, 2.3, .4), k = mat(0x15161c, { roughness: .4 }), w = mat(0xffffff, { roughness: .4 }); b.add(mesh(cyl(.43, .43, .06, 44).rotateX(PI / 2), k)); for (let i = 0; i < 4; i++) b.add(mesh(new THREE.CircleGeometry(.36, 20, i * PI / 2, PI / 2), i % 2 ? w : k, 0, 0, .045)); b.scale.setScalar(.92); return b; }

export function mkTheo() {
  let sg;
  const P = person({ skin: 0xf3bd8c, shirt: YEL, top: puffer, sleeve: puffer, hemC: INKY, cuff: .74, pants: 0x34406b, shoe: PINK, hair: 'up', hairColor: HAIR, scale: .575,
    extras(P, { body, H }) {
      sg = signs(H); body.add(mark());
      const k = mat(INKY, { roughness: .9 }), y = mat(YEL, { roughness: .8 }), c = mesh(new THREE.TorusGeometry(.5, .13, 16, 40), y, 0, 2.93, -.02); c.rotation.x = PI / 2; c.scale.set(1.12, .82, 1); body.add(c); body.add(mesh(rb(.07, 1.35, .05, .02), k, 0, 2.25, .372));
      for (const s of [-1, 1]) body.add(mesh(rb(.34, .1, .05, .03), k, s * .48, 1.93, .385));
      const pl = grp(); pl.position.set(Math.sin(.86) * .655, -.25, Math.cos(.86) * .655); pl.rotation.set(0, .86, .5); pl.add(mesh(rb(.3, .12, .05, .024, 3), mat(0xffa6c4, { roughness: .8 })), mesh(rb(.1, .11, .06, .02), mat(0xffe1ea, { roughness: .8 }))); H.add(pl);
      P.legR.traverse(o => { if (o.isMesh && !Array.isArray(o.material) && o.material.color.getHex() === PINK) { o.material = o.material.clone(); o.material.color.setHex(CYAN); } });
    } });
  P.sign = n => sg.set(n); P.lock = sg.top; return P;
}
export function addTheo(W, scene) {
  W.theos = Array.from({ length: 10 }, mkTheo); W.theo = W.theos[0]; W.theos.forEach(q => { q.root.visible = false; scene.add(q.root); W.people.push(q); });
  const fl = W.floor = new THREE.Mesh(new THREE.CircleGeometry(60, 60), mat(0x35b9cf, { roughness: .95 })); fl.rotation.x = -PI / 2; fl.receiveShadow = true; fl.visible = false; scene.add(fl); W.extra.push(fl);
  { const t = canvasTex(1024, 512, g => { g.fillStyle = '#f4ecd6'; g.fillRect(0, 0, 1024, 512); const R = rng(8); for (let i = 0; i < 70; i++) { const x = R() * 1024, y = 60 + R() * 392, r = 8 + R() * R() * 62; g.fillStyle = 'rgba(150,136,130,.34)'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,255,255,.7)'; g.lineWidth = r * .14; g.beginPath(); g.arc(x, y, r, .3, 2.6); g.stroke(); } }); const m = W.moonB = new THREE.Mesh(sph(1, 64, 40), mat(0xffffff, { map: t, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: .55, roughness: .95 })); m.visible = false; scene.add(m); W.extra.push(m); }
  { const b = W.iceB = grp(); b.add(mesh(rb(2.1, 2.35, 1.35, .1, 4), new THREE.MeshStandardMaterial({ color: 0xa8dcff, transparent: true, opacity: .13, roughness: .05, depthWrite: false }))); b.visible = false; scene.add(b); W.extra.push(b); }
  // like the ears of a famous mouse: the sign always turns to the camera, so that it can be read from every side
  W.theoGo = cam => { for (const q of W.theos) if (q.root.visible) { q.H.updateWorldMatrix(true, false); const p = q.H.worldToLocal(cam.position.clone()); q.lock.rotation.y = Math.atan2(p.x, p.z); } };
}

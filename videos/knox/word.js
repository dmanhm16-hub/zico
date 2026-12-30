// The things of "One Word": what people leave behind, the old telephone, the board with the word, tape for every mouth, red hoops round a waving hand.
import * as THREE from './assets/vendor/three.module.js';
import { mat, mesh, rb, cyl, sph, grp } from './world.js';
const { PI, sin, cos } = Math, V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export function addWord(W) {
  const { own, pool, reg } = W, thing = o => { W.things.push(o); return own(o); };
  // the mayor's hat, standing on its brim
  { const g = W.topper = thing(grp()), k = mat(0x1b1b22, { roughness: .45 }); g.add(mesh(cyl(.98, .98, .1, 40), k, 0, .05, 0), mesh(cyl(.7, .66, 1.0, 40), k, 0, .57, 0), mesh(cyl(.685, .675, .22, 40), mat(0xd92f3a, { roughness: .5 }), 0, .21, 0), mesh(rb(.22, .26, .06, .03), mat(0xffd43b, { metalness: .6, roughness: .3 }), 0, .21, .68)); }
  // the teacher's book
  { const g = W.book = thing(grp()), r = mat(0xd83a4a, { roughness: .5 }); g.add(mesh(rb(1.1, .06, 1.4, .02), r, 0, .03, 0), mesh(rb(1.02, .2, 1.3, .02), mat(0xfff8e8, { roughness: .9 }), .02, .15, 0), mesh(rb(1.1, .06, 1.4, .02), r, 0, .27, 0), mesh(rb(.07, .3, 1.4, .02), r, -.54, .15, 0)); const p = W.text(['ABC'], .8, .42, '#d83a4a', '#fff6dc'); p.rotation.x = -PI / 2; p.position.set(0, .305, 0); g.add(p); }
  // the telephone: a body that stays on the table and a receiver that does not
  const red = mat(0xe32636, { roughness: .18 }), ink = mat(0x17141c, { roughness: .4 }), br = mat(0xffc93a, { metalness: .55, roughness: .28 });
  { const g = W.phone = thing(grp()); const b = mesh(new THREE.CylinderGeometry(.36, .62, .46, 4, 1).rotateY(PI / 4), red, 0, .27, 0); b.scale.set(1.15, 1, .95); g.add(b, mesh(rb(1.14, .1, .96, .04), red, 0, .06, 0)); const d = grp(0, .32, .3); d.rotation.x = -.62; g.add(d); d.add(mesh(cyl(.27, .27, .05, 36).rotateX(PI / 2), mat(0xfff6e4, { roughness: .3 }), 0, 0, .02), mesh(new THREE.TorusGeometry(.27, .022, 10, 40), br, 0, 0, .05), mesh(cyl(.09, .09, .08, 24).rotateX(PI / 2), br, 0, 0, .04)); for (let i = 0; i < 10; i++) { const a = i * .56 + .5; d.add(mesh(cyl(.036, .036, .02, 14).rotateX(PI / 2), ink, cos(a) * .185, sin(a) * .185, .05)); } for (const s of [-1, 1]) g.add(mesh(rb(.1, .16, .3, .03), br, s * .3, .56, 0)); }
  { const g = W.recv = thing(grp()); const c = new THREE.CatmullRomCurve3([V(-.52, 0, 0), V(-.36, .13, 0), V(0, .17, 0), V(.36, .13, 0), V(.52, 0, 0)]); g.add(mesh(new THREE.TubeGeometry(c, 26, .085, 14), red)); for (const s of [-1, 1]) g.add(mesh(cyl(.13, .18, .17, 26), red, s * .54, -.05, 0), mesh(cyl(.15, .15, .03, 26), ink, s * .54, -.14, 0)); }   // the ear is at -x, the mouth at +x
  W.rCord = reg(pool(new THREE.SphereGeometry(.028, 8, 6), 260, {}, ink));
  // a curly cord from a to b that hangs through
  W.cord = (a, b, sag = .5, n = 250) => { const A = V(...a), B = V(...b), l = A.distanceTo(B) + .01; for (let i = 0; i <= n; i++) { const u = i / n, q = u * PI * 2 * 22, p = A.clone().lerp(B, u); W.rCord.put(p.x + cos(q) * .055, p.y - sag * 4 * u * (1 - u) + (l > 0 ? sin(q) * .055 : 0), p.z + sin(q) * .055, 0, 0, 0, 1); } };
  // the board: a back, an empty front, and three texts
  { const g = W.slate = thing(grp()), wd = mat(0xb87840, { roughness: .6 }); g.add(mesh(rb(3.2, 1.8, .1, .03), wd, 0, 0, 0), mesh(rb(3.0, 1.6, .06, .02), mat(0xffffff, { roughness: .7 }), 0, 0, .04)); for (const [x, y, w, h] of [[0, .86, 3.3, .14], [0, -.86, 3.3, .14], [-1.58, 0, .14, 1.8], [1.58, 0, .14, 1.8]]) g.add(mesh(rb(w, h, .2, .04), wd, x, y, .02)); for (const y of [-.4, .4]) g.add(mesh(rb(2.9, .16, .06, .02), wd, 0, y, -.07));
    const T = { word: W.text(['GOODBYE'], 2.92, 1.5, '#ffffff', '#e01b24'), see: W.text(['SEE YOU', 'TOMORROW!'], 2.92, 1.5, '#ffffff', '#1f6fe0') }; for (const k in T) { T[k].position.set(0, 0, .078); g.add(T[k]); } g.say = k => { for (const n in T) T[n].visible = n === k; }; }
  { const g = W.pen = thing(grp()); g.add(mesh(cyl(.07, .07, .7, 16), red), mesh(cyl(.075, .075, .22, 16), mat(0xffffff), 0, .1, 0), mesh(cyl(.02, .06, .12, 12), ink, 0, -.4, 0)); }
  // two strips of tape, crossed, for a mouth
  const tm = mat(0xf2ead2, { roughness: .75 }), tape = (host, x, y, z, s) => { const g = grp(x, y, z); for (const a of [.42, -.42]) { const o = mesh(rb(.62, .17, .03, .012), tm, 0, 0, a > 0 ? .012 : 0); o.rotation.z = a; g.add(o); } g.k = s; g.on = k => { g.visible = k > .02; g.scale.setScalar(s * k); }; g.visible = false; W.extra.push(g); host.add(g); return g; };
  W.tape = new Map([W.nico, W.guy, W.gran, W.teacher, W.mom, W.dad, W.girl, W.bro, W.driver, W.lady, W.baker, W.mayor, ...W.kids].map(q => [q, tape(q.H, 0, -.265, .74, 1.25)])); W.frogTape = tape(W.duck.b, 0, .45, .57, .95);
  // a red hoop to point something out
  W.hoops = [0, 1, 2, 3, 4].map(() => { const g = thing(mesh(new THREE.TorusGeometry(1, .075, 12, 60), mat(0xff2418, { roughness: .4, emissive: 0xff1408, emissiveIntensity: .45 }))); return g; });
  // the shout: three rings that run away from a mouth
  W.shout = (u, x, y, z, r, life = .6) => { W.waves.forEach((g, i) => { const v = (u - i * .1) / life; g.visible = v > 0 && v < 1; if (!g.visible) return; g.position.set(x, y, z + v * 1.2); g.scale.set(1, 1, 1).multiplyScalar(r * (1 - (1 - v) ** 2) + .1); }); };
  W.waves = [0, 1, 2].map(i => thing(mesh(new THREE.TorusGeometry(1, .035, 10, 80), mat(i === 1 ? 0xffd23a : 0xffffff, { roughness: .4, emissive: i === 1 ? 0xffc020 : 0xffffff, emissiveIntensity: .7 }))));
}

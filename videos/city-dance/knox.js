// Knox, the host. The world falls apart behind him and he finishes his drink. Everything that makes him Knox is in this file.
// Never changed: white mop of hair, black hoodie with the :| face, headphones with a ring of light, the lime slush that is never spilled.
import * as THREE from './assets/vendor/three.module.js';
import { mat, mesh, rb, sph, cyl, grp, person, canvasTex, rng } from './world.js';
const PI = Math.PI, BLACK = 0x23252f, LIME = 0x7dff1f, LAMP = { fine: 0x7dff1f, hmm: 0xffc21a, bad: 0xff2a2a, off: 0x14151a };
const glowM = c => new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: .9, roughness: .5 });
const jersey = (g, W, H) => { g.fillStyle = '#262833'; g.fillRect(0, 0, W, H); g.fillStyle = 'rgba(255,255,255,.035)'; for (let y = 0; y < H; y += 3) for (let x = (y / 3 % 2) * 2; x < W; x += 4) g.fillRect(x, y, 2, 1.5); };
const sleeve = (g, W, H) => { jersey(g, W, H); g.fillStyle = '#7dff1f'; g.fillRect(0, H * .3, W, H * .035); g.fillRect(0, H * .36, W, H * .035); };
const cargo = (g, W, H) => { g.fillStyle = '#4a4e5e'; g.fillRect(0, 0, W, H); const R = rng(4); for (let i = 0; i < 700; i++) { g.fillStyle = R() < .5 ? 'rgba(255,255,255,.05)' : 'rgba(0,0,0,.07)'; g.fillRect(R() * W, R() * H, 1, 5); } };

export function mkKnox() {
  const lamp = glowM(LAMP.fine);
  const P = person({ skin: 0xf2bd92, shirt: BLACK, top: jersey, sleeve, hemC: 0x15161d, cuff: .74, pants: 0x4a4e5e, leg: cargo, shoe: 0xf4f6fa, hair: 'fluff', hairColor: 0xeef1ff, scale: .575,
    extras(P, { body, H }) {
      const bl = mat(BLACK, { roughness: .92 }), dk = mat(0x15161d, { roughness: .8 }), li = mat(LIME, { roughness: .5, emissive: LIME, emissiveIntensity: .25 });
      // the print on the chest: his own face
      for (const s of [-1, 1]) body.add(mesh(rb(.17, .24, .05, .04), li, s * .22, 2.5, .385)); body.add(mesh(rb(.62, .11, .05, .04), li, 0, 2.18, .385));
      // pocket, hood, strings
      body.add(mesh(rb(1.0, .34, .12, .06, 4), bl, 0, 1.84, .39)); for (const s of [-1, 1]) { const sl = mesh(rb(.045, .28, .03, .015, 2), dk, s * .46, 1.84, .45); sl.rotation.z = -s * .22; body.add(sl); body.add(mesh(cyl(.028, .028, .22, 8), mat(0x8b90a2), s * .4, 2.78, .4)); }
      const hb = mesh(sph(.5, 24, 16), bl, 0, 2.98, -.42); hb.scale.set(1.36, .8, .66); body.add(hb); const c = mesh(new THREE.TorusGeometry(.5, .14, 16, 40), bl, 0, 2.93, -.02); c.rotation.x = PI / 2; c.scale.set(1.14, .84, 1); body.add(c);
      // headphones
      const band = mesh(new THREE.TorusGeometry(.98, .075, 14, 48, PI), dk, 0, .1, -.02); H.add(band); const pad = mesh(new THREE.TorusGeometry(.93, .06, 12, 40, PI * .5), mat(0x3a3d4c, { roughness: .9 }), 0, .1, -.02); pad.rotation.z = PI * .25; H.add(pad);
      for (const s of [-1, 1]) { const g = grp(s * .86, -.04, -.02); g.rotation.z = -s * PI / 2; g.add(mesh(cyl(.36, .4, .24, 36), dk), mesh(cyl(.3, .3, .06, 36), bl, 0, .13, 0)); const r = mesh(new THREE.TorusGeometry(.265, .045, 12, 40), lamp, 0, .15, 0, false); r.rotation.x = PI / 2; g.add(r); H.add(g); }
      for (const l of [P.legL, P.legR]) { const s = l === P.legL ? -1 : 1; l.add(mesh(rb(.14, .4, .46, .05), mat(0x3d4150, { roughness: .9 }), s * .38, -.42, 0)); l.add(mesh(rb(.16, .07, .3, .02), li, s * .39, -.3, 0)); }
      // shoes: lime heel and tongue
      for (const l of [P.legL, P.legR]) l.hang(mesh(rb(.76, .11, .3, .04), li, 0, -1.26, -.26)), l.hang(mesh(rb(.34, .16, .1, .04), li, 0, -1.06, .4));
    } });
  P.lamp = n => { lamp.color.setHex(LAMP[n]); lamp.emissive.setHex(LAMP[n]); }; return P;
}
// a clear cup with lime slush, a dome and a red straw
function mkCup() {
  const g = grp(), clear = new THREE.MeshStandardMaterial({ color: 0xeafcff, transparent: true, opacity: .22, roughness: .05, depthWrite: false }), sl = mat(0x86f52a, { roughness: .35, emissive: 0x4fc400, emissiveIntensity: .25 }), wh = mat(0xffffff, { roughness: .4 }), rd = mat(0xff2f45, { roughness: .4 });
  g.add(mesh(cyl(.25, .185, .62, 32), sl, 0, .31, 0)); const top = mesh(sph(.245, 28, 14), sl, 0, .62, 0); top.scale.y = .62; g.add(top); g.add(mesh(cyl(.272, .272, .05, 32), wh, 0, .63, 0)); const dome = mesh(new THREE.SphereGeometry(.262, 28, 12, 0, 6.3, 0, PI / 2), clear, 0, .65, 0, false); g.add(dome);
  g.add(mesh(cyl(.262, .24, .2, 32), wh, 0, .3, 0)); const st = mesh(cyl(.034, .034, .72, 12), rd, .05, 1.0, .02); st.rotation.z = -.14; g.add(st); const b = mesh(cyl(.034, .034, .2, 12), rd, .02, 1.38, .02); b.rotation.z = .9; g.add(b); return g;
}
export function addKnox(W, scene) {
  W.knoxes = Array.from({ length: 10 }, mkKnox); W.knox = W.knoxes[0]; W.cups = W.knoxes.map(() => { const c = mkCup(); c.visible = false; scene.add(c); W.extra.push(c); return c; });
  W.knoxes.forEach(q => { q.root.visible = false; scene.add(q.root); W.people.push(q); });
  const fl = W.floor = new THREE.Mesh(new THREE.CircleGeometry(60, 60), mat(0x8a5cf0, { roughness: .95 })); fl.rotation.x = -PI / 2; fl.receiveShadow = true; fl.visible = false; scene.add(fl); W.extra.push(fl);
  { const t = canvasTex(1024, 512, g => { g.fillStyle = '#f4ecd6'; g.fillRect(0, 0, 1024, 512); const R = rng(8); for (let i = 0; i < 70; i++) { const x = R() * 1024, y = 60 + R() * 392, r = 8 + R() * R() * 62; g.fillStyle = 'rgba(150,136,130,.34)'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,255,255,.7)'; g.lineWidth = r * .14; g.beginPath(); g.arc(x, y, r, .3, 2.6); g.stroke(); } }); const m = W.moonB = new THREE.Mesh(sph(1, 64, 40), mat(0xffffff, { map: t, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: .55, roughness: .95 })); m.visible = false; scene.add(m); W.extra.push(m); }
  { const b = W.iceB = grp(); b.add(mesh(rb(2.3, 2.75, 1.4, .1, 4), new THREE.MeshStandardMaterial({ color: 0xa8dcff, transparent: true, opacity: .2, roughness: .05, depthWrite: false })), mesh(rb(2.42, .16, 1.52, .07, 3), mat(0xf6fbff, { roughness: .8 }), 0, 1.43, 0)); for (let i = 0; i < 7; i++) { const k = mesh(new THREE.ConeGeometry(.05 + .02 * (i % 3), .3 + .13 * (i * 5 % 4), 10), mat(0xd8f0ff, { roughness: .15 }), -1.02 + i * .34, 1.22 - .065 * (i * 5 % 4), .72); k.rotation.x = PI; b.add(k); } b.visible = false; scene.add(b); W.extra.push(b); }
}

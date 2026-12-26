// "Gravity Turns Off at Noon" - every pose, camera and overlay is a pure function of t.
import * as THREE from './assets/vendor/three.module.js';
import { buildWorld, grp, clamp01, lerp, ss } from './world.js';
import { addProps } from './props.js';
import { addNoon, BALL } from './noon.js';
import { LM, WET } from './light.js';
import DATA from './words.js';
import { studio } from './solid.js';
import { drawSpeedLines } from './world-3d.js';
import { lips } from './rig.js';
import { story } from './shots.js';
const { segs, words, duration, punch } = DATA, S = Object.fromEntries(segs.map(s => [s.id, s]));
const SPOKEN = t => segs.some(s => t > s.s && t < s.e) && words.some(q => t >= q[0] && t < q[0] + .26);
export const DUR = duration;
const w = (id, word, k = 0) => { const q = S[id], h = words.filter(x => x[0] >= q.s - .002 && x[0] <= q.e && x[1].replace(/[^A-Za-z0-9'-]/g, '').toLowerCase() === word)[k]; if (!h) throw new Error('no word ' + id + '/' + word + ': ' + words.filter(x => x[0] >= q.s - .002 && x[0] <= q.e).map(x => x[1])); return h[0]; };
const at = id => S[id].s - .06, $ = id => document.getElementById(id), sin = Math.sin, cos = Math.cos, PI = Math.PI;
// a, b sky; hs, hg, hi light from all around; kc, ki, d sun; fc, fl soft light from the camera's side
const MOODS = {
  noon:   { a: 0x1c6be0, b: 0xc4e6ff, fog: 0xcbe6fa, n: 60, f: 280, hs: 0xdcebff, hg: 0xc4ab8c, hi: 1.4, kc: 0xffefd0, ki: 3.3, d: [-.42, .84, .42], stars: 0, lamp: 0, exp: .95, fl: .75, fc: 0xfff4e4 },
  snowy:  { a: 0x6fa6e8, b: 0xe6f2ff, fog: 0xe4effb, n: 30, f: 170, hs: 0xeaf3ff, hg: 0xd8e2f2, hi: 1.15, kc: 0xffe8c4, ki: 2.2, d: [-.55, .6, .5], stars: 0, lamp: .5, exp: .92, fl: .6, fc: 0xffeedc },
  minute2:{ a: 0x2a5fd0, b: 0xffd9a0, fog: 0xffd9b4, n: 54, f: 250, hs: 0xd8e2ff, hg: 0xc49a80, hi: 1.35, kc: 0xffd28c, ki: 3.5, d: [-.62, .55, .5], stars: 0, lamp: .1, exp: 1.08, fl: 1.2, fc: 0xffe6c8 },
  minute3:{ a: 0x6a68bc, b: 0xff9a6a, fog: 0xf0977c, n: 46, f: 230, hs: 0xc4c0ff, hg: 0xb07a80, hi: 1.25, kc: 0xffa860, ki: 3.7, d: [-.72, .4, .5], stars: .25, lamp: .7, exp: 1.12, fl: 1.15, fc: 0xffcfae },
  gold:   { a: 0x4a86e0, b: 0xffd9a4, fog: 0xffdcb0, n: 46, f: 230, hs: 0xe4ebff, hg: 0xd8b8a0, hi: 1.3, kc: 0xffc67c, ki: 3.4, d: [-.62, .46, .56], stars: 0, lamp: .5, exp: 1.06, fl: 1.2, fc: 0xffe2c4 },
  high:   { a: 0x1440b8, b: 0x8fd0ff, fog: 0xbfe2ff, n: 60, f: 330, hs: 0xdcebff, hg: 0xa8c4e8, hi: 1.05, kc: 0xffefd4, ki: 2.7, d: [-.5, .7, .5], stars: .2, lamp: 0, exp: .96, fl: .8, fc: 0xfff4e4 },
  klass:  { a: 0x2f7fe6, b: 0xcfeaff, fog: 0xcfeaff, n: 60, f: 220, hs: 0xfff4e2, hg: 0xb98a62, hi: 1.9, kc: 0xfff2d6, ki: 3.3, d: [.85, .8, .45], stars: 0, lamp: 0, exp: 1.08, fl: .75, fc: 0xcfe2ff },
  kitchen:{ a: 0x2f7fe6, b: 0xcfeaff, fog: 0xffe8cc, n: 60, f: 220, hs: 0xfff2e0, hg: 0xc99a72, hi: 1.25, kc: 0xfff0d2, ki: 2.5, d: [.5, .8, .75], stars: 0, lamp: 0, exp: .92, fl: .5, fc: 0xffe9d0 },
  works:  { a: 0x0b1450, b: 0x3a4a94, fog: 0x1a1c40, n: 14, f: 70, hs: 0xc4ccff, hg: 0x7a4a38, hi: 1.2, kc: 0xffdf9a, ki: 3.4, d: [-.25, .5, -.85], stars: 0, lamp: 1.5, exp: 1.12, fl: 1.0, fc: 0xffd9a8 },
  room:   { a: 0x6f9fe0, b: 0xffe4c0, fog: 0xffe9d0, n: 5000, f: 9000, hs: 0xfff0dc, hg: 0xc99a78, hi: 1.55, kc: 0xffe2b0, ki: 3.4, d: [-.55, .72, .62], stars: 0, lamp: .3, exp: 1.05, fl: .9, fc: 0xffe6cc },
  lonely: { a: 0x141c4a, b: 0x3a3f7c, fog: 0x2a2f66, n: 5000, f: 9000, hs: 0x8fa0e8, hg: 0x4a3a58, hi: 1.0, kc: 0xffa860, ki: 1.5, d: [-.55, .42, -.35], stars: 0, lamp: 1.1, exp: 1.1, fl: .55, fc: 0xa9b6ff },
  shelf:  { a: 0x2a3a6a, b: 0xffd2a0, fog: 0xffe0c0, n: 5000, f: 9000, hs: 0xffe6cc, hg: 0x8a6048, hi: 1.3, kc: 0xffcf90, ki: 3.0, d: [-.6, .6, .7], stars: 0, lamp: .8, exp: 1.22, fl: .8, fc: 0xffd9b0 },
};

export async function initFilm() {
  await document.fonts.load('700 60px Fredoka', 'NOON 12:00 -');
  const renderer = new THREE.WebGLRenderer({ canvas: $('gl-canvas'), antialias: false, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.toneMapping = THREE.NeutralToneMapping;
  const scene = new THREE.Scene(); scene.environment = studio(renderer); scene.fog = new THREE.Fog(0xffffff, 60, 260);
  const cam = new THREE.PerspectiveCamera(45, 1080 / 1920, .1, 6000);
  const hemi = new THREE.HemisphereLight(), key = new THREE.DirectionalLight(), rim = new THREE.DirectionalLight(0x9cc4ff, 1.1), pts = [0, 1].map(() => new THREE.PointLight(0xffbe4d, 0, 60, 1.4)); scene.add(hemi, key, key.target, rim, rim.target, ...pts);
  key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -.0006; key.shadow.normalBias = .05; key.shadow.radius = 2.4;
  const W = buildWorld(scene, (a, s) => { addProps(a, s); addNoon(a, s); }), { duck } = W;
  // all that lives inside the glass hangs on one node, so that the whole ball can be shaken
  const ball = W.ball = grp(); scene.add(ball); { const out = new Set([hemi, key, key.target, rim, rim.target, ...pts, ball, W.sky, W.stars, W.clouds, W.room, W.shelf, W.eye, W.rim, W.girl.root, W.classroom, W.kitchen, W.works]); for (const o of [...scene.children]) if (!out.has(o)) ball.add(o); }
  W.tilt = (x = 0, y = 0, a = 0) => { ball.rotation.set(0, 0, a); ball.position.set(x + sin(a) * BALL.y, y + BALL.y - cos(a) * BALL.y, 0); };
  // what can leave the ground, with the place it belongs to
  W.movers = [...W.houses, ...W.trees, ...W.tables, ...W.benches, W.school, W.bakery, W.bank, W.fountain, W.kiosk, W.cart, W.stop, W.pedestal, W.tower, W.bell, ...W.hands.map(h => h.root)].map(o => ({ o, p: o.position.clone(), r: o.rotation.clone(), s: o.scale.clone() }));
  const c1 = new THREE.Color(), c2 = new THREE.Color(), dir = new THREE.Vector3(), aimAt = new THREE.Vector3(); let aim = 10, fillK = 1, T0 = 0, speed = 0, flash = 0, dark = 0, soft = 1, near = 1;
  const mood = (A, B = A, k = 0) => { const a = MOODS[A], b = MOODS[B], C = (o, q) => o.setHex(a[q]).lerp(c2.setHex(b[q]), k), N = q => lerp(a[q], b[q], k);
    C(W.sky.material.uniforms.a.value, 'a'); C(W.sky.material.uniforms.b.value, 'b'); C(scene.fog.color, 'fog'); scene.fog.near = N('n'); scene.fog.far = N('f'); C(hemi.color, 'hs'); C(hemi.groundColor, 'hg'); hemi.intensity = N('hi') * .56; scene.environmentIntensity = N('hi') * .22; C(key.color, 'kc'); key.intensity = N('ki') * 1.06; C(rim.color, 'fc'); fillK = N('fl');
    dir.set(...a.d).lerp(new THREE.Vector3(...b.d), k).normalize(); W.stars.material.opacity = N('stars'); W.stars.visible = N('stars') > .02; W.blade.emissiveIntensity = .5 * (1 - .92 * Math.min(1, N('lamp') * 1.2)); W.lamp.emissiveIntensity = N('lamp'); W.glass.emissiveIntensity = N('lamp') * .8; W.cloudMat.color.setHex(0xffffff).lerp(c1.copy(scene.fog.color), clamp01(N('stars') + .25)); W.cloudMat.emissiveIntensity = .28 * (1 - N('stars')); renderer.toneMappingExposure = N('exp'); };
  const focus = (x, y, z, r) => { aimAt.set(x, y, z); key.target.position.set(x, y, z); key.position.set(x + dir.x * 120, y + dir.y * 120, z + dir.z * 120); const s = key.shadow.camera; s.left = s.bottom = -r; s.right = s.top = r; s.near = 10; s.far = 260; s.updateProjectionMatrix(); };
  // the soft light comes from a little to the left of the camera
  const fill = () => { const v = new THREE.Vector3().subVectors(cam.position, aimAt).normalize(), h = Math.hypot(v.x, v.z), a = h > .08 ? Math.atan2(v.x, v.z) - .3 : -.3; rim.target.position.copy(aimAt); rim.position.set(aimAt.x + sin(a) * 60, aimAt.y + Math.max(-20, v.y * 60) + 24, aimAt.z + cos(a) * 60); rim.intensity = fillK; };
  const LIP = lips(words, segs);
  const api = { W, S, words, DUR, w, at, cam, mood, focus, LM, THREE, BALL,
    look(px, py, pz, lx, ly, lz, fov = 45, roll = 0) { const d = Math.hypot(px - lx, py - ly, pz - lz), b = .012 * d; cam.fov = fov; cam.position.set(px + sin(T0 * 1.1) * b, py + sin(T0 * 1.7 + 1) * b * .7, pz); cam.up.set(0, 1, 0); if (Math.hypot(px - lx, pz - lz) < .06 * d) cam.up.set(0, 0, -1); cam.lookAt(lx, ly, lz); aim = d; if (roll) cam.rotateZ(roll); cam.updateProjectionMatrix(); },
    orb(x, y, z, r, a, h, fov = 45, roll = 0) { api.look(x + sin(a) * r, y + h, z + cos(a) * r, x, y, z, fov, roll); },
    aim(d) { aim = d; }, soft(k, far = false) { soft = k; near = far ? 0 : 1; }, speed(k) { speed = Math.max(speed, k); }, flash(k) { flash = Math.max(flash, k); }, dark(k) { dark = Math.max(dark, k); },
    light(i, x, y, z, k, c = 0xffbe4d, d = 40) { const p = pts[i]; p.position.set(x, y, z); p.intensity = k; p.color.setHex(c); p.distance = d; },
    shake(t, h, k = .5, len = .5) { const d = t - h; if (d < 0 || d > len) return; const e = k * (1 - d / len) ** 2; cam.position.x += sin(d * 91) * e; cam.position.y += cos(d * 77) * e; },
    shape: t => LIP(t), fog(n, f) { scene.fog.near = n; scene.fog.far = f; }, fillAt(k) { fillK = k; },
  };
  const shots = story(api).sort((a, b) => a[0] - b[0]), starts = shots.map(s => s[0]);
  const hideAll = () => { W.people.forEach(q => { q.neck.scale.setScalar(q.n0 ??= q.neck.scale.x); q.reset(); q.root.visible = false; q.root.rotation.order = 'YXZ'; q.root.scale.setScalar(q.s0 ??= q.root.scale.x); }); W.extra.forEach(o => { o.visible = false; }); duck.reset(); duck.root.visible = false; duck.root.rotation.order = 'YXZ'; duck.root.scale.setScalar(.8); W.leash.visible = true; W.maw.visible = W.beard.visible = false; W.teacher.peek(0); pts.forEach(p => { p.intensity = 0; });
    W.movers.forEach(({ o, p, r, s }) => { o.position.copy(p); o.rotation.copy(r); o.scale.copy(s); o.visible = true; }); W.school.children.forEach(c => { c.visible = true; }); W.town.visible = W.clouds.visible = W.sky.visible = W.bunting.visible = W.stoneG.visible = true; W.hands.forEach(h => { h.root.visible = true; }); W.wind.value = T0; LM.cut.value = -99; W.stoneSet(); W.stone.root.visible = true; W.cover(0); W.outdoors(true); W.tilt(); W.rim.off = false; W.panes.visible = true; W.paneM.opacity = .13; W.lamp.emissiveIntensity = 0; soft = 1; near = 1; dark = 0; };
  const fx = $('fx-canvas').getContext('2d');
  const TINY = new Set('in this a the is it its my to and did was for of on at he she i one so then but just that with has been and when now how who all had as by also our are an not her his'.split(' '));
  const HERO = new Set('town gravity noon minute lot hold tuesday nico frog waffles rope why grandma lunch mouth teacher desk floor school mayor glued statue snows july clock twelve up two three back everybody flying away tower grabbed whole fell birds clouds sky glass behind giant eye girl shaking mean snow knocked waved down gently hello you globe home listen somebody knocking'.split(' '));
  const cap = $('caption-word');
  function caption(t) { let i = -1; for (let k = 0; k < words.length && words[k][0] <= t + .02; k++) i = k; if (i < 0) { cap.textContent = ''; return; } const [s, raw] = words[i], sg = segs.find(q => s >= q.s - .001 && s <= q.e + .001); if (sg && t > sg.e + (sg.id === 'loop' ? .1 : .3)) { cap.textContent = ''; return; }
    const k = raw.toLowerCase().replace(/[^a-z0-9']/g, '').replace(/'s$/, ''), last = !words[i + 1] || words[i + 1][0] > sg.e; const keep = /^(Nico|Waffles|Grandma|I)\b/.test(raw); let txt = keep ? raw : raw.toLowerCase();
    const loud = punch.some(q => Math.abs(q[0] - s) < .002); cap.textContent = loud ? raw.replace(/[.,]$/, '').toUpperCase() : txt.replace(/[.,!]$/, ''); const tier = loud ? 'hit' : HERO.has(k) || (last && !TINY.has(k)) ? 'hero' : TINY.has(k) ? 'tiny' : 'mid'; cap.className = 'tier-' + tier; const d = clamp01((t - s) / .1); cap.style.transform = `scale(${d < .6 ? lerp(tier === 'tiny' ? .95 : .72, 1.08, d / .6) : lerp(1.08, 1, (d - .6) / .4)}) rotate(${loud ? (4 * Math.cos((t - s) * 40) * Math.exp(-(t - s) * 7)).toFixed(2) : 0}deg)`; }

  const hit = t => { let k = 0, big = 0, q = null; for (const [t0, h, , wd] of punch) { const d = t - t0 + .03; if (d < 0 || d > .62) continue; const e = Math.min(1, d / .07) * (1 - ss(.3, .62, d)) * Math.min(1, h / 5); if (e > k) { k = e; q = t0; big = h >= 5 ? 1 : 0; } } return { k, big, t0: q }; };

  const footM = new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, color: 0x0a0820, map: (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), q = g.createRadialGradient(64, 64, 8, 64, 64, 64); q.addColorStop(0, 'rgba(255,255,255,.62)'); q.addColorStop(.5, 'rgba(255,255,255,.3)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })() }), spots = Array.from({ length: 20 }, () => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), footM); m.rotation.x = -PI / 2; ball.add(m); return m; });

  const feet = () => { let n = 0; for (const q of W.people) { const o = q.root; if (n > 19 || !o.visible || Math.abs(o.position.y) > .06 || Math.abs(o.rotation.x) > .2) continue; const m = spots[n++], s = o.scale.x, up = Math.max(0, q.body.position.y); m.visible = up < 1.2; m.position.set(o.position.x, .06, o.position.z); m.scale.set(s * 3.1, s * 2.5, 1).multiplyScalar(1 - up * .4); } for (; n < 20; n++) spots[n].visible = false; };
  const lens = { finish() {} };   // the path tracer puts its own function here and reads distance and softness from it
  const draw = t => { feet(); const lip = LIP(t), sp = SPOKEN(t); W.people.forEach((q, i) => { if (q.root.visible) q.live(t, i, sp, lip); }); const far = Math.abs(cam.position.x) > 150; W.sky.position.set(far ? cam.position.x : 0, 0, far ? cam.position.z : 0); W.stars.position.copy(W.sky.position); fill(); if (W.globe.visible && !W.rim.off) W.rim.fit(cam); renderer.render(scene, cam); };
  function renderAt(t) {
    t = Math.max(0, Math.min(DUR - 1e-4, t)); let i = 0; while (i + 1 < shots.length && shots[i + 1][0] <= t) i++; const s0 = shots[i][0], s1 = shots[i + 1]?.[0] ?? DUR; T0 = t; speed = flash = 0; hideAll(); shots[i][1](t, (t - s0) / (s1 - s0), s1 - s0);
    const H = hit(t);
    if (H.k > 0) { cam.fov *= 1 - .16 * H.k; const q = t - H.t0; cam.rotateZ((H.big ? .06 : .035) * H.k * cos(q * 34)); cam.updateProjectionMatrix(); speed = Math.max(speed, (H.big ? .9 : .45) * H.k); if (H.big) flash = Math.max(flash, .7 * (1 - clamp01((q + .03) / .13))); }
    draw(t); lens.finish(cam, aim, near && aim > 26 ? 0 : soft); $('white-flash').style.opacity = flash; $('shade').style.opacity = dark; drawSpeedLines(fx, Math.min(1, speed), t); caption(t);
  }
  return { lens, scene, cam, renderAt, dur: DUR, starts, renderer, W };
}

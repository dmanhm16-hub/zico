// "Lost Toys Come Home" - every pose, camera and overlay is a pure function of t.
import * as THREE from './assets/vendor/three.module.js';
import { buildWorld, grp, clamp01, lerp, ss } from './world.js';
import { addProps } from './props.js';
import { addRooms } from './rooms.js';
import { addToys } from './toys.js';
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
  day:    { a: 0x1c6be0, b: 0xc4e6ff, fog: 0xcbe6fa, n: 60, f: 280, hs: 0xdcebff, hg: 0xc4ab8c, hi: 1.4, kc: 0xffefd0, ki: 3.3, d: [-.42, .84, .42], stars: 0, lamp: 0, exp: .95, fl: .75, fc: 0xfff4e4 },
  gold:   { a: 0xf4bc6c, b: 0xfff0c4, fog: 0xffe9b8, n: 34, f: 170, hs: 0xffeccc, hg: 0xd8b070, hi: 1.35, kc: 0xffcf78, ki: 3.5, d: [-.5, .55, .45], stars: 0, lamp: 0, exp: 1.0, fl: .95, fc: 0xffe2b4 },
  rain:   { a: 0x0e1236, b: 0x4a4a92, fog: 0x3a3c78, n: 15, f: 74, hs: 0x98a4f0, hg: 0x4a4458, hi: 1.12, kc: 0xc8d6ff, ki: 1.9, d: [.28, .55, -.72], stars: 0, lamp: .85, exp: 1.3, fl: .75, fc: 0xffdcb4 },
  rainday:{ a: 0x4d6f9e, b: 0xb4c8dc, fog: 0xa8bccf, n: 24, f: 110, hs: 0xdde8f8, hg: 0x9a948c, hi: 1.45, kc: 0xf4f6ff, ki: 1.7, d: [-.4, .84, .42], stars: 0, lamp: .4, exp: 1.08, fl: .95, fc: 0xfff0dc },
  after:  { a: 0x1b2466, b: 0xe0907c, fog: 0x8a70a0, n: 26, f: 130, hs: 0xb4b4f0, hg: 0x5a4c5c, hi: 1.15, kc: 0xffc8a4, ki: 1.7, d: [.5, .42, -.6], stars: .55, lamp: .8, exp: 1.2, fl: .85, fc: 0xffdcb8 },
  room:   { a: 0x14184a, b: 0x5a62b0, fog: 0x44488c, n: 34, f: 190, hs: 0xa8b0ee, hg: 0x5a4a52, hi: 1.0, kc: 0xcdd8ff, ki: 1.7, d: [-.3, .62, -.72], stars: 0, lamp: .6, exp: 1.18, fl: .75, fc: 0xffd8b0 },
  kitchen:{ a: 0x2f7fe6, b: 0xcfeaff, fog: 0xffe8cc, n: 60, f: 220, hs: 0xfff2e0, hg: 0xc9b69a, hi: 1.25, kc: 0xfff0d2, ki: 2.5, d: [.5, .8, .75], stars: 0, lamp: 0, exp: .92, fl: .55, fc: 0xffe9d0 },
  autumn: { a: 0x5a8ed0, b: 0xffd8a0, fog: 0xffd8a8, n: 44, f: 220, hs: 0xffeccc, hg: 0xd09858, hi: 1.3, kc: 0xffc070, ki: 3.4, d: [-.42, .8, .45], stars: 0, lamp: 0, exp: .98, fl: .85, fc: 0xffe2b4 },
  snow:   { a: 0x7fa6d8, b: 0xe8f0fa, fog: 0xdfe9f6, n: 10, f: 62, hs: 0xf2f6ff, hg: 0xc8d4ea, hi: 1.35, kc: 0xffffff, ki: 1.9, d: [-.5, .6, .4], stars: 0, lamp: 0, exp: .9, fl: .7, fc: 0xf0f4ff },
  beach:  { a: 0x3f94e0, b: 0xffe2a8, fog: 0xffe6b8, n: 60, f: 300, hs: 0xffeccc, hg: 0xe0b878, hi: 1.35, kc: 0xffd488, ki: 3.4, d: [-.55, .6, .5], stars: 0, lamp: 0, exp: .98, fl: .95, fc: 0xffe6c0 },
  swim:   { a: 0x20385e, b: 0x7f9cba, fog: 0x6f8cab, n: 18, f: 90, hs: 0xc4d6ee, hg: 0x3f5f7f, hi: 1.35, kc: 0xe4ecff, ki: 2.2, d: [-.45, .7, .5], stars: 0, lamp: 0, exp: 1.15, fl: 1.0, fc: 0xfff0dc },
  desert: { a: 0x4aa0ea, b: 0xffe0a4, fog: 0xffdca4, n: 44, f: 200, hs: 0xffecd0, hg: 0xe0a058, hi: 1.25, kc: 0xffd890, ki: 3.7, d: [.55, .55, .45], stars: 0, lamp: 0, exp: .95, fl: .85, fc: 0xffe6c0 },
  dawn:   { a: 0x4a86dc, b: 0xffd0a0, fog: 0xffd6b0, n: 34, f: 190, hs: 0xffe8d4, hg: 0xa8b078, hi: 1.35, kc: 0xffcf8c, ki: 3.2, d: [.3, .42, -.75], stars: 0, lamp: 0, exp: 1.02, fl: 1.25, fc: 0xffecd0 },
};

// what is left of the twelve hues (red, orange, yellow, lime, green, spring, cyan, azure, blue, violet, magenta, rose)
const OFF = { r: [0, .85, 1, 1, 1, 1, 1, 1, 1, 1, .55, .08], g: [1, 1, 1, .06, 0, .05, .75, 1, 1, 1, 1, 1], b: [1, 1, 1, 1, 1, .8, .04, 0, 0, .12, .8, 1], y: [1, .3, 0, .6, 1, 1, 1, 1, 1, 1, 1, 1], all: Array(12).fill(0), none: Array(12).fill(1), red: [1, .25, 0, 0, 0, 0, 0, 0, 0, 0, .3, 1], blue: [0, 0, 0, 0, 0, .1, .9, 1, 1, .5, 0, 0], green: [0, 0, 0, 1, 1, 1, .4, 0, 0, 0, 0, 0] };
const LEFT = s => { if (Array.isArray(s)) return s; if (OFF[s] && s.length > 1) return OFF[s]; return [...s].reduce((a, c) => a.map((v, i) => v * OFF[c][i]), Array(12).fill(1)); };
export async function initFilm() {
  await document.fonts.load('700 60px Fredoka', 'MADE FOR NICO + WAFFLES 312 KM');
  const renderer = new THREE.WebGLRenderer({ canvas: $('gl-canvas'), antialias: false, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.toneMapping = THREE.NeutralToneMapping;
  const scene = new THREE.Scene(); scene.environment = studio(renderer); scene.fog = new THREE.Fog(0xffffff, 60, 260);
  const cam = new THREE.PerspectiveCamera(45, 1080 / 1920, .1, 6000);
  const hemi = new THREE.HemisphereLight(), key = new THREE.DirectionalLight(), rim = new THREE.DirectionalLight(0x9cc4ff, 1.1), pts = [0, 1].map(() => new THREE.PointLight(0xffbe4d, 0, 60, 1.4)); scene.add(hemi, key, key.target, rim, rim.target, ...pts);
  key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -.0006; key.shadow.normalBias = .05; key.shadow.radius = 2.4;
  const W = buildWorld(scene, (a, s) => { addProps(a, s); addRooms(a, s); addToys(a, s); }), { duck } = W;
  // what can leave the ground, with the place it belongs to
  W.movers = [...W.houses, ...W.trees, ...W.tables, ...W.benches, W.school, W.bakery, W.bank, W.fountain, W.kiosk, W.cart, W.stop, W.tower, W.bell, ...W.hands.map(h => h.root)].map(o => ({ o, p: o.position.clone(), r: o.rotation.clone(), s: o.scale.clone() }));
  const c1 = new THREE.Color(), c2 = new THREE.Color(), dir = new THREE.Vector3(), aimAt = new THREE.Vector3(); let aim = 10, fillK = 1, T0 = 0, speed = 0, flash = 0, dark = 0, soft = 1, near = 1, iris = 0, irisB = 0;
  const mood = (A, B = A, k = 0) => { const a = MOODS[A], b = MOODS[B], C = (o, q) => o.setHex(a[q]).lerp(c2.setHex(b[q]), k), N = q => lerp(a[q], b[q], k);
    C(W.sky.material.uniforms.a.value, 'a'); C(W.sky.material.uniforms.b.value, 'b'); C(scene.fog.color, 'fog'); scene.fog.near = N('n'); scene.fog.far = N('f'); C(hemi.color, 'hs'); C(hemi.groundColor, 'hg'); hemi.intensity = N('hi') * .56; scene.environmentIntensity = N('hi') * .22; C(key.color, 'kc'); key.intensity = N('ki') * 1.06; C(rim.color, 'fc'); fillK = N('fl');
    dir.set(...a.d).lerp(new THREE.Vector3(...b.d), k).normalize(); W.stars.material.opacity = N('stars'); W.stars.visible = N('stars') > .02; W.blade.emissiveIntensity = .5 * (1 - .92 * Math.min(1, N('lamp') * 1.2)); W.lamp.emissiveIntensity = N('lamp'); W.glass.emissiveIntensity = N('lamp') * .8; W.cloudMat.color.setHex(0xffffff).lerp(c1.copy(scene.fog.color), clamp01(N('stars') + .25)); W.cloudMat.emissiveIntensity = .28 * (1 - N('stars')); renderer.toneMappingExposure = N('exp'); };
  const focus = (x, y, z, r) => { aimAt.set(x, y, z); key.target.position.set(x, y, z); key.position.set(x + dir.x * 120, y + dir.y * 120, z + dir.z * 120); const s = key.shadow.camera; s.left = s.bottom = -r; s.right = s.top = r; s.near = 10; s.far = 260; s.updateProjectionMatrix(); };
  // the soft light comes from a little to the left of the camera
  const fill = () => { const v = new THREE.Vector3().subVectors(cam.position, aimAt).normalize(), h = Math.hypot(v.x, v.z), a = h > .08 ? Math.atan2(v.x, v.z) - .3 : -.3; rim.target.position.copy(aimAt); rim.position.set(aimAt.x + sin(a) * 60, aimAt.y + Math.max(-20, v.y * 60) + 24, aimAt.z + cos(a) * 60); rim.intensity = fillK; };
  const LIP = lips(words, segs);
  const api = { W, S, words, DUR, w, at, cam, mood, focus, LM, THREE,
    look(px, py, pz, lx, ly, lz, fov = 45, roll = 0) { const d = Math.hypot(px - lx, py - ly, pz - lz), b = .012 * d; cam.fov = fov; cam.position.set(px + sin(T0 * 1.1) * b, py + sin(T0 * 1.7 + 1) * b * .7, pz); cam.up.set(0, 1, 0); if (Math.hypot(px - lx, pz - lz) < .06 * d) cam.up.set(0, 0, -1); cam.lookAt(lx, ly, lz); aim = d; if (roll) cam.rotateZ(roll); cam.updateProjectionMatrix(); },
    orb(x, y, z, r, a, h, fov = 45, roll = 0) { api.look(x + sin(a) * r, y + h, z + cos(a) * r, x, y, z, fov, roll); },
    aim(d) { aim = d; }, soft(k, far = false) { soft = k; near = far ? 0 : 1; }, speed(k) { speed = Math.max(speed, k); }, flash(k) { flash = Math.max(flash, k); }, dark(k) { dark = Math.max(dark, k); }, iris(k, b = 0) { iris = k; irisB = b; },
    // which hues are left inside and outside a ball round p. A set is a word of the letters r g b y (gone) or 'all'; 'none' leaves everything
    drain(a, b = a, p = [0, 0, 0], r = 1e5, s = .6) { W.drain = { in: LEFT(a), out: LEFT(b), p, r, s }; },
    light(i, x, y, z, k, c = 0xffbe4d, d = 40) { const p = pts[i]; p.position.set(x, y, z); p.intensity = k; p.color.setHex(c); p.distance = d; },
    shake(t, h, k = .5, len = .5) { const d = t - h; if (d < 0 || d > len) return; const e = k * (1 - d / len) ** 2; cam.position.x += sin(d * 91) * e; cam.position.y += cos(d * 77) * e; },
    // how wet the stones of the street are
    wet(k) { W.roadM.roughness = lerp(.82, .2, k); W.roadM.color.setHex(0xfff3df).lerp(c1.setHex(0x8f90a8), k * .75); },
    shape: t => LIP(t), fog(n, f) { scene.fog.near = n; scene.fog.far = f; }, fillAt(k) { fillK = k; },
  };
  const shots = story(api).sort((a, b) => a[0] - b[0]), starts = shots.map(s => s[0]);
  const hideAll = () => { W.people.forEach(q => { q.neck.scale.setScalar(q.n0 ??= q.neck.scale.x); q.reset(); q.root.visible = false; q.root.rotation.order = 'YXZ'; q.root.scale.setScalar(q.s0 ??= q.root.scale.x); }); W.extra.forEach(o => { o.visible = false; }); duck.reset(); duck.root.visible = false; duck.root.rotation.order = 'YXZ'; duck.root.scale.setScalar(.8); W.tears.forEach(o => { o.visible = false; o.position.y = .6; o.scale.setScalar(1); }); W.brows.forEach(o => { o.visible = false; }); W.clearPools(); blob.visible = false; W.drain = null;  [...W.things, ...W.cars].forEach(o => { o.scale.setScalar(1); o.rotation.set(0, 0, 0); o.lit?.(1); if (o.cap) { o.cap.position.set(0, 1.2, 0); o.cap.rotation.set(0, 0, 0); o.cap.visible = true; } }); W.heroReset(); W.mad(0); W.tag.scale.setScalar(.62); W.tag.position.set(-.375, .03, .44); W.tag.p.rotation.set(0, 0, 0); W.felt.b.scale.set(1, 1, 1); W.felt.b.rotation.set(0, 0, 0); for (const j of ['aL', 'aR', 'lL', 'lR']) W.felt[j].rotation.set(0, 0, 0); [...W.houses, W.home].forEach(h => { h.door.rotation.y = 0; h.door.visible = true; h.inn.visible = false; }); W.den.cal.visible = true; W.hall.d.position.z = 0; W.hall.k.rotation.z = 0; W.hall.d.rotation.y = 0; W.sol.sal.visible = false; W.sol.aR.visible = true; W.uni.N.rotation.set(0, 0, 0); api.wet(0); W.nico.pack.visible = W.boy.pack.visible = true; pts.forEach(p => { p.intensity = 0; });
    W.movers.forEach(({ o, p, r, s }) => { o.position.copy(p); o.rotation.copy(r); o.scale.copy(s); o.visible = true; }); W.school.children.forEach(c => { c.visible = true; }); W.town.visible = W.clouds.visible = W.sky.visible = W.bunting.visible = true; W.hands.forEach(h => { h.root.visible = true; }); W.wind.value = T0; LM.cut.value = -99; W.lamp.emissiveIntensity = 0; soft = 1; near = 1; dark = iris = irisB = 0; };
  const fx = $('fx-canvas').getContext('2d');
  const TINY = new Set('in this a the is it its my to and did was for of on at he she i one so then but just that with has been and when how had as by also our are an not her his do does us gave'.split(' '));
  const HERO = new Set('town lost toys walk home week thirty years guy toy train friends nico frog waffles grandma doll sixty mad teacher takes away school mayor never unicorn knocked night rained hard drums ten thousand marching rain walked house stopped mine tin soldier saluted me foot tiny tag made beach three swam hopped found door real want back know how showed hugged one every opened bear left kid lives far walking packed sandwiches you lose listen'.split(' '));
  const cap = $('caption-word');
  function caption(t) { let i = -1; for (let k = 0; k < words.length && words[k][0] <= t + .02; k++) i = k; if (i < 0) { cap.textContent = ''; return; } const [s, raw] = words[i], sg = segs.find(q => s >= q.s - .001 && s <= q.e + .001); if (sg && t > sg.e + (sg.id === 'loop' ? .1 : .3)) { cap.textContent = ''; return; }
    const k = raw.toLowerCase().replace(/[^a-z0-9']/g, '').replace(/'s$/, ''), last = !words[i + 1] || words[i + 1][0] > sg.e; const keep = /^(Nico|Waffles|Grandma|I)\b/.test(raw); let txt = keep ? raw : raw.toLowerCase();
    const loud = punch.some(q => Math.abs(q[0] - s) < .002); cap.textContent = loud ? raw.replace(/[.,]$/, '').toUpperCase() : txt.replace(/[.,!]$/, ''); const tier = loud ? 'hit' : HERO.has(k) || (last && !TINY.has(k)) ? 'hero' : TINY.has(k) ? 'tiny' : 'mid'; cap.className = 'tier-' + tier; const d = clamp01((t - s) / .1); cap.style.transform = `scale(${d < .6 ? lerp(tier === 'tiny' ? .95 : .72, 1.08, d / .6) : lerp(1.08, 1, (d - .6) / .4)}) rotate(${loud ? (4 * Math.cos((t - s) * 40) * Math.exp(-(t - s) * 7)).toFixed(2) : 0}deg)`; }

  const hit = t => { let k = 0, big = 0, q = null; for (const [t0, h, , wd] of punch) { const d = t - t0 + .03; if (d < 0 || d > .62) continue; const e = Math.min(1, d / .07) * (1 - ss(.3, .62, d)) * Math.min(1, h / 5); if (e > k) { k = e; q = t0; big = h >= 5 ? 1 : 0; } } return { k, big, t0: q }; };

  const footM = new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, color: 0x0a0820, map: (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), q = g.createRadialGradient(64, 64, 8, 64, 64, 64); q.addColorStop(0, 'rgba(255,255,255,.62)'); q.addColorStop(.5, 'rgba(255,255,255,.3)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })() }), spots = Array.from({ length: 20 }, () => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), footM); m.rotation.x = -PI / 2; scene.add(m); return m; });
  // the shadow of something that is on its way down
  const blob = W.blob = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), footM.clone()); blob.rotation.x = -PI / 2; scene.add(blob); W.shadeAt = (x, z, r, k, y = .07) => { blob.visible = k > .01; blob.position.set(x, y, z); blob.scale.set(r * 2, r * 2, 1); blob.material.opacity = k; };

  const feet = () => { let n = 0; for (const q of W.people) { const o = q.root; if (n > 19 || !o.visible || Math.abs(o.position.y) > .06 || Math.abs(o.rotation.x) > .2) continue; const m = spots[n++], s = o.scale.x, up = Math.max(0, q.body.position.y); m.visible = up < 1.2; m.position.set(o.position.x, .06, o.position.z); m.scale.set(s * 3.1, s * 2.5, 1).multiplyScalar(1 - up * .4); } for (; n < 20; n++) spots[n].visible = false; };
  const lens = { finish() {} };   // the path tracer puts its own function here and reads distance and softness from it
  const draw = t => { feet(); const lip = LIP(t), sp = SPOKEN(t); W.people.forEach((q, i) => { if (q.root.visible) q.live(t, i, sp, lip); }); const far = Math.abs(cam.position.x) > 150; W.sky.position.set(far ? cam.position.x : 0, 0, far ? cam.position.z : 0); W.stars.position.copy(W.sky.position); fill(); renderer.render(scene, cam); };
  function renderAt(t) {
    t = Math.max(0, Math.min(DUR - 1e-4, t)); let i = 0; while (i + 1 < shots.length && shots[i + 1][0] <= t) i++; const s0 = shots[i][0], s1 = shots[i + 1]?.[0] ?? DUR; T0 = t; speed = flash = 0; hideAll(); shots[i][1](t, (t - s0) / (s1 - s0), s1 - s0);
    const H = hit(t);
    if (H.k > 0) { cam.fov *= 1 - .16 * H.k; const q = t - H.t0; cam.rotateZ((H.big ? .06 : .035) * H.k * cos(q * 34)); cam.updateProjectionMatrix(); speed = Math.max(speed, (H.big ? .9 : .45) * H.k); if (H.big) flash = Math.max(flash, .7 * (1 - clamp01((q + .03) / .13))); }
    W.marchGo(cam); W.rainGo(cam); draw(t); lens.finish(cam, aim, near && aim > 26 ? 0 : soft); $('white-flash').style.opacity = flash; $('shade').style.opacity = dark; $('iris').style.opacity = iris > 0 ? 1 : 0; if (iris > 0) $('iris').style.background = `radial-gradient(ellipse ${lerp(1500, 330, iris).toFixed(0)}px ${lerp(2100, 420, iris).toFixed(0)}px at 50% 42%, rgba(12,10,22,0) ${(30 - 12 * iris).toFixed(1)}%, rgba(12,10,22,${(.97 * Math.min(1, iris * 1.6)).toFixed(3)}) 100%)`; drawSpeedLines(fx, Math.min(1, speed), t); caption(t);
  }
  return { lens, scene, cam, renderAt, dur: DUR, starts, renderer, W };
}

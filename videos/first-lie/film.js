// "Your First Lie Comes True" - every pose, camera and overlay is a pure function of t.
import * as THREE from './assets/vendor/three.module.js';
import { buildWorld, clamp01, lerp, ss, outBack, outCubic, inCubic, rng } from './world.js';
import { addProps } from './props.js';
import { bakedLight, LM, WET } from './light.js';
import DATA from './words.js';
import { studio } from './solid.js';
import { camera3D } from './post.js';
import { drawSpeedLines } from './world-3d.js';
import { lips } from './rig.js';
import { story } from './shots.js';
const { segs, words, duration, punch } = DATA, S = Object.fromEntries(segs.map(s => [s.id, s]));
const SPOKEN = t => segs.some(s => t > s.s && t < s.e) && words.some(q => t >= q[0] && t < q[0] + .26);
export const DUR = duration;
const w = (id, word, k = 0) => { const q = S[id], h = words.filter(x => x[0] >= q.s - .002 && x[0] <= q.e && x[1].replace(/[^A-Za-z0-9'-]/g, '').toLowerCase() === word)[k]; if (!h) throw new Error('no word ' + id + '/' + word + ': ' + words.filter(x => x[0] >= q.s - .002 && x[0] <= q.e).map(x => x[1])); return h[0]; };
const at = id => S[id].s - .06, $ = id => document.getElementById(id), sin = Math.sin, cos = Math.cos, PI = Math.PI;
const LOW = [-.24, .42, -.87];   // the low sun the light maps were baked with (tools/bake.py)
const MOODS = {
  eve:    { a: 0x3d6fd6, b: 0xffb873, fog: 0xffc08a, n: 46, f: 230, hs: 0xcfe0ff, hg: 0xc99a80, hi: 1.55, kc: 0xffc07a, ki: 4.0, d: LOW, stars: 0, lamp: .35, exp: 1.08, env: 'D', ei: 1.15, kb: 1.5, kl: .1, fl: 1.35, fc: 0xffd9bd },
  lantern:{ a: 0x0b1450, b: 0x4a4fae, fog: 0x3a3f92, n: 44, f: 210, hs: 0x8ea4ff, hg: 0x5a3f58, hi: .95, kc: 0xb4c4ff, ki: .9, d: [-.4, .9, .5], stars: 1, lamp: 1.7, exp: 1.12, env: 'N', ei: 1.5, kb: 0, kl: 1.5, fl: 1.2, fc: 0xffc38a },
  morn:   { a: 0x1f6fe0, b: 0xc9e8ff, fog: 0xcbe6fa, n: 60, f: 270, hs: 0xdcebff, hg: 0xc4ab8c, hi: 1.7, kc: 0xffe0a8, ki: 4.1, d: LOW, stars: 0, lamp: 0, exp: 1.08, env: 'D', ei: 1.2, kb: 1.5, kl: 0, fl: 1.35, fc: 0xfff0dc },
  foggy:  { a: 0x070c2e, b: 0x3a4a94, fog: 0x2f3d80, n: 14, f: 105, hs: 0x8a9ff0, hg: 0x3f3658, hi: .8, kc: 0xa9bcff, ki: .85, d: [-.4, .9, .5], stars: .55, lamp: 1.8, exp: 1.12, env: 'N', ei: 1.3, kb: 0, kl: 1.5, fl: 1.0, fc: 0xb9c6ff },
  storm:  { a: 0x060820, b: 0x343c80, fog: 0x2a3170, n: 30, f: 170, hs: 0x8c9cf0, hg: 0x4a3a5e, hi: .85, kc: 0xb8c6ff, ki: 1.3, d: [.55, .8, .5], stars: .3, lamp: 1.7, exp: 1.12, env: 'N', ei: 1.3, kb: 0, kl: 1.3, fl: 1.15, fc: 0xffd0a0 },
  bolt:   { a: 0x6f7de8, b: 0xd8deff, fog: 0xb9c4ff, n: 40, f: 240, hs: 0xe4e9ff, hg: 0x8a86b8, hi: 2.1, kc: 0xffffff, ki: 4.4, d: [.55, .8, .5], stars: 0, lamp: 1.5, exp: 1.2, env: 'N', ei: 1.8, kb: .3, kl: 1.2, fl: 2.0, fc: 0xffffff },
  gulp:   { a: 0x000004, b: 0x06030a, fog: 0x050208, n: 8, f: 60, hs: 0x3a2038, hg: 0x1a0810, hi: .16, kc: 0x445088, ki: .12, d: [.5, .8, .4], stars: 0, lamp: 0, exp: 1.1, env: 'N', ei: .1, kb: 0, kl: 0, fl: .1, fc: 0x7080c0 },
  dawnlit:{ a: 0x2747a8, b: 0xffc2a0, fog: 0xf3b9a6, n: 50, f: 250, hs: 0xe4dcff, hg: 0xa8806a, hi: 1.5, kc: 0xffd08a, ki: 3.9, d: LOW, stars: .15, lamp: .5, exp: 1.1, env: 'D', ei: 1.1, kb: 1.4, kl: .25, fl: 1.35, fc: 0xffdcc0 },
  klass:  { a: 0x2f7fe6, b: 0xcfeaff, fog: 0xcfeaff, n: 60, f: 220, hs: 0xfff4e2, hg: 0xb98a62, hi: 1.9, kc: 0xfff2d6, ki: 3.3, d: [.85, .8, .45], stars: 0, lamp: 0, exp: 1.08, fl: .75, fc: 0xcfe2ff },
  bureau: { a: 0x2f7fe6, b: 0xcfeaff, fog: 0x3a2a2a, n: 60, f: 220, hs: 0xffe6c4, hg: 0x7a4a38, hi: 2.0, kc: 0xffe2b0, ki: 3.6, d: [.9, .75, -.35], stars: 0, lamp: 0, exp: 1.14, fl: 1.4, fc: 0xffc890 },
  works:  { a: 0x0b1450, b: 0x3a4a94, fog: 0x1a1c40, n: 14, f: 70, hs: 0xa9b6ff, hg: 0x6a4030, hi: .95, kc: 0xffcf8a, ki: 2.6, d: [.4, .9, -.6], stars: 0, lamp: 1.5, exp: 1.12, fl: 1.0, fc: 0x8fa8ff },
  den:    { a: 0x05071a, b: 0x0c1236, fog: 0x0a0f2c, n: 20, f: 80, hs: 0x5668b8, hg: 0x1a1c3a, hi: .5, kc: 0x9db4ff, ki: .7, d: [.5, .7, .2], stars: 0, lamp: 0, exp: 1.12, fl: .35, fc: 0x9fb4ff },
};

export async function initFilm() {
  await document.fonts.load('700 60px Fredoka', 'BANK 300 -');
  const renderer = new THREE.WebGLRenderer({ canvas: $('gl-canvas'), antialias: false, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.toneMapping = THREE.NeutralToneMapping;
  const scene = new THREE.Scene(); scene.environment = studio(renderer); scene.fog = new THREE.Fog(0xffffff, 60, 260);
  const cam = new THREE.PerspectiveCamera(45, 1080 / 1920, .1, 900);
  const hemi = new THREE.HemisphereLight(), key = new THREE.DirectionalLight(), rim = new THREE.DirectionalLight(0x9cc4ff, 1.1), pts = [0, 1].map(() => new THREE.PointLight(0xffbe4d, 0, 60, 1.4)); scene.add(hemi, key, key.target, rim, rim.target, ...pts);
  key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -.0006; key.shadow.normalBias = .05; key.shadow.radius = 2.4;
  const W = buildWorld(scene, (a, s) => addProps(a, s)); const [ENVD, ENVN] = await bakedLight(W, renderer), ENVS = scene.environment, { nico, gran, duck } = W;
  const c1 = new THREE.Color(), c2 = new THREE.Color();
  const mood = (A, B = A, k = 0) => { const a = MOODS[A], b = MOODS[B], C = (o, q) => o.setHex(a[q]).lerp(c2.setHex(b[q]), k), N = q => lerp(a[q], b[q], k);
    C(W.sky.material.uniforms.a.value, 'a'); C(W.sky.material.uniforms.b.value, 'b'); C(scene.fog.color, 'fog'); scene.fog.near = N('n'); scene.fog.far = N('f'); C(hemi.color, 'hs'); C(hemi.groundColor, 'hg'); hemi.intensity = N('hi') * .56; scene.environmentIntensity = N('hi') * .22; C(key.color, 'kc'); key.intensity = N('ki') * 1.06;
    dir.set(...a.d).lerp(new THREE.Vector3(...b.d), k).normalize(); W.stars.material.opacity = N('stars'); W.stars.visible = N('stars') > .02; W.blade.emissiveIntensity = .5 * (1 - .92 * Math.min(1, N('lamp') * 1.2)); W.lamp.emissiveIntensity = N('lamp'); W.glass.emissiveIntensity = N('lamp') * .8; W.cloudMat.color.setHex(0xffffff).lerp(c1.copy(scene.fog.color), clamp01(N('stars') + .25)); W.cloudMat.emissiveIntensity = .28 * (1 - N('stars')); renderer.toneMappingExposure = N('exp'); sunny = 0; WET.kR.value = lerp(WETK[A] || 0, WETK[B] || 0, k);
    const O = (q, v) => lerp(a[q] ?? v, b[q] ?? v, k), ev = (k > .5 ? b : a).env; scene.environment = ev === 'D' ? ENVD : ev === 'N' ? ENVN : ENVS; if (ev) scene.environmentIntensity = O('ei', 1); fillK = O('fl', -1); if (fillK >= 0) fillC.setHex(a.fc ?? 0xffffff).lerp(c2.setHex(b.fc ?? 0xffffff), k); LM.kB.value = O('kb', .4) * key.intensity / PI; LM.cB.value.copy(key.color); LM.kL.value = O('kl', 0); };
  let fillK = -1; const fillC = new THREE.Color();
  const dir = new THREE.Vector3(); let aim = 10, sunny = 0; const WETK = { foggy: 1, storm: .85, bolt: .85, lantern: .8 };
  const focus = (x, y, z, r) => { key.target.position.set(x, y, z); key.position.set(x + dir.x * 120, y + dir.y * 120, z + dir.z * 120); const s = key.shadow.camera; s.left = s.bottom = -r; s.right = s.top = r; s.near = 10; s.far = 260; s.updateProjectionMatrix(); rim.target.position.set(x, y, z); rim.position.set(x - dir.x * 90 - 20, y + 50, z - 80); rim.color.copy(hemi.color).lerp(c2.setHex(0x8fc0ff), .5); rim.intensity = key.intensity * .85; if (fillK >= 0) { rim.position.set(x - 16, y + 26, z + 60); rim.color.copy(fillC); rim.intensity = fillK; } };

  let T0 = 0, speed = 0, flash = 0, dark = 0, soft = 1, blurry = 1, screen = null, full = null, gold = false; const boxes = new Map(), nobub = new Set(), overs = new Map();
  const LIP = lips(words, segs);
  const api = { W, S, words, DUR, w, at, cam, mood, focus, LM, THREE,
    look(px, py, pz, lx, ly, lz, fov = 45, roll = 0) { const d = Math.hypot(px - lx, py - ly, pz - lz), b = .012 * d; cam.fov = fov; cam.position.set(px + sin(T0 * 1.1) * b, py + sin(T0 * 1.7 + 1) * b * .7, pz); cam.up.set(0, 1, 0); cam.lookAt(lx, ly, lz); aim = d; if (roll) cam.rotateZ(roll); cam.updateProjectionMatrix(); },
    orb(x, y, z, r, a, h, fov = 45, roll = 0) { api.look(x + sin(a) * r, y + h, z + cos(a) * r, x, y, z, fov, roll); },
    aim(d) { aim = d; }, soft(k) { soft = k; }, speed(k) { speed = Math.max(speed, k); }, flash(k) { flash = Math.max(flash, k); }, dark(k) { dark = Math.max(dark, k); }, screen(fn, k = 0) { screen = fn; full = k; },
    light(i, x, y, z, k, c = 0xffbe4d, d = 40) { const p = pts[i]; p.position.set(x, y, z); p.intensity = k; p.color.setHex(c); p.distance = d; },
    shake(t, h, k = .5, len = .5) { const d = t - h; if (d < 0 || d > len) return; const e = k * (1 - d / len) ** 2; cam.position.x += sin(d * 91) * e; cam.position.y += cos(d * 77) * e; },
    bub(q, s, k = 1, peel = 0) { overs.set(q, [s, k, peel]); }, nobub(...q) { q.forEach(o => nobub.add(o)); },
    shape: t => LIP(t),
  };
  const shots = story(api).sort((a, b) => a[0] - b[0]), starts = shots.map(s => s[0]);
  const hideAll = () => { W.people.forEach(q => { q.reset(); q.root.visible = false; q.root.rotation.order = 'YXZ'; q.root.scale.setScalar(q.s0 ??= q.root.scale.x); }); W.extra.forEach(o => { o.visible = false; }); duck.reset(); duck.root.visible = false; W.teacher.peek(0); boxes.clear(); nobub.clear(); overs.clear(); pts.forEach(p => { p.intensity = 0; }); W.town.visible = W.clouds.visible = W.sky.visible = W.pool.visible = W.bell.visible = W.bunting.visible = true; W.hands.forEach(h => { h.root.visible = true; }); W.wind.value = T0; LM.cut.value = -99; W.monster.hide(false); W.bubGold.emissiveIntensity = .42; soft = 1; screen = null; full = 0; dark = 0; };
  const HW = new THREE.Vector3(), CW = new THREE.Vector3();
  // the bubble over every head: gold until the first lie is spent
  const spent = { lady: w('first', 'first'), guy: w('fire', 'fire'), gran: w('gran', 'twenty-nine') + .4, teacher: at('eyes'), mayor: w('nothere', 'here'), kid0: at('dog'), girl: w('behind', 'behind') }; const nm = q => q === W.lady ? 'lady' : q === W.guy ? 'guy' : q === gran ? 'gran' : q === W.teacher ? 'teacher' : q === W.mayor ? 'mayor' : q === W.kids[0] ? 'kid0' : q === W.girl ? 'girl' : '';
  const bubbles = t => { let i = 1; const back = t >= at('used2') && t < at('mouth'); W.people.forEach(q => { if (!q.root.visible || nobub.has(q)) return; q.root.updateMatrixWorld(true); q.neck.localToWorld(HW.set(0, q === W.mayor ? 2.9 : q === W.baker ? 2.7 : q === gran ? 2.45 : 2.1, 0)); const o = overs.get(q), s = q.root.scale.x / .575; let st = o?.[0], k = o?.[1] ?? 1; if (!st) { const e = spent[nm(q)]; st = q === nico ? 'tape' : back ? 'gold' : t > at('was') + .2 && q !== W.bro ? 'grey' : e !== undefined && t >= e ? 'grey' : 'gold'; } const B = q === nico && st === 'tape' ? W.bubs[0] : W.bubs[i++]; B.set(st, HW, k * .62 * s ** .6, t + i * .4, o?.[2] || 0); boxes.set(q, B); });
    if (duck.root.visible && !nobub.has(duck) && t < w('bigfrog', 'big') && !back) { duck.root.updateMatrixWorld(true); duck.b.localToWorld(HW.set(.13, 1.2, -.2)); W.bubs[25].set('gold', HW, .21 * duck.root.scale.x, t); }
    cam.updateMatrixWorld(); for (const b of W.bubs) if (b.g.visible && !b.g.userData.fix) { CW.copy(cam.position).sub(b.g.position); b.g.rotation.set(-Math.atan2(CW.y, Math.hypot(CW.x, CW.z)) * .7, Math.atan2(CW.x, CW.z), 0, 'YXZ'); } };
  const fx = $('fx-canvas').getContext('2d');
  const TINY = new Set('in this a the is it its my to and did was for of on at he she i one so then but just that with has been and when now how who all had as by also our are an not her his'.split(' '));
  const HERO = new Set('town lies true first guy fire six nico frog waffles grandma twenty-nine backflips teacher eyes head mayor work here looking dog homework school mine big night girl scare brother monster behind ate bakery bank bus pay everybody nothing used climbed clock tower lied friends best ribbit mouth closed very somebody talk bigger gulp fit shoulder sit you video news never'.split(' '));
  const cap = $('caption-word');
  function caption(t) { let i = -1; for (let k = 0; k < words.length && words[k][0] <= t + .02; k++) i = k; if (i < 0) { cap.textContent = ''; return; } const [s, raw] = words[i], sg = segs.find(q => s >= q.s - .001 && s <= q.e + .001); if (sg && t > sg.e + (sg.id === 'loop' ? .1 : .3)) { cap.textContent = ''; return; }
    const k = raw.toLowerCase().replace(/[^a-z0-9']/g, '').replace(/'s$/, ''), last = !words[i + 1] || words[i + 1][0] > sg.e; const keep = /^(Nico|Waffles|Grandma|I)\b/.test(raw); let txt = keep ? raw : raw.toLowerCase();
    const loud = punch.some(q => Math.abs(q[0] - s) < .002); cap.textContent = loud ? raw.replace(/[.,]$/, '').toUpperCase() : txt.replace(/[.,!]$/, ''); const tier = loud ? 'hit' : HERO.has(k) || (last && !TINY.has(k)) ? 'hero' : TINY.has(k) ? 'tiny' : 'mid'; cap.className = 'tier-' + tier; const d = clamp01((t - s) / .1); cap.style.transform = `scale(${d < .6 ? lerp(tier === 'tiny' ? .95 : .72, 1.08, d / .6) : lerp(1.08, 1, (d - .6) / .4)}) rotate(${loud ? (4 * Math.cos((t - s) * 40) * Math.exp(-(t - s) * 7)).toFixed(2) : 0}deg)`; }

  const hit = t => { let k = 0, big = 0, q = null; for (const [t0, h, , wd] of punch) { const d = t - t0 + .03; if (d < 0 || d > .62) continue; const e = Math.min(1, d / .07) * (1 - ss(.3, .62, d)) * Math.min(1, h / 5); if (e > k) { k = e; q = t0; big = h >= 5 ? 1 : 0; } } return { k, big, t0: q }; };

  const footM = new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, color: 0x0a0820, map: (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), q = g.createRadialGradient(64, 64, 8, 64, 64, 64); q.addColorStop(0, 'rgba(255,255,255,.62)'); q.addColorStop(.5, 'rgba(255,255,255,.3)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 128, 128); return new THREE.CanvasTexture(c); })() }), spots = Array.from({ length: 20 }, () => { const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), footM); m.rotation.x = -PI / 2; scene.add(m); return m; });

  const feet = () => { let n = 0; for (const q of W.people) { const o = q.root; if (n > 19 || !o.visible || Math.abs(o.position.y) > .06 || Math.abs(o.rotation.x) > .2) continue; const m = spots[n++], s = o.scale.x, up = Math.max(0, q.body.position.y); m.visible = up < 1.2; m.position.set(o.position.x, .06, o.position.z); m.scale.set(s * 3.1, s * 2.5, 1).multiplyScalar(1 - up * .4); } for (; n < 20; n++) spots[n].visible = false; };
  const lens = camera3D(renderer), mir = lens.mirror(cam, WET);
  const draw = (t = T0) => { bubbles(t); feet(); W.syncLit(); const lip = LIP(T0), sp = SPOKEN(T0); W.people.forEach((q, i) => { if (q.root.visible) q.live(T0, i, sp, lip); }); const far = Math.abs(cam.position.x) > 150; W.sky.position.set(far ? cam.position.x : 0, 0, far ? cam.position.z : 0); W.stars.position.copy(W.sky.position); const wet = WET.kR.value > .01 && W.town.visible; if (wet) mir(scene); renderer.shadowMap.autoUpdate = !wet; renderer.setRenderTarget(lens.main); renderer.render(scene, cam); renderer.shadowMap.autoUpdate = true; };
  const shot = t => { let i = 0; while (i + 1 < shots.length && shots[i + 1][0] <= t) i++; const s0 = shots[i][0], s1 = shots[i + 1]?.[0] ?? DUR; T0 = t; speed = flash = 0; hideAll(); shots[i][1](t, (t - s0) / (s1 - s0), s1 - s0); };
  const copy = new THREE.FramebufferTexture(1080, 1920); copy.minFilter = copy.magFilter = THREE.LinearFilter; W.screenM.map = copy; W.screenM.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\ndiffuseColor.rgb = pow(diffuseColor.rgb, vec3(2.2)) * 1.25;'); };
  const finish = () => { renderer.setRenderTarget(null); renderer.setViewport(0, 0, 1080, 1920); lens.finish(cam, aim, aim > 26 ? 0 : soft, sunny); };
  function renderAt(t) {
    t = Math.max(0, Math.min(DUR - 1e-4, t)); shot(t);
    // the phone in the last scene plays this very film, from its first frame
    if (screen !== null) { const s = screen, f = full; shot(s); draw(s); finish(); if (f < 1) { renderer.copyFramebufferToTexture(copy); shot(t); } else { drawFx(t); $('gold-frame').style.opacity = 0; $('gl-canvas').style.transform = 'none'; $('white-flash').style.opacity = 0; $('score-pill').style.opacity = 0; $('triple').style.opacity = 0; $('shade').style.opacity = 0; caption(t); return; } }
    const H = hit(t);
    if (H.k > 0) { cam.fov *= 1 - .16 * H.k; const q = t - H.t0; cam.rotateZ((H.big ? .06 : .035) * H.k * cos(q * 34)); cam.updateProjectionMatrix(); speed = Math.max(speed, (H.big ? .9 : .45) * H.k); if (H.big) flash = Math.max(flash, .7 * (1 - clamp01((q + .03) / .13))); }
    draw(); finish();
    gold = t >= at('used2') && t < at('mouth'); $('gold-frame').style.opacity = gold ? 1 : 0; $('gl-canvas').style.transform = gold ? 'scale(.91)' : 'none'; for (const g of [at('used2'), at('mouth')]) if (t >= g) flash = Math.max(flash, .9 * (1 - clamp01((t - g) / .16)));
    $('triple').style.opacity = 0; $('score-pill').style.opacity = 0; $('white-flash').style.opacity = flash; $('shade').style.opacity = dark; drawFx(t); caption(t);
  }
  function drawFx(t) { drawSpeedLines(fx, Math.min(1, speed), t); }
  return { lens, scene, cam, renderAt, dur: DUR, starts, renderer, W };
}

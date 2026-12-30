// "What If the Moon Got Too Close?" - every pose, camera and overlay is a pure function of t.
import * as THREE from './assets/vendor/three.module.js';
import { buildWorld, grp, clamp01, lerp, ss } from './world.js';
import { addProps } from './props.js';
import { addRooms } from './rooms.js';
import { addDoors } from './doors.js';
import { addCity } from './city.js';
import { addFactory } from './factory.js';
import { addAll } from './all.js';
import { addNum } from './num.js';
import { addWord } from './word.js';
import { addWoods } from './woods.js';
import { LM, WET } from './light.js';
import DATA from './words.js';
import { studio } from './solid.js';
import { drawSpeedLines } from './world-3d.js';
import { lips } from './rig.js';
import { story } from './shots.js';
import { addKnox } from './knox.js';
import { addSea } from './sea.js';
import { addMore } from './more.js';
import { addDance } from './dance.js';
const { segs, words, duration, punch } = DATA, S = Object.fromEntries(segs.map(s => [s.id, s]));
const SPOKEN = t => segs.some(s => t > s.s && t < s.e) && words.some(q => t >= q[0] && t < q[0] + .26);
export const DUR = duration;
const w = (id, word, k = 0) => { const q = S[id], h = words.filter(x => x[0] >= q.s - .002 && x[0] <= q.e && x[1].replace(/[^A-Za-z0-9'-]/g, '').toLowerCase() === word)[k]; if (!h) throw new Error('no word ' + id + '/' + word + ': ' + words.filter(x => x[0] >= q.s - .002 && x[0] <= q.e).map(x => x[1])); return h[0]; };
const at = id => S[id].s - .06, $ = id => document.getElementById(id), sin = Math.sin, cos = Math.cos, PI = Math.PI;
// a, b sky; hs, hg, hi light from all around; kc, ki, d sun; fc, fl soft light from the camera's side
const MOODS = {
  clear:  { a: 0x1f78e0, b: 0xcfeaff, fog: 0xdcefff, n: 60, f: 300, hs: 0xe4f0ff, hg: 0xc8c4b8, hi: 1.55, kc: 0xfffaf0, ki: 3.5, d: [-.45, .8, .5], stars: 0, lamp: 0, exp: 1.0, fl: .7, fc: 0xffffff },
  indoor: { a: 0x1f78e0, b: 0xcfeaff, fog: 0xffffff, n: 60, f: 300, hs: 0xffffff, hg: 0xd8d0c8, hi: 1.7, kc: 0xffffff, ki: 1.6, d: [.35, .85, .5], stars: 0, lamp: 0, exp: 1.12, fl: .8, fc: 0xffffff },
  hush:   { a: 0x3a6fd0, b: 0xe6f0ff, fog: 0xdce8ff, n: 50, f: 260, hs: 0xe4ecff, hg: 0xc8d4ee, hi: 1.4, kc: 0xfff0e0, ki: 2.6, d: [-.5, .6, .55], stars: 0, lamp: 0, exp: 1.0, fl: .8, fc: 0xffffff },
  desert: { a: 0x2f86e8, b: 0xffe2b0, fog: 0xffdcae, n: 80, f: 360, hs: 0xfff4e4, hg: 0xe8b080, hi: 1.45, kc: 0xfff0d0, ki: 3.5, d: [-.45, .75, .55], stars: 0, lamp: 0, exp: .98, fl: .75, fc: 0xffffff },
  eve:    { a: 0x2a1f7a, b: 0xff9a6a, fog: 0xff9e7a, n: 60, f: 320, hs: 0xffdcd0, hg: 0xb89098, hi: 1.35, kc: 0xffc898, ki: 3.0, d: [-.5, .5, .6], stars: .5, lamp: .3, exp: 1.05, fl: .9, fc: 0xffe4d4 },
  neon:   { a: 0x10082e, b: 0x7a2a8a, fog: 0x5a2478, n: 30, f: 150, hs: 0xc8a8ff, hg: 0x6a4a90, hi: 1.25, kc: 0xffb0e0, ki: 2.0, d: [-.4, .7, .6], stars: .8, lamp: .8, exp: 1.12, fl: 1.0, fc: 0xe0c0ff },
  show:   { a: 0x120818, b: 0x2a1020, fog: 0x2a1020, n: 60, f: 260, hs: 0xffe0d0, hg: 0x8a5050, hi: .95, kc: 0xfff0d8, ki: 3.6, d: [.1, .85, .75], stars: 0, lamp: 0, exp: 1.0, fl: .8, fc: 0xffe8d8 },
  medi:   { a: 0x4a90d8, b: 0xffe4b4, fog: 0xffdcaa, n: 60, f: 260, hs: 0xfff0d8, hg: 0xd0a070, hi: 1.4, kc: 0xffe0a8, ki: 3.3, d: [-.5, .65, .6], stars: 0, lamp: 0, exp: .98, fl: .8, fc: 0xfff0dc },
  candy:  { a: 0x5a22e8, b: 0xa56cff, fog: 0x9a62ff, n: 60, f: 260, hs: 0xffffff, hg: 0xd8c8ff, hi: 1.5, kc: 0xffffff, ki: 2.7, d: [-.4, .85, .5], stars: 0, lamp: 0, exp: 1.02, fl: .8, fc: 0xffffff },
  space:  { a: 0x0a1040, b: 0x2a2f7a, fog: 0x1a2060, n: 200, f: 900, hs: 0xdce4ff, hg: 0x8088c0, hi: 1.35, kc: 0xfffaf0, ki: 3.4, d: [-.6, .55, .6], stars: 1, lamp: 0, exp: 1.05, fl: .8, fc: 0xffffff },
  studio: { a: 0x4a1fd0, b: 0x9b6bff, fog: 0x8f60f4, n: 40, f: 160, hs: 0xf4f0ff, hg: 0xa890e0, hi: 1.7, kc: 0xfff2dc, ki: 3.2, d: [-.5, .75, .6], stars: 0, lamp: 0, exp: 1.0, fl: .9, fc: 0xfff4e8 },
  day:    { a: 0x1c6be0, b: 0xc4e6ff, fog: 0xcbe6fa, n: 60, f: 280, hs: 0xdcebff, hg: 0xc4ab8c, hi: 1.4, kc: 0xffefd0, ki: 3.3, d: [-.42, .84, .42], stars: 0, lamp: 0, exp: .95, fl: .75, fc: 0xfff4e4 },
  gold:   { a: 0xf4bc6c, b: 0xfff0c4, fog: 0xffe9b8, n: 34, f: 170, hs: 0xffeccc, hg: 0xd8b070, hi: 1.35, kc: 0xffcf78, ki: 3.5, d: [-.5, .55, .45], stars: 0, lamp: 0, exp: 1.0, fl: .95, fc: 0xffe2b4 },
  storm:  { a: 0x1c2f66, b: 0x7f9ccc, fog: 0x7f98c4, n: 34, f: 170, hs: 0xd4e2fa, hg: 0x8fa4cc, hi: 1.35, kc: 0xe4eeff, ki: 1.3, d: [-.4, .7, .5], stars: 0, lamp: .6, exp: 1.0, fl: .9, fc: 0xfff0dc },
  night:  { a: 0x0c1440, b: 0x3f5a9c, fog: 0x34508c, n: 22, f: 120, hs: 0x9cb4f4, hg: 0x54648c, hi: 1.12, kc: 0xc4d6ff, ki: 1.9, d: [.45, .62, .5], stars: .9, lamp: .85, exp: 1.25, fl: .75, fc: 0xffdcb4 },
  blizz:  { a: 0x0e1a48, b: 0x5570a8, fog: 0x4a649c, n: 7, f: 52, hs: 0xa8bcf0, hg: 0x5a6c98, hi: 1.2, kc: 0xc8d8ff, ki: 1.6, d: [.35, .7, .5], stars: 0, lamp: .85, exp: 1.25, fl: .8, fc: 0xffe0bc },
  mid:    { a: 0x0a1040, b: 0x4a4aa8, fog: 0x3c4494, n: 26, f: 150, hs: 0xa8b4f8, hg: 0x5c5888, hi: 1.12, kc: 0xc8d4ff, ki: 1.9, d: [.45, .62, .5], stars: 1, lamp: .85, exp: 1.25, fl: .7, fc: 0xffd8a8 },
  blossom:{ a: 0x1a1458, b: 0xa868b8, fog: 0x8a5aa8, n: 26, f: 150, hs: 0xd0b4f8, hg: 0x7a5c88, hi: 1.12, kc: 0xffd4f0, ki: 1.9, d: [.45, .62, .5], stars: 1, lamp: .85, exp: 1.25, fl: .7, fc: 0xffd8c8 },
  sea:    { a: 0x0b1452, b: 0x7a6cc8, fog: 0x6a68c0, n: 50, f: 240, hs: 0xb8c0ff, hg: 0x6a6ab0, hi: 1.15, kc: 0xfff0c8, ki: 2.6, d: [.4, .42, -.62], stars: 1, lamp: .85, exp: 1.2, fl: .75, fc: 0xffd0a0 },
  inside: { a: 0x0e1650, b: 0x3a4aa8, fog: 0x4a3a58, n: 14, f: 60, hs: 0xffe4c4, hg: 0x9a7a70, hi: 1.45, kc: 0xffe0b0, ki: .5, d: [.2, .9, .4], stars: 1, lamp: .85, exp: 1.45, fl: .55, fc: 0xffe0b0 },
  cab:    { a: 0x0b1452, b: 0x6a62c0, fog: 0x4a4a98, n: 20, f: 140, hs: 0xa8b0f0, hg: 0x8a5a50, hi: 1.05, kc: 0xc8d0ff, ki: 1.3, d: [.55, .7, .5], stars: 1, lamp: .85, exp: 1.25, fl: .6, fc: 0xffd0a0 },
  room:   { a: 0x14184a, b: 0x5a62b0, fog: 0x44488c, n: 34, f: 190, hs: 0xa8b0ee, hg: 0x5a4a52, hi: 1.0, kc: 0xcdd8ff, ki: 1.7, d: [-.3, .62, -.72], stars: 0, lamp: .6, exp: 1.18, fl: .75, fc: 0xffd8b0 },
  dream:  { a: 0x0b1048, b: 0x5a58c8, fog: 0x4a4ab4, n: 34, f: 190, hs: 0xaab4ff, hg: 0x5a5494, hi: 1.12, kc: 0xd4dcff, ki: 2.1, d: [.5, .62, .42], stars: 1, lamp: .85, exp: 1.25, fl: .7, fc: 0xffdcb0 },
  boy:    { a: 0x0e1650, b: 0x3a4aa8, fog: 0x4a4a78, n: 30, f: 160, hs: 0xd0d4ff, hg: 0x8a7a88, hi: 1.45, kc: 0xc8d4ff, ki: 4.2, d: [.03, .55, -.75], stars: 1, lamp: .85, exp: 1.3, fl: .5, fc: 0xffd8a8 },
  void:   { a: 0x030410, b: 0x070920, fog: 0x050618, n: 20, f: 90, hs: 0x8088c0, hg: 0x202040, hi: .5, kc: 0xfff0d0, ki: 1.5, d: [.15, .95, .3], stars: 0, lamp: .3, exp: 1.2, fl: .35, fc: 0xa0b0ff },
  sunup:  { a: 0x3f74d8, b: 0xffc79a, fog: 0xffc8a4, n: 60, f: 300, hs: 0xffe4d0, hg: 0x8a80b0, hi: 1.25, kc: 0xffc070, ki: 3.2, d: [-.55, .32, .55], stars: .1, lamp: .4, exp: 1.0, fl: .8, fc: 0xffe0c0 },
  dawn:   { a: 0x2a58b8, b: 0xffc890, fog: 0xf0b898, n: 34, f: 190, hs: 0xffe4d0, hg: 0xb09098, hi: 1.25, kc: 0xffc070, ki: 3.0, d: [-.6, .38, .5], stars: .15, lamp: .4, exp: 1.02, fl: .8, fc: 0xffe0c0 },
  warm:   { a: 0x3f8ce4, b: 0xffe4b8, fog: 0xffe4c0, n: 34, f: 190, hs: 0xfff0dc, hg: 0xd0c0c0, hi: 1.35, kc: 0xffd890, ki: 3.2, d: [-.5, .5, .55], stars: 0, lamp: 0, exp: .96, fl: .85, fc: 0xffe8c8 },
  kitchen:{ a: 0x2f7fe6, b: 0xcfeaff, fog: 0xffe8cc, n: 60, f: 220, hs: 0xfff2e0, hg: 0xc9b69a, hi: 1.25, kc: 0xfff0d2, ki: 2.5, d: [.5, .8, .75], stars: 0, lamp: 0, exp: .92, fl: .55, fc: 0xffe9d0 },
  sadk:   { a: 0x1a2a66, b: 0x6f86c0, fog: 0x7f90c0, n: 60, f: 220, hs: 0xa8bcf0, hg: 0x5c6494, hi: .62, kc: 0xb8ccff, ki: .75, d: [.5, .8, .75], stars: 0, lamp: .5, exp: .8, fl: .35, fc: 0xc8d4ff },
  neon:   { a: 0x0a0a3a, b: 0x5a2a8a, fog: 0x4a2a7a, n: 34, f: 190, hs: 0xc0b4ff, hg: 0xa468b8, hi: 1.9, kc: 0xd8ccff, ki: 2.0, d: [.4, .8, .55], stars: .8, lamp: .85, exp: 1.25, fl: .7, fc: 0xffc8d8 },
  alarm:  { a: 0x1a0418, b: 0x5a1230, fog: 0x4a1030, n: 30, f: 170, hs: 0xf0a0c4, hg: 0xa04464, hi: 1.7, kc: 0xffb0a8, ki: 1.9, d: [.3, .8, .6], stars: .3, lamp: .85, exp: 1.2, fl: .6, fc: 0xffb0a8 },
  rise:   { a: 0x4a80e0, b: 0xffc08a, fog: 0xffc4a4, n: 60, f: 300, hs: 0xffe8d8, hg: 0xc8a8c0, hi: 2.3, kc: 0xffc880, ki: 3.2, d: [-.55, .42, .5], stars: 0, lamp: .3, exp: 1.0, fl: .8, fc: 0xffe4c8 },
  hall:   { a: 0x101838, b: 0x24407a, fog: 0x2a4a88, n: 30, f: 150, hs: 0xc4dcff, hg: 0x6a7cac, hi: 1.5, kc: 0xd8ecff, ki: 1.6, d: [.35, .85, .5], stars: 0, lamp: .6, exp: 1.2, fl: .7, fc: 0xffe8d4 },
  paper:  { a: 0xf4f4ee, b: 0xfdfcf6, fog: 0xfbfaf4, n: 24, f: 90, hs: 0xffffff, hg: 0xe8e4dc, hi: 1.7, kc: 0xfff4e4, ki: 1.5, d: [.45, .8, .5], stars: 0, lamp: .4, exp: .96, fl: .5, fc: 0xfff0e0 },
  dusk:   { a: 0x2c2f86, b: 0xff9a78, fog: 0xc87a90, n: 26, f: 150, hs: 0xf0c4dc, hg: 0x8a6a90, hi: 1.15, kc: 0xffa868, ki: 2.8, d: [-.62, .4, .5], stars: .35, lamp: .8, exp: 1.1, fl: .8, fc: 0xffd8b8 },
  chase:  { a: 0x5fb0e8, b: 0xfff4d8, fog: 0xffecc4, n: 14, f: 96, hs: 0xfff0d8, hg: 0xd8a068, hi: 1.75, kc: 0xffd48c, ki: 4.3, d: [-.72, .62, .12], stars: 0, lamp: 0, exp: 1.14, fl: 1.35, fc: 0xffe6cc },
  alpday: { a: 0x2f7fe0, b: 0xffe6c4, fog: 0xffe0c0, n: 46, f: 270, hs: 0xffeedc, hg: 0xd0a070, hi: 1.5, kc: 0xffdca0, ki: 3.6, d: [-.5, .62, .5], stars: 0, lamp: 0, exp: 1.02, fl: .8, fc: 0xfff0dc },
  gorge:  { a: 0x3f8fe0, b: 0xffd8b8, fog: 0xf6d4c0, n: 32, f: 190, hs: 0xe8ecff, hg: 0xb08a78, hi: 1.35, kc: 0xffd8a0, ki: 3.4, d: [-.35, .8, .42], stars: 0, lamp: 0, exp: 1.0, fl: .85, fc: 0xfff0e0 },
  glowset:{ a: 0x6a5ad0, b: 0xffb478, fog: 0xffbe90, n: 34, f: 200, hs: 0xffe0d0, hg: 0xc08070, hi: 1.4, kc: 0xffc070, ki: 3.7, d: [-.45, .6, .55], stars: 0, lamp: 0, exp: 1.02, fl: .95, fc: 0xffe8d0 },
  gold2:  { a: 0x5a9ae0, b: 0xffe6b0, fog: 0xffdf9e, n: 18, f: 120, hs: 0xfff0d4, hg: 0xd0a060, hi: 1.35, kc: 0xffcf80, ki: 3.6, d: [-.5, .7, .45], stars: 0, lamp: 0, exp: .98, fl: .9, fc: 0xffeed8 },
  autumn: { a: 0x5a8ed0, b: 0xffd8a0, fog: 0xffd8a8, n: 44, f: 220, hs: 0xffeccc, hg: 0xd09858, hi: 1.3, kc: 0xffc070, ki: 3.4, d: [-.42, .8, .45], stars: 0, lamp: 0, exp: .98, fl: .85, fc: 0xffe2b4 },
};

// what is left of the twelve hues (red, orange, yellow, lime, green, spring, cyan, azure, blue, violet, magenta, rose)
const OFF = { r: [0, .85, 1, 1, 1, 1, 1, 1, 1, 1, .55, .08], g: [1, 1, 1, .06, 0, .05, .75, 1, 1, 1, 1, 1], b: [1, 1, 1, 1, 1, .8, .04, 0, 0, .12, .8, 1], y: [1, .3, 0, .6, 1, 1, 1, 1, 1, 1, 1, 1], all: Array(12).fill(0), none: Array(12).fill(1), red: [1, .25, 0, 0, 0, 0, 0, 0, 0, 0, .3, 1], blue: [0, 0, 0, 0, 0, .1, .9, 1, 1, .5, 0, 0], green: [0, 0, 0, 1, 1, 1, .4, 0, 0, 0, 0, 0] };
const LEFT = s => { if (Array.isArray(s)) return s; if (OFF[s] && s.length > 1) return OFF[s]; return [...s].reduce((a, c) => a.map((v, i) => v * OFF[c][i]), Array(12).fill(1)); };
export async function initFilm() {
  globalThis.__pics = {};
  await document.fonts.load('800 76px Lexend', 'Moon'); await document.fonts.load('700 60px Fredoka', 'RULE No 1 NEVER OPEN DO NOT NICO MAYOR PIZZA HOTEL RAMEN TOYS FROGS LUCKY CINEMA DUCKS PRESS ARCADE SOUP TONIGHT HELLO YES! OFF 0123456789: THE RULES NEVER ASK WHY TELL ME ? Zz TEST COPY CO. BETTER GRANDMA vs BEAR SHOES x NUMBER FROG-O-MAT BEST MAYOR BOOM THE ONE LIFE BUTTON YOU CAN TRUST US CHARGERS % DRINK SODA LOOK UP GOODBYE SEE YOU TOMORROW! ABC ★●♥');
  const renderer = new THREE.WebGLRenderer({ canvas: $('gl-canvas'), antialias: false, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.toneMapping = THREE.NeutralToneMapping;
  const scene = new THREE.Scene(); scene.environment = studio(renderer); scene.fog = new THREE.Fog(0xffffff, 60, 260);
  const cam = new THREE.PerspectiveCamera(45, 1080 / 1920, .1, 6000);
  const hemi = new THREE.HemisphereLight(), key = new THREE.DirectionalLight(), rim = new THREE.DirectionalLight(0x9cc4ff, 1.1), pts = [0, 1].map(() => new THREE.PointLight(0xffbe4d, 0, 60, 1.4)); scene.add(hemi, key, key.target, rim, rim.target, ...pts);
  key.castShadow = true; key.shadow.mapSize.set(2048, 2048); key.shadow.bias = -.0006; key.shadow.normalBias = .05; key.shadow.radius = 2.4;
  const W = buildWorld(scene, (a, s) => { addProps(a, s); addRooms(a, s); addDoors(a, s), addCity(a, s); addFactory(a, s); addAll(a, s); addNum(a); addWord(a); addWoods(a, s); addKnox(a, s); addSea(a, s); addMore(a, s); addDance(a, s); }), { duck } = W;
  // what can leave the ground, with the place it belongs to
  W.movers = [...W.houses, ...W.trees, ...W.tables, ...W.benches, W.school, W.bakery, W.bank, W.fountain, W.kiosk, W.cart, W.stop, W.tower, W.bell, ...W.hands.map(h => h.root)].map(o => ({ o, p: o.position.clone(), r: o.rotation.clone(), s: o.scale.clone() }));
  const c1 = new THREE.Color(), c2 = new THREE.Color(), dir = new THREE.Vector3(), aimAt = new THREE.Vector3(); let aim = 10, fillK = 1, T0 = 0, speed = 0, flash = 0, dark = 0, soft = 1, near = 1, iris = 0, irisB = 0, lid = 0;
  const mood = (A, B = A, k = 0) => { const a = MOODS[A], b = MOODS[B], C = (o, q) => o.setHex(a[q]).lerp(c2.setHex(b[q]), k), N = q => lerp(a[q], b[q], k);
    C(W.sky.material.uniforms.a.value, 'a'); C(W.sky.material.uniforms.b.value, 'b'); C(scene.fog.color, 'fog'); scene.fog.near = N('n'); scene.fog.far = N('f'); C(hemi.color, 'hs'); C(hemi.groundColor, 'hg'); hemi.intensity = N('hi') * .56; scene.environmentIntensity = N('hi') * .22; W.clean = A === 'clear' || A === 'indoor' || A === 'space' || ['candy', 'hush', 'desert', 'eve', 'neon', 'show', 'medi'].includes(A); C(key.color, 'kc'); key.intensity = N('ki') * 1.06; C(rim.color, 'fc'); fillK = N('fl');
    dir.set(...a.d).lerp(new THREE.Vector3(...b.d), k).normalize(); W.stars.material.opacity = N('stars'); W.stars.visible = N('stars') > .02; W.blade.emissiveIntensity = .5 * (1 - .92 * Math.min(1, N('lamp') * 1.2)); W.lamp.emissiveIntensity = N('lamp'); W.glass.emissiveIntensity = N('lamp') * .8; W.cloudMat.color.setHex(0xffffff).lerp(c1.copy(scene.fog.color), clamp01(N('stars') + .25)); W.cloudMat.emissiveIntensity = .28 * (1 - N('stars')); renderer.toneMappingExposure = N('exp'); };
  const focus = (x, y, z, r) => { aimAt.set(x, y, z); key.target.position.set(x, y, z); key.position.set(x + dir.x * 120, y + dir.y * 120, z + dir.z * 120); const s = key.shadow.camera; s.left = s.bottom = -r; s.right = s.top = r; s.near = 10; s.far = 260; s.updateProjectionMatrix(); };
  // the soft light comes from a little to the left of the camera
  const fill = () => { const v = new THREE.Vector3().subVectors(cam.position, aimAt).normalize(), h = Math.hypot(v.x, v.z), a = h > .08 ? Math.atan2(v.x, v.z) - .3 : -.3; rim.target.position.copy(aimAt); rim.position.set(aimAt.x + sin(a) * 60, aimAt.y + Math.max(-20, v.y * 60) + 24, aimAt.z + cos(a) * 60); rim.intensity = fillK; };
  const LIP = lips(words, segs);
  const api = { W, S, words, DUR, w, at, cam, mood, focus, LM, THREE,
    look(px, py, pz, lx, ly, lz, fov = 45, roll = 0) { const d = Math.hypot(px - lx, py - ly, pz - lz), b = .012 * d; cam.fov = fov; cam.position.set(px + sin(T0 * 1.1) * b, py + sin(T0 * 1.7 + 1) * b * .7, pz); cam.up.set(0, 1, 0); if (Math.hypot(px - lx, pz - lz) < .06 * d) cam.up.set(0, 0, -1); cam.lookAt(lx, ly, lz); aim = d; if (roll) cam.rotateZ(roll); cam.updateProjectionMatrix(); },
    orb(x, y, z, r, a, h, fov = 45, roll = 0) { api.look(x + sin(a) * r, y + h, z + cos(a) * r, x, y, z, fov, roll); },
    aim(d) { aim = d; }, soft(k, far = false) { soft = k; near = far ? 0 : 1; }, speed(k) { speed = Math.max(speed, k); }, flash(k) { flash = Math.max(flash, k); }, dark(k) { dark = Math.max(dark, k); }, lid(k) { lid = Math.max(lid, k); }, iris(k, b = 0) { iris = k; irisB = b; },
    // which hues are left inside and outside a ball round p. A set is a word of the letters r g b y (gone) or 'all'; 'none' leaves everything
    drain(a, b = a, p = [0, 0, 0], r = 1e5, s = .6) { W.drain = { in: LEFT(a), out: LEFT(b), p, r, s }; },
    light(i, x, y, z, k, c = 0xffbe4d, d = 40) { const p = pts[i]; p.position.set(x, y, z); p.intensity = k; p.color.setHex(c); p.distance = d; },
    shake(t, h, k = .5, len = .5) { const d = t - h; if (d < 0 || d > len) return; const e = k * (1 - d / len) ** 2; cam.position.x += sin(d * 91) * e; cam.position.y += cos(d * 77) * e; },
    // how wet the stones of the street are
    wet(k) { W.roadM.roughness = lerp(.82, .2, k); W.roadM.color.setHex(0xfff3df).lerp(c1.setHex(0x8f90a8), k * .75); },
    shape: t => LIP(t), fog(n, f) { scene.fog.near = n; scene.fog.far = f; }, fillAt(k) { fillK = k; },
  };
  const shots = story(api).sort((a, b) => a[0] - b[0]), starts = shots.map(s => s[0]);
  const hideAll = () => { W.people.forEach(q => { q.neck.scale.setScalar(q.n0 ??= q.neck.scale.x); q.reset(); q.root.visible = false; q.root.rotation.order = 'YXZ'; q.root.scale.setScalar(q.s0 ??= q.root.scale.x); }); W.extra.forEach(o => { o.visible = false; }); duck.reset(); duck.root.visible = false; duck.root.rotation.order = 'YXZ'; duck.root.scale.setScalar(.8); W.tears.forEach(o => { o.visible = false; o.position.y = .6; o.scale.setScalar(1); }); W.brows.forEach(o => { o.visible = false; }); W.clearPools(); blob.visible = false; W.drain = null;  [...W.things, ...W.cars].forEach(o => { o.scale.setScalar(1); o.rotation.set(0, 0, 0); o.lit?.(1); if (o.cap) { o.cap.position.set(0, 1.2, 0); o.cap.rotation.set(0, 0, 0); o.cap.visible = true; } }); W.houses.forEach(h => { h.door.rotation.y = 0; }); W.den.cal.visible = true; api.wet(0); W.nico.pack.visible = true; pts.forEach(p => { p.intensity = 0; });
    W.movers.forEach(({ o, p, r, s }) => { o.position.copy(p); o.rotation.copy(r); o.scale.copy(s); o.visible = true; }); W.school.children.forEach(c => { c.visible = true; }); W.town.visible = W.clouds.visible = W.sky.visible = W.bunting.visible = true; W.hands.forEach(h => { h.root.visible = true; }); W.wind.value = T0; LM.cut.value = -99; W.lamp.emissiveIntensity = 0; soft = 1; near = 1; dark = iris = irisB = lid = 0; };
  const fx = $('fx-canvas').getContext('2d');
  const TINY = new Set('in this a the is it its my to and did was for of on at he she i one so then but just that with has been and when how had as by also our are an not her his do does us gave'.split(' '));
  const HERO = new Set('turn around behind horns town everybody never look baker looked screamed stop smiling teacher cancelled homework mayor laughed hour nico run runs stop stops mirror hid dropped ice cream bought new bridge broke fell hit ground something holding turned waffles frog grows scared crown somebody big penguin dinosaur waving right now whatever'.split(' '));
  // captions: two or three words at a time, white, the word that matters in red
  const cap = $('caption-word'), RED = new Set('dance different city can-can circus grandma phonk opera my headphones three percent charger now really 1518 weeks band two bus one volcano store plug zero ballet stopped me stop'.split(' ')), key1 = w => w.toLowerCase().replace(/[^a-z0-9'-]/g, '');
  const CH = []; words.forEach(([s, r], i) => { const c = CH.at(-1), p = words[i - 1]?.[1] ?? '.'; if (!c || /[.,!?]$/.test(p) || c.w.length > 2 || c.w.join(' ').length + r.length > 15) CH.push({ s, w: [r] }); else c.w.push(r); }); let shown = null;
  function caption(t) { let i = -1; while (i + 1 < CH.length && CH[i + 1].s <= t + .02) i++; const c = CH[i]; if (!c) { cap.textContent = ''; shown = null; return; } if (shown !== c) { shown = c; cap.className = ''; cap.textContent = ''; c.w.forEach((w, k) => { const o = document.createElement('span'); o.textContent = (k ? ' ' : '') + w.replace(/[.,]+$/, ''); if (RED.has(key1(w))) o.className = 'red'; cap.append(o); }); } const d = clamp01((t - c.s + .03) / .1); cap.style.transform = `scale(${d < .6 ? lerp(.8, 1.06, d / .6) : lerp(1.06, 1, (d - .6) / .4)})`; }

  // two eyelids: the film blinks
  const lids = k => { if (k <= 0) return; const c = fx.canvas, W0 = c.width, H0 = c.height, e = 1 - (1 - Math.min(1, k)) ** 1.4; fx.save(); fx.globalAlpha = 1; for (const s of [0, 1]) { const y = lerp(-.16, .53, e) * H0, b = lerp(.2, .03, e) * H0; fx.save(); if (s) { fx.translate(0, H0); fx.scale(1, -1); } const g = fx.createLinearGradient(0, 0, 0, y + b); g.addColorStop(0, '#07050c'); g.addColorStop(.86, '#0d0912'); g.addColorStop(1, '#2a1a22'); fx.fillStyle = g; fx.beginPath(); fx.moveTo(-20, -20); fx.lineTo(W0 + 20, -20); fx.lineTo(W0 + 20, y + b); fx.quadraticCurveTo(W0 / 2, y - b, -20, y + b); fx.closePath(); fx.fill(); fx.restore(); } fx.restore(); };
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
    W.leafTrim(cam.position, aim + .6); W.S.toys.marchGo(cam); W.numGo(cam);  draw(t); lens.finish(cam, aim, near && aim > 26 ? 0 : soft); $('white-flash').style.opacity = flash; $('shade').style.opacity = dark; $('iris').style.opacity = iris > 0 ? 1 : 0; if (iris > 0) $('iris').style.background = `radial-gradient(ellipse ${lerp(1500, 330, iris).toFixed(0)}px ${lerp(2100, 420, iris).toFixed(0)}px at 50% 42%, rgba(12,10,22,0) ${(30 - 12 * iris).toFixed(1)}%, rgba(12,10,22,${(.97 * Math.min(1, iris * 1.6)).toFixed(3)}) 100%)`; drawSpeedLines(fx, Math.min(1, speed), t); lids(lid); caption(t);
  }
  return { lens, scene, cam, renderAt, dur: DUR, starts, renderer, W };
}

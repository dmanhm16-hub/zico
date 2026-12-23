// Part 2 (24 - 52.8 s): leap into the dark, the climb, planting the coin, the bridge of light, freedom.
import * as E from './engine.js';
const { g, W, H, PI, clamp, lerp, smooth, seg, sseg, kf, outBack, hash, mix, rgba, look, pr, poly, polyPath, line3, box, glow, glow3, coin, pose, mixPose, poseKeys, runPose, walkPose, skeleton, figure, PAL, palMix, label, reflect, rays, word3, flare } = E;

const LEAP = 25.6, LAND = 27.6, GOLD = 38.4;
// platforms: [x0, x1, top, time it gets lit]
const PF = [[2.6, 8.0, -18, LAND], [10.4, 14.0, -17.3, 30.6], [16.4, 20.2, -16.5, 32.1], [23.4, 29.0, -13.6, 34.5]];
const BR = { x: 29.7, n: 25, dx: 1.5, dy: .27, y: -13.6 }, DOOR = BR.x + BR.n * BR.dx + .4, DY = BR.y + BR.n * BR.dy;
const stairY = x => { const u = clamp((x - BR.x + .55) / BR.dx, 0, BR.n); return BR.y + BR.dy * (Math.floor(u) + smooth((u % 1) * 2.2 - .6)); };

const CROUCH = pose({ lean: .75, neck: -.2, hL: 1.75, kL: 2.35, hR: .55, kR: 2.0, sL: .35, eL: .3, aL: .5, sR: 1.0, eR: .2, aR: .3 });
const READY = pose({ lean: .55, neck: -.25, hL: .9, kL: 1.35, hR: .85, kR: 1.3, sL: -.9, eL: .2, sR: -.8, eR: .2 });
const PUSH = pose({ lean: .3, neck: -.1, hL: 1.35, kL: 1.3, hR: -.6, kR: .25, sL: 2.2, eL: .4, sR: -.8, eR: .6 });
const AIR = pose({ lean: .16, neck: -.1, hL: 1.25, kL: 1.35, hR: -.45, kR: .8, sL: 2.3, eL: .5, aL: .4, sR: 1.6, eR: .7, aR: .5 });
const FALL = k => pose({ lean: -.12, neck: .1, hL: .75 + .15 * Math.sin(k * 7), kL: .95, hR: .15 - .2 * Math.sin(k * 7), kR: .75, sL: 2.5 + .3 * Math.sin(k * 11), eL: .4, aL: .5, sR: 2.2 + .3 * Math.cos(k * 10), eR: .5, aR: .6 });
const HANG = s => pose({ lean: .02, neck: -.35, hL: .2 + s, kL: .3, hR: -.1 + s * .7, kR: .45, sL: 2.95, eL: .1, aL: .05, sR: 2.85, eR: .2, aR: .05 });
const PULL = pose({ lean: .5, neck: -.3, hL: 1.3, kL: 1.7, hR: -.1, kR: .5, sL: 1.2, eL: .9, aL: .15, sR: 1.1, eR: .9, aR: .15 });
const KNEEL = pose({ lean: .85, neck: .25, hL: 1.7, kL: 1.75, hR: .15, kR: 1.75, sL: .8, eL: .8, sR: .85, eR: .1, aR: .05 });
const STAND = pose({ eL: .25, eR: .25 });
const HOLD = pose({ sR: 1.15, eR: .75, aR: 0, sL: .05, eL: .3, neck: .35 });
const LOOKUP = pose({ sR: .75, eR: 1.4, aR: 0, sL: .02, eL: .25, neck: -.22, lean: -.04 });

function jump(t, t0, t1, x0, y0, x1, y1, G = 9) { const T = t1 - t0, s = t - t0, v = (y1 - y0) / T + G * T / 2; return [lerp(x0, x1, s / T), y0 + v * s - G * s * s / 2]; }
const RUNW = 3.9; // run phase per metre
export function hero(t) { // -> {x,y,q,ground,wind}
  const g_ = (x, y, q, vx = 0) => ({ x, y, q, ground: true, wind: [-vx, 0, 0] }), a_ = (p, q, vx, vy) => ({ x: p[0], y: p[1], q, ground: true, air: true, wind: [-vx, -vy, 0] });
  if (t < 25.0) return g_(-.55, 0, mixPose(pose({ ...STAND, neck: .5, lean: .06 }), pose({ ...STAND, neck: .3 }), sseg(t, 24.2, 25)), .3);
  if (t < LEAP) return g_(lerp(-.55, -.15, sseg(t, 25, LEAP)), 0, poseKeys(t, [[25, pose({ ...STAND, neck: .3 })], [25.35, READY], [25.45, READY], [LEAP, PUSH]]), .3);
  if (t < LAND) { const s = t - LEAP; return a_(jump(t, LEAP, LAND, -.15, 0, 4.6, -18, 11), mixPose(mixPose(PUSH, AIR, s / .25), mixPose(FALL(s), CROUCH, sseg(t, 27.4, 27.6)), sseg(t, 26.0, 26.4)), 2.2, 2 - 11 * s); }
  if (t < 29.1) return g_(4.6, -18, poseKeys(t, [[LAND, CROUCH], [28.35, CROUCH], [28.85, pose({ ...STAND, neck: -.1 })], [29.1, pose({ lean: .25, eL: 1.2, eR: 1.2, sL: .5, sR: -.5, hL: .4, kL: .5, hR: -.4, kR: .4 })]]), .3);
  const run = (t0, t1, x0, x1, y, k0) => { const x = lerp(x0, x1, seg(t, t0, t1)); return g_(x, y, mixPose(k0, runPose(x * RUNW), seg(t, t0, t0 + .14)), 5); };
  const jp = (t0, t1, x0, y0, x1, y1) => { const u = seg(t, t0, t1), vy = (y1 - y0) / (t1 - t0) + 4.5 * (t1 - t0) - 9 * (t - t0); return a_(jump(t, t0, t1, x0, y0, x1, y1), mixPose(mixPose(PUSH, AIR, u * 3), pose({ ...PUSH, lean: .2, hL: .7, kL: .5 }), sseg(u, .7, 1)), 5, vy); };
  if (t < 29.75) return run(29.1, 29.75, 4.6, 7.7, -18, PUSH);
  if (t < 30.6) return jp(29.75, 30.6, 7.7, -18, 11.1, -17.3);
  if (t < 31.2) return run(30.6, 31.2, 11.1, 13.7, -17.3, PUSH);
  if (t < 32.1) return jp(31.2, 32.1, 13.7, -17.3, 17.0, -16.5);
  if (t < 32.7) { const r = run(32.1, 32.7, 17.0, 19.7, -16.5, PUSH); r.y -= sink(t); return r; }
  const hx = 23.4 - .17, top = PF[3][2], hy = top - 2.02;
  if (t < 33.6) { const p = jump(t, 32.7, 33.6, 19.7, -16.5 - sink(32.7), hx, hy, 8), u = seg(t, 32.7, 33.6); return a_(p, mixPose(mixPose(PUSH, AIR, u * 3), HANG(.5), sseg(u, .5, 1)), 5, 1); }
  if (t < 34.5) { const s = t - 33.6, sl = sseg(t, 33.86, 33.96) * (1 - sseg(t, 34.22, 34.4)), q = HANG(.75 * Math.cos(s * 7) * Math.exp(-s * 2.2) + sl * .45 * Math.sin(s * 16)); q.sR = lerp(q.sR, -.35, sl); q.eR = lerp(q.eR, .7, sl); q.lean += .16 * sl; q.neck = lerp(q.neck, .45, sl); return a_([hx, hy - .06 * Math.sin(Math.min(s * 9, PI)) - .07 * sl], q, .5, 0); }
  if (t < 35.4) { const u = seg(t, 34.5, 35.4), y = kf(t, [[34.5, hy], [34.95, top - .75], [35.4, top]]), x = kf(t, [[34.5, hx], [34.95, hx], [35.4, 24.0]]); return a_([x, y], poseKeys(t, [[34.5, HANG(0)], [34.95, PULL], [35.15, CROUCH], [35.4, pose({ ...READY, sL: .3, sR: .3 })]]), .3, 0); }
  const xs = 27.9;
  if (t < 36.6) { const x = lerp(24.0, xs, smooth(seg(t, 35.4, 36.6)) * .5 + seg(t, 35.4, 36.6) * .5); return g_(x, top, mixPose(mixPose(pose({ ...READY, sL: .3, sR: .3 }), walkPose(x * 4.2, 1), seg(t, 35.4, 35.7)), LOOKUP, sseg(t, 36.35, 36.6)), 2 * (1 - seg(t, 36.3, 36.6))); }
  if (t < 39.15) return g_(xs, top, poseKeys(t, [[36.6, LOOKUP], [36.9, LOOKUP], [37.15, HOLD], [37.55, HOLD], [37.95, KNEEL], [38.55, KNEEL], [38.9, pose({ ...STAND, neck: -.15 })], [39.15, pose({ lean: .28, eL: 1.2, eR: 1.2, sL: .6, sR: -.6, hL: .5, kL: .6, hR: -.4, kR: .4 })]]), .4 + 4 * Math.max(0, 1 - Math.abs(t - 38.55) * 3));
  const u = t - 39.15, x = xs + (u < .5 ? 7 * u * u : 1.75 + (u - .5) * 7.0 + Math.max(0, u - .5) ** 2 * .35); return g_(x, x < BR.x - .8 ? top : stairY(x), mixPose(PUSH, runPose(x * 2.75, 1), seg(u, 0, .2)), 6.5);
}
const sink = t => { const s = Math.max(0, t - 32.35); return .9 * s * s; };
const collapse = t => { const s = Math.max(0, t - 32.35); return s < .4 ? .9 * s * s : .144 + (s - .4) * .7 + 5 * (s - .4) ** 2; };
const COL = { top: '#4b5476', front: '#262c40', side: '#1c2132', edge: '#8c98c8' }, GOLDC = { top: '#ffd76a', front: '#8a5a1a', side: '#b57a22', edge: '#fff0b0' };

function voidCam(t, h) {
  const px = h.x, py = h.y + 1;
  if (t < LAND) { // follow the fall from the side, tightening as the hero drops
    const d = kf(t, [[24, 7.4], [25.4, 7.9], [26.6, 11], [LAND, 9.5]]); return look([kf(t, [[24, -1.3], [25.6, -.1], [27.6, 5.0]]), lerp(1.3, py - .4, sseg(t, 25.6, 26.3)), 0], d, kf(t, [[24, -.32], [26.5, -.1], [LAND, .1]]), kf(t, [[24, -.04], [LAND, -.16]]), 1500);
  }
  const sh = Math.exp(-(t - LAND) * 5) * 26, shake = [Math.sin(t * 71) * sh, Math.cos(t * 83) * sh];
  if (t < GOLD) {
    const lag = kf(t, [[LAND, 0], [29.1, .4], [30, 1.6], [33, 1.5], [33.8, .5], [36.4, .9], [38.4, .4]]);
    // smooth the vertical: use platform heights rather than the hero's hop
    const ty = kf(t, [[LAND, -17.3], [29.6, -16.6], [30.6, -15.9], [32.1, -15.2], [33.6, -14.6], [35.2, -12.8], [36.6, -12.5], [37.6, -12.9], [GOLD, -12.8]]);
    const sx = hero(t).x * .5 + (hero(Math.max(LAND, t - .16)).x + hero(t + .16).x) * .25;
    const s2 = Math.exp(-Math.max(0, t - 30.6) * 9) * (t > 30.6 ? 9 : 0) + Math.exp(-Math.max(0, t - 32.1) * 6) * (t > 32.1 ? 14 : 0) + Math.exp(-Math.max(0, t - 33.6) * 8) * (t > 33.6 ? 12 : 0);
    return look([sx + lag, ty, 0], kf(t, [[LAND, 7.2], [29, 6.4], [30.2, 9.4], [32.8, 9.6], [34.2, 6.8], [35.6, 7.6], [36.8, 8.2], [37.6, 5.2], [GOLD, 5.4]]), kf(t, [[LAND, .1], [30, -.12], [32.5, .22], [34.2, -.2], [36.4, .35], [37.5, .3], [GOLD, .5]]), kf(t, [[LAND, -.16], [30, -.12], [33, -.06], [34.2, .06], [35.6, -.14], [37.6, -.2], [GOLD, -.18]]), 1500, [shake[0] + Math.sin(t * 90) * s2, shake[1] + Math.cos(t * 77) * s2]);
  }
  // orbit behind the hero, looking down the bridge; one side cut in the middle
  const cut = t >= 41.1 && t < 42.3; if (cut) return look([h.x + 1.0, h.y + 1.5, 0], 8.6, .18, -.02, 1500);
  const o = sseg(t, GOLD, 39.7), late = seg(t, 42.3, 44.2);
  look([h.x + lerp(.4, 3.0, o), lerp(-12.8, h.y + 1.35, sseg(t, GOLD, 39.4)) + .3 * o, 0], lerp(lerp(5.4, 7.6, o), 5.6, late), lerp(.5, 1.5, o) + .035 * Math.sin(t), lerp(-.18, -.13, o) + .1 * late, 1500, [0, Math.sin(h.x * 5.5) * 5 * o]);
}
function lightDoor(t) {
  const w = 1.7, hgt = 4.6, x = DOOR, P = [[x, DY, w], [x, DY + hgt - w, w]]; for (let i = 1; i < 16; i++) { const a = i * PI / 16; P.push([x, DY + hgt - w + Math.sin(a) * w, Math.cos(a) * w]); } P.push([x, DY + hgt - w, -w], [x, DY, -w]);
  const c = E.toCam([x, DY + 2, 0]); if (c[2] < .5) return; const k = clamp((t - 35) / 3);
  glow3([x, DY + 2, 0], 26, '#e0963a', .30 * k); glow3([x, DY + 2, 0], 9, '#ffcf80', .55 * k); poly(P, mix('#1a1206', '#fffdf4', k)); { const p = pr(x, DY + 2, 0); rays(p[0], p[1], Math.max(900, 5 * p[2]), 22, t * .16, '#ffdc96', .30 * k * sseg(t, 38.4, 40)); } glow3([x, DY + 2, 0], 4.5, '#fff0c8', .5 * k);
}
export function voidScene(t) {
  const h = hero(t); voidCam(t, h); g.fillStyle = '#020308'; g.fillRect(0, 0, W, H);
  // warm hint far to the right that grows as the hero progresses
  const warm = sseg(t, 30, 38); if (warm > 0 && (t < GOLD || (t >= 41.1 && t < 42.3))) glow(W * 1.15, H * .3, W * 1.3, '#c47a28', .10 * warm + (t > 41 ? .18 : 0));
  glow(W * .5, H * .55, W * 1.1, '#1a2850', .16);
  if (t > 35.2) lightDoor(t);
  backdrop(t); words(t, h);
  const list = [];
  if (t < 30.5) wallAndDoor(t);
  PF.forEach((p, i) => {
    let y = p[2]; const lit = t >= p[3] ? .35 + .65 * Math.exp(-(t - p[3]) * 1.6) : (i === 0 ? 0 : .06), c = i === 2 ? collapse(t) : 0; y -= c;
    list.push([Math.abs(E.cam.p[0] - (p[0] + p[1]) / 2), () => {
      const C = { top: mix(mix('#1c2134', '#5a6590', lit), '#dfe8ff', clamp(lit * 1.5 - .75)), front: mix('#141827', '#363f5c', lit), side: mix('#0f1320', '#2b334c', lit), edge: mix('#39425f', '#cdd8ff', lit) };
      if (i === 0) box(p[0], p[1], y - .8, y, -1.7, 1.7, C); else if (i === 2) { for (const k of [0, 1, 2, 3].sort((m, n) => Math.abs(E.cam.p[0] - p[0] - n - .5) - Math.abs(E.cam.p[0] - p[0] - m - .5))) { const w = (p[1] - p[0]) / 4, d = Math.max(0, t - 32.35 - k * .09), dy = d * d * (4 + k); box(p[0] + k * w, p[0] + (k + 1) * w - .02, p[2] - Math.max(c * .6, 0) - dy * (t > 32.72 ? 1 : .18) - .9, p[2] - Math.max(c * .6, 0) - dy * (t > 32.72 ? 1 : .18), -1.6, 1.6, C); } }
      else box(p[0], p[1], y - 16, y, -1.7, 1.7, C, 11, '#020308');
      if (t >= p[3] && t < p[3] + 1.2) ring(t - p[3], [[4.6, 11.1, 17.0, 23.6][i], y + .03, 0]);
    }]);
  });
  if (t > GOLD - .1) for (let i = 0; i < BR.n; i++) {
    const x = BR.x + i * BR.dx, y = BR.y + (i + 1) * BR.dy, born = seg(t, GOLD + .1 + i * .055, GOLD + .65 + i * .055), left = t - 39.5 - .16 * i; if (born <= 0) continue;
    const passed = h.x > x + 2.6 ? Math.max(0, tSince(x + 2.6, t)) : 0, fall = passed * passed * 7, e = outBack(born); if (fall > 26) continue;
    const Y = y - (1 - e) * 5 - fall, lit = Math.exp(-Math.abs(h.x - x) * .9) * (h.x > x + 1.4 ? .25 : 1), C = { top: mix(mix('#e08f2a', '#f5b04a', .5), '#ffedc0', lit), front: '#7c5018', side: mix('#8a5a1c', '#5a3a12', .3), edge: '#ffe9a6' };
    list.push([Math.abs(E.cam.p[0] - x - .6), () => { g.globalAlpha = clamp(born * 2) * clamp(1 - fall / 26); box(x, x + BR.dx - .22, Y - .22, Y, -1.25, 1.25, C); g.globalAlpha = 1; }, x]);
  }
  list.sort((a, b) => b[0] - a[0]); for (const e of list) e[1]();
  motes(t, h); if (t > 30.6) shards(t);
  if (t >= 37.2 && t < 39.4) plant(t, h);
  // hero
  const sk = skeleton([h.x, 0, 0], 0, h.q, 1, h.y);
  if (!h.air) { const c = pr(h.x, h.y + .01, 0); g.fillStyle = 'rgba(0,0,10,.4)'; g.beginPath(); g.ellipse(c[0], c[1], .5 * c[2], .12 * c[2], 0, 0, 7); g.fill(); }
  const back = sseg(t, 42.6, 44.2); if (t < LAND + 2 || t > 35) glow3([h.x, h.y + 1, 0], 1.8, '#8aa4ff', .10);
  figure(sk, { ...palMix(PAL.hero, '#8a5a28', back * .55), rim: t < LAND ? '#a8c0ff' : t > 36.8 ? mix('#93a6ff', '#ffb638', seg(t, 36.8, 37.4)) : mix('#93a6ff', '#ffffff', flash(t)) }, { scarf: { wind: h.wind, t, col: mix('#e8303a', '#ff9a4a', back * .6) } });
  if (t > 36.75 && t < 37.95) { const p = sk.AR[2]; glow3([p[0] + .06, p[1] + .05, p[2] - .06], 1.1, '#ffcf55', .85 * seg(t, 36.75, 37)); coin([p[0] + .06, p[1] + .06, p[2] - .08], .12, t * 1.6); }
  if (t > LEAP && t < LAND) speedLines(t);
  if (t > GOLD + .3) embers(t);
  const wh = smooth(seg(t, 43.2, 44.3)); if (wh > 0) { glow(W / 2, H * .45, H * (.4 + wh), '#fff2d0', wh); g.fillStyle = `rgba(255,252,240,${wh ** 1.5})`; g.fillRect(0, 0, W, H); }
  if (t < 24.35) { g.fillStyle = `rgba(0,0,0,${1 - smooth(seg(t, 24, 24.35))})`; g.fillRect(0, 0, W, H); }
}
const BOLTS = [[24.9, .5], [LAND, 1], [29.9, .45], [32.35, .9], [33.9, 1], [35.9, .4]];
export function flash(t) { let f = 0; for (const [b, a] of BOLTS) { const u = t - b; if (u >= 0 && u < .7) f += a * Math.exp(-u * 7) * (u > .07 && u < .12 ? .25 : 1); } return clamp(f); }
const FAR = Array.from({ length: 34 }, (_, i) => { const z = 13 + hash(i + .3) * 26; return [-14 + i * 3.4 + hash(i) * 2, z, 1.2 + hash(i + .5) * 2.6, -13.5 + (hash(i + .8) - .45) * 12 + z * .12]; }).sort((a, b) => b[1] - a[1]);
function backdrop(t) { // drowned city of pillars, revealed by lightning
  const f = flash(t), gone = 1 - sseg(t, GOLD, 40) * .75; if (E.cam.fw[2] < .5) return;
  { const q = g.createLinearGradient(0, 0, 0, H); q.addColorStop(0, `rgba(70,92,160,${.10 + .5 * f})`); q.addColorStop(.6, `rgba(40,55,110,${.10 + .28 * f})`); q.addColorStop(1, 'rgba(10,14,30,0)'); g.fillStyle = q; g.globalAlpha = gone; g.fillRect(0, 0, W, H); g.globalAlpha = 1; }
  if (f > .12) for (const [b, a] of BOLTS) { const u = t - b; if (b < 25 || u < 0 || u > .28) continue; const hx = W * (.2 + .6 * hash(b)); g.save(); g.globalCompositeOperation = 'lighter'; g.lineJoin = 'round'; for (const [w, c, al] of [[26, '#5a7cff', .22], [9, '#a8bcff', .5], [3.5, '#ffffff', 1]]) { g.strokeStyle = c; g.lineWidth = w; g.globalAlpha = al * (1 - u / .28) * a; g.beginPath(); let x = hx, y = -20; g.moveTo(x, y); const br = []; for (let i = 0; i < 15; i++) { x += (hash(b * 7 + i) - .5) * 130; y += 62; g.lineTo(x, y); if (hash(b + i * 3) > .7) br.push([x, y, i]); } for (const [X, Y, i] of br) { g.moveTo(X, Y); let p = X, q = Y; const d = hash(i + b) > .5 ? 1 : -1; for (let k = 0; k < 5; k++) { p += d * 45 * hash(i * 5 + k); q += 42; g.lineTo(p, q); } } g.stroke(); } g.restore(); }
  for (const [x, z, w, top] of FAR) { const d = clamp((z - 13) / 26), c = E.toCam([x, top, z]); if (c[2] < 2) continue; const p = pr(x, top, z), q = pr(x + w, top, z); if (q[0] < 0 || p[0] > W) continue; const gr = g.createLinearGradient(0, p[1], 0, p[1] + 13 * p[2]); gr.addColorStop(0, mix(mix('#151c33', '#0c1120', d), '#3a4a80', f * .55)); gr.addColorStop(1, 'rgba(3,5,11,1)'); g.globalAlpha = gone; g.fillStyle = gr; g.fillRect(p[0], p[1], q[0] - p[0], H * 2); g.strokeStyle = rgba('#8ba0e8', (.20 + .7 * f) * (1 - d * .7)); g.lineWidth = 2; g.beginPath(); g.moveTo(p[0], p[1] + 5 * p[2]); g.lineTo(p[0], p[1]); g.lineTo(q[0], p[1]); g.stroke(); g.globalAlpha = 1; }
  for (let i = 0; i < 9; i++) { const x = ((hash(i) * 2200 + t * (14 + 20 * hash(i + .2)) - E.cam.p[0] * 40) % 1900 + 1900) % 1900 - 400, y = H * (.62 + .36 * hash(i + .4)); glow(x, y, 330 + 260 * hash(i + .6), '#3b4d86', (.085 + .12 * f) * gone); }
  if (t < 36.8) { const k = 1 - sseg(t, 35.8, 36.8); g.strokeStyle = `rgba(165,185,245,${.17 * k * (1 + f)})`; g.lineWidth = 2; g.beginPath(); for (let i = 0; i < 80; i++) { const x = hash(i) * 1300 - 60, L = 34 + 50 * hash(i + .1), y = (t * (1500 + 700 * hash(i + .2)) + hash(i + .3) * 2200) % (H + 200) - 100; g.moveTo(x - y * .05, y); g.lineTo(x - (y + L) * .05, y + L); } g.stroke(); }
}
let STRS = null; export const setStrings = S => { STRS = S; };
function words(t, h) { // the voices that try to hold you back
  for (const [i, a, b, x, y, sz] of [[0, 28.55, 30.2, 0, -13.1, 1.15], [1, 30.35, 32.0, 0, -12.2, 1.1], [2, 32.2, 33.55, 0, -11.6, 1.25], [3, 33.75, 35.3, .5, -10.9, 1.05]]) { const al = Math.min(seg(t, a, a + .18), 1 - seg(t, b - .3, b)); if (al > 0) word3(STRS.doubt[i], [E.cam.p[0] + E.cam.fw[0] * (5 - E.cam.p[2]) / E.cam.fw[2] + x + .7 - 1.4 * seg(t, a, b), y, 5], sz, '#8d97bd', al * (.62 + .1 * Math.sin(t * 23)), t, 1); }
  if (t > 41.12 && t < 42.3) { const al = seg(t, 41.15, 41.4); word3(STRS.hope, [h.x + 1.2, h.y + 4.3, 3.5], 1.25, '#ffd76a', al, t, 0); }
}
function embers(t) { for (let i = 0; i < 110; i++) { const x = PF[3][1] + hash(i) * 40, z = (hash(i + .2) - .5) * 9, a = (t * (.10 + .14 * hash(i + .4)) + hash(i + .6)) % 1, y = BR.y + (x - PF[3][1]) * .18 - 3 + a * 9, c = E.toCam([x, y, z]); if (c[2] < 1.2 || c[2] > 32) continue; const p = pr(x + Math.sin(t + i) * .3, y, z); glow(p[0], p[1], Math.min(26, .11 * p[2]), '#ffc860', .85 * Math.sin(a * PI) * seg(t, GOLD + .3, GOLD + 1.2)); } }
function tSince(X, t) { let a = 39.15, b = t; if (hero(b).x < X) return 0; for (let i = 0; i < 14; i++) { const m = (a + b) / 2; hero(m).x < X ? a = m : b = m; } return t - b; }
function ring(u, p) { const c = pr(...p), r = (.6 + u * 5) * c[2]; g.save(); g.globalCompositeOperation = 'lighter'; g.strokeStyle = rgba('#c8d6ff', .75 * (1 - u / 1.2) ** 2); g.lineWidth = .1 * c[2] * (1 - u / 1.3); g.beginPath(); g.ellipse(c[0], c[1], r, r * .16, 0, 0, 7); g.stroke(); g.restore(); }
function plant(t, h) {
  const p = [PF[3][1] - .55, PF[3][2] + .03, -.05]; if (t > 37.95) { const u = seg(t, 37.95, GOLD); glow3(p, .7 + 1.6 * u, '#ffc94a', .7); if (t < GOLD) coin([p[0], p[1] + .06, p[2]], .12, 1.45); }
  if (t > 38.05) { const u = seg(t, 38.05, 38.9), c = '#ffd76a'; g.save(); g.globalCompositeOperation = 'lighter'; g.lineCap = 'round'; for (let i = 0; i < 9; i++) { const a = i / 9 * 2 * PI; let q = [p[0], p[2]]; for (let k = 0; k < 6 * u; k++) { const b = a + (hash(i * 9 + k) - .5) * 1.5, n = [clamp(q[0] + Math.cos(b) * .5, PF[3][0], PF[3][1]), clamp(q[1] + Math.sin(b) * .4, -1.7, 1.7)]; line3([q[0], p[1], q[1]], [n[0], p[1], n[1]], rgba(c, .9 - k * .12), 7 - k); q = n; } } g.restore(); }
  if (t > GOLD) { const u = t - GOLD; glow3([p[0], p[1] + .4, p[2]], 5 * Math.exp(-u) + 2, '#ffcf55', .95 * Math.exp(-u * 2.2)); for (let i = 0; i < 46; i++) { const a = hash(i) * 6.28, v = 1.5 + 4 * hash(i + .3), q = [p[0] + Math.cos(a) * v * u * .6 + u * 1.2, p[1] + v * u - 3.2 * u * u, p[2] + Math.sin(a) * v * u * .5]; coin(q, .045, u * 12 + i, 1); } }
}
function motes(t, h) { for (let i = 0; i < 90; i++) { const x = E.cam.p[0] + E.cam.fw[0] * 9 + (hash(i) - .5) * 22, y = E.cam.p[1] + E.cam.fw[1] * 9 + ((hash(i + .2) + t * .015 * (1 + hash(i + .6))) % 1 - .5) * 18, z = (hash(i + .4) - .5) * 14 + E.cam.fw[2] * 0; const c = E.toCam([x, y, z]); if (c[2] < 1.5) continue; const p = pr(x, y, z); g.fillStyle = rgba(t > 35 ? '#ffd9a0' : '#b8c6f0', .28 * hash(i + .8)); g.beginPath(); g.arc(p[0], p[1], 1 + 2.4 * hash(i + .5), 0, 7); g.fill(); } }
function speedLines(t) { const k = seg(t, 26, 26.8) * (1 - seg(t, 27.45, 27.6)); g.lineCap = 'round'; for (let i = 0; i < 46; i++) { const x = hash(i) * W, L = 120 + 260 * hash(i + .1), y = H + L - ((t * (2600 + 1400 * hash(i + .2)) + hash(i + .3) * 3000) % (H + 2 * L)); g.strokeStyle = `rgba(190,205,255,${.16 * k * hash(i + .6)})`; g.lineWidth = 2 + 2 * hash(i + .7); g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + L); g.stroke(); } }
function shards(t) { for (const [t0, x, y, n, col] of [[32.35, 18.5, -16.6, 34, '#4a5478'], [33.6, 23.5, -13.7, 12, '#6a769f'], [33.9, 23.45, -13.7, 16, '#6a769f'], [LAND, 4.6, -18, 0, '#fff']]) { const u = t - t0; if (u < 0 || u > 2) continue; for (let i = 0; i < n; i++) { const a = [x + (hash(i) - .5) * (n > 20 ? 3.6 : .4) + (hash(i + .5) - .5) * u * 2, y + 2.2 * hash(i + .1) * u - 5 * u * u, (hash(i + .2) - .5) * 3], p = pr(...a), r = (.03 + (n > 20 ? .1 : .035) * hash(i + .3)) * p[2]; g.save(); g.translate(p[0], p[1]); g.rotate(u * 6 * (hash(i) - .5)); g.fillStyle = col; g.fillRect(-r, -r * .7, 2 * r, 1.4 * r); g.restore(); } } }
function wallAndDoor(t) {
  const Z = 1.5, dh = 3.4, zd = .95; // building occupies x < 0; doorway at x=0 is seen in cross-section
  // lit interior slice
  g.save(); if (polyPath([[-14, 0, Z], [0, 0, Z], [0, 3.4, Z], [-14, 3.4, Z]])) { g.fillStyle = '#10151f'; g.fill(); g.clip(); }
  for (let i = 0; i < 9; i++) { const x = -2.7 - i * 1.7, c = pr(x, 1.42, 1.5), s = c[2]; const T = pr(x, 3, 1.5), top = pr(x, 8, 1.5); g.fillStyle = 'rgba(120,145,190,.22)'; g.fillRect(T[0] - .13 * s, top[1], .26 * s, T[1] - top[1]); for (let k = 0; k < 8; k++) { const y = 3 + ((k * .7 + t * 2 + i * .3) % 5.2); coin([x, y, 1.5], .08, t * 5 + k, .85); } g.strokeStyle = '#3b4562'; g.lineWidth = .05 * s; g.beginPath(); g.arc(c[0], c[1], .95 * s, 0, 7); g.stroke(); figure(skeleton([x, 0, 1.5], 0, runPose(t * 6 + i, .8), .74, .5), palMix(PAL.crowd, '#10151f', .25 + i * .05)); }
  { const a = pr(-2.3, 2, Z), b = pr(0, 2, Z), gr = g.createLinearGradient(a[0], 0, b[0], 0); gr.addColorStop(0, 'rgba(8,11,18,0)'); gr.addColorStop(1, 'rgba(60,75,110,.55)'); g.fillStyle = gr; g.fillRect(a[0] - 600, 0, b[0] - a[0] + 600, H); }
  g.restore();
  poly([[-14, 0, -1.6], [0, 0, -1.6], [0, 0, Z], [-14, 0, Z]], '#2a3040', '#4a5675', 2);
  // facade: tower face going down into the dark + slab front
  const f = (pts, a, b, y0, y1) => { const p = pr(pts[0][0], y0, pts[0][2]), q = pr(pts[0][0], y1, pts[0][2]), gr = g.createLinearGradient(0, p[1], 0, q[1]); gr.addColorStop(0, a); gr.addColorStop(1, b); poly(pts, gr); };
  f([[-14, 0, -1.6], [0, 0, -1.6], [0, -34, -1.6], [-14, -34, -1.6]], '#1b2130', '#05070c', 0, -22); f([[-14, 3.4, -1.6], [0, 3.4, -1.6], [0, 30, -1.6], [-14, 30, -1.6]], '#141926', '#04050a', 3.4, 14);
  if (E.cam.p[0] > 0) { f([[0, 0, -1.6], [0, 0, 5], [0, -34, 5], [0, -34, -1.6]], '#2a3247', '#05070c', 0, -22); f([[0, dh, -1.6], [0, dh, 5], [0, 30, 5], [0, 30, -1.6]], '#262e42', '#05070c', dh, 16); }
  for (let i = 1; i < 12; i++) line3([-14, -i * 2.6, -1.6], [0, -i * 2.6, -1.6], 'rgba(90,105,150,.12)', 2); line3([0, 0, -1.6], [0, -34, -1.6], 'rgba(130,150,200,.25)', 3); line3([-14, 0, -1.6], [0, 0, -1.6], '#5a6890', 4);
  // beam of light falling out of the doorway
  g.save(); g.globalCompositeOperation = 'lighter'; const p0 = pr(0, dh, 0), p1 = pr(0, 0, 0), p2 = pr(17, -22, 0), p3 = pr(30, -19, 0), gr = g.createLinearGradient(p1[0], p1[1], p2[0], p2[1]); gr.addColorStop(0, 'rgba(150,175,235,.40)'); gr.addColorStop(1, 'rgba(120,150,220,0)'); g.fillStyle = gr; g.beginPath(); g.moveTo(p0[0], p0[1]); g.lineTo(p1[0], p1[1]); g.lineTo(p2[0], p2[1]); g.lineTo(p3[0], p3[1]); g.closePath(); g.fill(); g.restore(); glow3([0, 1.5, 0], 2.6, '#8fa8e8', .35);
}

// ---------------- freedom (44.4 - 52.8) ----------------
const blades = []; for (let i = 0; i < 6500; i++) { const z = 15 - 32 * Math.pow(hash(i + .13), .75); blades.push([(hash(i) - .32) * 40, z, .22 + .42 * hash(i + .5), hash(i + .8)]); } blades.sort((a, b) => b[1] - a[1]);
const CL = z => .0; // flat headland
export function freedom(t, S) {
  const u = t - 44.4, pull = smooth(seg(t, 46.6, 50.2)), hz = 200; look([lerp(.7, 2.0, pull), lerp(1.75, 3.2, pull), 0], lerp(6.2, 16.6, pull) + u * .08, 0, -.02, 1500);
  const hor = pr(0, 1, hz)[1]; let gr = g.createLinearGradient(0, 0, 0, hor); [[0, '#2b2a6b'], [.28, '#7a3f8f'], [.52, '#e8617a'], [.74, '#ff9d5c'], [1, '#ffe08a']].forEach(([a, c]) => gr.addColorStop(a, c)); g.fillStyle = gr; g.fillRect(0, 0, W, hor + 2);
  for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(255,255,255,${.5 * hash(i + .3) * (.6 + .4 * Math.sin(t * 3 + i))})`; g.beginPath(); g.arc(hash(i) * W, hash(i + .1) * H * .16, 1.6 + hash(i + .7) * 1.4, 0, 7); g.fill(); }
  const sx = W * .36, sy = hor - 95 - u * 9; glow(sx, sy, 900, '#ffd070', .5); glow(sx, sy, 320, '#fff0b0', .8); g.fillStyle = '#fffbe2'; g.beginPath(); g.arc(sx, sy, 84, 0, 7); g.fill();
  g.save(); g.translate(sx, sy); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 14; i++) { const a = i / 14 * 2 * PI + u * .03; g.fillStyle = 'rgba(255,220,140,.045)'; g.beginPath(); g.moveTo(0, 0); g.lineTo(Math.cos(a) * 1900, Math.sin(a) * 1900); g.lineTo(Math.cos(a + .16) * 1900, Math.sin(a + .16) * 1900); g.fill(); } g.restore();
  for (let i = 0; i < 9; i++) { const y = hor * (.3 + .058 * i), x = ((hash(i) * 1500 + u * (10 + 4 * i)) % 1700) - 300, w = 260 + 260 * hash(i + .4), c = mix('#ffb0a0', '#ffe2b0', i / 9); g.fillStyle = rgba(c, .5); for (let k = 0; k < 6; k++) { g.beginPath(); g.ellipse(x + (k - 2.5) * w * .16, y - Math.sin((k + .5) / 6 * PI) * 16, w * .16, 9 + 15 * Math.sin((k + .5) / 6 * PI) * hash(i * 6 + k), 0, 0, 7); g.fill(); } }
  // mountains, sea
  for (const [c, a, b, sd] of [['#b5567f', 150, 1, 3], ['#7d3f78', 95, 1.4, 8]]) { g.fillStyle = c; g.beginPath(); g.moveTo(0, hor + 2); for (let x = 0; x <= W; x += 12) { const X = x + pull * 40 * b; g.lineTo(x, hor - a * (.42 + .34 * Math.sin(X * .0052 * b + sd) + .2 * Math.sin(X * .0131 * b + sd * 2) + .05 * Math.sin(X * .05))); } g.lineTo(W, hor + 2); g.fill(); }
  const sea = pr(0, 0, 16)[1]; gr = g.createLinearGradient(0, hor, 0, sea); gr.addColorStop(0, '#ffc777'); gr.addColorStop(.35, '#e07a7a'); gr.addColorStop(1, '#4c3a78'); g.fillStyle = gr; g.fillRect(0, hor, W, sea - hor + 60);
  for (let i = 0; i < 230; i++) { const v = hash(i) ** 1.6, y = hor + 3 + v * (sea - hor + 30), sp = 26 + v * 330, x = sx + (hash(i + .2) + hash(i + .4) - 1) * sp * 1.5 + Math.sin(t * 1.4 + i) * 6, a = .5 + .5 * Math.sin(t * 4 + i * 2.3); g.fillStyle = `rgba(255,240,180,${.75 * a})`; g.fillRect(x - 6 - v * 26, y, 12 + v * 52, 1.6 + v * 3); }
  { const s = lerp(1, .62, pull), x = lerp(850, 300, pull) - u * 9, y = lerp(hor + 62, hor + 34, pull) + Math.sin(t * 1.6) * 2; g.save(); g.translate(x, y); g.scale(s, s); g.rotate(Math.sin(t * 1.3) * .03); g.fillStyle = '#3a2148'; g.beginPath(); g.moveTo(-46, 0); g.lineTo(48, 0); g.lineTo(32, 17); g.lineTo(-34, 17); g.fill(); g.fillStyle = '#fff3dc'; g.beginPath(); g.moveTo(2, -6); g.lineTo(2, -112); g.quadraticCurveTo(50, -50, 46, -6); g.fill(); g.fillStyle = '#ffcfa6'; g.beginPath(); g.moveTo(-5, -6); g.lineTo(-5, -96); g.lineTo(-38, -6); g.fill(); g.restore(); }
  // headland
  const e = pr(0, 0, 16); gr = g.createLinearGradient(0, e[1], 0, H); gr.addColorStop(0, '#d79a45'); gr.addColorStop(.3, '#8f6a34'); gr.addColorStop(1, '#2c2113'); g.fillStyle = gr; g.beginPath(); g.moveTo(0, e[1] + 10); for (let x = 0; x <= W; x += 30) g.lineTo(x, e[1] + 5 * Math.sin(x * .013 + pull * 2)); g.lineTo(W, H); g.lineTo(0, H); g.fill();
  let bi = 0; const grass = zMin => { for (; bi < blades.length && blades[bi][1] > zMin; bi++) { const [x, z, h, r] = blades[bi]; if (x > 3.9 && x < 12.2 && z > 3.4 && z < 8.5) continue; const p = pr(x, 0, z); if (p[0] < -40 || p[0] > W + 40 || p[1] > H + 260 || E.toCam([x, 0, z])[2] < 1.4) continue; const s = p[2], w = Math.sin(t * 2.1 + x * .55 + z * .3) * .16 + .12, L = h * s; g.strokeStyle = mix(mix('#5d4a1c', '#241b0d', seg(-z, -8, 5)), '#e6ab4c', r * .5 * seg(z, -4, 12) + (r > .82 ? .3 : 0)); g.lineWidth = Math.max(1.4, .035 * s); g.lineCap = 'round'; g.beginPath(); g.moveTo(p[0], p[1]); g.quadraticCurveTo(p[0] + w * L * .3, p[1] - L * .6, p[0] + (w + (r - .5) * .5) * L, p[1] - L); g.stroke(); if (r > .955 && z < 9) { const X = p[0] + (w + (r - .5) * .5) * L, R = Math.max(2, .06 * s); g.fillStyle = r > .985 ? '#fff3e0' : '#f0384a'; g.beginPath(); for (let k = 0; k < 5; k++) { const a = k * 1.257 + r * 9; g.moveTo(X, p[1] - L); g.arc(X + Math.cos(a) * R * .8, p[1] - L + Math.sin(a) * R * .7, R * .75, 0, 7); } g.fill(); g.fillStyle = '#4a2410'; g.beginPath(); g.arc(X, p[1] - L, R * .45, 0, 7); g.fill(); } } };
  grass(7.6); house(t); grass(3.2); van(t); grass(1.2); doorway(t); grass(.05);
  // hero
  const x = lerp(-1.5, 0, smooth(seg(t, 44.4, 46.3)) * .4 + seg(t, 44.4, 46.3) * .6), q = poseKeys(t, [[46.0, walkPose(x * 4.2, 1)], [46.4, pose({ ...STAND, neck: -.1 })], [46.75, pose({ ...STAND, sL: .4, sR: .4, lean: .1, hL: .3, kL: .5, hR: .25, kR: .5 })], [47.15, pose({ lean: -.1, neck: -.3, sL: 2.75, sR: 2.75, eL: .1, eR: .1, aL: .5, aR: .5, hL: .06, hR: -.1 })]]);
  if (t > 47.15) { const b = Math.sin(t * 2.4) * .06; q.sL += b; q.sR -= b; }
  const sk = skeleton([x, 0, 0], .0, q, 1, 0); { const c = pr(x, 0, 0); g.fillStyle = 'rgba(40,20,10,.35)'; g.beginPath(); g.ellipse(c[0] + .5 * c[2], c[1], 1.0 * c[2], .08 * c[2], 0, 0, 7); g.fill(); }
  figure(sk, { hi: '#fff6e4', mid: '#f0dcd8', lo: '#a583a8', ol: '#23131c', rim: '#ffdc8c' }, { scarf: { wind: [-3.4, .5, 0], t } });
  grass(-40);
  for (let i = 0; i < 7; i++) { const X = ((hash(i) * 900 + u * 55 + i * 60) % 1300) - 100, Y = H * (.2 + .13 * hash(i + .3)) + Math.sin(t + i) * 10, f = Math.sin(t * 7 + i * 2) * 9, s = .7 + hash(i + .6) * .6; g.strokeStyle = '#3b1f4a'; g.lineWidth = 3.4 * s; g.lineCap = 'round'; g.beginPath(); g.moveTo(X - 21 * s, Y - f); g.quadraticCurveTo(X - 8 * s, Y - 9 * s, X, Y); g.quadraticCurveTo(X + 8 * s, Y - 9 * s, X + 21 * s, Y - f); g.stroke(); }
  for (let i = 0; i < 40; i++) { const X = (hash(i) * W + t * 30 * (1 + hash(i + .1))) % W, Y = H * (.45 + .5 * hash(i + .2)) + Math.sin(t * 1.2 + i) * 18; glow(X, Y, 9 + 9 * hash(i + .5), '#ffe2a0', .5 * (.5 + .5 * Math.sin(t * 2 + i))); }
  flare(sx, sy, .8); const w = 1 - seg(t, 44.4, 45.5); if (w > 0) { g.fillStyle = `rgba(255,252,240,${smooth(w)})`; g.fillRect(0, 0, W, H); }
}
function doorway(t) { // the door stays open: someone else dares to follow
  const x = -3.0, z = 1.1, w = .8, hh = 2.5, k = sseg(t, 47.6, 48.6); if (k <= 0) return; const P = [[x - w, 0, z], [x - w, hh - w, z]]; for (let i = 1; i < 14; i++) { const a = PI - i * PI / 14; P.push([x + Math.cos(a) * w, hh - w + Math.sin(a) * w, z]); } P.push([x + w, hh - w, z], [x + w, 0, z]);
  glow3([x, 1.3, z], 3.6, '#fff0c0', .6 * k); g.globalAlpha = k; poly(P, '#fffdf2', '#ffd980', 5); g.globalAlpha = 1;
  if (t > 49.3) { const u = seg(t, 49.3, 51.0), X = lerp(x - .1, x + 1.35, u), q = mixPose(walkPose(X * 4.2 + 1, 1), pose({ neck: -.12, sL: .5, sR: .5, eL: .3, eR: .3, aL: .4, aR: .4 }), sseg(t, 50.8, 51.3)), b = sseg(t, 49.8, 51.2); g.save(); g.globalAlpha = seg(t, 49.3, 49.6); figure(skeleton([X, 0, z - .1], 0, q, 1, 0), { hi: mix('#8291c2', '#fff6e4', b), mid: mix('#4c587c', '#f0dcd8', b), lo: mix('#262e47', '#a583a8', b), ol: '#23131c' }, { scarf: { wind: [-3.0, .4, 0], t, col: mix('#4c587c', '#2ba8a0', b), lo: mix('#262e47', '#14645f', b) } }); g.restore(); }
}
function local(x, y, z, fn) { const p = pr(x, y, z); g.save(); g.translate(p[0], p[1]); g.scale(p[2], p[2]); fn(p[2]); g.restore(); }
const P2 = (pts, c, st, lw = .04) => { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], -p[1]) : g.moveTo(p[0], -p[1])); g.closePath(); g.fillStyle = c; g.fill(); if (st) { g.strokeStyle = st; g.lineWidth = lw; g.lineJoin = 'round'; g.stroke(); } };
function house(t) { // A-frame cabin with glowing glass front and a deck
  local(8.0, 0, 7.6, () => {
    for (const [x, h, r] of [[-3.6, 4.4, 1.5], [3.7, 5.3, 1.9], [4.9, 3.8, 1.4]]) { P2([[x - .12, 0], [x + .12, 0], [x + .07, h * .6], [x - .07, h * .6]], '#4a2d24'); for (let k = 0; k < 3; k++) P2([[x - r * (1 - k * .24), h * (.22 + k * .22)], [x + r * (1 - k * .24), h * (.22 + k * .22)], [x + Math.sin(t * 1.2 + x) * .05, h * (.6 + k * .2)]], ['#2f4a3a', '#3b5c44', '#4f7450'][k]); }
    P2([[-3.0, 0], [3.0, 0], [3.0, .35], [-3.0, .35]], '#5c3826', '#2a1710'); P2([[1.3, 3.6], [1.75, 3.6], [1.75, 5.2], [1.3, 5.2]], '#6b4a44', '#2a1710');
    for (let i = 0; i < 6; i++) { const a = (t * .35 + i / 6) % 1; g.fillStyle = `rgba(255,235,225,${.35 * (1 - a)})`; g.beginPath(); g.arc(1.52 + a * 1.1 + Math.sin(t + i) * .08, -5.3 - a * 1.9, .14 + a * .36, 0, 7); g.fill(); }
    P2([[-2.75, .35], [2.75, .35], [0, 5.3]], '#8d5636', '#2a1710', .07); P2([[-2.15, .4], [2.15, .4], [0, 4.4]], '#ffd77a', '#40241a', .06);
    const gr = g.createLinearGradient(0, -4, 0, 0); gr.addColorStop(0, 'rgba(255,250,215,.85)'); gr.addColorStop(1, 'rgba(255,170,70,.25)'); g.fillStyle = gr; g.beginPath(); g.moveTo(-2.1, -.42); g.lineTo(2.1, -.42); g.lineTo(0, -4.3); g.fill();
    g.strokeStyle = '#4a2a1c'; g.lineWidth = .07; g.beginPath(); g.moveTo(0, -.4); g.lineTo(0, -4.3); g.moveTo(-1.32, -2.0); g.lineTo(1.32, -2.0); g.moveTo(-.75, -.4); g.lineTo(-.75, -2.9); g.moveTo(.75, -.4); g.lineTo(.75, -2.9); g.stroke(); P2([[-3.05, .3], [-2.75, .3], [.13, 5.5], [-.13, 5.5]], '#5a3222'); P2([[3.05, .3], [2.75, .3], [-.13, 5.5], [.13, 5.5]], '#6e3f2a');
    g.strokeStyle = '#3a2016'; g.lineWidth = .05; for (let x = -3; x <= -1.2; x += .45) { g.beginPath(); g.moveTo(x, -.35); g.lineTo(x, -.95); g.stroke(); } g.lineWidth = .07; g.beginPath(); g.moveTo(-3, -.95); g.lineTo(-1.2, -.95); g.stroke();
  }); glow3([8.0, 1.8, 7.4], 4.5, '#ffb650', .28);
}
function van(t) { // teal camper van with a surfboard
  local(4.2, 0, 3.2, () => {
    g.fillStyle = 'rgba(30,15,10,.4)'; g.beginPath(); g.ellipse(0, .02, 2.2, .14, 0, 0, 7); g.fill();
    g.beginPath(); g.moveTo(-1.95, -.35); g.lineTo(-1.98, -1.0); g.quadraticCurveTo(-1.9, -1.85, -1.45, -1.95); g.lineTo(1.6, -1.95); g.quadraticCurveTo(1.95, -1.9, 1.95, -1.5); g.lineTo(1.95, -.35); g.closePath(); g.fillStyle = '#fff1dc'; g.fill(); g.strokeStyle = '#2a1518'; g.lineWidth = .05; g.stroke();
    P2([[-1.96, .35], [1.93, .35], [1.93, 1.02], [-1.96, 1.02]], '#2c9c9c'); P2([[-1.97, 1.0], [1.94, 1.0], [1.94, 1.07], [-1.97, 1.07]], '#fff8ea');
    for (const [a, b] of [[-1.72, -1.12], [-.95, -.15], [0, .8], [.95, 1.75]]) P2([[a + (a < -1.5 ? -.08 : 0), 1.18], [b, 1.18], [b, 1.76], [a + (a < -1.5 ? .16 : 0), 1.76]], '#ffd694', '#2a1518', .035);
    g.strokeStyle = '#1c5f63'; g.lineWidth = .03; g.beginPath(); g.moveTo(-1.02, -.4); g.lineTo(-1.02, -1.85); g.moveTo(-.07, -.4); g.lineTo(-.07, -1.85); g.stroke();
    g.fillStyle = '#ffeeb0'; g.beginPath(); g.arc(-1.9, -.72, .1, 0, 7); g.fill(); P2([[-2.05, .3], [2.0, .3], [2.0, .42], [-2.05, .42]], '#e9e2d6', '#2a1518', .03);
    for (const x of [-1.2, 1.2]) { g.fillStyle = '#17110f'; g.beginPath(); g.arc(x, -.34, .34, 0, 7); g.fill(); g.fillStyle = '#d9d2c8'; g.beginPath(); g.arc(x, -.34, .17, 0, 7); g.fill(); }
    g.save(); g.translate(0, -2.1); g.fillStyle = '#e8303a'; g.strokeStyle = '#2a1518'; g.lineWidth = .04; g.beginPath(); g.ellipse(0, 0, 1.6, .11, 0, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#fff'; g.fillRect(-1.1, -.025, 2.2, .05); g.restore(); g.fillStyle = '#2a1518'; g.fillRect(-.9, -2.02, .07, .09); g.fillRect(.85, -2.02, .07, .09);
  }); const p = pr(2.3, .72, 3.2); glow(p[0], p[1], .7 * p[2], '#ffe9a8', .5);
}

// Phân cảnh: mỗi cảnh là một hàm vẽ theo thời gian t (giây)
const L = require('./lib'), C = require('./chars'), S = require('./sets');
const { W, H, K, TAU, sin, cos, abs, max, min, PI, clamp, seg, lerp, eio, eo, ei, back, elastic, rnd, at, P, blob, sym, line, limb, ell, text, paper } = L;
const { G, cam } = S;
const T = require('../audio/timeline.json'), Q = T.cue, SC = T.scenes, LN = T.lines;
const s = id => LN[id].s, e = id => LN[id].e;
const M = (sp, t) => { const f = t * T.fps, i = Math.floor(f), a = T.env[sp]; return i < 0 || i >= a.length - 1 ? 0 : lerp(a[i], a[i + 1], f - i); };
const on = (t, id, pad = .12) => t >= s(id) - pad && t < e(id) + pad;
// khung máy: [thời điểm, x, y, zoom]; cut=true nghĩa là cắt thẳng
function camera(t, keys, drift = 1) {
  let k = keys[0]; for (const q of keys) if (t >= q[0]) k = q;
  const i = keys.indexOf(k), p = keys[i - 1], len = k[4] ?? .6; let v = [k[1], k[2], k[3]];
  if (p && len) { const u = eio(seg(t, k[0], k[0] + len)); v = [lerp(p[1], k[1], u), lerp(p[2], k[2], u), lerp(p[3], k[3], u)]; }
  return { x: v[0] + sin(t * .7) * 5 * drift, y: v[1] - 75 * clamp((1.32 - v[2]) / .1) + sin(t * .9) * 4 * drift, z: v[2] * (1 + min(.05, max(0, t - k[0]) * .009)) };
}
const shake = (v, t, t0, a = 26, d = .45) => { const u = t - t0; if (u >= 0 && u < d) { v.x += sin(u * 95) * a * (1 - u / d); v.y += cos(u * 81) * a * (1 - u / d); } return v; };
const pop = (t, t0, d = .35) => back(seg(t, t0, t0 + d));
const head2 = (c, a, b, t, t0, col = K.white) => { const k = lerp(.86, 1, pop(t, t0, .25)); at(c, 540, 330, { s: k, r: -.025 }, c => { text(c, a, 0, 0, 92, { fill: col, stroke: 26, maxW: 880 }); text(c, b, 0, 124, 112, { fill: K.yellow, stroke: 30, maxW: 880 }); }); };
const qmarks = (c, t, col, n = 6) => { for (let i = 0; i < n; i++) at(c, [110, 960, 170, 930, 70, 1000][i], [640, 700, 1010, 1080, 830, 890][i] + sin(t * 3 + i) * 18, { r: sin(t * 2 + i) * .25 }, c => text(c, '?', 0, 0, 100 + (i % 3) * 34, { fill: col })); };

// ───────── MỞ ĐẦU ─────────
function hook(c, t) {
  if (t < s('h2') - .12) {
    S.rays(c, K.red, '#b23422', t); const g = elastic(seg(t, Q.stripe, Q.stripe + .8)), st = clamp(g, 0, 1.15);
    at(c, 540, 1500, { s: 1.75 * (1 + (g > 0 ? .05 * sin(min(1, seg(t, Q.stripe, Q.stripe + .4)) * PI) : 0)) }, c => C.tigerUp(c, { t, stripe: st, mood: t > Q.stripe ? 'wow' : 'happy', ly: t > Q.stripe ? .8 : 0, lx: t > Q.stripe ? sin(t * 5) * .6 : 0, arms: t > Q.stripe ? 'up' : 'hip' }));
    if (t > Q.stripe) for (let i = 0; i < 8; i++) { const u = seg(t, Q.stripe, Q.stripe + .7), a = i * TAU / 8; if (u < 1) S.star(c, 540 + cos(a) * (240 + 340 * eo(u)), 900 + sin(a) * (240 + 340 * eo(u)), 44 * (1 - u), K.yellow, u * 3); }
    head2(c, 'VÌ SAO HỔ', 'CÓ VẰN ĐEN?', t, -.2);
  } else if (t < s('h3') - .12) {
    S.rays(c, K.yellow, '#e39a22', t); const m = eo(seg(t, Q.teeth - .1, Q.teeth + .25)) * (.85 + .1 * sin(t * 9));
    at(c, 540, 1440, { s: 1.75 }, c => { P(c, K.slate, 9, c => blob(c, sym([[0, -230], [120, -200], [210, -60], [240, 220], [0, 260]]))); });
    at(c, 540, 925, { s: 2.05 + m * .08, r: sin(t * 3) * .04 }, c => C.buffaloHead(c, { t, m, teeth: false, lx: 0, mood: m > .1 ? 'wow' : 'calm' }));
    head2(c, 'VÌ SAO TRÂU', 'MẤT RĂNG?', t, s('h2') - .12);
  } else {
    S.rays(c, K.teal, '#25604f', t); const w = t > LN.h3.w[LN.h3.w.length - 4][1];
    at(c, 540, 1590, { s: 2.15 * lerp(.8, 1, pop(t, s('h3') - .12)) }, c => C.farmer(c, { t, lx: w ? 0 : sin(t * 2.4), mood: w ? 'wink' : 'sly', lh: w ? [-150, -262 + sin(t * 12) * 6] : [-88, -176], rh: w ? [150, -262 + sin(t * 12) * 6] : [26, -300], ld: 1, rd: w ? -1 : 1, hr: w ? .09 : 0 }));
    qmarks(c, t, K.yellow); head2(c, 'TẤT CẢ', 'TẠI BÁC NÀY!', t, s('h3') - .12);
  }
}
function title(c, t) {
  c.fillStyle = K.paper; c.fillRect(0, 0, W, H); const u = t - SC.title.s;
  S.sun(c, 540, 560 - 30 * eo(seg(u, 0, 1)), 330, t * 2);
  const j = i => abs(sin(t * 6 + i)) * 14;
  P(c, K.greenL, 9, c => { c.moveTo(-50, 1480); c.quadraticCurveTo(540, 1360, 1130, 1480); c.lineTo(1130, 2000); c.lineTo(-50, 2000); }); for (let r = 0; r < 5; r++) for (let i = 0; i < 12; i++) S.tuft(c, i * 130 + (r & 1) * 65, 1540 + r * 110, 1.1, t, r & 1 ? K.green : '#93ad48', 0);
  at(c, lerp(1500, 985, eo(seg(u, .1, .6))), 1490 - j(1), { s: .98, flip: true }, c => C.buffalo(c, { t, mood: 'laugh', m: .5 + .3 * sin(t * 12) }));
  at(c, lerp(-320, 180, eo(seg(u, .1, .6))), 1510 - j(2), { s: 1.02 }, c => C.tigerUp(c, { t, stripe: 1, mood: 'wow', lx: .6, arms: 'hip' }));
  at(c, 470, lerp(2100, 1580, back(seg(u, .3, .8))) - j(3), { s: 1.05 }, c => C.farmer(c, { t, mood: 'laugh', m: .5 + .4 * sin(t * 12), rh: [40, -385], rd: 1 }));
  const st = (a, y, size, t0, col) => { const k = seg(t, t0 - .16, t0); if (k > 0) at(c, 540, y, { s: lerp(2.6, 1, ei(k)) * (1 + .05 * sin(seg(t, t0, t0 + .25) * PI)), a: k, r: -.03 }, c => text(c, a, 0, 0, size, { fill: col, stroke: 40, maxW: 960 })); };
  st('TRÍ KHÔN', 520, 196, Q.t1, K.white); st('CỦA TA ĐÂY!', 710, 140, Q.t2, K.yellow);
  if (t > Q.t3 - .12) S.seal(c, 850, 905, lerp(1.9, 1, ei(seg(t, Q.t3 - .12, Q.t3))) * .95, 'CỔ', 'TÍCH');
}

// ───────── RA ĐỒNG ─────────
function field(c, t) {
  if (t < s('a2') - .2) {
    const v = camera(t, [[0, 0, 950, 1.12]]); v.x = 260 * (t - SC.field.s); S.forest(c, v, t);
    cam(c, v, 1, c => { at(c, v.x - 10, 1250, {}, c => C.tiger(c, { t, ph: t * 6, walk: 1, mood: 'happy', ly: -.2, hr: sin(t * 3) * .05 })); for (let i = 0; i < 5; i++) { const u = (t * .9 + i * .23) % 1; S.star(c, v.x - 190 + i * 88, 890 + (i % 2) * 130, 30 * sin(u * PI), K.cream, 0, 4, .28, 5); } });
    return S.forestFg(c, v, t);
  }
  const bx = 760 + (t - s('a2')) * 62, inA4 = t > s('a4') - .35;
  if (!inA4) {
    const a3 = s('a3') - .2, v = camera(t, [[0, 850, 1000, .8], [a3, bx - 165, 975, .93, .7]]);
    S.field(c, v, t, { sx: 240 });
    cam(c, v, 1, c => {
      const ph = t * 5.2; S.rock(c, 1980, G - 90, .7);
      at(c, bx, G + 26, {}, c => C.buffalo(c, { t, ph, walk: 1, mood: 'sad', lx: .7, hy: 14 + sin(ph) * 7 }));
      const fx = bx - 505, up = on(t, 'a3', .3) ? 1 : 0; S.plow(c, fx + 72, G - 205, bx - 170, G - 250);
      at(c, fx, G + 34, {}, c => C.farmer(c, { t, ph, walk: .9, lean: .16, m: M('f', t), lx: .8, lh: [84, -196], rh: up ? [90, -390 + sin(t * 9) * 28] : [72, -214], rd: up ? 1 : -1, lfront: false, prop: up ? c => line(c, [[90, -240 + sin(t * 9) * 28], [150, -330 + sin(t * 9) * 40], [225, -345 + sin(t * 9) * 70]], 9, K.brownD) : null }));
      for (let i = 0; i < 3; i++) { const u = (t * 1.3 + i / 3) % 1; S.sweat(c, bx + 130 - i * 34, G - 470 - 70 * u, .9 * (1 - u)); }
      const pk = eo(seg(t, s('a2') + 1, s('a2') + 1.6)); { at(c, 170, G + 40 - 150 * pk, { s: .8 }, c => C.tigerHead(c, { t, mood: 'wow', lx: 1, stripe: 0 })); S.bush(c, 170, G + 90, 1.0, t); }
    });
    S.fieldFg(c, v, t);
  } else {
    const v = camera(t, [[0, 200, 940, 1.0]]); S.field(c, v, t, { sx: 330 }); S.fieldFg(c, v, t);
    const th = t > LN.a4.w[7][1], r = eo(seg(t, s('a4') - .35, s('a4')));
    at(c, 540, 1080 + 330 * (1 - r) - 60, { s: 1.95, r: th ? .06 : 0 }, c => C.tigerHead(c, { t, m: M('t', t), mood: th ? 'think' : 'wow', lx: .8, ly: .1 }));
    S.bush(c, 520, 1420, 2.5, t); if (!th) at(c, 850, 620, { s: pop(t, Q.wow), r: .15 }, c => text(c, '!?', 0, 0, 190, { fill: K.red, sc: K.white, stroke: 34 }));
  }
}

// ───────── HỔ GẶP TRÂU ─────────
function meet(c, t) {
  const tx = lerp(-330, 320, seg(t, s('b1') + 1.0, e('b1') + .15)), arr = t > e('b1') + .15, graze = 1 - eio(seg(t, s('b2') + .1, s('b2') + .6));
  const v = camera(t, [[0, 900, 975, .84], [s('b1') + 1.6, 560, 970, .92, 1.6], [s('b2') - .1, 560, 930, 1.12], [s('b3') - .15, 850, 915, 1.22, 0], [s('b4') - .15, 500, 900, 1.42, 0], [s('b5') - .15, 610, 690, 1.0, .7], [s('b6') - .2, 850, 915, 1.24, 0]]);
  S.field(c, v, t, { sx: 330, sy: 300 });
  cam(c, v, 1, c => {
    const gone = seg(t, SC.meet.s, s('b1') + 2.6); if (gone < 1) at(c, lerp(1150, 2150, gone), G - 10, {}, c => C.farmer(c, { t, ph: t * 8, walk: 1, lx: .8 }));
    const bl = on(t, 'b3') || on(t, 'b6');
    at(c, 1080, G + 14, { flip: true }, c => { C.buffalo(c, { t, mood: graze > .5 ? 'calm' : on(t, 'b6') ? '' : 'calm', m: M('b', t), hy: graze * 215, hr: graze * .15 + (bl ? sin(t * 4) * .04 : 0), hx: graze * 24, lx: .8 }); });
    if (graze > .3) { S.tuft(c, 800, G + 20, 1.1, t); S.tuft(c, 860, G + 26, .9, t); }
    const th = t > s('b5') - .15 && t < s('b6') - .2;
    at(c, tx, G + 36, {}, c => C.tiger(c, { t, ph: (arr ? 0 : t * 7), walk: arr ? 0 : .8, crouch: arr ? 0 : 1, m: M('t', t), mood: th ? 'think' : on(t, 'b4') ? 'wow' : arr ? '' : 'happy', lx: th ? .2 : .9, ly: th ? -1 : 0, hr: th ? -.08 : on(t, 'b4') ? sin(t * 5) * .07 : 0 }));
    if (th) {
      S.bubble(c, 640, 330, 330, 215, seg(t, s('b5') - .1, s('b5') + .4), 520, 740);
      const it = [[Q.fish, c => S.fish(c, 0, 0, 1.25, t)], [Q.hat, c => at(c, 0, 60, { s: 1.5, r: sin(t * 5) * .1 }, c => C.hat(c))], [Q.banana, c => S.bananaFruit(c, 0, -20, 1.15, sin(t * 5) * .1)]];
      const cur = it.filter(q => t > q[0] - .1).pop();
      if (cur) at(c, 640, 330, { s: pop(t, cur[0] - .1) }, cur[1]); else at(c, 640, 330, { s: pop(t, s('b5') + .3) }, c => text(c, 'TRÍ KHÔN?', 0, 26, 78, { fill: K.red, stroke: 0 }));
      if (t > Q.banana + .5) at(c, 890, 210, { s: pop(t, Q.banana + .5), r: .15 }, c => text(c, '???', 0, 0, 110, { fill: K.yellow }));
    }
  });
  S.fieldFg(c, v, t);
}

// ───────── HỎI TRÍ KHÔN ─────────
function ask(c, t) {
  const walkIn = seg(t, SC.ask.s, Q.leap + .1), lp = seg(t, Q.leap, Q.land), landed = t >= Q.land;
  const back7 = eio(seg(t, Q.buf7 - .1, Q.buf7 + .5)) * (1 - eio(seg(t, e('c7') - .5, e('c7'))));
  let v;
  if (t > s('c7') - .15 && t < s('c8') - .2) { v = camera(t, [[0, 1240, 915, 1.3]]); v.x = lerp(v.x, 330, back7); }
  else v = camera(t, [[0, 1180, 975, .84], [Q.leap - .1, 1040, 950, .95, .5], [s('c2') - .1, 1300, 880, 1.55, 0], [s('c3') - .15, 1080, 930, 1.12, 0], [s('c4') - .15, 1300, 830, 1.42, 0], [s('c5') - .1, 1300, 905, 1.5, .4], [s('c6') - .12, 1000, 905, 1.42, 0], [s('c8') - .2, 900, 890, 1.35, 0], [s('c9') - .15, 1385, 930, 1.12, 0], [s('c10') - .1, 1000, 900, 1.2, .35]]);
  shake(v, t, Q.land, 30); if (on(t, 'c6', 0)) { v.x += sin(t * 60) * 4 * M('t', t); }
  S.field(c, v, t, { sx: 330 });
  cam(c, v, 1, c => {
    at(c, 130, G - 20, { s: .95 }, c => C.buffalo(c, { t, mood: back7 > .3 ? 'wow' : 'calm', lx: 1, m: back7 > .5 ? .5 : 0, hr: back7 > .3 ? sin(t * 26) * .03 : 0 }));
    // bác nông dân
    const F = { t, m: M('f', t), lx: .7 }; let fx = lerp(1950, 1290, walkIn), sc = 1;
    if (!landed) Object.assign(F, { ph: t * 8, walk: walkIn < 1 ? 1 : 0 });
    else if (t < s('c4') - .15) { const j = abs(sin(seg(t, Q.land, Q.land + .5) * PI)); fx = 1290 + 50 * seg(t, Q.land, Q.land + .4); const h = t < s('c3') ? 78 * eo(seg(t, Q.land, Q.land + .3)) : 78 * (1 - eo(seg(t, s('c3'), s('c3') + .5))); Object.assign(F, { mood: 'scared', tremble: 1, hatY: h, hy: -j * 16, lh: [-92, -340], rh: [92, -340], m: max(F.m, t < s('c2') ? .8 : .15) }); }
    else if (t < s('c5') - .1) { const id = t > Q.idea; fx = 1310; Object.assign(F, id ? { mood: 'sly', rh: [104, -372], rd: 1, lh: [-84, -176] } : { mood: 'scared', tremble: .7, rh: [40, -290], rd: 1, lh: [-40, -250], ld: 1, ly: -.6 }); }
    else if (t < s('c7') - .15) { fx = 1340; const sh = on(t, 'c5', .2); Object.assign(F, { mood: sh ? 'wink' : 'sly', lh: [-150, sh ? -270 : -200], rh: [150, sh ? -270 : -200], ld: 1, rd: -1, hr: sin(t * 4) * .06 }); }
    else if (t < s('c9') - .15) { fx = 1310; Object.assign(F, { mood: t < s('c8') ? '' : 'sly', rh: t < s('c8') ? [160, -300] : [84, -176], rd: 1 }); }
    else { fx = 1270; Object.assign(F, { mood: 'sly', lh: [-164, -300], ld: -1, rh: [96, -215], prop: c => { for (let i = 0; i < 3; i++) { c.beginPath(); c.ellipse(96, -32 + i * 8, 32, 44, .2, 0, TAU); c.strokeStyle = K.ink; c.lineWidth = 20; c.stroke(); c.strokeStyle = '#d9b36a'; c.lineWidth = 9; c.stroke(); } } }); }
    const drawF = () => at(c, fx, G + 22, { flip: true }, c => C.farmer(c, F));
    // hổ
    const up = t > s('c8') - .2 && t < s('c9') - .15, hop = t > s('c10') - .15;
    drawF();
    if (up) at(c, 900, G + 40, {}, c => C.tigerUp(c, { t, m: M('t', t), mood: 'think', arms: 'chin', lx: .3, ly: -.7, hr: .06 }));
    else if (hop) at(c, 960, G + 40 - abs(sin((t - s('c10')) * 8)) * 60, {}, c => C.tigerUp(c, { t, m: M('t', t), mood: 'happy', arms: 'up', lx: .5 }));
    else if (t > Q.leap) at(c, lerp(420, 780, eo(lp)), G + 40 - sin(lp * PI) * 270, { r: lp < 1 ? lerp(-.35, .15, lp) : 0, sy: landed ? 1 - .16 * sin(seg(t, Q.land, Q.land + .25) * PI) : 1 }, c => C.tiger(c, { t, ph: lp * 3, run: landed ? 0 : 1, m: landed ? M('t', t) : .9, mood: on(t, 'c6', .2) ? 'angry' : t < s('c3') - .1 ? 'angry' : on(t, 'c3', .3) ? 'happy' : '', lx: .9, hr: on(t, 'c3') ? sin(t * 4) * .05 : 0 }));
    if (landed) S.puff(c, 780, G + 40, seg(t, Q.land, Q.land + .7), 1.6, 9);
    if (t > s('c4') - .15 && t < s('c5') - .1) { if (t < Q.idea) for (let i = 0; i < 4; i++) { const u = (t * 1.4 + i / 4) % 1; S.sweat(c, 1310 + (i & 1 ? 92 : -92), 830 + u * 130, 1.1 * (1 - u * .5)); } else at(c, 1310, 612, { s: pop(t, Q.idea) }, c => S.lamp(c, 0, 0, .95, t)); }
    if (t > Q.land && t < s('c3') - .15) S.boom(c, 'GRỪ!', t < s('c2') ? 960 : 1300, t < s('c2') ? 640 : 5000, 150, seg(t, Q.land, Q.land + .3), { fill: K.red });
    if (on(t, 'c8', .3)) at(c, 1080, 690, { s: pop(t, s('c8')), r: .1 }, c => text(c, '?', 0, 0, 190, { fill: K.yellow }));
  });
  S.fieldFg(c, v, t);
}

// ───────── TRÓI HỔ ─────────
const ROPE = [-112, -165, -218, -270];
const loops = (c, n, t, burn = 0) => ROPE.forEach((y, i) => { const u = clamp(n - i); if (u <= 0) return; const hw = 116 - i * 5, p = []; for (let k = 0; k <= 10; k++) { const q = lerp(-1, -1 + 2 * u, k / 10); p.push([q * hw, y + 20 * (1 - q * q) + (i & 1 ? 1 : -1) * q * 9]); } S.rope(c, p, 19); if (burn > 0) for (let k = 1 + (i & 1); k < 10; k += 4) S.flame(c, p[k][0], p[k][1] + 8, 84 * burn, t + k + i, k + i); });
const tied = (c, t, o = {}) => at(c, 1500, G + 30, {}, c => C.tigerUp(c, { t, arms: 'tied', m: M('t', t), between: c => loops(c, o.n ?? 4, t, o.burn), ...o }));
function tie(c, t) {
  const orbit = t < s('d2') - .2; let v = camera(t, [[0, 1500, 950, 1.0], [s('d2') - .2, 1400, 930, 1.18, .4], [s('d3') - .1, 1500, 890, 1.5, 0], [s('d4') - .25, 1510, 965, .98, 0], [Q.lit - .15, 1450, 960, 1.12, .7]]);
  if (t > s('d5') - .2) { // câu nói để đời
    const k2 = t > Q.k2; S.rays(c, k2 ? K.red : K.yellow, k2 ? '#b23422' : '#e39a22', t * 2.4); const hit = k2 ? Q.k2 : Q.k1;
    at(c, 540 + sin(t * 70) * 7 * (1 - seg(t, hit, hit + .35)), 1500 - abs(sin(t * 9)) * 16, { s: 2.1 + .12 * (1 - seg(t, hit, hit + .3)) }, c => C.farmer(c, { t, m: M('f', t), mood: 'laugh', rh: [56, -372], rd: 1, lh: k2 ? [-140, -380] : [-86, -176], hr: sin(t * 5) * .07 }));
    at(c, 540, 330, { s: pop(t, hit, .25), r: -.03 }, c => { text(c, 'TRÍ KHÔN', 0, 0, 150, { fill: K.white, stroke: 34, maxW: 920 }); text(c, 'CỦA TA ĐÂY!', 0, 142, 118, { fill: k2 ? K.yellow : K.red, sc: k2 ? K.ink : K.white, stroke: 30, maxW: 920 }); }); return;
  }
  if (t > Q.tight && orbit) shake(v, t, Q.tight, 12, .3);
  S.field(c, v, t, { sx: 60 });
  cam(c, v, 1, c => {
    let n = orbit ? seg(t, Q.loop1 - .3, Q.loop2) + seg(t, Q.loop2, Q.loop3) + seg(t, Q.loop3, Q.tight) + seg(t, Q.tight, Q.tight + .2) : 4;
    const mood = orbit ? (n > 3 ? 'wow' : 'happy') : on(t, 'd3', .2) ? 'proud' : t > Q.lit ? 'wow' : 'happy';
    const a = n * TAU - .3, spin = orbit && t < Q.tight; let fx, fg, F = { t, m: M('f', t) };
    if (spin) { fx = 1500 + cos(a) * 290; fg = sin(a) > -.05; Object.assign(F, { ph: t * 15, run: .8, mood: 'sly', lh: [80, -230], rh: [90, -250] }); }
    else if (t < s('d4') - .25) { fx = 1235; fg = true; Object.assign(F, { mood: 'sly', lean: -.22 - .05 * sin(t * 14), rh: [140, -240], lh: [120, -215], lx: .8 }); }
    else { const w = seg(t, s('d4') - .1, Q.straw + .3), thr = t > Q.straw && t < Q.lit; fx = lerp(1010, 1240, w); fg = true;
      Object.assign(F, { ph: t * 10, walk: w < 1 ? 1 : 0, mood: t > Q.laugh ? 'laugh' : 'sly', m: t > Q.laugh ? .5 + .4 * sin(t * 18) : 0, lx: .7, rh: t > Q.lit ? [130, -190] : [110, -240 + (thr ? sin(t * 13) * 46 : 0)], lh: [100, -220 + (thr ? sin(t * 13) * 46 : 0)],
        prop: t < Q.lit ? c => S.straw(c, 116, -64 + (thr ? sin(t * 13) * 40 : 0), .55) : c => { limb(c, [[118, -52], [200, -14]], 13, K.brown, 5); S.flame(c, 204, -6, 78, t); } }); }
    const drawF = () => at(c, fx, G + (spin ? 20 + sin(a) * 46 : 34), { flip: spin ? sin(a) > 0 : false }, c => C.farmer(c, F));
    if (!fg) drawF(); tied(c, t, { n, mood, sq: t > Q.tight ? 1 : 0, lx: spin ? cos(a) * .9 : -.5, shake: t > Q.tight && t < Q.tight + .3 ? 6 : 0 });
    if (t > s('d4')) { const g = seg(t, Q.straw, Q.lit); [[-150, .7], [140, .75], [-10, .9]].forEach(([x, q], i) => { const u = pop(t, lerp(Q.straw, Q.lit, i / 3), .3); if (u > 0) S.straw(c, 1500 + x, G + 66 + i * 6, q * u); }); if (t > Q.lit) S.fire(c, 1490, G + 60, 330, 150, t, 6, eo(seg(t, Q.lit + .2, s('d5')))); }
    if (fg) { if (!orbit && t < s('d4') - .25) S.rope(c, [[1235 + 130, G - 205], [1400, G - 190], [1440, G - 160]], 17); drawF(); }
    if (t > Q.tight && t < s('d2') - .1) S.boom(c, 'CHẶT!', 1500, 690, 130, seg(t, Q.tight, Q.tight + .3));
  });
  S.fieldFg(c, v, t);
}

// ───────── CHÁY & CƯỜI ─────────
const bTooth = (t, i) => { const u = t - Q.bonk, vx = -260 + i * 130 + rnd(i) * 60, x = 560 + vx * min(u, 1.15), g = 1900, vy = 820 + rnd(i + .4) * 260; let y = -vy * u + g * u * u / 2 - 90; if (y > 20) y = 20 - abs(sin((u - 1) * 7)) * 34 * max(0, 1.6 - u); return [x, G + 20 + min(20, y), u * (6 + i) * (y >= 20 ? 0 : 1)]; };
function fire(c, t) {
  if (t < s('e3') - .2) {
    const c2 = t > s('e2') - .1, v = camera(t, [[0, 1500, 935, 1.12], [s('e2') - .1, 1500, 880, 1.6, 0]]); v.x += sin(t * 47) * (c2 ? 7 : 3); S.field(c, v, t, { warm: true, sx: 60 });
    cam(c, v, 1, c => {
      S.smoke(c, 1500, 960, t, 8, '#8d8478', 760, 220); S.fire(c, 1500, G + 40, 400, 330, t + 3, 7);
      tied(c, t, { mood: 'hot', burn: eo(seg(t, SC.fire.s, s('e2'))), shake: 7, m: max(M('t', t), c2 ? .35 : .5 + .4 * sin(t * 11)), hr: sin(t * 17) * .09 });
      S.straw(c, 1390, G + 72, .7); S.straw(c, 1630, G + 72, .7); S.fire(c, 1500, G + 88, 430, 190, t, 8);
      for (let i = 0; i < 5; i++) { const u = (t * 1.5 + i / 5) % 1; S.sweat(c, 1500 + (i - 2) * 90 + (i - 2) * 50 * u, 700 - 120 * sin(u * PI), 1.1); }
      if (c2) [-1, 1, 0].forEach((q, i) => { const w = LN.e2.w[min(i, 2)][1]; if (t > w && (i === 2 || t < LN.e2.w[2][1])) S.boom(c, i < 2 ? 'NÓNG!' : 'NÓNG QUÁ!!!', 1500 + q * 150, i < 2 ? 610 - i * 10 : 545, i < 2 ? 84 : 108, seg(t, w, w + .25), { maxW: i < 2 ? 270 : 540, r: i < 2 ? q * .12 : -.05, fill: i < 2 ? K.yellow : K.red, sc: i < 2 ? K.ink : K.white }); });
      for (let i = 0; i < 12; i++) { const u = (t * .7 + rnd(i)) % 1; P(c, i % 2 ? K.yellow : K.red, 4, ell(1260 + rnd(i + .5) * 480 + sin(u * 9 + i) * 24, G - u * 780, 8 * (1 - u) + 2)); }
    }); return S.fieldFg(c, v, t);
  }
  const e5 = s('e5') - .15, post = t > s('e6') - .25, hit = t > Q.bonk;
  const v = camera(t, [[0, 960, 945, 1.0], [s('e4') - .1, 900, 930, 1.12, .4], [e5, 650, 940, 1.06, 0], [s('e6') - .25, 560, 930, 1.45, 0]]); shake(v, t, Q.bonk, 44, .6);
  S.field(c, v, t, { warm: true, sx: 330 });
  cam(c, v, 1, c => {
    S.smoke(c, 1500, 860, t, 6, '#8d8478', 600, 160); at(c, 1500, 0, {}, c => {}); if (!post && t < e5) { S.fire(c, 1500, G + 40, 300, 260, t, 5); tied(c, t, { mood: 'hot', burn: 1, shake: 6, m: .7 }); S.fire(c, 1500, G + 80, 380, 170, t + 2, 7); }
    const la = .55 + .45 * abs(sin(t * 12));
    if (t < e5) {
      const r = seg(t, Q.roll + .35, Q.roll + .95), x = 900 + sin(t * 3.2) * 70 * r, rot = r * PI + (r >= 1 ? sin(t * 6.5) * .5 : 0);
      if (r <= 0) at(c, x, G + 20, {}, c => C.buffalo(c, { t, mood: 'laugh', m: la, hr: sin(t * 11) * .12, hy: sin(t * 22) * 9 }));
      else at(c, x, G - lerp(190, 120, r), { r: -rot }, c => { c.translate(0, 230); C.buffalo(c, { t, mood: 'laugh', m: la, kick: r, hr: sin(t * 11) * .14, hy: 60 * r }); });
      if (r >= 1) S.puff(c, x, G + 40, (t * 1.6) % 1, 1.7, 9);
      if (t > s('e4') - .1) for (let i = 0; i < 6; i++) { const w = s('e4') + i * .32, u = t - w; if (u > 0) at(c, 640 + (i * 197) % 540, 760 - (i % 3) * 110 - u * 60, { s: pop(t, w, .2), r: (i % 2 ? 1 : -1) * .14 }, c => text(c, 'HÁ!', 0, 0, 92 + (i % 3) * 26, { fill: [K.yellow, K.white, '#ffd9a0'][i % 3] })); }
    } else {
      S.rock(c, 500, G + 44, 1.15);
      const sw = t < Q.bonk - .3 ? -26 + sin(t * 9) * 22 : t < Q.bonk ? lerp(-60, 218, ei(seg(t, Q.bonk - .3, Q.bonk))) : post ? lerp(218, 10, eo(seg(t, s('e6') - .25, s('e6') + .2))) : 218 - 26 * sin(seg(t, Q.bonk, Q.bonk + .2) * PI);
      at(c, 770, G + 22, { flip: true }, c => C.buffalo(c, { t, mood: hit ? 'dizzy' : 'laugh', m: hit ? (post ? .72 + .1 * sin(t * 5) : .55) : la, teeth: !hit, hy: sw, hr: hit && post ? sin(t * 5) * .13 : t < Q.bonk - .3 ? sin(t * 9) * .12 : 0, lx: 0 }));
      if (hit) {
        const u = seg(t, Q.bonk, Q.bonk + .5); if (u < 1) for (let i = 0; i < 10; i++) { const a = i * TAU / 10; S.star(c, 540 + cos(a) * 330 * eo(u), G - 110 + sin(a) * 250 * eo(u), 46 * (1 - u), i % 2 ? K.yellow : K.white, u * 4); }
        if (!post) S.boom(c, 'CỐP!!!', 640, 650, 190, seg(t, Q.bonk, Q.bonk + .2), { burst: 1.75, r: -.1 });
        for (let i = 0; i < 5; i++) { const [x, y, r] = bTooth(t, i); S.tooth(c, x, y, r, .95); }
        if (post) for (let i = 0; i < 4; i++) { const a = t * 4 + i * TAU / 4; S.star(c, 542 + cos(a) * 170, 700 + sin(a) * 36, 30, K.yellow, a); }
      }
    }
  });
  S.fieldFg(c, v, t);
  if (hit && t < Q.bonk + .09) { c.fillStyle = K.white; c.fillRect(0, 0, W, H); }
}

// ───────── THOÁT THÂN, HÓA VẰN ─────────
const mix = (a, b, u) => { const h = q => [1, 3, 5].map(i => parseInt(q.slice(i, i + 2), 16)), A = h(a), B = h(b); return '#' + A.map((x, i) => Math.round(lerp(x, B[i], u)).toString(16).padStart(2, '0')).join(''); };
function escape(c, t) {
  const EMB = '#c43a17';
  if (t < Q.forest - .1) {
    const run = t > Q.bolt - .35, x = 1500 + max(0, t - Q.bolt + .35) * 780, v = camera(t, [[0, 1500, 930, 1.12]]); if (run) v.x = lerp(1500, x + 40, eo(seg(t, Q.bolt - .35, Q.bolt + .6))); shake(v, t, Q.snap, 24);
    S.field(c, v, t, { warm: true, sx: 60 });
    cam(c, v, 1, c => {
      S.smoke(c, 1500, 960, t, 7, '#8d8478', 700, 200); S.fire(c, 1500, G + 40, 360, 240, t + 3, 6);
      const sn = t > Q.snap;
      if (!run) tied(c, t, { n: sn ? 0 : 4, burn: 1, mood: 'hot', shake: 8, m: .6 + .3 * sin(t * 13), arms: sn ? 'up' : 'tied', stripe: sn ? 1 : 0, sc: EMB });
      else { const u = seg(t, Q.bolt - .35, Q.bolt); at(c, x, G + 40 - sin(u * PI) * 190, { r: u < 1 ? -.2 * sin(u * PI) : 0 }, c => C.tiger(c, { t, ph: t * 15, run: 1, stripe: 1, sc: EMB, mood: 'hot', m: .8, lx: .9 })); for (let i = 0; i < 9; i++) { const q = (t * 1.7 + i / 9) % 1, px = x - 170 - q * 520; c.save(); c.globalAlpha = 1 - q; P(c, i % 2 ? '#cfc5b2' : '#8d8478', 6, ell(px, G - 250 - q * 130 + sin(i * 3 + t * 5) * 30, 22 + q * 50)); c.restore(); S.puff(c, x - 200 - i * 60, G + 40, (t * 2 + i / 9) % 1, .5, 4); } }
      S.fire(c, 1500, G + 88, 400, 160, t, 7);
      if (sn) { const u = t - Q.snap; for (let i = 0; i < 9; i++) at(c, 1500 + (i - 4) * 260 * u, G - 170 - 620 * u + 1100 * u * u, { r: u * (5 + i) * (i & 1 ? 1 : -1) }, c => S.rope(c, [[-36, 0], [0, 12], [36, 0]], 17)); if (!run) S.boom(c, 'PHỰT!', 1500, 610, 150, seg(t, Q.snap, Q.snap + .2)); }
    }); return S.fieldFg(c, v, t);
  }
  const still = t > s('g2') - .3;
  if (!still) { const v = camera(t, [[0, 0, 950, 1.0]]); v.x = (t - Q.forest) * 900; S.forest(c, v, t, { night: true }); cam(c, v, 1, c => { const ox = lerp(-300, 260, seg(t, Q.forest, s('g2') - .3)); at(c, v.x + ox, 1262, {}, c => C.tiger(c, { t, ph: t * 15, run: 1, stripe: 1, sc: EMB, mood: 'hot', m: .7, lx: .9 })); for (let i = 0; i < 7; i++) { const q = (t * 1.7 + i / 7) % 1; c.save(); c.globalAlpha = 1 - q; P(c, '#cfc5b2', 6, ell(v.x + ox - 190 - q * 420, 1010 - q * 110, 20 + q * 46)); c.restore(); } }); return S.forestFg(c, v, t, { night: true }); }
  const v = camera(t, [[0, 0, 890, 1.35], [Q.mark - .1, 0, 960, 1.72, 1], [Q.black - .1, 0, 895, 1.42, .4]]), col = mix(EMB, K.ink, eio(seg(t, Q.mark, Q.black + .1))), sad = t > Q.black + .3; shake(v, t, Q.black, 16, .3);
  S.forest(c, v, t, { night: true });
  cam(c, v, 1, c => { S.smoke(c, -90, 960, t, 4, '#b9b3a4', 340, 60); S.smoke(c, 90, 1000, t + .4, 4, '#b9b3a4', 340, 60); at(c, 0, 1262, {}, c => C.tigerUp(c, { t, stripe: 1, sc: col, mood: sad ? 'sad' : 'wow', ly: sad ? 0 : 1, lx: sad ? 0 : sin(t * 2.6), arms: sad ? 'down' : 'hip', hy: abs(sin(t * 5)) * 8, m: sad ? 0 : .25 + .2 * sin(t * 9) })); if (t > Q.black) for (let i = 0; i < 9; i++) { const u = seg(t, Q.black, Q.black + .7), a = i * TAU / 9; if (u < 1) S.star(c, cos(a) * (170 + 220 * eo(u)), 960 + sin(a) * (170 + 220 * eo(u)), 32 * (1 - u), K.cream, u * 3, 4, .3); } });
  S.forestFg(c, v, t, { night: true });
}

// ───────── KẾT ─────────
function end(c, t) {
  if (t < Q.buf - .15) {
    const v = camera(t, [[0, 0, 930, 1.0]]); S.forest(c, v, t); cam(c, v, 1, c => { const j = i => abs(sin(t * 5 + i)) * 26; at(c, 0, 1240, { s: 1.12 }, c => C.tigerUp(c, { t, stripe: 1, mood: 'happy', arms: 'hip' })); at(c, -270, 1290 - j(0), { s: .64 }, c => C.tigerUp(c, { t: t + 1, stripe: 1, mood: 'proud', arms: 'up', m: .4 })); at(c, 275, 1290 - j(1.4), { s: .56 }, c => C.tigerUp(c, { t: t + 2, stripe: 1, mood: 'laugh', arms: 'up', m: .5 })); }); return S.forestFg(c, v, t);
  }
  if (t < Q.p1 - .25) {
    const v = camera(t, [[0, 700, 945, 1.0]]); S.field(c, v, t, { noTree: true, sx: 300 }); cam(c, v, 1, c => { const m = .55 + .2 * sin(t * 6); at(c, 640, G, {}, c => C.buffalo(c, { t, m, teeth: false, lx: 0, mood: '', hr: sin(t * 3) * .05 })); at(c, 560, G + 70, { s: .56 }, c => C.buffalo(c, { t: t + 1, m: .6 + .2 * sin(t * 8), teeth: false, mood: 'laugh', hr: sin(t * 5) * .1 })); }); return S.fieldFg(c, v, t);
  }
  if (t < s('k3') - .3) { // ba bức tranh
    c.fillStyle = K.paper; c.fillRect(0, 0, W, H);
    const panel = (y, h, t0, a, b, dir, fn, lab) => { const u = eo(seg(t, t0 - .15, t0 + .25)); if (u <= 0) return; c.save(); c.translate((1 - u) * 1200 * dir, 0); c.beginPath(); c.roundRect(70, y, 940, h, 26); c.save(); c.clip(); S.rays(c, a, b, t, 540, y + h * .6); fn(c); c.restore(); c.beginPath(); c.roundRect(70, y, 940, h, 26); c.strokeStyle = K.ink; c.lineWidth = 14; c.stroke(); c.restore(); };
    const z = eio(seg(t, Q.p3 - .1, Q.p3 + .5));
    panel(170, 560, Q.p1 - .1, K.red, '#b23422', -1, c => at(c, 500, 712, { s: 1.0 }, c => C.tiger(c, { t, stripe: 1, mood: 'angry', m: .3 + .3 * sin(t * 7), lx: .2 })));
    panel(770, 560, Q.p2 - .1, K.yellow, '#e39a22', 1, c => at(c, 500, 1318, { s: .93 }, c => C.buffalo(c, { t, teeth: false, mood: '', lx: 0 })));
    if (z > 0) { const y = lerp(1960, 170, z); panel(y, 1160, Q.p3 - .5, K.teal, '#25604f', 0, c => { const id = t > Q.head - .9; at(c, 540, y + 1130, { s: 1.95 }, c => C.farmer(c, { t, mood: id ? 'wink' : '', lx: 0, rh: id ? [58, -378] : [84, -176], rd: id ? 1 : -1 })); if (id) at(c, 850, y + 330, { s: pop(t, Q.head - .9) }, c => S.lamp(c, 0, 0, 1.25, t)); }); }
    return;
  }
  if (t < Q.card) {
    const v = camera(t, [[0, 0, 860, 1.55], [s('k3') + 1, 0, 830, 1.85, 1.6]]); S.forest(c, v, t, { night: true }); const q = t > LN.k3.w[2][1]; cam(c, v, 1, c => at(c, 0, 1290, {}, c => C.tigerUp(c, { t, stripe: 1, mood: q ? 'think' : 'angry', lx: sin(t * 1.4) * .5, arms: 'hip', hr: q ? .09 : 0 }))); S.forestFg(c, v, t, { night: true }); head2(c, 'NẾU GẶP HỔ', 'BẠN NÓI GÌ?', t, s('k3') + .1); return;
  }
  S.rays(c, K.red, '#b23422', t); const k = pop(t, Q.card, .4);
  at(c, 540, 1520, { s: 1.35 }, c => C.farmer(c, { t, mood: 'laugh', m: .4 + .3 * sin(t * 9), lh: [-120, -400 + sin(t * 9) * 26], rh: [84, -176] })); at(c, 190, 1540, { s: 1.12 }, c => C.tigerUp(c, { t, stripe: 1, mood: 'happy', arms: 'hip', lx: .5 })); at(c, 890, 1290, { s: 1.12, r: sin(t * 3) * .05 }, c => C.buffaloHead(c, { t, m: .5, teeth: false, lx: -.6 }));
  at(c, 540, 420, { s: k, r: -.02 }, c => { text(c, 'THEO DÕI', 0, 0, 160, { fill: K.yellow, stroke: 38, maxW: 920 }); text(c, 'NGHE CHUYỆN SAU NHÉ!', 0, 120, 78, { fill: K.white, stroke: 26, maxW: 900 }); });
}

// ───────── PHỤ ĐỀ, CHUYỂN CẢNH ─────────
const HI = { n: K.yellow, f: '#ffb27a', t: '#ffc531', b: '#b9d7ff' };
function captions(c, t) {
  const q = T.caps.find(q => t >= q.s - .03 && t < q.e); if (!q) return;
  const size = 66; c.font = `${size}px BVX`; const sp = c.measureText(' ').width, ws = q.w.map(w => c.measureText(w[0]).width), tot = ws.reduce((a, b) => a + b + sp, -sp);
  let rows = [[0, q.w.length]]; if (tot > 800) { let best = 1, bd = 1e9; for (let i = 1; i < q.w.length; i++) { const a = ws.slice(0, i).reduce((x, y) => x + y + sp, -sp), d = abs(a - (tot - a)) + (q.w[i][2] ? 900 : 0); if (d < bd) { bd = d; best = i; } } rows = [[0, best], [best, q.w.length]]; }
  const k = lerp(.9, 1, back(seg(t, q.s - .03, q.s + .14)));
  at(c, 540, 1452, { s: k }, c => { rows.forEach(([a, b], r) => { const wd = ws.slice(a, b).reduce((x, y) => x + y + sp, -sp), f = min(1, 860 / wd); at(c, 0, (r - (rows.length - 1) / 2) * 88 + 22, { s: f }, c => { let x = -wd / 2; for (const pass of [0, 1]) { x = -wd / 2; for (let i = a; i < b; i++) { const st = q.w[i][1], en = i + 1 < q.w.length ? q.w[i + 1][1] : q.e, act = t >= st - .03 && t < en - .03; if (!pass) { c.font = `${size}px BVX`; c.textAlign = 'left'; c.strokeStyle = K.ink; c.lineWidth = 22; c.strokeText(q.w[i][0], x, 0); } else { c.fillStyle = act ? HI[q.sp] : K.white; c.fillText(q.w[i][0], x, act ? -4 : 0); } x += ws[i] + sp; } } }); }); });
}
const CUTS = Object.values(SC).slice(1).map(x => x.s);
function wipe(c, t) { for (const q of CUTS) { const u = (t - q + .3) / .6; if (u > 0 && u < 1) [K.red, K.yellow, K.teal].forEach((col, i) => { const w = clamp(u * 1.35 - i * .12, 0, 1.2), x = lerp(-1700, 1900, eio(clamp(w))); P(c, col, 10, c => { const a = x - 760 + i * 0, b = 1320 - i * 180; c.moveTo(a, -20); c.lineTo(a + b, -20); c.lineTo(a + b - 330, H + 20); c.lineTo(a - 330, H + 20); c.closePath(); }); }); } }
const FN = { hook, title, field, meet, ask, tie, fire, escape, end };
function frame(c, t) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.lineJoin = c.lineCap = 'round'; let id = 'hook'; for (const k in SC) if (t >= SC[k].s) id = k;
  c.save(); FN[id](c, t); c.restore(); wipe(c, t); paper(c); captions(c, t);
}
module.exports = { frame, T };

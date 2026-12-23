// Nhân vật: hổ, trâu, bác nông dân. Gốc toạ độ ở giữa hai bàn chân, mặt quay sang phải.
const { K, TAU, sin, cos, abs, max, min, PI, clamp, lerp, rnd, at, P, blob, sym, curve, line, limb, ell, ik, wedge } = require('./lib');

const blink = (t, s = 0) => ((t * .29 + s * .37) % 1) < .035 ? .08 : 1;
function eye(c, x, y, rx, ry, { lx = 0, ly = 0, open = 1, pr = .48, lid = 0, tilt = 0, col = K.white } = {}) {
  if (open < .2) return line(c, [[x - rx, y + 2], [x, y + ry * .35], [x + rx, y + 2]], 8);
  c.save(); c.beginPath(); c.ellipse(x, y, rx, ry * open, 0, 0, TAU); c.fillStyle = col; c.fill(); c.clip();
  P(c, K.ink, 0, ell(x + lx * rx * .42, y + ly * ry * .4, rx * pr, rx * pr * 1.15));
  P(c, K.white, 0, ell(x + lx * rx * .42 + rx * .16, y + ly * ry * .4 - rx * .2, rx * .15));
  if (lid) at(c, x, y - ry * open, { r: tilt }, c => { c.fillStyle = K.lid || K.goldD; c.fillRect(-rx * 2, -ry * 2, rx * 4, ry * 2 + ry * 2 * open * lid); c.fillStyle = K.ink; c.fillRect(-rx * 2, ry * 2 * open * lid - 3, rx * 4, 6); });
  c.restore(); P(c, null, 7, ell(x, y, rx, ry * open));
}
const smileEye = (c, x, y, r) => line(c, [[x - r, y + r * .35], [x, y - r * .45], [x + r, y + r * .35]], 9);

// o: m miệng 0..1, mood, lx/ly hướng nhìn, stripe 0..1, t
function tigerHead(c, o) {
  const { m = 0, t = 0, mood = '', lx = .3, ly = 0, stripe = 0 } = o, fx = lx * 16, fy = ly * 10;
  const scared = mood === 'hot', wig = scared ? sin(t * 30) * 4 : 0, ear = o.ear || 0;
  for (const s of [-1, 1]) at(c, s * 88, -92 + ear * 12, { r: s * (.12 + ear * .5) }, c => { P(c, K.gold, 9, ell(0, 0, 42, 44)); P(c, K.red, 0, ell(0, 6, 21, 23)); });
  const face = sym([[0, -122], [70, -110], [118, -58], [128, 0], [152, 34], [126, 48], [138, 80], [98, 86], [62, 116 + m * 12], [0, 126 + m * 22]]);
  P(c, K.gold, 9, c => blob(c, face));
  c.save(); c.beginPath(); blob(c, face); c.clip();
  P(c, K.cream, 0, c => { c.ellipse(-104, 78, 58, 42, .4, 0, TAU); c.ellipse(104, 78, 58, 42, -.4, 0, TAU); });
  if (stripe > 0) {
    c.beginPath(); const g = stripe;
    wedge(c, 0, -130, 0, -130 + 74 * g, 22); wedge(c, -36, -126, -26, -126 + 56 * g, 18, 6); wedge(c, 36, -126, 26, -126 + 56 * g, 18, -6);
    for (const s of [-1, 1]) { wedge(c, s * 142, -22, s * (142 - 56 * g), -8, 20, s * 5); wedge(c, s * 156, 28, s * (156 - 62 * g), 28, 20, s * 5); wedge(c, s * 140, 74, s * (140 - 50 * g), 62, 17, s * 5); }
    c.fillStyle = o.sc || K.ink; c.fill();
  }
  c.restore();
  // miệng mở nằm sau mõm
  const mw = 40 + (mood === 'happy' ? 14 : 0) + (scared ? 16 : 0), md = 14 + m * 66;
  if (m > .07) {
    c.save(); c.beginPath(); c.moveTo(-mw + fx, 62 + fy); c.quadraticCurveTo(fx, 78 + fy, mw + fx, 62 + fy); c.bezierCurveTo(mw * .95 + fx, 62 + md + fy, -mw * .95 + fx, 62 + md + fy, -mw + fx, 62 + fy); c.closePath();
    c.fillStyle = K.mouth; c.fill(); c.clip(); P(c, K.tongue, 0, ell(fx, 72 + md * .86 + fy, mw * .62, md * .4)); c.restore();
    P(c, null, 8, c => { c.moveTo(-mw + fx, 62 + fy); c.bezierCurveTo(-mw * .95 + fx, 62 + md + fy, mw * .95 + fx, 62 + md + fy, mw + fx, 62 + fy); });
  }
  P(c, K.cream, 7, c => blob(c, sym([[0, 8], [44, 14], [70, 44], [48, 74], [18, 74], [0, 64]]).map(p => [p[0] + fx, p[1] + fy])));
  if (m > .07) for (const s of [-1, 1]) P(c, K.white, 5, c => { const x = s * 26 + fx; c.moveTo(x - 9, 70 + fy); c.lineTo(x, 94 + fy); c.lineTo(x + 9, 70 + fy); });
  else if (mood === 'happy') line(c, [[-46 + fx, 72 + fy], [-26 + fx, 84 + fy], [fx, 88 + fy], [26 + fx, 84 + fy], [46 + fx, 72 + fy]], 7);
  P(c, K.red, 7, c => blob(c, [[-22 + fx, 8 + fy], [0 + fx, 3 + fy], [22 + fx, 8 + fy], [8 + fx, 30 + fy], [-8 + fx, 30 + fy]]));
  line(c, [[fx, 32 + fy], [fx, 62 + fy]], 6);
  for (const s of [-1, 1]) for (let i = 0; i < 3; i++) P(c, K.ink, 0, ell(s * (32 + i * 13) + fx, 40 + (i % 2) * 13 + fy, 3.6));
  // mắt + mày
  const op = (o.eyes ?? 1) * blink(t, 1), ex = 47;
  if (o.shut) for (const s of [-1, 1]) line(c, [[s * (ex - 22) + fx, -26], [s * ex + fx, -14], [s * (ex + 22) + fx, -30]], 9);
  else if (mood === 'laugh' || mood === 'proud') for (const s of [-1, 1]) smileEye(c, s * ex + fx, -20, 26);
  else { K.lid = K.goldD; for (const s of [-1, 1]) eye(c, s * ex + fx + wig, -22 + fy, 28, scared || mood === 'wow' ? 38 : 32, { lx, ly, open: op, pr: scared ? .28 : .48, lid: mood === 'angry' ? .34 : mood === 'think' ? .3 : 0, tilt: mood === 'angry' ? s * -.32 : 0 }); }
  const bt = { angry: [16, -14], sad: [-14, 14], hot: [-20, 16], wow: [-4, -14], think: [2, 0], happy: [-6, -6] }[mood] || [0, 0];
  for (const s of [-1, 1]) { const k = mood === 'think' && s > 0 ? -18 : 0; line(c, [[s * 24 + fx, -66 + bt[0] + k], [s * 48 + fx, -76 + bt[1] * .6 + k], [s * 72 + fx, -64 + bt[1] + k]], 13); }
}

const bodyT = [[-200, -255], [-150, -322], [-40, -318], [70, -330], [150, -300], [172, -225], [130, -160], [30, -140], [-90, -138], [-178, -165]];
function tail(c, x, y, t, col, stripe = 0, k = 1, sc = K.ink) {
  const p = [[x, y], [x - 70 * k, y + 10 + sin(t * 3) * 8], [x - 118 * k, y - 50 + sin(t * 3 - .6) * 18], [x - 95 * k, y - 125 + sin(t * 3 - 1.2) * 22], [x - 130 * k + sin(t * 3 - 1.6) * 22, y - 178]];
  limb(c, p, 26, col, 7);
  if (stripe > .3) { c.save(); c.setLineDash([13, 24]); line(c, p, 24 * min(1, stripe), sc); c.restore(); }
  P(c, stripe > .3 ? K.ink : K.goldD, 7, ell(p[4][0], p[4][1], 21, 25, -.4));
}
// Hổ đi bốn chân. ph: pha bước; run: phi nước đại; crouch: rón rén
function tiger(c, o) {
  const { t = 0, ph = 0, walk = 0, run = 0, crouch = 0, stripe = 0 } = o;
  const bob = walk * abs(sin(ph)) * 8 + run * sin(ph) * 22 + crouch * -34 - (o.m || 0) * 4, st = 46 * walk + 120 * run, lift = 34 * walk + 60 * run;
  const legs = run ? [[-135, 0], [120, 2.6], [-95, .5], [80, 3.1]] : [[-140, 0], [105, PI], [-95, PI], [60, 0]];
  const leg = (i, col) => {
    const [hx, d] = legs[i], a = ph + d, fx = hx + cos(a) * st, fy = -max(0, sin(a)) * lift;
    const L = ik([hx, -190 - bob], [fx, fy - 26], 92, 88, hx < 0 ? 1 : -1); limb(c, L, 54, col); P(c, col, 0, ell(hx, -200 - bob, 36, 34));
    P(c, col, 7, c => blob(c, [[fx - 26, fy - 38], [fx + 22, fy - 40], [fx + 50, fy - 14], [fx + 38, fy], [fx - 26, fy]]));
    line(c, [[fx + 24, fy - 4], [fx + 22, fy - 16]], 5);
    if (stripe > .2) for (let k = 0; k < 2; k++) { const y = lerp(L[1][1], L[2][1], k * .45 + .1), x = lerp(L[1][0], L[2][0], k * .45 + .1); P(c, o.sc || K.ink, 0, c => { wedge(c, x - 28, y, x - 28 + 44 * stripe, y + 4, 14); }); }
  };
  leg(0, K.goldD); leg(1, K.goldD);
  at(c, 0, -bob, { r: run * sin(ph + .8) * .07 }, c => {
    tail(c, -186, -262, t + run * t * 2, K.gold, stripe, 1, o.sc);
    P(c, K.gold, 9, c => blob(c, bodyT));
    c.save(); c.beginPath(); blob(c, bodyT); c.clip();
    P(c, K.cream, 0, ell(-20, -118, 175, 52));
    if (stripe > 0) {
      c.beginPath();
      [[-165, 60], [-118, 104], [-70, 88], [-22, 112], [26, 92], [74, 106]].forEach(([x, l], i) => wedge(c, x, -345, x + 14 + (i % 2) * 10, -345 + (l + 30) * clamp(stripe * 1.5 - i * .09), 30, 14));
      [[-94, 46], [-46, 54], [2, 48], [50, 50]].forEach(([x, l], i) => wedge(c, x, -120, x - 8, -120 - (l + 24) * clamp(stripe * 1.5 - i * .1), 22, -8));
      c.fillStyle = o.sc || K.ink; c.fill();
    }
    c.restore();
  });
  leg(2, K.gold); leg(3, K.gold);
  at(c, 178 + (o.hx || 0), -352 - bob + crouch * 34 * .2 + (o.hy || 0), { r: (o.hr || 0) + run * sin(ph) * .06, s: 1 + (o.m || 0) * .03 }, c => tigerHead(c, { ...o, ear: o.ear || crouch * .4 }));
}
// Hổ đứng thẳng (bị trói vào gốc cây / nói chuyện trực diện)
function tigerUp(c, o) {
  const { t = 0, stripe = 0, sq = 0 } = o, sh = o.shake ? sin(t * 41) * o.shake : 0;
  at(c, sh, 0, c => {
    tail(c, -86, -70, t, K.gold, stripe, .9, o.sc);
    for (const s of [-1, 1]) P(c, K.gold, 9, c => blob(c, [[s * 20, -96], [s * 88, -100], [s * 106, -30], [s * 118, 0], [s * 28, 0]]));
    const B = sym([[0, -345], [66, -330], [108 - sq * 14, -230], [116 - sq * 10, -130], [84, -62], [0, -50]]);
    P(c, K.gold, 9, c => blob(c, B));
    c.save(); c.beginPath(); blob(c, B); c.clip(); P(c, K.cream, 0, ell(0, -165, 66, 112));
    if (stripe > 0) { c.beginPath(); for (let i = 0; i < 5; i++) for (const s of [-1, 1]) wedge(c, s * 132, -300 + i * 52, s * (132 - 78 * clamp(stripe * 1.5 - i * .1)), -288 + i * 52, 24, s * 6); c.fillStyle = o.sc || K.ink; c.fill(); }
    c.restore();
    const A = o.arms || 'down';
    const arm = s => {
      const h = A === 'tied' ? [s * 82, -96] : A === 'up' ? [s * 196, -400 + sin(t * 16 + s) * 16] : A === 'chin' && s > 0 ? [54, -296] : A === 'hip' ? [s * 98, -140] : [s * 112, -128 + sin(t * 4 + s) * 5];
      const L = ik([s * 84, -285], h, 88, 84, A === 'up' ? -s : s * (A === 'chin' ? 1 : -1)); limb(c, L, 46, K.gold);
      P(c, K.gold, 8, ell(h[0], h[1], 31, 29)); for (const k of [-1, 1]) line(c, [[h[0] + k * 9, h[1] + 12], [h[0] + k * 9, h[1] + 24]], 5);
      if (stripe > .2) P(c, o.sc || K.ink, 0, c => { for (const k of [.35, .75]) { const x = lerp(L[0][0], L[1][0], k), y = lerp(L[0][1], L[1][1], k); wedge(c, x + s * 23, y, x - s * 14 * stripe, y + 3, 13); } });
      P(c, K.gold, 0, ell(s * 80, -292, 29, 24));
    };
    arm(-1); if (A !== 'chin') arm(1);
    if (o.between) o.between(c);
    at(c, o.hx || 0, -418 + (o.hy || 0), { r: o.hr || 0, s: 1 + (o.m || 0) * .03 }, c => tigerHead(c, { lx: 0, ...o }));
    if (A === 'chin') arm(1);
  });
}

// ---------- TRÂU ----------
function horn(c, s) {
  P(c, '#d8c49a', 9, c => { c.moveTo(s * 40, -92); c.bezierCurveTo(s * 120, -84, s * 205, -100, s * 196, -218); c.bezierCurveTo(s * 172, -148, s * 110, -136, s * 34, -132); c.closePath(); });
  for (const k of [.25, .5]) line(c, [[s * (70 + k * 120), -130 - k * 10], [s * (82 + k * 128), -100 - k * 14]], 5);
}
// teeth: true → còn đủ hàm trên
function buffaloHead(c, o) {
  const { m = 0, t = 0, mood = '', lx = .2, ly = 0, teeth = true } = o, fx = lx * 12;
  horn(c, -1); horn(c, 1);
  for (const s of [-1, 1]) at(c, s * 92, -54, { r: s * (.25 + sin(t * 2.2 + s) * .1) }, c => { P(c, K.slate, 8, ell(s * 34, 0, 48, 22)); P(c, K.tongue, 0, ell(s * 36, 2, 28, 9)); });
  const jaw = 118 + m * 70;
  // hàm dưới
  if (m > .05) {
    P(c, K.slateL, 8, c => blob(c, sym([[0, 70], [50, 74], [60, 104 + m * 40], [38, jaw + 24], [0, jaw + 30]]).map(p => [p[0] + fx, p[1]])));
    c.save(); c.beginPath(); blob(c, sym([[0, 80], [44, 84], [50, 104 + m * 34], [30, jaw + 6], [0, jaw + 10]]).map(p => [p[0] + fx, p[1]])); c.fillStyle = K.mouth; c.fill(); c.clip();
    P(c, K.tongue, 0, ell(fx, jaw + 2, 30, 22 * m + 5));
    if (m > .16) for (let i = -2; i < 2; i++) P(c, K.white, 4, c => c.roundRect(fx + i * 17 + 1, jaw - 14 + (abs(i + .5) > 1 ? -5 : 0), 15, 20, 4)); // răng dưới luôn còn
    c.restore();
  }
  const f = sym([[0, -108], [58, -100], [82, -50], [68, 10], [62, 44], [40, 70], [0, 78]]);
  P(c, K.slate, 9, c => blob(c, f));
  P(c, K.slateD, 0, c => blob(c, sym([[0, -100], [30, -94], [22, -62], [0, -44]])));
  for (let i = -2; i <= 2; i++) line(c, [[i * 11, -112], [i * 15 + sin(t * 2) * 2, -84 - abs(i) * -4]], 8);
  if (m > .05) { // răng trên hoặc lợi trống
    if (teeth) for (let i = -2; i < 2; i++) P(c, K.white, 5, c => c.roundRect(fx + i * 20 + 1, 84, 18, 27 + min(8, m * 12), 5));
    else P(c, K.tongue, 5, c => c.roundRect(fx - 42, 84, 84, 15, 7));
  }
  P(c, K.slateL, 8, c => blob(c, sym([[0, 22], [46, 24], [76, 56], [60, 94], [0, 100]]).map(p => [p[0] + fx, p[1]])));
  for (const s of [-1, 1]) P(c, K.ink, 0, ell(s * 30 + fx, 52, 11, 8, s * .5));
  if (m <= .05) line(c, mood === 'sad' ? [[-26 + fx, 84], [fx, 76], [26 + fx, 84]] : [[-30 + fx, 74], [fx, 84], [30 + fx, 74]], 6);
  P(c, null, 7, c => c.arc(fx, 66, 17, .3, PI - .3)); // khuyên mũi
  const ex = 42;
  if (mood === 'laugh') for (const s of [-1, 1]) smileEye(c, s * ex + fx, -28, 22);
  else if (mood === 'dizzy') for (const s of [-1, 1]) { c.beginPath(); for (let i = 0; i < 26; i++) { const a = i * .5 + t * 9, r = i * .95; c[i ? 'lineTo' : 'moveTo'](s * ex + fx + cos(a) * r, -28 + sin(a) * r); } c.strokeStyle = K.white; c.lineWidth = 6; c.stroke(); }
  else { K.lid = K.slateD; for (const s of [-1, 1]) eye(c, s * ex + fx, -28, 21, 25, { lx, ly, open: blink(t, 2), lid: mood === 'calm' ? .36 : 0 }); }
  if (mood === 'sad') for (const s of [-1, 1]) line(c, [[s * 24 + fx, -70], [s * 58 + fx, -56]], 9);
}
const bodyB = [[-262, -250], [-225, -345], [-110, -362], [20, -350], [130, -385], [205, -330], [212, -220], [150, -140], [10, -118], [-150, -122], [-240, -165]];
function buffalo(c, o) {
  const { t = 0, ph = 0, walk = 0, kick = 0 } = o, bob = walk * abs(sin(ph)) * 7;
  const legs = [[-190, 0], [140, PI], [-140, PI], [90, 0]];
  const leg = (i, col) => {
    const [hx, d] = legs[i], a = ph + d;
    const fx = hx + cos(a) * 40 * walk + kick * sin(t * 13 + i * 1.7) * 46, fy = -max(0, sin(a)) * 30 * walk - kick * (24 + 20 * sin(t * 15 + i));
    limb(c, ik([hx, -190 - bob], [fx, fy - 26], 90, 86, hx < 0 ? 1 : -1), 60, col); P(c, col, 0, ell(hx, -200 - bob, 39, 37));
    P(c, K.ink, 6, c => { c.moveTo(fx - 32, fy - 32); c.lineTo(fx + 32, fy - 32); c.lineTo(fx + 40, fy); c.lineTo(fx - 36, fy); c.closePath(); });
  };
  leg(0, K.slateD); leg(1, K.slateD);
  const tw = sin(t * 2.6) * 22; limb(c, [[-250, -300], [-296, -250], [-300 + tw * .5, -180], [-292 + tw, -130]], 13, K.slate, 6); P(c, K.ink, 0, ell(-292 + tw, -112, 15, 28));
  at(c, 0, -bob, c => {
    P(c, K.slate, 9, c => blob(c, bodyB));
    c.save(); c.beginPath(); blob(c, bodyB); c.clip(); P(c, K.slateL, 0, ell(-20, -100, 220, 52)); for (let i = 0; i < 3; i++) line(c, [[-196 + i * 26, -326 + i * 6], [-210 + i * 26, -270], [-190 + i * 26, -226]], 5, K.slateD); c.restore();
    line(c, [[118, -352], [96, -290], [122, -224]], 6, K.slateD);
  });
  leg(2, K.slate); leg(3, K.slate);
  if ((o.hy || 0) > 50) { limb(c, [[150, -290 - bob], [200, -290 + o.hy * .45], [226 + (o.hx || 0), -350 + o.hy]], 96, K.slate, 8); P(c, K.slate, 0, ell(136, -286 - bob, 62, 56)); }
  at(c, 228 + (o.hx || 0), -338 - bob + (o.hy || 0), { r: o.hr || 0 }, c => buffaloHead(c, o));
}

// ---------- BÁC NÔNG DÂN ----------
function hat(c, r = 0) {
  P(c, '#ecd9a4', 8, c => { c.moveTo(-132, 0); c.quadraticCurveTo(-60, -52, 0, -104); c.quadraticCurveTo(60, -52, 132, 0); c.quadraticCurveTo(0, 28, -132, 0); });
  for (const k of [.36, .66]) line(c, [[-132 * k * 1.02, -100 + k * 96], [0, -92 + k * 112], [132 * k * 1.02, -100 + k * 96]], 4, '#b99a5a');
}
function farmerHead(c, o) {
  const { m = 0, t = 0, mood = '', lx = .3, ly = 0 } = o, fx = lx * 12;
  for (const s of [-1, 1]) P(c, K.skin, 7, ell(s * 58, 6, 14, 18));
  P(c, K.skin, 8, c => blob(c, sym([[0, -62], [44, -50], [60, 0], [48, 44], [0, 62 + m * 10]])));
  P(c, 'rgba(201,63,42,.35)', 0, c => { c.ellipse(-36 + fx, 18, 13, 9, 0, 0, TAU); c.ellipse(36 + fx, 18, 13, 9, 0, 0, TAU); });
  const w = mood === 'laugh' ? 30 : mood === 'scared' ? 20 : 19, d = 5 + m * 32;
  if (m > .06) { P(c, K.mouth, 6, c => { c.moveTo(-w + fx, 27); c.quadraticCurveTo(fx, 31, w + fx, 27); c.bezierCurveTo(w + fx, 27 + d * 1.3, -w + fx, 27 + d * 1.3, -w + fx, 27); }); P(c, K.white, 0, c => c.rect(-w * .6 + fx, 29.5, w * 1.2, 6)); }
  else line(c, mood === 'scared' ? [[-18 + fx, 34], [-6 + fx, 28], [6 + fx, 34], [18 + fx, 28]] : mood === 'sly' ? [[-14 + fx, 32], [4 + fx, 36], [24 + fx, 22]] : [[-17 + fx, 28], [fx, 36], [17 + fx, 28]], 6);
  for (const s of [-1, 1]) line(c, [[3 * s + fx, 19], [15 * s + fx, 17], [27 * s + fx, 26]], 7); // ria
  P(c, '#dc9b63', 5, ell(fx + 4 * lx, 5, 11, 9));
  const op = blink(t, 3);
  if (mood === 'laugh') for (const s of [-1, 1]) smileEye(c, s * 23 + fx, -13, 13);
  else if (mood === 'wink') { eye(c, -23 + fx, -14, 13, 16, { lx, ly }); smileEye(c, 24 + fx, -13, 13); }
  else { K.lid = '#d99a62'; const big = mood === 'scared'; for (const s of [-1, 1]) eye(c, s * 23 + fx, -14, big ? 17 : 13, big ? 21 : 16, { lx, ly, open: big ? 1 : op, pr: big ? .3 : .55, lid: mood === 'sly' ? .4 : 0 }); }
  const b = mood === 'scared' ? [-10, 2] : mood === 'sly' ? [6, -4] : [0, 0];
  for (const s of [-1, 1]) line(c, [[s * 12 + fx, -38 + b[0]], [s * 34 + fx, -39 + b[1]]], 8);
}
// o.lh / o.rh: vị trí bàn tay trái / phải; hatY: nón bay lên
function farmer(c, o) {
  const { t = 0, ph = 0, walk = 0, run = 0, lean = 0 } = o, st = walk * 44 + run * 80, bob = (walk + run) * abs(sin(ph)) * 9;
  const trem = o.tremble ? sin(t * 50) * 5 * o.tremble : 0, hip = [0, -162 - bob];
  const leg = (s, d, col) => {
    const a = ph + d, fx = s * 24 * (1 - walk - run) + cos(a) * st, fy = -max(0, sin(a)) * (30 * walk + 54 * run), L = ik([hip[0] + s * 16, hip[1]], [fx, fy - 14], 78, 76, -1);
    limb(c, L, 32, K.skin); limb(c, [L[0], L[1], [lerp(L[1][0], L[2][0], .22), lerp(L[1][1], L[2][1], .22)]], 46, col);
    P(c, K.skin, 7, c => blob(c, [[fx - 20, fy - 22], [fx + 14, fy - 24], [fx + 40, fy - 8], [fx + 34, fy], [fx - 20, fy]]));
  };
  leg(-1, PI, '#263a52'); leg(1, 0, K.indigo);
  at(c, trem + lean * 60, -150 - bob, { r: lean * .5 }, c => {
    const sh = -138, arm = (s, h, col, dir) => { const L = ik([s * 48, sh + 14], [h[0], h[1] + 150], 74, 70, dir); limb(c, L, 27, K.skin); limb(c, [L[0], L[1]], 40, col); P(c, K.skin, 7, ell(L[2][0], L[2][1], 20)); };
    const sw = (walk + run) * 46, lh = o.lh || [-84 + cos(ph) * sw, -176], rh = o.rh || [84 - cos(ph) * sw, -176];
    if (!o.lfront) arm(-1, lh, K.brownD, o.ld ?? (lh[1] < -270 ? -1 : 1));
    P(c, K.brown, 8, c => blob(c, [[-40, sh - 8], [40, sh - 8], [68, sh + 34], [58, -40], [66, 14], [-66, 14], [-58, -40], [-68, sh + 34]]));
    line(c, [[0, sh], [2, -60], [0, 10]], 5); for (let i = 0; i < 3; i++) P(c, K.cream, 4, ell(10, sh + 34 + i * 34, 6));
    P(c, K.red, 7, c => blob(c, [[-64, -30], [64, -30], [64, -8], [-64, -8]]));
    P(c, K.skin, 0, ell(0, sh - 16, 20, 18)); P(c, K.red, 7, c => blob(c, [[-42, sh - 14], [0, sh - 2], [42, sh - 14], [38, sh + 8], [0, sh + 20], [-38, sh + 8]]));
    at(c, o.hx || 0, sh - 72 + (o.hy || 0), { r: (o.hr || 0) - lean * .3 }, c => {
      if (o.hatY) { P(c, K.ink, 0, c => { c.ellipse(0, -30, 58, 40, 0, PI, TAU); }); }
      farmerHead(c, o);
      if (o.hatY) P(c, K.ink, 5, c => { c.moveTo(-56, -22); c.quadraticCurveTo(-60, -76, 0, -76); c.quadraticCurveTo(60, -76, 56, -22); c.quadraticCurveTo(0, -52, -56, -22); });
      at(c, 0, -47 - (o.hatY || 0), { r: (o.hatY || 0) * .004 * sin(t * 9) }, c => hat(c));
    });
    if (o.lfront) arm(-1, lh, K.brown, o.ld ?? (lh[1] < -270 ? -1 : 1));
    if (o.prop) o.prop(c);
    arm(1, rh, K.brown, o.rd ?? (rh[1] < -270 ? 1 : -1));
  });
}
module.exports = { tiger, tigerUp, tigerHead, buffalo, buffaloHead, farmer, farmerHead, hat };

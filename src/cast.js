// The cast. Origin of every character = the point between the feet; ~570 units tall.
const { BLACK, hash, clamp, lerp, L, P, poly, O, Q, R, ink, at, text, sticker, isOut } = require('./ink');
const RED = '#e5383b', WHITE = '#fff', DARK = '#5a1220';
let T = 0; const setTime = t => { T = t; };

function eyes(kind, o) {
  const [lx, ly] = o.look || [0, 0], u = o.uneven || 0, bl = o.noBlink ? 1 : ((T + (o.seed || 0) * 1.7) % 3.1 < .12 ? .12 : 1);
  const X = [-27, 27], rr = [25 + u, 25 - u];
  X.forEach((x, i) => {
    const r = rr[i], y = -8;
    if (kind === 'happy') return ink(Q([x - 18, y + 8], [x, y - 24], [x + 18, y + 8]), { lw: 8, amp: 1 });
    if (kind === 'closed') return ink(Q([x - 18, y - 2], [x, y + 14], [x + 18, y - 2]), { lw: 8, amp: 1 });
    if (kind === 'x') { ink(L(x - 15, y - 15, x + 15, y + 15), { lw: 9, amp: 1 }); return ink(L(x + 15, y - 15, x - 15, y + 15), { lw: 9, amp: 1 }); }
    if (kind === 'spiral') return ink(Array.from({ length: 26 }, (_, k) => { const a = k * .62 + T * 9, q = k; return [x + Math.cos(a) * q, y + Math.sin(a) * q]; }), { lw: 5, amp: .5 });
    if (kind === 'heart') return heart(x, y, 24 + Math.sin(T * 12) * 3);
    if (kind === 'squeeze') { const d = i ? -1 : 1; return ink(P([x - 14 * d, y - 13], [x + 12 * d, y], [x - 14 * d, y + 13]), { lw: 8, amp: 1, sharp: true }); }
    const big = kind === 'wide' ? 1.32 : 1, tw = kind === 'twitch' && i === 1 ? .35 + .5 * hash(Math.floor(T * 16)) : 1;
    const ry = r * big * bl * tw;
    ink(O(x, y, r * big, ry), { fill: WHITE, lw: 7, amp: 1 });
    if (ry > 8) {
      const pr = kind === 'wide' ? 5.5 : 8.5, cross = o.derp ? (i ? 6 : -7) : 0;
      ink(O(x + clamp(lx, -1, 1) * 12 + cross, y + clamp(ly, -1, 1) * 12 * tw, pr), { fill: BLACK, lw: 3, amp: .6 });
    }
    if (kind === 'half') { ink(poly([x - r - 2, y + 1], [x - r + 2, y - r - 4], [x + r - 2, y - r - 4], [x + r + 2, y + 1]), { fill: o.skin || WHITE, c: null, amp: .4 }); ink(L(x - r, y, x + r, y), { lw: 8, amp: .8 }); }
  });
  if (o.brow != null) X.forEach((x, i) => { const s = i ? 1 : -1, b = Array.isArray(o.brow) ? o.brow[i] : o.brow, h = -50 - (o.browUp || 0); ink(L(x - 20, h + (s > 0 ? -b : b) * -14, x + 20, h + (s > 0 ? -b : b) * 14), { lw: 9, amp: 1 }); });
}
function mouth(kind, m, y = 38) {
  if (m > .1) { const h = 8 + m * 26, w = 25 + 9 * Math.sin(T * 23) * m; ink(O(0, y + h * .25, w, h), { fill: DARK, lw: 7, amp: 1 }); if (m > .35 && !isOut()) { ink(O(0, y + h * .75, w * .55, h * .35), { fill: '#ff7a8a', c: null, amp: .5 }); ink(R(-w * .5, y - h * .62, w, h * .3), { fill: WHITE, c: null, amp: .4 }); } return; }
  const o = { lw: 8, amp: 1 };
  if (kind === 'smile') ink(Q([-26, y - 4], [0, y + 24], [28, y - 8]), o);
  else if (kind === 'grin') { ink([...Q([-36, y - 12], [0, y - 4], [36, y - 12]), ...Q([36, y - 12], [0, y + 52], [-36, y - 12])], { fill: WHITE, lw: 7, amp: 1 }); for (const x of [-18, 0, 18]) ink(L(x, y - 7, x, y + 14 - Math.abs(x) * .3), { lw: 4, amp: .6 }); }
  else if (kind === 'frown') ink(Q([-24, y + 14], [0, y - 14], [24, y + 14]), o);
  else if (kind === 'flat') ink(L(-22, y + 3, 22, y + 3), o);
  else if (kind === 'o') ink(O(0, y + 6, 13, 17), { fill: DARK, lw: 7, amp: 1 });
  else if (kind === 'wobbly') ink(Array.from({ length: 13 }, (_, i) => [-32 + i * 5.3, y + 4 + Math.sin(i * 1.3 + T * 8) * 6]), o);
  else if (kind === 'pucker') { ink(O(0, y, 15, 10), { fill: '#ff5d7d', lw: 6, amp: 1 }); ink(O(0, y + 14, 17, 10), { fill: '#ff5d7d', lw: 6, amp: 1 }); }
  else if (kind === 'scream') { ink(O(0, y + 14, 34, 36), { fill: DARK, lw: 8, amp: 2 }); ink(O(0, y + 34, 20, 12), { fill: '#ff7a8a', c: null, amp: 1 }); }
  else if (kind === 'chew') ink(O(0, y + 2, 22 + 6 * Math.sin(T * 20), 7 + 5 * Math.cos(T * 20)), { fill: DARK, lw: 7, amp: 1 });
}
const heart = (x, y, r, c = '#ff4d6d') => ink([...Q([x, y + r], [x - r * 1.7, y - r * .2], [x - r * .5, y - r * .9], 7), ...Q([x - r * .5, y - r * .9], [x - r * .05, y - r * .95], [x, y - r * .4], 4), ...Q([x, y - r * .4], [x + r * .05, y - r * .95], [x + r * .5, y - r * .9], 4), ...Q([x + r * .5, y - r * .9], [x + r * 1.7, y - r * .2], [x, y + r], 7)], { fill: c, lw: Math.max(3, r * .22), amp: 1 });

function santaHat(sw = 0, s = 1) {
  at(0, -58, () => {
    const tx = 84 + sw * 34, ty = -52 + Math.abs(sw) * 26;
    ink([...Q([-66, 0], [-34, -128], [28, -104], 8), ...Q([28, -104], [78, -92], [tx, ty], 6), ...Q([tx, ty], [58, -48], [66, 0], 6)], { fill: RED, amp: 1.5 });
    ink(O(tx, ty + 8, 21), { fill: WHITE, lw: 7, amp: 1.5 });
    ink(O(0, 0, 80, 19), { fill: WHITE, lw: 8, amp: 2 });
  }, { sx: s });
}
const WEAR = {
  bob: { hat: o => { if (o.hat === false) { [-.5, 0, .5].forEach(a => ink(Q([a * 30, -82], [a * 50 - 6, -112], [a * 90 + 8, -128 + Math.abs(a) * 20], 6), { lw: 7 })); } else santaHat(o.hatSw ?? Math.sin(T * 3) * .5); }, uneven: 4, derp: true, smile: 'smile' },
  steve: { hat: () => { ink([...Q([-78, -34], [-80, -124], [0, -122]), ...Q([0, -122], [80, -124], [78, -34])], { fill: '#2f9e5b' }); ink(poly([-86, -52], [86, -52], [84, -22], [-84, -22]), { fill: '#a5e8b9', lw: 8 }); ink(O(0, -128, 22), { fill: '#a5e8b9', lw: 7, amp: 2 }); }, eyes: 'half', smile: 'flat', body: (hx, hy, sx, sy) => { ink(poly([sx - 40, sy - 6], [sx + 40, sy - 6], [sx + 36, sy + 20], [sx - 36, sy + 20]), { fill: '#ff9f1c', lw: 7 }); ink(poly([sx + 10, sy + 16], [sx + 36, sy + 16], [sx + 42, sy + 84], [sx + 14, sy + 86]), { fill: '#ff9f1c', lw: 7 }); } },
  grandma: { hat: () => { ink(O(0, -104, 36), { fill: '#d4d4de', amp: 2 }); ink([...O(0, 0, 92, 90, Math.PI * 1.03, Math.PI * 1.97), ...Q([80, -30], [0, -70], [-80, -30])], { fill: '#d4d4de', amp: 2 }); }, glasses: true, smile: 'smile', body: (hx, hy, sx, sy) => { ink(poly([sx - 34, sy], [sx + 34, sy], [hx + 82, hy + 84], [hx - 82, hy + 84]), { fill: '#9b5de5', lw: 9 }); for (let i = -1; i < 2; i++) ink(O(hx + i * 40, hy + 40, 7), { fill: '#ffe066', lw: 4, amp: 1 }); } },
  jenny: { back: () => at(0, 0, () => { ink([...Q([40, -70], [150, -96], [140 + Math.sin(T * 4) * 8, 40]), ...Q([128, 46], [96, 10], [60, -20])], { fill: '#a0522d' }); }, { sx: -1, sy: 1 }), hat: () => { ink([...O(0, 0, 91, 89, Math.PI * .98, Math.PI * 2.02), ...Q([84, -8], [30, -78], [-20, -52]), ...Q([-20, -52], [-60, -40], [-88, 4])], { fill: '#a0522d', amp: 1.5 }); ink(poly([50, -92], [8, -124], [14, -70]), { fill: RED, lw: 7 }); ink(poly([50, -92], [94, -128], [94, -66]), { fill: RED, lw: 7 }); }, lashes: true, smile: 'smile', body: (hx, hy, sx, sy) => { ink(poly([sx - 30, sy + 2], [sx + 30, sy + 2], [hx + 72, hy + 48], [hx - 72, hy + 48]), { fill: '#ff5d8f', lw: 9 }); } },
};
WEAR.santa = {
  hat: o => { santaHat(o.hatSw ?? Math.sin(T * 3) * .5); }, smile: null, skin: '#ffe3d3', body: (hx, hy, sx, sy) => { ink(O((hx + sx) / 2, (hy + sy) / 2 + 12, 128, 112), { fill: RED, lw: 11 }); ink(poly([sx - 126, hy - 40], [sx + 126, hy - 40], [sx + 124, hy - 12], [sx - 124, hy - 12]), { fill: BLACK, lw: 4 }); ink(R(sx - 24, hy - 48, 48, 44), { fill: '#ffd23f', lw: 7 }); },
  beard: m => { ink([...Q([-84, 0], [-110, 120], [0, 142]), ...Q([0, 142], [110, 120], [84, 0]), ...Q([84, 0], [40, 26], [0, 22]), ...Q([0, 22], [-40, 26], [-84, 0])], { fill: WHITE, amp: 3 }); if (m > .1) mouth('', m, 56); else ink(Q([-18, 56], [0, 70], [18, 56]), { lw: 7 }); ink(O(-24, 32, 30, 14), { fill: WHITE, lw: 7 }); ink(O(24, 32, 30, 14), { fill: WHITE, lw: 7 }); ink(O(0, 14, 15, 12), { fill: '#ff9d8a', lw: 6, amp: 1 }); }
};
function limb(a, b, bend, len, c, lw) {
  const dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy) || 1, h = Math.sqrt(Math.max(0, len * len - (d / 2) ** 2)) * bend;
  const e = [(a[0] + b[0]) / 2 - dy / d * h, (a[1] + b[1]) / 2 + dx / d * h];
  ink(Q(a, [2 * e[0] - (a[0] + b[0]) / 2, 2 * e[1] - (a[1] + b[1]) / 2], b), { lw, c, amp: 1.8 });
}
/* o: who,x,y,s,flip,rot,sq(squash),lean,ht(head tilt),aL,aR (hands, relative to shoulder), fL,fR (feet), crouch,
      eyes,brow,browUp,look,mouth,m(talk 0..1), propL/propR (fn at hand), skin, over (fn in body space) */
function person(o) {
  const w = WEAR[o.who], s = o.s || 1, sq = o.sq || 1, m = o.m || 0, skin = o.skin || w.skin || WHITE, col = o.line || BLACK, lw = 12;
  const go = () => at(o.x, o.y, () => {
    const sway = Math.sin(T * 2.4 + (o.seed || 0)) * 3, cr = o.crouch || 0, lean = (o.lean || 0);
    const hx = 0, hy = -165 + cr, sx = hx + lean * 140 + sway * .5, sy = hy - 138 + m * -5, X = sx + lean * 60 + sway, Y = sy - 88 - m * 7;
    const fL = o.fL || [-40, 0], fR = o.fR || [40, 0];
    at(X, Y, () => { w.back && w.back(o); }, { rot: o.ht || 0 });
    limb([hx, hy], fL, 1, 88, col, lw); limb([hx, hy], fR, -1, 88, col, lw);
    ink(L(fL[0], fL[1], fL[0] - 24, fL[1] + 1), { lw: lw + 3, c: col }); ink(L(fR[0], fR[1], fR[0] + 24, fR[1] + 1), { lw: lw + 3, c: col });
    ink(Q([hx, hy], [hx + lean * 30, (hy + sy) / 2], [sx, sy - 14]), { lw, c: col });
    w.body && !o.noBody && w.body(hx, hy, sx, sy);
    o.over && o.over({ hx, hy, sx, sy, X, Y });
    const hand = (p, bend, prop) => { const q = [sx + p[0], sy + p[1]], sh = [sx, sy + 4]; limb(sh, q, bend, 84, col, lw); if (prop) at(q[0], q[1], prop); ink(O(q[0], q[1], 13), { fill: skin, lw: 7, c: col, amp: 1 }); };
    const tk = m * 10;
    hand(o.aL || [-66, 118 - tk], 1, o.propL); hand(o.aR || [66, 118 - tk], -1, o.propR);
    at(X, Y, () => {
      ink(O(0, 0, 90, 86), { fill: skin, lw: 11, c: col, amp: 1.6 });
      const lk = o.look || [0, 0];
      at(lk[0] * 16, lk[1] * 12, () => {
        if (o.blush) for (const x of [-58, 58]) ink(O(x, 26, 15, 9), { fill: '#ffb3c1', c: null });
        eyes(o.eyes || w.eyes || 'open', { ...o, uneven: w.uneven, derp: w.derp && !o.noDerp, skin });
        if (w.glasses) { for (const x of [-30, 30]) ink(O(x, -6, 33), { lw: 6, c: '#c08a00', amp: 1 }); ink(L(-4, -8, 4, -8), { lw: 6, c: '#c08a00' }); }
        if (w.lashes && !['closed', 'happy', 'x'].includes(o.eyes)) for (const x of [-1, 1]) for (const k of [0, 1]) ink(L(x * (44 + k * 5), -26 + k * 10, x * (56 + k * 8), -38 + k * 14), { lw: 6, amp: .8 });
        if (w.beard) w.beard(m); else mouth(o.mouth || w.smile, m);
      });
      w.hat && w.hat(o); o.onHead && o.onHead();
    }, { rot: (o.ht || 0) + (m > .1 ? Math.sin(T * 11) * .05 * m : 0) });
  }, { rot: o.rot || 0, sx: s * (o.flip ? -1 : 1) / Math.sqrt(sq), sy: s * sq });
  o.raw ? go() : sticker(go);
}
function skeleton(o) { // X-ray Bob for the zap gag
  at(o.x, o.y, () => {
    const b = { c: '#fff', lw: 15, amp: 6 }, j = Math.sin(T * 60) * 10;
    for (const d of [-1, 1]) { ink(P([0, -165], [d * 50, -90 + j], [d * 46, 0]), b); ink(P([0, -300], [d * 100, -290 - j], [d * 170, -360 + j]), b); for (const [x, y] of [[d * 50, -90 + j], [d * 46, 0], [d * 170, -360 + j], [d * 100, -290 - j]]) ink(O(x, y, 11), { fill: '#fff', c: '#fff', lw: 6 }); }
    ink(L(0, -165, 0, -310), b); for (let i = 0; i < 4; i++) ink(Q([-46 + i * 6, -290 + i * 28], [0, -276 + i * 28], [46 - i * 6, -290 + i * 28]), { c: '#fff', lw: 9, amp: 4 });
    ink(O(0, -395, 84, 78), { fill: '#fff', c: '#fff' }); ink(R(-44, -340, 88, 44), { fill: '#fff', c: '#fff' });
    for (const x of [-32, 32]) ink(O(x, -398, 23, 27), { fill: '#111', c: '#111', lw: 4 }); ink(poly([0, -368], [-10, -350], [10, -350]), { fill: '#111', c: '#111', lw: 3 }); for (const x of [-26, -9, 9, 26]) ink(L(x, -334, x, -300), { c: '#111', lw: 5 });
  }, { sx: o.s || 1 });
}
function snowman(o) { // o: x,y,s,alive,nose:'carrot'|'fish'|null,m,look,eyes,mouth,hop,noseK
  sticker(() => at(o.x, o.y, () => {
    const b = { fill: '#fbfdff', lw: 11, amp: 2.5 }, w = o.alive ? Math.sin(T * 7) * 14 : 0, up = o.armUp || 0;
    ink(L(-95, -265, -210, -300 - w - up * 80), { lw: 10, c: '#7a4b22' }); ink(L(-185, -292 - w * .8 - up * 62, -205, -340 - w - up * 80), { lw: 8, c: '#7a4b22' });
    ink(L(95, -265, 210, -300 + w - up * 80), { lw: 10, c: '#7a4b22' }); ink(L(185, -292 + w * .8 - up * 62, 205, -340 + w - up * 80), { lw: 8, c: '#7a4b22' });
    ink(O(0, -92, 140, 100), b); ink(O(0, -250, 106, 86), b);
    for (const y of [-285, -245, -205]) ink(O(0, y, 9), { fill: BLACK, lw: 4 });
    at(0, -400, () => {
      ink(O(0, 0, 92, 84), b);
      at((o.look || [0, 0])[0] * 14, 0, () => {
        if (o.alive) { eyes(o.eyes || 'open', { ...o, seed: 5 }); mouth(o.mouth || 'smile', o.m || 0, 48); }
        else { for (const x of [-27, 27]) ink(O(x, -8, 10), { fill: BLACK, lw: 3 }); for (let i = -2; i < 3; i++) ink(O(i * 16, 46 - i * i * 3, 5), { fill: BLACK, lw: 3 }); }
        const k = o.noseK ?? 1;
        if (o.nose === 'carrot') at(0, 16, () => carrot(k)); if (o.nose === 'fish') at(4, 18, () => fish());
      });
      ink(R(-82, -86, 164, 17), { fill: '#2b2b38', lw: 8 }); ink(R(-54, -178, 108, 96), { fill: '#2b2b38', lw: 8 }); ink(R(-54, -112, 108, 22), { fill: RED, lw: 5 });
    }, { rot: (o.ht || 0) + (o.m > .1 ? Math.sin(T * 12) * .06 : 0) });
  }, { sx: o.s || 1, sy: (o.s || 1) * (o.sq || 1), rot: o.rot || 0 }));
}
const carrot = (k = 1) => { ink(poly([0, -15], [104 * k, 4], [0, 17]), { fill: '#ff8c1a', lw: 8 }); ink(L(28 * k, -6, 30 * k, 4), { lw: 5 }); ink(L(56 * k, 2, 58 * k, 10), { lw: 5 }); };
const fish = () => at(0, 0, () => { ink([...Q([0, 0], [50, -52], [120, -6]), ...Q([120, -6], [50, 46], [0, 0])], { fill: '#6ec6ff', lw: 8 }); ink(poly([112, -6], [160, -44], [152, 34]), { fill: '#3aa0e8', lw: 8 }); ink(O(30, -8, 9), { fill: WHITE, lw: 5, amp: .6 }); ink(O(31, -8, 2.5), { fill: BLACK, lw: 2, amp: .3 }); ink(Q([56, -20], [70, 0], [56, 18]), { lw: 5 }); }, { rot: .12 + Math.sin(T * 14) * .1 * (T % 1.6 < .6 ? 1 : .1) });
function reindeer(o) { // side view, head to the right. o: x,y,s,flip,m,tongue 0..1,chew,neck(extra reach)
  sticker(() => at(o.x, o.y, () => {
    const br = '#b5753c', nx = 250 + (o.neck || 0), ny = -395 + (o.dip || 0), wk = o.walk ? Math.sin(T * 16) * 34 : 0;
    for (const [x, d] of [[-120, 1], [-70, -1], [90, 1], [140, -1]]) ink(L(x, -170, x + d * wk, 0), { lw: 13, c: '#6b4321' });
    ink(O(10, -215, 175, 72), { fill: br }); ink(poly([-165, -240], [-205, -276], [-150, -272]), { fill: WHITE, lw: 7 });
    ink(poly([110, -265], [nx - 70, ny + 20], [nx - 10, ny + 50], [172, -200]), { fill: br });
    for (const d of [0, 1]) { const ax = nx - 34 + d * 44; ink(Q([ax, ny - 50], [ax - 26 + d * 30, ny - 130], [ax + 6 + d * 32, ny - 185]), { lw: 11, c: '#6b4321' }); ink(L(ax - 5 + d * 12, ny - 118, ax - 46 + d * 90, ny - 150), { lw: 10, c: '#6b4321' }); }
    if (o.tongue) ink(Q([nx + 84, ny + 40], [nx + 130, ny + 80 - o.tongue * 60], [nx + 90 + 130 * o.tongue, ny + 40 - 90 * o.tongue]), { lw: 32, c: '#ff7a8a' });
    ink(O(nx, ny, 82, 62), { fill: br }); ink(O(nx + 66, ny + 20 + (o.chew ? Math.sin(T * 22) * 7 : 0), 52, 38), { fill: '#d9a066' });
    ink(O(nx + 100, ny - 2, 25), { fill: RED, lw: 8 }); ink(O(nx + 93, ny - 10, 6), { fill: '#fff', c: null });
    ink(O(nx - 14, ny - 34, 25), { fill: WHITE, lw: 7, amp: 1 }); ink(O(nx + 32, ny - 38, 20), { fill: WHITE, lw: 7, amp: 1 }); ink(O(nx - 22, ny - 28, 7), { fill: BLACK, lw: 3 }); ink(O(nx + 40, ny - 46, 6), { fill: BLACK, lw: 3 });
    ink(Q([nx + 34, ny + 38], [nx + 70, ny + 58], [nx + 104, ny + 36]), { lw: 7 });
    if (o.chew) ink(O(nx + 24, ny + 26, 17 + 5 * Math.sin(T * 22)), { fill: '#d9a066', lw: 6 });
  }, { sx: (o.s || 1) * (o.flip ? -1 : 1), sy: o.s || 1, rot: o.rot || 0 }));
}
// Kevin the cat. o: x,y,s,flip,pose 'sit'|'walk'|'dead',look,eyes,m,paw [x,y] (reaching),onHead,sweater,rot
function cat(o) {
  const og = '#ff9f43', w = 10, leg = (a, b) => { ink(L(...a, ...b), { lw: 40, c: BLACK, amp: 1.4 }); ink(L(...a, ...b), { lw: 24, c: og, amp: 1.4 }); };
  sticker(() => at(o.x, o.y, () => {
    const walk = o.pose === 'walk', wg = Math.sin(T * 5) * 22, k = Math.sin(T * 18) * 34;
    const tail = walk ? Q([-110, -130], [-210, -150], [-190 + wg, -260]) : Q([60, -26], [190, -10], [150 + wg, -150]).map(([x, y]) => [x * (o.tail || 1), y]);
    ink(tail, { lw: 36, c: BLACK }); ink(tail, { lw: 20, c: og });
    if (walk) { for (const [x, d] of [[-80, 1], [-40, -1], [60, -1], [100, 1]]) leg([x, -90], [x + d * k, -18]); ink(O(0, -125, 135, 62), { fill: og, lw: w }); for (const x of [-50, -10, 30]) ink(L(x, -184, x + 6, -146), { lw: 9, c: '#d9731a' }); }
    else { ink([...Q([-84, 0], [-96, -170], [0, -176]), ...Q([0, -176], [96, -170], [84, 0]), ...Q([84, 0], [0, 10], [-84, 0])], { fill: og, lw: w }); ink(O(0, -62, 42, 52), { fill: '#ffe3c2', c: null }); }
    if (o.sweater) { const pts = walk ? R(-72, -190, 150, 126) : R(-88, -140, 176, 104); ink(pts, { fill: '#d62839', lw: 9 }); const y = walk ? -126 : -88; ink(Array.from({ length: 9 }, (_, i) => [(walk ? -66 : -80) + i * (walk ? 17 : 20), y + (i % 2 ? 12 : -12)]), { lw: 8, c: '#fff', sharp: true }); }
    if (!walk) { for (const d of [-1, 1]) if (!(o.paw && d > 0)) ink(O(d * 34, -10, 27, 17), { fill: og, lw: 8 }); if (o.paw) { leg([46, -96], o.paw); ink(O(o.paw[0], o.paw[1], 24, 19), { fill: og, lw: 8 }); } }
    at(walk ? 130 : 0, walk ? -205 : -222, () => {
      for (const d of [-1, 1]) { ink(poly([d * 82, -22], [d * 74, -112], [d * 22, -62]), { fill: og, lw: w }); ink(poly([d * 70, -46], [d * 67, -88], [d * 42, -62]), { fill: '#ffb3c1', c: null }); }
      ink(O(0, 0, 94, 72), { fill: og, lw: w }); for (const x of [-20, 0, 20]) ink(L(x, -66, x * .8, -44), { lw: 8, c: '#d9731a' });
      at((o.look || [0, 0])[0] * 12, (o.look || [0, 0])[1] * 8, () => {
        eyes(o.eyes || 'open', { look: o.look, uneven: 3, seed: 8, noBlink: o.noBlink, skin: og });
        ink(poly([-9, 18], [9, 18], [0, 28]), { fill: '#ff6b81', lw: 5, amp: .6 });
        if ((o.m || 0) > .1) mouth('', o.m, 42); else if (o.chew) mouth('chew', 0, 42); else ink([...Q([-24, 34], [-12, 48], [0, 32], 6), ...Q([0, 32], [12, 48], [24, 34], 6)], { lw: 7, amp: .8 });
        for (const d of [-1, 1]) for (const y of [16, 30]) ink(L(d * 54, y, d * 112, y - 8 + (y - 16) * 1.4), { lw: 5, amp: 1 });
      });
      o.onHead && o.onHead();
    }, { rot: o.ht || 0 });
  }, { sx: (o.s || 1) * (o.flip ? -1 : 1), sy: o.s || 1, rot: o.rot || 0 }));
}
const headOnly = o => sticker(() => at(o.x, o.y, () => { const w = WEAR[o.who]; ink(O(0, 0, 90, 86), { fill: WHITE, lw: 11, amp: 1.6 }); eyes(o.eyes, { uneven: w.uneven }); mouth(o.mouth, o.m || 0); w.hat(o); }, { rot: o.ht || 0, sx: o.s }));
module.exports = { cat, headOnly, setTime, person, skeleton, snowman, reindeer, carrot, fish, heart, santaHat, eyes, mouth, RED };

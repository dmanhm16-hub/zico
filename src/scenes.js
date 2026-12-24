// Six sketches + title + end card. build(c) lays out the timing, draw(t,c) paints one frame.
const I = require('./ink'), C = require('./cast');
const { BLACK, g, hash, clamp, lerp, E, seg, kf, L, P, poly, O, Q, R, ink, sticker, at, text, fillRect, grad, glow } = I;
const W = 1080; // the stage: x 0..1080 is centre stage, the 16:9 frame shows about x -470..1550, y 330..1467
const { cat, person, skeleton, snowman, reindeer, carrot, heart, RED } = C;
const PI = Math.PI, GY = 1290;
const shake = (t, a, f = 40) => [(hash(Math.floor(t * f), 1) - .5) * 2 * a, (hash(Math.floor(t * f), 2) - .5) * 2 * a];
const cam = (z, cx, cy, fn, [dx, dy] = [0, 0], rot = 0) => { const c = g(); c.save(); c.translate(W / 2 + dx, 900 + dy); c.rotate(rot); c.scale(z, z); c.translate(-cx, -cy); fn(); c.restore(); };
const during = (t, a, b) => t >= a && t < b;
function snow(t, n = 70, col = '#fff', sp = 1) { const c = g(); n = n * 1.7 | 0; c.fillStyle = col; for (let i = 0; i < n; i++) { const d = .5 + hash(i, 3), y = ((hash(i, 1) * 1300 + t * 170 * d * sp) % 1240) + 280, x = hash(i, 2) * 2160 - 540 + Math.sin(t * 1.3 + i) * 26; c.beginPath(); c.arc(x, y, 4 + d * 6, 0, 7); c.fill(); } }
function stars(n = 60, t = 0) { const c = g(); n = n * 1.5 | 0; for (let i = 0; i < n; i++) { c.fillStyle = `rgba(255,255,230,${.45 + .5 * Math.abs(Math.sin(t * 1.5 + i))})`; c.beginPath(); c.arc(hash(i, 7) * 2400 - 660, 200 + hash(i, 8) * 700, 2 + hash(i, 9) * 4, 0, 7); c.fill(); } }
const pine = (x, y, s, o = {}) => at(x, y, () => { ink(R(-26, -70, 52, 74), { fill: '#7a4b22' }); for (let i = 0; i < 3; i++) { const yy = -60 - i * 125, w = 205 - i * 48; ink(poly([-w, yy], [-w * .34, yy - 165], [w * .34, yy - 165], [w, yy], [w * .5, yy + 18], [0, yy], [-w * .5, yy + 18]), { fill: ['#1f8a4c', '#239955', '#2aa860'][i], lw: 10, amp: 3 }); } ink(poly([-62, -470], [0, -590], [62, -470]), { fill: '#2fb568', lw: 10 }); o.snow && ink(poly([-34, -530], [0, -590], [34, -530], [12, -516], [-12, -524]), { fill: '#fff', lw: 8 }); }, { sx: s, rot: o.rot || 0 });
const bulbCols = ['#ff4d4d', '#ffd23f', '#4dd964', '#4db8ff', '#ff7ad9'];
const star = (x, y, r, c = '#ffd23f') => ink(poly(...Array.from({ length: 10 }, (_, i) => { const a = -PI / 2 + i * PI / 5, q = i % 2 ? r * .45 : r; return [x + Math.cos(a) * q, y + Math.sin(a) * q]; })), { fill: c, lw: 8, sharp: true, amp: 1 });
const gift = (x, y, w, h, c, r) => { ink(R(x - w / 2, y - h, w, h), { fill: c }); ink(R(x - w * .09, y - h, w * .18, h), { fill: r, lw: 5 }); ink(O(x - 22, y - h - 14, 24, 14), { fill: r, lw: 6 }); ink(O(x + 22, y - h - 14, 24, 14), { fill: r, lw: 6 }); };
function room(wall, stripe, floor) {
  fillRect(wall); const c = g(); c.fillStyle = stripe; for (let i = -8; i < 17; i++) c.fillRect(i * 130 - 20, -300, 60, GY + 260);
  fillRect(floor, -1200, GY - 40, 3600, 1200); ink(L(-1000, GY - 40, W + 1000, GY - 40), { lw: 11 }); ink(L(-1000, GY - 72, W + 1000, GY - 72), { lw: 6 });
  c.globalAlpha = .13; for (let i = 0; i < 8; i++) ink(L(-1000, GY + 60 + i * 110, W + 1000, GY + 60 + i * 110), { lw: 6 }); c.globalAlpha = 1;
}
const windowBox = (x, y, t) => { ink(R(x, y, 250, 270), { fill: '#22386b', lw: 14 }); const c = g(); c.save(); c.beginPath(); c.rect(x + 6, y + 6, 238, 258); c.clip(); c.fillStyle = '#fff'; for (let i = 0; i < 16; i++) { c.beginPath(); c.arc(x + hash(i, 4) * 250, y + ((hash(i, 5) * 270 + t * 50) % 270), 5, 0, 7); c.fill(); } c.restore(); ink(L(x + 125, y, x + 125, y + 270), { lw: 9 }); ink(L(x, y + 135, x + 250, y + 135), { lw: 9 }); ink(R(x - 18, y + 268, 286, 24), { fill: '#fff', lw: 9 }); };
const garland = (y, n = 6, t = 0) => { y += 165; for (let i = -4; i < n + 4; i++) { const a = i * W / n, b = a + W / n; ink(Q([a, y], [(a + b) / 2, y + 90], [b, y]), { lw: 20, c: '#1f8a4c', amp: 3 }); ink(O((a + b) / 2, y + 48, 17), { fill: bulbCols[(i + 10) % 5], lw: 6 }); star(a, y + 6, 24, RED); } };
const bigText = (s, t, y, size, fill, o = {}) => { const k = E.elastic(clamp(t / .7)); if (t > 0) at(W / 2, y, () => text(s, 0, 0, size, { fill, stroke: BLACK, lw: size * .2, font: o.font }), { sx: k, rot: (o.rot || 0) + Math.sin(boilT(t)) * .012 }); };
const boilT = t => Math.floor(t * 8) * 1.7;
const lines = (x, y, r0, r1, n, c = BLACK, lw = 10) => { for (let i = 0; i < n; i++) { const a = i / n * PI * 2 + .2; ink(L(x + Math.cos(a) * r0, y + Math.sin(a) * r0, x + Math.cos(a) * r1, y + Math.sin(a) * r1), { c, lw }); } };
const puff = (x, y, r, c, seed = 0, lw = 8) => { const n = 8 + Math.floor(hash(seed, 2) * 3), N = n * 7; ink(Array.from({ length: N }, (_, i) => { const a = i / N * PI * 2 + seed, q = r * (.86 + .16 * Math.abs(Math.sin(a * n / 2))); return [x + Math.cos(a) * q, y + Math.sin(a) * q * .88]; }), { fill: c, lw, amp: 1.6, c: ['#a7c957', '#7cb518'].includes(c) ? '#4c7a0a' : BLACK }); };
const broccoli = (s = 1) => { ink(poly([-15, 0], [15, 0], [24, 72], [-24, 72]), { fill: '#a7d46f', lw: 8 }); for (const [x, y, r] of [[-38, -8, 32], [38, -8, 32], [-20, -40, 34], [22, -42, 34], [0, -14, 36]]) puff(x, y, r, '#3f9b3a', x, 7); };
const sofa = (x, c, y = GY) => { ink(R(x - 190, y - 290, 380, 200), { fill: c }); ink(L(x, y - 284, x, y - 150), { lw: 6 }); ink(R(x - 200, y - 158, 400, 104), { fill: c }); for (const d of [-1, 1]) { ink(R(x + d * 215 - 36, y - 215, 72, 175), { fill: c }); ink(L(x + d * 200, y - 36, x + d * 200, y), { lw: 14 }); } };
const lamp = (x, y = GY) => { ink(L(x, y, x, y - 430), { lw: 13 }); ink(O(x, y, 58, 12), { fill: '#7a4b22', lw: 9 }); glow(x, y - 470, 210, '#fff0a8', .7); ink(poly([x - 50, y - 560], [x + 50, y - 560], [x + 88, y - 420], [x - 88, y - 420]), { fill: '#ffe066' }); };
const shelf = (x, y = GY) => { ink(R(x - 140, y - 620, 280, 612), { fill: '#a9663a', lw: 12 }); for (let r = 0; r < 4; r++) { const yy = y - 480 + r * 145; let bx = x - 118; for (let i = 0; bx < x + 90; i++) { const w = 24 + hash(i, r) * 20, h = 78 + hash(r, i + 3) * 40; ink(R(bx, yy - h, w, h), { fill: [...bulbCols, '#9b5de5', '#2f9e5b'][Math.floor(hash(i, r + 7) * 7)], lw: 6, amp: 1 }); bx += w + 4; } ink(L(x - 138, yy, x + 138, yy), { lw: 11 }); } };
const frame = (x, y, w, h, fn) => { ink(R(x - w / 2, y - h / 2, w, h), { fill: '#fff', lw: 16, c: '#c08a00' }); fn && fn(); };
const decoTree = (x, y, s, o = {}) => { at(x, y, () => { pine(0, 0, 1); for (let i = 0; i < 15; i++) { const r = i % 3, yy = -95 - r * 125 - hash(i, 4) * 60, w = (165 - r * 44) * (1 - (-(yy + 60 + r * 125)) / 260); const bx = (hash(i, 2) * 2 - 1) * w, on = Math.floor((o.t || 0) * 3 + i) % 3; if (on && !I.isOut()) glow(bx, yy, 46, bulbCols[i % 5], .6); ink(O(bx, yy, 14), { fill: bulbCols[i % 5], lw: 6, amp: 1 }); } if (o.star !== false) star(0, -596, 48); }, { sx: s, rot: o.rot || 0 }); };
const ornament = (x, y, r = 34) => { ink(R(x - 9, y - r - 13, 18, 14), { fill: '#ffd23f', lw: 6 }); ink(O(x, y, r), { fill: RED, lw: 8 }); ink(O(x - r * .35, y - r * .35, r * .18), { fill: '#fff', c: null }); };
const mug = () => { ink(R(-26, -56, 52, 54), { fill: RED, lw: 8 }); ink(O(34, -30, 15), { lw: 7 }); for (const d of [-10, 10]) ink(Array.from({ length: 7 }, (_, i) => [d + Math.sin(i + boilT(1)) * 6, -68 - i * 9]), { lw: 4, c: '#999' }); };
const bubble = (s, x, y, size, k, o = {}) => k > 0 && at(x, y, () => { text(s, 0, 0, size, { stroke: '#fff', lw: size * .28, fill: o.fill || BLACK }); }, { sx: E.back(clamp(k)), rot: o.rot || 0 });

/* ---------- title cards ---------- */
const card = (num, title, c1, c2, doodle) => ({
  name: 'card' + num, music: null,
  build(c) { c.sfx('whoosh', { vol: .5 }); c.sfx('boing', { at: .12, vol: .5 }); c.wait(1.45); },
  draw(t) {
    fillRect(c1); const c = g(); c.save(); c.translate(W / 2, 900); c.rotate(t * .25); c.fillStyle = c2; for (let i = 0; i < 12; i++) { c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 1500, i * PI / 6, i * PI / 6 + PI / 12); c.fill(); } c.restore();
    at(-240, 0, () => { bigText('#' + num, t, 640, 210, '#fff', { rot: -.07 }); title.forEach((s, i) => bigText(s, t - .1 - i * .09, 880 + i * 185, s.length > 9 ? 160 : 190, '#ffd23f', { rot: i % 2 ? .02 : -.02 })); });
    at(1150, 910, () => doodle(t), { sx: 1.5 * E.back(seg(t, .15, .5, 'lin')) });
  }
});

/* ---------- 0. cold open ---------- */
const HILL = x => 890 + x * .3 + Math.sin(x / 160) * 22;
const tub = (x, y, rot, bob) => at(x, y, () => { bob && person({ who: 'bob', x: 0, y: 62, s: .82, noBody: true, ...bob }); sticker(() => { ink([...Q([-150, -92], [-140, 20], [-70, 16]), ...Q([70, 16], [140, 20], [150, -92])], { fill: '#fdfdff', lw: 11, closed: true }); ink(L(-168, -94, 168, -94), { lw: 20 }); ink(L(-166, -96, 166, -96), { lw: 9, c: '#fff' }); for (const d of [-74, 74]) ink(O(d, 24, 15), { fill: '#ffd23f', lw: 7 }); }); }, { rot });
const open = {
  name: 'open', music: 'open', build(c) {
    c.wait(.15); c.say('n1'); c.wait(.12); c.mark('tip'); c.sfx('creak', { at: c.t - .1, vol: .3 }); c.say('n2'); c.mark('go'); c.sfx('slide', { vol: .55 }); c.say('b0', { gap: 0 }); c.mark('hit'); c.stopMusic(); c.sfx('crash'); c.sfx('boing', { at: c.t + .15, vol: .5 });
    c.wait(.75); c.mark('dump'); c.sfx('thud', { vol: .9 }); c.wait(.45); c.mark('title'); c.sfx('tada', { vol: .75 }); c.wait(2.3);
  }, draw(t, c) {
    const m = c.m, k = seg(t, m.go, m.hit, 'in'), hit = t > m.hit, sh = during(t, m.hit, m.hit + .35) ? shake(t, 22) : during(t, m.dump, m.dump + .25) ? shake(t, 14) : [0, 0];
    cam(.88 + .03 * seg(t, 0, m.go), W / 2, 900, () => {
      fillRect(grad(200, 1200, '#16245c', '#3d5fae', '#93b7ee')); stars(60, t); glow(420, 500, 300, '#fff6c4', .55); ink(O(420, 500, 92), { fill: '#fff6c4', lw: 9 }); for (const [x, y, r] of [[392, 475, 14], [446, 520, 20], [438, 462, 9]]) ink(O(x, y, r), { fill: '#eadf9e', c: null });
      ink([[-900, 980], ...Q([-900, 960], [-300, 640], [500, 980], 20), ...Q([500, 980], [1200, 700], [1960, 1000], 20), [1960, 1950], [1960, 2600], [-900, 2600], [-900, 1950]], { fill: '#b9cff5', lw: 8 });
      pine(1560, HILL(1560) + 30, .8, { snow: 1 }); for (const X of [700, 1560]) at(X, X > 900 ? 990 : 985, () => { ink(R(-80, -100, 160, 110), { fill: '#a4492f', lw: 8 }); ink(poly([-104, -96], [0, -186], [104, -96]), { fill: '#fff', lw: 8 }); ink(R(-50, -70, 40, 40), { fill: '#ffd96b', lw: 6 }); ink(R(16, -66, 38, 76), { fill: '#ffd96b', lw: 6 }); });
      ink([...Array.from({ length: 56 }, (_, i) => [-900 + i * 52, HILL(-900 + i * 52)]), [1960, 1950], [1960, 2600], [-900, 2600], [-900, 1950]], { fill: '#fff', lw: 11 });
      const wob = hit ? Math.sin((t - m.hit) * 34) * .09 * Math.exp(-(t - m.hit) * 5) : Math.sin(t) * .008; const TX = 1130, TY = HILL(1130) + 60; pine(TX, TY, 1.35, { snow: t < m.dump, rot: wob });
      if (!hit) { const x = kf(t, [[0, -230], [m.go, -205], [m.hit, 960, 'in']]), r = .42 + (t > m.tip && t < m.go ? Math.sin((t - m.tip) * 16) * .08 : 0); const scared = t > m.tip + .5; if (k > .1) for (let i = 0; i < 6; i++) ink(L(x - 210 - i * 24, HILL(x) - 270 + i * 44, x - 330 - i * 34 - 100 * k, HILL(x) - 335 + i * 44), { lw: 9, c: '#fff' }); tub(x, HILL(x) - 38, t < m.tip ? .24 : r - .1, { eyes: scared ? 'wide' : 'open', look: scared ? [1, .7] : [.4, 0], brow: scared ? -.8 : null, mouth: t > m.go ? 'scream' : scared ? 'wobbly' : 'grin', m: t > m.go ? 0 : 0, hatSw: t > m.go ? -2.2 : undefined, aR: t > m.go ? [70, -150] : scared ? [80, 50] : [104, -70 + Math.sin(t * 13) * 34], aL: t > m.go ? [-70, -150] : [-90, 60] }); }
      else {
        const f = t - m.hit; tub(lerp(940, 640, E.out(clamp(f / .5))), HILL(640) - 40 - Math.sin(clamp(f / .5) * PI) * 160 + 20, lerp(.4, PI * .92, clamp(f / .5)));
        const sl = seg(t, m.hit + .3, m.dump, 'in'); if (t < m.dump) person({ who: 'bob', x: TX - 40, y: lerp(1130, 1250, sl), s: .95, flip: true, sq: 1, eyes: 'x', mouth: 'wobbly', aL: [-130, -60], aR: [130, -60], fL: [-120, -40], fR: [120, -40], ht: .3, hatSw: 1.5 });
        else { const y = TY + 40; ink([...Q([TX - 330, y + 40], [TX - 40, y - 420 * E.out(clamp((t - m.dump) / .1))], [TX + 270, y + 40], 18)], { fill: '#fff', lw: 11, amp: 3 }); const u = E.back(clamp((t - m.dump - .35) / .25)); at(TX - 40, y - 150, () => sticker(() => { ink(L(0, 0, 0, -120 * u), { lw: 13 }); ink(O(0, -128 * u, 24), { fill: '#fff', lw: 8 }); ink(L(0, -140 * u, 0, -186 * u), { lw: 11 }); })); }
      }
      if (during(t, m.hit, m.hit + .3)) lines(1040, 1040, 120, 260 + (t - m.hit) * 600, 12, '#ffd23f', 18);
    }, sh);
    snow(t, 70);
    const q = t - m.title; if (q > 0) { fillRect(`rgba(10,16,50,${.45 * clamp(q * 5)})`); bigText('A VERY', q, 560, 140, '#fff', { rot: -.05 }); bigText('STUPID', q - .12, 800, 330, '#ff4d4d', { rot: .03 }); bigText('CHRISTMAS', q - .24, 1070, 250, '#ffd23f', { rot: -.03 }); }
  }
};

/* ---------- 1. the lights ---------- */
const tangle = (r, t, lit) => { for (let i = 0; i < 9; i++) ink(O(Math.sin(i * 2.1) * r * .22, Math.cos(i * 1.7) * r * .22, r * (.55 + .45 * hash(i, 1)), r * (.5 + .45 * hash(i, 2)), i, i + 5), { lw: 7, c: '#1d6b3a', amp: 3 }); for (let i = 0; i < 14; i++) { const a = i * 2.4; ink(O(Math.cos(a) * r * (.35 + .55 * hash(i, 5)), Math.sin(a) * r * (.35 + .5 * hash(i, 6)), 11, 14), { fill: bulbCols[i % 5], lw: 5, amp: 1 }); } };
const lights = {
  name: 'lights', music: 'jingle', build(c) {
    c.wait(.25); c.say('l1'); c.wait(.35); c.mark('cardA'); c.sfx('ding', { vol: .5 }); c.say('l2', { gap: .1 }); c.mark('cardB'); c.sfx('pop', { vol: .5 }); c.wait(.45); c.say('l3'); c.mark('steve'); c.wait(.5); c.say('l4'); c.wait(.55); c.say('l5'); c.wait(.25); c.mark('reach'); c.wait(.55); c.mark('zap'); c.stopMusic(); c.sfx('zap'); c.say('l6', { gap: 0 }); c.mark('end'); c.sfx('fizz', { vol: .6 }); c.wait(.95); c.sfx('slurp', { vol: .5 }); c.wait(.55); c.say('l7'); c.wait(.35); c.mark('fall'); c.wait(.42); c.mark('down'); c.sfx('thud'); c.sfx('tinkle', { vol: .7 }); c.wait(.8);
  }, draw(t, c) {
    const m = c.m;
    if (during(t, m.cardA, m.cardB)) { fillRect('#2b2350'); const cc = g(); for (let i = 0; i < 40; i++) { cc.fillStyle = bulbCols[i % 5] + '55'; cc.beginPath(); cc.arc(hash(i, 1) * 2200 - 560, 300 + hash(i, 2) * 1200, 30 + hash(i, 3) * 90, 0, 7); cc.fill(); } bigText('5 HOURS', t - m.cardA, 760, 280, '#ffd23f', { rot: -.05 }); bigText('LATER...', t - m.cardA - .15, 1020, 220, '#fff', { rot: .03 }); return; }
    const zap = during(t, m.zap, m.end), fl = zap && Math.floor(t * 14) % 2, after = t > m.end, lit = t > m.zap;
    if (fl) { fillRect('#101028'); cam(1.05, W / 2, 900, () => { lines(420, 950, 260, 1500, 18, '#ffe94d', 22); skeleton({ x: 420, y: GY, s: 1.18 }); person({ who: 'steve', x: 840, y: GY, s: 1.1, flip: true, look: [.6, 0], propR: mug, aR: [60, 40] }); }, shake(t, 20)); text('BZZZZT!', 1130, 480, 190, { fill: '#ffe94d', stroke: BLACK }); return; }
    const z = kf(t, [[0, 1.08], [m.cardA, 1.0], [m.cardB, 1.15], [m.steve, 1.15], [m.steve + .4, 1], [m.end + .4, 1], [m.end + 1.4, 1.06], [m.fall, 1.06], [m.down, 1]]);
    cam(z, kf(t, [[0, 440], [m.cardA, 540], [m.cardB, 440], [m.steve, 440], [m.steve + .4, 540], [m.fall, 540], [m.down, 440]]), 920, () => {
      room('#ffe8c2', '#ffdca6', '#c97b4a'); windowBox(100, 470, t); garland(200, 6, t); shelf(1390); sofa(-260, '#5fa8d3'); cat({ x: -260, y: GY - 150, s: .9, flip: false, look: [1, t > m.steve ? 0 : .2], eyes: zap || during(t, m.end, m.end + .8) ? 'wide' : 'open', ht: zap ? Math.sin(t * 40) * .1 : 0 });
      if (t < m.cardA) { pine(860, GY + 10, 1.05); gift(700, GY + 60, 120, 100, '#4db8ff', '#fff'); }
      ink(R(960, GY - 200, 60, 84), { fill: '#fff', lw: 8 }); ink(L(980, GY - 170, 980, GY - 155), { lw: 7 }); ink(L(1000, GY - 170, 1000, GY - 155), { lw: 7 });
      ink(O(420, GY + 14, 210, 26), { fill: 'rgba(0,0,0,.16)', c: null });
      if (t < m.cardA) {
        const d = c.talk('bob', t), j = Math.sin(t * 9) * 14 * (t > c.L.l1.t1 - .8 ? 1 : .3);
        person({ who: 'bob', x: 420, y: GY, s: 1.18, m: d, look: [.2, t < 1.2 ? .5 : 0], brow: .3, browUp: 6, aL: [-96, 66 + j], aR: [96, 66 - j], mouth: 'grin', over: ({ sx, sy }) => at(sx, sy + 66, () => tangle(104, t)) });
      } else {
        const f = t > m.fall ? seg(t, m.fall, m.down, 'in') : 0, bounce = t > m.down ? Math.sin(clamp((t - m.down) / .25) * PI) * 22 : 0;
        const soot = after ? '#5a5560' : null, z2 = zap ? shake(t, 14) : [0, 0];
        at(420 + z2[0], GY - bounce, () => person({
          who: 'bob', x: 0, y: 0, s: 1.18, m: zap ? 0 : c.talk('bob', t), skin: soot, hat: after ? false : undefined, eyes: zap ? 'wide' : after ? (t > m.down ? 'x' : 'open') : 'open', noBlink: after,
          look: t < c.L.l4.t0 ? [0, 0] : t < m.zap ? [.9, 0] : [0, 0], brow: t > c.L.l5.t0 && !after ? -.7 : null, browUp: 8, mouth: zap ? 'scream' : after ? 'wobbly' : 'flat', aL: [-150, -46 + Math.sin(t * 3) * 6], aR: [150, -46 - Math.sin(t * 3) * 6], fL: [-22, 0], fR: [22, 0],
          over: ({ sx, sy }) => { // wrapped from hips to armpits
            for (let i = 0; i < 7; i++) { const y = -60 - i * 38; ink(Q([-58 - (i % 2) * 14, y], [0, y + 34], [58 + (i % 3) * 8, y - 14]), { lw: 8, c: '#1d6b3a', amp: 3 }); for (let j = -1; j < 2; j++) { const id = i * 3 + j + 1, dead = id === 10, on = lit && !dead && (after ? Math.floor(t * 4 + id) % 3 : 1); if (on && !I.isOut()) glow(j * 44, y + 12, 62, bulbCols[id % 5] + '', .8); ink(O(j * 44, y + 14, 13, 17), { fill: lit ? (dead ? '#444' : bulbCols[id % 5]) : '#c9c9c9', lw: 6, amp: 1 }); } }
            for (const d of [-1, 1]) for (let i = 1; i < 4; i++) { ink(O(sx + d * i * 42, sy - 6 - i * 6, 11, 14), { fill: lit ? bulbCols[(i + 2 + d) % 5] : '#c9c9c9', lw: 6 }); }
          }, onHead: () => { if (!after) star(0, -190, 44); else for (const d of [-60, -30, 0, 30, 60]) ink(L(d * .9, -78, d * 2, -150 - (60 - Math.abs(d))), { lw: 9, amp: 4 }); }
        }), { rot: -f * PI / 2 * .98 });
        if (after && t < m.fall) for (let i = 0; i < 5; i++) { const q = ((t * .7 + i * .2) % 1); at(420 + Math.sin(i * 9 + t * 3) * 50, GY - 700 - q * 220, () => puff(0, 0, 26 + q * 40, '#8d8a96', i, 5), { a: .75 * (1 - q) }); }
        if (t > m.steve) {
          const x = kf(t, [[m.steve, 1750], [m.steve + .45, 800, 'out']]), r = during(t, m.reach, m.end) ? seg(t, m.reach, m.zap) : 0, sip = during(t, m.end + .85, m.end + 1.5);
          person({ who: 'steve', x, y: GY, s: 1.14, flip: true, m: c.talk('steve', t), look: [r ? -.8 : .7, 0], propR: mug, aR: sip ? [34, -28] : [72, 52], aL: r ? [lerp(-66, -146, r), lerp(118, 88, r)] : [-66, 118], ht: sip ? -.12 : 0 });
          if (r || zap) ink(Q([420, GY - 60], [650, GY + 90], [970, GY - 160]), { lw: 8, c: '#1d6b3a' });
        }
      }
      if (during(t, m.down, m.down + .3)) lines(-150, GY - 30, 130, 230, 8, BLACK, 9);
    }, zap ? shake(t, 18) : during(t, m.down, m.down + .25) ? shake(t, 16) : [0, 0]);
    if (after) fillRect(`rgba(255,255,220,${.9 * (1 - clamp((t - m.end) / .3))})`);
  }
};

/* ---------- 2. santa is stuck ---------- */
const brick = (x, y, w, h) => { ink(R(x, y, w, h), { fill: '#c0563b', lw: 12 }); const c = g(); c.save(); c.beginPath(); c.rect(x + 5, y + 5, w - 10, h - 10); c.clip(); for (let r = 0; r * 44 < h; r++) { ink(L(x, y + r * 44, x + w, y + r * 44), { lw: 5, c: '#8d3a26' }); for (let k = 0; k * 100 < w + 100; k++) ink(L(x + k * 100 - (r % 2) * 50, y + r * 44, x + k * 100 - (r % 2) * 50, y + r * 44 + 44), { lw: 5, c: '#8d3a26' }); } c.restore(); };
const santaLegs = (x, y, o) => sticker(() => { // butt + legs hanging out of the chimney
  ink([...Q([x - 118, y - 140], [x - 142, y + 58], [x, y + 60]), ...Q([x, y + 60], [x + 142, y + 58], [x + 118, y - 140])], { fill: RED, lw: 11, amp: o.amp || 2 }); ink(L(x, y + 6, x, y + 56), { lw: 7 });
  for (const d of [-1, 1]) {
    const f = d < 0 ? o.fL : o.fR, a = [x + d * 58, y + 34], b = [x + f[0], y + f[1]]; const q = Q(a, [x + d * 92 + f[0] * .1, (a[1] + b[1]) / 2], b, 14); ink(q, { lw: 74, c: BLACK, amp: 1.5 }); ink(q, { lw: 54, c: RED, amp: 1.5 });
    ink(O(b[0], b[1], 40, 20), { fill: '#fff', lw: 8 });
    if (d < 0 && o.sock) { ink([...P([b[0] - 24, b[1]], [b[0] - 26, b[1] + 84]), ...Q([b[0] - 30, b[1] + 90], [b[0] - 96, b[1] + 132], [b[0] + 16, b[1] + 126]), ...P([b[0] + 30, b[1] + 100], [b[0] + 26, b[1]])], { fill: '#f4f1d0', lw: 9 }); ink(R(b[0] - 26, b[1] + 26, 52, 14), { fill: '#4dd964', lw: 4 }); ink(O(b[0] - 56, b[1] + 118, 17, 14), { fill: '#ffd9c2', lw: 7 }); }
    else boot(b[0], b[1] + 10, d);
  }
});
const boot = (x, y, d = 1, rot = 0) => at(x, y, () => { ink([...P([-30, 0], [-32, 62]), ...Q([-34, 74], [-34, 96], [-10, 96]), ...Q([60, 98], [96, 88], [58, 58]), ...P([34, 48], [30, 0])], { fill: '#26262f', lw: 9 }); ink(R(-34, -8, 68, 22), { fill: '#fff', lw: 7 }); }, { rot, sx: d });
const stink = (x, y, t, n = 4) => { for (let i = 0; i < n; i++) { const q = (t * .8 + i / n) % 1; at(x + (i - n / 2) * 44, y - q * 150, () => ink(Array.from({ length: 9 }, (_, k) => [Math.sin(k * .9 + t * 6) * 13, -k * 11]), { lw: 10, c: '#7cb518' }), { a: 1 - q }); } };
const stuck = {
  name: 'stuck', music: 'sneaky', build(c) {
    c.wait(.35); c.say('s1'); c.wait(.12); c.say('s2'); c.wait(.25); c.say('s3'); c.wait(.55); c.say('s4', { gap: 0 }); c.wait(.5); c.say('s5'); c.mark('pull'); c.sfx('stretch', { vol: .6 }); c.wait(.95); c.mark('pop'); c.sfx('pop'); c.wait(.55); c.mark('smell'); c.sfx('sting', { vol: .5 }); c.say('s6'); c.wait(.15); c.mark('pull2'); c.sfx('stretch', { vol: .6 }); c.wait(.3); c.say('s7'); c.mark('rumble'); c.stopMusic(); c.sfx('rumble', { vol: .9 }); c.wait(.85); c.say('s8'); c.wait(.25); c.mark('fart'); c.sfx('fart', { vol: 1 }); c.wait(.8); c.mark('launch'); c.sfx('whoosh', { vol: .8 }); c.wait(.4); c.mark('sky'); c.sfx('rocket', { vol: .55 }); c.say('s9', { at: c.t + .15 }); c.wait(.1); c.mark('back'); c.sfx('tinkle', { vol: .4 }); c.wait(.75); c.say('s10'); c.sfx('cough', { vol: .5 }); c.wait(.7);
  }, draw(t, c) {
    const m = c.m;
    if (during(t, m.sky, m.back)) {
      const k = (t - m.sky) / (m.back - m.sky), x = lerp(160, 1500, E.io(k)), y = lerp(1060, 420, E.out(k)) - Math.sin(k * 9) * 20, z = lerp(1, .62, k);
      fillRect(grad(250, 1400, '#0e1a4a', '#2c4a96', '#7d9fe0')); stars(80, t); glow(900, 690, 460, '#fff6c4', .5); ink(O(900, 690, 215), { fill: '#fff6c4', lw: 10 }); for (const [a, b, r] of [[820, 610, 34], [970, 770, 44], [960, 580, 20]]) ink(O(a, b, r), { fill: '#eadf9e', c: null });
      for (let i = 0; i < 15; i++) { const q = k - i * .035; if (q < 0) break; const px = lerp(160, 1500, E.io(q)), py = lerp(1060, 420, E.out(q)) - Math.sin(q * 9) * 20 + 60; at(px - 20, py + 40, () => puff(0, 0, 34 + i * 7, i % 2 ? '#a7c957' : '#7cb518', i, 7), { a: 1 - i / 16 }); }
      ink([...Array.from({ length: 56 }, (_, i) => [-900 + i * 52, 1420 + Math.sin(i * .5) * 22]), [1960, 1950], [1960, 2600], [-900, 2600], [-900, 1950]], { fill: '#fff', lw: 11 });
      at(-250, -70, () => { ink(R(120, 1240, 560, 290), { fill: '#e9b872', lw: 12 }); ink(R(450, 1330, 100, 200), { fill: '#7a4b22', lw: 9 }); ink(R(200, 1320, 150, 120), { fill: '#ffd96b', lw: 9 }); ink(L(275, 1320, 275, 1440), { lw: 7 }); brick(270, 1010, 120, 130); ink(poly([60, 1250], [400, 1030], [740, 1250]), { fill: '#fff', lw: 12 }); }); pine(760, 1440, .7, { snow: 1 }); pine(1330, 1450, .9, { snow: 1 }); pine(-400, 1450, .8, { snow: 1 });
      person({ who: 'santa', x: x + 60 * z, y: y + 220 * z, s: .74 * z + .1, rot: .45 + Math.sin(t * 13) * .14, m: c.talk('santa', t), eyes: 'wide', aL: [-120, -110 + Math.sin(t * 30) * 30], aR: [120, -110 - Math.sin(t * 30) * 30], fL: [-80, -20], fR: [84, -10] });
      snow(t, 60); return;
    }
    const pulling = during(t, m.pull, m.pop) || during(t, m.pull2, m.launch), p2 = t > m.pull2, rum = during(t, m.rumble, m.launch), fart = during(t, m.fart, m.sky), after = t >= m.back, popped = t > m.pop;
    const st = after ? shake(t, 0) : fart ? shake(t, 24) : rum ? shake(t, 9) : [0, 0];
    const z = kf(t, [[0, 1], [c.L.s4.t0 - .5, 1], [c.L.s4.t0, 1.22], [c.L.s5.t0 - .1, 1.22], [c.L.s5.t0 + .1, 1], [m.smell, 1], [m.smell + .2, 1.18], [m.pull2 - .1, 1.18], [m.pull2 + .1, 1], [m.rumble, 1], [m.fart, 1.16], [m.launch, 1], [m.back, 1.15], [c.d, 1.3]]);
    cam(z, after || during(t, m.smell - .05, m.pull2) ? 430 : 540, 930, () => {
      room('#d9efe3', '#c7e6d6', '#a9663a'); garland(190, 6, t); decoTree(-250, GY + 10, 1.05, { t }); gift(-90, GY + 50, 110, 90, '#ff7ad9', '#fff'); gift(-400, GY + 60, 130, 110, '#4db8ff', '#ffd23f'); sofa(1330, '#e07a5f'); if (after) at(1330, GY - 150, () => cat({ x: 0, y: -190, s: .85, eyes: 'x', noBlink: true }), { rot: PI }); else cat({ x: 1330, y: GY - 150, s: .85, flip: true, look: [1, 0], eyes: fart ? 'x' : t > m.smell ? 'twitch' : 'open', rot: fart ? .3 : 0 });
      brick(520, 210, 400, 500); brick(400, 640, 640, 620); ink(R(370, 600, 700, 60), { fill: '#7a4b22', lw: 12 }); ink([[480, 1250], [480, 900], ...Q([480, 860], [720, 740], [960, 860], 12), [960, 900], [960, 1250]], { fill: '#1e1720', lw: 12, closed: true });
      for (const [x, col] of [[430, '#4dd964'], [1010, '#4db8ff']]) { ink(poly([x - 24, 662], [x + 24, 662], [x + 24, 742], [x + 52, 776], [x + 8, 796], [x - 24, 752]), { fill: col, lw: 8 }); ink(R(x - 30, 655, 60, 22), { fill: '#fff', lw: 7 }); }
      ink(L(600, 1236, 850, 1226), { lw: 32, c: '#5b3a1e' }); ink(L(610, 1220, 840, 1240), { lw: 26, c: '#7a4b22' });
      const st1 = pulling ? (Math.sin(t * 22) * .5 + .5) : 0, LX = 720, LY = 850;
      if (t < m.sky && !after) {
        const up = t > m.launch ? -1100 * seg(t, m.launch, m.sky, 'in') : 0, kick = c.talk('santa', t) * 40 + 10, cc = g(); cc.save(); cc.beginPath(); cc.moveTo(-300, 900); cc.lineTo(486, 900); cc.lineTo(486, 868); cc.quadraticCurveTo(720, 748, 954, 868); cc.lineTo(954, 900); cc.lineTo(1500, 900); cc.lineTo(1500, 2200); cc.lineTo(-300, 2200); cc.clip();
        const fl = pulling && !p2 ? [-150 - 60 * st1, 210 + 10 * st1] : pulling ? [-170 - 50 * st1, 214] : [-70 + Math.sin(t * 5) * kick * .5, 232 + Math.sin(t * 7) * 10]; const fr = [74 + Math.sin(t * 5.6 + 1) * kick * .6, 240 + Math.cos(t * 7) * (6 + kick * .5)];
        const tw = c.L.s2; santaLegs(LX, LY + up, { fL: during(t, tw.t0, tw.t1 + .1) ? [-190, 60] : fl, fR: during(t, tw.t0, tw.t1 + .1) ? [190, 60] : fr, sock: popped, amp: rum ? 8 : 2 }); cc.restore();
      }
      if (popped && t < m.sky) stink(LX - 90, LY + 330, t, 4);
      if (popped && !after) { const f = clamp((t - m.pop) / .6), bx = lerp(520, 130, f), by = lerp(1080, GY - 90, f) - Math.sin(f * PI) * 520; sticker(() => boot(bx, by, -1, f < 1 ? t * 14 : 0)); }
      const green = t > m.smell && t < m.back, bx = kf(t, [[0, 60], [.35, 300, 'out'], [m.pull, 300], [m.pull + .1, 330], [m.pop, 330], [m.pop + .15, 230, 'out'], [m.pull2 - .1, 250], [m.pull2 + .05, 330]]);
      if (!after) {
        const lean = pulling ? -.42 - st1 * .16 : during(t, m.pop, m.pop + .3) ? -.5 : 0; const hold = [LX - 160 - 50 * st1, LY + 300];
        const stare = during(t, c.L.s4.t0 - .4, c.L.s5.t0);
        person({ who: 'bob', x: bx, y: GY, s: 1.12, lean, m: c.talk('bob', t), skin: green ? '#c5e86c' : undefined, look: stare ? [0, 0] : pulling ? [.8, .2] : [.9, .1], eyes: fart ? 'wide' : pulling ? 'squeeze' : during(t, m.smell, m.pull2) ? 'twitch' : stare ? 'wide' : 'open', brow: rum ? -.8 : pulling ? .8 : null, mouth: pulling ? (rum ? 'wobbly' : 'grin') : green ? 'wobbly' : stare ? 'flat' : 'smile', aL: pulling ? [(hold[0] - bx) / 1.12 - lean * 140 - 14, 50] : during(t, m.smell, m.pull2) ? [-20, -56] : undefined, aR: pulling ? [(hold[0] - bx) / 1.12 - lean * 140 + 6, 76] : during(t, m.smell, m.pull2) ? [20, -52] : t < m.pull && c.talk('bob', t) > .1 ? [110, 10] : undefined, hatSw: pulling ? -1.4 : undefined });
        if (pulling && !fart) for (let i = 0; i < 3; i++) ink(L(bx - 170 - i * 24, 620 + i * 50, bx - 210 - i * 26, 590 + i * 46), { lw: 8, c: '#4db8ff' });
      }
      if (fart) { const f = t - m.fart; for (let i = 0; i < 40; i++) { const a = PI * .15 + hash(i, 1) * PI * .9, d = clamp(f * 2.2 - hash(i, 2) * .5) * 620; if (d > 0) puff(LX - 20 + Math.cos(a) * d * 1.75, LY + 80 + Math.sin(a) * d * .7, 60 + d * .24, i % 2 ? '#a7c957' : '#7cb518', i); } bubble('PFFFRRRT!', 520, 560, 170, f * 5, { fill: '#5a8f0a', rot: -.1 + Math.sin(t * 40) * .02 }); }
      if (after) {
        const f = t - m.back; for (let i = 0; i < 14; i++) at(hash(i, 3) * 2000 - 460, 700 + hash(i, 4) * 560 - f * 50, () => puff(0, 0, 90 + hash(i, 5) * 60, '#a7c957', i, 0.1), { a: .32 });
        person({ who: 'bob', x: 430, y: GY, s: 1.18, skin: '#6d6a72', eyes: 'open', noBlink: true, noDerp: true, look: [0, 0], mouth: 'flat', m: c.talk('bob', t), hatSw: -1.8 });
        const q = t - c.L.s10.t1; if (q > 0) at(500 + q * 120, 800 - q * 60, () => puff(0, 0, 30 + q * 50, '#7cb518', 1, 6), { a: 1 - q });
      }
    }, st);
    const w = after ? 1 - clamp((t - m.back) / .25) : seg(t, m.launch + .15, m.sky); if (w > 0) fillRect(`rgba(190,220,110,${w})`);
  }
};

/* ---------- 3. grandma's gift ---------- */
const knit = (pts, c, d) => { ink(pts, { fill: c, lw: 11 }); d && d(); };
const sweater = (t, flop = 0) => { const c1 = '#d62839', z = (y, w) => ink(Array.from({ length: 11 }, (_, i) => [-w + i * w / 5, y + (i % 2 ? 11 : -11)]), { lw: 9, c: '#fff', sharp: true }); const sl = (rot, x, y) => at(x, y, () => { ink(R(-34, 0, 68, 170), { fill: c1, lw: 10 }); ink(R(-40, 156, 80, 32), { fill: '#2f9e5b', lw: 8 }); }, { rot }); sl(.75, -96, -96); sl(-.75, 96, -96); knit(poly([-108, -120], [108, -120], [116, 130], [-116, 130]), c1); z(-56, 100); z(84, 106); ink(R(-122, 118, 244, 34), { fill: '#2f9e5b', lw: 9 }); ink(R(-50, -142, 100, 34), { fill: '#2f9e5b', lw: 9 }); sl(Math.sin(t * 5) * .25 + flop, 0, -20); };
const undies = (t) => { const c1 = '#ff9ecb'; knit([...P([-190, -120], [190, -120], [206, 20]), ...Q([200, 40], [70, 40], [60, 150]), ...P([60, 150], [-60, 150]), ...Q([-60, 150], [-70, 40], [-200, 40])], c1); ink(R(-200, -140, 400, 42), { fill: '#fff', lw: 10 }); for (const d of [-1, 1]) { ink(O(d * 54, -30, 24), { fill: '#fff', lw: 7 }); ink(O(d * 48, -24, 7), { fill: BLACK, lw: 3 }); ink(P([d * 70, -60], [d * 104, -90]), { lw: 8, c: '#7a4b22' }); ink(P([d * 88, -76], [d * 116, -70]), { lw: 8, c: '#7a4b22' }); } puff(Math.sin(t * 14) * 8, 42, 40, RED, 2); };
const gran = {
  name: 'gran', music: 'deck', build(c) {
    c.wait(.3); c.say('g1'); c.wait(.1); c.mark('open'); c.sfx('pop'); c.wait(.45); c.mark('hold'); c.sfx('boing', { vol: .6 }); c.wait(.4); c.say('g2'); c.wait(.3); c.say('g3'); c.wait(.35); c.mark('zoom'); c.sfx('creak', { vol: .4 }); c.wait(.55); c.say('g4'); c.wait(.35); c.mark('zoomout'); c.say('g5'); c.mark('und'); c.sfx('tada', { vol: .6 }); c.sfx('jingle', { vol: .7 }); c.wait(1.5); c.mark('cut'); c.sfx('sad', { vol: .7 }); c.wait(1.25); c.mark('st'); c.wait(.55); c.sfx('slurp', { vol: .4 }); c.wait(.35); c.say('g6'); c.wait(.3); c.say('g7'); c.wait(.25); c.mark('kev'); c.sfx('jingle', { vol: .35 }); c.wait(1.0); c.say('g8'); c.wait(.9);
  }, draw(t, c) {
    const m = c.m, cut = t > m.cut, zi = during(t, m.zoom, m.zoomout), z = cut ? kf(t, [[m.cut, 1.2], [m.st, 1.12], [m.st + .3, 1]]) : zi ? 1.95 : during(t, m.und, m.cut) ? kf(t, [[m.und, 1], [m.und + .7, 1], [m.cut, 1.22]]) : 1;
    cam(z, zi ? 330 : cut ? kf(t, [[m.st, 420], [m.st + .3, 540]]) : 540, zi ? 830 : 930, () => {
      room('#ffd9df', '#ffc9d2', '#8c5e9e'); garland(210, 6, t); lamp(-60); sofa(-300, '#9b7ede'); decoTree(1370, GY + 10, 1.1, { t }); gift(1190, GY + 60, 120, 100, '#4dd964', RED); if (!cut) cat({ x: -300, y: GY - 150, s: .85, look: [1, 0], eyes: t > m.und ? 'wide' : 'open' }); if (!cut) windowBox(415, 420, t); else { ink(R(900, 480, 300, 230), { fill: '#fff', lw: 16, c: '#c08a00' }); ink(O(1050, 600, 62), { lw: 8 }); eyesMini(1050, 590); }
      ink(O(540, GY + 60, 500, 66), { fill: '#ffb703', lw: 9 }); ink(O(540, GY + 60, 430, 48), { c: '#fff', lw: 7 });
      if (!cut) {
        const has = t > m.hold, und = t > m.und, bt = c.talk('bob', t), gt = c.talk('grandma', t);
        person({ who: 'grandma', x: 800, y: GY + 10, s: 1.0, flip: true, lean: .16, seed: 2, m: gt, look: [.6, 0], eyes: und ? 'happy' : during(t, c.L.g3.t0 - .1, c.L.g3.t1 + .2) ? 'closed' : 'open', aL: und ? [-150, -120] : [-60, 100 - gt * 40], aR: und ? [150, -120] : t < m.open ? [120, 40] : [64, 100 - gt * 60] });
        person({ who: 'bob', x: 320, y: GY + 10, s: 1.12, m: bt, look: und ? [1, -.2] : zi ? [0, 0] : t < m.open ? [.7, .2] : has && t < c.L.g3.t0 ? [0, .7] : [.8, 0], noBlink: zi, eyes: und ? 'wide' : zi ? 'twitch' : 'open', mouth: und ? 'scream' : zi ? 'grin' : has ? 'frown' : 'grin', brow: und ? -.9 : has ? -.5 : null, browUp: 6, aL: has && !und ? [-104, -10] : und ? [-56, -58] : [-50, 70], aR: has && !und ? [104, -10] : und ? [56, -58] : [80, 60], hatSw: und ? -1.6 : undefined });
        if (has && !und) at(320, GY - 180, () => sticker(() => sweater(t)), { sx: .92 * E.elastic(clamp((t - m.hold) / .6)) });
        if (und) at(800, GY - 440, () => sticker(() => undies(t)), { sx: 1.05 * E.elastic(clamp((t - m.und) / .7)), rot: Math.sin(t * 8) * .05 });
        const gx = kf(t, [[.2, 640], [.9, 470]]), f = t - m.open; if (t < m.hold) { sticker(() => { ink(R(gx - 105, GY - 250, 210, 170), { fill: '#4db8ff' }); ink(R(gx - 18, GY - 250, 36, 170), { fill: '#ffd23f', lw: 6 }); }); at(gx, GY - 262 - (f > 0 ? f * 900 : 0), () => sticker(() => { ink(R(-118, -20, 236, 46), { fill: '#2f8fd6' }); ink(O(-32, -40, 34, 20), { fill: '#ffd23f', lw: 7 }); ink(O(32, -40, 34, 20), { fill: '#ffd23f', lw: 7 }); }), { rot: f > 0 ? f * 5 : 0 }); }
        if (und) lines(800, GY - 440, 300, 380, 14, '#fff', 12);
      } else {
        const itch = Math.sin(t * 30) * 12;
        person({ who: 'bob', x: 400, y: GY + 10, s: 1.2, m: c.talk('bob', t), eyes: 'open', noDerp: true, noBlink: true, look: t > m.kev + .3 ? [-.5, .8] : t > m.st + .3 ? [.9, 0] : [0, 0], mouth: 'frown', brow: -.4, aL: [-70, 40 + itch], aR: [88, 110], hatSw: 1.6, over: ({ sx, sy, hy }) => { at(0, hy + 20, () => undies(t), { sx: .56 }); at(sx, sy + 66, () => sweater(t, .1), { sx: .62 }); } });
        if (t > m.st) person({ who: 'steve', x: kf(t, [[m.st, 1750], [m.st + .5, 800, 'out']]), y: GY + 10, s: 1.12, flip: true, m: c.talk('steve', t), look: [.7, .2], propR: mug, aR: during(t, m.st + .55, m.st + .95) ? [30, -28] : [74, 50] });
        if (t > m.kev) { const x = kf(t, [[m.kev, -750], [m.kev + .9, 90, 'lin'], [c.L.g8.t1 + .15, 90], [c.L.g8.t1 + 1.2, 900, 'lin']]), mv = !during(t, m.kev + .9, c.L.g8.t1 + .15); cat({ x, y: GY + 120, s: .95, pose: mv ? 'walk' : 'sit', sweater: true, m: c.talk('kevin', t), eyes: 'half', look: mv ? [.6, 0] : [0, 0] }); }
      }
    });
  }
};
const eyesMini = (x, y) => { for (const d of [-20, 20]) ink(O(x + d, y, 12), { fill: '#fff', lw: 5 }); for (const d of [-20, 20]) ink(O(x + d, y, 3), { fill: BLACK, lw: 3 }); ink(Q([x - 22, y + 30], [x, y + 46], [x + 22, y + 30]), { lw: 6 }); };

/* ---------- 4. mistletoe ---------- */
const mistle = {
  name: 'mistle', music: 'romance', build(c) {
    c.wait(.7); c.say('m1'); c.wait(.45); c.mark('jen'); c.wait(.45); c.say('m2'); c.wait(.1); c.say('m3'); c.sfx('sparkle', { vol: .6 }); c.wait(.55); c.mark('scratch'); c.sfx('scratch'); c.stopMusic(); c.wait(.35); c.say('m4'); c.mark('cr'); c.sfx('cricket', { vol: .7 }); c.wait(1.35); c.mark('grab'); c.sfx('pop', { vol: .6 }); c.wait(.4); c.mark('eat'); c.sfx('crunch'); c.wait(.95); c.say('m5'); c.wait(.2); c.mark('deer'); c.wait(.45); c.mark('lick'); c.sfx('lick'); c.wait(.75); c.mark('photo'); c.sfx('camera'); c.wait(.5); c.say('m6'); c.wait(.7);
  }, draw(t, c) {
    const m = c.m, cold = t > m.scratch, close = during(t, m.scratch, c.L.m4.t1), z = close ? 1.0 : during(t, m.cr, m.grab) ? kf(t, [[m.cr, 1], [m.grab, 1.35]]) : 1;
    cam(z, z > 1 ? lerp(540, 400, (z - 1) / .35) : 540, z > 1 ? lerp(930, 850, (z - 1) / .35) : 930, () => {
      if (!cold) { room('#ffc4d6', '#ffb3c9', '#b5476f'); for (let i = 0; i < 18; i++) { const q = (t * .22 + hash(i, 1)) % 1; at(hash(i, 2) * 2000 - 460, 1250 - q * 950, () => heart(0, 0, 24 + hash(i, 3) * 26, ['#ff4d6d', '#ff8fa3', '#fff'][i % 3]), { a: Math.sin(q * PI), rot: Math.sin(t * 2 + i) * .3 }); } } else room('#dfe6ea', '#d3dce1', '#8d99a6');
      lamp(-300); sofa(1330, cold ? '#8a9aa8' : '#ff5d8f'); cat({ x: 1330, y: GY - 150, s: .85, flip: true, look: [1, t > m.lick ? 0 : -.2], eyes: t > m.lick ? 'wide' : cold ? 'half' : 'open' }); ink(R(610, 480, 390, GY - 520), { fill: cold ? '#b9c4cc' : '#ff8fab', lw: 14 }); ink(O(950, 890, 17), { fill: '#ffd23f', lw: 7 });
      const by = 520, eaten = t > m.eat, bx = 390;
      if (t < m.grab) { ink(L(bx, 100, bx, by - 60), { lw: 7, c: RED }); at(bx, by, () => sticker(() => { ink(O(0, -84, 14), { fill: RED, lw: 6 }); broccoli(); }), { rot: Math.sin(t * 2.2) * .12, sx: 1.1 }); }
      else ink(L(bx, 120, bx, by - 70), { lw: 7, c: RED });
      const chew = during(t, m.eat, c.L.m5.t0 - .05), lk = t > m.lick, w = during(t, c.L.m3.t0 + .5, m.scratch);
      person({ who: 'bob', x: bx, y: GY, s: 1.14, m: c.talk('bob', t), blush: !cold, eyes: lk ? 'wide' : t < m.jen ? 'closed' : w ? (Math.floor(t * 5) % 2 ? 'half' : 'open') : 'open', look: t < m.scratch ? [.8, w ? -.3 : 0] : t < m.cr ? [0, -1] : [0, 0], noBlink: cold, brow: w ? Math.sin(t * 22) * .5 : null, browUp: w ? Math.sin(t * 22) * 14 + 8 : 0, mouth: t < m.jen ? 'pucker' : chew ? 'chew' : lk ? 'wobbly' : cold ? 'flat' : 'smile', ht: t < m.jen ? .12 : lk ? .2 : 0, lean: t < m.jen ? .1 : 0, aL: [-66, 116], aR: during(t, m.grab, m.eat + .7) ? [46, t > m.eat ? -34 : 10] : during(t, c.L.m3.t0, m.scratch) ? [70, -150] : [66, 116], propR: during(t, m.grab, m.eat + .7) ? () => at(0, -30, () => broccoli(), { sx: t > m.eat ? .5 : .8 }) : null, hatSw: t < m.jen ? -.8 : undefined, onHead: lk ? () => { for (const [x, y] of [[-50, 60], [60, 40], [30, 84]]) ink(O(x, y + ((t - m.lick) * 30) % 40, 10, 16), { fill: '#a8e0ff', lw: 5 }); } : null });
      if (chew) for (let i = 0; i < 7; i++) { const q = (t * 2.6 + i / 7) % 1; ink(O(bx + (hash(i, 1) - .5) * 220 * q, GY - 420 + q * q * 260, 8), { fill: '#3f9b3a', lw: 4 }); }
      if (t > m.jen) person({ who: 'jenny', x: kf(t, [[m.jen, 1750], [m.jen + .45, 800, 'out']]), y: GY, s: 1.08, flip: true, seed: 1, m: c.talk('jenny', t), look: during(t, c.L.m3.t0 + .3, c.L.m4.t0 + .4) ? [.6, -.9] : [.7, 0], eyes: t > m.photo ? 'happy' : 'open', mouth: t > m.photo ? 'grin' : cold ? 'flat' : 'smile', brow: during(t, m.scratch, m.deer) ? [.5, -.4] : null, browUp: 6, aR: t > m.lick + .35 ? [118, -46] : c.talk('jenny', t) > .1 ? [84, 40] : undefined, propR: t > m.lick + .35 ? () => { ink(R(-22, -72, 48, 82), { fill: '#26262f', lw: 7 }); ink(O(-6, -56, 7), { fill: '#4db8ff', lw: 4 }); } : null });
      if (t > m.deer) { reindeer({ x: kf(t, [[m.deer, -900], [m.lick, -60, 'out']]), y: GY + 40, s: 1.12, tongue: lk ? .5 + .5 * Math.abs(Math.sin((t - m.lick) * 7)) : 0, dip: 20, walk: t < m.lick }); }
      if (close) { at(790, 560, () => { }, {}); ink(Q([80, 420], [180, 400], [315, 480]), { lw: 14, c: RED }); ink(P([262, 486], [318, 482], [300, 428]), { lw: 14, c: RED }); bubble('BROCCOLI', -160, 470, 120, (t - m.scratch - .5) * 4, { fill: '#2f8f2a', rot: .05 }); }
    }, during(t, m.scratch, m.scratch + .2) ? shake(t, 14) : [0, 0]);
    if (t > m.photo) { const f = t - m.photo; fillRect(`rgba(255,255,255,${1 - clamp(f / .35)})`); }
  }
};

/* ---------- 5. snowman ---------- */
const sman = {
  name: 'snowman', music: 'housetop', build(c) {
    c.wait(.35); c.mark('put'); c.sfx('squish', { vol: .7 }); c.wait(.45); c.mark('magic'); c.sfx('sparkle'); c.wait(.65); c.mark('alive'); c.sfx('boing', { vol: .5 }); c.say('w1'); c.wait(.15); c.say('w2'); c.wait(.15); c.say('w3'); c.mark('deer'); c.sfx('gallop', { vol: .6 }); c.wait(.5); c.mark('bite'); c.sfx('crunch'); c.wait(.8); c.mark('leave'); c.wait(.5); c.say('w4'); c.wait(.25); c.say('w5'); c.mark('dig'); c.sfx('whoosh', { vol: .5 }); c.wait(.3); c.mark('fish'); c.sfx('splat'); c.wait(.7); c.say('w6'); c.wait(.55); c.mark('sad'); c.sfx('sad', { vol: .5 }); c.wait(.3); c.say('w7'); c.wait(.1); c.sfx('rimshot', { vol: .8 }); c.wait(.55); c.mark('kev'); c.wait(.7); c.mark('chomp'); c.sfx('crunch'); c.wait(.75); c.mark('burp'); c.sfx('burp', { vol: .8 }); c.wait(.55); c.say('w8'); c.wait(.7);
  }, draw(t, c) {
    const m = c.m, z = kf(t, [[0, 1.06], [m.magic, 1], [c.L.w4.t0 - .3, 1], [c.L.w4.t0, 1.25], [c.L.w5.t0 - .1, 1.25], [c.L.w5.t0 + .1, 1], [m.sad, 1.05], [m.kev - .1, 1.35], [m.kev + .1, 1]]), k2 = clamp((z - 1) / .3);
    cam(z, lerp(540, 690, k2), lerp(930, 860, k2), () => {
      fillRect(grad(250, 1200, '#7cc6ff', '#c9ecff')); ink(O(-220, 520, 80), { fill: '#ffe066', lw: 9 }); lines(-220, 520, 105, 140, 10, '#ffb703', 10); for (const [x, y] of [[150, 470], [1010, 450], [1390, 560]]) puff(x + Math.sin(t * .4) * 20, y, 90, '#fff', x);
      ink([[-900, 1060], ...Q([-900, 1040], [-150, 800], [500, 1050], 22), ...Q([500, 1050], [1200, 820], [1960, 1060], 22), [1960, 1950], [1960, 2600], [-900, 2600], [-900, 1950]], { fill: '#e3f1ff', lw: 9 }); pine(90, 1130, .62, { snow: 1 }); pine(980, 1110, .5, { snow: 1 }); pine(-330, 1200, 1.05, { snow: 1 }); pine(-90, 1130, .55, { snow: 1 }); pine(1420, 1200, 1.1, { snow: 1 }); pine(1200, 1130, .6, { snow: 1 });
      ink([...Array.from({ length: 56 }, (_, i) => [-900 + i * 52, 1240 + Math.sin(i * .6) * 14]), [1960, 1950], [1960, 2600], [-900, 2600], [-900, 1950]], { fill: '#fff', lw: 11 });
      const al = t > m.alive, bit = t > m.bite, fishy = t > m.fish, hop = during(t, c.L.w1.t0, c.L.w1.t1) ? Math.abs(Math.sin((t - m.alive) * 9)) : 0;
      if (during(t, m.magic, m.alive + .3)) glow(700, 900, 420, '#fff3a0', .9);
      snowman({ x: 700, y: GY + 20 - hop * 90, s: 1.12, sq: 1 + hop * .06, alive: al, m: c.talk('snowman', t), nose: t > m.chomp ? null : fishy ? 'fish' : t > m.put && !bit ? 'carrot' : null, armUp: hop, eyes: during(t, c.L.w1.t0, c.L.w1.t1) ? 'happy' : during(t, m.bite, m.leave + .3) ? 'wide' : t > m.chomp ? 'wide' : t > m.sad ? 'half' : 'open', look: t > m.kev ? [.9, .2] : during(t, c.L.w2.t0 + .4, m.deer) ? [0, .8] : t > c.L.w6.t0 && t < m.sad ? [-.9, .1] : [0, .1], mouth: t > m.sad ? 'frown' : bit ? 'flat' : 'smile', brow: t > m.sad ? -.8 : during(t, c.L.w2.t0, c.L.w2.t1) ? [.4, -.4] : null, ht: during(t, m.bite, m.bite + .2) ? -.25 : during(t, c.L.w2.t0, c.L.w2.t1) ? .12 : 0 });
      if (during(t, m.magic, m.alive + .4)) for (let i = 0; i < 14; i++) { const a = i * .45 + t * 4, r = 170 + (i % 4) * 60; star(700 + Math.cos(a) * r, 880 + Math.sin(a) * r * 1.2, 16 + (i % 3) * 9); }
      const away = during(t, m.dig, m.fish);
      const put = t < m.magic; person({ who: 'bob', x: put ? 370 : 270, y: GY + 30, s: 1.08, m: c.talk('bob', t), look: [.9, -.1], eyes: during(t, m.deer, c.L.w5.t0) ? 'wide' : fishy ? 'happy' : 'open', mouth: during(t, m.bite, c.L.w5.t0) ? 'o' : 'grin', brow: during(t, m.bite, c.L.w5.t0) ? -.7 : null, aR: put ? [lerp(100, 226, seg(t, .1, m.put)), -36] : away || during(t, m.fish, m.fish + .25) ? [230, -30] : during(t, c.L.w3.t0, c.L.w3.t1) ? [130, -20] : fishy ? [80, 0] : during(t, c.L.w5.t0, m.dig) ? [70, -120] : undefined, propR: t < m.put ? () => carrot() : during(t, c.L.w5.t0 + .5, m.fish) ? () => C.fish() : null });
      if (t > m.deer && t < m.leave + .6) { const x = kf(t, [[m.deer, 2150], [m.bite, 1150, 'out'], [m.leave, 1150], [m.leave + .55, 2150, 'in']]); reindeer({ x, y: GY + 60, s: 1.12, flip: true, chew: bit, dip: -28, walk: t < m.bite || t > m.leave }); if (during(t, m.bite, m.bite + .25)) { lines(790, 830, 70, 170, 10, '#ff8c1a', 14); } }
      if (during(t, m.bite, m.bite + .7)) bubble('CHOMP!', 380, 560, 190, (t - m.bite) * 6, { fill: '#ff6b00', rot: -.08 });
      if (during(t, m.fish, m.fish + .7)) bubble('SPLAT!', 1130, 560, 190, (t - m.fish) * 6, { fill: '#1b84d6', rot: .07 });
      if (fishy && t < m.chomp) stink(800, 840, t, 3);
      if (t > m.kev) { const up = seg(t, m.chomp - .25, m.chomp, 'out') * (1 - seg(t, m.chomp + .1, m.chomp + .35, 'in')), x = kf(t, [[m.kev, 1900], [m.chomp - .25, 1130, 'lin'], [m.chomp, 960]]); cat({ x, y: GY + 50 - up * 250, s: 1.0, flip: true, pose: t < m.chomp + .35 ? 'walk' : 'sit', chew: during(t, m.chomp, m.burp), m: during(t, m.burp, m.burp + .4) ? .9 : 0, eyes: t > m.burp ? 'happy' : 'wide', look: [.4, 0], onHead: during(t, m.chomp, m.burp) ? () => at(34, 40, () => C.fish(), { sx: .7 }) : null }); if (during(t, m.burp, m.burp + .6)) bubble('BUUURP!', 1240, 640, 140, (t - m.burp) * 6, { fill: '#7cb518', rot: .08 }); }
    }, during(t, m.bite, m.bite + .15) || during(t, m.fish, m.fish + .15) ? shake(t, 14) : [0, 0]);
    snow(t, 45); if (t > m.sad && t < m.kev) fillRect(`rgba(30,60,120,${.28 * seg(t, m.sad, m.sad + .4)})`);
  }
};

/* ---------- 6. the carol ---------- */
const book = () => { ink(poly([-62, -26], [0, -8], [62, -26], [62, 44], [0, 62], [-62, 44]), { fill: '#fff', lw: 8 }); ink(L(0, -8, 0, 62), { lw: 7 }); for (const y of [0, 16, 32]) { ink(L(-48, y - 14, -14, y - 4), { lw: 4, c: '#888' }); ink(L(48, y - 14, 14, y - 4), { lw: 4, c: '#888' }); } };
const CREW = [['bob', 190, 1.0], ['grandma', 425, .92], ['steve', 660, 1.0], ['jenny', 890, .95]];
const nightStreet = t => { fillRect(grad(250, 1250, '#131d52', '#34509c', '#86a8e6')); stars(60, t); for (const [x, c, h] of [[-570, '#7fb0a3', 300], [-200, '#c97a8f', 370], [170, '#d98e5f', 330], [540, '#7fb0a3', 390], [910, '#c97a8f', 320], [1280, '#8f86c9', 380], [1650, '#d98e5f', 310]]) { ink(R(x - 160, 1150 - h, 320, h + 30), { fill: c, lw: 11 }); ink(poly([x - 200, 1160 - h], [x, 1000 - h], [x + 200, 1160 - h]), { fill: '#fff', lw: 11 }); for (const d of [-85, 85]) { ink(R(x + d - 42, 1220 - h, 84, 90), { fill: '#ffd96b', lw: 8 }); ink(L(x + d, 1220 - h, x + d, 1310 - h), { lw: 6 }); } } ink([...Array.from({ length: 56 }, (_, i) => [-900 + i * 52, 1165 + Math.sin(i * .7) * 10]), [1960, 1950], [1960, 2600], [-900, 2600], [-900, 1950]], { fill: '#fff', lw: 11 }); };
const carol = {
  name: 'carol', music: 'wish', build(c, V) {
    c.wait(.35); c.mark('sing'); for (const [w] of CREW) c.say('sing_' + w, { at: c.t, hold: true }); const D = V._song.dur; c.sfx('fall', { at: c.t + D - 1.75, vol: .6 }); c.say('c1', { at: c.t + D - 1.85, hold: true }); c.mark('shadow', c.t + D - 1.85); c.wait(D); c.mark('hit'); c.stopMusic(); c.sfx('crash'); c.sfx('thud'); c.wait(1.25); c.sfx('cricket', { vol: .5 }); c.wait(.5); c.say('c2'); c.wait(.5); c.say('c3'); c.wait(.55); c.mark('kev'); c.say('c4'); c.wait(.8);
  }, draw(t, c, V) {
    const m = c.m, hit = t > m.hit, f = t - m.hit, s = t - m.sing, b = s / (60 / 168); // beats
    const z = kf(t, [[0, 1], [m.sing + 3.0, 1], [m.sing + 3.02, 1.7], [m.sing + 4.2, 1.75], [m.sing + 4.22, 1.7], [m.sing + 5.5, 1.8], [m.sing + 5.52, 1], [m.kev - .1, 1], [m.kev, 1.7]]), cx = during(s, 3.01, 4.21) ? 330 : during(s, 4.21, 5.51) ? 700 : t > m.kev ? 1130 : 540;
    cam(z, cx, t > m.kev ? 1130 : z > 1.5 ? 900 : hit ? lerp(930, 1010, seg(f, .5, 1.1)) : 930, () => {
      nightStreet(t); const sh = seg(t, m.shadow, m.hit);
      snowman({ x: 545, y: 1200, s: .84, alive: true, nose: 'fish', eyes: hit ? 'wide' : 'half', mouth: hit ? 'o' : 'frown', look: hit ? [-.9, .2] : [0, 0], ht: Math.sin(b * PI) * .05 });
      if (sh && !hit) ink(O(190, GY + 70, 60 + 150 * sh, 12 + 26 * sh), { fill: 'rgba(20,20,50,.35)', c: null });
      CREW.forEach(([who, x, sc], i) => {
        if (hit && who === 'bob') return; const mm = !hit && s > 0 ? c.lineEnv('sing_' + who, t) : 0, bo = !hit && s > 0 ? Math.abs(Math.sin(b * PI / 2 + i * .4)) : 0, j = hit ? Math.sin(clamp(f / .35) * PI) * 120 : 0; const st = who === 'steve';
        person({ who, x: x + (hit ? E.out(clamp(f / .3)) * [0, 175, 110, 55][i] : 0), y: GY + 70 - j - (st ? 0 : bo * 26), s: sc * 1.02, seed: i, m: mm * (st ? .55 : 1), ht: st ? 0 : Math.sin(b * PI / 2 + i) * .13, eyes: hit ? 'wide' : st ? 'half' : who === 'bob' ? (t > m.shadow + .5 ? 'wide' : 'closed') : 'happy', look: hit ? [-1, .3] : t > m.shadow ? [0, -.8] : [0, 0], mouth: hit ? 'o' : 'smile', brow: hit ? -.6 : null, aL: [-46, 62], aR: [46, 62], over: ({ sx, sy }) => at(sx, sy + 74, book, { sx: .95 }), skin: undefined, hatSw: undefined, onHead: hit && f > .2 ? () => ink([...Q([-60, -112], [0, -170], [60, -112])], { fill: '#fff', lw: 8 }) : null });
      });
      cat({ x: 1160, y: GY + 90, s: .95, m: c.talk('kevin', t), eyes: hit && f < 1.2 ? 'wide' : 'half', look: t > m.kev ? [0, 0] : [-1, 0], ht: !hit && s > 0 ? .1 : 0 });
      if (!hit && s > 0) for (let i = 0; i < 7; i++) { const q = (t * .5 + i / 7) % 1; at(-60 + i * 200 + Math.sin(t * 3 + i) * 24, 800 - q * 360, () => { ink(O(0, 0, 17, 13), { fill: '#ffd23f', lw: 6 }); ink(P([15, -2], [15, -66], [42, -50]), { lw: 8, c: '#ffd23f' }); }, { a: Math.sin(q * PI), rot: Math.sin(t * 4 + i) * .25 }); }
      if (sh > .55 && !hit) { const q = (sh - .55) / .45; person({ who: 'santa', x: 200, y: lerp(-200, 1180, q * q), s: .95, rot: Math.sin(t * 20) * .2 + PI, m: .9, eyes: 'wide', aL: [-140, -60], aR: [140, -60] }); }
      if (hit) {
        ink(O(330, GY + 92, 330, 50), { fill: '#c4d8f5', lw: 10 });
        sticker(() => { const bx = 170, by = GY + 84, tw = Math.sin(t * 9) * 7; ink(L(bx + 40, by, bx + 130, by + 6), { lw: 14 }); ink(L(bx + 260, by + 10, bx + 400, by + 14), { lw: 12 }); ink(L(bx + 392, by + 14, bx + 398, by - 22 + tw), { lw: 14 }); ink(L(bx + 70, by, bx + 30, by + 50), { lw: 11 }); ink(O(bx + 26, by + 54, 12), { fill: '#fff', lw: 7 }); });
        C.headOnly({ who: 'bob', x: 128, y: GY + 52, s: .95, ht: -.32, eyes: 'spiral', mouth: 'wobbly', m: c.lineEnv('c3', t), hatSw: 1.8 });
        const sq = 1 + .25 * Math.exp(-f * 5) * Math.sin(f * 26); person({ who: 'santa', x: 360, y: GY + 78, s: 1.02, crouch: 88, sq, m: c.lineEnv('c2', t), fL: [-140, -8], fR: [140, -8], aL: [-120, 60 - 90 * (c.lineEnv('c2', t) > .1)], aR: [120, 60 - 90 * (c.lineEnv('c2', t) > .1)], eyes: t < c.L.c2.t0 - .3 ? 'spiral' : 'happy' });
        if (f < .5) { lines(330, GY - 60, 200, 340 + f * 700, 14, '#ffd23f', 20); for (let i = 0; i < 8; i++) puff(330 + (i - 3.5) * 110 * (1 + f), GY + 60 - f * 120, 80 * (1 - f), '#fff', i); }
        if (t > c.L.c3.t0) for (let i = 0; i < 4; i++) { const a = t * 5 + i * PI / 2; star(140 + Math.cos(a) * 95, GY - 120 + Math.sin(a) * 22, 17); }
      }
    }, hit && f < .5 ? shake(t, 34 * (1 - f * 2)) : [0, 0]);
    snow(t, 70); if (hit) fillRect(`rgba(255,255,255,${1 - clamp(f / .18)})`);
  }
};

/* ---------- end card ---------- */
const end = {
  name: 'end', music: 'finale', build(c) { c.sfx('tada', { vol: .4 }); c.wait(1.0); c.say('e1'); c.wait(.25); c.mark('butt'); c.sfx('fart', { vol: .55, len: .45 }); c.wait(1.6); }, draw(t, c) {
    fillRect('#c81d33'); const q = g(); q.save(); q.translate(W / 2, 1000); q.rotate(-t * .12); q.fillStyle = '#dc2f45'; for (let i = 0; i < 14; i++) { q.beginPath(); q.moveTo(0, 0); q.arc(0, 0, 1600, i * PI / 7, i * PI / 7 + PI / 14); q.fill(); } q.restore(); garland(165, 6, t);
    bigText('MERRY CHRISTMAS!', t, 540, 200, '#ffd23f', { rot: -.02 });
    ink([...Array.from({ length: 56 }, (_, i) => [-900 + i * 52, 1190 + Math.sin(i * .5) * 12]), [1960, 1950], [1960, 2600], [-900, 2600], [-900, 1950]], { fill: '#fff', lw: 11 }); const b = k => -Math.abs(Math.sin(t * 5.2 + k)) * 46, bt = t > c.m.butt;
    reindeer({ x: -270, y: 1270, s: .85, dip: b(2) * .3 }); person({ who: 'santa', x: 1360, y: 1280 + b(1) * .5, s: .92, eyes: bt ? 'wide' : 'happy', seed: 3, aL: [-130, -100], aR: [130, -100] }); snowman({ x: 800, y: 1270 + b(3) * .5, s: .86, alive: true, nose: 'fish', mouth: bt ? 'o' : 'frown', eyes: bt ? 'wide' : 'half', armUp: .6 });
    person({ who: 'grandma', x: 190, y: 1290 + b(0), s: .92, eyes: bt ? 'wide' : 'happy', look: bt ? [1, 0] : [0, 0], aL: [-100, -110], aR: [100, -110], seed: 1 }); person({ who: 'steve', x: 1160, y: 1300, s: .92, propR: mug, aR: [70, 50], seed: 2, look: bt ? [-1, 0] : [0, 0] }); person({ who: 'jenny', x: 1000, y: 1310 + b(1.5), s: .88, eyes: bt ? 'wide' : 'happy', look: bt ? [-1, 0] : [0, 0], aL: [-100, -110], aR: [100, -110], seed: 4 });
    person({ who: 'bob', x: 510, y: 1315 + (bt ? 0 : b(.7)), s: 1.02, eyes: bt ? 'closed' : 'open', mouth: 'grin', blush: bt, aL: bt ? [-60, 100] : [-120, -120 + Math.sin(t * 12) * 20], aR: bt ? [60, 100] : [120, -120 - Math.sin(t * 12) * 20], over: () => at(0, -230, () => sweater(t), { sx: .55 }) });
    cat({ x: 330, y: 1330, s: .72, look: bt ? [1, 0] : [0, 0], eyes: bt ? 'x' : 'half', noBlink: bt });
    if (bt) { const f = t - c.m.butt; for (let i = 0; i < 3; i++) at(420 - f * 60 - i * 34, 1210 - i * 24 - f * 40, () => puff(0, 0, 26 + f * 30 + i * 8, '#a7c957', i, 7), { a: 1 - f * .5 }); }
    snow(t, 60);
  }
};

/* ---------- the cat vs the tree ---------- */
const catTree = {
  name: 'cat', music: 'mountain', build(c) {
    c.wait(.4); c.say('k1'); c.wait(.3); c.say('k2'); c.wait(.25); c.mark('p1'); c.sfx('tick'); c.wait(.55); c.say('k3'); c.wait(.35); c.mark('p2'); c.sfx('tick'); c.wait(.55); c.say('k4'); c.wait(.55); c.mark('p3'); c.sfx('tick'); c.wait(.5); c.mark('smash'); c.stopMusic(); c.sfx('tinkle'); c.sfx('splat', { vol: .4 }); c.wait(.9); c.say('k5'); c.wait(.35); c.say('k6'); c.wait(.25);
    c.mark('dash'); c.sfx('gallop', { vol: .8 }); c.wait(.4); c.mark('climb'); c.sfx('creak', { vol: .8 }); c.say('k7'); c.mark('fall'); c.sfx('fall', { vol: .35, at: c.t - .5 }); c.wait(.75); c.mark('down'); c.sfx('crash'); c.sfx('thud'); c.wait(1.2); c.sfx('ding', { vol: .4 }); c.say('k8'); c.wait(.55); c.say('k9'); c.wait(.7); c.say('k10'); c.sfx('rimshot', { vol: .7 }); c.wait(1.0);
  }, draw(t, c) {
    const m = c.m, down = t > m.down, f = t - m.down, fall = seg(t, m.fall, m.down, 'in'), climb = t > m.climb && t < m.fall;
    const z = kf(t, [[c.L.k1.t1, 1], [c.L.k2.t0, 1.25], [c.L.k4.t1, 1.25], [m.p3, 1.5], [m.smash + .7, 1.5], [m.smash + .75, 1], [c.L.k6.t0 - .05, 1], [c.L.k6.t0, 1.7], [m.dash - .05, 1.7], [m.dash, 1], [m.down + .8, 1], [c.L.k8.t0, 1.2], [c.d, 1.35]]);
    const cx = z <= 1 ? 540 : during(t, c.L.k6.t0 - .06, m.dash) ? 620 : t > m.down ? 440 : 600;
    cam(z, z > 1 ? cx : 540, z > 1.3 ? 1000 : 930, () => {
      room('#cfe3ff', '#bcd6fb', '#b06b45'); garland(200, 6, t); windowBox(150, 470, t); frame(-260, 640, 230, 260, () => { ink(O(-260, 640, 66, 60), { lw: 8 }); eyesMini(-260, 630); }); lamp(-420); shelf(1480);
      if (t < m.down) { ink(L(560, GY - 220, 560, GY), { lw: 13 }); ink(L(880, GY - 220, 880, GY), { lw: 13 }); ink(R(510, GY - 240, 420, 26), { fill: '#c98f5a' }); }
      const ox = kf(t, [[m.p1, 765], [m.p1 + .3, 805], [m.p2, 805], [m.p2 + .3, 850], [m.p3, 850], [m.p3 + .2, 925]]), drop = seg(t, m.p3 + .2, m.smash, 'in');
      if (t < m.smash) sticker(() => at(ox, GY - 280 + drop * 260, () => ornament(0, 0), { rot: (ox - 765) / 34 + drop * 3 }));
      else if (t < m.down) for (let i = 0; i < 9; i++) { const k = clamp((t - m.smash) / .4), a = PI + hash(i, 1) * PI; ink(poly([0, 0], [22, 8], [8, 24]).map(([x, y]) => [x + 940 + Math.cos(a) * 130 * k, y + GY + Math.sin(a) * 200 * k * (1 - k) * 2]), { fill: RED, lw: 5 }); }
      const push = [m.p1, m.p2, m.p3].some(p => during(t, p, p + .32)), stare = t < m.dash;
      const wob = climb ? Math.sin((t - m.climb) * 13) * .1 * seg(t, m.climb, m.fall) : 0;
      const bobUnder = down; if (!bobUnder) person({ who: 'bob', x: kf(t, [[m.climb, 230], [m.climb + .5, 480]]), y: GY + 10, s: 1.12, m: c.talk('bob', t), look: [.9, t > m.climb ? -.7 : 0], eyes: t > m.climb || during(t, m.p3, c.L.k5.t0) ? 'wide' : 'open', mouth: t < c.L.k2.t1 ? 'grin' : t > m.climb ? 'scream' : 'frown', brow: t > c.L.k2.t1 ? (t > m.climb ? -.9 : .6) : null, aL: t > m.climb ? [-110, -120] : undefined, aR: t > m.climb ? [110, -120] : during(t, c.L.k3.t0, c.L.k3.t1) || during(t, c.L.k4.t0, c.L.k4.t1) || during(t, c.L.k5.t0, c.L.k5.t1) ? [130, -20 + Math.sin(t * 14) * 10] : t < c.L.k1.t0 + .8 ? [120, -60] : undefined });
      const TX = 1160, bounce = down ? Math.exp(-f * 6) * Math.abs(Math.sin(f * 16)) * 40 : 0; decoTree(TX, GY + 10 - fall * 150 - bounce, 1.5, { t, rot: wob - fall * PI / 2, star: t < m.down });
      if (stare) cat({ tail: -1, x: 630, y: GY - 240, s: .92, look: push ? [.7, .3] : t > c.L.k5.t0 ? [0, 0] : [-.9, 0], paw: push ? [ox - 630 - 40, -40] : null, m: c.talk('kevin', t), noBlink: t > m.p1, eyes: during(t, m.p1, c.L.k5.t0) ? 'half' : 'open' });
      else if (t < m.climb) { const k = seg(t, m.dash, m.climb, 'lin'); cat({ x: lerp(630, 1130, k), y: GY - 240 - Math.sin(k * PI) * 260 - k * 60, s: .92, pose: 'walk', eyes: 'wide' }); }
      else if (!down) { const h = lerp(300, 840, seg(t, m.climb, m.fall)), a = wob - fall * PI / 2; cat({ x: TX + Math.sin(a) * h, y: GY - Math.cos(a) * h + 60, s: .8, eyes: 'wide', look: [Math.sin(t * 9), 0], rot: a * .6 }); }
      if (down) {
        C.headOnly({ who: 'bob', x: 120, y: GY - 40, s: 1.02, ht: -.25, eyes: t > c.L.k9.t0 - .4 ? 'wide' : 'spiral', look: [.7, -.9], mouth: 'wobbly', m: c.lineEnv('k9', t), hatSw: 1.7 }); sticker(() => { ink(L(190, GY + 40, 0, GY + 62), { lw: 13 }); ink(O(-4, GY + 62, 13), { fill: '#fff', lw: 7 }); });
        cat({ x: 640, y: GY - 330 - bounce, s: 1.05, m: c.talk('kevin', t), eyes: 'half', noBlink: true, look: t > c.L.k9.t0 ? [0, 0] : [-.5, .3], onHead: () => at(0, -96, () => star(0, 0, 50), { rot: .15 }) });
        if (f < .4) { lines(560, GY - 80, 330, 520 + f * 700, 16, '#ffd23f', 20); for (let i = 0; i < 9; i++) puff(560 + (i - 4) * 150, GY + 40 - f * 90, 90 * (1 - f * 2), '#fff', i); }
      }
    }, down && f < .4 ? shake(t, 34 * (1 - f * 2.4)) : [0, 0]);
  }
};

/* ---------- the naughty list ---------- */
const elf = () => { for (const d of [-1, 1]) ink(poly([d * 84, -24], [d * 146, -52], [d * 88, 22]), { fill: '#fff', lw: 9 }); };
const paper = (y0, y1, x, w) => { ink(R(x - w / 2, y0, w, Math.max(8, y1 - y0)), { fill: '#fff6dc', lw: 9 }); for (let y = y0 + 34; y < y1 - 16; y += 34) ink(L(x - w / 2 + 18, y, x + w / 2 - 18 - hash(y | 0) * 26, y), { lw: 6, c: '#b9a77e' }); };
const list = {
  name: 'list', music: 'tannen', build(c) {
    c.wait(.35); c.say('p1'); c.wait(.2); c.say('p2'); c.wait(.3); c.say('p3'); c.wait(.2); c.say('p4'); c.mark('roll'); c.sfx('roll'); c.wait(1.35); c.mark('close'); c.sfx('sting', { vol: .5 }); c.wait(2.7); c.mark('back'); c.say('p5'); c.wait(.15); c.say('p6'); c.wait(.25); c.say('p7'); c.wait(.15); c.mark('pole'); c.sfx('boing', { vol: .5 }); c.wait(.5); c.say('p8'); c.wait(.55); c.mark('back2'); c.say('p9'); c.wait(.1); c.mark('war'); c.sfx('sad', { vol: .5 }); c.wait(.9); c.say('p10'); c.wait(.4); c.mark('ok'); c.say('p11'); c.wait(.15); c.say('p12'); c.wait(.2); c.mark('coal'); c.sfx('crunch'); c.wait(1.0); c.say('p13'); c.wait(.35); c.mark('back3'); c.wait(1.1); c.say('p14'); c.sfx('rimshot', { vol: .7 }); c.wait(1.0);
  }, draw(t, c) {
    const m = c.m;
    if (during(t, m.close, m.back)) {
      const f = t - m.close; fillRect('#8b5e3c'); const y = 0; at(540, 900, () => { ink(R(-720, -760, 1440, 1700), { fill: '#fff6dc', lw: 14 }); text('NAUGHTY LIST', 0, -400, 150, { fill: RED });
        ['1. BOB', '2. BOB (AGAIN)', '3. BOB, BUT WORSE', "4. BOB'S TWIN (IT WAS BOB)", '5. STILL BOB'].forEach((s, i) => { const k = clamp((f - .15 - i * .36) / .15); if (k > 0) at(-600, -240 + i * 135, () => text(s, 0, 0, 92, { align: 'left', fill: BLACK }), { sx: lerp(1.35, 1, k), a: k }); }); }, { rot: -.03 }); return;
    }
    if (during(t, m.pole, m.back2)) {
      const f = t - m.pole; cam(1.12, 560, 900, () => {
        fillRect(grad(250, 1250, '#9fd3ff', '#e2f3ff')); pine(-250, 1220, 1.1, { snow: 1 }); pine(1330, 1220, .9, { snow: 1 }); ink([...Array.from({ length: 56 }, (_, i) => [-900 + i * 52, 1200 + Math.sin(i * .6) * 14]), [1960, 1950], [1960, 2600], [-900, 2600], [-900, 1950]], { fill: '#fff', lw: 11 });
        ink(R(800, 250, 44, 1060), { fill: '#b8c4d0', lw: 11 }); ink(O(822, 1310, 90, 22), { fill: '#fff', lw: 9 }); for (let i = 0; i < 3; i++) ink(poly([800, 640 + i * 50], [812, 690 + i * 50], [824, 640 + i * 50]), { fill: '#d8f1ff', lw: 5 });
        const pull = Math.sin(t * 16) * .5 + .5, lean = -.16 - pull * .1; person({ who: 'bob', x: 470, y: GY + 20, s: 1.15, lean, noDerp: true, skin: '#cfe6ff', m: c.talk('bob', t) * .5, eyes: 'wide', look: [.9, .1], mouth: 'o', aL: [-110, -40 + pull * 30], aR: [110, -40 - pull * 30] });
        const mx = 470 + lean * 200 * 1.15 + 16, my = GY + 20 - 345 * 1.15; const q = Q([mx + 14, my], [(mx + 800) / 2, my + 40 * (1 - pull)], [800, my - 14]); ink(q, { lw: 40, c: BLACK }); ink(q, { lw: 26, c: '#ff7a8a' });
        for (let i = 0; i < 4; i++) ink(L(330 - i * 22, 800 + i * 60, 290 - i * 22, 790 + i * 60 + Math.sin(t * 40) * 5), { lw: 8, c: '#4db8ff' }); bubble('TRY #11', 1130, 560, 130, f * 4, { fill: '#1b84d6', rot: .06 });
      }); snow(t, 60); return;
    }
    if (during(t, m.coal, m.back3)) {
      cam(1.2, 540, 950, () => {
        room('#ffe8c2', '#ffdca6', '#c97b4a'); garland(210, 6, t); decoTree(-200, GY + 10, 1.05, { t }); sofa(1280, '#5fa8d3'); cat({ x: 1280, y: GY - 150, s: .85, flip: true, look: [1, 0], eyes: 'half' });
        const chew = !c.talk('bob', t); person({ who: 'bob', x: 540, y: GY + 20, s: 1.2, m: c.talk('bob', t), eyes: 'happy', mouth: chew ? 'chew' : 'grin', aL: [-70, 60], aR: [58, chew ? -30 : 10], propR: () => ink(poly([-28, 6], [-20, -34], [12, -44], [36, -16], [22, 14]), { fill: '#33333d', lw: 8 }), over: ({ sx, sy }) => at(sx - 70, sy + 76, () => { ink([...P([-34, 0], [-34, 90]), ...Q([-34, 90], [-30, 140], [40, 130]), ...Q([40, 130], [80, 110], [34, 80]), ...P([34, 80], [34, 0])], { fill: RED, lw: 9 }); ink(R(-42, -16, 84, 30), { fill: '#fff', lw: 8 }); }), onHead: () => { for (const [x, y] of [[-34, 46], [30, 54], [6, 66], [-52, 22]]) ink(O(x, y, 8, 6), { fill: '#33333d', c: null }); } });
        if (chew) for (let i = 0; i < 9; i++) { const q = (t * 2.4 + i / 9) % 1; ink(poly([0, 0], [16, 5], [6, 16]).map(([x, y]) => [x + 540 + (hash(i, 1) - .5) * 300 * q, y + 860 + q * q * 300]), { fill: '#33333d', lw: 4 }); }
      }); return;
    }
    const war = during(t, m.war, m.ok), z = war ? kf(t, [[m.war, 1.3], [m.ok, 1.95]]) : t > m.back3 ? 1.6 : kf(t, [[0, 1.12], [m.roll, 1.12], [m.roll + .3, 1]]);
    cam(z, war || t > m.back3 ? 190 : z > 1 ? 440 : 540, war || t > m.back3 ? 860 : 920, () => {
      room('#bfe0e8', '#aed4de', '#7d6b91'); garland(210, 6, t); windowBox(460, 470, t); shelf(-330); ink(R(860, 500, 360, 120), { fill: '#fff', lw: 12 }); text('NORTH POLE HR', 1040, 565, 46, { fill: RED }); gift(1410, GY + 10, 170, 150, '#ff7ad9', '#fff'); gift(1430, GY - 160, 130, 110, '#4dd964', RED);
      const st = t > m.roll; person({ who: 'santa', x: 190, y: GY, s: 1.12, m: c.talk('santa', t), eyes: war ? 'twitch' : during(t, c.L.p7.t1, m.pole) || t > m.back3 ? 'twitch' : st && t < m.close ? 'wide' : 'open', noBlink: war, look: war || t > m.back3 ? [0, 0] : [.9, st && t < m.close ? .6 : 0], brow: war ? -.9 : c.talk('santa', t) ? .3 : null, aL: [-130, 30], aR: war ? [80, 24] : [130, 20 - c.talk('santa', t) * 60], onHead: t > m.war ? null : null });
      ink(R(-90, GY - 212, 560, 222), { fill: '#a9663a', lw: 12 }); ink(R(-120, GY - 238, 620, 34), { fill: '#c98f5a', lw: 12 }); ink(O(-20, GY - 256, 44, 12), { fill: '#fff', lw: 8 }); for (const [x, y] of [[-34, -268], [-6, -270], [-20, -284]]) ink(O(x, GY + y, 20, 11), { fill: '#d9a066', lw: 6 });
      const roll = seg(t, m.roll + .15, m.roll + 1.15, 'in'), px = 700, drop = seg(t, m.roll, m.roll + .15, 'in'), rx = st ? lerp(px, 1900, roll) : px, sy = GY - 330;
      const hitCat = rx > 1090; cat({ x: hitCat ? rx + 130 : 1180, y: GY + 70 - (hitCat ? Math.abs(Math.sin(t * 9)) * 60 : 0), s: .85, flip: true, look: [1, 0], eyes: roll > .1 ? 'wide' : 'open', rot: hitCat ? t * 14 : 0 });
      person({ who: 'steve', x: 850, y: GY, s: 1.1, flip: true, m: c.talk('steve', t), look: [st ? .2 : .6, st ? 0 : .5], aR: [116, 40], aL: [-66, 90], propL: mug, onHead: elf });
      sticker(() => { if (roll > 0) { ink(poly([px - 60, GY + 16], [rx, GY + 16], [rx, GY + 96], [px - 100, GY + 96]), { fill: '#fff6dc', lw: 9 }); for (let x = px; x < rx - 40; x += 46) ink(L(x, GY + 30, x - 12, GY + 82), { lw: 6, c: '#b9a77e' }); } paper(sy, st ? lerp(sy + 150, GY + 40, drop) : sy + 150, px, 130); ink(O(px, sy, 76, 15), { fill: '#e8d9ae', lw: 8 }); if (st && roll < 1) ink(O(roll ? rx : px, roll ? GY + 40 : lerp(sy + 150, GY + 40, drop), 46), { fill: '#fff6dc', lw: 9 }); });
    }, during(t, m.roll + .1, m.close) ? shake(t, 6) : [0, 0]);
    if (war) fillRect(`rgba(60,20,20,${.35 * seg(t, m.war, m.war + .5)})`);
  }
};

/* ---------- the turkey ---------- */
const turkey = (c1 = '#f3b27a') => { ink(O(0, -52, 92, 58), { fill: c1 }); for (const d of [-1, 1]) { ink(O(d * 74, -40, 42, 25), { fill: c1, lw: 8 }); ink(L(d * 108, -46, d * 142, -62), { lw: 14 }); ink(O(d * 146, -64, 11), { fill: '#fff', lw: 6 }); } };
const chefHat = () => at(0, -74, () => { puff(0, -92, 88, '#fff', 1, 10); ink(R(-62, -62, 124, 66), { fill: '#fff', lw: 10 }); }, { rot: -.08 });
const SOOT = '#77737f';
const cook = {
  name: 'turkey', music: 'cancan', build(c) {
    c.wait(.4); c.say('t1'); c.wait(.25); c.say('t2'); c.mark('crank'); c.sfx('stretch', { vol: .5 }); c.wait(.7); c.say('t3'); c.wait(.15); c.say('t4'); c.wait(.15); c.mark('shake'); c.stopMusic(); c.sfx('rumble', { vol: .9 }); c.wait(1.5); c.mark('boom'); c.sfx('boom'); c.wait(2.1); c.mark('din'); c.wait(.7); c.say('t5'); c.wait(.55); c.mark('bite'); c.sfx('crack'); c.wait(1.0); c.say('t6'); c.wait(.3); c.mark('teeth'); c.sfx('chatter'); c.wait(1.7);
  }, draw(t, c) {
    const m = c.m;
    if (during(t, m.boom, m.din)) {
      const f = t - m.boom, k = E.out(clamp(f / 1.1)); cam(.98, 540, 900, () => {
        fillRect(grad(250, 1400, '#0e1a4a', '#2c4a96', '#ff9e5e')); stars(70, t); for (const [x, s] of [[-330, 1], [1380, 1.1], [1130, .7], [-60, .7]]) pine(x, 1370, s, { snow: 1, rot: Math.sin(t * 30) * .05 * Math.exp(-f * 2) });
        glow(540, 800, 700, '#ffb347', .8 * (1 - f / 3)); for (let i = 0; i < 6; i++) puff(540 + Math.sin(i * 2 + t) * 20, 1080 - i * 70 * k, 75, ['#ff8c42', '#ffb347'][i % 2], i); for (let i = 0; i < 7; i++) { const a = PI + i * PI / 6; puff(540 + Math.cos(a) * 230 * k, 640 + Math.sin(a) * 110 * k, 120 * k + 5, ['#ff6b35', '#ff8c42', '#ffd166'][i % 3], i); }
        ink([...Array.from({ length: 56 }, (_, i) => [-900 + i * 52, 1340 + Math.sin(i * .5) * 18]), [1960, 1950], [1960, 2600], [-900, 2600], [-900, 1950]], { fill: '#fff', lw: 11 });
        ink([[290, 1370], [290, 1130], [360, 1090], [420, 1150], [500, 1070], [570, 1140], [650, 1080], [720, 1140], [790, 1110], [790, 1370]], { fill: '#e9b872', lw: 12, sharp: true, closed: true }); ink(R(500, 1210, 90, 150), { fill: '#7a4b22', lw: 9 }); for (const x of [345, 640]) ink(R(x, 1210, 100, 90), { fill: '#ff8c42', lw: 9 });
        at(540 + f * 330, 1000 - Math.sin(clamp(f / 1.9) * PI) * 520, () => ink(poly([-290, 0], [0, -190], [290, 0]), { fill: '#fff', lw: 12 }), { rot: f * 2.6 }); at(420 - f * 420, 1000 - Math.sin(clamp(f / 1.8) * PI) * 460, () => cat({ x: 0, y: 100, s: .8, eyes: 'wide', m: .8 }), { rot: -f * 5 });
      }, shake(t, 40 * Math.exp(-f * 2.5))); bubble('KABOOM!', -110, 760, 170, f * 5, { fill: '#e5383b', rot: -.12 }); fillRect(`rgba(255,250,220,${1 - clamp(f / .3)})`); return;
    }
    if (t > m.din) {
      const f = t - m.bite, bite = f > 0, z = kf(t, [[m.bite - .4, 1], [m.bite, 1.3], [m.teeth, 1.3], [m.teeth + .3, 1]]);
      cam(z, lerp(540, 330, (z - 1) / .3), 930, () => {
        fillRect(grad(250, 1300, '#0e1a4a', '#3d5fae')); stars(80, t); fillRect('#6b5a52', -1200, GY - 40, 3600, 1200); ink([[-900, GY], [-900, 760], [-600, 700], [-420, 820], [-250, 720], [-60, 900], [120, 800], [300, 920], [480, 850], [660, 940], [830, 820], [1000, 900], [1180, 740], [1350, 830], [1520, 690], [1960, 780], [1960, GY]], { fill: '#d9bf85', lw: 12, sharp: true, closed: true }); at(-250, 1010, () => { frame(0, 0, 210, 220, () => { ink(O(0, 0, 56), { lw: 8 }); eyesMini(0, -10); }); }, { rot: .42 }); at(1330, 1040, () => { ink(R(-70, -80, 140, 160), { fill: '#22386b', lw: 11 }); ink(L(0, -80, 0, 80), { lw: 8 }); }, { rot: -.35 });
        for (let i = 0; i < 7; i++) { const q = (t * .25 + i / 7) % 1; at(-350 + i * 300 + Math.sin(t + i) * 30, 1000 - q * 560, () => puff(0, 0, 40 + q * 60, '#55505a', i, 5), { a: .55 * (1 - q) }); }
        const hair = () => { for (const d of [-60, -30, 0, 30, 60]) ink(L(d * .9, -78, d * 1.8, -138 - (60 - Math.abs(d)) * .7), { lw: 8, amp: 3 }); };
        const l = t < m.bite ? [0, .8] : null; person({ who: 'jenny', x: 1130, y: GY, s: 1.08, skin: SOOT, eyes: 'wide', look: l || [-.9, 0], mouth: 'flat', noBlink: true, seed: 1 }); person({ who: 'steve', x: 840, y: GY, s: 1.1, skin: SOOT, look: l || [-.9, 0], propR: mug, aR: [70, 26], seed: 2 });
        person({ who: 'bob', x: 540, y: GY, s: 1.12, skin: SOOT, hat: false, m: c.talk('bob', t), eyes: 'open', noBlink: true, look: bite ? [-.9, 0] : [0, 0], mouth: bite ? 'wobbly' : 'grin', aL: [-120, 40], aR: [120, 40], onHead: () => { hair(); at(16, 0, chefHat, { rot: .2 }); } });
        const toothless = bite; person({ who: 'grandma', x: 240, y: GY, s: 1.06, skin: SOOT, m: c.talk('grandma', t), eyes: bite && f < .8 ? 'wide' : 'open', look: [.3, bite ? 0 : .7], mouth: toothless ? 'wobbly' : 'smile', aR: during(t, m.bite - .35, m.bite + .5) ? [48, -34] : [70, 70], aL: [-70, 70], ht: during(t, m.bite - .1, m.bite + .15) ? .18 : 0, propR: t > m.bite - .5 ? () => ink(poly([-22, 8], [-18, -30], [16, -34], [30, -6]), { fill: '#26262f', lw: 8 }) : null });
        ink(R(20, GY - 236, 1240, 60), { fill: '#fff', lw: 12 }); ink([...P([30, GY - 180], [1250, GY - 180]), ...Array.from({ length: 13 }, (_, i) => [1250 - i * 101.6, GY - 120 + (i % 2) * 26])], { fill: '#d1344b', lw: 10, closed: true }); for (const x of [90, 1190]) ink(L(x, GY - 110, x, GY + 40), { lw: 16 });
        at(540, GY - 232, () => { ink(O(0, -4, 170, 20), { fill: '#e8e8f0', lw: 9 }); at(0, 0, () => turkey('#26262f'), { sx: .85 }); stinkGrey(0, -120, t); }); for (const x of [250, 840, 1130]) ink(O(x, GY - 226, 74, 13), { fill: '#e8e8f0', lw: 8 });
        if (bite) { const k = clamp(f / .6), hop = t > m.teeth ? t - m.teeth : 0, x = lerp(262, 380, k) + hop * 330, y = GY - 262 - Math.sin(k * PI) * 260 - Math.abs(Math.sin(hop * 15)) * 34, op = 10 + 12 * Math.abs(Math.sin(t * 24)); at(x, y, () => sticker(() => { for (const d of [-1, 1]) { ink(R(-44, d < 0 ? -34 - op : op - 4, 88, 28), { fill: '#ff8fa3', lw: 8 }); for (let i = 0; i < 4; i++) ink(R(-38 + i * 19, d < 0 ? -10 - op : op - 20, 19, 20), { fill: '#fff', lw: 5, amp: .8 }); } }), { rot: k < 1 ? k * 7 : 0 }); if (f < .5) { bubble('CRACK!', 430, 640, 150, f * 7, { fill: '#e5383b', rot: .07 }); lines(300, 880, 90, 190, 10, '#ffd23f', 14); } }
        cat({ x: 1440, y: GY + 60, s: .95, flip: true, look: [1, 0], eyes: 'half', sweater: false, onHead: hair });
      }, during(t, m.bite, m.bite + .2) ? shake(t, 14) : [0, 0]); return;
    }
    const sh = t > m.shake, hot = seg(t, m.crank, m.shake + 1.2), ox = 640;
    cam(sh ? kf(t, [[m.shake, 1], [m.boom, 1.35]]) : during(t, m.crank - .05, c.L.t3.t0 - .1) ? 1.5 : 1, sh ? kf(t, [[m.shake, 540], [m.boom, ox]]) : during(t, m.crank - .05, c.L.t3.t0 - .1) ? 560 : 540, 940, () => {
      room('#fff1c9', '#ffe7a6', '#c9d6df'); garland(200, 6, t); windowBox(80, 480, t); for (const [x, w] of [[-560, 700], [960, 700]]) { ink(R(x, GY - 250, w, 260), { fill: '#6fb7a8', lw: 12 }); ink(R(x - 14, GY - 280, w + 28, 38), { fill: '#fff', lw: 11 }); for (let i = 0; i < 3; i++) { ink(R(x + 30 + i * 225, GY - 210, 190, 180), { lw: 8, c: '#3f8577' }); ink(O(x + 60 + i * 225, GY - 120, 9), { fill: '#ffd23f', lw: 6 }); } }
      cat({ x: 1240, y: GY - 280, s: .85, flip: true, look: [1, .2], eyes: sh ? 'wide' : 'open' }); for (const [x, h, col] of [[-300, 90, '#d62839'], [-220, 120, '#4db8ff'], [-140, 80, '#ffd23f']]) ink(R(x, GY - 280 - h, 58, h), { fill: col, lw: 9 });
      const j = sh ? shake(t, 4 + 22 * seg(t, m.shake, m.boom)) : [0, 0]; at(ox + j[0], GY + j[1], () => { const heat = hot; ink(R(-170, -430, 340, 440), { fill: heat > .1 ? `rgb(${lerp(225, 255, heat) | 0},${lerp(228, 110, heat) | 0},${lerp(235, 80, heat) | 0})` : '#e1e4eb', lw: 13 }); if (!I.isOut() && heat > .05) glow(0, -160, 330, '#ff7b2e', heat * .8); ink(R(-125, -250, 250, 200), { fill: heat > .1 ? '#ffb347' : '#3a3f55', lw: 11 }); at(0, -62, () => turkey(heat > .6 ? '#7a4b22' : '#f3b27a'), { sx: .72 }); ink(L(-110, -276, 110, -276), { lw: 13 });
        ink(O(0, -355, 56), { fill: '#fff', lw: 9 }); at(0, -355, () => ink(P([0, 6], [0, -42]), { lw: 11, c: RED }), { rot: kf(t, [[m.crank, -1.9], [m.crank + .5, 2.1, 'back']]) + (sh ? Math.sin(t * 60) * .2 : 0) }); text('WARM', -112, -385, 30, { fill: '#2f8fd6' }); text('HOT', -112, -335, 30, { fill: '#ff8c1a' }); text('SUN', 112, -360, 40, { fill: RED }); });
      if (sh) for (let i = 0; i < 6; i++) { const q = (t * 1.4 + i / 6) % 1; at(ox + (i - 2.5) * 70, GY - 450 - q * 260, () => puff(0, 0, 40 + q * 50, i % 2 ? '#8d8a96' : '#ff8c42', i, 6), { a: 1 - q }); }
      const cr = during(t, m.crank - .1, m.crank + .6); person({ who: 'bob', x: 330, y: GY + 10, s: 1.12, m: c.talk('bob', t), hat: false, onHead: chefHat, look: t < c.L.t2.t0 ? [-.3, .9] : t > c.L.t3.t0 && t < m.shake ? [.9, 0] : cr ? [.8, .1] : sh ? [.9, .1] : [0, 0], eyes: sh ? 'wide' : during(t, c.L.t4.t0, m.shake) ? 'happy' : 'open', mouth: sh ? 'wobbly' : 'grin', brow: sh ? -.8 : null, aL: t < m.crank - .1 ? [-64, 60] : [-70, 110], propL: t < m.crank - .1 ? () => at(0, -10, book, { sx: .8 }) : null, aR: cr ? [226, 4] : during(t, c.L.t2.t0, m.crank) ? [90, -90] : undefined });
      person({ who: 'steve', x: 990, y: GY + 10, s: 1.1, flip: true, m: c.talk('steve', t), look: [.8, sh ? .1 : 0], propR: mug, aR: [72, 50] });
    });
  }
};
const stinkGrey = (x, y, t) => { for (let i = 0; i < 3; i++) { const q = (t * .6 + i / 3) % 1; at(x + (i - 1) * 60, y - q * 130, () => ink(Array.from({ length: 9 }, (_, k) => [Math.sin(k * .9 + t * 5) * 12, -k * 10]), { lw: 9, c: '#aaa6b3' }), { a: 1 - q }); } };

module.exports = [open,
  card(1, ['THE LIGHTS'], '#1f9e6e', '#27b07c', t => at(0, 0, () => sticker(() => tangle(150, t)), { rot: t * 2 })), lights,
  card(2, ['THE CAT'], '#e07b1a', '#f08c2b', t => cat({ x: 0, y: 150, s: 1, eyes: 'open', look: [Math.sin(t * 9), 0] })), catTree,
  card(3, ['SANTA', 'IS STUCK'], '#d1344b', '#e04a60', t => sticker(() => { boot(-90, -70, -1, Math.sin(t * 12) * .2); boot(90, -70, 1, -Math.sin(t * 12) * .2); })), stuck,
  card(4, ['THE', 'NAUGHTY LIST'], '#2f7f8f', '#3b93a4', t => at(90, 0, () => sticker(() => paper(-150, 150, 0, 210)), { rot: Math.sin(t * 10) * .1 })), list,
  card(5, ["GRANDMA'S", 'GIFT'], '#7b4bc4', '#8d5fd3', t => at(60, 0, () => sticker(() => gift(0, 110, 260, 210, '#4db8ff', '#ffd23f')), { rot: Math.sin(t * 24) * .06 })), gran,
  card(6, ['THE TURKEY'], '#b8432f', '#cb553f', t => at(20, 50, () => sticker(() => turkey()), { sx: 1.2, rot: Math.sin(t * 14) * .1 })), cook,
  card(7, ['MISTLETOE'], '#e85d8a', '#f0739c', t => sticker(() => heart(0, 0, 130 + Math.sin(t * 14) * 12))), mistle,
  card(8, ['THE', 'SNOWMAN'], '#2b8fd6', '#3fa2e6', t => at(-60, 0, () => sticker(() => carrot(2)), { sx: 1.5, rot: Math.sin(t * 10) * .15 })), sman,
  card(9, ['THE CAROL'], '#e08a00', '#f09c12', t => at(0, 0, () => sticker(book), { sx: 2.2, rot: Math.sin(t * 10) * .08 })), carol, end];
module.exports.kit = { room, garland, decoTree, brick, boot, santaLegs, puff, lines, star, sofa, stink, GY }; // used by thumbs.js

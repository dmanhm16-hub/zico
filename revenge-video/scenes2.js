// Jeanne de Clisson + Thành Cát Tư Hãn + Olga + kết
const L = require('./lib'); const { W, H, INK, G, clamp, lerp, seg, ease, out, back, bounce, sin, curve, poly, line, rect, oval, at, text, bg, man, P, fire, sun, cloud, sea, hills, ground, grass, ship, skull, bird, horse, camel, house, burst, bubble, rays, heart, smoke, lines, hash, duck, fart, toilet, meme } = L;
const C = require('./scenes1'); const { host, steve, cam, shake, plaque, label, pop, title } = C; const S = C.scenes; const GY = 845;
const night = (c = '#1d2447') => { bg(c); for (let i = 0; i < 26; i++) oval(hash(i) * W, hash(i * 9) * 480, 3, 3, { fill: '#fff', stroke: null }); };

// ---------------- #3 JEANNE
const jeanne = (o) => man({ hair: 'long', robe: '#2d3a6b', mood: 'angry', seed: 6, ...o });
const king = (o) => man({ hat: 'crown', robe: '#3c62b8', cape: '#7a2f8f', beard: 'thin', mood: 'ok', seed: 8, ...o });
S.t3 = title(3, 'NEVER MAKE A WIFE ANGRY', 'ĐỪNG CHỌC GIẬN VỢ NGƯỜI TA', '#c33a4a', '#d24d5d', () => { at(1400, 640, 0, .92, () => ship(0, 0, 1, { sail: '#ff2f3f', hull: '#22212a' })); });
S.j1 = {
  pre: .3, post: 1.0, sfx: (T) => [[T.at('a', .42), 'chop', 1], [T.at('a', .47), 'bonk', .7], [T.at('a', .62), 'gasp', .7], [T.s.b, 'rattle', .7], [T.at('b', .5), 'fire', .8]],
  draw(t, T) {
    const c = T.at('a', .42), m = T.at('a', .62);
    if (t < m) {
      const sh = shake(t > c && t < c + .25 ? 16 : 0); cam(W / 2 + sh[0], H / 2 + sh[1], 1, () => {
        bg('#cfe3ff'); cloud(400, 170, 1.1); hills(660, '#8fbf7a', 1, 24); rect(1330, 250, 420, 520, { fill: '#c7c3bb', lw: 9 }); for (let i = 0; i < 4; i++) rect(1330 + i * 116, 200, 72, 60, { fill: '#c7c3bb', lw: 8 }); ground(GY - 60, '#cbb08a');
        rect(700, GY - 40, 640, 130, { fill: '#a5683a', lw: 9 });
        king({ x: 330, y: GY + 60, s: 1.35, mood: 'angry', lookX: 1, rh: t > c - .5 && t < c ? [110, -60] : [120, 10], lh: [-50, 30] });
        const d = t > c;
        man({ x: 930, y: GY - 30, s: 1.25, tunic: '#5b8f5a', robe: null, mood: 'shock', sweat: true, beard: 'stache', noHead: d, lookX: 1 });
        const w = t < c ? lerp(-.2, -1.1, ease(seg(t, .4, c - .15))) : -2.2; man({ x: 1230, y: GY - 30, s: 1.35, flip: true, hat: 'nightcap', tunic: '#33323c', mood: 'ok', mouth: 'flat', rh: t < c ? [30, -90] : [110, -30], lh: t < c ? [10, -70] : [80, -10], rp: () => at(0, 0, t < c ? w : 1.2, 1, () => { line(0, 70, 0, -110, { lw: 11, stroke: '#7a4a1e' }); curve([[0, -120], [60, -150], [80, -90], [60, -40], [0, -66]], { close: true, fill: '#dfe6ec', lw: 7 }); }) });
        if (d) { rect(790, 340, 290, 250, { fill: INK, lw: 8 }); text(T.tr('CENSORED', 'ĐÃ CHE'), 935, 468, { size: 72, fill: '#fff', max: 260 }); }
        if (t > c && t < c + .1) bg('#fff');
      }); plaque(T.tr('FRANCE, 1343', 'PHÁP, 1343'), t);
    } else {
      const b = t > T.s.b - .1, k = seg(t, T.s.b, T.dur); cam(960, 540, 1 + k * .22, () => {
        bg(b ? '#7a1f2a' : '#e8d8c3'); if (!b) { rect(200, 120, 330, 420, { fill: '#9ed0ea', lw: 10 }); line(365, 120, 365, 540, { lw: 7 }); rect(1420, 180, 260, 320, { fill: '#c98b52', lw: 9 }); at(1550, 370, 0, .9, () => { oval(0, 0, 60, 60, { fill: '#fff', lw: 7 }); L.BEARD.stache(); L.face({ mood: 'happy', mouth: 'flat' }); }); }
        else for (let i = 0; i < 9; i++) at(100 + i * 215, 1100, 0, 5 + 1.6 * k + sin(1.3, i) * .4, () => fire());
        const j = b ? sin(9) * 5 : 0;
        jeanne({ x: 960, y: 1370, s: 2.8, talk: T.m('JE'), mood: b ? 'mad' : 'ok', mouth: b ? 'grin' : 'flat', blink: b && Math.sin(t * 40) > .75, rh: [70 + j, -10 + j], rp: P.tea, lh: [-30, 74], lookX: 0, headRot: b ? sin(8) * .012 : 0 });
      });
    }
  }
};
S.j2 = {
  pre: .2, post: .9, sfx: (T) => [[T.at('a', .08), 'cash', .9], [T.at('a', .3), 'pop', .8], [T.at('a', .5), 'squeak', .8], [T.at('a', .62), 'splat', .8], [T.s.b - .1, 'horn', .8], [T.at('b', .45), 'ding', .7]],
  draw(t, T) {
    const a = T.at('a', .27), b = T.at('a', .47);
    if (t < a) {
      bg('#bfe6f5'); hills(640, '#8fd17a', 1, 30); ground(GY - 30, '#7cb866'); at(1230, GY - 20, 0, 1.1, () => { rect(-280, -330, 560, 330, { fill: '#d8d2c6', lw: 9 }); for (const x of [-300, 200]) { rect(x, -460, 120, 460, { fill: '#c7c3bb', lw: 9 }); poly([[x - 20, -456], [x + 60, -590], [x + 140, -456]], { fill: '#4a6fb0', lw: 8 }); } curve([[-60, 0], [-60, -130], [0, -180], [60, -130], [60, 0]], { fill: '#5a3a1f', lw: 8 }); });
      const k = pop(t, T.at('a', .08)); if (k > 0) at(1230, 540, -.16, k, () => { rect(-300, -95, 600, 190, { fill: '#e0443e', lw: 11 }); text(T.tr('EVERYTHING MUST GO!', 'XẢ KHO! BÁN HẾT!'), 0, 6, { size: 110, fill: '#fff', max: 550 }); });
      jeanne({ x: 520, y: GY + 60, s: 1.4, mood: 'mad', mouth: 'grin', lookX: 1, rh: [110, -60 + sin(2) * 20], lh: [-56, 20], lp: () => { oval(0, 14, 36, 34, { fill: '#c98b3b', lw: 6 }); text('$', 0, 16, { size: 46 }); } });
    } else if (t < T.s.b - .1) {
      const pt = t > b; bg('#cfeef8'); cloud(300, 160, 1); cloud(1500, 130, 1.2); sea(790, '#53b4e4', 8, .25);
      const kk = seg(t, a, a + .3); for (const [x, s] of [[280, .6], [1690, .6]]) ship(lerp(x < 900 ? -400 : 2400, x, out(kk)), 780, s, { sail: pt ? '#e0443e' : '#fbf3df', hull: pt ? '#22212a' : '#a8672c' });
      const sp = seg(t, b, T.at('a', .75)); ship(980, 810, 1.3, { hull: sp > .5 ? '#22212a' : '#a8672c', sail: t > T.at('a', .78) ? '#e0443e' : '#fbf3df' }); if (t > T.at('a', .78) && t < T.at('a', .78) + .25) smoke(1000, 420, seg(t, T.at('a', .78), T.at('a', .78) + .25), 2.4, '#ff8b94');
      if (pt) { const sx = 980 + sin(1.2) * 130, bk = sp > .45 ? '#22212a' : '#fff'; line(sx - 60, 200, sx - 60, 760, { lw: 6 }); line(sx + 90, 200, sx + 90, 760, { lw: 6 }); steve({ x: sx, y: 800, s: 1.05, skin: bk, tunic: sp > .45 ? '#22212a' : '#3cc2b0', mood: sp > .45 ? 'shock' : 'ok', mouth: sp > .45 ? 'frown' : 'smile', rh: [70, -30 + sin(1.8) * 60], rp: P.brush, lookX: .8 }); rect(sx - 90, 796, 210, 20, { fill: '#a8672c', lw: 6 }); if (sp > .4 && sp < .55) smoke(sx, 620, (sp - .4) / .15, .8, '#22212a'); }
      duck(1420 - (t - a) * 90, 880, 1.1, { float: true, flip: true, hat: 'crown', bob: true }); sea(900, '#3b9fd6', 12, .4);
    } else {
      const k = seg(t, T.s.b - .1, T.dur); cam(960, 540, 1 + k * .1, () => { night('#3b1530'); oval(1500, 210, 110, 110, { fill: '#ffb0a0' }); sea(760, '#4a1f45', 12, .3); ship(960, 830, 1.65, { sail: '#e0443e', hull: '#1c1b22', name: T.tr('MY REVENGE', 'SỰ TRẢ THÙ CỦA TÔI'), nameC: '#ff4d5a', flag: '#e0443e', emblem: () => skull(1.2), crew: () => jeanne({ x: 200, y: -92, s: .62, mood: 'mad', mouth: 'grin', rh: [80, -60], rp: P.sword(.7) }) }); sea(940, '#2f1230', 14, .4); const q = pop(t, T.at('b', .45)); if (q > 0) { at(330, 640, .1 + sin(1.6) * .03, q, () => { poly([[-170, -50], [90, -50], [90, -96], [200, 0], [90, 96], [90, 50], [-170, 50]], { fill: '#ffd23f', lw: 9 }); text(T.tr('SUBTLE', 'KÍN ĐÁO'), -30, 4, { size: 76, max: 240 }); }); } });
    }
  }
};
S.j3 = {
  pre: .2, post: .9, sfx: (T) => [[.3, 'cannon', .9], [T.at('a', .16), 'cannon', .8], [T.at('a', .3), 'cannon', .9], [T.at('a', .42), 'boom', .8], [T.at('a', .6), 'splash', .8], [T.s.b, 'pop', .5], [T.e.b - .15, 'kiss', 1]],
  draw(t, T) {
    const m = T.at('a', .56);
    if (t < m) {
      const f = [.3, T.at('a', .16), T.at('a', .3)], bo = T.at('a', .42), sh = shake(f.some((x) => t > x && t < x + .2) || (t > bo && t < bo + .4) ? 10 : 0); cam(960 + sh[0], 540 + sh[1], 1, () => {
        bg('#8fa8c4'); cloud(300, 170, 1.3, '#dde4ee'); cloud(1200, 130, 1.5, '#dde4ee'); sea(700, '#3f7fae', 16, .4); const sk = seg(t, bo, m);
        ship(1430, 810 + sk * 260, .98, { rot: sk * .5, sail: '#4a7fe0', emblem: () => text('⚜', 0, 0, { size: 1 }) || at(0, 0, 0, 1, () => { curve([[0, -60], [22, -20], [0, 30], [-22, -20]], { close: true, fill: '#ffce3a', lw: 5 }); curve([[-10, 20], [-50, 10], [-46, -34]], { lw: 12, stroke: '#ffce3a' }); curve([[10, 20], [50, 10], [46, -34]], { lw: 12, stroke: '#ffce3a' }); }), crew: () => steve({ x: -190, y: -84, s: .6, mood: 'shock', mouth: 'scream', rh: [50, -90], lh: [-50, -90] }) });
        ship(480, 830, 1.12, { sail: '#e0443e', hull: '#1c1b22', flag: '#e0443e', emblem: () => skull(1.2), crew: () => jeanne({ x: 205, y: -90, s: .7, mood: 'mad', mouth: 'grin', rh: [90, -20], rp: P.sword(1.3), lookX: 1 }) });
        for (const x of f) { const q = seg(t, x, x + .7); if (q > 0 && q < 1) { oval(lerp(760, 1360, q), 760 - Math.sin(q * 3.14) * 190, 21, 21, { fill: INK }); if (q < .5) smoke(790, 770, q * 2, .55); } if (q >= 1 && t < x + 1) burst(1340 + hash(x) * 90, 720 - hash(x * 3) * 180, 110, '#ff9d2e', 9, '#ffd23f'); }
        if (t > bo && t < bo + .8) { burst(1430, 640, 300 * out(seg(t, bo, bo + .3)), '#ff7a2f', 14, '#ffd23f'); }
        sea(930, '#2f6a96', 16, .45);
        const yr = Math.floor(lerp(1343, 1356, seg(t, .2, m - .2))); at(960, 120, 0, 1, () => { rect(-170, -66, 340, 132, { fill: '#fff6d8', lw: 9 }); text('' + yr, 0, 6, { size: 120 }); });
      });
    } else {
      cam(960, 540, 1.02, () => {
        bg('#ffc48a'); sun(300, 210, 76, 'shock'); sea(720, '#4f9fc4', 12, .35); at(1290, 860, 0, 2.5, () => { curve([[-250, -96], [-236, -10], [-170, 52], [0, 62], [380, 52], [380, -124], [200, -70], [0, -62], [-170, -66]], { close: true, fill: '#1c1b22', lw: 5 }); });
        const tk = T.m('JE'); jeanne({ x: 1130, y: 760, s: 1.55, flip: true, talk: tk, mood: t > T.s.b ? 'happy' : 'mad', mouth: t > T.e.b - .2 ? 'kiss' : 'grin', lean: .3, rh: [110, -96 + sin(2.6) * 24], lh: [40, 40], lookX: 1, lookY: .6 }); at(1290, 860, 0, 2.5, () => curve([[-236, -84], [-236, -10], [-170, 52], [380, 52], [380, -100], [100, -60], [-170, -62]], { close: true, fill: '#1c1b22', lw: 5 }));
        at(430, 890 + sin(.45) * 12, sin(.35) * .07, 1.25, () => { steve({ x: 0, y: -8, s: 1, hat: ['helmet', 'propeller'], sit: true, mood: 'sad', sweat: true, lookX: 1, lookY: -.6, rh: [50, 40], lh: [-50, 40], bandage: false }); curve([[-120, -26], [-134, 20], [-120, 64], [120, 64], [134, 20], [120, -26]], { close: true, fill: '#a8672c', lw: 8 }); line(-70, -24, -70, 62, { lw: 7 }); line(70, -24, 70, 62, { lw: 7 }); });
        const hk = seg(t, T.e.b - .1, T.dur - .1); if (hk > 0) heart(lerp(960, 440, hk), 440 + Math.sin(hk * 6) * 40 + hk * 120, 1 + hk * .5);
        sea(930, '#3b84ab', 14, .4);
      });
    }
  }
};
S.j4 = {
  pre: 1.2, post: 2.0, sfx: (T) => [[.05, 'fart', 1], [.95, 'door', .9], [T.e.a + .02, 'toot', .8], [T.e.b + .25, 'sob', .8], [T.e.b + .8, 'flush', 1]],
  draw(t, T) {
    const z = seg(t, T.e.b + .15, T.e.b + .5); cam(lerp(960, 560, ease(z)), lerp(540, 520, ease(z)), 1 + ease(z) * .5, () => {
      bg('#5d6fa8'); for (let i = 0; i < 5; i++) { at(150 + i * 420, 150, 0, 1, () => { poly([[-70, -120], [70, -120], [70, 190], [0, 130], [-70, 190]], { fill: '#3c4d8a', lw: 8 }); curve([[0, -40], [18, 0], [0, 46], [-18, 0]], { close: true, fill: '#ffce3a', lw: 5 }); }); } ground(GY - 40, '#8a5a3a'); rect(700, GY + 20, 1300, 90, { fill: '#c33a4a', lw: 7 });
      at(500, GY + 40, 0, 1.15, () => { poly([[-170, 0], [-180, -440], [0, -520], [180, -440], [170, 0]], { fill: '#7a2f8f', lw: 9 }); }); toilet(520, GY + 40, 1.05); at(215, 600, 0, 1, () => { oval(0, 0, 44, 44, { fill: '#fff', lw: 7 }); oval(0, 0, 13, 13, { fill: '#c9a15a', lw: 5 }); curve([[-42, 10], [-50, 90], [-40, 150 + sin(.8) * 8]], { lw: 7 }); });
      const cry = t > T.e.b + .2; fart(430, 760, seg(t, .05, 1.3), 1.4); fart(430, 760, seg(t, T.e.a, T.e.a + 1.2), 1.1); king({ x: 510, y: GY - 14 + (cry ? 0 : t < .9 ? sin(9) * 4 : 0), s: 1.35, sit: true, robe: null, tunic: '#3c62b8', cape: null, talk: T.m('KI'), mood: cry ? 'sad' : t < .95 ? 'mad' : 'shock', mouth: cry ? 'scream' : 'frown', tears: cry, lookX: 1, sweat: !cry, rh: cry ? [30, -30] : [40, -16], lh: cry ? [-26, -30] : [10, -16] });
      const w = out(seg(t, .9, 1.5)); steve({ x: lerp(2100, 1360, w), y: GY + 70, s: 1.4, flip: true, hat: ['propeller'], walk: w < .95 ? t * 2.6 : null, talk: T.m('ST'), mood: 'sad', mouth: 'flat', bandage: true, rh: [40, 60], lh: [-46, 64], onHead: () => at(-6, -112, sin(1.4) * .12, .8, () => { oval(0, 0, 52, 22, { fill: '#6fb7d8', lw: 6 }); poly([[-46, 0], [-86, -22], [-86, 24]], { fill: '#6fb7d8', lw: 5 }); oval(30, -5, 5, 5, { fill: INK, lw: 2 }); }) });
      if (w >= 1) for (let i = 0; i < 3; i++) { const k = (t * 1.4 + i / 3) % 1; oval(1300 + i * 60, 520 + k * 380, 7, 11, { fill: '#7fd0f5', lw: 4 }); } if (w >= 1) oval(1360, GY + 86, 170, 22, { fill: '#7fd0f5', lw: 6 });
      at(1690, 300, .06, 1, () => { rect(-150, -100, 300, 200, { fill: '#fff', lw: 8 }); text(T.tr('VISIT NO.', 'LẦN THỨ'), 0, -48, { size: 56 }); text('27', 0, 38, { size: 110, fill: '#d62828' }); });
    });
  }
};
S.j5 = {
  pre: .2, post: 1.1, sfx: (T) => [[T.at('a', .08), 'thud', .8], [T.at('a', .36), 'cannon', .9], [T.at('a', .48), 'boom', .9], [T.at('a', .72), 'harp', .7], [T.at('b', .9), 'cannon', .5]],
  draw(t, T) {
    const m = T.at('a', .7);
    if (t < m) {
      const f = T.at('a', .36), q = seg(t, f, T.at('a', .47)), b = T.at('a', .47), sh = shake(t > b && t < b + .4 ? 20 : 0); cam(960 + sh[0], 540 + sh[1], 1, () => {
        bg('#a9b6cc'); cloud(500, 170, 1.4, '#dfe5ee'); sea(640, '#4a7fa4', 10, .3); ship(330, 690, .7, { sail: '#e0443e', hull: '#1c1b22', emblem: () => skull(1.2), crew: () => jeanne({ x: 200, y: -92, s: .75, mood: 'mad', mouth: 'grin', rh: [90, -20], lookX: 1 }) }); ground(790, '#6f9a5b'); grass(800, 10);
        const y = lerp(-500, GY + 60, bounce(seg(t, T.at('a', 0), T.at('a', .1)))); if (t < b) { at(1330, y, 0, 1.4, () => { curve([[-120, 0], [-120, -190], [0, -270], [120, -190], [120, 0]], { fill: '#b9bcc6', lw: 9 }); text('R.I.P.', 0, -160, { size: 70 }); text(T.tr('THE KING', 'NHÀ VUA'), 0, -90, { size: 50, max: 200 }); at(0, -262, 0, .8, () => L.HAT.crown()); }); steve({ x: 1010, y: GY + 80, s: 1.2, mood: 'sad', tears: t < f, bandage: true, lookX: 1, rh: [40, 40], rp: () => { line(0, 30, 0, -20, { lw: 6, stroke: '#2f9e44' }); oval(0, -30, 16, 16, { fill: '#ff6b7d', lw: 5 }); } }); }
        if (q > 0 && q < 1) oval(lerp(560, 1330, q), 620 - Math.sin(q * 3.14) * 360, 26, 26, { fill: INK });
        if (t > b) { const e = seg(t, b, b + .5); if (e < 1) burst(1300, 660, 420 * out(e), '#ff7a2f', 15, '#ffd23f'); else { curve([[1130, GY + 70], [1200, GY + 10], [1330, GY + 30], [1430, GY], [1540, GY + 70]], { fill: '#6b4a2b', lw: 8 }); steve({ x: 1010, y: GY + 80, s: 1.2, skin: '#55525a', tunic: '#3a3840', mood: 'shock', bandage: true, mouth: 'flat', lookX: 0 }); } }
      });
    } else {
      cam(960, 540, 1 + .06 * seg(t, m, T.dur), () => {
        bg('#e9c9a0'); for (let i = 0; i < 12; i++) line(i * 170, -20, i * 170, 760, { lw: 4, stroke: '#d8b184' }); ground(790, '#9c5f3a'); oval(960, 960, 660, 100, { fill: '#c33a4a', lw: 8 });
        rect(1230, 330, 520, 480, { fill: '#b9bcc6', lw: 10 }); rect(1310, 480, 360, 330, { fill: '#33262b', lw: 8 }); at(1490, 806, 0, 2.2, () => fire()); rect(1190, 280, 600, 60, { fill: '#8a5a2b', lw: 9 }); for (const x of [1300, 1680]) at(x, 236, 0, .85, () => skull(1)); at(1490, 262, 0, .36, () => ship(0, 0, 1, { sail: '#e0443e', hull: '#1c1b22' }));
        at(330, 330, -.02, 1, () => { rect(-170, -170, 340, 340, { fill: '#e8b730', lw: 9 }); rect(-138, -138, 276, 276, { fill: '#cfe3ff', lw: 7 }); at(0, 20, 0, 1.2, () => { L.oval(0, 0, 60, 60, { fill: '#fff' }); L.HAT.crown(); L.BEARD.thin(); L.face({ dead: true, mouth: 'flat' }); }); line(-138, -138, 138, 138, { lw: 14, stroke: '#d62828' }); line(138, -138, -138, 138, { lw: 14, stroke: '#d62828' }); });
        at(780, GY + 60, 0, 1.35, () => { curve([[-150, 0], [-170, -160], [-130, -330], [60, -340], [120, -200], [130, 0]], { close: true, fill: '#4f8a6b', lw: 9 }); });
        duck(1130, GY + 90, 1.1, { hat: 'pirate', bob: true, flip: true });
        jeanne({ x: 780, y: GY + 60, s: 1.5, sit: true, robe: null, tunic: '#2d3a6b', talk: T.m('JE'), mood: t > T.s.b ? 'smug' : 'happy', mouth: 'smile', rh: [78, -14], rp: P.tea, lh: [-10, 74], lookX: .2, hairC: '#c98b6a' });
      });
    }
  }
};

// ---------------- #2 THÀNH CÁT TƯ HÃN
const khan = (o) => man({ hat: 'mongol', beard: 'stache', robe: '#3f6fb5', belt: '#ffce3a', mood: 'ok', seed: 11, ...o });
const shah = (o) => man({ hat: 'turban', beard: 'black', robe: '#7a4fa3', belt: '#ffce3a', mood: 'smug', seed: 12, ...o });
const gov = (o) => man({ hat: 'turban', beard: 'thin', robe: '#d9713c', belt: '#5bb450', mood: 'happy', seed: 13, ...o });
S.t2 = title(2, 'WORST CUSTOMER SERVICE', 'CHĂM SÓC KHÁCH HÀNG TỆ NHẤT', '#e08a2e', '#eda04a', () => khan({ dance: true, x: 1330, y: 690, s: 1.35, flip: true, mood: 'mad', rh: [70, -30], rp: P.scroll }));
const desert = () => { bg('#ffe3a6'); sun(1640, 180, 80, 'happy'); hills(650, '#f0c274', 2, 34); ground(GY - 50, '#e5ac58'); };
S.g1 = {
  pre: .3, post: 1.9, sfx: (T) => [[T.e.d + .45, 'spit', 1.2], [T.e.d + .7, 'vine', .8], [.4, 'bells', .7], [T.s.b, 'ding', .7], [T.at('c', .25), 'fight', 1], [T.s.d, 'gasp', .5], [T.e.d, 'kiss', .8]],
  draw(t, T) {
    if (t < T.s.b - .1) {
      desert(); const x = lerp(-300, 760, seg(t, 0, T.s.b)); for (let i = 0; i < 3; i++) camel(x + 560 - i * 430, GY + 40, 1.15, { pack: ['#c94f7c', '#3c78d8', '#5bb450'][i] }); steve({ x: x + 880, y: GY + 50, s: 1.2, beard: 'brown', walk: t * 1.8, mood: 'happy', mouthY: 34, rh: [70, -80], rp: () => { line(0, 30, 0, -130, { lw: 8, stroke: '#8a5a2b' }); poly([[0, -130], [120, -110 + sin(1.5) * 6], [0, -70]], { fill: '#fff', lw: 6 }); heart(40, -102, .4); } }); plaque(T.tr('YEAR 1218', 'NĂM 1218'), t);
    } else if (t < T.s.c - .08) {
      cam(960, 540, 1, () => { bg('#a8d8b0'); hills(620, '#7cbf7a', 1, 50); at(420, 800, 0, 1.3, () => { curve([[-240, 0], [-230, -150], [0, -260], [230, -150], [240, 0]], { fill: '#fff6e6', lw: 9 }); rect(-40, -120, 80, 120, { fill: '#c33a4a', lw: 7 }); line(-232, -140, 232, -140, { lw: 8, stroke: '#c33a4a' }); }); ground(800, '#69a862'); khan({ x: 1050, y: 1010, s: 2, talk: T.m('GK'), mood: 'happy', mouth: 'smile', mouthY: 34, rh: [80, -50 + sin(1.6) * 10], lh: [-54, 40], hat: ['mongol'] }); label(T.tr('100% PEACEFUL', '100% HÒA BÌNH'), 1540, 430, t, T.s.b + .3, { fill: '#7be07b', size: 84, rot: .07 }); });
    } else {
      const f = T.at('c', .25), e = T.at('c', .72), d = t > T.s.d - .1; desert(); at(300, GY - 20, 0, 1, () => { rect(-420, -470, 640, 470, { fill: '#d9a066', lw: 10 }); for (let i = 0; i < 6; i++) rect(-420 + i * 112, -520, 72, 60, { fill: '#d9a066', lw: 8 }); curve([[-150, 0], [-150, -200], [-60, -300], [30, -200], [30, 0]], { fill: '#6b4322', lw: 9 }); text(T.tr('OTRAR', 'OTRAR'), -60, -390, { size: 90 }); });
      if (t < f) { gov({ x: 720, y: GY + 60, s: 1.35, mood: 'smug', mouth: 'grin', lookX: 1, rh: [36, -8], lh: [20, -8] }); camel(1400, GY + 40, 1.2, { flip: true, still: true }); steve({ x: 1080, y: GY + 60, s: 1.2, flip: true, beard: 'brown', mouthY: 34, mood: 'happy', rh: [70, -70 + sin(2) * 20] }); }
      else if (t < e) { for (let i = 0; i < 9; i++) { const a = i * .7 + t * 3; oval(980 + Math.cos(a) * 190, 700 + Math.sin(a) * 110, 120 + sin(4, i) * 18, 105, { fill: '#f3ead6', lw: 7 }); } oval(980, 700, 200, 130, { fill: '#f3ead6', stroke: null }); for (let i = 0; i < 5; i++) { const a = t * 6 + i * 1.257; text(['@', '#', '!', '%', '*'][i], 980 + Math.cos(a) * 340, 660 + Math.sin(a) * 220, { size: 100, fill: '#e0443e', stroke: INK, sw: 14 }); } camel(1560, GY + 40, 1.2, { still: true }); }
      else { const h = d ? sin(1.6) * .06 : 0; at(1230, GY + 60, h, 1, () => { camel(60, 0, 1.55, { still: true, flip: true }); heart(-190, -470, 1 + sin(2) * .12); heart(-40, -540, .7 + sin(2, 1) * .1); }); const sp = t > T.e.d + .65; if (t > T.e.d + .4 && !sp) for (let i = 0; i < 6; i++) oval(lerp(1040, 900, seg(t, T.e.d + .42, T.e.d + .65)) + hash(i) * 60, 560 + hash(i * 3) * 50, 15, 13, { fill: '#b7d957', lw: 5 }); gov({ x: 880, y: GY + 70, s: 1.45, onHead: sp ? () => { curve([[-50, -30], [-10, -50], [40, -36], [56, 0], [40, 24], [46, 60 + sin(.7) * 4], [30, 30], [6, 34], [0, 78 + sin(.9) * 5], [-14, 36], [-44, 24]], { close: true, fill: '#b7d957', lw: 6 }); L.face({ mood: 'sleepy', mouth: 'flat' }); } : null, talk: T.m('GO'), mood: 'happy', mouth: t > T.at('d', .7) ? 'kiss' : 'grin', lookX: 1, rh: [110, -60], lh: [70, 0], headRot: .1 + h }); at(1640, GY + 70, 0, 1, () => { oval(0, -14, 80, 20, { fill: '#d29c4a', lw: 6 }); at(0, -30, .3 + sin(.5) * .1, .8, () => L.HAT.propeller()); }); }
    }
  }
};
S.g2 = {
  pre: .2, post: 2.1, sfx: (T) => [[.1, 'pop', .6], [T.at('a', .6), 'chop', .9], [T.at('a', .82), 'razor', .9], [T.s.b, 'wind', .6], [T.at('b', .72), 'vine', 1], [T.e.b + .6, 'toot', 1.1], [T.e.b + 1.2, 'quack', .8]],
  draw(t, T) {
    const ch = T.at('a', .6), rz = T.at('a', .8);
    if (t < T.s.b - .1) {
      const sh = shake(t > ch && t < ch + .2 ? 14 : 0); cam(960 + sh[0], 540 + sh[1], 1, () => {
        bg('#2f7d86'); for (let i = 0; i < 6; i++) curve([[i * 350 - 60, 640], [i * 350 - 60, 300], [i * 350 + 100, 120], [i * 350 + 260, 300], [i * 350 + 260, 640]], { fill: '#3d95a0', lw: 8 }); ground(GY - 50, '#c98b52'); oval(960, 960, 1000, 90, { fill: '#a83246', lw: 8 });
        shah({ x: 370, y: GY + 60, s: 1.5, mood: t > ch - .3 ? 'mad' : 'smug', mouthY: 34, lookX: 1, rh: t > ch - .3 ? [120, -10] : [50, 40] });
        const A = [900, 1240, 1590]; A.forEach((x, i) => { const inn = out(seg(t, .1 + i * .12, .7 + i * .12)), px = lerp(2200, x, inn), d = i === 0 && t > ch, sv = i > 0 && t > rz; const o = { x: px, y: GY + 60, s: 1.25, flip: true, mood: t > ch ? 'shock' : 'happy', mouthY: 34, beard: sv ? null : 'brown', noHead: d, sweat: t > ch && i > 0, rh: i === 1 && t < ch ? [70, -20] : [46, 66], rp: i === 1 && t < ch ? P.scroll : null }; if (i === 2) steve(o); else man({ ...o, hat: i ? 'fur' : 'turban', tunic: i ? '#8a5a2b' : '#e8e0d0', seed: i }); if (d) { rect(px - 130, 390, 260, 220, { fill: INK, lw: 8 }); text(T.tr('OOPS', 'ỐI DỒI'), px, 500, { size: 84, fill: '#fff', max: 230 }); } if (sv && t < rz + .8) { for (let k = 0; k < 8; k++) { const q = seg(t, rz, rz + .8), a = k * .8; curve([[px + Math.cos(a) * 160 * q - 14, 590 + Math.sin(a) * 90 * q + 200 * q * q], [px + Math.cos(a) * 160 * q, 580 + Math.sin(a) * 90 * q + 200 * q * q], [px + Math.cos(a) * 160 * q + 14, 592 + Math.sin(a) * 90 * q + 200 * q * q]], { lw: 9, stroke: '#9a5b2a' }); } } });
        if (t > rz - .4 && t < rz + .7) { const q = seg(t, rz - .4, rz + .7); at(lerp(1000, 1700, q), 560 + sin(6) * 20, .3, 2.2, P.razor); }
      });
    } else { const zb = back(seg(t, T.at('b', .72), T.at('b', .72) + .2)); cam(lerp(960, 890, zb), lerp(560, 500, zb), lerp(1.05, 2.1, zb), () => { bg('#b8d4ea'); hills(700, '#eef4fa', 1, 30); ground(GY, '#fff'); for (let i = 0; i < 40; i++) { const k = (t * .7 + hash(i)) % 1; oval((hash(i * 3) * 2200 - k * 500 + 300) % 2000, k * 1100, 8, 8, { fill: '#fff', lw: 3 }); } const j = sin(9) * 4; horse(1500, GY + 40, 1.1, 0, '#8a5a2b', { still: true, flip: true }); steve({ x: 880 + j, y: GY + 80, s: 1.9, talk: T.m('ST'), butt: true, mouthY: 24, mood: 'shock', mouth: 'frown', lookX: 0, lookY: .9, lh: [16, 60], rh: [-14, 66] }); fart(900, 640, seg(t, T.e.b + .6, T.e.b + 1.9), .8); }); }
  }
};
S.g3 = {
  pre: .5, post: .8, sfx: (T) => [[.02, 'drone', .9], [T.at('a', .04), 'boom', .8], [T.at('a', .3), 'boom', .8], [T.at('a', .6), 'boom', 1], [T.s.b - .1, 'hoof', 1], [T.s.b, 'warhorn', .7], [T.at('b', .76), 'scratch', .6], [T.at('b', .84), 'quack', 1.2], [T.e.b + .3, 'quack', 1.2]],
  draw(t, T) {
    if (t < T.s.b - .1) {
      const p = [T.at('a', .02), T.at('a', .3), T.at('a', .58)], n = p.filter((x) => t > x).length, z = 1 + n * .22 + (n ? .1 * (1 - seg(t, p[n - 1], p[n - 1] + .2)) : 0), sh = shake(n && t < p[n - 1] + .25 ? 16 : 3); cam(960 + sh[0], 520 + sh[1], z, () => { bg('#5c0f18'); for (let i = 0; i < 18; i++) { const a = i / 18 * 6.283; line(960 + Math.cos(a) * 640, 520 + Math.sin(a) * 640, 960 + Math.cos(a) * 1400, 520 + Math.sin(a) * 1400, { lw: 26, stroke: '#36060d' }); } khan({ x: 960, y: 1340, s: 3.2, mood: 'mad', browW: 13, mouth: 'flat', mouthY: 36, talk: T.m('GK') * .8, lookX: 0, blink: Math.sin(t * 37) > .93 }); });
    } else {
      if (t > T.at('b', .79)) { rays(960, 560, '#ffd76a', '#ffe59a', .3); ground(850, '#d98a48'); for (let i = 0; i < 5; i++) { const k = (t * 2 + i * .2) % 1; oval(620 - k * 420, 900 - (i % 2) * 40, 70 * (1 - k * .5), 50 * (1 - k * .5), { fill: '#f2d3a4', lw: 6 }); } horse(960, 960, 2.1, 0, '#8a5a2b', { rider: () => duck(-14, -122, 1.25, { hat: 'mongol', quack: true, float: true, bob: true }) }); return; }
      const sh = shake(9), u = t - T.s.b; cam(960 + sh[0], 540 + sh[1], 1, () => { bg('#ffb27a'); sun(1650, 170, 76, 'shock'); hills(560, '#e39a5a', 2, 36); ground(660, '#d98a48');
        for (let r = 0; r < 3; r++) { const s = .62 + r * .28, y = 740 + r * 125; for (let i = 0; i < 6 - r; i++) { const x = ((i * (330 + r * 90) + u * (520 + r * 140) + r * 120) % (2400 + r * 200)) - 260; horse(x, y, s, i * .37 + r * .2, ['#8a5a2b', '#5a3a22', '#b9845a', '#6b6a72'][(i + r) % 4], { rider: () => (r === 2 && i === 1 ? khan({ x: 0, y: 0, s: 1, sit: true, robe: null, tunic: '#3f6fb5', mood: 'mad', mouth: 'scream', mouthY: 36, rh: [80, -70], rp: P.sword(.8) }) : man({ x: 0, y: 0, sit: true, hat: 'fur', tunic: ['#c33a4a', '#5b8f5a', '#7a6ff0'][i % 3], mood: 'mad', mouth: 'scream', rh: [76, -60 + sin(3, i) * 16], rp: P.sword(.7), seed: i })) }); const k = (t * 2 + i * .3) % 1; oval(x - 150 * s, y - 14, 60 * s * (1 - k * .5), 40 * s * (1 - k * .5), { fill: '#f2d3a4', lw: 5 }); } }
        label('100.000', 960, 200, t, T.at('b', .45), { size: 230, sw: 34 }); });
    }
  }
};
S.g4 = {
  pre: .2, post: 1.6, sfx: (T) => [[T.at('a', .1), 'pop', .8], [T.at('a', .56), 'click', 1], [T.at('a', .6), 'vine', .8], [T.s.b, 'whoosh', .6], [T.s.b + .4, 'waves', .6], [T.at('b', .8), 'coin', .6], [T.s.c, 'violin', .7]],
  draw(t, T) {
    if (t < T.s.b - .08) {
      bg('#8fc6e0'); curve([[180, 300], [520, 130], [1100, 160], [1700, 240], [1780, 700], [1300, 960], [600, 940], [200, 740]], { close: true, fill: '#f0dca8', lw: 10 }); const g = t > T.at('a', .6), k = seg(t, T.at('a', .6), T.at('a', .6) + .3);
      if (!g || k < 1) at(960, 560, 0, g ? 1 - k : 1, () => { curve([[-430, -160], [-120, -290], [330, -240], [470, 20], [260, 260], [-200, 250], [-450, 80]], { close: true, fill: '#e0785a', lw: 9 }); text(T.tr('KHWARAZMIAN EMPIRE', 'ĐẾ QUỐC HOA THÍCH TỬ MÔ'), 0, -40, { size: 84, max: 740, fill: '#fff', stroke: INK, sw: 14 }); for (const [x, y] of [[-250, 90], [40, 120], [280, 60]]) at(x, y, 0, .5, () => house(0, 0, 1, '#fff6d8', { roof: '#35a58c' })); }); else { curve([[530, 400], [840, 270], [1290, 320], [1430, 580], [1220, 820], [760, 810], [510, 640]], { close: true, fill: '#e8cf94', stroke: '#b89a5c', lw: 6 }); label('404', 960, 560, t, T.at('a', .66), { size: 260, sw: 36, fill: '#fff' }); }
      const q = pop(t, T.at('a', .1)); if (q > 0 && !g) at(960, 560, 0, q, () => { rect(-380, -190, 760, 380, { fill: '#f1f1f4', lw: 10 }); rect(-380, -190, 760, 78, { fill: '#3c62b8', lw: 9 }); text(T.tr('Delete empire?', 'Xóa đế quốc này?'), 0, -30, { size: 78, font: 'Patrick' }); const h = t > T.at('a', .5); rect(-280, 56, 240, 94, { fill: h ? '#7be07b' : '#dfe3ea', lw: 8 }); text(T.tr('YES', 'CÓ'), -160, 106, { size: 66 }); rect(40, 56, 240, 94, { fill: '#dfe3ea', lw: 8 }); text(T.tr('ALSO YES', 'CÓ LUÔN'), 160, 106, { size: 60, max: 210 }); const m = ease(seg(t, T.at('a', .2), T.at('a', .5))); at(lerp(420, -120, m), lerp(260, 130, m), 0, 1.7, () => poly([[0, 0], [0, 46], [11, 36], [20, 56], [30, 51], [21, 32], [36, 30]], { fill: '#fff', lw: 5 })); });
    } else {
      cam(960, 560, 1 + .16 * seg(t, T.s.c - .2, T.dur), () => { bg('#ffd1a0'); sun(330, 220, 76, 'smug'); sea(640, '#4aa0bf', 9, .25); const fx = 380 + ((t * 120) % 1300); poly([[fx - 40, 770], [fx + 14, 690], [fx + 34, 770]], { fill: '#7a8896', lw: 7 }); curve([[640, 900], [740, 780], [960, 740], [1180, 780], [1290, 900]], { fill: '#f0d28a', lw: 9 }); curve([[1100, 790], [1130, 620], [1090, 440]], { lw: 34 }); curve([[1100, 790], [1130, 620], [1090, 440]], { lw: 20, stroke: '#a8713e' }); for (const a of [-2.7, -2.1, -1, -.4, .2]) curve([[1090, 440], [1090 + Math.cos(a) * 110, 400 + Math.sin(a) * 80], [1090 + Math.cos(a) * 210, 480 + Math.sin(a) * 50 + sin(.6, a) * 8]], { lw: 40 }); for (const a of [-2.7, -2.1, -1, -.4, .2]) curve([[1090, 440], [1090 + Math.cos(a) * 110, 400 + Math.sin(a) * 80], [1090 + Math.cos(a) * 210, 480 + Math.sin(a) * 50 + sin(.6, a) * 8]], { lw: 26, stroke: '#4f9a4a' });
        const br = t > T.at('b', .72); duck(420, 880, 1.2, { float: true, bob: true, hat: 'turban', headRot: .05 }); shah({ x: 930, y: 800, s: 1.3, robe: null, belt: null, snot: true, behindArms: ({ hip }) => { poly([[-34, hip[1] - 22], [34, hip[1] - 22], [48, hip[1] + 46], [6, hip[1] + 46], [0, hip[1] + 20], [-6, hip[1] + 46], [-48, hip[1] + 46]], { fill: '#fff', lw: 7 }); heart(-20, hip[1] + 14, .24); heart(22, hip[1] + 18, .24); heart(0, hip[1] - 8, .2); }, talk: T.m('SH'), mood: 'sad', mouth: 'frown', mouthY: 34, tears: t > T.s.c, rh: br ? [80, 50] : [50, 60], lh: br ? [-80, 50] : [-50, 60], rp: br ? () => curve([[-10, 0], [-16, 34], [14, 38], [12, 0]], { fill: '#fff', lw: 5 }) : null, lp: br ? () => curve([[-10, 0], [-16, 34], [14, 38], [12, 0]], { fill: '#fff', lw: 5 }) : null }); sea(900, '#3b87a6', 12, .3); if (br) label('$0', 640, 480, t, T.at('b', .75), { size: 150, fill: '#ff6b5c' }); });
    }
  }
};

// ---------------- #1 OLGA
const olga = (o) => man({ hat: 'veil', robe: '#a82c3c', belt: '#ffce3a', mood: 'smug', seed: 14, ...o });
const drev = (i, o) => man({ hat: 'fur', beard: ['brown', 'black', 'grey'][i % 3], mouthY: 34, tunic: ['#6d8f3f', '#8a6a3a', '#4f7f7a'][i % 3], mood: 'happy', seed: i * 1.3, ...o });
const limb2 = (a, b, c, d) => { curve([[a, b], [c * 1.15, b + 16], [c, d]], { lw: 34 }); curve([[a, b], [c * 1.15, b + 16], [c, d]], { lw: 21, stroke: '#ffd9b8' }); };
const boat = () => curve([[-330, -70], [-290, 30], [-200, 62], [200, 62], [290, 30], [340, -84], [200, -20], [-200, -18]], { close: true, fill: '#a8672c', lw: 9 });
S.t1 = title(1, 'THE QUEEN OF REVENGE', 'NỮ HOÀNG TRẢ THÙ', '#8a1f3a', '#a12b48', () => { olga({ dance: 1.4, x: 1330, y: 690, s: 1.4, flip: true, mouth: 'smug', rh: [70, -30], rp: P.torch }); bird(1590, 330, 1, { flip: true, fire: true }); });
S.o1 = {
  pre: .3, post: 1.0, sfx: (T) => [[T.at('a', .3), 'bonk', .9], [T.at('a', .55), 'sob', .5], [T.s.b - .1, 'pop', .7], [T.at('b', .6), 'harp', .6], [T.s.c, 'drone', .5], [T.e.c + .1, 'ding', .7]],
  draw(t, T) {
    const m = T.at('a', .52);
    if (t < m) {
      const h = T.at('a', .3); bg('#cfe3c4'); hills(640, '#7da86a', 1, 40); for (let i = 0; i < 6; i++) { const x = 90 + i * 350; poly([[x - 100, 780], [x, 380], [x + 100, 780]], { fill: '#4f7f4a', lw: 8 }); } ground(GY - 60, '#8a9a5b');
      const d = t > h; man({ x: 960, y: GY + 60, s: 1.45, hat: 'helmet', beard: 'brown', mouthY: 34, tunic: '#c33a4a', cape: '#3c62b8', dead: d, mood: 'happy', rot: d ? back(seg(t, h, h + .4)) * 1.5 : 0, pivot: 30, rh: [70, -30] });
      for (const [x, f, i] of [[620, false, 0], [1350, true, 1]]) drev(i, { x, y: GY + 60, s: 1.3, flip: f, mood: 'mad', mouth: 'grin', lookX: 1, rh: d ? [96, 30] : [40, -110], rp: () => at(0, 0, d ? 1.7 : .2, 1, () => curve([[-10, 20], [-20, -70], [0, -100], [22, -70], [10, 20]], { close: true, fill: '#8a5a2b', lw: 7 })) });
      if (d && t < h + .5) burst(960, 520, 190, '#ffd23f', 11, '#fff'); if (!d) label(T.tr('PRINCE IGOR', 'HOÀNG THÂN I-GO'), 960, 300, t, .5, { size: 80 }); plaque(T.tr('YEAR 945', 'NĂM 945'), t);
    } else {
      const c = t > T.s.c - .08, k = c ? back(seg(t, T.s.c - .08, T.s.c + .2)) : 0; cam(lerp(960, 1450, k), lerp(540, 510, k), 1 + k * .55, () => {
        bg(c ? '#6a2440' : '#bfe0ee'); if (!c) { cloud(500, 160, 1.1); sun(960, 170, 60, 'smug'); } hills(600, c ? '#4c1830' : '#8fbf7a', 1, 30); sea(740, c ? '#5a2a5a' : '#53a4cc', 9, .3);
        const bx = lerp(-400, 560, out(seg(t, m, m + 1.4))); at(bx, 830 + sin(.4) * 7, sin(.3) * .02, 1.1, () => { [-170, -20, 150].forEach((x, i) => drev(i, { x, y: 10, s: .98, talk: i === 2 ? T.m('DR') : 0, mood: 'happy', mouth: 'grin', lookX: 1, rh: i === 2 ? [90, -30] : [50, -70 + sin(1.5, i) * 16], rp: i === 2 ? () => { for (const [a, b, q] of [[0, -50, '#ff6b7d'], [-22, -40, '#ffd23f'], [22, -40, '#fff']]) { line(0, 20, a, b, { lw: 5, stroke: '#2f9e44' }); oval(a, b - 6, 17, 17, { fill: q, lw: 5 }); } } : null })); boat(); });
        const pk = c ? 0 : pop(t, T.at('b', .52)); if (pk > 0) at(1010, 330, -.05, pk, () => { rect(-160, -200, 320, 400, { fill: '#e8b730', lw: 9 }); rect(-132, -172, 264, 344, { fill: '#cfe3ff', lw: 7 }); at(0, 60, 0, 1, () => { limb2(-62, -44, -112, -96); limb2(62, -44, 112, -96); curve([[-74, -60], [0, -70], [74, -60], [44, 90], [-44, 90]], { close: true, fill: '#ffd9b8', lw: 7 }); line(0, -36, 0, 74, { lw: 5 }); for (const y of [-6, 24, 54]) line(-32, y, 32, y, { lw: 5 }); at(0, -104, 0, .62, () => { oval(0, 0, 60, 60, { fill: '#fff', lw: 9 }); L.face({ mood: 'smug', mouth: 'smug' }); L.HAT.crown(); }); }); });
        if (t > T.at('b', .5) && !c) { heart(820, 420 - seg(t, T.at('b', .5), T.s.c) * 90, 1.1 + sin(2) * .1); heart(960, 330 - seg(t, T.at('b', .5), T.s.c) * 60, .7); }
        poly([[1120, 800], [2200, 760], [2200, 1300], [1060, 1300]], { fill: c ? '#3a1226' : '#c9b06a', lw: 9 });
        olga({ x: 1470, y: GY + 60, s: 1.5, flip: true, robe: t < T.s.c ? '#3a3844' : '#a82c3c', talk: T.m('OL'), mood: c ? 'smug' : t > T.s.b ? 'mad' : 'sad', mouth: c ? 'grin' : t > T.s.b ? 'flat' : 'sad', tears: t < T.s.b - .1, lh: c ? [-20, 30] : [-50, 60], rh: c ? [18, 30] : [50, 60], blink: t > T.s.b && t < T.s.c && Math.sin(t * 38) > .8 });
      });
    }
  }
};
S.o2 = {
  pre: .2, post: 1.1, sfx: (T) => [[.1, 'march', .7], [T.at('b', .3), 'slidedown', .8], [T.at('b', .52), 'crash', .9], [T.at('b', .75), 'dig', .9], [T.s.c, 'pop', .5]],
  draw(t, T) {
    const f = T.at('b', .28);
    if (t < T.s.c - .08) {
      const fall = seg(t, f, T.at('b', .5)), land = t > T.at('b', .5), pan = ease(seg(t, T.e.a, f)); const sh = shake(land && t < T.at('b', .5) + .3 ? 16 : 0); cam(lerp(840, 960, pan) + sh[0], 540 + sh[1], 1.04, () => {
        bg('#cfe3ef'); cloud(420, 150, 1); at(260, 640, 0, 1.4, () => { rect(-160, -230, 320, 230, { fill: '#b9793f', lw: 8 }); curve([[-190, -220], [-120, -320], [0, -430], [120, -320], [190, -220]], { close: true, fill: '#e8b730', lw: 8 }); });
        poly([[-300, 700], [1060, 700], [1060, 1090], [1760, 1090], [1760, 700], [2300, 700], [2300, 1400], [-300, 1400]], { fill: '#a9824f', lw: 10 }); poly([[1060, 700], [1760, 700], [1760, 1090], [1060, 1090]], { fill: '#5b3f26', lw: 8 });
        const bx = lerp(280, 1410, fall > 0 ? 1 : seg(t, 0, f) * .55 + .0), x = fall > 0 ? lerp(280 + 1130 * .55, 1410, seg(fall, 0, .5)) : bx, by = fall > 0 ? lerp(440, 965, fall * fall) : 440 + sin(2) * 7;
        for (const [i, dx] of [[0, -240], [1, -80], [2, 90], [3, 240]]) { const px = fall > 0 ? 280 + 1130 * .55 + dx - 60 : x + dx; man({ x: Math.min(px, 1000), y: 712, s: 1, hat: 'helmet', tunic: '#a82c3c', mood: 'ok', mouth: fall > 0 ? 'grin' : 'flat', walk: fall > 0 ? null : t * 1.7 + i * .3, rh: fall > 0 ? [60, -30] : [24, -96], lh: fall > 0 ? [40, -30] : [-24, -96], seed: i }); }
        const sc = t > f; at(x, by, sin(1) * .03 + (fall > 0 && fall < 1 ? .25 : 0), 1, () => { [-170, 0, 160].forEach((dx, i) => drev(i, { x: dx, y: 20, s: .95, talk: i === 1 ? T.m('DR') : 0, mood: sc ? 'shock' : 'happy', mouth: sc ? 'scream' : 'grin', rh: [56, -96 + sin(2.6, i) * 18], lh: [-56, -96 + sin(2.6, i + 1) * 18] })); boat(); });
        if (land) { const u = seg(t, T.at('b', .72), T.s.c); if (u > 0) { for (let i = 0; i < 8; i++) { const k = (t * 1.6 + i / 8) % 1; oval(1120 + i * 84, lerp(560, 960, k * k), 26, 20, { fill: '#7a5432', lw: 6 }); } } olga({ x: 1880, y: 712, s: 1.15, flip: true, mouth: 'smug', rh: [20, 40], lh: [-20, 40] }); steve({ x: 1000, y: 712, s: 1, bandage: true, mood: 'shock', lookX: 1, lookY: .8, lean: .2, rh: [60, 10], rp: P.shovel(1.2) }); }
      });
    } else {
      // nhìn từ dưới hố lên
      bg('#2b1c10'); const c = G.ctx; oval(960, 500, 640, 470, { fill: '#9fd3ee', lw: 26, stroke: '#4a3018' }); cloud(700, 300, .9); c.save(); c.beginPath(); c.ellipse(960, 500, 628, 458, 0, 0, 7); c.clip(); olga({ x: 960, y: 1180, s: 2.3, talk: T.m('OL'), mood: 'smug', mouth: 'smile', lookX: 0, lookY: 1, rh: [40, 60], lh: [-60, -20 + sin(1.4) * 14] }); c.restore();
      for (let i = 0; i < 7; i++) { const k = (t * 1.2 + i / 7) % 1; oval(330 + hash(i) * 1260, k * 1150, 16 + 26 * k, 14 + 20 * k, { fill: '#7a5432', lw: 6 }); }
      [[330, 0], [1600, 1]].forEach(([x, i]) => drev(i, { x, y: 1420, s: 1.7, flip: i === 1, mood: 'shock', mouth: 'frown', lookY: -1, sweat: true }));
    }
  }
};
S.o3 = {
  pre: .2, post: 2.2, sfx: (T) => [[T.at('b', .55), 'fart', 1], [T.e.b + .55, 'boom', 1.1], [T.e.b + 1.35, 'quack', .9], [.2, 'bubbles', .8], [T.at('a', .62), 'whoosh', .8], [T.at('a', .72), 'fire', 1], [T.s.b, 'bubbles', .6], [T.e.b + .1, 'fire', .9]],
  draw(t, T) {
    const a = T.at('a', .56), ins = t < a || t > T.s.b - .1, hot = t > T.s.b - .1;
    if (ins) {
      const ex = t > T.e.b + .55; bg(hot ? '#c9562e' : '#d9a066'); for (let i = 0; i < 9; i++) line(-20, i * 100, W + 20, i * 100, { lw: 6, stroke: hot ? '#9c3a1c' : '#b9793f' }); if (hot) for (let i = 0; i < 9; i++) at(80 + i * 225, 700, 0, 3 + sin(1.5, i) * .4, () => fire()); ground(800, '#a5683a');
      [-1, 0, 1].forEach((k, i) => drev(i, { x: 960 + k * 330, y: 940, s: 1.35, tunic: null, skin: ex ? '#4a474f' : '#fff', talk: i === 1 ? T.m('DR') : 0, mood: hot ? 'shock' : 'happy', mouth: hot ? 'frown' : 'smile', sweat: hot, rh: i === 1 && hot ? [60, -30 + sin(4) * 10] : [60, 30], lh: [-60, 30], hat: i === 1 ? null : 'fur', onHead: i === 1 ? () => { rect(-44, -84, 88, 30, { fill: '#fff', lw: 6 }); } : null }));
      curve([[340, 760], [380, 1000], [560, 1050], [1360, 1050], [1540, 1000], [1580, 760], [960, 790]], { close: true, fill: '#8a5a2b', lw: 11 }); curve([[340, 760], [650, 730], [960, 744], [1270, 730], [1580, 760], [1270, 800], [960, 806], [650, 800]], { close: true, fill: '#bfe8f7', lw: 8 }); line(372, 900, 1548, 900, { lw: 13, stroke: '#5a3a1f' });
      for (let i = 0; i < 8; i++) { const k = (t * .8 + i / 8) % 1; oval(430 + i * 152, 750 - k * 160, 10 + 20 * k, 10 + 20 * k, { fill: 'rgba(255,255,255,.7)', lw: 4 }); } at(960, 770, 0, .7, () => { curve([[-60, 0], [-50, 40], [40, 40], [66, -4], [30, -10], [-10, 6]], { close: true, fill: '#ffd23f', lw: 8 }); oval(48, -34, 32, 30, { fill: '#ffd23f', lw: 8 }); poly([[74, -40], [106, -30], [74, -18]], { fill: '#ff8b2e', lw: 6 }); oval(54, -42, 6, 6, { fill: INK }); });
      fart(960, 740, seg(t, T.at('b', .55), T.e.b + .55), 1.6); if (ex) { const q = seg(t, T.e.b + .55, T.e.b + .85); if (q < 1) burst(960, 640, 1500 * out(q), '#ffd23f', 16, '#ff7a2f'); else for (let i = 0; i < 4; i++) { const k = (t * .6 + i / 4) % 1; oval(540 + i * 280, 520 - k * 260, 40 + 30 * k, 36 + 26 * k, { fill: '#8a8790', lw: 6 }); } }
      if (!hot) label(T.tr('SPA DAY!', 'ĐI SPA NÀO!'), 960, 180, t, .4, { size: 130, fill: '#fff' });
    } else {
      const h = T.at('a', .72), q = seg(t, T.at('a', .62), h); bg('#26304f'); oval(300, 190, 78, 78, { fill: '#fff3c4' }); hills(680, '#33513f', 1, 26); ground(790, '#4f6b43');
      at(1330, GY + 20, 0, 2.3, () => house(0, 0, 1, '#a8713e', { roof: '#7a4a1e', burn: t > h })); at(1330, 590, 0, 1, () => { rect(-110, -40, 220, 80, { fill: '#fff6d8', lw: 7 }); text(T.tr('SPA', 'NHÀ TẮM'), 0, 3, { size: 62, max: 200 }); });
      olga({ x: 560, y: GY + 60, s: 1.55, mood: 'smug', mouth: t > h ? 'grin' : 'smug', lookX: 1, rh: t < T.at('a', .62) ? [40, -80] : [110, -40], rp: t < T.at('a', .62) ? P.torch : null });
      if (q > 0 && q < 1) at(lerp(720, 1330, q), lerp(560, 520, q) - Math.sin(q * 3.14) * 240, q * 12, 1.2, P.torch);
    }
  }
};
S.o4 = {
  pre: .2, post: 1.0, sfx: (T) => [[.1, 'cheer', .7], [T.at('a', .55), 'burp', .8], [T.e.a + .05, 'static', .8], [T.e.a + .35, 'elevator', .8], [T.e.a + .6, 'quack', .6], [T.s.b, 'crickets', .6]],
  draw(t, T) {
    if (t < T.e.a + .05) {
      bg('#4a3550'); for (let i = 0; i < 6; i++) at(180 + i * 320, 200, 0, .8, () => { line(0, 60, 0, -10, { lw: 12, stroke: '#7a4a1e' }); at(0, 0, 0, .9, () => fire()); }); ground(800, '#5a4632');
      [0, 1, 2, 3].forEach((i) => drev(i, { x: 300 + i * 340, y: GY + 40, s: 1.3, headRot: sin(.8, i) * .3, lean: sin(.6, i * 2) * .14, mood: i % 2 ? 'derp' : 'sleepy', mouth: i % 2 ? 'derp' : 'o', snot: i === 2, skin: '#ffc9c0', rh: [60, -50 + sin(1.6, i) * 34], rp: P.cup, lh: [-50, 50] }));
      olga({ x: 1660, y: GY + 50, s: 1.35, flip: true, mood: 'happy', mouth: 'grin', rh: [80, -30], rp: () => at(0, 0, -1, 1, () => { curve([[-30, 30], [-40, -30], [-16, -60], [16, -60], [40, -30], [30, 30]], { close: true, fill: '#c98b52', lw: 7 }); }) });
      rect(80, GY - 20, 1400, 60, { fill: '#a5683a', lw: 9 }); for (let i = 0; i < 9; i++) at(160 + i * 155, GY - 24, 0, .9, P.cup);
      for (let i = 0; i < 6; i++) { const k = (t * .5 + i / 6) % 1; text(i % 2 ? '♪' : 'hic!', 260 + i * 230, 460 - k * 160, { size: 56, font: 'Patrick', fill: '#fff' }); }
    } else if (t < T.s.b - .08) {
      const cs = ['#e8e8e8', '#e6d23c', '#3cc8d2', '#46c24a', '#c84ac0', '#d8433c', '#3a4fd0']; cs.forEach((c, i) => { G.ctx.fillStyle = c; G.ctx.fillRect(i * W / 7, 0, W / 7 + 2, H); });
      at(960, 500, 0, 1, () => { rect(-560, -280, 1120, 560, { fill: '#fff', lw: 13 }); text(T.tr('TECHNICAL DIFFICULTIES', 'SỰ CỐ KỸ THUẬT'), 0, -180, { size: 120, max: 1020 }); text(T.tr('please enjoy this duck', 'mời quý vị ngắm vịt'), 0, -80, { size: 72, font: 'Patrick' }); duck(-20, 240, 1.7, { twerk: true, quack: true, hat: 'propeller' }); });
    } else {
      bg('#ffdcb0'); sun(420, 230, 76, 'shock'); hills(660, '#a8b878', 1, 24); ground(800, '#8fa35b'); rect(120, GY - 40, 1000, 50, { fill: '#a5683a', lw: 9 }); for (const x of [200, 1040]) line(x, GY + 10, x, GY + 130, { lw: 20, stroke: '#7d4c22' }); for (let i = 0; i < 6; i++) at(200 + i * 165, GY - 56, i % 2 ? 1.5 : 0, .95, P.cup); for (let i = 0; i < 3; i++) at(260 + i * 330, GY + 150, .3 * (i - 1), 1, () => L.HAT.fur());
      olga({ x: 1450, y: GY + 60, s: 1.6, mood: 'smug', mouth: 'smile', rh: [26 + sin(2.6) * 14, 24], lh: [-16 - sin(2.6) * 14, 24], lookX: -.6 }); bird(620, GY - 130, .8, { still: true });
    }
  }
};
S.o5 = {
  pre: .2, post: .9, sfx: (T) => [[T.at('a', .22), 'warhorn', .6], [T.at('a', .7), 'coo', .8], [T.at('a', .86), 'tweet', .8], [T.s.b - .05, 'pop', .6], [T.e.b, 'coo', .7]],
  draw(t, T) {
    const m = T.at('a', .52);
    if (t < m) { bg('#cfe3ef'); cloud(300, 160, 1); hills(560, '#a5c48a', 1, 24); ground(640, '#8fae6b'); for (let i = 0; i < 5; i++) house(620 + i * 170, 620, .85, '#c98b52'); for (let i = 0; i < 15; i++) poly([[480 + i * 68, 760], [480 + i * 68, 610], [514 + i * 68, 570], [548 + i * 68, 610], [548 + i * 68, 760]], { fill: '#9c6b3a', lw: 7 }); label('ISKOROSTEN', 980, 330, t, .6, { size: 90, fill: '#fff' });
      for (let i = 0; i < 13; i++) { const a = i / 12 * 3.14; const x = 980 + Math.cos(a) * 820, y = 830 + Math.sin(a) * 160; const k = out(seg(t, .3 + i * .05, .9 + i * .05)); man({ x: lerp(i < 6 ? 2200 : -200, x, k), y, s: .72, flip: x > 980, hat: 'helmet', tunic: '#a82c3c', mood: 'mad', rh: [40, -10], rp: () => { line(0, 80, 0, -140, { lw: 7, stroke: '#7a4a1e' }); poly([[-12, -140], [0, -180], [12, -140]], { fill: '#dfe6ec', lw: 5 }); }, seed: i }); } olga({ x: 960, y: 1020, s: .95, mood: 'smug', cape: '#7a1f2a' }); }
    else if (t < T.s.b - .08) { rays(960, 540, '#5f9ea0', '#6badb0', .05); olga({ x: 430, y: GY + 90, s: 1.8, mood: 'happy', mouth: 'smile', talk: 0, rh: [90, -20], lh: [-40, 40], lookX: 1 }); const f = (k, i) => pop(t, T.at('a', k) + i * .1); for (let i = 0; i < 3; i++) { const a = f(.68, i), b = f(.86, i); if (a > 0) at(930 + i * 290, 340, 0, a * 1.5, () => bird(0, 0, 1, { still: true })); if (b > 0) at(930 + i * 290, 650, 0, b * 1.05, () => bird(0, 0, 1, { still: true, col: '#c99a6b', wing: '#8a5a35' })); } const k = f(.6, 0); if (k > 0) text(T.tr('PER HOUSE', 'MỖI NHÀ'), 1220, 160, { size: 110, fill: '#fff', stroke: INK, sw: 22, s: k }); }
    else { bg('#bfe0ee'); for (let i = 0; i < 4; i++) house(200 + i * 500, 800, 1.7, ['#c98b52', '#d29c63'][i % 2]); ground(GY - 50, '#b99a5b'); drev(0, { x: 760, y: GY + 70, s: 1.6, talk: T.m('DR'), mood: 'derp', mouth: 'derp', headRot: sin(2) * .14, rh: [90, -40], lh: [-90, -40], rp: () => bird(0, -40, .8, { still: true }), lp: () => bird(0, -40, .8, { still: true, flip: true }), onHead: () => bird(0, -118, .8, { still: true, col: '#c99a6b', wing: '#8a5a35' }) }); steve({ x: 1330, y: GY + 80, s: 1.4, bandage: true, mood: 'happy', mouth: 'smile', flip: true, rh: [70, -10], rp: () => { bird(0, -40, .8, { still: true }); heart(60, -130, .4); } }); }
  }
};
S.o6 = {
  pre: .2, post: 2.6, sfx: (T) => [[T.at('a', .15), 'match', .9], [T.at('a', .4), 'flap', 1], [T.at('a', .55), 'coo', .7], [T.at('a', .82), 'boom', .5], [T.s.b, 'coo', .9], [T.e.b + .35, 'fuse', .9], [T.e.b + 1.15, 'boom', 1], [T.e.b + 1.9, 'toot', .7]],
  draw(t, T) {
    const a = T.at('a', .36);
    if (t < a) { bg('#5a6a4a'); hills(560, '#465639', 1, 30); ground(740, '#6b7a4a'); for (let i = 0; i < 3; i++) { const x = 380 + i * 580, lit = t > T.at('a', .15) + i * .25; man({ x: x - 90, y: GY + 60, s: 1.35, hat: 'helmet', tunic: '#a82c3c', mood: 'ok', mouth: lit ? 'grin' : 'flat', lookX: 1, rh: [90, -30], lh: [30, 10], seed: i }); bird(x + 70, 610, 1.25, { still: !lit, fire: lit, seed: i }); } }
    else if (t < T.s.b - .1) { const u = t - a, k = seg(t, a, T.s.b); night('#1c2145'); oval(1600, 180, 86, 86, { fill: '#fff3c4' }); hills(760, '#1a2c2c', 2, 30); for (let i = 0; i < 8; i++) { const b = t > T.at('a', .74) + i * .09; house(980 + (i % 5) * 210 - (i > 4 ? -90 : 0), i > 4 ? 960 : 870, 1, '#8a5a35', { burn: b, roof: '#a8813c' }); } olga({ x: 190, y: 930, s: .9, mood: 'smug', mouth: 'grin', lookX: 1, rh: [80, -80] }); for (let i = 0; i < 22; i++) { const r = hash(i * 2.1), q = clamp(u * .3 + r * .5 - .3, -.3, 1.3), x = lerp(100, 1000 + (i % 6) * 170, q), y = lerp(780, 760, q) - Math.sin(clamp(q) * 3.14) * (380 + r * 260); if (q < 1) bird(x, y, .62 + r * .3, { fire: true, seed: i }); } }
    else { const e = T.e.b + 1.15, f = t > T.e.b + .35, sh = shake(t > e ? 26 : 0); cam(960 + sh[0], 540 + sh[1], 1 + .18 * seg(t, T.e.b, e), () => { bg('#e9c9a0'); for (let i = 0; i < 9; i++) line(-20, i * 105, W + 20, i * 105, { lw: 5, stroke: '#d3ab78' }); rect(1250, 140, 420, 400, { fill: '#1c2145', lw: 12 }); line(1460, 140, 1460, 540, { lw: 8 }); line(1250, 340, 1670, 340, { lw: 8 }); for (let i = 0; i < 4; i++) at(1300 + i * 105, 535, 0, .9, () => fire()); ground(800, '#9c5f3a');
      if (t < e) { steve({ x: 860, y: GY + 90, s: 1.9, bandage: true, talk: T.m('ST'), mood: f ? 'shock' : 'happy', mouth: f ? 'flat' : 'smile', lookX: 1, lookY: f ? .8 : 0, rh: [90, -10], lh: [-40, 50], rp: () => bird(10, -46, .95, { still: true, fire: true }) }); if (!f && t > T.at('b', .5)) label(T.tr('HAPPY BIRTHDAY!', 'SINH NHẬT VUI VẺ!'), 560, 200, t, T.at('b', .5), { size: 84, fill: '#ff9ec0' }); if (f) { text('!', 860, 330, { size: 190, fill: '#ffd23f', stroke: INK, sw: 24 }); } } else { const k = seg(t, e, e + .35); burst(960, 540, 1500 * out(k), '#ff7a2f', 16, '#ffd23f'); if (k > .8) steve({ x: 960, y: GY + 60, s: 1.8, skin: '#4a474f', tunic: '#35333b', bandage: true, mood: 'shock', mouth: 'flat', lookX: 0, rh: [90, 0], lh: [-60, 40] }); } }); }
  }
};
S.o7 = {
  pre: .2, post: 1.4, sfx: (T) => [[.05, 'fire', 1], [T.at('a', .5), 'scratch', .5], [T.at('a', .74), 'choir', .9], [T.e.b, 'ding', .8]],
  draw(t, T) {
    const m = T.at('a', .56);
    if (t < m) { bg('#7a2418'); for (let i = 0; i < 10; i++) at(80 + i * 200, 800, 0, 4.4 + sin(1.2, i) * .6, () => fire()); for (let i = 0; i < 7; i++) house(130 + i * 280, 860, 1.05, '#33211c', { burn: true, roof: '#241512' }); ground(870, '#2a1512'); olga({ x: 960, y: 1060, s: 1.35, mood: 'happy', mouth: 'grin', rh: [80, -10], lh: [-40, 40], rp: () => { line(0, 40, 60, -70, { lw: 7, stroke: '#7a4a1e' }); rect(48, -106, 30, 36, { fill: '#fff', lw: 5 }); } }); label(T.tr('marshmallow?', 'nướng kẹo dẻo?'), 1330, 700, t, .8, { size: 64, fill: '#fff', font: 'Mali' }); }
    else { rays(960, 430, '#ffd76a', '#ffe59a', .04); cloud(300, 860, 1.9); cloud(1620, 880, 2); cloud(960, 1000, 2.6); const k = back(seg(t, m, m + .5)); oval(960, 440, 330 * k, 330 * k, { fill: '#fff6d8', lw: 12 }); olga({ x: 960, y: 960, s: 1.95, talk: T.m('OL'), hat: t > T.at('a', .74) ? ['veil', 'halo'] : ['veil'], mood: 'happy', mouth: 'smile', rh: [60, -40], lh: [-20, 30], blink: t > T.e.b && t < T.e.b + .5 ? true : undefined, cape: '#3c62b8' }); if (t > T.at('a', .74)) for (const [x, f] of [[430, false], [1490, true]]) { bird(x, 400 + sin(.5, x) * 24, 1.3, { flip: f, col: '#fff', wing: '#e8eef5' }); } duck(1330, 960, 1.3, { hat: 'halo', bob: true, flip: true }); label(T.tr('SAINT OLGA', 'THÁNH ÔN-GA'), 960, 100, t, T.at('a', .8), { size: 120, fill: '#fff' }); if (t > T.e.b && t < T.e.b + .9) text('★', 1130, 330, { size: 90, fill: '#ffd23f', stroke: INK, sw: 12, font: 'DejaVu Sans' }); }
  }
};

// ---------------- KẾT
S.e1 = {
  pre: .3, post: .7, sfx: (T) => [[T.at('a', .28), 'pop', .8], [T.at('a', .5), 'pop', .8], [T.at('a', .75), 'pop', .8], [T.s.c - .15, 'scratch', .9], [T.s.c, 'drone', .8], [T.at('d', .5), 'coo', .8]],
  draw(t, T) {
    const c = t > T.s.c - .1, cz = c ? back(seg(t, T.s.c - .1, T.s.c + .2)) : 0; cam(lerp(960, 1060, cz), lerp(540, 600, cz), 1 + cz * .18, () => {
      rays(960, 520, c ? '#5c1f2c' : '#4aa8c9', c ? '#4a1522' : '#5ab6d6', .03); ground(GY, c ? '#3a1420' : '#c9713c');
      if (t < T.s.b - .1) { const it = [[.27, '#fff6d8', () => { man({ x: 0, y: 130, s: .95, hat: 'laurel', robe: '#fff', mood: 'smug', mouth: 'smug' }); }, T.tr('CLAP!', 'VỖ TAY!')], [.5, '#ffe0b8', () => { khan({ x: 0, y: 130, s: .95, mood: 'mad', mouthY: 36 }); }, T.tr('NO SHAVING', 'CẤM CẠO')], [.74, '#cfeef8', () => { at(0, 90, 0, .95, () => { oval(0, -60, 50, 50, { fill: '#fff' }); L.face({ mood: 'shock' }); }); at(0, 60, 0, .95, () => { curve([[-140, 0], [-120, 70], [120, 70], [140, 0], [0, 12]], { close: true, fill: '#8a5a2b', lw: 8 }); }); at(-90, 30, 0, .7, () => fire()); at(100, 30, 0, .8, () => fire()); }, T.tr('NO FREE BATHS', 'CẤM TẮM CHÙA')]]; it.forEach(([k, col, fn, s], i) => { const q = pop(t, T.at('a', k)); if (q > 0) at(860 + i * 390, 390, (i - 1) * .04, q, () => { rect(-175, -215, 350, 430, { fill: col, lw: 10 }); at(0, 10, 0, 1, fn); rect(-175, 150, 350, 82, { fill: '#e0443e', lw: 9 }); text(s, 0, 194, { size: 58, fill: '#fff', max: 320 }); }); }); }
      const sc = t > T.s.d; host({ x: c ? 700 - seg(t, T.s.d, T.dur) * 170 : 400, y: GY + 60, s: 1.55, walk: sc ? -t * 1.5 : null, stride: 26, snot: sc, rp: sc && t > T.at('d', .45) ? C.noodle : null, talk: T.m('N'), mood: sc ? 'shock' : c ? 'ok' : 'happy', mouth: sc ? 'frown' : c ? 'flat' : 'smile', sweat: c, lookX: c ? 1 : .5, rh: sc ? [96, -10 + sin(5) * 5] : c ? [40, 60] : [90, -50 + sin(1.1) * 18], lh: [-56, 40] });
      const st = seg(t, T.at('b', .35), T.s.c - .1); if (st > 0) { const x = lerp(2150, 1420, out(st)); steve({ x, y: GY + 60, s: 1.6, flip: true, bandage: true, skin: '#e9e2da', talk: T.m('ST'), mood: 'mad', mouth: 'smug', walk: st < 1 ? t * 1.4 : null, stride: 30, rh: [118, -4], lh: [-104, 14], rp: () => bird(16, -46, .8, { still: true, fire: true }), lp: () => bird(-16, -46, .8, { still: true, fire: true, flip: true }), over: ({ hip }) => { for (let i = 0; i < 3; i++) line(-34, hip[1] - 16 - i * 24, 34, hip[1] - 24 - i * 24, { lw: 11, stroke: '#fff' }); } }); }
    });
  }
};
S.e2 = {
  pre: 1.15, post: 4.2, sfx: (T) => [[0, 'fuse', .8], [.35, 'boom', 1], [T.e.a + .1, 'ding', .9], [T.e.a + .5, 'coo', .7], [T.e.b + .1, 'quack', 1], [T.e.b + .4, 'fanfare', .7], [T.e.b + 2.6, 'fart', .9]],
  draw(t, T) {
    const sh = shake(t > .35 && t < .9 ? 28 : 0); cam(960 + sh[0], 540 + sh[1], 1, () => {
      if (t < .75) { bg('#ffd23f'); burst(960, 540, 1700 * out(seg(t, .3, .7)), '#ff7a2f', 16, '#ffd23f'); if (t < .35) { bg('#4a1522'); at(960, 640, 0, 3, () => fire()); } return; }
      rays(960, 540, '#ff9d5c', '#ffab70', .04); ground(GY, '#b5533c');
      const e = t > T.e.a; if (t < 1.6) smoke(960, 640, seg(t, .75, 1.6), 3.4);
      host({ x: 380, y: GY + 90, s: 1.35, skin: '#4a474f', talk: T.m('N'), rp: t > T.s.b - .2 ? () => { for (let i = -1; i < 2; i++) at(i * 30, i * i * 8 - 10, i * .3, .85, C.noodle); } : null, mood: 'shock', mouth: 'flat', lookX: 0, bow: false, rh: [50, 60], lh: [-50, 40] }); for (let i = 0; i < 3; i++) { const k = (t * .5 + i / 3) % 1; oval(380 + sin(.5, i) * 20, 460 - k * 170, 18 + 26 * k, 16 + 22 * k, { fill: '#8a8790', lw: 5 }); }
      steve({ x: 880, y: GY + 60, s: 1.6, bandage: true, talk: T.m('ST'), mood: e ? 'happy' : 'mad', mouth: e ? 'grin' : 'smug', lookX: 0, rh: [116, -14], lh: [-112, -14], rp: () => bird(16, -46, .85, { still: true, fire: true }), lp: () => bird(-16, -46, .85, { still: true, fire: true, flip: true }) });
      const q = pop(t, T.at('a', .02)); if (q > 0) at(960, 170, sin(1) * .02, q * (1 + Math.abs(sin(1)) * .04), () => { rect(-400, -90, 800, 180, { fill: '#e0232e', lw: 13 }); text(T.tr('SUBSCRIBE', 'ĐĂNG KÝ KÊNH'), 0, 6, { size: 150, fill: '#fff', max: 720 }); });
      const dq = seg(t, T.e.b, T.e.b + .5); if (dq > 0) { duck(lerp(2100, 1620, out(dq)), GY + 110, 1.12, { flip: true, walk: dq < 1, twerk: dq >= 1, quack: true, hat: 'propeller' }); fart(1700, GY + 30, seg(t, T.e.b + 2.6, T.e.b + 3.9), 1.1); } if (t > T.e.b + .3) label(T.tr('HOW MANY DUCKS DID YOU SPOT?', 'BẠN ĐẾM ĐƯỢC MẤY CON VỊT?'), 900, 1000, t, T.e.b + .3, { size: 92, max: 1100, rot: -.01 });
      if (e) { const k = pop(t, T.e.a + .3); at(1560, 540, .03, k, () => { rect(-300, -200, 600, 400, { fill: '#fff6d8', lw: 9 }); text(T.tr('TRUE STORIES?', 'CÓ THẬT KHÔNG?'), 0, -145, { size: 66, max: 540 }); (T.tr(['Based on Plutarch, Juvayni,', 'the Primary Chronicle and more.', 'Some details are legend.', 'The farts are not historical.'], ['Theo Plutarch, Juvayni,', 'Biên niên sử Rus, v.v.', 'Vài chi tiết là giai thoại.', 'Mấy quả xì hơi là bịa.'])).forEach((s, i) => text(s, 0, -65 + i * 68, { size: 50, font: 'Patrick', max: 550 })); }); }
    });
  }
};
module.exports = S;

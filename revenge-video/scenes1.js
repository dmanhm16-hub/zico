// Mở đầu + Caesar + phiên tòa xác chết
const L = require('./lib'); const { W, H, INK, G, clamp, lerp, seg, ease, out, back, bounce, sin, curve, poly, line, rect, oval, at, text, bg, man, P, fire, sun, cloud, sea, hills, ground, grass, ship, skull, bird, house, burst, bubble, rays, smoke, lines, hash, duck, fart, toilet, meme } = L;
const C = module.exports = {};
const GY = 845;
const host = C.host = (o) => man({ bow: true, hat: 'tuft', mood: 'happy', ...o });
const steve = C.steve = (o) => man({ hat: ['propeller'], tunic: '#3cc2b0', mood: 'ok', seed: 2, ...o });
const cam = C.cam = (x, y, z, fn, r = 0) => { const c = G.ctx; c.save(); c.translate(W / 2, H / 2); c.rotate(r); c.scale(z, z); c.translate(-x, -y); fn(); c.restore(); };
const shake = C.shake = (a) => [L.hash(Math.floor(G.t * 24) * 3.3) * a * 2 - a, L.hash(Math.floor(G.t * 24) * 7.7) * a * 2 - a];
const plaque = C.plaque = (s, t, t0 = .25) => { const k = back(seg(t, t0, t0 + .35)); if (k > 0) at(250, 120, -.05, k, () => { rect(-190, -58, 380, 116, { fill: '#fff6d8', lw: 8 }); text(s, 0, 4, { size: 62, max: 340 }); }); };
const label = C.label = (s, x, y, t, t0, o = {}) => { const k = back(seg(t, t0, t0 + .3)); if (k > 0) text(s, x, y, { size: 70, fill: '#ffd23f', stroke: INK, sw: 16, rot: -.04, ...o, s: k }); };
C.noodle = () => at(0, -14, .1, 1, () => { rect(-44, -42, 88, 74, { fill: '#ff7a2f', lw: 6 }); rect(-44, -18, 88, 26, { fill: '#ffd23f', lw: 4 }); text('MÌ', 0, -4, { size: 30 }); for (let i = 0; i < 4; i++) curve([[-28 + i * 18, 14], [-22 + i * 18, 22], [-28 + i * 18, 28]], { lw: 3 }); });
const pop = C.pop = (t, a, d = .3) => back(seg(t, a, a + d));

const S = C.scenes = {};
const title = C.title = (n, en, vi, a, b, deco, dmg) => ({
  pre: .35, post: .75, sfx: (T) => [[.02, 'whoosh', .7], [.3, 'boom', .6], [T.at('a', .4), 'pop', .8], [T.dur - .6, 'trombone', .5]],
  draw(t, T) {
    rays(W / 2, 480, a, b, .04);
    const k = back(seg(t, .08, .42)); text('#' + n, 470, 440, { size: 430, fill: '#fff', stroke: INK, sw: 40, s: k, rot: -.1 + sin(.5) * .03 });
    const q = back(seg(t, T.at('a', .35), T.at('a', .35) + .35)); text(T.tr(en, vi), W / 2, 790, { size: 130, max: 1700, fill: '#ffd23f', stroke: INK, sw: 30, s: q, rot: -.02 });
    deco(t, T);
  }
});

S.in1 = {
  pre: .5, post: .9, sfx: (T) => [[T.at('a', .55), 'slap', .9], [T.s.b - .1, 'whoosh', .8], [T.s.b + .2, 'fire', .6], [T.at('b', .75), 'coo', .9], [T.at('a', .78), 'sob', .8], [T.e.b + .1, 'boom', .8]],
  draw(t, T) {
    if (t < T.s.b - .05) {
      const z = 1 + .06 * seg(t, 0, T.s.b); cam(W / 2, 560, z, () => {
        bg('#bfe6f5'); cloud(420, 210, 1); cloud(1320, 160, 1.3); hills(690, '#8fd17a', 1, 40); ground(GY - 40, '#8d8f98'); for (let i = 0; i < 8; i++) rect(i * 270 - 60, 930, 140, 16, { fill: '#fff', stroke: null });
        // xe hơi
        const j = t > T.at('a', .55) && t < T.at('a', .55) + .3 ? sin(9) * 7 : 0;
        at(1180, 800 + j, 0, 1.15, () => { curve([[-330, 10], [-340, -110], [-210, -140], [-130, -260], [130, -262], [230, -140], [350, -110], [345, 12]], { close: true, fill: '#ff6b5c', lw: 9 }); curve([[-120, -140], [-80, -222], [-6, -226], [-6, -140]], { close: true, fill: '#dff4ff', lw: 7 }); curve([[22, -140], [22, -226], [96, -222], [150, -140]], { close: true, fill: '#dff4ff', lw: 7 }); for (const x of [-190, 200]) { oval(x, 12, 62, 62, { fill: '#33333b', lw: 8 }); oval(x, 12, 26, 26, { fill: '#cfd3da', lw: 6 }); } oval(330, -66, 18, 20, { fill: '#ffd23f', lw: 5 }); });
        const s = seg(t, T.at('a', .5), T.at('a', .55)), hit = s >= 1;
        if (hit) at(960, 640 + j, -.08, 1.5, P.note('@#$%!'));
        man({ x: 700, y: GY + 20, s: 1.35, mood: hit ? (t > T.at('a', .74) ? 'sad' : 'smug') : 'angry', mouth: hit ? (t > T.at('a', .74) ? 'scream' : 'smile') : 'angry', tears: t > T.at('a', .74), snot: t > T.at('a', .74), lean: s * .22, rh: hit ? [100, 20 + sin(2) * 4] : [lerp(-20, 170, s), lerp(-90, -40, s)], rp: hit ? null : P.note('@#$%!'), lh: [-50, 40], tunic: '#7a6ff0', hat: 'tuft' });
        if (!hit) label('@#$%!!', 640, 300, t, .7, { fill: '#ff5d5d', size: 80 });
      });
    } else {
      const u = t - T.s.b, sh = shake(u > (T.e.b - T.s.b) ? 14 : 4);
      cam(W / 2 + sh[0], 540 + sh[1], 1 + .04 * u / 3, () => {
        bg('#3a1a3d'); L.oval(1500, 200, 90, 90, { fill: '#ffe9b0' }); hills(720, '#5d2440', 2, 40);
        for (let i = 0; i < 7; i++) house(140 + i * 275, 800 + (i % 2) * 26, 1.15, ['#c98b52', '#b9774a', '#d29c63'][i % 3], { burn: true });
        ground(GY + 20, '#4a2a2f');
        for (let i = 0; i < 9; i++) { const x = ((i * 257 + u * (330 + i * 23)) % 2300) - 180; bird(x, 170 + (i * 83) % 270 + sin(1, i) * 18, .95, { fire: true, seed: i }); }
        for (let i = 0; i < 3; i++) { const x = ((i * 640 + u * 420) % 2300) - 150; man({ x, y: GY + 60, s: .85, mood: 'shock', mouth: 'scream', walk: u * 2.6 + i * .3, lh: [-60, -90 + sin(5, i) * 16], rh: [60, -95 + sin(5, i + 1) * 16], lean: .15, tunic: ['#7a6ff0', '#e08a3c', '#5bb450'][i] }); }
      });
    }
  }
};
S.in2 = {
  pre: .35, post: 3.3, sfx: (T) => [[T.at('a', .9), 'pop', .8], [T.e.c + 1.7, 'quack', 1], [T.e.c + 2.3, 'quack', .9], [.05, 'whoosh', .6], [.35, 'boom', .7], [T.at('a', .62), 'boing', .8], [T.e.c + .05, 'slidedown', .7], [T.e.c + .72, 'crash', 1], [T.e.c + 1.2, 'coin', .6]],
  draw(t, T) {
    const h0 = T.e.c + .72, sh = shake(t > h0 && t < h0 + .35 ? 22 : 0);
    cam(W / 2 + sh[0], H / 2 + sh[1], 1, () => {
      rays(W / 2, 520, '#ffb84a', '#ffcb6e', .03); ground(GY, '#c9713c');
      const k = back(seg(t, .15, .5)), k2 = back(seg(t, .5, .8));
      text(T.tr('EXTREME STORIES OF', 'NHỮNG MÀN TRẢ THÙ'), W / 2, T.tr(92, 92), { size: T.tr(112, 88), fill: '#fff', stroke: INK, sw: 26, s: k, rot: -.02 });
      text(T.tr('REVENGE', 'KHÉT LẸT'), W / 2, T.tr(232, 285), { size: T.tr(190, 150), fill: '#ff4d4d', stroke: INK, sw: 36, s: k2, rot: .015 + sin(1) * .01 });
      const fell = t > h0;
      const nd = t > T.at('a', .84) && t < T.s.c; host({ x: 660, y: GY + 40, s: 1.32, dance: t < T.at('a', .5) ? 1.6 : 0, rp: nd ? C.noodle : null, talk: T.m('N'), mood: fell ? 'smug' : 'happy', lookX: t > T.at('a', .6) ? 1 : .2, rh: t < T.at('a', .6) ? [90, -60 + sin(1.2) * 18] : [110, 0], lh: [-60, 40], headRot: fell ? 0 : sin(.6) * .04 });
      const e = seg(t, T.at('a', .58), T.at('a', .85));
      if (e > 0) {
        const x = lerp(2150, 1280, out(e));
        steve({ x, y: GY + 40, s: 1.32, flip: true, sy: fell ? .2 : 1, sx: fell ? 1.9 : 1, walk: e < 1 ? t * 2.6 : null, talk: T.m('ST'), mood: t > T.s.c && !fell ? 'happy' : t > T.s.b ? 'mad' : 'derp', mouth: t > T.s.b && t < T.s.c ? 'mad' : 'smile', rh: t > T.s.b && t < T.s.c ? [96, -20 + sin(4) * 14] : [70, -90 + sin(2.5) * 22], lookX: .8, dead: fell });
      }
      // đe rơi
      const f = seg(t, T.e.c + .05, h0); if (f > 0) { const y = lerp(-250, GY - 62, f * f); at(1280, y, 0, 1.25, () => { poly([[-170, -120], [130, -120], [196, -84], [90, -52], [60, 0], [110, 40], [-110, 40], [-60, 0], [-80, -50], [-170, -70]], { fill: '#59606b', lw: 9 }); text('1000 KG', -10, -86, { size: 48, fill: '#fff' }); }); }
      const dk = seg(t, h0 + .75, h0 + 1.5); if (dk > 0) duck(lerp(2050, 1290, dk), dk < .8 ? GY + 60 : lerp(GY + 60, GY - 214, (dk - .8) / .2), 1.15, { flip: true, walk: dk < 1, quack: true });
      if (t > h0 && t < h0 + .7) smoke(1280, GY, seg(t, h0, h0 + .7), 1.5);
      if (t > h0 + .4) label(T.tr('SAFE!', 'AN TOÀN!'), 1590, 700, t, h0 + .4, { size: 110, fill: '#7be07b' });
    });
  }
};

// ---------------- #5 CAESAR
S.t5 = title(5, 'THE MOST ANNOYING HOSTAGE', 'CON TIN PHIỀN NHẤT LỊCH SỬ', '#3fa7d6', '#59b9e3', (t) => { man({ dance: true, x: 1330, y: 690, s: 1.35, hat: 'laurel', robe: '#fff', sash: '#c33a4a', mood: 'smug', mouth: 'smug', flip: true, lh: [-40, 36], rh: [70, -40 + sin(1) * 10] }); });
const caesar = C.caesar = (o) => man({ hat: 'laurel', robe: '#fffdf4', sash: '#c33a4a', mood: 'smug', seed: 1, ...o });
const pirate = C.pirate = (o) => man({ hat: 'pirate', patch: true, beard: 'black', mouthY: 34, tunic: '#fff', stripes: '#d6453f', mood: 'angry', seed: 4, ...o });
function deck() { bg('#aee3f2'); cloud(300, 180, 1); cloud(1500, 230, 1.2); sea(650, '#3b9fd6', 12); poly([[-200, GY - 60], [W + 200, GY - 60], [W + 200, H + 200], [-200, H + 200]], { fill: '#b9793f', lw: 9 }); for (let i = 0; i < 4; i++) line(-100, GY + 10 + i * 66, W + 100, GY + 10 + i * 66, { lw: 5, stroke: '#7d4c22' }); rect(925, -60, 60, GY + 10, { fill: '#8a5a2b', lw: 9 }); poly([[930, 40], [420, 90], [930, 420]], { fill: '#fbf3df', lw: 8 }); }
S.c1 = {
  pre: .3, post: .8, sfx: (T) => [[.1, 'waves', .5], [T.at('a', .6), 'whoosh', .5], [T.s.b - .05, 'pop', .6], [T.at('b', .2), 'coin', .7], [T.s.c + .05, 'gasp', .7], [T.at('c', .5), 'boing', .7], [T.at('c', .75), 'coin', 1], [T.e.d + .1, 'quack', .7], [T.e.d - .2, 'boing', .8]],
  draw(t, T) {
    if (t < T.s.b - .08) {
      const k = ease(seg(t, .2, T.s.b)); cam(W / 2, H / 2, 1 + .08 * k, () => {
        bg('#c9ecf7'); sun(1650, 190, 82, 'happy'); cloud(500, 170, 1.1); cloud(1080, 110, .8); sea(640, '#53b4e4', 12, .3, 2);
        ship(lerp(-360, 640, out(k)), 800, 1.02, { sail: '#33323c', emblem: () => skull(1.15), hull: '#8a5a2b', crew: () => pirate({ x: 215, y: -92, s: .62, rh: [60, -60], rp: P.sword(.5), talk: 0 }) });
        at(1380 + sin(.2) * 14, 850 + sin(.4) * 8, sin(.3) * .05, 1, () => { caesar({ x: 0, y: 20, s: .95, mood: 'smug', flip: true, lh: [-40, 40], rh: [70, -30] }); curve([[-190, -40], [-150, 40], [0, 54], [150, 40], [190, -40], [0, -26]], { close: true, fill: '#c98b52', lw: 8 }); });
        sea(890, '#3b9fd6', 14, .4);
        label('CAESAR', 1390, 470, t, T.at('a', .75), { size: 90 });
      }); plaque(T.tr('75 B.C.', 'NĂM 75 TCN'), t);
    } else {
      const d = t > T.s.d, u = t > T.s.c; const z = d ? 1.5 : 1; cam(d ? 700 : W / 2, d ? 590 : H / 2, lerp(1, z, back(seg(t, T.s.d, T.s.d + .25))), () => {
        deck();
        steve({ x: 210, y: GY - 10, s: 1.05, hat: ['bandana', 'propeller'], patch: true, tunic: '#fff', stripes: '#3c78d8', mood: d ? 'shock' : 'ok', lookX: 1, rh: [50, -10], rp: P.sword(.2) });
        pirate({ x: 640, y: GY + 60, s: 1.45, talk: T.m('PI'), mood: d ? 'shock' : 'angry', snot: d, lookX: d ? .1 : 1, lookY: 0, rh: d ? [48, 30] : [96, -52 + sin(1.6) * 12], rp: P.sword(d ? 2.6 : .9), lh: d ? [-40, -80] : [-58, 40], headRot: d ? .16 : 0 });
        const bt = t > T.at('c', .42) && t < T.at('c', .8); if (bt) { lines(1440, 740, 90, 150 + sin(3) * 14, 9, '#ffd23f'); } caesar({ x: 1330, y: GY + 60, s: 1.45, flip: true, lean: bt ? .3 + sin(3.5) * .1 : 0, talk: T.m('CA'), mood: u && !d ? 'angry' : 'smug', lh: [-30, 74], rh: [30, 74], headRot: u && !d ? sin(3) * .05 : 0, over: ({ neck }) => { for (let i = 0; i < 4; i++) line(-46 - i * 2, neck[1] + 44 + i * 19, 46 + i * 2, neck[1] + 38 + i * 19, { lw: 12, stroke: '#c9a15a' }); } });
        const tag = u && t > T.at('c', .6); const kk = tag ? back(seg(t, T.at('c', .6), T.at('c', .6) + .3)) : back(seg(t, T.at('b', .1), T.at('b', .1) + .3));
        at(1610, 330, .1 + sin(.8) * .05, kk * (tag ? 1.35 : 1), () => { poly([[-150, 0], [-90, -80], [140, -80], [140, 80], [-90, 80]], { fill: tag ? '#7be07b' : '#ffe27a', lw: 9 }); oval(-96, 0, 13, 13, { fill: '#fff', lw: 5 }); text(tag ? '50!' : '20', 34, 4, { size: 130 }); });
        if (d) { text('?', 470, 420, { size: 150, fill: '#ffd23f', stroke: INK, sw: 20, rot: -.2 + sin(1) * .1 }); text('?', 870, 400, { size: 110, fill: '#ffd23f', stroke: INK, sw: 18, rot: .2 + sin(1, 2) * .1 }); }
      });
    }
  }
};
S.c2 = {
  pre: .2, post: 2.1, sfx: (T) => [[.1, 'pop', .6], [T.at('a', .6), 'snore', .8], [T.s.b, 'shh', .8], [T.e.b + .55, 'toot', 1], [T.e.b + 1.15, 'vine', .9]],
  draw(t, T) {
    const cut = T.at('a', .58);
    if (t < cut) {
      deck();
      at(960, GY + 40, 0, 1.25, () => { rect(-110, -250, 210, 250, { fill: '#c33a4a', lw: 9 }); rect(-140, -110, 40, 110, { fill: '#e8b730', lw: 7 }); rect(90, -110, 40, 110, { fill: '#e8b730', lw: 7 }); });
      caesar({ x: 940, y: GY + 20, s: 1.4, sit: true, robe: null, tunic: '#fffdf4', mood: 'smug', mouth: 'smug', rh: [110, -20 + sin(2.4) * 34], lh: [-70, 30] });
      // quạt
      pirate({ x: 430, y: GY + 40, s: 1.25, mood: 'sad', lookX: 1, rh: [90, -70 + sin(1.3) * 30], rp: () => at(0, 0, .5 + sin(1.3) * .3, 1, () => { line(0, 40, 0, -60, { lw: 9, stroke: '#8a5a2b' }); curve([[-60, -80], [-70, -190], [0, -230], [70, -190], [60, -80], [0, -60]], { close: true, fill: '#58b368', lw: 7 }); }) });
      steve({ x: 1420, y: GY + 40, s: 1.25, flip: true, hat: ['bandana', 'propeller'], tunic: '#fff', stripes: '#3c78d8', mood: 'sad', sweat: true, rh: [90, -20], rp: () => { oval(0, 6, 60, 13, { fill: '#e8b730', lw: 6 }); for (const [x, y] of [[-20, -14], [0, -18], [20, -14], [-10, -34], [10, -34], [0, -50]]) oval(x, y, 13, 13, { fill: '#8a4fbf', lw: 4 }); } });
      const day = Math.floor(lerp(1, 38, seg(t, .4, cut - .5))); at(1650, 220, .06, 1, () => { rect(-130, -110, 260, 220, { fill: '#fff', lw: 8 }); rect(-130, -110, 260, 62, { fill: '#e0443e', lw: 8 }); text(T.tr('DAY', 'NGÀY'), 0, -76, { size: 50, fill: '#fff' }); text('' + day, 0, 34, { size: 140 }); });
    } else {
      const wob = t > T.s.b ? 0 : t * 1.3; bg('#aee3f2'); deck();
      line(380, 330, 520, 640, { lw: 9, stroke: '#c9a15a' }); line(1540, 330, 1400, 640, { lw: 9, stroke: '#c9a15a' });
      const aw = (t > T.s.b - .1 && t < T.e.b + .15) || t > T.e.b + 1.15; 
      at(960, 610, sin(.3) * .02, 1.35, () => { caesar({ x: aw ? -110 : -150, y: 170, s: 1, rot: aw ? -.35 : -1.35, pivot: 190, robe: null, hat: ['nightcap'], mood: aw ? 'mad' : 'sleep', talk: T.m('CA'), rh: aw ? [30, -40] : [20, 60], lookX: 1 }); curve([[-330, 20], [-220, 130], [0, 176], [220, 130], [330, 20], [0, 74]], { close: true, fill: '#ff9d5c', lw: 9 }); for (let i = -2; i < 3; i++) line(i * 84, 72 + 24 - Math.abs(i) * 14, i * 84, 158 - Math.abs(i) * 24, { lw: 9, stroke: '#ffe27a' }); });
      if (!aw) for (let i = 0; i < 3; i++) { const k = (t * .5 + i / 3) % 1; text('Z', 760 + k * 160, 420 - k * 270, { size: 60 + 60 * k, fill: '#fff', stroke: INK, sw: 14, rot: .2 }); }
      duck(1500 - (t - cut) * 22, GY + 110, .95, { walk: !aw, flip: true, hat: 'pirate' });
      fart(250, GY - 30, seg(t, T.e.b + .55, T.e.b + 1.9), 1.5);
      pirate({ x: 300, y: GY + 90, s: 1.2, mood: aw || t > T.e.b + .5 ? 'shock' : 'sad', walk: aw || t > T.e.b ? .2 : wob, stride: 34, rh: [40, -34], lh: [-60, -10], lookX: 1 });
      steve({ x: 1640, y: GY + 90, s: 1.2, flip: true, hat: ['bandana', 'propeller'], tunic: '#fff', stripes: '#3c78d8', mood: aw ? 'shock' : 'ok', walk: aw || t > T.e.b ? .7 : wob + .4, stride: 34, rh: [44, -40], lh: [-50, 0], sweat: aw });
    }
  }
};
S.c3 = {
  pre: .2, post: .9, sfx: (T) => [[.1, 'pop', .6], [T.s.b - .1, 'harp', .7], [T.e.b, 'crickets', .7], [T.at('c', .45), 'slap', .9], [T.at('c', .7), 'clap', .8]],
  draw(t, T) {
    const c = t > T.s.c, kz = back(seg(t, T.s.c, T.s.c + .25));
    cam(lerp(W / 2, 1180, kz), lerp(H / 2, 600, kz), lerp(1, 1.18, kz), () => {
      bg('#2d2f57'); G.ctx.fillStyle = 'rgba(255,240,170,.28)'; G.ctx.beginPath(); G.ctx.moveTo(520, -60); G.ctx.lineTo(210, GY); G.ctx.lineTo(880, GY); G.ctx.fill();
      ground(GY - 40, '#a5683a'); for (let i = 0; i < 9; i++) oval(120 + i * 215, 70 + (i % 2) * 30, 8, 8, { fill: '#fff', stroke: null });
      at(540, GY + 10, 0, 1.2, () => { curve([[-80, 0], [-96, -60], [-80, -120], [80, -120], [96, -60], [80, 0]], { close: true, fill: '#8a5a2b', lw: 8 }); line(-90, -36, 90, -36, { lw: 8 }); line(-90, -86, 90, -86, { lw: 8 }); });
      caesar({ x: 540, y: GY - 134, s: 1.25, talk: T.m('CA'), mood: c ? 'mad' : 'smug', headRot: c ? 0 : sin(.5) * .12, rh: c ? [120, -20] : [96, -70 + sin(.7) * 34], lh: [-46, 24], lp: P.scroll, lookX: 1 });
      if (!c && t > T.s.b) { for (let i = 0; i < 5; i++) { const k = (t * .3 + i / 5) % 1; at(700 + k * 420, 420 - Math.sin(k * 5 + i) * 90, k * 5, .7, () => { for (let a = 0; a < 5; a++) oval(Math.cos(a * 1.257) * 20, Math.sin(a * 1.257) * 20, 15, 15, { fill: '#ff6b7d', lw: 4 }); oval(0, 0, 10, 10, { fill: '#ffd23f', lw: 3 }); }); } }
      const cl = c && t > T.at('c', .66), h = cl ? Math.abs(sin(3.4)) * 26 : 0;
      const seat = (x, f) => { rect(x - 80, GY - 20, 160, 50, { fill: '#7d4c22', lw: 7 }); f(); };
      seat(1000, () => pirate({ x: 990, y: GY + 40, s: 1.15, sit: true, flip: true, mood: 'sleepy', mouth: 'frown', headRot: .12, lookX: .4, rh: cl ? [58, 0 - h] : [40, 50], lh: cl ? [42, 8 + h] : [-40, 50] }));
      seat(1330, () => pirate({ x: 1320, y: GY + 40, s: 1.15, sit: true, flip: true, hat: 'bandana', patch: false, beard: 'brown', stripes: '#5bb450', snot: !c, mood: c ? 'shock' : 'sleepy', mouth: c ? 'o' : 'frown', rh: [50, 40], lh: [-40, 50], sweat: c }));
      seat(1650, () => steve({ x: 1640, y: GY + 40, s: 1.15, sit: true, flip: true, hat: ['bandana', 'propeller'], tunic: '#fff', stripes: '#3c78d8', mood: c ? 'shock' : 'ok', mouth: c ? 'grin' : 'flat', rh: [58, 0 - (c ? Math.abs(sin(4)) * 30 : 0)], lh: [42, 8 + (c ? Math.abs(sin(4)) * 30 : 0)] }));
      if (c) { const k = back(seg(t, T.at('c', .42), T.at('c', .42) + .25)); at(1290, 380, -.06, k, () => { rect(-330, -64, 660, 128, { fill: '#e0443e', lw: 9 }); text(T.tr('ILLITERATE BARBARIAN', 'ĐỒ MAN DI MÙ CHỮ'), 0, 4, { size: 78, fill: '#fff', max: 610 }); }); }
    });
  }
};
S.c6 = {
  pre: .2, post: 1.1, sfx: (T) => [[.1, 'pop', .7], [T.s.b, 'tick', .7], [T.at('b', .4), 'tick', .7], [T.at('b', .78), 'vine', .9]],
  draw(t, T) {
    rays(960, 540, '#ff9ec0', '#ffb0cd', .04); const st = t > T.at('b', .78);
    caesar({ x: 480, y: GY + 80, s: 1.75, talk: T.m('CA'), mood: st ? 'mad' : 'smug', lookX: 1, lookY: .5, rh: [84, 0], lh: [40 + sin(5) * 6, 24], rp: () => at(0, -20, .15, 1, () => { rect(-24, -44, 48, 84, { fill: '#33323c', lw: 6 }); }) });
    const k = back(seg(t, .1, .45)); at(1290, 500, .03, k, () => {
      rect(-390, -440, 780, 880, { fill: '#33323c', lw: 14 }); rect(-350, -380, 700, 760, { fill: '#fff', lw: 6 }); rect(-350, -380, 700, 250, { fill: '#aee3f2', lw: 6 }); at(0, -160, 0, .5, () => ship(0, 0, 1, { sail: '#33323c', emblem: () => skull(1.15) }));
      text(T.tr('PIRATE SHIP HOTEL', 'KHÁCH SẠN TÀU CƯỚP'), 0, -70, { size: 74, max: 640 });
      const star = (x, y, r, f) => { const p = []; for (let i = 0; i < 10; i++) { const a = -1.571 + i * .6283, q = i % 2 ? r * .45 : r; p.push([x + Math.cos(a) * q, y + Math.sin(a) * q]); } poly(p, { fill: f, lw: 6, j: 1.2 }); };
      for (let i = 0; i < 5; i++) star(-240 + i * 120, 50, 54, i === 0 && st ? '#ffd23f' : '#e3e3e8');
      [[T.tr('- smells like fish', '- phòng thúi cá'), 0], [T.tr('- terrible massage', '- mát xa dở ẹc'), .4], [T.tr('- food: also fish', '- ăn sáng: cũng cá'), .6]].forEach(([q, w], i) => { if (t > T.at('b', w)) text(q, -300, 160 + i * 76, { size: 62, font: 'Patrick', align: 'left', max: 610 }); });
    });
  }
};
S.c4 = {
  pre: .2, post: 1.3, sfx: (T) => [[0, 'crackle', .5], [T.s.b, 'laugh', .4], [T.at('c', .42), 'scratch', .9], [T.at('c', .55), 'drone', .9], [T.e.c + .15, 'vine', 1]],
  draw(t, T) {
    const cr = t > T.at('c', .42);
    if (!cr) {
      const L1 = t > T.s.b - .1, b = L1 ? Math.abs(sin(3)) * 14 : 0; bg('#28305e'); oval(1600, 180, 80, 80, { fill: '#fff3c4' }); sea(560, '#2f5f9c', 8, .2); ground(720, '#d9b06a');
      pirate({ x: 480, y: GY + 20 - b, s: 1.35, talk: T.m('PI'), mood: 'happy', mouth: 'grin', headRot: L1 ? sin(2.6) * .15 : 0, rh: [30, 50], lh: [-50, 40], lookX: 1 });
      caesar({ x: 1010, y: GY - 10, s: 1.3, talk: T.m('CA') || (t < T.s.b ? T.m('N') * .8 : 0), mood: 'happy', mouth: 'grin', rh: [80, -50 + sin(1.5) * 20], lh: [-70, -20] });
      steve({ x: 1480, y: GY + 20 - b * .8, s: 1.3, flip: true, hat: ['bandana', 'propeller'], tunic: '#fff', stripes: '#3c78d8', mood: L1 ? 'derp' : 'happy', mouth: L1 ? 'derp' : 'grin', headRot: L1 ? sin(2.8, 1) * .15 : 0, rh: [30, 46] });
      at(750, GY + 90, 0, 1.5, () => { fire(); line(-50, 6, 50, 18, { lw: 16, stroke: '#7a4a1e' }); line(-50, 18, 50, 4, { lw: 16, stroke: '#7a4a1e' }); });
      if (L1 && t < T.s.c) { label('HA HA HA', 380, 300, t, T.s.b, { size: 100 }); label('HA HA', 1540, 330, t, T.s.b + .3, { size: 80, rot: .1 }); }
      if (t < T.s.b) { const k = pop(t, T.at('a', .5)); if (k > 0) at(1010, 250, 0, k, () => { bubble(0, 0, 420, 210, 10, 180); for (const x of [-110, 0, 110]) { line(x, -70, x, 70, { lw: 13, stroke: '#7a4a1e' }); line(x - 40, -34, x + 40, -34, { lw: 13, stroke: '#7a4a1e' }); } }); }
    } else {
      const k = seg(t, T.at('c', .42), T.dur); cam(960, 520, 1 + k * .25, () => { bg('#7a1220'); for (let i = 0; i < 18; i++) { const a = i / 18 * 6.283; line(960 + Math.cos(a) * 620, 520 + Math.sin(a) * 620, 960 + Math.cos(a) * 1300, 520 + Math.sin(a) * 1300, { lw: 26, stroke: '#4c0a14' }); } caesar({ x: 960, y: 1450, s: 3.6, mood: 'smug', mouth: 'flat', talk: T.m('CA') * .6, lookX: 0, blink: false, lh: [-60, 60], rh: [60, 60] }); });
    }
  }
};
S.c5 = {
  pre: .2, post: 1.0, sfx: (T) => [[T.at('a', .15), 'coin', .9], [T.at('a', .55), 'horn', .8], [T.s.b - .1, 'pop', .6], [T.at('c', .1), 'tick', .9], [T.at('c', .4), 'tick', .9], [T.at('c', .8), 'tick', 1], [T.at('c', .85), 'boom', .6], [T.s.d - .1, 'slam', .9], [T.s.d + .2, 'clap', .7]],
  draw(t, T) {
    if (t < T.s.b - .08) {
      bg('#c9ecf7'); cloud(420, 190, 1.1); sun(1650, 180, 78, 'smug'); sea(620, '#53b4e4', 12, .3, 2);
      const b = T.at('a', .5), k = seg(t, .2, b), q = seg(t, b, T.s.b);
      if (t < b) { at(lerp(900, 2150, ease(k)), 800, sin(.5) * .05, 1.15, () => { caesar({ x: 0, y: 20, s: 1, mood: 'happy', mouth: 'smile', rh: [70, -90 + sin(2) * 20], flip: true }); curve([[-190, -40], [-150, 40], [0, 54], [150, 40], [190, -40], [0, -26]], { close: true, fill: '#c98b52', lw: 8 }); }); ship(420, 800, .95, { sail: '#33323c', emblem: () => skull(1.15), hull: '#8a5a2b', crew: () => { pirate({ x: 120, y: -80, s: .62, mood: 'happy', rh: [40, 10], rp: () => { oval(0, -4, 42, 38, { fill: '#e8b730', lw: 6 }); text('50', 0, -2, { size: 40 }); } }); } }); }
      else for (let i = 0; i < 4; i++) ship(lerp(2350, 1500 - (i % 2) * 560, out(q)) + (i > 1 ? 120 : 0), 700 + i * 58, .62 + i * .12, { flip: true, sail: '#e0443e', flag: '#ffce3a', emblem: () => at(0, 0, 0, [-1, 1], () => text('SPQR', 0, 0, { size: 84, fill: '#ffce3a' })), crew: i === 3 ? () => caesar({ x: 215, y: -88, s: .85, mood: 'mad', rh: [90, -30], rp: P.sword(1.2) }) : null });
      sea(910, '#3b9fd6', 14, .4);
    } else if (t < T.s.c - .08) {
      bg('#c9ecf7'); sea(560, '#53b4e4', 10, .3); for (let i = 0; i < 3; i++) ship(1250 + i * 230, 590 + i * 16, .34 + i * .05, { flip: true, sail: '#e0443e' }); ground(700, '#ecca86');
      duck(1420, GY + 90, 1.2, { hat: 'laurel', bob: true, quack: true, flip: true }); pirate({ x: 620, y: GY + 60, s: 1.5, talk: T.m('PI'), mood: 'happy', mouth: 'grin', lookX: 1, rh: [80, -100 + sin(2.6) * 26] });
      steve({ x: 1050, y: GY + 70, s: 1.35, hat: ['bandana', 'propeller'], tunic: '#fff', stripes: '#3c78d8', mood: 'happy', mouth: 'smile', rh: [70, -100 + sin(2.6, 1) * 26], lh: [-60, -100 + sin(2.6) * 26], lookX: 1 });
    } else if (t < T.s.d - .08) {
      const [sx, sy] = shake(t > T.at('c', .8) && t < T.at('c', .8) + .25 ? 14 : 0); cam(W / 2 + sx, H / 2 + sy, 1, () => {
        bg('#b5342b'); at(960, 470, -.03, 1, () => {
          rect(-480, -400, 960, 830, { fill: '#fbeebf', lw: 10 }); text(T.tr("CAESAR'S TO-DO LIST", 'VIỆC CẦN LÀM CỦA XÊ-DA'), 0, -310, { size: 88, max: 860 }); line(-400, -245, 400, -245, { lw: 7 });
          [[T.tr('Take a nap', 'Ngủ trưa'), .1], [T.tr('Read my poems', 'Đọc thơ'), .4], [T.tr('Crucify all pirates', 'Đóng đinh bọn cướp'), .8]].forEach(([s, k], i) => { const y = -130 + i * 185; rect(-400, y - 48, 96, 96, { fill: '#fff', lw: 8 }); text(s, -260, y, { size: 88, font: 'Patrick', align: 'left', max: 660 }); const q = seg(t, T.at('c', k), T.at('c', k) + .14); if (q > 0) poly([[-386, y - 6], [-356, y + 30], [lerp(-356, -280, q), lerp(y + 30, y - 70, q)]], { close: false, stroke: '#2f9e44', lw: 18 }); });
        });
      });
    } else {
      bg('#4b4a5a'); for (let r = 0; r < 6; r++) for (let i = 0; i < 9; i++) rect(i * 240 - 100 + (r % 2) * 120, r * 150 - 30, 236, 146, { fill: null, stroke: '#3b3a48', lw: 6 }); ground(GY + 20, '#33323f');
      const h = Math.abs(sin(4)) * 40; steve({ x: 960, y: GY + 90, s: 1.9, hat: ['bandana', 'propeller'], tunic: '#fff', stripes: '#3c78d8', talk: T.m('ST'), mood: 'sad', tears: true, rh: [14 + h * .5, 20], lh: [-4 - h * .5, 20] });
      const y = lerp(-1100, 0, bounce(seg(t, T.s.d - .08, T.s.d + .3))); at(0, y, 0, 1, () => { for (let i = 0; i < 9; i++) line(200 + i * 190, -50, 200 + i * 190, 1000, { lw: 26, stroke: INK }); for (let i = 0; i < 9; i++) line(200 + i * 190, -50, 200 + i * 190, 1000, { lw: 13, stroke: '#8e95a3' }); });
    }
  }
};

// ---------------- #4 PHIÊN TÒA XÁC CHẾT
const pope = C.pope = (o) => man({ hat: 'mitre', robe: '#fff6d8', sash: '#e8b730', cape: '#c33a4a', mood: 'angry', browW: 12, seed: 5, ...o });
const corpse = C.corpse = (o) => man({ hat: 'mitre', robe: '#e9dfc0', cape: '#8a3a4a', skin: '#b8d6a0', dead: true, mouth: 'flat', armC: INK, seed: 9, ...o });
S.t4 = title(4, 'SUING A DEAD GUY', 'KIỆN CẢ NGƯỜI CHẾT', '#7d5ba6', '#8d6cb8', (t) => corpse({ dance: 1.2, x: 1330, y: 690, s: 1.3, flip: true, headRot: .3 + sin(.4) * .05, rh: [60, 60], lh: [-50, 74] }));
function court(t) { bg('#7f3b46'); for (let i = 0; i < 6; i++) { const x = 100 + i * 345; rect(x - 40, 60, 80, 700, { fill: '#e6d5ba', lw: 8 }); rect(x - 62, 40, 124, 44, { fill: '#e6d5ba', lw: 7 }); } for (let i = 0; i < 5; i++) { const x = 272 + i * 345; curve([[x - 84, 470], [x - 84, 270], [x, 170], [x + 84, 270], [x + 84, 470]], { fill: '#ffd98a', lw: 8 }); line(x, 210, x, 468, { lw: 6 }); line(x - 82, 340, x + 82, 340, { lw: 6 }); } ground(760, '#5e2a35'); }
function throne(x, y, s = 1) { at(x, y, 0, s, () => { poly([[-120, 0], [-130, -330], [0, -400], [130, -330], [120, 0]], { fill: '#b5342b', lw: 9 }); rect(-160, -120, 46, 120, { fill: '#e8b730', lw: 7 }); rect(114, -120, 46, 120, { fill: '#e8b730', lw: 7 }); oval(0, -372, 18, 18, { fill: '#ffce3a', lw: 6 }); }); }
function podium(x, y) { rect(x - 150, y - 250, 300, 300, { fill: '#8a5a2b', lw: 9 }); rect(x - 180, y - 282, 360, 46, { fill: '#a8713e', lw: 8 }); }
function flies(x, y, t) { for (let i = 0; i < 4; i++) { const a = t * (3 + i) + i * 2; oval(x + Math.cos(a) * (80 + i * 22), y + Math.sin(a * 1.4) * 50, 6, 5, { fill: INK, lw: 3 }); } }
S.f1 = {
  pre: .3, post: 1.0, sfx: (T) => [[T.at('a', .3), 'dart', .9], [T.at('a', .5), 'dart', .9], [T.at('a', .9), 'slam', .9], [T.s.b, 'thunder', .7], [T.e.b + .2, 'dig', .9]],
  draw(t, T) {
    if (t < T.s.b - .06) {
      cam(W / 2, H / 2, 1 + .05 * seg(t, 0, T.s.b), () => {
        court(t);
        at(1330, 380, .02, 1.25, () => { rect(-190, -230, 380, 440, { fill: '#e8b730', lw: 10 }); rect(-155, -195, 310, 370, { fill: '#cfe6ee', lw: 7 }); G.ctx.save(); G.ctx.beginPath(); G.ctx.rect(-152, -192, 304, 364); G.ctx.clip(); man({ x: 0, y: 330, s: 1.2, hat: 'mitre', robe: '#fff6d8', beard: 'grey', mood: 'ok', mouth: 'smile', mouthY: 36, seed: 7 }); G.ctx.restore(); rect(-150, 172, 300, 54, { fill: '#fff6d8', lw: 6 }); text(T.tr('FORMOSUS', 'PHOÓC-MÔ'), 0, 202, { size: 42 }); });
        const da = [[.3, 1290, 320], [.5, 1380, 420]]; let rh = [70, -70];
        for (const [k, x, y] of da) { const a = T.at('a', k), q = seg(t, a - .22, a); if (q > 0) { const px = lerp(760, x, q), py = lerp(480, y, q) - Math.sin(q * 3.14) * 60; line(px - 46, py - 6, px, py, { lw: 9 }); poly([[px - 70, py - 24], [px - 44, py - 6], [px - 70, py + 10]], { fill: '#4aa8ff', lw: 5 }); } if (t > a - .35 && t < a + .1) rh = t < a - .22 ? [-10, -100] : [110, -40]; }
        pope({ x: 620, y: GY + 60, s: 1.45, mood: 'mad', lookX: 1, rh, headRot: sin(1.4) * .04 });
        const k = seg(t, T.at('a', .9), T.at('a', .9) + .14); if (k > 0) at(1330, 380, -.25, lerp(2.6, 1, k), () => { rect(-250, -80, 500, 160, { fill: null, stroke: '#d62828', lw: 18 }); text(T.tr('DEAD', 'ĐÃ CHẾT'), 0, 6, { size: 150, fill: '#d62828', max: 450 }); });
      }); plaque(T.tr('ROME, 897', 'RÔ-MA, 897'), t);
    } else if (t < T.e.b + .15) {
      const sh = shake(T.m('PO') * 16); cam(960 + sh[0], 540 + sh[1], 1, () => { rays(960, 560, '#c33a4a', '#a82c3c', .1); pope({ x: 900, y: 1330, s: 2.7, mood: 'mad', talk: T.m('PO') * 1.15, lh: [-80, -20], rh: [110, -60 + sin(3) * 16], lookX: .6 }); });
    } else {
      bg('#26304f'); oval(1560, 190, 84, 84, { fill: '#fff3c4' }); hills(700, '#38543f', 1, 26); ground(GY - 40, '#4f6b43'); at(1220, GY, 0, 1.2, () => { curve([[-110, 0], [-110, -170], [0, -240], [110, -170], [110, 0]], { fill: '#b9bcc6', lw: 9 }); text('R.I.P.', 0, -120, { size: 80 }); });
      const d = sin(1.3); steve({ x: 780, y: GY + 60, s: 1.45, mood: 'sad', sweat: true, lookX: .6, lookY: .8, lean: .15 + d * .12, rh: [70, 30 + d * 24], lh: [24, 20 + d * 20], rp: P.shovel(-.5 + d * .15) });
      for (let i = 0; i < 5; i++) { const k = (t * 1.3 + i * .2) % 1; oval(900 - k * 330, GY + 40 - Math.sin(k * 3.14) * 230, 15, 12, { fill: '#6b4a2b', lw: 5 }); } curve([[860, GY + 70], [960, GY + 20], [1090, GY + 74]], { fill: '#6b4a2b', lw: 8 });
    }
  }
};
S.f2 = {
  pre: .2, post: 1.0, sfx: (T) => [[T.at('a', .3), 'pop', .7], [T.at('a', .42), 'pop', .7], [T.at('a', .62), 'thud', .9], [T.s.b, 'gavel', .8], [T.e.b + .2, 'crickets', 1], [T.e.b + 1.2, 'squeak', .8], [T.e.b + 1.75, 'thud', .8], [T.e.b + 2.25, 'fart', 1.3], [T.s.c, 'horn', .6]],
  draw(t, T) {
    const cz = t > T.e.b + .15 && t < T.s.c - .05, sit = T.at('a', .62);
    cam(cz ? 1330 : W / 2, cz ? 600 : H / 2, cz ? 1.65 : 1, () => {
      court(t); throne(1360, GY + 40, 1.15);
      const k = seg(t, .2, sit), y = t < sit ? lerp(-300, GY + 10, k * k) : GY + 10, off = seg(t, T.e.b + 1.2, T.e.b + 1.7);
      const dressed = t > T.at('a', .4);
      corpse({ x: 1350, y, s: 1.35, flip: true, sit: true, robe: null, tunic: dressed ? '#e9dfc0' : null, hat: dressed ? 'mitre' : null, cape: null, sash: dressed ? '#e8b730' : null, headRot: .25 + (t < sit ? sin(1.5) * .3 : 0) + off * .35, rh: [54, 64], lh: [-60, 60], lookX: 0 });
      if (off > 0) { const h = seg(t, T.e.b + 1.35, T.e.b + 1.75); at(1210 - h * 40, lerp(720, GY + 80, h * h), h * 4, 1.5, () => { oval(0, 0, 15, 13, { fill: '#b8d6a0', lw: 5 }); for (const a of [-.6, 0, .6]) line(0, 0, Math.sin(a) * 30, -Math.cos(a) * 30, { lw: 6, stroke: '#7d9a68' }); }); }
      const fk = seg(t, T.e.b + 2.25, T.e.b + 4.6); fart(1230, 800, fk, 1.9); if (fk > .25 && t < T.s.c + 1.5) for (let i = 0; i < 4; i++) { const q = Math.min(1, (fk - .25) * 3); oval(1250 + i * 60, lerp(470, GY + 40, q * q), 6, 5, { fill: INK, lw: 3 }); } else flies(1350, 480, t);
      if (!cz) { const sp = t > T.s.b; pope({ x: 500, y: GY - 60, s: 1.45, talk: T.m('PO'), mood: t > T.s.c ? 'shock' : 'mad', mouth: t > T.s.c ? 'grin' : 'mad', lookX: 1, rh: sp ? [130, -46 + sin(2) * 12] : [60, 20], lh: [-50, 30] }); podium(500, GY + 60); }
      if (cz) text('...', 1330, 330, { size: 150, fill: '#fff', stroke: INK, sw: 20 });
      if (t > T.s.c) label('A-HA!', 780, 260, t, T.s.c, { size: 130 });
    });
  }
};
S.f3 = {
  pre: .2, post: .9, sfx: (T) => [[T.at('a', .4), 'squeak', .7], [T.s.b, 'squeak', .6], [T.s.c - .02, 'gavel', 1], [T.s.c + .2, 'gavel', 1], [T.s.c + .1, 'boom', .7], [T.at('b', .66), 'toot', .8], [T.at('a', .1), 'quack', .7]],
  draw(t, T) {
    if (t < T.s.c - .08) {
      const z = 1 + .35 * ease(seg(t, T.e.a, T.s.b + .4)); cam(lerp(960, 1200, seg(z, 1, 1.35)), lerp(540, 590, seg(z, 1, 1.35)), z, () => {
        court(t); throne(1300, GY + 40, 1.15); const tk = T.m('ST');
        steve({ x: 1090, y: GY + 10, s: 1.4, robe: '#5a4632', tunic: null, hat: ['propeller'], mood: 'shock', sweat: true, talk: tk, lookX: -.4, rh: [88, -40 - tk * 20], lh: [-50, 40] });
        corpse({ x: 1290, y: GY + 10, s: 1.35, flip: true, sit: true, robe: null, tunic: '#e9dfc0', sash: '#e8b730', cape: null, headRot: .1 + tk * .35 * Math.sin(t * 18), talk: tk * .9, rh: [60, 20 - tk * 90], lh: [-60, 60] });
        flies(1330, 480, t); fart(1240, 820, seg(t, T.at('b', .66), T.at('b', .66) + 1.6), 1.4); duck(770, GY + 80, 1.1, { hat: 'mitre', quack: t < 1, bob: true });
        pope({ x: 420, y: GY - 60, s: 1.4, mood: 'mad', lookX: 1, rh: [50, 0], rp: P.gavel(.3), lh: [-50, 30] }); podium(420, GY + 60);
      });
    } else {
      const u = t - T.s.c, sh = shake(u < .5 ? 24 : 4); cam(960 + sh[0], 540 + sh[1], 1, () => { rays(960, 540, '#ffb12e', '#ff9718', .12); burst(1130, 440, 520, '#e0443e', 16, '#ff6a5a'); pope({ x: 430, y: 1150, s: 2.1, mood: 'mad', mouth: 'scream', talk: T.m('PO'), rh: [90, u < .1 ? -120 : -10 - Math.abs(sin(2.4)) * 60], rp: P.gavel(.9), lh: [-60, 10], lookX: 1 }); text(T.tr('GUILTY!', 'CÓ TỘI!'), 1150, 440, { size: 260, fill: '#fff', stroke: INK, sw: 38, rot: -.1, s: back(seg(u, 0, .25)), max: 760 }); });
    }
  }
};
S.f4 = {
  pre: .2, post: 1.4, sfx: (T) => [[T.at('a', .25), 'snip', .9], [T.at('a', .7), 'whoosh', .7], [T.at('a', .97), 'splash', 1], [T.s.b - .1, 'mob', .8], [T.at('b', .72), 'slam', 1], [T.s.c - .1, 'fanfare', .8], [T.at('c', .35), 'ding', .9], [T.e.c + .1, 'horn2', .8]],
  draw(t, T) {
    if (t < T.s.b - .08) {
      bg('#ffd9a0'); sun(300, 190, 78, 'shock'); hills(640, '#d9a066', 1, 30);
      sea(800, '#4f9fb0', 10, .3); curve([[620, 1000], [620, 700], [800, 640], [980, 720], [980, 1000]], { fill: null, lw: 10 });
      poly([[-60, 560], [1080, 560], [1080, 640], [1010, 640], [1010, 1200], [880, 1200], [880, 760], [760, 700], [640, 760], [640, 1200], [500, 1200], [500, 640], [-60, 640]], { fill: '#cbb08a', lw: 9 });
      const a = T.at('a', .7), k = seg(t, a, T.at('a', .97)), sw = t < a ? Math.sin(t * 5) * .15 : 0;
      man({ x: 460, y: 566, s: 1.05, hat: 'helmet', tunic: '#7a6ff0', mood: 'ok', mouth: 'grin', rh: t < a ? [90, -20] : [90, -90], lh: [-40, 40], lookX: 1 });
      steve({ x: 850, y: 566, s: 1.05, flip: true, robe: '#5a4632', tunic: null, mood: 'sad', rh: t < a ? [90, -20] : [70, -110] });
      const x = lerp(655, 1480, k), y = t < a ? 640 : lerp(640, 900, k) - Math.sin(k * 3.14) * 480;
      if (k < 1) corpse({ x, y, s: .95, rot: 1.5 + sw + k * 8, robe: '#e9dfc0', cape: null, rh: [40, 60], lh: [-60, 40] });
      if (k >= 1) { for (let i = 0; i < 9; i++) { const q = seg(t, T.at('a', .97), T.at('a', .97) + .8), an = -3.14 * (i + .5) / 9; oval(1480 + Math.cos(an) * 250 * q, 840 + Math.sin(an) * 420 * q + 520 * q * q, 24 * (1 - q * .5), 30 * (1 - q * .5), { fill: '#a6dcea', lw: 6 }); } }
      const q = pop(t, T.at('a', .25)); if (q > 0 && t < a) at(1440, 300, .06, q, () => { rect(-230, -120, 460, 240, { fill: '#fff', lw: 9 }); text(T.tr('FINGERS', 'NGÓN TAY'), 0, -62, { size: 70 }); text('10  →  7', 0, 42, { size: 120, fill: '#d62828' }); });
      sea(960, '#3f8a9c', 12, .4, 1);
    } else if (t < T.s.c - .1) {
      const j = T.at('b', .72);
      if (t < j) {
        bg('#ff9d5c'); hills(620, '#d9713c', 2, 30); for (let i = 0; i < 7; i++) house(120 + i * 290, 720, .9, '#e6c79a', { roof: '#b5533c' }); ground(740, '#c98b52');
        const u = t - T.s.b; pope({ x: 1420 + sin(.7) * 40, y: GY + 60, s: 1.3, flip: false, mood: 'shock', mouth: 'scream', walk: u * 3, lean: .2, lh: [-70, -90 + sin(5) * 14], rh: [70, -96 + sin(5, 2) * 14], sweat: true });
        for (let i = 0; i < 5; i++) man({ x: 140 + i * 215 + sin(.9, i) * 24, y: GY + 60 + (i % 2) * 44, s: 1.1, tunic: ['#5bb450', '#7a6ff0', '#e0443e', '#3cc2b0', '#f2a51f'][i], mood: 'mad', mouth: 'scream', lean: .15, walk: u * 2.8 + i * .21, lookX: 1, rh: [60, -90 + sin(3, i) * 24], seed: i, hat: i % 2 ? 'tuft' : null, rp: i % 2 ? P.torch : () => { line(0, 80, 0, -90, { lw: 9, stroke: '#7a4a1e' }); for (const x of [-24, 0, 24]) line(x, -90, x, -150, { lw: 7 }); line(-24, -90, 24, -90, { lw: 7 }); } });
      } else {
        const sh = shake(t < j + .3 ? 18 : 0); cam(960 + sh[0], 540 + sh[1], 1, () => { bg('#3d3f4d'); for (let r = 0; r < 6; r++) for (let i = 0; i < 9; i++) rect(i * 240 - 100 + (r % 2) * 120, r * 150 - 30, 236, 146, { fill: null, stroke: '#31323e', lw: 6 }); ground(GY + 20, '#2a2b36'); pope({ x: 960, y: GY + 100, s: 1.8, mood: 'sad', tears: true, lh: [-95, -20], rh: [95, -20], cape: null }); const y = lerp(-1100, 0, bounce(seg(t, j, j + .35))); for (let i = 0; i < 9; i++) { line(200 + i * 190, y - 50, 200 + i * 190, y + 1000, { lw: 26 }); line(200 + i * 190, y - 50, 200 + i * 190, y + 1000, { lw: 13, stroke: '#8e95a3' }); } });
      }
    } else {
      rays(960, 600, '#2f7d5b', '#378c67', .05); rect(440, 90, 1040, 360, { fill: '#23242e', lw: 12 }); text(T.tr('DEAD GUY', 'XÁC CHẾT'), 700, 160, { size: 86, fill: '#b8d6a0' }); text(T.tr('STEPHEN', 'STÊ-PHA-NÔ'), 1220, 160, { size: 86, fill: '#ff8b94' });
      const s = t > T.at('c', .35); duck(960, GY + 80, 1.5, { twerk: true, quack: true }); text(s ? '1' : '0', 700, 330, { size: 220, fill: '#ffd23f', s: s ? back(seg(t, T.at('c', .35), T.at('c', .35) + .3)) : 1 }); text('0', 1220, 330, { size: 220, fill: '#ffd23f' }); text('-', 960, 300, { size: 160, fill: '#fff' });
      corpse({ x: 290, y: GY + 60, s: 1.45, dance: 1.6, mouth: 'grin', headRot: sin(1) * .16, cape: null, rh: [80, -70 + sin(2) * 14], lh: [-80, -60 - sin(2) * 14], over: ({ head }) => at(head[0], head[1] - 8, -Math.sin(t * 1.6 * 6.283 + 9) * .28, 1, () => { rect(-46, -20, 44, 30, { fill: INK, lw: 5 }); rect(4, -20, 44, 30, { fill: INK, lw: 5 }); line(-46, -16, 48, -16, { lw: 8 }); }) });
      pope({ x: 1660, y: GY + 60, s: 1.35, flip: true, mood: 'sad', tears: true, headRot: .2, lh: [-40, 76], rh: [40, 76] });
      for (let i = 0; i < 40; i++) { const y = ((hash(i) * 1300 + t * 330) % 1300) - 100; at(hash(i * 5) * W, y, t * 3 + i, 1, () => rect(-10, -6, 20, 12, { fill: ['#ffd23f', '#ff5d73', '#4aa8ff', '#fff'][i % 4], lw: 3 })); }
    }
  }
};

// node thumb.js <out.jpg>
const Q = require('../render/quick'), { D, Y } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
D.front(x, 3, { night: 1, lit: .9, amt: 0 }); Q.tint(x, '#141c50', .3); Q.rain(x, 3, 1, { a: .6 }); Q.glow(x, 1560, 760, 700, .55, '255,224,170');
Q.human(x, { x: 1060, y: 1330, s: 2.5, t: 1, who: 'taichi', emo: 'cry', look: .8, lookY: .1, m: .2, blink: 0, armR: 1.35 });
Q.dog(x, { x: 1600, y: 1130, s: 2.9, t: 1.03, sit: 1, wet: .8, emo: 'happy', look: -.4, m: 0, blink: 0, noShadow: 1 });
Q.shade(x, '14,18,56'); Q.thumbText(x, [['犬も、', 210, 1], ['かえって', 160], ['きますか', 160]], 'お盆・泣けるアニメ', { ink: '#1a1f50', col: '#b8503f' }); Q.saveThumb(c, process.argv[2]);

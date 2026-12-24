// node thumb.js <out.jpg>
const Q = require('../render/quick'), { B } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
x.save(); x.translate(-300, -330); x.scale(1.3, 1.3); B.hill(x, 3, 1200, { mood: 'rain', amt: .6 }); x.restore(); Q.rain(x, 3, .7, { a: .6 }); Q.glow(x, 1380, 420, 800, .45, '255,220,190');
const A = Q.actors({ M: ['human', '-', { who: 'mamaY' }] })(x, 1, { m: () => 0 });
A.M(1560, 1330, 2.7, { emo: 'tear', look: -.7, lookY: .5, armL: 1.25 });
Q.word(x, { x: 1060, y: 760, s: 1.9, t: 1, lift: 0, noShadow: 1, name: 'きらい', col: '#4a4258', ink: '#2a2436', dark: 1, spike: 1, emo: 'tear', look: .5, core: .5, blink: 0 });
Q.shade(x, '46,34,66'); Q.thumbText(x, [['きらい、の', 150, 1], ['ほんとうの', 140], ['名前', 210, 1]], '母の日・泣けるアニメ', { ink: '#3a2a52', col: '#c9505a' }); Q.saveThumb(c, process.argv[2]);

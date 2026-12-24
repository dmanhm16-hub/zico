// node thumb.js <out.jpg>
const Q = require('../render/quick'), { glow } = Q, J = Q.J, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
x.save(); x.translate(-120, -40); x.scale(1.12, 1.12); J.tera(x, 2, { snow: 1 }); x.restore(); glow(x, 1330, 640, 760, .5, '255,226,150'); J.snowF(x, 2, 90, .9, 1.3);
for (const [X, y, r, m, d] of [[1500, 170, .2, 8, 23], [1790, 260, -.15, 12, 31], [1180, 150, .1, 2, 9]]) J.calP(x, X, y, 1.15, r, m, d, .5);
const o = { x: 1680, y: 1150, s: 2.2, t: 1, who: 'kotoshi', mask: Q.kotoHat, emo: 'happy', look: -.6, m: 0, noShadow: 1, armL: 1.2 }; Q.human(x, o); Q.kotoCoat(x, o.x, o.y, o.s); Q.human(x, { x: 1200, y: 1150, s: 2.1, t: 1, who: 'nao', emo: 'cry', look: .5, m: 0, blink: 0, noShadow: 1 });
Q.shade(x, '20,24,60'); Q.thumbText(x, [['最悪の一年に', 134], ['ありがとう。', 158, 1]], '大晦日・泣けるアニメ', { ink: '#1c2050', col: '#4a4a98' }); Q.saveThumb(c, process.argv[2]);

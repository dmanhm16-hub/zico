// node thumb.js <out.jpg>
process.env.THUMB = '1'; const Q = require('../render/quick'), { glow, line } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d'), S = require('./shots');
x.save(); x.translate(260, 0); Q.J.shrine(x, 2, { mood: 'clear', gold: 1 }); x.restore(); glow(x, 1280, 600, 760, .4, '255,236,170');
Q.human(x, { x: 1230, y: 1180, s: 2.3, t: 1, who: 'momoK', mask: Q.hanaK, emo: 'tear', look: .5, m: 0, blink: 0, noShadow: 1, armR: 1.1 }); Q.human(x, { x: 1660, y: 1160, s: 1.85, t: 1, who: 'kentaK', emo: 'happy', look: -.6, m: .6, noShadow: 1, armL: 2.3 }); S.LEAVES(x, 3, 26);
Q.shade(x, '60,24,30'); Q.thumbText(x, [['ねえね、', 150], ['おっきい！', 176, 1]], '七五三・泣けるアニメ', { ink: '#4a1a24', col: '#c03a4a' }); Q.saveThumb(c, process.argv[2]);

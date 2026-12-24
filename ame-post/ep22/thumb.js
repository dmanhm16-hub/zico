// node thumb.js <out.jpg>
process.env.THUMB = '1'; const Q = require('../render/quick'), { glow, hash } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d'), S = require('./shots');
S.FRONT({ w: 'sun', emo: 'cheer', ray: .5 })(x, 2); glow(x, 1250, 620, 800, .6, '255,236,170');
Q.band(x, { x1: 520, x2: 2040, y: 790, t: 1.2, cut: 1, face: 0 }); Q.human(x, { x: 1290, y: 1230, s: 2.5, t: 1, who: 'daichi', mask: Q.cap('#e04a42'), emo: 'cry', look: 0, m: .6, blink: 0, noShadow: 1, armL: 2.3, armR: 2.3 });
for (const [X, y, r] of [[1220, 960, 16], [1370, 1010, 14], [1180, 1040, 12]]) { Q.el(x, X, y, r, r * .8); Q.fs(x, '#8a6a4c', null); } Q.fall(x, 1.4, 44, { cols: ['#e8605a', '#ffd25a', '#5fa8dc', '#7fc46a', '#f59ab4'], w: 18, h: 11 });
Q.shade(x, '20,40,80'); Q.thumbText(x, [['ビリの子を', 142], ['まってた', 176, 1], ['テープ', 200, 1]], '運動会・泣けるアニメ', { ink: '#1f3a6a', col: '#c8463e' }); Q.saveThumb(c, process.argv[2]);

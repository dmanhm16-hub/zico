// node thumb.js <out.jpg>
process.env.THUMB = '1'; const Q = require('../render/quick'), { glow } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d'), S = require('./shots');
S.NST(x, 2, 430, { amt: 0 }); glow(x, 1330, 640, 720, .7, '255,190,110');
Q.kakashi(x, { x: 1230, y: 1240, s: 2.35, t: 1, emo: 'tear', look: .5, lookY: .15, candy: 1, blink: 0, noShadow: 1, armR: .75, armL: .5, wet: 0 });
Q.human(x, { x: 1660, y: 1160, s: 1.75, t: 1, who: 'ai', mask: Q.pumpHat, emo: 'happy', look: -.6, m: .5, armL: 1.25, noShadow: 1 }); Q.pumpkin(x, 960, 1060, 1.3, { t: 1 }); Q.rise(x, 2.3, 10, '255,220,140', .9, 40);
Q.shade(x, '24,14,50'); Q.thumbText(x, [['こわい顔で', 142], ['ごめんね', 186, 1]], 'ハロウィン・泣けるアニメ', { ink: '#2a1a4a', col: '#d0641e' }); Q.saveThumb(c, process.argv[2]);

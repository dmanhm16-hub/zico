// node thumb.js <out.jpg>
const Q = require('../render/quick'), { Y } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
Y.starSky(x, 3); Y.water(x, 3, 800, 1150, .4); for (let i = 0; i < 9; i++) Y.brolly(x, 640 + i * 170, 1010 - 50 * Math.cos((i - 4.5) / 4.5 * 1.5), .95, i * 3); Q.glow(x, 1380, 500, 800, .5, '255,220,240');
const A = Q.actors({ K: ['human', '-', { who: 'hiko' }], O: ['human', '-', { who: 'ori' }] })(x, 1, { m: () => 0 });
A.K(1200, 1000, 2.05, { emo: 'happy', look: .7, armR: 1.3, noShadow: 1 }); A.O(1610, 1000, 2.05, { emo: 'tear', look: -.7, armL: 1.3, noShadow: 1 });
Q.shade(x, '20,20,70'); Q.thumbText(x, [['千回めの', 200, 1], ['はじめ', 150], ['まして', 150]], '七夕・泣けるアニメ', { ink: '#2a2560', col: '#5a4aa8' }); Q.saveThumb(c, process.argv[2]);

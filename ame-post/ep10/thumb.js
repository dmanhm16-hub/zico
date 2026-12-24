// node thumb.js <out.jpg>
const Q = require('../render/quick'), { E, Z } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
E.park(x, 3, { mood: 'rain', season: 'rain', amt: 0, swing: 0, shelter: 0 }); Q.rain(x, 3, .7, { a: .5 }); Z.parkSign(x, 1300, 1120, 1.75, 1, { n: 14, emo: 'cry' });
Q.poko(x, { x: 1790, y: 1120, s: 1.35, t: 1, blink: 0, emo: 'surprise', look: -.9, boots: Q.RED });
Q.shade(x, '20,50,46'); Q.thumbText(x, [['だれも', 150], ['いない', 150], ['公園', 230, 1]], '看板からの手紙・泣けるアニメ', { ink: '#1f4a3e', col: '#4f7f5f' }); Q.saveThumb(c, process.argv[2]);

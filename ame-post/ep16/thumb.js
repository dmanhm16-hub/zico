// node thumb.js <out.jpg>
const Q = require('../render/quick'), { Y } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
Y.cape(x, 3, { mood: 'storm', rough: .7, amt: 0 }); Q.rain(x, 3, .8, { a: .6 });
Q.lighthouse(x, { x: 1490, y: 1330, s: 1.42, t: 1, night: 1, lit: 1, beam: 1.2, ang: 3.0, emo: 'tear', look: -.3, m: 0, blink: 0 });
Q.shade(x, '14,20,58'); Q.thumbText(x, [['自分の光を', 170, 1], ['知らない', 150], ['灯台', 220, 1]], '海の日・泣けるアニメ', { ink: '#1a2a5a', col: '#2f7fb8' }); Q.saveThumb(c, process.argv[2]);

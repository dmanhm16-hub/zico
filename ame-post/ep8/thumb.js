// node thumb.js <out.jpg>
const Q = require('../render/quick'), { E, el, fs, hash } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
E.skyEdge(x, 3, { split: .28 }); Q.glow(x, 1420, 600, 700, .35, '255,240,200');
Q.human(x, { who: 'yoru', x: 1560, y: 1160, s: 2.5, t: 1, blink: 0, emo: 'cry', look: -.4 }); Q.human(x, { who: 'yui', x: 1030, y: 1150, s: 1.75, t: 1, blink: 0, emo: 'surprise', m: .5, look: .7, armR: 1.5 });
for (let i = 0; i < 26; i++) { el(x, 1400 + (hash(i) - .5) * 1000, 60 + hash(i * 3) * 560, 4 + 5 * hash(i * 5)); fs(x, '#fff3b8', null); }
Q.shade(x, '70,24,48'); Q.thumbText(x, [['その日、', 130], ['夜が、', 200, 1], ['こなかった。', 150]], '春分の日・泣けるアニメ', { ink: '#2a2a6a', col: '#3f4fa0' }); Q.saveThumb(c, process.argv[2]);

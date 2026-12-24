// node thumb.js <out.jpg>
const Q = require('../render/quick'), { Y } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
Y.summit(x, 3, { mood: 'sunset', fog: .35, sign: 0 }); Q.glow(x, 1300, 330, 900, .8, '255,232,160');
x.save(); x.globalAlpha = .42; Q.human(x, { x: 1660, y: 1240, s: 2.5, t: 1, who: 'yoshio', mask: Q.hikeHat('#7a8a5a', '#4a5434'), emo: 'happy', look: -.6, m: 0, blink: 0, noShadow: 1 }); x.restore();
Q.human(x, { x: 1230, y: 1290, s: 2.6, t: 1, who: 'hana', mask: Q.hikeHat('#e8a0b0', '#8a4a5a'), emo: 'cry', look: .5, lookY: -.3, m: .3, blink: 0, armL: 2.1, armR: 2.1 });
Q.shade(x, '40,20,50'); Q.thumbText(x, [['おくれて', 190, 1], ['きた', 150], ['返事', 230, 1]], '山の日・泣けるアニメ', { ink: '#4a2440', col: '#4f8a4a' }); Q.saveThumb(c, process.argv[2]);

// node thumb.js <out.jpg>
const Q = require('../render/quick'), { Z } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
x.save(); x.translate(-200, -90); x.scale(1.2, 1.2); Z.hilltop(x, 3, { mood: 'clear', amt: 0, wind: .8 }); x.restore(); Q.glow(x, 1500, 200, 1000, .6, '255,250,200');
const p = Z.pole(x, 900, 1300, 1160, 1, { spin: .3, w: 26 }); Z.koi(x, 935, 330, 1.45, 1.3, { ang: -.04, amp: .8, emo: 'happy', patched: 1, m: .9, len: 640 });
const A = Q.actors({ T: ['human', '-', { who: 'tome' }], R: ['human', '-', { who: 'riku' }] })(x, 1, { m: () => 0 });
A.T(1650, 1200, 1.75, { emo: 'cry', look: -.5, lookY: -.7 }); A.R(1290, 1200, 1.5, { emo: 'happy', look: .1, lookY: -.7, armL: 2.4, armR: 2.4 });
Q.shade(x, '18,50,86'); Q.thumbText(x, [['30年、', 190, 1], ['およげな', 150, 1], ['かった。', 150]], 'こどもの日・泣けるアニメ', { ink: '#1f3a5a', col: '#3f7fae' }); Q.saveThumb(c, process.argv[2]);

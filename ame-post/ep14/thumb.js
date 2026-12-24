// node thumb.js <out.jpg>
const Q = require('../render/quick'), { Z } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
x.save(); x.translate(-200, -160); x.scale(1.15, 1.15); Z.track(x, 3, { mood: 'night', amt: .5 }); x.restore(); Z.trainSide(x, 1080, 880, .72, 3, { beam: 1, emo: 'happy', riders: 1, cars: 2 }); Q.rain(x, 3, .6, { a: .5 }); Q.glow(x, 1480, 420, 900, .5, '255,236,170');
const A = Q.actors({ O: ['human', '-', { who: 'railman' }] })(x, 1, { m: () => 0 });
A.O(1510, 1340, 3.0, { emo: 'tear', look: -.4, lookY: -.1, lamp: 1, armL: 1.2, holdL: (g, q, w) => { g.save(); g.translate(q, w - 8); g.rotate(-.35); Q.line(g, [[0, 26], [0, -90]], '#a87448', 9); Q.rr(g, -26, -108, 52, 24, 6); Q.fs(g, '#7a8498', '#3a4256', 4); g.restore(); } });
Q.shade(x, '16,22,60'); Q.thumbText(x, [['お父さんは', 170, 1], ['いつも', 140], ['ねている', 200, 1]], '父の日・泣けるアニメ', { ink: '#1c2a56', col: '#d9a21f' }); Q.saveThumb(c, process.argv[2]);

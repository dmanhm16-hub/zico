// node thumb.js <out.jpg>
const Q = require('../render/quick'), { Z } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
x.save(); x.translate(-380, -420); x.scale(1.4, 1.4); Z.grove(x, 3, { mood: 'clear', lit: .9 }); x.restore(); Q.glow(x, 1400, 300, 900, .5, '255,250,190');
Q.poko(x, { x: 1400, y: 1130, s: 2.7, t: 1, blink: 0, emo: 'cry', look: .1, lookY: -.6, boots: Q.RED, armR: 1.5, holdR: (g, q, w) => { Q.glow(g, q, w - 10, 50, .8, '255,240,170'); Q.el(g, q, w - 8, 14, 20); Q.fs(g, '#c98a45', '#6b4426', 3); g.beginPath(); g.moveTo(q - 18, w - 16); g.quadraticCurveTo(q, w - 44, q + 18, w - 16); g.quadraticCurveTo(q, w - 10, q - 18, w - 16); Q.fs(g, '#7d5636', '#4c3322', 3); } });
Q.shade(x, '20,56,34'); Q.thumbText(x, [['わすれて', 170, 1], ['くれて、', 170, 1], ['ありがとう。', 130]], 'みどりの日・泣けるアニメ', { ink: '#1f4a2a', col: '#4f8f4a' }); Q.saveThumb(c, process.argv[2]);

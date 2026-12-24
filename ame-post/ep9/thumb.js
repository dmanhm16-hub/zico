// node thumb.js <out.jpg>
const Q = require('../render/quick'), { Z } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
x.save(); x.translate(760, -330); x.scale(1.4, 1.4); x.translate(-300, 0); Z.dagashiOut(x, 3, { mood: 'sunset', shutter: 0 }); x.restore();
Q.human(x, { who: 'masaru', x: 1180, y: 1130, s: 2.05, t: 1, blink: 0, emo: 'cry', look: .8, armR: 1.35, holdR: (g, q, w) => { Q.glow(g, q, w - 14, 60, .9, '255,220,130'); Q.el(g, q, w - 14, 26); Q.fs(g, '#f0c44e', '#94681c', 4); Q.el(g, q, w - 14, 7); Q.fs(g, '#7a5330', '#94681c', 2); } }); Q.human(x, { who: 'ume', x: 1670, y: 1130, s: 1.95, t: 1, blink: 0, emo: 'tear', look: -.8, m: .3 });
Q.shade(x, '70,24,24'); Q.thumbText(x, [['六十年ごしの、', 100], ['五円', 260, 1], ['かえしにきた。', 110]], '昭和の日・泣けるアニメ', { ink: '#5a2a1a', col: '#b0433c' }); Q.saveThumb(c, process.argv[2]);

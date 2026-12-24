// node thumb.js <out.jpg>
const Q = require('../render/quick'), { Y } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
Y.puddle(x, 3, g => { Q.glow(g, 330, 0, 700, .7, '255,226,130'); Y.kasaTop(g, 340, -90, 520, '#ffd24a', '#c08a1e', .2); Q.human(g, { x: 130, y: 640, s: 2.6, t: 1, who: 'papaM', emo: 'tear', look: .4, m: .3, blink: 0, noShadow: 1 }); Q.human(g, { x: 590, y: 660, s: 2.3, t: 1, who: 'mio', emo: 'cry', look: -.4, m: .4, blink: 0, noShadow: 1 }); }, { ring: .5 });
Q.shade(x, '14,18,56'); Q.thumbText(x, [['やさしい', 180, 1], ['うその', 150], ['お月見', 210, 1]], '十五夜・泣けるアニメ', { ink: '#1a1f50', col: '#4f5f9f' }); Q.saveThumb(c, process.argv[2]);

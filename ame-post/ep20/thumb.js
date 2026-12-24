// node thumb.js <out.jpg>
const Q = require('../render/quick'), { D, tint } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
D.tatami(x, 2, { day: 0, night: 0, amt: 0 }); tint(x, '#ff9a55', .3); Q.glow(x, 1330, 560, 900, .8, '255,226,150');
Q.human(x, { x: 1560, y: 1240, s: 2.7, t: 1, who: 'shizue', emo: 'cry', look: -.4, m: .35, blink: 0, noShadow: 1, armL: 1 });
Q.nafuda(x, { x: 1090, y: 1060, s: 1.75, t: 1, emo: 'happy', look: .4, m: .5, blink: 0, str: 'しずえ', gold: 1, armL: 1.8, armR: 1.8 });
Q.shade(x, '70,30,34'); Q.thumbText(x, [['おばあちゃんの', 116], ['名前、', 210, 1], ['しってる？', 158, 1]], '敬老の日・泣けるアニメ', { ink: '#4a2230', col: '#a8622a' }); Q.saveThumb(c, process.argv[2]);

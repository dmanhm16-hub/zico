// node thumb.js <out.jpg>
const Q = require('../render/quick'), { glow, B } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
x.save(); x.translate(-60, -60); x.scale(1.08, 1.08); Q.J.eki(x, 2, { mood: 'dawn', shine: 1, sign: 0, amt: 0, name: 0, bread: 0 }); x.restore(); glow(x, 1330, 640, 760, .4, '255,232,170');
Q.kneel(x, { x: 1210, y: 1030, s: 2.1, t: .3, who: 'soraM', mask: Q.sankaku, emo: 'happy', look: -.2, lookY: 0, m: 0, dir: 1 }); Q.human(x, { x: 1735, y: 1090, s: 1.55, t: 1, who: 'sora', emo: 'tear', look: -.7, m: 0, blink: 0, noShadow: 1 });
Q.shade(x, '20,40,56'); Q.thumbText(x, [['お母さんの', 140], ['ひみつの仕事', 140, 1]], '勤労感謝の日・泣けるアニメ', { ink: '#123c44', col: '#1f8a8a' }); Q.saveThumb(c, process.argv[2]);

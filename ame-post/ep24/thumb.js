// node thumb.js <out.jpg>
process.env.THUMB = '1'; const Q = require('../render/quick'), { glow } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d'), S = require('./shots');
S.STAGE(x, 2, { heads: 0, sign: 0 }); glow(x, 1250, 560, 760, .55, '255,226,150');
Q.piano(x, { x: 1130, y: 1130, s: 1.9, t: 1, emo: 'tear', look: .3, blink: 0, noShadow: 1 }); Q.human(x, { x: 1700, y: 1180, s: 1.9, t: 1, who: 'rin', emo: 'sad', noShadow: 1, look: -.6, m: 0, armL: 1.3, armR: -.9 }); S.NOTES(x, 2, 1450, 700, 9, 1, 700); S.LAB(x, 1470, 230, 2.5, 1);
Q.shade(x, '46,14,34'); Q.thumbText(x, [['ひとつだけ', 130], ['音が', 176, 1], ['でない', 200, 1]], '音楽会・泣けるアニメ', { ink: '#4a1a34', col: '#b83a56' }); Q.saveThumb(c, process.argv[2]);

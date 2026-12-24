// node thumb.js <out.jpg>
const Q = require('../render/quick'), { B, glow, hash } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
B.sky(x, 2, 'sunset', { cl: 1 }); x.fillStyle = '#7a4a5a'; x.fillRect(0, 760, 1920, 400); for (let i = 0; i < 13; i++) Q.higan(x, { x: i * 160 + 40 * hash(i), y: 880 + 20 * hash(i * 3), s: .8, t: i, face: 0, stem: 170 }); x.fillStyle = Q.lin(x, 820, 1080, ['#6a5a42', '#3a2a2a']); x.fillRect(0, 850, 1920, 300); glow(x, 1360, 700, 800, .7, '255,220,140');
Q.higan(x, { x: 1230, y: 1050, s: 2.25, t: 1, emo: 'cry', look: .4, m: .4, blink: 0, noShadow: 1, stem: 210, headRot: .1 }); Q.happa(x, { x: 1660, y: 1060, s: 2.3, t: 1, emo: 'cry', look: -.4, lookY: -.4, m: .4, blink: 0, noShadow: 1, grow: .45 });
Q.shade(x, '60,20,40'); Q.thumbText(x, [['一生、', 190, 1], ['あえない', 176, 1], ['ふたり', 160]], '秋分の日・泣けるアニメ', { ink: '#4a1a28', col: '#a83a34' }); Q.saveThumb(c, process.argv[2]);

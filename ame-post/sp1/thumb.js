// node thumb.js <out.jpg>
const Q = require('../render/quick'), c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
Q.cam(x, 1000, 620, 1.25, () => Q.E.valley(x, 3, { mood: 'clear', br: 1, amt: 0 })); Q.glow(x, 1400, 560, 820, .55, '255,240,200');
Q.human(x, { who: 'tasuke', x: 1180, y: 1090, s: 1.95, t: 1, blink: 0, emo: 'happy', look: .7, m: .5, armR: 1.9 }); Q.human(x, { who: 'chiyo', x: 1690, y: 1090, s: 1.95, t: 1, blink: 0, emo: 'happy', look: -.7 }); Q.frog(x, { kid: true, hat: true, x: 1435, y: 1110, s: 1.25, t: 1, blink: 0, emo: 'surprise', m: .4 });
Q.fall(x, 3, 26, { w: 17, h: 10 }); Q.shade(x, '16,64,52'); Q.thumbText(x, [['世界一みじかい', 116], ['手紙。', 200, 1], ['五文字だけ。', 130]], '建国記念の日アニメ', { ink: '#124a3a', col: '#2f8a62' }); Q.saveThumb(c, process.argv[2]);

// node thumb.js <out.jpg>
const Q = require('../render/quick'), { B, D, E, el, fs } = Q, c = Q.createCanvas(Q.W, Q.H), x = c.getContext('2d');
B.hill(x, 3, 1300, { mood: 'clear', amt: 0 }); E.rainbow(x, 1400, 1100, 1000, 1, .7, 34); Q.glow(x, 1420, 600, 800, .5, '255,240,200');
const CR = (g, l) => { g.save(); g.translate(l * 4, 0); E.crown(g, -84, 1, .1); g.restore(); };
Q.human(x, { who: 'kei', x: 1090, y: 1110, s: 1.6, t: 1, blink: 0, emo: 'happy', look: .7 }); Q.human(x, { who: 'yuta', x: 1790, y: 1110, s: 1.6, t: 1, blink: 0, emo: 'happy', look: -.7 }); Q.human(x, { who: 'sota', x: 1440, y: 1120, s: 2.2, t: 1, blink: 0, emo: 'tear', m: .3, mask: CR });
Q.fall(x, 3, 40, { cols: ['#ff9a9a', '#ffd76a', '#9ad8a8', '#9ac4f0', '#d8a8e8'], w: 17, h: 10 }); Q.shade(x, '90,44,16'); Q.thumbText(x, [['誕生日なのに、', 122], ['だれも', 170, 1], ['知らない。', 170]], '2月23日生まれの、きみへ', { ink: '#6a3416', col: '#d98a2f' }); Q.saveThumb(c, process.argv[2]);

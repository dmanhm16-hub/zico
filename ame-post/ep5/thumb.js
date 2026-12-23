// node thumb.js <out.jpg> : 1280x720 thumbnail of episode 5
const K = require('../render/kit'), c = K.createCanvas(K.W, K.H), x = c.getContext('2d');
K.cam(x, 1010, 520, 1.1, () => K.D.front(x, 3, { lit: 1, open: 1, plate: 'ユウタ', night: 1, amt: 0 })); K.tint(x, '#121c48', .25); K.glow(x, 1250, 560, 700, .6, '255,220,140');
K.oni(x, { t: 1, blink: 0, noShadow: true, emo: 'cry', x: 1440, y: 1180, s: 2.7, look: -.2, armL: .9, armR: .9 });
for (let i = 0; i < 26; i++) { const X = 860 + K.hash(i) * 1040, Y = 60 + K.hash(i * 3) * 820; K.el(x, X, Y, 17, 15, i); K.fs(x, '#ecd29a', '#a8813f', 4); }
K.rain(x, 2, .5, { a: .5 }); K.shade(x, '16,20,60'); K.thumbText(x, [['鬼の子は、', 140], ['どこへ', 170, 1], ['行けばいい？', 128]], '泣ける節分アニメ', { ink: '#2a1a4a', col: '#d0632f' }); K.saveThumb(c, process.argv[2]);

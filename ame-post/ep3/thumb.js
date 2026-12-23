// node thumb.js <out.jpg> : 1280x720 thumbnail of episode 3
const K = require('../render/kit'), c = K.createCanvas(K.W, K.H), x = c.getContext('2d');
K.cam(x, 760, 520, 1.12, () => K.D.pass(x, 3, { sun: 1, amt: 0, house: 0 })); K.glow(x, 1450, 560, 900, .55, '255,225,150');
const o = { t: 1, blink: 0, noShadow: true, emo: 'cry' }; K.human(x, { ...o, who: 'kiyo', x: 1260, y: 1230, s: 2.45, look: .8, armR: 1.5 }); K.human(x, { ...o, who: 'tomeC', x: 1680, y: 1230, s: 2.45, look: -.8, armL: 1.5 });
K.shade(x, '40,16,40'); K.thumbText(x, [['50年間', 160, 1], ['「今年こそ、', 142], ['会いましょう」', 142]], '泣けるお正月アニメ', { ink: '#5a1f3a' }); K.saveThumb(c, process.argv[2]);

// node thumb.js <out.jpg> : 1280x720 thumbnail of episode 6
const K = require('../render/kit'), c = K.createCanvas(K.W, K.H), x = c.getContext('2d');
K.cam(x, 760, 500, 1.15, () => K.D.plaza(x, 3, { hour: 3, amt: 0 })); K.glow(x, 1420, 620, 900, .5, '255,200,180');
const o = { t: 1, blink: 0, noShadow: true }; K.human(x, { ...o, who: 'shigeru', emo: 'cry', x: 1230, y: 1240, s: 2.35, look: .8 }); K.human(x, { ...o, who: 'setsu', emo: 'happy', x: 1690, y: 1240, s: 2.25, look: -.8, armL: 1.7, holdL: (g, a, b) => K.umbrella(g, a, b, { rot: -.16, s: 1.25, col: '#d9534a', dark: '#8f2f2c' }) });
K.rain(x, 2, .5, { a: .45 }); K.shade(x, '50,16,40'); K.thumbText(x, [['50年、', 160, 1], ['言えなかった', 128], ['「好きだ」', 160]], '泣けるバレンタインアニメ', { ink: '#5a1f3a', col: '#8a4a3a', rs: 52 }); K.saveThumb(c, process.argv[2]);

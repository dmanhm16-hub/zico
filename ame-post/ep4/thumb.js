// node thumb.js <out.jpg> : 1280x720 thumbnail of episode 4
const K = require('../render/kit'), c = K.createCanvas(K.W, K.H), x = c.getContext('2d');
K.cam(x, 960, 480, 1.1, () => K.D.tatami(x, 3, { night: 0, amt: 0, day: 1, alcove: 0 })); K.tint(x, '#ffb27a', .18); K.glow(x, 1480, 480, 900, .7, '255,225,170');
K.human(x, { t: 1, blink: 0, noShadow: true, emo: 'cry', who: 'nanaF', x: 1420, y: 1240, s: 2.75, look: -.5, armL: 1.3, holdL: (g, a, b) => K.envelope(g, a - 26, b - 6, { s: .8, rot: -.12, g: .8, col: '#ffc4cf', edge: '#d08a98', seal: '#d9485a' }) });
K.shade(x, '60,16,40'); K.thumbText(x, [['15年後に', 160, 1], ['届いた、', 150], ['母の手紙', 160]], '泣ける成人の日アニメ', { ink: '#5a1f3a', col: '#b8456a' }); K.saveThumb(c, process.argv[2]);

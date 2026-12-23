// node thumb.js <out.jpg> : 1280x720 thumbnail of episode 7
const K = require('../render/kit'), c = K.createCanvas(K.W, K.H), x = c.getContext('2d');
K.cam(x, 960, 560, 1.12, () => K.D.river(x, 3, 700, { amt: 0 })); K.glow(x, 1420, 520, 900, .5, '255,226,190');
K.D.leafBoat(x, 1420, 960, 1.75, -.05, g => { K.doll(g, { who: 'hime', x: 0, y: 10, s: 2.1, t: 1, blink: 0, emo: 'determined', look: -.5, noShadow: true }); });
for (let i = 0; i < 24; i++) { x.save(); x.translate(760 + K.hash(i) * 1160, K.hash(i * 3) * 900); x.rotate(i); K.el(x, 0, 0, 20, 12); K.fs(x, i % 3 ? '#ffb9cc' : '#ffd9e2', null); x.restore(); }
K.shade(x, '70,16,50'); K.thumbText(x, [['65年ぶりに、', 128], ['会いに', 170, 1], ['行きます。', 150]], '泣けるひな祭りアニメ', { ink: '#6a1f4a', col: '#d9587a' }); K.saveThumb(c, process.argv[2]);

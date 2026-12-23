// node thumb.js <out.jpg> : 1280x720 thumbnail
const L = require('./lib'), C = require('./chars'), B = require('./sets'), { W, H } = L, c = L.createCanvas(W, H), x = c.getContext('2d');
L.cam(x, 700, 640, 1.35, () => B.bridge(x, 3, { mood: 'dusk', amt: 1 })); L.tint(x, '#1a2358', .28); L.glow(x, 1380, 520, 900, .75, '255,215,140');
C.poko(x, { x: 1170, y: 1120, s: 2.35, t: 1, look: .7, emo: 'tear', wet: .8, noShadow: true, blink: 0, armR: 2.05, holdR: (g, a, b) => C.leaf(g, a, b, { rot: .4, s: 1.05, h: 250, glowA: .3 }) });
C.human(x, { who: 'haru', x: 1640, y: 1150, s: 2.35, t: 1, look: -.7, emo: 'cry', blink: 0, noShadow: true, armL: 1.5, holdL: (g, a, b) => C.envelope(g, a + 4, b, { s: .75, rot: -.12, g: 1, col: '#cfeaff', edge: '#7fb2d6', gc: '255,235,170' }) });
L.rain(x, 5, 1.1, { a: .5 }); const v = x.createLinearGradient(0, 0, 1000, 0); v.addColorStop(0, 'rgba(14,20,62,.85)'); v.addColorStop(1, 'rgba(14,20,62,0)'); x.fillStyle = v; x.fillRect(0, 0, 1000, H);
const T = (s, y, z, f, st = '#1b2660') => { L.text(x, s, 60, y, z, 'ZenB', f, { align: 'left', stroke: '#fff', sw: 44 }); L.text(x, s, 60, y, z, 'ZenB', f, { align: 'left', stroke: st, sw: 28 }); };
T('言えなかった', 250, 152, '#fffdf2'); T('「ありがとう」', 450, 158, '#ffe14d', '#b3322f'); T('届けます。', 645, 152, '#fffdf2');
x.fillStyle = '#c9423c'; L.rr(x, 60, 830, 760, 130, 26); x.fill(); L.text(x, '泣けるオリジナルアニメ', 440, 897, 62, 'ZenB', '#fff');
const o = L.createCanvas(1280, 720); o.getContext('2d').drawImage(c, 0, 0, 1280, 720); require('fs').writeFileSync(process.argv[2], o.toBuffer('image/jpeg', 92));

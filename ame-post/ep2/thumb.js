// node thumb.js <out.jpg> : 1280x720 thumbnail of episode 2
const R = '../render/', L = require(R + 'lib'), C = require(R + 'chars'), B = require(R + 'sets'), { W, H } = L, c = L.createCanvas(W, H), x = c.getContext('2d');
L.cam(x, 1180, 470, 1.05, () => { B.firHill(x, 3, { lit: 0, amt: 0, tree: false }); B.fir(x, 1700, 860, 1.35, 3, 1, { star: 1 }); }); L.glow(x, 1420, 620, 1000, .6, '255,215,140');
C.santa(x, { x: 1500, y: 1330, s: 2.35, t: 1, look: -.5, emo: 'cry', blink: 0, noShadow: true, armL: -.5, armR: -.5 });
C.envelope(x, 1490, 1010, { s: 1.75, rot: -.07, g: 1, col: '#fffdf4', edge: '#d2b98a', seal: '#d9534a', gc: '255,232,160' }); for (const q of [-1, 1]) { L.el(x, 1490 + q * 122, 1030 - q * 8, 45, 54, q * .3); L.fs(x, '#5b8a5e', '#335238', 7); }
C.poko(x, { x: 1010, y: 1180, s: 1.72, t: 1, look: .8, emo: 'tear', blink: 0, noShadow: true, scarf: ['#d9534a', '#8a2c28'], armR: .9 });
L.snow(x, 5, 1.2, { size: 1.5 }); const v = x.createLinearGradient(0, 0, 1000, 0); v.addColorStop(0, 'rgba(14,20,62,.85)'); v.addColorStop(1, 'rgba(14,20,62,0)'); x.fillStyle = v; x.fillRect(0, 0, 1000, H);
const T = (s, y, z, f, st = '#1b2660') => { L.text(x, s, 60, y, z, 'ZenB', f, { align: 'left', stroke: '#fff', sw: 44 }); L.text(x, s, 60, y, z, 'ZenB', f, { align: 'left', stroke: st, sw: 28 }); };
T('サンタさんに', 200, 146, '#fffdf2'); T('「ありがとう」', 400, 158, '#ffe14d', '#b3322f'); T('言えた？', 595, 152, '#fffdf2');
x.fillStyle = '#c9423c'; L.rr(x, 60, 850, 680, 130, 26); x.fill(); L.text(x, '泣けるクリスマスアニメ', 400, 917, 56, 'ZenB', '#fff');
const o = L.createCanvas(1280, 720); o.getContext('2d').drawImage(c, 0, 0, 1280, 720); require('fs').writeFileSync(process.argv[2], o.toBuffer('image/jpeg', 92));

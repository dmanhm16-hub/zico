// node brand.js <outdir> [channel name] [tagline] : avatar 800x800 + banner 2560x1440 (plus previews in $PREVIEW)
const fsy = require('fs'), path = require('path'), L = require('./lib'), C = require('./chars'), B = require('./sets'); const { W, H, lin, el, fs, glow, hash, line, text, splashes, rain, TAU } = L;
const out = process.argv[2], NAME = process.argv[3] || 'あまやどり劇場', TAG = process.argv[4] || '雨やどりのあいだに、ひとつ、物語を。';
const save = (c, f) => fsy.writeFileSync(f, c.toBuffer(f.endsWith('png') ? 'image/png' : 'image/jpeg', 93));
// ---------- avatar ----------
const a = L.createCanvas(1600, 1600), g = a.getContext('2d');
g.fillStyle = lin(g, 0, 1600, ['#27418c', '#4a74b8', '#8fb4d6']); g.fillRect(0, 0, 1600, 1600); glow(g, 800, 900, 1000, .85, '255,222,150');
for (let i = 0; i < 26; i++) { const x = hash(i * 3) * 1600, y = hash(i * 7) * 1500, s = 1 + hash(i); g.fillStyle = 'rgba(225,240,255,.75)'; g.beginPath(); g.moveTo(x, y - 34 * s); g.bezierCurveTo(x + 18 * s, y, x + 13 * s, y + 18 * s, x, y + 18 * s); g.bezierCurveTo(x - 13 * s, y + 18 * s, x - 18 * s, y, x, y - 34 * s); g.fill(); }
C.poko(g, { x: 790, y: 2090, s: 5.15, t: 1, blink: 0, look: 0, emo: 'normal', m: .5, noShadow: true, armR: 2.2, under: (q, hl, hr) => C.leaf(q, hr[0] - 8, hr[1], { rot: -.31, s: 1.02, h: 158 }) });
const av = L.createCanvas(800, 800); av.getContext('2d').drawImage(a, 0, 0, 800, 800); save(av, path.join(out, 'avatar_800x800.png'));
// ---------- banner (drawn in 1920x1080 units, exported at 2560x1440) ----------
// every device shows x 380..1540, y 381..698; desktop shows the full width of that strip
const b = L.createCanvas(2560, 1440), x = b.getContext('2d'); x.scale(4 / 3, 4 / 3);
const bg = L.createCanvas(W, H), bx = bg.getContext('2d'); B.sky(bx, 6, 'dusk'); bx.save(); bx.translate(0, -165); B.village(bx, 6, { mood: 'dusk', lit: 1, amt: 0, px: 240 }); bx.restore();
x.save(); x.filter = 'blur(3px)'; x.drawImage(bg, -8, -8, W + 16, H + 16); x.restore(); rain(x, 5, 1.15, { a: .6 });
glow(x, 960, 560, 900, .75, '255,205,130');
// foreground meadow
x.beginPath(); x.moveTo(-10, H + 10); x.lineTo(-10, 668); x.quadraticCurveTo(960, 628, W + 10, 668); x.lineTo(W + 10, H + 10); fs(x, lin(x, 640, H, ['#4f8f62', '#2c5f4a', '#1c3f3c']), null);
for (let i = 0; i < 7; i++) { el(x, 160 + i * 270 + hash(i) * 80, 800 + hash(i * 3) * 210, 130 + 60 * hash(i * 5), 20); fs(x, 'rgba(170,205,225,.4)', null); }
for (let i = 0; i < 120; i++) { const X = hash(i * 1.7) * W, Y = 690 + hash(i * 2.3) * 380, s = .6 + (Y - 690) / 380; for (let k = -2; k < 3; k++) line(x, [[X + k * 5 * s, Y], [X + k * 12 * s, Y - 26 * s]], i % 3 ? '#3f7f58' : '#6fae6a', 4 * s); }
for (let i = 0; i < 16; i++) { const X = i < 8 ? 40 + i * 115 : 1010 + (i - 8) * 125, Y = 860 + hash(i * 9) * 170; for (let k = 0; k < 7; k++) { el(x, X + (hash(i + k) - .5) * 130, Y + 16 + (hash(i * 3 + k) - .5) * 60, 34, 19, hash(k) * 3); fs(x, k % 2 ? '#39744f' : '#4d8d5f', null); } for (let k = 0; k < 16; k++) { el(x, X + (hash(i * 5 + k) - .5) * 92, Y - 14 + (hash(i * 7 + k * 3) - .5) * 64, 14); fs(x, [['#7f9fe0', '#94b2ea'], ['#a48fe0', '#b9a7ea'], ['#d99ad0', '#e6b3df']][i % 3][k % 2], null); } }
splashes(x, 4, 40, 0, 700, W, 360, .6);
// giant leaf = the theatre roof
glow(x, 960, 300, 760, .35, '200,255,170'); x.save(); x.translate(960, 338); x.scale(4.35, 2.55); const lf = () => { x.beginPath(); x.moveTo(-168, 34); x.bezierCurveTo(-190, -40, -110, -112, 0, -96); x.bezierCurveTo(115, -112, 190, -40, 168, 34); for (const [cx, cy, X, Y] of [[132, 10, 102, 27], [66, 4, 34, 19], [0, -6, -34, 19], [-66, 4, -102, 27], [-134, 10, -168, 34]]) x.quadraticCurveTo(cx, cy, X, Y); x.closePath(); }; lf(); fs(x, lin(x, -110, 40, ['#9ad06a', '#6fae4e', '#4f8d42']), '#3f7035', 2.4); x.save(); x.clip(); for (const q of [-160, -118, -76, -34, 34, 76, 118, 160]) { x.beginPath(); x.moveTo(0, -98); x.quadraticCurveTo(q * .8, -72, q, 34); fs(x, null, 'rgba(226,247,182,.6)', 1.5); } x.fillStyle = 'rgba(215,245,165,.3)'; el(x, -70, -62, 76, 20, -.25); x.fill(); x.restore(); x.restore();
for (let i = 0; i < 12; i++) { const X = 230 + i * 133, k = hash(i * 7); el(x, X, 446 + k * 26 + (i % 2) * 8, 4, 9); fs(x, 'rgba(225,242,255,.9)', null); }
// cast
const G = 684; C.human(x, { who: 'haru', x: 280, y: G, s: .74, t: 1, look: .6, emo: 'happy', armR: 2.3, blink: 0 }); C.poko(x, { x: 478, y: G + 4, s: .8, t: 1, look: .5, emo: 'happy', m: .5, blink: 0, armR: 1.2, holdR: (q, u, v) => C.envelope(q, u + 6, v - 6, { s: .55, rot: -.12, g: .8, gc: '255,225,150' }) });
C.frog(x, { x: 1452, y: G + 4, s: .7, t: 1, look: -.4, blink: 0, armL: 1.9 }); C.cat(x, { x: 1610, y: G + 2, s: .8, t: 1, look: -.6, blink: 0 });
// title
const big = 108, step = 104, n = [...NAME]; n.forEach((c, i) => { const X = 962 + (i - (n.length - 1) / 2) * step; text(x, c, X, 532 + (i % 2 ? 4 : -4), big, 'Kiwi', '#fffaf0', { stroke: '#fff', sw: 0 }); });
n.forEach((c, i) => text(x, c, 962 + (i - (n.length - 1) / 2) * step, 532 + (i % 2 ? 4 : -4), big, 'Kiwi', '#fff8e2', { stroke: '#24356f', sw: 24 })); text(x, TAG, 962, 624, 36, 'Zen', '#ffe9ae', { stroke: '#24356f', sw: 11 });
save(b, path.join(out, 'banner_2560x1440.jpg'));
// ---------- previews ----------
if (process.env.PREVIEW) { const p = L.createCanvas(1600, 1330), q = p.getContext('2d'); q.fillStyle = '#fff'; q.fillRect(0, 0, 1600, 1330); q.drawImage(b, 0, 508, 2560, 423, 20, 20, 1560, 258); q.drawImage(b, 507, 508, 1546, 423, 20, 300, 760, 208); let X = 820; for (const s of [200, 98, 48, 32]) { q.save(); el(q, X + s / 2, 400, s / 2); q.clip(); q.drawImage(av, X, 400 - s / 2, s, s); q.restore(); X += s + 40; } q.drawImage(b, 20, 530, 1040, 585); q.drawImage(av, 1080, 530, 500, 500); save(p, process.env.PREVIEW); }

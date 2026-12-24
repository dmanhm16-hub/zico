// node thumb.js <en|vi> <file.png>
const fs = require('fs'), L = require('./lib'); require('./scenes2'); const C = require('./scenes1'); const [, , lang, file] = process.argv; const vi = lang === 'vi';
const cv = L.createCanvas(1920, 1080); const { rays, fire, at, man, bird, text, house, P, INK } = L; L.begin(cv.getContext('2d'), 1.31);
rays(700, 520, '#8a1020', '#a81a2a', 0); for (let i = 0; i < 10; i++) at(60 + i * 210, 1130, 0, 4.2 + (i % 3) * .7, () => fire());
man({ hat: 'veil', robe: '#a82c3c', belt: '#ffce3a', x: 520, y: 1430, s: 3, mood: 'mad', mouth: 'grin', browW: 12, blink: false, lookX: .7, rh: [96, -66], rp: P.torch, lh: [-60, 40] });
C.steve({ x: 1500, y: 1210, s: 1.9, flip: true, mood: 'shock', mouth: 'scream', bandage: true, blink: false, sweat: true, lh: [-112, -50], rh: [112, -50] });
[[1060, 610, 1.3, 0], [180, 250, 1.5, 0], [1800, 600, 1.2, 1], [560, 160, 1.1, 0]].forEach(([x, y, s, f], i) => bird(x, y, s, { fire: true, flip: !!f, seed: i * 2 }));
text(vi ? 'TRẢ THÙ' : 'REVENGE', 1330, vi ? 215 : 170, { size: vi ? 250 : 300, fill: '#ffd23f', stroke: INK, sw: 50, rot: -.03, max: 1080 });
text(vi ? 'KHÉT LẸT NHẤT LỊCH SỬ' : 'EXTREME STORIES FROM HISTORY', 1330, vi ? 415 : 350, { size: 105, fill: '#fff', stroke: INK, sw: 28, rot: -.03, max: 1040 });
fs.writeFileSync(file, cv.toBuffer('image/png'));

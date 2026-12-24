// node thumb.js <en> <file.png>
const E = '../revenge-video/', fs = require('fs'), L = require(E + 'lib'), X = require(E + 'props'), C = require(E + 'scenes1'); const file = process.argv[3];
const cv = L.createCanvas(1920, 1080), { rays, at, man, text, INK, oval, curve, line, rect, duck, poly } = L; L.begin(cv.getContext('2d'), 1.31); const g = L.G.ctx;
rays(960, 620, '#4a2f8f', '#5c3da8', 0);
at(330, 1130, 0, 2.05, () => { for (const d of [-1, 1]) at(d * 20, -190, d * .35, 1, () => curve([[0, 0], [d * 90, -110], [d * 250, -130], [d * 230, -20], [d * 260, 60], [d * 140, 50], [d * 90, 110], [0, 60]], { close: true, fill: '#5e5470', lw: 8 })); man({ x: 0, y: 0, s: 1, skin: '#8b7fa6', mood: 'mad', eyeFill: '#ff3b3b', blink: false, browW: 11, onHead: () => { for (const d of [-1, 1]) curve([[d * 18, -56], [d * 34, -100], [d * 66, -112]], { lw: 8 }); } }); });
man({ x: 1620, y: 1210, s: 2.3, flip: true, tunic: '#ff6b9f', mood: 'mad', mouth: 'grin', blink: false, browW: 11, onHead: () => { for (const [x, y] of [[-66, -20], [-74, 16], [-50, -52], [64, -22], [74, 14], [50, -54]]) oval(x, y, 27, 26, { fill: '#ff5d2e', lw: 6 }); oval(4, 8, 18, 17, { fill: '#e0443e', lw: 6 }); } });
C.steve({ x: 980, y: 1280, s: 2.6, mood: 'shock', mouth: 'scream', blink: false, sweat: true, lh: [-86, -78], rh: [86, -78] });
at(1290, 1075, 0, 1.7, () => { duck(0, 0, 1, { flip: true }); oval(-52, -117, 12, 13, { fill: '#ff2a2a', lw: 4 }); });
text('EVERY URBAN LEGEND', 960, 130, { size: 250, fill: '#fff', stroke: INK, sw: 48, rot: -.015, max: 1800 }); text('IN 8 MINUTES', 960, 345, { size: 215, fill: '#ffd23f', stroke: INK, sw: 46, rot: .01 });
fs.writeFileSync(file, cv.toBuffer('image/png'));

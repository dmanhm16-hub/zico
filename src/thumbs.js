// node src/thumbs.js <outDir>  ->  three 1280x720 YouTube thumbnails (bottom-right is kept clear for the duration badge)
const fs = require('fs'), path = require('path'), { createCanvas, GlobalFonts } = require('@napi-rs/canvas');
GlobalFonts.registerFromPath(path.join(__dirname, '../assets/fonts/LuckiestGuy.ttf'), 'Luckiest Guy');
const I = require('./ink'), C = require('./cast'), K = require('./scenes').kit, { ink, at, text, sticker, glow, fillRect, grad, L, P, R, O, Q, poly, BLACK } = I, { room, decoTree, puff, lines, star, GY } = K;
const big = (s, x, y, size, fill, rot = 0) => at(x, y, () => { text(s, 0, 12, size, { fill: BLACK, stroke: BLACK, lw: size * .3 }); text(s, 0, 0, size, { fill, stroke: BLACK, lw: size * .2 }); }, { rot });
const rays = (x, y, c1, c2) => { fillRect(c1); const c = I.g(); c.save(); c.translate(x, y); c.fillStyle = c2; for (let i = 0; i < 14; i++) { c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, 2600, i * Math.PI / 7, i * Math.PI / 7 + Math.PI / 14); c.fill(); } c.restore(); };
const thumbs = {
  'thumbnail-1-santa': () => { // canvas space 1920x1080
    rays(1330, 420, '#8fd14f', '#a5e063');
    at(1330, 560, () => { K.brick(-430, -330, 860, 900); ink(R(-480, -400, 960, 90), { fill: '#7a4b22', lw: 14 }); ink([[-330, 560], [-330, 60], ...Q([-330, 10], [0, -170], [330, 10], 12), [330, 60], [330, 560]], { fill: '#1e1720', lw: 14, closed: true }); const c = I.g(); c.save(); c.beginPath(); c.moveTo(-900, 60); c.lineTo(-325, 60); c.quadraticCurveTo(0, -165, 325, 60); c.lineTo(900, 60); c.lineTo(900, 900); c.lineTo(-900, 900); c.closePath(); c.clip(); at(0, 60, () => K.santaLegs(0, 0, { fL: [-150, 215], fR: [150, 215], sock: true }), { sx: 1.45 }); c.restore(); });
    for (const [x, y, r, i] of [[900, 860, 120, 1], [830, 1010, 160, 2], [1040, 1050, 150, 3], [1290, 1090, 130, 4]]) puff(x, y, r, i % 2 ? '#a7c957' : '#7cb518', i, 12);
    C.person({ who: 'bob', x: 470, y: 1560, s: 2.55, skin: '#c5e86c', eyes: 'wide', noBlink: true, look: [.9, .1], brow: -.9, mouth: 'scream', aL: [-84, -54], aR: [84, -54], hatSw: -1.6 });
    big('SANTA,', 1130, 140, 220, '#fff', -.03); big('NO!', 1660, 150, 250, '#ff4d4d', .05);
  },
  'thumbnail-2-cat': () => {
    rays(1200, 500, '#2f7fe0', '#4a97f0');
    at(1500, 800, () => decoTree(0, 0, 2.3, { t: 1, rot: -Math.PI / 2, star: false }));
    C.cat({ x: 1200, y: 830, s: 2.05, eyes: 'half', noBlink: true, look: [0, 0], onHead: () => at(0, -100, () => star(0, 0, 54), { rot: .15 }) });
    C.headOnly({ who: 'bob', x: 370, y: 850, s: 2.0, ht: -.22, eyes: 'wide', look: [.9, -.8], mouth: 'scream', hatSw: 1.5 });
    big('BAD', 330, 150, 250, '#fff', -.05); big('KITTY', 420, 385, 250, '#ffd23f', -.03);
  },
  'thumbnail-3-zap': () => {
    rays(620, 560, '#101028', '#1c1c48'); lines(620, 560, 430, 1500, 18, '#ffe94d', 30);
    C.person({ who: 'bob', x: 620, y: 1500, s: 2.45, skin: '#5a5560', hat: false, eyes: 'wide', noBlink: true, look: [0, 0], mouth: 'scream', aL: [-150, -46], aR: [150, -46], onHead: () => { for (const d of [-60, -30, 0, 30, 60]) ink(L(d * .9, -78, d * 1.9, -128 - (60 - Math.abs(d)) * .4), { lw: 9, amp: 4 }); }, over: ({ sx, sy }) => { for (let i = 0; i < 9; i++) { const y = sy + 24 + (i / 3 | 0) * 40, x = (i % 3 - 1) * 44; if (!I.isOut()) glow(x, y, 48, ['#ff4d4d', '#ffd23f', '#4dd964', '#4db8ff', '#ff7ad9'][i % 5], .45); ink(O(x, y, 15, 19), { fill: ['#ff4d4d', '#ffd23f', '#4dd964', '#4db8ff', '#ff7ad9'][i % 5], lw: 6 }); } } });
    C.person({ who: 'steve', x: 1540, y: 1590, s: 2.0, flip: true, look: [.8, 0], propR: () => { ink(R(-26, -56, 52, 54), { fill: '#e5383b', lw: 8 }); ink(O(34, -30, 15), { lw: 7 }); }, aR: [70, 30] });
    big('EASY!', 1420, 170, 270, '#ffd23f', -.05); big('2 MINUTES', 1440, 380, 165, '#fff', .02);
  }
};
const out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
for (const [n, f] of Object.entries(thumbs)) {
  const cv = createCanvas(1920, 1080), c = cv.getContext('2d'); I.begin(c, 1); C.setTime(1); f();
  const o = createCanvas(1280, 720), oc = o.getContext('2d'); oc.imageSmoothingQuality = 'high'; oc.drawImage(cv, 0, 0, 1280, 720); fs.writeFileSync(`${out}/${n}.jpg`, o.toBuffer('image/jpeg', 93));
}

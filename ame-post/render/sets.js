const L = require('./lib'); const { W, H, TAU, clamp, lerp, ease, seg, hash, noise, cache, lin, el, rr, poly, fs, line, glow, clouds, rain, splashes, text } = L;
const { envelope } = require('./chars');
const MOOD = { // sky top, mid, bottom, cloud colour, far hill, near hill, grass
  dusk: ['#27345f', '#56699a', '#c49aa0', 'rgba(110,122,165,.75)', '#4c5c88', '#37486f', '#33584f'],
  rain: ['#5b7290', '#8aa3b5', '#c6d3d2', 'rgba(225,234,240,.6)', '#7e99a8', '#5d8285', '#5b8f62'],
  storm: ['#141a33', '#2a3557', '#42507a', 'rgba(52,62,98,.85)', '#26315180', '#1d2743', '#1d3638'],
  night: ['#0f1840', '#243770', '#5a6aa8', 'rgba(90,108,170,.4)', '#2b3a70', '#1e2b56', '#23484c'],
  clear: ['#4f9fe0', '#93cdf0', '#ffe9c4', 'rgba(255,255,255,.95)', '#8fb7c9', '#6ba38c', '#74b45c'],
};
const hills = (g, base, amp, seed, col, w = 2600) => { g.beginPath(); g.moveTo(0, H + 400); for (let x = 0; x <= w; x += 20) g.lineTo(x, base - amp * (.5 + .5 * Math.sin(x / 260 + seed)) - amp * .4 * Math.sin(x / 97 + seed * 2.3) - amp * .12 * noise(x / 23, seed)); g.lineTo(w, H + 400); g.closePath(); fs(g, col, null); };
function sky(ctx, t, mood, { cl = 1, moon = 0, stars = 0 } = {}) {
  const M = MOOD[mood]; ctx.fillStyle = lin(ctx, 0, H, [M[0], M[1], M[2]]); ctx.fillRect(-400, -400, W + 800, H + 800);
  if (stars) for (let i = 0; i < 140; i++) { ctx.globalAlpha = stars * (.35 + .65 * Math.abs(Math.sin(t * .9 + i * 2.1))) * hash(i * 3); ctx.fillStyle = '#fffbe8'; el(ctx, hash(i * 7.7) * W, hash(i * 3.3) * H * .62, 1 + 2.2 * hash(i)); ctx.fill(); } ctx.globalAlpha = 1;
  if (moon) { glow(ctx, 1420, 230, 420, .55 * moon, '255,240,200'); ctx.save(); ctx.globalAlpha = moon; el(ctx, 1420, 230, 74); fs(ctx, '#fff6d8', null); ctx.fillStyle = 'rgba(226,205,160,.4)'; el(ctx, 1400, 215, 14); ctx.fill(); el(ctx, 1442, 252, 19); ctx.fill(); ctx.restore(); }
  if (cl) clouds(ctx, t, 20, M[3], 7, 9, cl);
}
// --- houses -----------------------------------------------------------------
const WIN = []; // window registry for the hillside town
function house(g, x, y, w, h, seed, k = 1) { // y = ground
  const wall = ['#e8dcc6', '#d9c8ad', '#cfd3cf', '#e3cdb8'][Math.floor(hash(seed) * 4)], roof = ['#4d5d7c', '#5b6a80', '#6d5560', '#45606c'][Math.floor(hash(seed + 5) * 4)], ew = w * .16, rh = h * .55;
  g.save(); g.fillStyle = wall; g.fillRect(x, y - h, w, h); g.fillStyle = 'rgba(60,50,80,.18)'; g.fillRect(x + w * .72, y - h, w * .28, h); g.fillStyle = '#7a5c4a'; g.fillRect(x, y - h * .16, w, h * .05); g.fillRect(x, y - h, w * .035, h); g.fillRect(x + w * .965, y - h, w * .035, h);
  g.beginPath(); g.moveTo(x - ew, y - h * .92); g.quadraticCurveTo(x + w * .06, y - h - rh * .35, x + w * .2, y - h - rh); g.lineTo(x + w * .8, y - h - rh); g.quadraticCurveTo(x + w * .94, y - h - rh * .35, x + w + ew, y - h * .92); g.closePath(); fs(g, roof, 'rgba(30,35,60,.55)', 2.5 * k);
  g.clip(); g.globalAlpha = .28; for (let i = 0; i < 9; i++) line(g, [[x + w * (.2 + .6 * i / 8), y - h - rh], [x - ew + (w + 2 * ew) * i / 8, y - h * .92]], '#1e2744', 2.5 * k); g.restore(); rr(g, x + w * .17, y - h - rh - 5 * k, w * .66, 9 * k, 4); fs(g, roof, 'rgba(30,35,60,.55)', 2 * k);
}
const winRects = (x, y, w, h, seed) => hash(seed + 2) > .4 ? [[x + w * .14, y - h * .7, w * .28, h * .36], [x + w * .56, y - h * .7, w * .28, h * .36]] : [[x + w * .27, y - h * .7, w * .44, h * .38]];
const pane = (ctx, [x, y, w, h], lit, glowR = 0) => { ctx.fillStyle = lit > 0 ? `rgb(${lerp(58, 255, lit)},${lerp(70, 214, lit)},${lerp(104, 128, lit)})` : '#3a4668'; ctx.fillRect(x, y, w, h); ctx.strokeStyle = '#5b463c'; ctx.lineWidth = Math.max(1.5, w * .06); ctx.strokeRect(x, y, w, h); ctx.beginPath(); ctx.moveTo(x + w / 2, y); ctx.lineTo(x + w / 2, y + h); ctx.moveTo(x, y + h / 2); ctx.lineTo(x + w, y + h / 2); ctx.lineWidth *= .6; ctx.stroke(); if (lit > 0 && glowR) glow(ctx, x + w / 2, y + h / 2, glowR, .6 * lit); };
const tree = (g, x, y, s, c1, c2, seed = 0) => { g.fillStyle = '#4a3b3a'; g.fillRect(x - 6 * s, y - 60 * s, 12 * s, 62 * s); for (let i = 0; i < 9; i++) { g.fillStyle = i < 5 ? c1 : c2; el(g, x + (hash(seed + i) - .5) * 80 * s, y - (70 + hash(seed + i * 3) * 80 + (i > 4 ? 10 : 0)) * s, (26 + 20 * hash(seed + i * 5)) * s); g.fill(); } };
const T = []; for (let r = 0; r < 5; r++) for (let i = 0; i < 9 - (r > 3 ? 2 : 0); i++) { const k = r / 4, sc = lerp(.62, 1.35, k); T.push({ x: 90 + i * lerp(205, 285, k) + hash(r * 10 + i) * 60 - (r % 2) * 70, y: lerp(560, 985, k) + hash(i + r * 7) * 22 + Math.sin(i * .9) * 16, w: 108 * sc * (0.85 + .4 * hash(i * 3 + r)), h: 70 * sc, s: r * 31 + i, k: sc }); }
function village(ctx, t, { mood = 'dusk', lit = 0, amt = 1, px = 0, rainA = .5, litFn } = {}) {
  const M = MOOD[mood], bg = cache('vil' + mood, 2600, H + 200, g => {
    hills(g, 520, 190, 1, M[4]); hills(g, 590, 120, 4, M[5]);
    const G = lin(g, 480, 1100, [M[6], mood === 'dusk' || mood === 'night' ? '#1c3b40' : '#4d8055']); hills(g, 560, 46, 7, G);
    T.forEach((h, i) => { if (i % 2 === 0) tree(g, h.x + h.w * 1.32, h.y + 6, h.k * .72, mood === 'clear' ? '#5b9a4f' : '#2c5a50', mood === 'clear' ? '#79b85f' : '#3d7360', i); house(g, h.x, h.y, h.w, h.h, h.s, h.k); });
    if (mood === 'dusk' || mood === 'night') { g.globalCompositeOperation = 'source-atop'; g.fillStyle = mood === 'night' ? 'rgba(22,30,86,.5)' : 'rgba(40,48,105,.36)'; g.fillRect(0, 0, 2600, H + 200); }
  });
  ctx.drawImage(bg, -px, 0); ctx.save(); ctx.translate(-px, 0);
  T.forEach((h, i) => { const l = litFn ? litFn(i, h) : clamp((lit - hash(i * 3.1) * .8) * 5); winRects(h.x, h.y, h.w, h.h, h.s).forEach((r, j) => pane(ctx, r, l * (j && hash(i) > .6 ? .25 : 1), 70 * h.k)); }); ctx.restore();
  rain(ctx, t, amt, { a: rainA });
}
// --- the post office in the camphor tree ----------------------------------------
function treeHouse(ctx, t, { mood = 'dusk', lit = 1, amt = 1, door = 0, rainA = .5, sign = 1 } = {}) {
  sky(ctx, t, mood); const M = MOOD[mood], dark = mood === 'storm' ? 'rgba(12,16,48,.55)' : mood === 'dusk' ? 'rgba(34,40,95,.36)' : mood === 'night' ? 'rgba(18,26,80,.45)' : 'rgba(0,0,0,0)';
  const bg = cache('tree' + mood, 2300, H + 200, g => {
    g.translate(190, 0); hills(g, 640, 130, 2, M[4]); hills(g, 720, 80, 5, M[5]); g.translate(-190, 0); g.fillStyle = lin(g, 760, H, [M[6], '#2b4a3a']); g.beginPath(); g.moveTo(0, 850); g.quadraticCurveTo(1100, 770, 2300, 850); g.lineTo(2300, H + 200); g.lineTo(0, H + 200); g.fill(); g.translate(190, 0);
    // path
    g.beginPath(); g.moveTo(900, 868); g.bezierCurveTo(860, 960, 620, 980, 480, 1200); g.lineTo(1300, 1200); g.bezierCurveTo(1150, 1020, 1040, 960, 1020, 868); fs(g, '#b59f83', null);
    for (let i = 0; i < 26; i++) { el(g, 640 + hash(i) * 500 + (hash(i * 3) - .5) * 100, 900 + hash(i * 7) * 190, 26 + hash(i) * 20, 9); fs(g, 'rgba(120,100,86,.45)', null); }
    // canopy behind
    for (let i = 0; i < 46; i++) { const a = hash(i * 1.3), b = hash(i * 2.7); el(g, 960 + (a - .5) * 1900, 40 + b * 230 - Math.abs(a - .5) * 120, 120 + hash(i * 5) * 100, 90 + hash(i * 9) * 60); fs(g, i % 3 ? '#2f6350' : '#3c7758', null); }
    // trunk
    g.beginPath(); g.moveTo(690, 150); g.bezierCurveTo(720, 420, 690, 620, 560, 770); g.bezierCurveTo(480, 850, 380, 870, 280, 905); g.quadraticCurveTo(480, 925, 620, 890); g.quadraticCurveTo(700, 925, 800, 893); g.lineTo(1120, 893); g.quadraticCurveTo(1220, 925, 1310, 886); g.quadraticCurveTo(1460, 930, 1660, 900); g.bezierCurveTo(1540, 870, 1440, 850, 1370, 770); g.bezierCurveTo(1240, 620, 1210, 420, 1240, 150); g.closePath();
    fs(g, lin(g, 0, 0, ['#5a4034', '#8a6550', '#6d4e3e', '#4b352d'], 560, 1370), '#3d2a25', 6); g.save(); g.clip(); for (let i = 0; i < 34; i++) { const x = 600 + i * 24; g.beginPath(); g.moveTo(x + 60 * Math.sin(i), 130); g.bezierCurveTo(x + 20, 400, x + (x - 960) * .1, 600, x + (x - 960) * .75, 920); g.strokeStyle = i % 2 ? 'rgba(50,32,28,.35)' : 'rgba(190,150,115,.2)'; g.lineWidth = 3 + hash(i) * 6; g.stroke(); } g.restore();
    for (let i = 0; i < 60; i++) { el(g, 330 + hash(i * 3) * 1290, 878 + hash(i) * 26, 22, 9); fs(g, i % 2 ? '#4f8a57' : '#3f7550', null); }
    for (let i = 0; i < 40; i++) { const a = hash(i * 1.9), b = hash(i * 3.7); el(g, 960 + (a - .5) * 2000, -20 + b * 190 - Math.abs(a - .5) * 40, 110 + hash(i * 4) * 80, 70 + hash(i * 8) * 40); fs(g, i % 3 ? '#458a5e' : '#5aa06a', null); }
    g.globalCompositeOperation = 'source-atop'; g.fillStyle = dark; g.fillRect(-190, 0, 2300, H + 200);
  }); ctx.drawImage(bg, -190, 0);
  // windows, door
  const LIT = `rgb(${lerp(52, 255, lit)},${lerp(60, 216, lit)},${lerp(92, 132, lit)})`;
  for (const [x, y, r] of [[815, 480, 56], [1105, 520, 50], [960, 330, 42]]) { el(ctx, x, y, r + 11); fs(ctx, '#5b3b2e', '#33211d', 4); el(ctx, x, y, r); fs(ctx, LIT, null); line(ctx, [[x - r, y], [x + r, y]], '#5b3b2e', 7); line(ctx, [[x, y - r], [x, y + r]], '#5b3b2e', 7); glow(ctx, x, y, r * 4.6, .62 * lit); }
  ctx.beginPath(); ctx.moveTo(845, 890); ctx.lineTo(845, 740); ctx.arc(960, 740, 115, Math.PI, 0); ctx.lineTo(1075, 890); ctx.closePath(); fs(ctx, '#5b3b2e', '#33211d', 5);
  ctx.save(); ctx.beginPath(); ctx.moveTo(862, 890); ctx.lineTo(862, 742); ctx.arc(960, 742, 98, Math.PI, 0); ctx.lineTo(1058, 890); ctx.closePath(); ctx.clip(); ctx.fillStyle = LIT; ctx.fillRect(850, 600, 220, 300);
  const dw = 196 * (1 - door * .82); ctx.fillStyle = '#a5553f'; ctx.fillRect(862, 630, dw, 262); for (let i = 1; i < 5; i++) { ctx.fillStyle = 'rgba(70,30,25,.4)'; ctx.fillRect(862 + dw * i / 5, 630, 4, 262); } if (door < .6) { el(ctx, 862 + dw / 2, 735, dw * .2, 38); fs(ctx, LIT, '#5b2a20', 6); el(ctx, 862 + dw * .88, 805, 8); fs(ctx, '#ffd46b', null); } ctx.restore();
  if (door) glow(ctx, 990, 780, 420, .7 * door);
  if (sign) { ctx.save(); ctx.translate(960, 598); ctx.rotate(Math.sin(t * 1.2) * .012); rr(ctx, -205, -34, 410, 62, 14); fs(ctx, '#f2dfb8', '#6b4636', 5); text(ctx, 'あめふり郵便局', 0, -1, 42, 'Kiwi', '#6b3a2c'); ctx.restore(); }
  for (const s of [-1, 1]) { const x = 960 + s * 165; line(ctx, [[x, 660], [x, 690]], '#33211d', 4); rr(ctx, x - 17, 690, 34, 44, 9); fs(ctx, LIT, '#33211d', 5); glow(ctx, x, 712, 150, .75 * lit); }
  // red post box
  rr(ctx, 1235, 760, 78, 128, 18); fs(ctx, mood === 'storm' ? '#7d3038' : '#cf4b42', '#6b2526', 5); rr(ctx, 1228, 748, 92, 24, 12); fs(ctx, mood === 'storm' ? '#7d3038' : '#cf4b42', '#6b2526', 5); rr(ctx, 1250, 790, 48, 11, 5); fs(ctx, '#3d1517', null);
  if (lit) { ctx.save(); ctx.globalAlpha = .28 * lit; ctx.fillStyle = '#ffd98a'; poly(ctx, [[870, 893], [1050, 893], [1160, 1080], [720, 1080]]); ctx.fill(); ctx.restore(); }
  splashes(ctx, t, 34 * amt, 200, 910, 1500, 160, .55); rain(ctx, t, amt, { a: rainA, slant: mood === 'storm' ? .45 : .12, speed: mood === 'storm' ? 1.35 : 1 });
}
// --- office interior ------------------------------------------------------------------
function office(ctx, t, { day = 0, amt = 1 } = {}) {
  ctx.drawImage(cache('off' + (day ? 1 : 0), 2320, H + 240, g => {
    g.translate(200, 100); g.fillStyle = lin(g, 0, 840, ['#6a4534', '#a9764f', '#94643f']); g.fillRect(-200, -100, 2320, 1100); for (let i = -4; i < 42; i++) { g.fillStyle = `rgba(60,32,22,${.12 + .13 * hash(i + 9)})`; g.fillRect(i * 52, -100, 5, 960); }
    g.fillStyle = lin(g, 840, 1100, ['#9a6a45', '#6b4531']); g.fillRect(-200, 840, 2320, 400); for (let i = 0; i < 9; i++) { g.fillStyle = 'rgba(60,32,22,.35)'; g.fillRect(-200, 840 + i * i * 4, 2320, 3); } g.fillStyle = '#5b3a2a'; g.fillRect(-200, 826, 2320, 18);
    // roots as beams
    for (const [a, b, c, d] of [[-40, -20, 120, 860], [1960, -20, 1810, 860]]) { g.beginPath(); g.moveTo(a, b - 100); g.bezierCurveTo(a, 300, c, 500, d === 860 ? c + (a < 500 ? -60 : 60) : c, d); fs(g, null, '#4a2f25', 96); fs(g, null, '#6d4a39', 78); }
    // pigeonholes
    rr(g, 150, 190, 560, 480, 14); fs(g, '#7b4f36', '#472c20', 7); for (let r = 0; r < 5; r++) for (let c = 0; c < 7; c++) { const x = 168 + c * 76, y = 208 + r * 91; rr(g, x, y, 66, 78, 5); fs(g, '#4a2e22', null); const n = Math.floor(hash(r * 9 + c) * 4); for (let k = 0; k < n; k++) { g.save(); g.translate(x + 14 + k * 14, y + 74); g.rotate((hash(r + c * 5 + k) - .5) * .2); g.fillStyle = ['#fff3d9', '#cfe6f5', '#f7d3cc', '#dcedc4'][(r + c + k) % 4]; g.fillRect(-6, -48 - 8 * hash(k + c), 11, 48); g.restore(); } }
    // window hole
    el(g, 1130, 380, 206); fs(g, '#5b3a2a', '#3a231a', 6); 
    // shelf & clock
    el(g, 1545, 260, 74); fs(g, '#f7ead0', '#5b3a2a', 13); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; line(g, [[1545 + Math.cos(a) * 52, 260 + Math.sin(a) * 52], [1545 + Math.cos(a) * 60, 260 + Math.sin(a) * 60]], '#5b3a2a', 4); }
    g.fillStyle = '#5b3a2a'; g.fillRect(1420, 470, 290, 16); for (const [x, c, h] of [[1440, '#7fa8c9', 70], [1476, '#d9a05b', 82], [1512, '#c9655c', 62], [1548, '#8bb07a', 76]]) { g.fillStyle = c; g.fillRect(x, 470 - h, 30, h); } el(g, 1640, 446, 34, 24); fs(g, '#e8e2d2', '#8d7a66', 4); g.fillStyle = '#6ea35a'; for (let i = 0; i < 7; i++) { el(g, 1610 + i * 10, 412 - Math.abs(i - 3) * -5, 8, 20, (i - 3) * .3); g.fill(); }
    poly(g, [[1430, 530], [1690, 520], [1696, 680], [1436, 690]]); fs(g, '#f5e6c5', '#b08d63', 4); text(g, '雨の日 営業中', 1563, 580, 31, 'Kiwi', '#6b3a2c'); text(g, '晴れの日は お休み', 1563, 632, 26, 'Kiwi', '#8a5a48');
  }), -200, -100);
  ctx.save(); el(ctx, 1130, 380, 184); ctx.clip(); if (day) { ctx.fillStyle = lin(ctx, 190, 570, ['#6cb6ea', '#cdeaf6']); ctx.fillRect(900, 150, 460, 460); clouds(ctx, t, 150, 'rgba(255,255,255,.95)', 4, 6, .9, .7, 90); } else { ctx.fillStyle = lin(ctx, 190, 570, ['#3c4f7e', '#7f90b0']); ctx.fillRect(900, 150, 460, 460); } ctx.fillStyle = day ? '#6fae68' : '#36585c'; el(ctx, 1020, 610, 230, 120); ctx.fill(); ctx.fillStyle = day ? '#84c071' : '#446a66'; el(ctx, 1300, 620, 220, 100); ctx.fill();
  if (!day) { rain(ctx, t, amt, { a: .75 }); for (let i = 0; i < 16; i++) { const k = (t * .13 * (0.5 + hash(i)) + hash(i * 3)) % 1; ctx.fillStyle = 'rgba(225,240,255,.75)'; el(ctx, 960 + hash(i * 7) * 340 + Math.sin(k * 20) * 3, 190 + k * 390, 4, 7); ctx.fill(); } } ctx.restore();
  line(ctx, [[946, 380], [1314, 380]], '#5b3a2a', 13); line(ctx, [[1130, 196], [1130, 564]], '#5b3a2a', 13);
  if (day) { ctx.save(); ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = .2; ctx.fillStyle = '#fff0b8'; poly(ctx, [[1000, 250], [1270, 250], [900, 980], [380, 980]]); ctx.fill(); ctx.restore(); }
  const a = t * .1; line(ctx, [[1545, 260], [1545 + Math.sin(a) * 26, 260 - Math.cos(a) * 26]], '#5b3a2a', 7); line(ctx, [[1545, 260], [1545 + Math.sin(a * 9) * 42, 260 - Math.cos(a * 9) * 42]], '#5b3a2a', 4);
  // hanging lamp
  ctx.save(); ctx.translate(820, -20); ctx.rotate(Math.sin(t * .9) * .03); line(ctx, [[0, -100], [0, 110]], '#3a231a', 5); poly(ctx, [[-20, 105], [20, 105], [62, 160], [-62, 160]]); fs(ctx, '#3f6a5c', '#24413a', 5); el(ctx, 0, 164, 24, 18); fs(ctx, '#fff1bd', null); ctx.restore(); glow(ctx, 820, 150, 620, day ? .25 : .62 + .02 * Math.sin(t * 7)); if (!day) glow(ctx, 820, 150, 180, .8);
}
function desk(ctx, x = 260, y = 700) { // counter in front of the frog
  ctx.drawImage(cache('desk', 620, 260, g => { rr(g, 10, 10, 600, 40, 10); fs(g, '#a8734a', '#4b2e20', 6); g.fillStyle = '#87583a'; g.fillRect(34, 50, 552, 190); g.strokeStyle = '#4b2e20'; g.lineWidth = 6; g.strokeRect(34, 50, 552, 190); for (let i = 0; i < 3; i++) { rr(g, 62 + i * 172, 80, 150, 126, 8); fs(g, '#96653f', '#6a4229', 4); } }), x, y);
  envelope(ctx, x + 480, y - 4, { s: .62, rot: -.12 }); envelope(ctx, x + 520, y - 18, { s: .62, rot: .16, col: '#dcedc4' }); rr(ctx, x + 60, y - 34, 60, 44, 6); fs(ctx, '#c9564c', '#6b2526', 4); rr(ctx, x + 78, y - 62, 24, 30, 9); fs(ctx, '#7b4f36', '#472c20', 4);
}
// --- town street ---------------------------------------------------------------------------
function street(ctx, t, px, { lit = 1, amt = 1 } = {}) {
  sky(ctx, t, 'rain', { cl: .8 }); const wrapX = (img, k, y, w) => { const o = ((px * k) % w + w) % w; ctx.drawImage(img, -o, y); if (w - o < W + 100) ctx.drawImage(img, w - o, y); };
  wrapX(cache('stSea', 2400, 300, g => { g.fillStyle = lin(g, 0, 300, ['#6f97a9', '#8fb3ba']); g.fillRect(0, 80, 2400, 220); for (let i = 0; i < 60; i++) { g.fillStyle = 'rgba(255,255,255,.35)'; g.fillRect(hash(i) * 2350, 95 + hash(i * 3) * 160, 50, 3); } for (const x of [300, 1100, 1900]) { g.beginPath(); g.moveTo(x, 100); g.lineTo(x + 170, 100); g.lineTo(x + 140, 135); g.lineTo(x + 35, 135); fs(g, '#e9e2d2', '#5d6a7a', 4); g.fillStyle = '#c9655c'; g.fillRect(x + 60, 70, 60, 30); } }), .15, 450, 2400);
  wrapX(cache('stFar', 2600, 420, g => { for (let i = 0; i < 13; i++) house(g, i * 200 + 24, 400, 140 + hash(i) * 30, 120 + hash(i * 3) * 60, i * 3 + 1, 1); g.globalCompositeOperation = 'source-atop'; g.fillStyle = 'rgba(150,175,190,.45)'; g.fillRect(0, 0, 2600, 420); }), .4, 370, 2600);
  const near = cache('stNear', 3300, 900, g => {
    for (let i = 0; i < 6; i++) { const x = i * 550 + 60, w = 400, h = 330 + hash(i * 3) * 50; tree(g, x - 45, 790, 1.9, '#4f8a63', '#66a274', i * 3); house(g, x, 800, w, h, i * 7 + 2, 2.2); g.fillStyle = '#6b4a3a'; g.fillRect(x + 40, 590, 110, 210); for (let k = 0; k < 4; k++) { g.fillStyle = '#ffe0a0'; g.fillRect(x + 50 + (k % 2) * 48, 600 + Math.floor(k / 2) * 92, 42, 82); } const c = ['#3f6aa0', '#b5534a', '#4f7f5f'][i % 3]; for (let k = 0; k < 3; k++) { g.fillStyle = c; g.fillRect(x + 36 + k * 41, 560, 37, 62); } rr(g, x + 220, 590, 130, 104, 5); fs(g, '#ffdf9a', '#5b463c', 8); line(g, [[x + 285, 590], [x + 285, 694]], '#5b463c', 6); g.fillStyle = '#7a5c4a'; g.fillRect(x + 210, 700, 150, 14); for (let k = 0; k < 5; k++) { el(g, x + 228 + k * 28, 695, 13); fs(g, ['#e88fa0', '#8fb3e0', '#c9a0dc'][(i + k) % 3], null); } }
  }); wrapX(near, 1, 60, 3300); ctx.save(); const o = (px % 3300 + 3300) % 3300; for (let q = 0; q < 2; q++) for (let i = 0; i < 6; i++) { const x = i * 550 + 60 - o + q * 3300; if (x > -500 && x < W + 200) { glow(ctx, x + 285, 700, 210, .55 * lit); glow(ctx, x + 95, 740, 200, .4 * lit); } } ctx.restore();
  ctx.fillStyle = lin(ctx, 850, H, ['#8b97a5', '#5e6c80']); ctx.fillRect(-200, 855, W + 400, 400); ctx.save(); ctx.globalAlpha = .3; for (let i = 0; i < 30; i++) { const x = ((i * 90 - px * 1.15) % 2700 + 2700) % 2700 - 300; line(ctx, [[x, 860], [x - 90, 1080]], '#46536a', 3); } for (const y of [895, 945, 1010]) line(ctx, [[0, y], [W, y]], '#46536a', 3); ctx.restore();
  for (let i = 0; i < 4; i++) { const x = ((i * 700 - px * 1.08) % 2800 + 2800) % 2800 - 300; ctx.save(); ctx.globalAlpha = .5; el(ctx, x, 960 + (i % 2) * 50, 150, 17); fs(ctx, '#c9dcea', null); ctx.restore(); }
  splashes(ctx, t, 40 * amt, -50, 870, W + 100, 190, .6);
}
// --- hill road -----------------------------------------------------------------------------
function hill(ctx, t, px, { mood = 'rain', amt = 1 } = {}) {
  sky(ctx, t, mood); const M = MOOD[mood];
  const strip = (key, w, k, y, fn) => { const c = cache(key + mood, w, 700, fn), o = ((px * k) % w + w) % w; ctx.drawImage(c, -o, y); if (w - o < W + 200) ctx.drawImage(c, w - o, y); };
  const wave = (g, w, b, a, n, col) => { g.beginPath(); g.moveTo(0, 700); for (let x = 0; x <= w; x += 12) g.lineTo(x, b - a * Math.sin(x / w * TAU * n) - a * .4 * Math.sin(x / w * TAU * n * 3 + 1)); g.lineTo(w, 700); fs(g, col, null); };
  strip('h1', 2400, .1, 330, g => wave(g, 2400, 230, 70, 2, M[4])); strip('h2', 2600, .28, 440, g => { wave(g, 2600, 210, 40, 3, M[5]); for (let i = 0; i < 9; i++) { const x = 100 + i * 280; house(g, x, 235, 92, 52, i + 40, .7); winRects(x, 235, 92, 52, i + 40).forEach(r => pane(g, r, .9)); } });
  strip('h3', 3000, .7, 380, g => { wave(g, 3000, 350, 22, 3, lin(g, 150, 600, [M[6], '#3d6b4a'])); for (let i = 0; i < 12; i++) tree(g, 130 + i * 246, 360, 1.1 + hash(i) * .8, mood === 'clear' ? '#5fa354' : '#4b8560', mood === 'clear' ? '#83c266' : '#5f9b70', i * 5); });
  ctx.fillStyle = lin(ctx, 800, H, [mood === 'clear' ? '#7cbd62' : '#5d9466', '#355f45']); ctx.beginPath(); ctx.moveTo(-200, 830); ctx.lineTo(W + 200, 830); ctx.lineTo(W + 200, H + 300); ctx.lineTo(-200, H + 300); ctx.fill(); ctx.fillStyle = lin(ctx, 860, 990, ['#c9b494', '#ab9474']); ctx.fillRect(-200, 868, W + 400, 118);
  for (let i = 0; i < 44; i++) { const w = 2900, x = ((hash(i) * w - px * 1.0) % w + w) % w - 400, y = i % 2 ? 846 + hash(i * 5) * 16 : 1000 + hash(i * 3) * 70; if (i % 5 === 0) { for (let k = 0; k < 9; k++) { ctx.fillStyle = ['#7f9fe0', '#a48fe0', '#d99ad0'][i % 3]; el(ctx, x + (hash(i + k) - .5) * 74, y - 26 + (hash(i * 3 + k) - .5) * 50, 13); ctx.fill(); } } else for (let k = -2; k < 3; k++) line(ctx, [[x + k * 7, y], [x + k * 13 + Math.sin(t * 2 + i) * 3, y - 26 - 8 * hash(i + k)]], i % 3 ? '#4c8a55' : '#79b56a', 5); }
  for (let i = 0; i < 3; i++) { const x = ((i * 950 - px) % 2850 + 2850) % 2850 - 300; ctx.save(); ctx.globalAlpha = .65; el(ctx, x, 940, 170, 17); fs(ctx, mood === 'clear' ? '#bfe4ff' : '#cfe0e8', null); ctx.restore(); }
  splashes(ctx, t, 40 * amt, -50, 870, W + 100, 190, .55);
}
// --- Haru's porch ------------------------------------------------------------------------------
function porch(ctx, t, { amt = 1 } = {}) {
  sky(ctx, t, 'rain'); ctx.drawImage(cache('porch', 2320, 1300, g => {
    g.translate(200, 100); hills(g, 560, 90, 3, '#7e99a8'); hills(g, 640, 60, 6, '#5f8a80'); g.fillStyle = lin(g, 700, 1200, ['#5f9468', '#3b6a4c']); g.fillRect(-200, 700, 2320, 600); g.fillStyle = '#c4af8f'; g.beginPath(); g.moveTo(-200, 930); g.quadraticCurveTo(500, 890, 1200, 960); g.lineTo(1200, 1060); g.quadraticCurveTo(400, 1000, -200, 1060); g.fill();
    for (let b = 0; b < 4; b++) for (let k = 0; k < 26; k++) { const cx = 120 + b * 190, cy = 790 - (b % 2) * 26; if (k < 12) { g.fillStyle = k % 2 ? '#3f7a52' : '#4f8f60'; el(g, cx + (hash(b + k) - .5) * 190, cy + (hash(k * 3 + b) - .5) * 90, 34, 20, hash(k) * 3); g.fill(); } else { g.fillStyle = ['#7f9fe0', '#a48fe0', '#d99ad0', '#8fb8e8'][b]; const fx = cx + (hash(Math.floor(k / 5) + b * 9) - .5) * 160, fy = cy - 14 + (hash(Math.floor(k / 5) * 3 + b) - .5) * 70; el(g, fx + (hash(k * 7) - .5) * 44, fy + (hash(k * 9) - .5) * 36, 13); g.fill(); } }
    // house
    g.fillStyle = '#e9dcc2'; g.fillRect(1040, 250, 1100, 640); g.fillStyle = '#6b4a3a'; for (const x of [1040, 1420, 1800]) g.fillRect(x, 230, 24, 760); g.fillRect(1040, 330, 1100, 18);
    for (const x of [1072, 1452]) { g.fillStyle = '#fff2cc'; g.fillRect(x, 352, 342, 440); g.strokeStyle = '#8a6148'; g.lineWidth = 7; g.strokeRect(x, 352, 342, 440); g.lineWidth = 4; for (let i = 1; i < 4; i++) { g.strokeRect(x, 352, 342 * i / 4, 440); } for (let i = 1; i < 5; i++) g.strokeRect(x, 352, 342, 440 * i / 5); }
    rr(g, 930, 790, 1250, 34, 6); fs(g, '#b98a5e', '#6b4a3a', 5); for (const x of [980, 1390, 1800]) { g.fillStyle = '#6b4a3a'; g.fillRect(x, 824, 24, 130); } g.fillStyle = 'rgba(40,30,40,.45)'; g.fillRect(1004, 824, 1100, 110); rr(g, 1130, 910, 210, 44, 12); fs(g, '#a7a5a0', '#6e6c69', 5);
    // roof
    g.beginPath(); g.moveTo(860, 262); g.quadraticCurveTo(1060, 190, 1160, 20); g.lineTo(1160, -110); g.lineTo(2200, -110); g.lineTo(2200, 262); g.closePath(); fs(g, '#51617f', '#333f5c', 6); g.save(); g.clip(); for (let i = 0; i < 26; i++) { g.beginPath(); g.moveTo(1130 + i * 46, -120); g.quadraticCurveTo(1040 + i * 50, 170, 850 + i * 56, 270); g.strokeStyle = 'rgba(30,38,64,.4)'; g.lineWidth = 7; g.stroke(); } g.restore(); rr(g, 850, 254, 1350, 20, 8); fs(g, '#3e4c69', null);
    // teru-teru bozu
    line(g, [[1330, 270], [1330, 330]], '#c9564c', 3); g.beginPath(); g.moveTo(1330, 356); g.lineTo(1364, 420); g.quadraticCurveTo(1330, 408, 1296, 420); g.closePath(); fs(g, '#fff', '#b9b4aa', 3); el(g, 1330, 350, 24); fs(g, '#fff', '#b9b4aa', 3); g.fillStyle = '#4a3230'; el(g, 1322, 350, 3); g.fill(); el(g, 1338, 350, 3); g.fill(); g.beginPath(); g.arc(1330, 354, 8, .3, 2.8); fs(g, null, '#c9564c', 2.5);
  }), -200, -100); glow(ctx, 1240, 570, 560, .4); glow(ctx, 1620, 570, 520, .35);
  for (let i = 0; i < 15; i++) { const x = 880 + i * 78, k = (t * (1.1 + .3 * hash(i)) + hash(i * 7)) % 1; ctx.fillStyle = 'rgba(220,238,255,.9)'; if (k < .3) { el(ctx, x, 276 + k * 12, 4 + k * 5, 5 + k * 10); ctx.fill(); } else { const y = 280 + (k - .3) ** 2 * 1400; if (y < 950) { el(ctx, x, y, 4, 10); ctx.fill(); } } }
  splashes(ctx, t, 22 * amt, -50, 880, 1000, 180, .6); splashes(ctx, t + 7, 14 * amt, 880, 942, 1000, 14, .7);
}
// --- forest -------------------------------------------------------------------------------------
function forest(ctx, t, px, { mood = 'rain', amt = 1 } = {}) {
  const C = { rain: [['#9fc0b8', '#6b9a90'], ['#83aca2', '#5f8f86', '#467566', '#2f5a50'], '#4f8058', '#2d5340'], storm: [['#2d3a5e', '#161d38'], ['#2a3859', '#222d4c', '#1a2440', '#121a30'], '#22393f', '#111d28'], light: [['#ffeec2', '#9fcf9c'], ['#b7dba6', '#8fc48c', '#66a56f', '#3f7d57'], '#7ab865', '#3f7a4d'] }[mood];
  ctx.fillStyle = lin(ctx, 0, 850, C[0]); ctx.fillRect(-300, -300, W + 600, H + 600);
  [[.12, 300, 22, 760], [.3, 420, 36, 800], [.6, 560, 62, 850]].forEach(([k, gap, w, y], Lr) => {
    const c = cache(`for${mood}${Lr}`, 2800, 1300, g => { const n = Math.round(2800 / gap); for (let i = 0; i < n; i++) { const x = i * 2800 / n + hash(i + Lr * 9) * gap * .45 + 60, ww = w * (.8 + .5 * hash(i * 3 + Lr)); g.fillStyle = C[1][Lr]; g.beginPath(); g.moveTo(x - ww * .5, 0); g.lineTo(x - ww * .55, y + 60); g.quadraticCurveTo(x - ww * .7, y + 150, x - ww * 1.5, y + 175); g.lineTo(x + ww * 1.5, y + 175); g.quadraticCurveTo(x + ww * .7, y + 150, x + ww * .55, y + 60); g.lineTo(x + ww * .5, 0); g.fill(); for (let b = 0; b < 3; b++) { const by = 230 + b * 110 + hash(i + b) * 60, sd = hash(i * 5 + b) > .5 ? 1 : -1; line(g, [[x, by + 50], [x + sd * ww * 1.7, by]], C[1][Lr], ww * .2); el(g, x + sd * ww * 2, by - 12, ww * 1.2, ww * .6); g.fill(); } } for (let i = 0; i < 46; i++) { g.fillStyle = C[1][Lr]; el(g, (i / 46) * 2800, 60 + hash(i * 3 + Lr) * 90, 120, 70 + 50 * hash(i)); g.fill(); } for (let i = 0; i < 40; i++) { g.fillStyle = C[1][Lr]; el(g, i * 70, y + 150, 70, 26 + 24 * hash(i * 7)); g.fill(); } });
    const o = ((px * k) % 2800 + 2800) % 2800; ctx.drawImage(c, -o, -100); if (2800 - o < W + 100) ctx.drawImage(c, 2800 - o, -100); if (Lr < 2) { const fc = mood === 'storm' ? '40,52,90' : mood === 'light' ? '255,240,190' : '190,215,212'; ctx.fillStyle = lin(ctx, 180, 860, [`rgba(${fc},0)`, `rgba(${fc},.4)`]); ctx.fillRect(-300, 180, W + 600, 720); }
  });
  ctx.fillStyle = lin(ctx, 830, H, [C[2], C[3]]); ctx.fillRect(-300, 850, W + 600, 500);
  for (let i = 0; i < 52; i++) { const w = 2800, x = ((hash(i * 1.7) * w - px) % w + w) % w - 400, y = i % 2 ? 862 + hash(i) * 20 : 1010 + hash(i * 3) * 80, s = i % 2 ? .8 : 1.35, sw = Math.sin(t * 1.7 + i) * 4; if (i % 4 === 0) { for (const q of [-1, .1, 1.1]) { line(ctx, [[x + q * 10 * s, y], [x + q * 34 * s + sw, y - 62 * s]], C[1][3], 5); el(ctx, x + q * 34 * s + sw, y - 66 * s, 40 * s, 17 * s, q * .15); fs(ctx, mood === 'storm' ? '#2b4a48' : '#6cab5a', mood === 'storm' ? '#152b30' : '#417a45', 3); } } else for (let k = -2; k < 3; k++) line(ctx, [[x + k * 6 * s, y], [x + (k * 15) * s + sw, y - 34 * s]], mood === 'storm' ? '#2c4b4a' : '#6aa35e', 5 * s); }
  splashes(ctx, t, 26 * amt, -50, 880, W + 100, 180, .5);
}
// --- suspension bridge over the gorge. deck runs from x=300 to x=1620 at y=760 -----------------------
function bridge(ctx, t, { mood = 'rain', amt = 1, sway = 0, open = 0 } = {}) {
  sky(ctx, t, mood, { cl: 1 - open * .55 }); if (open > 0 && mood !== 'clear') { ctx.save(); ctx.globalAlpha = open; sky(ctx, t, 'clear', { cl: .8 }); ctx.restore(); }
  const cliff = (m, a) => { ctx.save(); ctx.globalAlpha *= a; ctx.drawImage(cache('br' + m, 2700, 1500, g => {
    const M = MOOD[m]; g.translate(390, 150); g.translate(-390, 0); hills(g, 560, 120, 2, M[4], 2700); g.translate(390, 0); const st = m === 'storm', cl = m === 'clear'; const rock = st ? ['#2b3452', '#171e36'] : cl ? ['#a39a8c', '#6f6a68'] : ['#7f8b92', '#525f6c'], gr = st ? '#234042' : cl ? '#7cbd62' : '#5b9468';
    g.fillStyle = lin(g, 700, 1300, st ? ['#25406a', '#152544'] : cl ? ['#7fc4e8', '#3f8fc4'] : ['#7fa6b8', '#4f7c96']); g.fillRect(200, 980, 1500, 400);
    for (const s of [0, 1]) { g.save(); if (s) { g.translate(W, 0); g.scale(-1, 1); } g.beginPath(); g.moveTo(-390, 745); g.lineTo(300, 760); g.quadraticCurveTo(350, 860, 330, 960); g.quadraticCurveTo(420, 1050, 400, 1200); g.lineTo(380, 1350); g.lineTo(-390, 1350); fs(g, lin(g, 760, 1250, rock), null); for (let i = 0; i < 14; i++) line(g, [[-300 + hash(i) * 560, 800 + hash(i * 3) * 360], [-270 + hash(i) * 560, 850 + hash(i * 3) * 360]], 'rgba(20,25,45,.25)', 7); g.beginPath(); g.moveTo(-390, 1000); g.lineTo(-390, 730); g.lineTo(250, 740); g.quadraticCurveTo(320, 745, 318, 775); for (let x = 300; x > -390; x -= 40) g.quadraticCurveTo(x - 10, 820 + 20 * hash(x), x - 40, 785); fs(g, gr, null); for (let i = 0; i < 6; i++) tree(g, -330 + i * 95, 750 - (i % 2) * 14, 2.6 - i * .22, st ? '#1b3338' : cl ? '#4f9450' : '#42785a', st ? '#24423f' : cl ? '#74b661' : '#568e69', i * 9 + s); g.restore(); }
  }), -390, -150); ctx.restore(); }; cliff(mood, 1); if (open > 0 && mood !== 'clear') cliff('clear', open);
  for (let i = 0; i < 26; i++) { const x = 380 + (hash(i) * 1160 + t * (mood === 'storm' ? 420 : 130)) % 1160; ctx.fillStyle = 'rgba(235,246,255,.5)'; ctx.fillRect(x, 1000 + hash(i * 3) * 80, 60, 4); }
  const Y = x => { const k = (x - 300) / 1320; return 760 + Math.sin(k * Math.PI) * (46 + Math.sin(t * 2.1) * 9 * sway) + Math.sin(k * TAU + t * 2.6) * 11 * sway; }, col = mood === 'storm' ? '#3b2d33' : '#6b4a3a', plank = mood === 'storm' ? '#5a4848' : '#a97d58';
  const rail = (dy, w) => { ctx.beginPath(); for (let x = 300; x <= 1620; x += 20) { const k = (x - 300) / 1320; ctx.lineTo(x, Y(x) - dy + Math.sin(k * Math.PI) * 42); } fs(ctx, null, col, w); };
  for (const x of [296, 1624]) { rr(ctx, x - 14, 590, 28, 190, 6); fs(ctx, '#8a6148', '#4b3328', 5); } rail(150, 7);
  for (let x = 300; x < 1620; x += 33) { const k = (x - 300) / 1320; if (Math.round((x - 300) / 33) % 3 === 0) line(ctx, [[x, Y(x)], [x, Y(x) - 150 + Math.sin(k * Math.PI) * 42]], col, 4); } for (let x = 300; x < 1620; x += 33) { rr(ctx, x, Y(x) - 2, 30, 15, 3); fs(ctx, plank, col, 3); }
  return { Y, front: () => { ctx.save(); ctx.translate(0, 30); rail(112, 8); ctx.restore(); } };
}
// --- rooms -----------------------------------------------------------------------------------------
function room(ctx, t, kind) {
  ctx.drawImage(cache('room' + kind, W, H, g => {
    if (kind === 'kitchen') {
      g.fillStyle = lin(g, 0, 800, ['#c79a6b', '#ecd1a0']); g.fillRect(0, 0, W, 800); g.fillStyle = '#a87a50'; g.fillRect(0, 800, W, 280); for (let i = 0; i < 8; i++) { g.fillStyle = 'rgba(90,55,35,.3)'; g.fillRect(0, 806 + i * i * 5, W, 3); } g.fillStyle = '#7a5138'; for (const x of [0, 620, 1240, 1880]) g.fillRect(x, 0, 38, 800); g.fillRect(0, 96, W, 26);
      rr(g, 150, 210, 400, 300, 6); fs(g, '#5d7396', '#7a5138', 16); line(g, [[350, 210], [350, 510]], '#7a5138', 10);
      g.fillStyle = '#8a6148'; g.fillRect(700, 230, 480, 18); for (let i = 0; i < 6; i++) { el(g, 750 + i * 74, 212, 28, 18); fs(g, ['#5c83bd', '#f3ead6', '#c9655c'][i % 3], '#5b463c', 4); } g.fillStyle = '#8a6148'; g.fillRect(700, 350, 480, 18); for (let i = 0; i < 4; i++) { rr(g, 730 + i * 112, 290, 62, 60, 10); fs(g, ['#a9744f', '#d9b27c', '#8f9d74', '#c98d6a'][i], '#5b463c', 4); }
      rr(g, 60, 600, 1050, 40, 8); fs(g, '#d8c4a2', '#6b4a3a', 5); g.fillStyle = '#9a7252'; g.fillRect(80, 640, 1010, 180); for (let i = 0; i < 4; i++) { rr(g, 100 + i * 250, 660, 220, 140, 8); fs(g, '#ab8260', '#6b4a3a', 4); } rr(g, 690, 510, 190, 92, 26); fs(g, '#4d5566', '#2b303c', 6); rr(g, 672, 500, 226, 20, 10); fs(g, '#6b7386', '#2b303c', 5);
      rr(g, 1340, 330, 380, 470, 6); fs(g, '#8a6148', '#5b3f30', 10); for (let i = 0; i < 4; i++) for (let k = 0; k < 2; k++) { g.fillStyle = '#ccd9e2'; g.fillRect(1360 + k * 176, 350 + i * 108, 162, 96); } rr(g, 1460, 600, 140, 24, 5); fs(g, '#ffd46b', '#8d6824', 5);
    } else if (kind === 'living') {
      g.fillStyle = lin(g, 0, 800, ['#a8c4b4', '#dfe6cb']); g.fillRect(0, 0, W, 800); g.fillStyle = '#c9a878'; g.fillRect(0, 780, W, 300); for (let i = 0; i < 6; i++) line(g, [[i * 400 - 100, 1080], [i * 340 + 130, 780]], '#8f7a4f', 5); g.fillStyle = '#7a5138'; g.fillRect(0, 768, W, 18); rr(g, 780, 160, 460, 370, 8); fs(g, '#5d7396', '#7a5138', 18); line(g, [[1010, 160], [1010, 530]], '#7a5138', 10); for (const s of [-1, 1]) { g.beginPath(); g.moveTo(1010 + s * 300, 130); g.lineTo(1010 + s * 200, 130); g.quadraticCurveTo(1010 + s * 200, 420, 1010 + s * 290, 590); g.lineTo(1010 + s * 330, 590); g.closePath(); fs(g, '#e9b8a0', '#b5806a', 4); }
      rr(g, 1360, 470, 400, 320, 10); fs(g, '#a9744f', '#5b3f30', 7); for (let i = 0; i < 2; i++) { rr(g, 1385, 500 + i * 140, 350, 115, 8); fs(g, '#bb8661', '#5b3f30', 4); el(g, 1560, 557 + i * 140, 11); fs(g, '#ffd46b', null); } for (const [x, y, w, h, c] of [[180, 230, 170, 130, '#fdf3e0'], [400, 290, 130, 160, '#fff']]) { rr(g, x, y, w, h, 5); fs(g, c, '#7a5138', 9); } g.fillStyle = '#7f9fe0'; el(g, 265, 300, 34, 24); g.fill(); g.fillStyle = '#e79a4c'; el(g, 465, 370, 30); g.fill();
    } else { // 'window' modern room at night
      g.fillStyle = lin(g, 0, H, ['#2f2c4a', '#51406040', '#6b4d55']); g.fillStyle = lin(g, 0, H, ['#2b2946', '#553f58']); g.fillRect(0, 0, W, H); g.fillStyle = '#7a5a4c'; g.fillRect(0, 860, W, 220); g.fillStyle = '#94705c'; g.fillRect(0, 850, W, 24);
    }
  }), 0, 0);
  if (kind !== 'window') { ctx.save(); const [x, y, w, h] = kind === 'kitchen' ? [158, 218, 384, 284] : [789, 169, 442, 352]; ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); rain(ctx, t, 1, { a: .8 }); ctx.restore(); line(ctx, kind === 'kitchen' ? [[350, 210], [350, 510]] : [[1010, 160], [1010, 530]], '#7a5138', 10); glow(ctx, 960, 60, 1000, .42); }
}
module.exports = { MOOD, sky, village, treeHouse, office, desk, street, hill, porch, forest, bridge, room, tree, pane };

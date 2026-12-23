// Bối cảnh, đạo cụ, hiệu ứng
const L = require('./lib');
const { W, H, K, TAU, sin, cos, abs, max, min, PI, clamp, seg, lerp, eo, back, rnd, at, P, blob, sym, line, limb, ell, wedge, text } = L;
const G = 1230; // mặt đất của thế giới "ruộng"

// máy quay: (cx, cy) rơi vào điểm (540, 860) trên màn hình
function cam(c, v, par, fn) { c.save(); c.translate(540, 860); if (v.r) c.rotate(v.r); c.scale(v.z, v.z); c.translate(-(v.x * par), -v.y); fn(c); c.restore(); }

function cloud(c, x, y, s, col = K.white) {
  at(c, x, y, { s }, c => {
    P(c, col, 7, c => blob(c, [[-120, 20], [-104, -22], [-62, -30], [-34, -66], [18, -62], [44, -30], [92, -34], [122, 6], [96, 30], [-90, 32]]));
    for (const [a, b, r] of [[-60, 2, 20], [6, -22, 24], [68, 2, 18]]) { c.beginPath(); c.arc(a, b, r, PI * .9, PI * 2.2); c.arc(a + 2, b + 2, r * .5, PI * .2, PI * 1.4); c.strokeStyle = K.ink; c.lineWidth = 5; c.stroke(); }
  });
}
function sun(c, x, y, r, t, face) {
  at(c, x, y, { r: t * .06 }, c => { for (let i = 0; i < 16; i++) at(c, 0, 0, { r: i * TAU / 16 }, c => P(c, i % 2 ? K.yellow : K.red, 6, c => wedge(c, 0, -r * 1.06, 0, -r * (i % 2 ? 1.5 : 1.7) - sin(t * 3 + i) * 6, r * .34, 6))); });
  P(c, K.red, 9, ell(x, y, r));
  if (face) { for (const s of [-1, 1]) line(c, [[x + s * r * .5, y - r * .1], [x + s * r * .32, y - r * .22], [x + s * r * .14, y - r * .1]], 8, K.cream); line(c, [[x - r * .3, y + r * .22], [x, y + r * .4], [x + r * .3, y + r * .22]], 8, K.cream); }
}
function banana(c, x, y, s, t, seed = 0) { // khóm chuối
  at(c, x, y, { s }, c => {
    limb(c, [[0, 0], [-6, -170], [4, -330]], 48, K.greenL, 8); for (let i = 0; i < 4; i++) line(c, [[-22, -40 - i * 66], [4, -56 - i * 66], [24, -36 - i * 66]], 5);
    [[-1.25, 250], [1.2, 260], [-.62, 300], [.6, 290], [0, 270]].forEach(([a, l], i) => at(c, 2, -326, { r: a + sin(t * 1.1 + i + seed) * .045 }, c => {
      P(c, i % 2 ? K.green : K.teal, 8, c => { c.moveTo(0, 0); c.bezierCurveTo(-74, -l * .3, -56, -l * .85, 0, -l); c.bezierCurveTo(56, -l * .85, 74, -l * .3, 0, 0); });
      line(c, [[0, 0], [0, -l + 22]], 6); for (let k = 1; k < 6; k++) for (const s of [-1, 1]) line(c, [[0, -l * k / 7], [s * 34, -l * k / 7 - 26]], 4);
    }));
  });
}
function bamboo(c, x, y, s, t, n = 5) {
  at(c, x, y, { s }, c => { for (let i = 0; i < n; i++) {
    const bx = (i - n / 2) * 44, b = (i - n / 2) * 26 + sin(t * .9 + i) * 9, h = 520 + rnd(i) * 160;
    limb(c, [[bx, 0], [bx + b * .3, -h * .5], [bx + b * 1.6, -h]], 20, i % 2 ? K.green : K.greenL, 6);
    for (let k = 1; k < 6; k++) { const u = k / 6, px = bx + b * 1.6 * u * u + b * .1, py = -h * u; line(c, [[px - 13, py], [px + 13, py]], 6); if (k > 2) for (const q of [-1, 1]) at(c, px, py, { r: q * 1.1 + sin(t * 1.4 + i + k) * .08 }, c => P(c, K.teal, 5, c => { c.moveTo(0, 0); c.quadraticCurveTo(-17, -46, 0, -96); c.quadraticCurveTo(17, -46, 0, 0); })); }
  } });
}
function treeTrunk(c, x, y) {
  at(c, x, y, c => {
    P(c, K.brown, 9, c => blob(c, [[-170, 14], [-96, -40], [-82, -260], [-104, -560], [-60, -760], [60, -760], [100, -560], [80, -260], [92, -40], [176, 14], [60, 2], [0, 20], [-70, 2]], 1 / 7));
    for (const p of [[[-50, -90], [-40, -260], [-58, -440]], [[8, -150], [14, -330], [0, -560]], [[48, -70], [44, -220], [60, -420]]]) line(c, p, 6);
    P(c, K.brownD, 6, ell(20, -470, 17, 30));
  });
}
function treeTop(c, x, y, t) {
  at(c, x, y, c => {
    const pf = [[-300, -640], [-190, -860], [20, -960], [230, -850], [310, -650], [150, -560], [-150, -560]];
    P(c, K.tealD, 9, c => { for (const [a, b] of pf) { c.moveTo(a + 165, b); c.ellipse(a, b, 165, 135, 0, 0, TAU); } });
    P(c, K.teal, 0, c => { for (const [a, b] of pf) { c.moveTo(a + 158, b); c.ellipse(a, b - 8, 156, 124, 0, 0, TAU); } c.moveTo(200, -720); c.ellipse(0, -720, 260, 170, 0, 0, TAU); });
    for (let i = 0; i < 95; i++) { const a = -390 + rnd(i) * 780, b = -930 + rnd(i + .4) * 420, q = ((a / 400) ** 2 + ((b + 720) / 260) ** 2); if (q < .95) { const w = sin(t * 1.5 + i) * 3; line(c, [[a - 24, b + w], [a, b + 17 + w], [a + 24, b + w]], 6, i % 4 ? K.tealD : K.greenL); } }
  });
}
function rock(c, x, y, s = 1) { at(c, x, y, { s }, c => { P(c, '#b8b0a0', 9, c => blob(c, [[-112, 8], [-104, -56], [-50, -104], [24, -112], [88, -70], [116, 6], [0, 18]])); line(c, [[-60, -70], [-20, -84], [16, -78]], 6); line(c, [[20, -40], [56, -30], [70, -6]], 6); P(c, K.greenL, 0, ell(-70, -2, 30, 10)); }); }
function tuft(c, x, y, s, t, col = K.green, lw = 5) { at(c, x, y, { s }, c => { for (let i = -3; i <= 3; i++) P(c, i % 2 ? col : K.greenD, lw, c => wedge(c, i * 9, 4, i * 24 + sin(t * 2 + x * .01 + i * .3) * 9, -84 + abs(i) * 13, 19, i * 3)); }); }
function bush(c, x, y, s, t) { at(c, x, y, { s }, c => { P(c, K.tealD, 9, c => blob(c, [[-230, 20], [-226, -70], [-150, -140], [-76, -120], [0, -178], [84, -126], [160, -146], [226, -66], [230, 20]], 1 / 5)); for (let i = 0; i < 13; i++) { const a = -180 + (i % 7) * 60 + (i > 6 ? 28 : 0), b = i > 6 ? -28 : -78; line(c, [[a - 20, b], [a, b + 16], [a + 20, b]], 6, K.green); } }); }

// Cánh đồng cạnh rừng. o.warm: hoàng hôn; o.fg: vẽ lớp trước
function field(c, v, t, o = {}) {
  c.fillStyle = o.warm ? '#f2b46a' : '#f6dfae'; c.fillRect(0, 0, W, H);
  cam(c, v, .15, c => { const x = v.x * .15; sun(c, x + (o.sx ?? 250), o.sy ?? 330, 86, t, true); });
  cam(c, v, .3, c => { const x = v.x * .3; for (let i = -1; i < 4; i++) cloud(c, x - 900 + i * 560 + ((t * 9 + i * 140) % 560), 250 + (i & 1) * 190, .95 + (i & 1) * .3, o.warm ? '#fbe0b0' : K.white); });
  cam(c, v, .5, c => { for (let i = -3; i < 7; i++) P(c, i & 1 ? '#8fae96' : '#a9bd93', 8, c => { const x = i * 330; c.moveTo(x - 330, 900); c.quadraticCurveTo(x - 60, 420 + (i & 1) * 90, x + 330, 900); }); });
  cam(c, v, .75, c => { for (let i = -8; i < 26; i++) { const x = i * 118, y = 850, r = 74 + rnd(i) * 40; P(c, i & 1 ? K.teal : K.tealD, 7, c => { c.moveTo(x - r, y + 40); c.quadraticCurveTo(x - r, y - r * 1.7, x, y - r * 1.8); c.quadraticCurveTo(x + r, y - r * 1.7, x + r, y + 40); }); line(c, [[x - 22, y - r], [x, y - r + 16], [x + 22, y - r]], 5, K.green); } });
  cam(c, v, 1, c => {
    P(c, K.greenL, 8, c => c.rect(-2600, 862, 7000, 2400));
    for (let r = 0; r < 4; r++) for (let i = -26; i < 52; i++) { const x = i * 78 + (r & 1) * 39, y = 902 + r * 52; if (abs(x - v.x) < 760 / v.z) line(c, [[x - 15, y - 15], [x, y + 6], [x + 15, y - 15]], 5, K.greenD); }
    P(c, K.soil, 8, c => c.rect(-2600, 1096, 7000, 262));
    for (let r = 0; r < 5; r++) for (let i = -14; i < 30; i++) { const x = i * 150 + r * 57; if (abs(x - v.x) < 800 / v.z) line(c, [[x, 1130 + r * 46], [x + 46, 1122 + r * 46], [x + 92, 1132 + r * 46]], 6, K.soilD); }
    if (!o.noTree) { bamboo(c, 2150, 1100, 1.05, t); banana(c, -170, 1110, 1.05, t); banana(c, 2450, 1120, .9, t, 2); treeTrunk(c, 1500, 1200); treeTop(c, 1500, 1200, t); }
  });
}
function fieldFg(c, v, t) { cam(c, v, 1, c => {
  P(c, K.green, 8, c => c.rect(-2600, 1420, 7000, 1500));
  for (let r = 0; r < 9; r++) for (let i = -22; i < 44; i++) { const x = i * 150 + (r & 1) * 75, y = 1446 + r * 132; if (abs(x - v.x) < 720 / v.z) tuft(c, x, y, r ? 1 : 1.15, t, r & 1 ? K.greenL : '#93ad48', r ? 0 : 5); }
}); }

function leaf(c, x, y, r, l, col, w = .3) { at(c, x, y, { r }, c => { P(c, col, 8, c => { c.moveTo(0, 0); c.bezierCurveTo(-l * w, -l * .3, -l * w * .8, -l * .8, 0, -l); c.bezierCurveTo(l * w * .8, -l * .8, l * w, -l * .3, 0, 0); }); line(c, [[0, 0], [0, -l * .9]], 6); for (let k = 2; k < 7; k++) for (const s of [-1, 1]) line(c, [[0, -l * k / 8], [s * l * w * .5, -l * k / 8 - l * .09]], 4); }); }
function forest(c, v, t, o = {}) {
  c.fillStyle = o.night ? '#1b3d47' : '#7fa07a'; c.fillRect(0, 0, W, H);
  c.fillStyle = o.night ? 'rgba(252,239,208,.12)' : 'rgba(252,239,208,.42)'; for (let i = 0; i < 4; i++) { c.beginPath(); const x = 120 + i * 270 + sin(t * .4 + i) * 20; c.moveTo(x, -20); c.lineTo(x + 90, -20); c.lineTo(x - 190, 1400); c.lineTo(x - 370, 1400); c.fill(); }
  const tr = (par, w, col, y, seed) => cam(c, v, par, c => { const b = Math.floor((v.x * par - 900) / 260); for (let i = b; i < b + 9; i++) { const x = i * 260 + rnd(i + seed) * 120, k = w * (.8 + rnd(i * 3 + seed) * .5); P(c, col, 8, c => { c.moveTo(x - k, y); c.quadraticCurveTo(x - k * .5, y - 300, x - k * .7, -700); c.lineTo(x + k * .7, -700); c.quadraticCurveTo(x + k * .5, y - 300, x + k, y); c.closePath(); }); for (let q = 0; q < 5; q++) line(c, [[x - k * .3, y - 200 - q * 190], [x, y - 186 - q * 190], [x + k * .24, y - 204 - q * 190]], 5); } });
  tr(.35, 38, o.night ? '#27525a' : '#5f8a6c', 1080, 1); tr(.65, 60, o.night ? '#1d4a45' : K.teal, 1130, 5);
  cam(c, v, .65, c => { const b = Math.floor((v.x * .65 - 900) / 190); for (let i = b; i < b + 11; i++) for (const k of [-.6, 0, .6]) leaf(c, i * 190, 1160, k + sin(t + i) * .04, 190 + rnd(i) * 70, i & 1 ? K.green : K.tealD, .26); });
  cam(c, v, 1, c => { P(c, o.night ? '#3f6b45' : K.greenL, 8, c => c.rect(v.x - 2000, 1120, 4000, 2000)); const b = Math.floor((v.x - 900) / 130); for (let r = 0; r < 3; r++) for (let i = b; i < b + 15; i++) line(c, [[i * 130 + r * 44, 1160 + r * 60], [i * 130 + 22 + r * 44, 1174 + r * 60], [i * 130 + 44 + r * 44, 1160 + r * 60]], 6, K.greenD); });
}
function forestFg(c, v, t, o = {}) {
  cam(c, v, 1, c => { P(c, o.night ? '#27523f' : K.green, 8, c => c.rect(v.x - 2000, 1420, 4000, 2000)); const b = Math.floor((v.x - 900) / 110); for (let r = 0; r < 7; r++) for (let i = b; i < b + 18; i++) tuft(c, i * 110 + (r & 1) * 55, 1450 + r * 140, 1.15, t, r & 1 ? K.teal : o.night ? K.greenD : K.greenL, r ? 0 : 5); });
  const sw = sin(t * .8) * .03; // khung lá trên cùng
  [[-30, -30, 2.5, 380], [90, -50, 2.95, 330], [1110, -30, -2.5, 380], [980, -60, -2.95, 340], [-40, 230, 1.9, 270], [1120, 220, -1.9, 270]].forEach(([x, y, r, l], i) => leaf(c, x, y, r + sw * (i & 1 ? 1 : -1), l, i & 1 ? K.teal : K.tealD, .28));
}
function rays(c, a, b, t, x = 540, y = 860, n = 14) {
  c.fillStyle = a; c.fillRect(0, 0, W, H); c.fillStyle = b;
  for (let i = 0; i < n; i++) { const q = t * .14 + i * TAU / n; c.beginPath(); c.moveTo(x, y); c.lineTo(x + cos(q) * 2200, y + sin(q) * 2200); c.lineTo(x + cos(q + PI / n) * 2200, y + sin(q + PI / n) * 2200); c.fill(); }
}

// ---------- đạo cụ & hiệu ứng ----------
function flame(c, x, y, h, t, seed = 0) {
  for (const [col, k, lw] of [[K.red, 1, 7], ['#ef7d2a', .7, 0], [K.yellow, .42, 0]]) {
    const hh = h * k * (1 + sin(t * 13 + seed * 5) * .12), w = h * .33 * k, s = sin(t * 9 + seed * 3) * h * .13 * k;
    P(c, col, lw, c => { c.moveTo(x, y); c.bezierCurveTo(x - w * 1.5, y - hh * .1, x - w * .9 + s * .4, y - hh * .55, x + s, y - hh); c.bezierCurveTo(x + w * .5 + s * .3, y - hh * .62, x + w * 1.5, y - hh * .2, x, y); });
  }
}
function fire(c, x, y, w, h, t, n = 7, a = 1) { for (let i = 0; i < n; i++) { const u = n > 1 ? i / (n - 1) - .5 : 0; flame(c, x + u * w, y + (i & 1) * 14, h * a * (.65 + rnd(i + .3) * .5) * (1 - abs(u) * .35), t + i * .37, i); } }
function smoke(c, x, y, t, n = 6, col = '#cfc5b2', rise = 420, spread = 90) { for (let i = 0; i < n; i++) { const u = (t * .45 + i / n) % 1; c.save(); c.globalAlpha *= min(1, (1 - u) * 2.2); P(c, col, 6, ell(x + sin(u * 5 + i * 2) * spread * u, y - u * rise, 22 + u * 62)); c.restore(); } }
function puff(c, x, y, u, s = 1, n = 7) { if (u <= 0 || u >= 1) return; for (let i = 0; i < n; i++) { const a = PI + (i / (n - 1)) * PI, d = eo(u) * 170 * s; P(c, K.cream, 6, ell(x + cos(a) * d, y + sin(a) * d * .4, (18 + rnd(i) * 20) * s * (1 - u))); } }
function star(c, x, y, r, col = K.yellow, rot = 0, n = 5, k = .45, lw = 7) { at(c, x, y, { r: rot }, c => P(c, col, lw, c => { for (let i = 0; i < n * 2; i++) { const a = i * PI / n - PI / 2, q = i & 1 ? r * k : r; c[i ? 'lineTo' : 'moveTo'](cos(a) * q, sin(a) * q); } c.closePath(); })); }
function sweat(c, x, y, s = 1) { at(c, x, y, { s }, c => P(c, '#9fd0d6', 6, c => { c.moveTo(0, -30); c.bezierCurveTo(8, -10, 20, 0, 0, 16); c.bezierCurveTo(-20, 0, -8, -10, 0, -30); })); }
function boom(c, s, x, y, size, u, o = {}) { if (u <= 0) return; const k = back(min(1, u * 1)); at(c, x, y, { s: k, r: o.r || -.08 }, c => { if (o.burst) star(c, 0, -size * .34, size * o.burst, o.bc || K.yellow, 0, 14, .74, 10); text(c, s, 0, 0, size, { maxW: o.maxW, fill: o.fill || K.red, stroke: size * .2, sc: o.sc || K.white }); }); }
function rope(c, p, w = 20) { limb(c, p, w, '#d9b36a', 6); c.save(); c.setLineDash([5, 13]); line(c, p, w * .8, '#8f6a30'); c.restore(); }
function bubble(c, x, y, rx, ry, u, tx, ty) { if (u <= 0) return; const k = back(u); [.35, .62, .86].forEach((q, i) => { if (u > .1 * i) P(c, K.white, 7, ell(lerp(tx, x, q * .7), lerp(ty, y, q * .7), 12 + i * 9)); }); at(c, x, y, { s: k }, c => { P(c, K.white, 9, c => { for (let i = 0; i < 9; i++) { const a = i * TAU / 9, q = cos(a) * rx * .72, w = sin(a) * ry * .68; c.moveTo(q + rx * .36, w); c.ellipse(q, w, rx * .36, ry * .4, 0, 0, TAU); } }); P(c, K.white, 0, ell(0, 0, rx * .92, ry * .88)); }); }
function fish(c, x, y, s, t) { at(c, x, y, { s, r: sin(t * 5) * .09 }, c => {
  P(c, K.yellow, 7, c => { c.moveTo(-90, 0); c.quadraticCurveTo(-150, -70, -176, -62); c.quadraticCurveTo(-142, 0, -176, 62); c.quadraticCurveTo(-150, 70, -90, 0); }); P(c, K.yellow, 7, c => { c.moveTo(-40, -52); c.quadraticCurveTo(10, -120, 56, -46); });
  P(c, K.red, 8, c => { c.moveTo(-104, 0); c.bezierCurveTo(-40, -92, 80, -80, 128, 0); c.bezierCurveTo(80, 80, -40, 92, -104, 0); });
  for (let i = 0; i < 4; i++) for (let j = -1; j < 2; j++) { c.beginPath(); c.arc(-56 + i * 32, j * 27 + (i & 1) * 6, 15, -1.2, 1.2); c.strokeStyle = K.cream; c.lineWidth = 5; c.stroke(); }
  P(c, K.white, 6, ell(88, -14, 14)); P(c, K.ink, 0, ell(91, -13, 6)); }); }
function bananaFruit(c, x, y, s, r = 0) { at(c, x, y, { s, r }, c => { for (const k of [-1, 0, 1]) at(c, 0, -60, { r: k * .42 }, c => { P(c, K.yellow, 8, c => { c.moveTo(-14, 0); c.bezierCurveTo(-56, 50, -46, 130, 16, 168); c.lineTo(34, 156); c.bezierCurveTo(16, 116, 16, 50, 14, 0); c.closePath(); }); P(c, K.ink, 0, ell(26, 163, 11)); }); P(c, K.brown, 7, c => c.roundRect(-19, -90, 38, 42, 8)); }); }
function lamp(c, x, y, s, t) { at(c, x, y, { s }, c => { // đèn dầu: ý tưởng loé lên
  for (let i = 0; i < 10; i++) at(c, 0, -40, { r: i * TAU / 10 + t * .5 }, c => line(c, [[0, -112], [0, -142 - sin(t * 8 + i) * 9]], 11, K.yellow));
  P(c, 'rgba(255,246,214,.92)', 7, c => blob(c, [[-22, -112], [22, -112], [46, -56], [26, -4], [-26, -4], [-46, -56]])); flame(c, 0, -6, 76, t); P(c, K.teal, 8, c => blob(c, [[-30, -4], [30, -4], [56, 34], [38, 62], [-38, 62], [-56, 34]])); P(c, K.red, 7, c => c.roundRect(-50, 60, 100, 18, 6)); }); }
function straw(c, x, y, s) { at(c, x, y, { s }, c => { P(c, '#e3bb55', 8, c => blob(c, [[-150, 6], [-130, -54], [-60, -92], [20, -98], [96, -76], [146, -30], [150, 6]])); for (let i = 0; i < 22; i++) { const a = -130 + rnd(i) * 250, b = -12 - rnd(i + .4) * 58; line(c, [[a, b], [a + 30, b - 14 + rnd(i + .7) * 26]], 5, i % 3 ? '#b0812c' : K.ink); } }); }
function tooth(c, x, y, r, s = 1) { at(c, x, y, { r, s }, c => { P(c, K.white, 7, c => { c.moveTo(-20, -24); c.quadraticCurveTo(0, -32, 20, -24); c.lineTo(17, 26); c.quadraticCurveTo(8, 8, 0, 10); c.quadraticCurveTo(-8, 8, -17, 26); c.closePath(); }); }); }
function plow(c, x0, y0, x1, y1) { // từ tay bác tới vai trâu
  limb(c, [[x0, y0], [x0 + 50, y0 + 90], [x0 + 92, G - 6]], 19, K.brown, 6); limb(c, [[x0 + 74, G - 74], [(x0 + x1) / 2 + 30, G - 118], [x1, y1]], 16, K.brown, 6);
  P(c, '#aeb4b5', 7, c => { c.moveTo(x0 + 66, G - 34); c.lineTo(x0 + 176, G + 14); c.lineTo(x0 + 82, G + 22); c.closePath(); });
}
function seal(c, x, y, s, l1, l2) { at(c, x, y, { s, r: .05 }, c => { P(c, K.red, 0, c => c.roundRect(-92, -92, 184, 184, 16)); c.strokeStyle = K.cream; c.lineWidth = 6; c.strokeRect(-78, -78, 156, 156); text(c, l1, 0, -8, 54, { maxW: 126, fill: K.cream, stroke: 0 }); text(c, l2, 0, 52, 54, { maxW: 126, fill: K.cream, stroke: 0 }); }); }
module.exports = { G, cam, cloud, sun, field, fieldFg, forest, forestFg, rays, treeTrunk, treeTop, rock, bush, tuft, flame, fire, smoke, puff, star, sweat, boom, rope, bubble, fish, bananaFruit, lamp, straw, tooth, plow, seal, banana, bamboo, leaf };

// Bộ vẽ người que: nét tay run run, khớp tay chân dẻo, mặt mũi bựa.
const path = require('path');
const { createCanvas, GlobalFonts } = require('@napi-rs/canvas');
const FD = path.join(__dirname, 'fonts');
GlobalFonts.registerFromPath(path.join(FD, 'Bangers-Regular.ttf'), 'Bangers');
GlobalFonts.registerFromPath(path.join(FD, 'Mali-Bold.ttf'), 'Mali');
GlobalFonts.registerFromPath(path.join(FD, 'PatrickHand-Regular.ttf'), 'Patrick');

const W = 1920, H = 1080, INK = '#1b1a1f';
const G = { ctx: null, t: 0, boil: 0, n: 0 };
const hash = (a) => { const x = Math.sin(a * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const jit = (amt) => (hash((G.n++) * 1.37 + G.boil * 91.7) - 0.5) * 2 * amt;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const lerp = (a, b, k) => a + (b - a) * k;
const seg = (t, a, b) => clamp((t - a) / (b - a));
const ease = (k) => k * k * (3 - 2 * k);
const out = (k) => 1 - Math.pow(1 - k, 3);
const back = (k) => { const c = 1.9; return k <= 0 ? 0 : k >= 1 ? 1 : 1 + (c + 1) * Math.pow(k - 1, 3) + c * Math.pow(k - 1, 2); };
const bounce = (k) => { const n = 7.5625, d = 2.75; if (k < 1 / d) return n * k * k; if (k < 2 / d) return n * (k -= 1.5 / d) * k + .75; if (k < 2.5 / d) return n * (k -= 2.25 / d) * k + .9375; return n * (k -= 2.625 / d) * k + .984375; };
const sin = (f, ph = 0) => Math.sin(G.t * f * Math.PI * 2 + ph);

function begin(ctx, t) { G.ctx = ctx; G.t = t; G.boil = Math.floor(t * 8) % 5; G.n = 0; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; }

function paint(o) {
  const c = G.ctx;
  if (o.fill) { c.fillStyle = o.fill; c.fill(); }
  if (o.stroke !== null) { c.strokeStyle = o.stroke || INK; c.lineWidth = o.lw || 7; c.stroke(); }
}
// đường cong mượt qua các điểm, mỗi điểm rung nhẹ
function curve(pts, o = {}) {
  const c = G.ctx, j = o.j ?? 2, p = pts.map(([x, y]) => [x + jit(j), y + jit(j)]);
  c.beginPath();
  if (o.close) {
    const m = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; const n = p.length; const s = m(p[n - 1], p[0]);
    c.moveTo(s[0], s[1]);
    for (let i = 0; i < n; i++) { const e = m(p[i], p[(i + 1) % n]); c.quadraticCurveTo(p[i][0], p[i][1], e[0], e[1]); }
    c.closePath();
  } else {
    c.moveTo(p[0][0], p[0][1]);
    for (let i = 1; i < p.length - 1; i++) { const l = i === p.length - 2; const e = l ? p[i + 1] : [(p[i][0] + p[i + 1][0]) / 2, (p[i][1] + p[i + 1][1]) / 2]; c.quadraticCurveTo(p[i][0], p[i][1], e[0], e[1]); }
    if (p.length === 2) c.lineTo(p[1][0], p[1][1]);
  }
  paint(o);
}
function poly(pts, o = {}) {
  const c = G.ctx, j = o.j ?? 2.4, q = [], n = pts.length, close = o.close !== false;
  for (let i = 0; i < (close ? n : n - 1); i++) {
    const a = pts[i], b = pts[(i + 1) % n], d = Math.hypot(b[0] - a[0], b[1] - a[1]), k = Math.min(12, Math.max(1, Math.round(d / 110)));
    for (let s = 0; s < k; s++) q.push([lerp(a[0], b[0], s / k), lerp(a[1], b[1], s / k)]);
  }
  if (!close) q.push(pts[n - 1]);
  c.beginPath(); q.forEach(([x, y], i) => i ? c.lineTo(x + jit(j), y + jit(j)) : c.moveTo(x + jit(j), y + jit(j)));
  if (close) c.closePath(); paint(o);
}
const line = (a, b, c, d, o = {}) => poly([[a, b], [c, d]], { ...o, close: false, fill: null });
const rect = (x, y, w, h, o) => poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], o);
function oval(x, y, rx, ry = rx, o = {}) {
  const n = Math.max(8, Math.min(18, Math.round(rx / 7))), p = [], f = 1 / Math.cos(Math.PI / n);
  for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; p.push([x + Math.cos(a) * rx * f, y + Math.sin(a) * ry * f]); }
  curve(p, { ...o, close: true, j: o.j ?? Math.min(2, rx * .06) });
}
function at(x, y, r, s, fn) { const c = G.ctx; c.save(); c.translate(x, y); if (r) c.rotate(r); if (Array.isArray(s)) c.scale(s[0], s[1]); else if (s !== 1) c.scale(s, s); fn(); c.restore(); }
function text(s, x, y, o = {}) {
  const c = G.ctx; c.save(); c.translate(x, y); if (o.rot) c.rotate(o.rot); if (o.s != null) c.scale(o.s, o.s);
  let size = o.size || 60; c.textAlign = o.align || 'center'; c.textBaseline = 'middle';
  c.font = `${size}px ${o.font || 'Bangers'}`;
  if (o.max) { const w = c.measureText(s).width; if (w > o.max) c.font = `${size * o.max / w}px ${o.font || 'Bangers'}`; }
  if (o.stroke) { c.strokeStyle = o.stroke; c.lineWidth = o.sw || 14; c.lineJoin = 'round'; c.strokeText(s, 0, 0); }
  c.fillStyle = o.fill || INK; c.fillText(s, 0, 0); c.restore();
}
function bg(col) { G.ctx.fillStyle = col; G.ctx.fillRect(-300, -300, W + 600, H + 600); }
function limb(ax, ay, bx, by, len, bend, lw, col) {
  const d = Math.hypot(bx - ax, by - ay) || 1, h = Math.sqrt(Math.max(0, len * len - d * d / 4)) * bend;
  const mx = (ax + bx) / 2 - (by - ay) / d * h * 1.25, my = (ay + by) / 2 + (bx - ax) / d * h * 1.25;
  curve([[ax, ay], [mx, my], [bx, by]], { lw, stroke: col, j: 1.2 });
}

// ------- MẶT -------
function face(o) {
  const c = G.ctx, m = o.mood || 'ok', talk = o.talk || 0, bl = (o.blink ?? ((G.t + (o.seed || 0) * 1.7) % 3.1 < .12));
  const lx = (o.lookX ?? .3) * 7, ly = (o.lookY ?? 0) * 7;
  const e = m === 'derp' ? [[-22, -10, 24, 26], [24, -4, 16, 17]] : [[-20, -8, 17, 20], [22, -10, 21, 24]];
  if (o.dead) { for (const [x, y] of e) { line(x - 11, y - 11, x + 11, y + 11, { lw: 6 }); line(x + 11, y - 11, x - 11, y + 11, { lw: 6 }); } }
  else e.forEach(([x, y, rx, ry], i) => {
    if (o.patch && i === 1) return;
    let k = m === 'shock' ? 1.25 : m === 'smug' || m === 'sleepy' ? .95 : 1;
    if (bl || m === 'sleep') { curve([[x - rx, y], [x, y + 9], [x + rx, y]], { lw: 5 }); return; }
    oval(x, y, rx * k, ry * k, { fill: o.eyeFill || '#fff', lw: 5 });
    const pr = m === 'shock' ? 4.5 : m === 'derp' ? 6 : 7.5, dx = m === 'derp' ? (i ? 7 : -9) : lx, dy = m === 'derp' ? (i ? 7 : -9) : ly; oval(x + dx, y + dy + 2, pr, pr, { fill: INK, lw: 2 });
    if (m === 'smug' || m === 'sleepy') { c.save(); c.beginPath(); c.ellipse(x, y, rx * k + 7, ry * k + 7, 0, 0, 7); c.clip(); c.fillStyle = o.skin || '#fff'; c.fillRect(x - 40, y - 40, 80, 38); c.restore(); line(x - rx, y - 2, x + rx, y - 2, { lw: 5 }); }
  });
  if (o.patch) { oval(22, -9, 21, 20, { fill: INK, lw: 4 }); line(4, -22, -52, -42, { lw: 5 }); line(38, -20, 58, -34, { lw: 5 }); }
  // lông mày
  const b = { angry: [10, -10], mad: [14, -14], sad: [-10, 10], shock: [-4, -4], smug: [6, 3], ok: [0, -3], happy: [-3, -3], derp: [-9, -6] }[m] || [0, 0];
  if (m !== 'sleep') { const by = m === 'shock' ? -50 : m === 'angry' || m === 'mad' ? -32 : -40, w = o.browW || 7;
    const a = b[0], q = b[0] === -b[1] ? b[0] : -b[1];
    line(-38, by - a * .8, -8, by + a * .8, { lw: w, stroke: o.browC }); line(8, by - 2 + q * .8, 42, by - 2 - q * .8, { lw: w, stroke: o.browC }); }
  // miệng
  const my = o.mouthY ?? 28;
  if (talk > .06) { const h = 4 + talk * 34; oval(4, my + talk * 4, 15 + talk * 11, h, { fill: '#7c1f2b', lw: 5 }); if (h > 13) { c.fillStyle = '#ff8b94'; c.beginPath(); c.ellipse(4, my + h * .5, 11, h * .32, 0, 0, 7); c.fill(); } }
  else switch (o.mouth || m) {
    case 'happy': case 'smile': curve([[-22, my - 6], [4, my + 16], [30, my - 8]], { lw: 6 }); break;
    case 'grin': curve([[-26, my - 8], [30, my - 10], [22, my + 16], [-16, my + 17]], { close: true, fill: '#fff', lw: 6 }); line(-20, my + 3, 26, my + 2, { lw: 3 }); for (const x of [-8, 4, 16]) line(x, my - 7, x, my + 13, { lw: 3 }); break;
    case 'shock': case 'o': oval(4, my + 4, 12, 16, { fill: '#7c1f2b', lw: 5 }); break;
    case 'scream': oval(4, my + 4, 22, 24, { fill: '#7c1f2b', lw: 6 }); break;
    case 'sad': case 'frown': curve([[-18, my + 10], [4, my - 10], [26, my + 10]], { lw: 6 }); break;
    case 'angry': case 'mad': curve([[-20, my + 6], [-8, my - 4], [4, my + 5], [16, my - 4], [28, my + 6]], { lw: 6 }); break;
    case 'derp': case 'tongue': curve([[-22, my - 4], [4, my + 9], [30, my - 6]], { lw: 6 }); curve([[2, my + 4], [0, my + 26 + sin(1.3) * 4], [12, my + 34 + sin(1.3) * 4], [24, my + 24 + sin(1.3) * 4], [22, my + 1]], { fill: '#ff8b94', lw: 5 }); line(12, my + 8, 12, my + 20, { lw: 3 }); break;
    case 'kiss': curve([[-6, my - 12], [14, my - 8], [4, my], [14, my + 8], [-6, my + 13]], { fill: '#ff6b7d', lw: 5 }); break;
    case 'smug': curve([[-14, my + 4], [10, my + 8], [30, my - 8]], { lw: 6 }); break;
    case 'sleep': oval(4, my + 2, 8, 6 + 4 * Math.abs(sin(.5)), { fill: '#7c1f2b', lw: 4 }); break;
    default: line(-10, my, 20, my, { lw: 6 });
  }
  if (o.snot) { const r = 9 + 8 * (1 + sin(.6)); oval(14 + r * .7, 10 + r * .7, r, r, { fill: 'rgba(170,220,120,.85)', lw: 4 }); }
  if (o.butt) { curve([[-22, 40], [-26, 62], [-8, 70], [4, 58], [4, 44]], { fill: o.skin || '#fff', lw: 6 }); curve([[4, 44], [4, 58], [16, 70], [34, 62], [30, 38]], { fill: o.skin || '#fff', lw: 6 }); }
  if (o.sweat) { const k = (G.t * 1.1) % 1; at(-58, -30 + k * 50, .2, 1, () => curve([[0, -14], [9, 6], [0, 13], [-9, 6]], { close: true, fill: '#7fd0f5', lw: 4 })); }
  if (o.tears) for (const x of [-22, 26]) { const k = (G.t * 1.6 + x) % 1; oval(x, 18 + k * 40, 6, 9, { fill: '#7fd0f5', lw: 3 }); }
}

// ------- MŨ / TÓC (gốc = tâm đầu, bán kính 62) -------
const HAT = {
  propeller() { curve([[-60, -22], [-52, -78], [0, -92], [52, -78], [60, -22]], { close: false, fill: '#ffd23f', lw: 7 }); curve([[-22, -26], [-18, -76], [0, -90], [18, -76], [22, -26]], { fill: '#ef4b4b', lw: 5 }); line(-62, -24, 72, -24, { lw: 9 }); line(0, -84, 0, -104, { lw: 6 }); const w = 46 * Math.cos(G.t * 16); curve([[-w, -108], [0, -98], [w, -108], [0, -116]], { close: true, fill: '#4aa8ff', lw: 5 }); },
  laurel() { for (const s of [-1, 1]) for (let i = 0; i < 5; i++) { const a = -Math.PI / 2 + s * (.28 + i * .33); at(Math.cos(a) * 62, Math.sin(a) * 62, a + s * 1.9, 1, () => curve([[-17, 0], [0, -11], [19, 0], [0, 11]], { close: true, fill: '#5bb450', lw: 4 })); } },
  pirate() { curve([[-86, -26], [-62, -66], [-44, -104], [0, -118], [44, -104], [62, -66], [86, -26], [0, -46]], { close: true, fill: '#2b2a33', lw: 6 }); oval(0, -82, 13, 12, { fill: '#fff', lw: 3 }); line(-20, -62, 20, -72, { stroke: '#fff', lw: 6 }); line(-20, -72, 20, -62, { stroke: '#fff', lw: 6 }); },
  bandana() { curve([[-62, -18], [-56, -70], [0, -84], [56, -70], [62, -18], [0, -32]], { close: true, fill: '#e0443e', lw: 6 }); curve([[-58, -24], [-92, -14], [-84, 10], [-62, -14]], { close: true, fill: '#e0443e', lw: 5 }); },
  mitre() { poly([[-48, -36], [-58, -98], [0, -176], [58, -98], [48, -36]], { fill: '#fff6d8', lw: 7 }); rect(-10, -146, 20, 104, { fill: '#e8b730', lw: 4 }); rect(-50, -62, 100, 22, { fill: '#e8b730', lw: 5 }); },
  crown() { poly([[-52, -36], [-62, -104], [-28, -72], [0, -116], [28, -72], [62, -104], [52, -36]], { fill: '#ffce3a', lw: 7 }); oval(0, -58, 9, 9, { fill: '#e0443e', lw: 4 }); },
  mongol() { curve([[-44, -52], [-30, -100], [0, -132], [30, -100], [44, -52]], { fill: '#b5342b', lw: 7 }); curve([[-76, -22], [-72, -60], [0, -72], [72, -60], [76, -22], [0, -36]], { close: true, fill: '#7a5230', lw: 7 }); oval(0, -136, 9, 9, { fill: '#ffce3a', lw: 4 }); },
  turban() { oval(0, -58, 72, 40, { fill: '#f3efe6', lw: 7 }); curve([[-66, -50], [-10, -86], [60, -72]], { lw: 5 }); curve([[-60, -36], [10, -62], [68, -52]], { lw: 5 }); oval(4, -66, 13, 15, { fill: '#35a58c', lw: 5 }); curve([[4, -80], [-6, -120], [18, -134]], { lw: 6, stroke: '#e0443e' }); },
  veil() { /* phần trước khăn của Olga */ poly([[-58, -26], [-50, -52], [0, -66], [50, -52], [58, -26], [0, -40]], { fill: '#ffce3a', lw: 6 }); oval(0, -52, 8, 8, { fill: '#e0443e', lw: 4 }); oval(-28, -46, 5, 5, { fill: '#4aa8ff', lw: 3 }); oval(28, -46, 5, 5, { fill: '#4aa8ff', lw: 3 }); },
  fur() { curve([[-68, -20], [-64, -62], [0, -84], [64, -62], [68, -20], [0, -34]], { close: true, fill: '#a8713e', lw: 7 }); for (let i = -2; i < 3; i++) line(i * 22, -64, i * 22 + 6, -46, { lw: 4 }); },
  nightcap() { curve([[-60, -22], [-40, -80], [40, -96], [98, -50], [104, -10]], { fill: '#8fb8ff', lw: 7 }); line(-62, -24, 60, -26, { lw: 16, stroke: '#fff' }); oval(104, 0, 14, 14, { fill: '#fff', lw: 5 }); },
  helmet() { curve([[-64, -14], [-58, -76], [0, -92], [58, -76], [64, -14]], { fill: '#b9c2cc', lw: 7 }); line(-66, -16, 66, -16, { lw: 9 }); poly([[-4, -90], [-4, -122], [34, -110]], { fill: '#e0443e', lw: 5 }); },
  halo() { const y = -98 + sin(.6) * 5; oval(0, y, 52, 15, { lw: 17 }); oval(0, y, 52, 15, { lw: 8, stroke: '#ffd23f' }); },
  tuft() { for (const a of [-.5, -.1, .35]) { const x = Math.sin(a) * 60, y = -Math.cos(a) * 60; curve([[x, y], [x * 1.3, y - 24], [x * 1.3 + 20, y - 38 + sin(1, a * 9) * 4]], { lw: 6 }); } },
};
const BEARD = {
  black() { curve([[-56, 14], [-40, 62], [4, 92], [44, 60], [58, 10], [30, 14], [4, 10], [-24, 14]], { close: true, fill: '#33291f', lw: 6 }); },
  grey() { curve([[-56, 14], [-34, 74], [4, 118], [40, 72], [58, 10], [30, 14], [4, 10], [-24, 14]], { close: true, fill: '#c9c6c0', lw: 6 }); },
  brown() { curve([[-56, 14], [-46, 66], [-16, 74], [4, 98], [24, 74], [50, 62], [58, 10], [30, 14], [4, 10], [-24, 14]], { close: true, fill: '#9a5b2a', lw: 6 }); },
  stache() { curve([[4, 14], [-20, 8], [-44, 26], [-50, 56], [-34, 32], [4, 24], [42, 32], [56, 56], [52, 24], [28, 8]], { close: true, fill: '#221c18', lw: 5 }); curve([[-8, 50], [4, 84], [16, 50]], { close: true, fill: '#221c18', lw: 5 }); },
  thin() { curve([[4, 12], [-22, 20], [-46, 6]], { lw: 7 }); curve([[4, 12], [30, 20], [54, 6]], { lw: 7 }); poly([[-4, 48], [12, 48], [4, 74]], { fill: INK, lw: 4 }); },
};

// ------- NGƯỜI QUE -------
// gốc (x,y) = điểm giữa hai bàn chân. lh/rh: vị trí bàn tay so với vai. lf/rf: bàn chân so với gốc
function man(o) {
  if (o.dance) { const p = G.t * (o.dance === true ? 2 : o.dance) * 6.283 + (o.seed || 0), q = Math.sin(p), a = Math.abs(Math.cos(p)); o = { ...o, lean: q * .24, headRot: -q * .28, lf: [-34 + q * 10, -Math.max(0, q) * 26], rf: [34 + q * 10, -Math.max(0, -q) * 26], lh: [-74 - q * 14, -40 - q * 62], rh: [74 - q * 14, -40 + q * 62], sy: (o.sy || 1) * (.94 + .08 * a), sx: (o.sx || 1) * (1.05 - .06 * a) }; }
  else if (o.talk > .05) o = { ...o, sy: (o.sy || 1) * (1 + o.talk * .07), sx: (o.sx || 1) * (1 - o.talk * .04) }; // nói là người nảy tưng tưng
  const c = G.ctx, s = o.s || 1, col = o.col || INK, lw = 11;
  c.save(); c.translate(o.x, o.y); if (o.rot) { c.translate(0, -(o.pivot ?? 120)); c.rotate(o.rot); c.translate(0, (o.pivot ?? 120)); }
  c.scale(s * (o.flip ? -1 : 1) * (o.sx || 1), s * (o.sy || 1));
  const breathe = Math.sin(G.t * 3 + (o.seed || 0)) * 2, legs = o.legs ?? 100, sit = o.sit;
  let lf = o.lf || [-30, 0], rf = o.rf || [30, 0], bob = 0;
  if (o.walk != null) { const p = o.walk * Math.PI * 2, st = o.stride || 48; lf = [Math.sin(p) * st, -Math.max(0, Math.cos(p)) * 30]; rf = [-Math.sin(p) * st, -Math.max(0, -Math.cos(p)) * 30]; bob = -Math.abs(Math.sin(p)) * 8 + 4; }
  const hip = [0, -(sit ? 58 : legs) + bob], lean = o.lean || 0, tl = 98;
  const neck = [hip[0] + Math.sin(lean) * tl, hip[1] - Math.cos(lean) * tl + breathe];
  const head = [neck[0] + Math.sin(lean) * 46, neck[1] - 52];
  const sh = [neck[0] - Math.sin(lean) * 14, neck[1] + 18];
  // áo choàng / tóc phía sau
  if (o.cape) { const w = sin(.7) * 10; curve([[neck[0] - 22, neck[1] + 4], [-70 + w, -90], [-92 + w, -14], [70 + w * .5, -12], [56, -90], [neck[0] + 22, neck[1] + 4]], { close: true, fill: o.cape, lw: 6 }); }
  if (o.hair === 'long') at(head[0], head[1], o.headRot || 0, 1, () => { const w = sin(.6) * 7; curve([[-50, -44], [0, -78], [50, -44], [76, 10], [82 + w, 92], [40 + w, 112], [-44 + w, 116], [-84 + w, 90], [-76, 10]], { close: true, fill: o.hairC || '#c2571f', lw: 7 }); });
  if (o.hat === 'veil') at(head[0], head[1], o.headRot || 0, 1, () => { const w = sin(.6) * 5; curve([[-46, -52], [0, -80], [46, -52], [80, 20], [92 + w, 128], [-92 + w, 128], [-80, 20]], { close: true, fill: o.veilC || '#f7f3ea', lw: 7 }); });
  // chân
  const lb = o.legBend || [.35, -.35];
  if (sit) { lf = o.lf || [44, 0]; rf = o.rf || [70, 0]; limb(hip[0], hip[1], lf[0], lf[1], 58, -.9, lw, col); limb(hip[0], hip[1], rf[0], rf[1], 62, -.9, lw, col); }
  else { limb(hip[0], hip[1], lf[0], lf[1], legs * .52, lb[0], lw, col); limb(hip[0], hip[1], rf[0], rf[1], legs * .52, lb[1], lw, col); }
  for (const f of [lf, rf]) oval(f[0] + 9, f[1] - 3, 19, 10, { fill: o.shoe || col, lw: 4 });
  // thân
  line(hip[0], hip[1], neck[0], neck[1], { lw, stroke: col, j: 1 });
  if (o.robe) poly([[neck[0] - 20, neck[1] + 6], [neck[0] + 20, neck[1] + 6], [hip[0] + 40, hip[1] + 14], [hip[0] + 58, -14], [hip[0] - 58, -14], [hip[0] - 40, hip[1] + 14]], { fill: o.robe, lw: 7, j: 1.6 });
  if (o.tunic) poly([[neck[0] - 24, neck[1] + 6], [neck[0] + 24, neck[1] + 6], [hip[0] + 40, hip[1] + 26], [hip[0] - 40, hip[1] + 26]], { fill: o.tunic, lw: 7, j: 1.6 });
  if (o.stripes) { for (let i = 0; i < 3; i++) { const k = .25 + i * .28; line(lerp(neck[0], hip[0], k) - 22 - i * 4, lerp(neck[1], hip[1], k), lerp(neck[0], hip[0], k) + 22 + i * 4, lerp(neck[1], hip[1], k), { lw: 9, stroke: o.stripes }); } }
  if (o.sash) line(neck[0] - 20, neck[1] + 10, hip[0] + 36, hip[1] + 20, { lw: 17, stroke: o.sash });
  if (o.belt) line(hip[0] - 34, hip[1] - 4, hip[0] + 34, hip[1] - 4, { lw: 12, stroke: o.belt });
  if (o.behindArms) o.behindArms({ sh, head, hip, neck });
  // đầu
  if (!o.noHead) at(head[0], head[1], (o.headRot || 0) + (o.talk || 0) * .1 * Math.sin(G.t * 21), 1, () => {
    oval(0, 0, 60, 60, { fill: o.skin || '#fff', lw: 8 });
    if (o.beard) BEARD[o.beard]();
    face(o);
    if (o.hair === 'long') curve([[-60, 4], [-48, -46], [0, -66], [48, -46], [60, 2], [30, -40], [-10, -46]], { close: true, fill: o.hairC || '#c2571f', lw: 6 });
    for (const h of [].concat(o.hat || [])) HAT[h] && HAT[h]();
    if (o.bandage) { line(-54, -26, 50, -36, { lw: 19 }); line(-52, -27, 48, -36, { lw: 12, stroke: '#fff' }); at(-34, 30, .6, 1, () => { rect(-16, -6, 32, 12, { fill: '#f3c9a0', lw: 4 }); }); }
    if (o.onHead) o.onHead();
  });
  if (o.bow) { const y = neck[1] + 12; poly([[neck[0], y], [neck[0] - 28, y - 16], [neck[0] - 28, y + 16]], { fill: '#e0443e', lw: 5 }); poly([[neck[0], y], [neck[0] + 28, y - 16], [neck[0] + 28, y + 16]], { fill: '#e0443e', lw: 5 }); oval(neck[0], y, 7, 7, { fill: '#e0443e', lw: 4 }); }
  // tay
  const lh = o.lh || [-52, 70 + breathe], rh = o.rh || [52, 70 + breathe], ab = o.armBend || [.8, -.8];
  const arm = (h, b, prop) => { const hx = sh[0] + h[0], hy = sh[1] + h[1]; limb(sh[0], sh[1], hx, hy, 52, b, lw, o.armC || col); if (prop) at(hx, hy, 0, 1, prop); oval(hx, hy, 11, 11, { fill: o.skin || '#fff', lw: 6 }); };
  arm(lh, ab[0], o.lp); arm(rh, ab[1], o.rp);
  if (o.over) o.over({ sh, head, hip, neck });
  c.restore();
}

// ------- ĐẠO CỤ -------
const P = {
  note: (s, col = '#fff7a8') => () => { poly([[-36, -50], [40, -44], [36, 36], [-40, 30]], { fill: col, lw: 5 }); s && text(s, 0, -8, { size: 26, font: 'Patrick', rot: .06, max: 66 }); },
  sword: (r = -.5) => () => at(0, 0, r, 1, () => { poly([[-6, -14], [6, -14], [5, -128], [0, -146], [-5, -128]], { fill: '#dfe6ec', lw: 5 }); line(-22, -14, 22, -14, { lw: 10, stroke: '#b9802f' }); line(0, -12, 0, 18, { lw: 9 }); }),
  gavel: (r = 0) => () => at(0, 0, r, 1, () => { line(0, 10, 0, -88, { lw: 10, stroke: '#7a4a1e' }); rect(-38, -122, 76, 40, { fill: '#a8672c', lw: 6 }); }),
  shovel: (r = .4) => () => at(0, 0, r, 1, () => { line(0, -90, 0, 70, { lw: 10, stroke: '#8a5a2b' }); curve([[-26, 66], [26, 66], [22, 112], [0, 132], [-22, 112]], { close: true, fill: '#aeb7c0', lw: 6 }); }),
  scroll: () => { rect(-34, -56, 78, 92, { fill: '#fbeebf', lw: 5 }); for (let i = 0; i < 4; i++) line(-20, -38 + i * 18, 30, -38 + i * 18, { lw: 3 }); },
  cup: () => { poly([[-20, -40], [24, -40], [18, 8], [-14, 8]], { fill: '#c98b3b', lw: 5 }); oval(2, -42, 22, 7, { fill: '#fff', lw: 4 }); },
  tea: () => { poly([[-22, -26], [24, -26], [14, 8], [-12, 8]], { fill: '#fff', lw: 5 }); for (const x of [-6, 8]) curve([[x, -36], [x + 7, -48], [x - 4, -60 + sin(1, x) * 4]], { lw: 4, stroke: '#9aa' }); },
  razor: () => { rect(-6, -10, 12, 44, { fill: '#8a5a2b', lw: 4 }); poly([[-10, -12], [44, -26], [46, -8], [-8, 0]], { fill: '#dfe6ec', lw: 4 }); },
  brush: () => { line(0, 40, 0, -40, { lw: 9, stroke: '#a8672c' }); rect(-22, -78, 44, 40, { fill: '#2b2a33', lw: 5 }); },
  torch: () => { line(0, 34, 0, -34, { lw: 12, stroke: '#7a4a1e' }); at(0, -30, 0, .75, () => fire()); },
  mic: () => { line(0, 20, 0, -18, { lw: 9 }); oval(0, -32, 15, 17, { fill: '#888', lw: 5 }); },
};
function fire(col) { const w = (p) => Math.sin(G.t * 14 + p) * 7; curve([[-34, 0], [-42 + w(0), -40], [-22, -46], [-14 + w(1), -96], [6, -62], [22 + w(2), -84], [28, -44], [42 + w(3), -36], [34, 0]], { close: true, fill: '#ff7a2f', lw: 6 }); curve([[-18, 0], [-20, -26], [0 + w(4) * .7, -52], [20, -24], [18, 0]], { close: true, fill: '#ffd23f', lw: 0.01, stroke: null }); }
function sun(x, y, r = 80, m = 'happy') { for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283 + G.t * .25; line(x + Math.cos(a) * r * 1.22, y + Math.sin(a) * r * 1.22, x + Math.cos(a) * r * 1.55, y + Math.sin(a) * r * 1.55, { lw: 10, stroke: '#f2a51f' }); } oval(x, y, r, r, { fill: '#ffd23f', lw: 7 }); at(x, y + 4, 0, r / 66, () => face({ mood: m, seed: 3, lookX: -.8, lookY: .7, eyeFill: '#fff', skin: '#ffd23f' })); }
function cloud(x, y, s = 1, col = '#fff') { at(x, y, 0, s, () => curve([[-100, 20], [-104, -22], [-56, -40], [-20, -72], [36, -58], [66, -34], [106, -22], [102, 22], [0, 30]], { close: true, fill: col, lw: 6 / s })); }
function sea(y, col = '#3b9fd6', amp = 14, sp = .35, ph = 0) { const p = [[-250, H + 200]]; for (let x = -250; x <= W + 250; x += 70) p.push([x, y + Math.sin(x * .013 + G.t * sp * 6.28 + ph) * amp]); p.push([W + 250, H + 200]); curve(p, { close: true, fill: col, lw: 7, j: 1.5 }); for (let i = 0; i < 9; i++) { const x = ((i * 263 + G.t * 26) % (W + 200)) - 100, yy = y + 60 + (i * 67) % 190; curve([[x - 34, yy], [x - 12, yy - 11], [x + 8, yy], [x + 30, yy - 10], [x + 48, yy]], { lw: 5, stroke: 'rgba(255,255,255,.65)' }); } }
function hills(y, col, ph = 0, amp = 60) { const p = [[-260, H + 200]]; for (let x = -260; x <= W + 260; x += 130) p.push([x, y + Math.sin(x * .0045 + ph) * amp]); p.push([W + 260, H + 200]); curve(p, { close: true, fill: col, lw: 7, j: 1.5 }); }
function ground(y, col) { poly([[-260, y], [W + 260, y], [W + 260, H + 260], [-260, H + 260]], { fill: col, lw: 8 }); }
function grass(y, n = 14, col = INK) { for (let i = 0; i < n; i++) { const x = hash(i * 7.3) * W, yy = y + 30 + hash(i * 3.1) * 90; for (const d of [-9, 0, 9]) line(x, yy, x + d, yy - 17, { lw: 4, stroke: col }); } }
// tàu: gốc = giữa mực nước
function ship(x, y, s, o = {}) {
  at(x, y + sin(.35, x) * 9, sin(.28, x) * .035 + (o.rot || 0), [s * (o.flip ? -1 : 1), s], () => {
    for (const [mx, h, w] of o.masts || [[-90, 320, 190], [100, 380, 230]]) {
      line(mx, -60, mx, -h - 60, { lw: 12, stroke: '#6b4322' });
      if (!o.noSail) { const b = 26 + sin(.4, mx) * 8; curve([[mx - w / 2, -h - 30], [mx, -h - 38], [mx + w / 2, -h - 30], [mx + w / 2 + b, -h * .6], [mx + w / 2 - 4, -130], [mx, -118], [mx - w / 2 - 4, -130], [mx - w / 2 + b, -h * .6]], { close: true, fill: o.sail || '#fbf3df', lw: 7 }); if (o.emblem) at(mx + 14, -h * .62, 0, w / 210, o.emblem); }
      poly([[mx, -h - 62], [mx + 58, -h - 48 + sin(1.4, mx) * 6], [mx, -h - 30]], { fill: o.flag || '#2b2a33', lw: 5 });
    }
    if (o.crew) o.crew();
    curve([[-250, -96], [-236, -10], [-170, 52], [0, 62], [180, 52], [252, -20], [292, -124], [200, -70], [0, -62], [-170, -66]], { close: true, fill: o.hull || '#a8672c', lw: 8 });
    line(-226, -30, 246, -34, { lw: 5 }); for (const px of [-140, -50, 40, 130]) oval(px, 0, 15, 15, { fill: '#2b2a33', lw: 5 });
    if (o.name) text(o.name, 0, 34, { size: 40, fill: o.nameC || '#fff', max: 330, rot: 0 });
  });
}
function skull(s = 1, col = '#fff') { at(0, 0, 0, s, () => { oval(0, -10, 40, 38, { fill: col, lw: 6 }); rect(-20, 18, 40, 26, { fill: col, lw: 5 }); oval(-15, -8, 10, 12, { fill: INK, lw: 2 }); oval(15, -8, 10, 12, { fill: INK, lw: 2 }); line(-6, 24, -6, 42, { lw: 4 }); line(7, 24, 7, 42, { lw: 4 }); }); }
function bird(x, y, s = 1, o = {}) {
  at(x, y, o.rot || 0, [s * (o.flip ? -1 : 1), s], () => {
    const f = o.still ? -.2 : Math.sin(G.t * 22 + x * .01 + (o.seed || 0));
    curve([[-44, 0], [-74, -10], [-76, 14], [-40, 14]], { close: true, fill: o.col || '#9fb1c4', lw: 5 });
    oval(0, 4, 42, 27, { fill: o.col || '#b9c8d8', lw: 6 }); oval(38, -22, 20, 19, { fill: o.col || '#b9c8d8', lw: 5 });
    poly([[56, -24], [78, -16], [56, -10]], { fill: '#f2a51f', lw: 4 }); oval(42, -26, 7, 8, { fill: '#fff', lw: 3 }); oval(44, -25, 2.5, 2.5, { fill: INK, lw: 2 });
    curve([[-14, 0], [-26, -56 * f], [6, -62 * f], [16, 0]], { close: true, fill: o.wing || '#8398ae', lw: 5 });
    if (o.fire) { line(-6, 28, -10, 52, { lw: 4 }); at(-10, 92, 0, .55, () => fire()); }
    if (o.still) { line(-6, 28, -6, 42, { lw: 5, stroke: '#f2771f' }); line(8, 28, 8, 42, { lw: 5, stroke: '#f2771f' }); }
  });
}
function horse(x, y, s, ph = 0, col = '#8a5a2b', o = {}) {
  at(x, y, 0, [s * (o.flip ? -1 : 1), s], () => {
    const p = o.still ? 0 : (G.t * 2.6 + ph) * 6.283, b = o.still ? 0 : Math.abs(Math.sin(p)) * -14;
    for (const [lx, q] of [[-62, 0], [-44, 2.4], [48, 1.2], [66, 3.6]]) limb(lx, -100 + b, lx + (o.still ? 0 : Math.sin(p + q) * 46), o.still ? 0 : -Math.max(0, Math.cos(p + q)) * 34, 54, .4, 11, INK);
    curve([[-86, -120 + b], [-118, -104 + b], [-128, -60 + b]], { lw: 13, stroke: '#33291f' });
    oval(0, -122 + b, 94, 40, { fill: col, lw: 8 }); poly([[52, -134 + b], [92, -220 + b], [126, -204 + b], [92, -108 + b]], { fill: col, lw: 7 });
    curve([[88, -238 + b], [120, -244 + b], [176, -200 + b], [168, -174 + b], [112, -192 + b]], { close: true, fill: col, lw: 7 }); poly([[96, -232 + b], [100, -262 + b], [114, -238 + b]], { fill: col, lw: 5 });
    oval(124, -216 + b, 10, 12, { fill: '#fff', lw: 4 }); oval(128, -214 + b, 3.5, 3.5, { fill: INK, lw: 2 }); curve([[88, -236 + b], [58, -200 + b], [46, -150 + b]], { lw: 13, stroke: '#33291f' });
    if (o.rider) at(-6, -58 + b, 0, .72, o.rider);
  });
}
function camel(x, y, s, o = {}) { at(x, y, 0, [s * (o.flip ? -1 : 1), s], () => { const p = G.t * 6; for (const [lx, q] of [[-60, 0], [-40, 3.1], [44, 1.6], [62, 4.7]]) limb(lx, -110, lx + (o.still ? 0 : Math.sin(p + q) * 24), 0, 58, .2, 11, INK); curve([[-100, -110], [-96, -160], [-60, -172], [-44, -236], [-14, -176], [10, -176], [34, -236], [58, -172], [98, -152], [100, -108], [0, -88]], { close: true, fill: '#dba860', lw: 8 }); curve([[84, -138], [128, -132], [138, -210]], { lw: 30 }); curve([[84, -138], [128, -132], [138, -210]], { lw: 17, stroke: '#dba860' }); curve([[118, -232], [146, -244], [198, -214], [190, -192], [132, -202]], { close: true, fill: '#dba860', lw: 7 }); oval(148, -222, 9, 10, { fill: '#fff', lw: 4 }); oval(151, -221, 3.5, 3.5, { fill: INK, lw: 2 }); curve([[164, -204], [176, -198], [190, -206]], { lw: 4 }); rect(-34, -196, 50, 60, { fill: o.pack || '#c94f7c', lw: 6 }); }); }
function house(x, y, s, col = '#c98b52', o = {}) { at(x, y, 0, s, () => { rect(-80, -120, 160, 120, { fill: col, lw: 8 }); poly([[-106, -116], [0, -216], [106, -116]], { fill: o.roof || '#d9b24c', lw: 8 }); rect(-22, -70, 44, 70, { fill: '#5a3a1f', lw: 6 }); if (o.burn) { at(-46, -130, 0, .9, () => fire()); at(38, -150, 0, 1.15, () => fire()); at(0, -196, 0, .8, () => fire()); } }); }
function burst(x, y, r, col, n = 14, col2) { const p = []; for (let i = 0; i < n * 2; i++) { const a = i / n / 2 * 6.283 + .1, q = i % 2 ? r * .64 : r * (1 + .12 * hash(i)); p.push([x + Math.cos(a) * q, y + Math.sin(a) * q]); } poly(p, { fill: col, lw: 9 }); if (col2) at(x, y, .15, .6, () => { const g = p.map(([a, b]) => [a - x, b - y]); poly(g, { fill: col2, stroke: null }); }); }
function bubble(x, y, w, h, tx, ty, o = {}) { const c = G.ctx; curve([[x - w / 2, y - h / 2], [x, y - h / 2 - 12], [x + w / 2, y - h / 2], [x + w / 2 + 12, y], [x + w / 2, y + h / 2], [x, y + h / 2 + 10], [x - w / 2, y + h / 2], [x - w / 2 - 12, y]], { close: true, fill: o.fill || '#fff', lw: 7 }); if (tx != null) poly([[x - 26, y + h / 2 - 8], [tx, ty], [x + 22, y + h / 2 - 8]], { fill: o.fill || '#fff', lw: 7, close: false }); }
function rays(cx, cy, a, b, sp = .05) { bg(a); const c = G.ctx; c.fillStyle = b; for (let i = 0; i < 14; i++) { const q = i / 14 * 6.283 + G.t * sp * 6.283; c.beginPath(); c.moveTo(cx, cy); c.lineTo(cx + Math.cos(q) * 2400, cy + Math.sin(q) * 2400); c.lineTo(cx + Math.cos(q + .224) * 2400, cy + Math.sin(q + .224) * 2400); c.fill(); } }
function heart(x, y, s, col = '#ff5d73') { at(x, y, 0, s, () => curve([[0, 34], [-52, -4], [-44, -48], [-8, -42], [0, -22], [8, -42], [44, -48], [52, -4]], { close: true, fill: col, lw: 6 })); }
function smoke(x, y, k, s = 1, col = '#e8e4dc') { for (let i = 0; i < 7; i++) { const a = i / 7 * 6.283, r = 40 + 130 * out(k); oval(x + Math.cos(a) * r * s, y + Math.sin(a) * r * .7 * s, 62 * s * (1 - k * .75), 56 * s * (1 - k * .75), { fill: col, lw: 6 }); } }
function lines(cx, cy, r1, r2, n = 12, col = INK) { for (let i = 0; i < n; i++) { const a = i / n * 6.283; line(cx + Math.cos(a) * r1, cy + Math.sin(a) * r1, cx + Math.cos(a) * r2, cy + Math.sin(a) * r2, { lw: 8, stroke: col }); } }

// con vịt ám cả video. o.hat: mượn mũ nhân vật; o.walk; o.twerk
function duck(x, y, s = 1, o = {}) {
  at(x, y, o.rot || 0, [s * (o.flip ? -1 : 1), s], () => {
    const p = G.t * 9, w = o.walk ? Math.sin(p) : 0, tw = o.twerk ? Math.sin(G.t * 20) * .22 : 0, hb = o.walk ? Math.abs(w) * -6 : 0;
    if (!o.float) for (const k of [-1, 1]) { const fx = k * 14 + w * k * 14; line(k * 10, -34, fx, -4, { lw: 6, stroke: '#ff8b2e' }); poly([[fx - 6, -4], [fx + 20, 0], [fx - 8, 3]], { fill: '#ff8b2e', lw: 4 }); }
    const ny = -108 + hb + (o.bob ? Math.abs(sin(1.6)) * -8 : 0); line(36, -58 + hb, 44, ny + 8, { lw: 42 }); line(36, -58 + hb, 44, ny + 8, { lw: 28, stroke: '#ffd23f' });
    at(0, -52 + hb, tw + w * .06, 1, () => { curve([[-62, -34], [-58, 10], [-20, 32], [34, 26], [54, -8], [16, -20], [-20, -8]], { close: true, fill: '#ffd23f', lw: 7 }); curve([[-24, -2], [-6, 16], [22, 4]], { lw: 5 }); });
    line(38, -66 + hb, 44, ny + 8, { lw: 28, stroke: '#ffd23f' }); at(46, ny, w * .08 + (o.headRot || 0), 1, () => { oval(0, 0, 33, 31, { fill: '#ffd23f', lw: 7 }); const q = o.quack && Math.sin(G.t * 16) > 0 ? 9 : 0; poly([[24, -8], [66, -3 - q], [26, 6]], { fill: '#ff8b2e', lw: 5 }); poly([[24, 3], [58, 6 + q], [22, 12]], { fill: '#ff8b2e', lw: 5 }); oval(6, -9, 11, 12, { fill: '#fff', lw: 4 }); oval(10, -8, 4, 4, { fill: INK, lw: 2 }); if (o.hat) at(-2, -2, 0, .56, () => HAT[o.hat]()); });
  });
}
function fart(x, y, k, s = 1) { if (k <= 0 || k >= 1) return; for (let i = 0; i < 5; i++) { const a = i * 1.257 + 1, r = 90 * out(k); oval(x - 60 * out(k) * s + Math.cos(a) * r * .7 * s, y - 40 * k * s + Math.sin(a) * r * .5 * s, 44 * s * (1.15 - k), 38 * s * (1.15 - k), { fill: '#b7d957', lw: 5 }); } for (let i = 0; i < 3; i++) curve([[x - 120 * k * s + i * 34 - 34, y - 130 * k * s], [x - 120 * k * s + i * 34 - 24, y - 150 * k * s - 14], [x - 120 * k * s + i * 34 - 38, y - 170 * k * s - 30]], { lw: 6, stroke: '#7f9f2c' }); }
function toilet(x, y, s = 1) { at(x, y, 0, s, () => { rect(-128, -300, 74, 190, { fill: '#fff', lw: 9 }); oval(-90, -262, 11, 8, { fill: '#e8b730', lw: 5 }); curve([[-90, -118], [-96, -60], [-40, -20], [-44, 0], [56, 0], [50, -24], [104, -66], [106, -118]], { close: false, fill: '#fff', lw: 9 }); oval(8, -120, 104, 20, { fill: '#e8b730', lw: 8 }); }); }
function meme(top, bot, k = 1) { if (top) text(top, W / 2, 120, { size: 130, fill: '#fff', stroke: INK, sw: 26, s: k, max: 1700 }); if (bot) text(bot, W / 2, 840, { size: 120, fill: '#fff', stroke: INK, sw: 26, s: k, max: 1700 }); }

module.exports = { duck, fart, toilet, meme, W, H, INK, G, hash, jit, clamp, lerp, seg, ease, out, back, bounce, sin, begin, curve, poly, line, rect, oval, at, text, bg, limb, face, man, HAT, BEARD, P, fire, sun, cloud, sea, hills, ground, grass, ship, skull, bird, horse, camel, house, burst, bubble, rays, heart, smoke, lines, createCanvas };

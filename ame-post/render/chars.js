const { TAU, clamp, lerp, hash, el, rr, poly, fs, line, glow, text } = require('./lib');
const INK = '#4a3230';
const blink = (t, s = 0) => { const p = (t + hash(s) * 3) % 3.4; return p < .13 ? 1 - Math.abs(p - .065) / .065 : 0; };
// ---- props (drawn from the hand position upward) -------------------------
function umbrella(ctx, x, y, { s = 1, rot = 0, col = '#5b8fd6', dark = '#3f6cae', open = 1, h = 215 } = {}) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  line(ctx, [[0, 14], [0, -h - 60]], '#6b4a3a', 6); ctx.beginPath(); ctx.arc(9, 16, 9, 0, Math.PI); fs(ctx, null, '#6b4a3a', 6);
  const r = lerp(18, 150, open), top = -h - 62, by = -h + 42 + (1 - open) * 60;
  ctx.beginPath(); ctx.moveTo(-r, by); ctx.bezierCurveTo(-r * .92, top - 6, r * .92, top - 6, r, by);
  for (let i = 0; i < 4; i++) { const a = r - i * r / 2, b = a - r / 2; ctx.quadraticCurveTo((a + b) / 2, by - 22, b, by); } ctx.closePath(); fs(ctx, col, dark, 4);
  ctx.save(); ctx.clip(); ctx.globalAlpha = .35; for (const k of [-.5, 0, .5]) { ctx.beginPath(); ctx.moveTo(0, top); ctx.quadraticCurveTo(k * r * 1.3, top + 40, k * r, by); fs(ctx, null, dark, 4); }
  ctx.fillStyle = '#fff'; ctx.globalAlpha = .18; el(ctx, -r * .4, top + 45, r * .3, 26, -.5); ctx.fill(); ctx.restore(); ctx.restore();
}
function leaf(ctx, x, y, { s = 1, rot = 0, h = 200, glowA = 0 } = {}) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  if (glowA) glow(ctx, 0, -h - 20, 300, glowA, '190,255,170');
  ctx.beginPath(); ctx.moveTo(0, 22); ctx.quadraticCurveTo(-12, -h * .5, 0, -h); fs(ctx, null, '#5d8a3e', 11); ctx.beginPath(); ctx.moveTo(-2, 18); ctx.quadraticCurveTo(-14, -h * .5, -2, -h); fs(ctx, null, '#8cbb5c', 4);
  ctx.beginPath(); ctx.moveTo(-168, -h + 34); ctx.bezierCurveTo(-190, -h - 40, -110, -h - 112, 0, -h - 96); ctx.bezierCurveTo(115, -h - 115, 195, -h - 38, 168, -h + 34);
  ctx.quadraticCurveTo(130, -h + 8, 100, -h + 26); ctx.quadraticCurveTo(62, -h + 2, 34, -h + 16); ctx.quadraticCurveTo(0, -h - 14, -34, -h + 16); ctx.quadraticCurveTo(-66, -h + 2, -102, -h + 26); ctx.quadraticCurveTo(-134, -h + 8, -168, -h + 34);
  fs(ctx, '#7db955', '#4c7f38', 4); ctx.save(); ctx.clip(); ctx.fillStyle = 'rgba(190,226,130,.55)'; el(ctx, -60, -h - 60, 90, 34, -.35); ctx.fill();
  for (const [a, b] of [[-150, 14], [-100, 4], [-48, 2], [48, 2], [100, 4], [150, 14]]) { ctx.beginPath(); ctx.moveTo(0, -h - 88); ctx.quadraticCurveTo(a * .8, -h - 70, a, -h + b); fs(ctx, null, 'rgba(225,245,180,.75)', 3.5); } ctx.restore(); ctx.restore();
}
function envelope(ctx, x, y, { s = 1, rot = 0, col = '#fff6e2', edge = '#c9a77a', seal = '#d9645a', g = 0, a = 1, name = '', gc = '150,215,255', nameA = 1 } = {}) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); if (g) glow(ctx, 0, 0, 190, g * Math.min(1, a * 1.5), gc);
  ctx.globalAlpha *= a; rr(ctx, -62, -42, 124, 84, 8); fs(ctx, col, edge, 3);
  if (name !== '') text(ctx, name, 0, 4, 34, 'Klee', '#3b4a6b', { a: nameA });
  else { ctx.beginPath(); ctx.moveTo(-60, -38); ctx.lineTo(0, 12); ctx.lineTo(60, -38); fs(ctx, null, edge, 3); el(ctx, 0, 10, 10); fs(ctx, seal, null); }
  ctx.restore();
}
// ---- face parts ------------------------------------------------------------
function eyes(ctx, y, dx, r, emo, bl, look, c = '#2a1d1c', lookY = 0) {
  for (const s of [-1, 1]) {
    const x = s * dx + look * 9;
    if (emo === 'happy' || emo === 'closed' || bl > .6) { ctx.beginPath(); if (emo === 'happy') ctx.arc(x, y + r * .5, r, Math.PI * 1.12, Math.PI * 1.88); else ctx.arc(x, y - r * .35, r, Math.PI * .14, Math.PI * .86); ctx.lineCap = 'round'; fs(ctx, null, c, r * .36); continue; }
    const k = 1 - bl * .8, big = emo === 'surprise' ? 1.16 : 1;
    el(ctx, x, y, r * .86 * big, r * 1.12 * k * big); fs(ctx, c, null);
    ctx.fillStyle = '#fff'; el(ctx, x - r * .26 + look * 2, y - r * .42 * k + lookY * 3, r * .34, r * .38 * k); ctx.fill(); ctx.globalAlpha *= .75; el(ctx, x + r * .28, y + r * .42 * k, r * .17); ctx.fill(); ctx.globalAlpha /= .75;
    if (emo === 'cry' || emo === 'tear') { ctx.fillStyle = 'rgba(170,220,255,.9)'; el(ctx, x, y + r * .8, r * .7, r * .3); ctx.fill(); }
  }
}
function brows(ctx, y, dx, w, emo, look, c) {
  const k = { sad: 7, cry: 8, tear: 6, determined: -7, angry: -9, surprise: 0 }[emo]; if (k === undefined) return;
  const yy = y - (emo === 'surprise' ? 9 : 0); for (const s of [-1, 1]) line(ctx, [[s * (dx - w) + look * 8, yy - k], [s * (dx + w) + look * 8, yy + k]], c, 5);
}
function tears(ctx, t, y, dx, look, sc = 1) { for (const s of [-1, 1]) for (let i = 0; i < 2; i++) { const k = (t * .8 + i * .5 + (s > 0 ? .2 : 0)) % 1; ctx.save(); ctx.globalAlpha *= Math.sin(k * Math.PI) * .95; ctx.fillStyle = '#bfe6ff'; const x = s * (dx + 5) + look * 9, yy = y + k * 46 * sc; ctx.beginPath(); ctx.moveTo(x, yy - 9 * sc); ctx.bezierCurveTo(x + 8 * sc, yy + 2, x + 5 * sc, yy + 9 * sc, x, yy + 9 * sc); ctx.bezierCurveTo(x - 5 * sc, yy + 9 * sc, x - 8 * sc, yy + 2, x, yy - 9 * sc); ctx.fill(); ctx.restore(); } }
function mouth(ctx, x, y, w, open, emo, c = INK) {
  if (open > .12) { const h = 5 + open * w * .95; ctx.beginPath(); ctx.moveTo(x - w * .62, y - 2); ctx.quadraticCurveTo(x, y + 3, x + w * .62, y - 2); ctx.bezierCurveTo(x + w * .6, y + h, x - w * .6, y + h, x - w * .62, y - 2); fs(ctx, '#8d2f36', c, 3); ctx.save(); ctx.clip(); ctx.fillStyle = '#f08a86'; el(ctx, x, y + h * .85, w * .42, h * .4); ctx.fill(); ctx.restore(); return; }
  ctx.beginPath(); ctx.lineCap = 'round';
  if (emo === 'sad' || emo === 'cry' || emo === 'tear') ctx.arc(x, y + w * .55, w * .5, Math.PI * 1.2, Math.PI * 1.8);
  else if (emo === 'surprise') { el(ctx, x, y + 4, w * .22, w * .28); fs(ctx, '#8d2f36', c, 3); return; }
  else if (emo === 'determined' || emo === 'closed') { ctx.moveTo(x - w * .32, y + 2); ctx.lineTo(x + w * .32, y + 2); }
  else ctx.arc(x, y - w * .28, w * .52, Math.PI * .18, Math.PI * .82);
  fs(ctx, null, c, 4);
}
const limb = (ctx, x, y, a, side, L, w, col, edge) => { const hx = x + side * Math.sin(a) * L, hy = y + Math.cos(a) * L, mx = (x + hx) / 2 + side * Math.cos(a) * 7, my = (y + hy) / 2 + Math.sin(a) * 6; for (const [c, ww] of [[edge, w + 6], [col, w]]) { ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(mx, my, hx, hy); ctx.lineCap = 'round'; ctx.strokeStyle = c; ctx.lineWidth = ww; ctx.stroke(); } return [hx, hy]; };
const wrap = (ctx, o, fn) => { ctx.save(); ctx.translate(o.x, o.y); if (!o.noShadow) { ctx.save(); ctx.globalAlpha *= .25; ctx.fillStyle = '#0a1024'; el(ctx, 0, 2, 82 * (o.s || 1), 13 * (o.s || 1)); ctx.fill(); ctx.restore(); } ctx.scale(o.s || 1, o.s || 1); if (o.rot) ctx.rotate(o.rot); if (o.lean) ctx.transform(1, 0, -o.lean, 1, 0, 0); fn(); ctx.restore(); };
function scarf(ctx, y, w, col, dark, look = 0, t = 0) { // muffler, drawn between body and head
  ctx.save(); ctx.translate(look * 4, y); ctx.save(); ctx.translate(-w * .45, 8); ctx.rotate(.14 + Math.sin(t * 2.2) * .05); rr(ctx, -13, 0, 27, 58, 7); fs(ctx, col, dark, 4); ctx.fillStyle = 'rgba(255,255,255,.75)'; ctx.fillRect(-11, 38, 23, 6); ctx.restore(); rr(ctx, -w, -14, w * 2, 31, 15); fs(ctx, col, dark, 4); ctx.fillStyle = 'rgba(255,255,255,.75)'; for (const k of [-.55, 0, .55]) { ctx.fillRect(k * w - 4, -12, 8, 27); } ctx.restore();
}
// ---- Poko the tanuki -----------------------------------------------------------
function poko(ctx, o) {
  const { t = 0, walk = null, emo = 'normal', m = 0, look = 0, lookY = 0, armL = .35, armR = .35, hat = true, bag = true, holdL, holdR, wet = 0, sit = false, headRot = 0 } = o;
  const [F, D] = o.fur || ['#b27d55', '#6a4636'], L = '#f5e3c6', E = '#5b3a30', bl = o.blink ?? blink(t, o.seed || 1);
  wrap(ctx, o, () => {
    const ph = walk === null ? 0 : walk * TAU, bob = walk === null ? Math.sin(t * 2.1) * 2 : -Math.abs(Math.sin(ph)) * 11, br = 1 + Math.sin(t * 2.1) * .012;
    const td = look >= 0 ? -1 : 1; ctx.save(); ctx.translate(td * 48, -58 + bob); ctx.rotate(td * (.5 + Math.sin(t * 2.6 + ph) * .1)); el(ctx, 0, -34, 30, 52); fs(ctx, F, E, 4); ctx.save(); ctx.clip(); ctx.fillStyle = D; ctx.fillRect(-50, -100, 100, 42); ctx.restore(); ctx.restore();
    for (const s of [-1, 1]) { const f = walk === null ? 0 : Math.sin(ph + (s > 0 ? Math.PI : 0)); const lx = s * 26 + f * 17, ly = -8 - Math.max(0, walk === null ? 0 : Math.cos(ph + (s > 0 ? Math.PI : 0))) * 14; rr(ctx, lx - 17, ly - 34, 34, 38, 16); fs(ctx, D, E, 4); }
    ctx.save(); ctx.translate(0, bob); el(ctx, 0, -82, 63 * br, 66); fs(ctx, F, E, 4); el(ctx, look * 7, -74, 42, 47); fs(ctx, L, null);
    if (bag) { line(ctx, [[-44, -128], [50, -62]], '#8d3b36', 11); rr(ctx, 26, -78, 58, 46, 9); fs(ctx, '#c9564c', '#7c2d2b', 4); ctx.beginPath(); ctx.moveTo(27, -72); ctx.lineTo(55, -48); ctx.lineTo(83, -72); fs(ctx, null, '#7c2d2b', 3); el(ctx, 55, -50, 5); fs(ctx, '#ffd977', null); }
    const hl = limb(ctx, -48, -118, armL, -1, 56, 20, D, E), hr = limb(ctx, 48, -118, armR, 1, 56, 20, D, E);
    if (o.boots) for (const q of [-1, 1]) { ctx.save(); ctx.translate(0, -bob); const f = walk === null ? 0 : Math.sin(ph + (q > 0 ? Math.PI : 0)), bx = q * 26 + f * 17, by = -8 - Math.max(0, walk === null ? 0 : Math.cos(ph + (q > 0 ? Math.PI : 0))) * 14; rr(ctx, bx - 19, by - 26, 38, 32, 11); fs(ctx, o.boots, '#7a2a2a', 4); ctx.restore(); }
    if (o.under) o.under(ctx, hl, hr);
    if (o.scarf) scarf(ctx, -132, 54, o.scarf[0], o.scarf[1], look, t);
    // head
    ctx.save(); ctx.translate(look * 5, -196); ctx.rotate(headRot + Math.sin(t * 1.3) * .012);
    for (const s of [-1, 1]) { el(ctx, s * 60, -58, 27, 29, s * .4); fs(ctx, D, E, 4); el(ctx, s * 58, -52, 13, 15, s * .4); fs(ctx, '#d99a86', null); }
    ctx.beginPath(); ctx.moveTo(0, -78); ctx.bezierCurveTo(66, -80, 98, -36, 96, 4); ctx.lineTo(114, 20); ctx.lineTo(92, 26); ctx.lineTo(101, 45); ctx.lineTo(76, 44); ctx.bezierCurveTo(50, 72, -50, 72, -76, 44); ctx.lineTo(-101, 45); ctx.lineTo(-92, 26); ctx.lineTo(-114, 20); ctx.lineTo(-96, 4); ctx.bezierCurveTo(-98, -36, -66, -80, 0, -78); ctx.closePath(); fs(ctx, F, E, 4);
    ctx.save(); ctx.clip(); ctx.fillStyle = L; el(ctx, look * 9 - 36, 42, 54, 36); ctx.fill(); el(ctx, look * 9 + 36, 42, 54, 36); ctx.fill(); el(ctx, look * 9, 28, 32, 34); ctx.fill(); for (const s of [-1, 1]) { el(ctx, s * 34 + look * 9, -33, 15, 9, s * .3); ctx.fill(); }
    ctx.fillStyle = '#8a5b46'; for (const s of [-1, 1]) { el(ctx, s * 42 + look * 9, 2, 31, 24, s * .5); ctx.fill(); } ctx.restore();
    eyes(ctx, -2, 38, 16, emo, bl, look, '#241716', lookY); brows(ctx, -34, 36, 10, emo, look, D);
    ctx.save(); ctx.globalAlpha *= .5; ctx.fillStyle = '#f08d80'; for (const s of [-1, 1]) { el(ctx, s * 62 + look * 9, 31, 14, 8); ctx.fill(); } ctx.restore();
    el(ctx, look * 11, 16, 12, 8.5); fs(ctx, '#33211f', null); ctx.fillStyle = 'rgba(255,255,255,.6)'; el(ctx, look * 11 - 3, 13, 4, 2.4); ctx.fill();
    mouth(ctx, look * 11, 32, 30, m, emo); if (emo === 'cry') tears(ctx, t, 16, 38, look);
    if (hat) { ctx.save(); ctx.translate(look * 4, -64); ctx.rotate(-.05); ctx.beginPath(); ctx.moveTo(-58, 4); ctx.bezierCurveTo(-72, -46, 72, -46, 58, 4); ctx.closePath(); fs(ctx, '#34508a', '#1f2f57', 4); rr(ctx, -58, -6, 116, 15, 7); fs(ctx, '#27406f', '#1f2f57', 3); ctx.beginPath(); ctx.moveTo(-50, 8); ctx.quadraticCurveTo(0, 30, 50, 8); ctx.quadraticCurveTo(0, 14, -50, 8); fs(ctx, '#1f2f57', '#1f2f57', 3); el(ctx, 0, -15, 10); fs(ctx, '#ffd46b', '#c08a2e', 3); ctx.restore(); }
    else { ctx.beginPath(); ctx.moveTo(-10, -76); ctx.quadraticCurveTo(-8, -98, 8, -94); ctx.quadraticCurveTo(2, -88, 12, -76); fs(ctx, F, E, 4); } if (o.mask) o.mask(ctx, look);
    ctx.restore();
    if (wet) for (let i = 0; i < 7; i++) { const k = (t * 1.1 + hash(i)) % 1; ctx.save(); ctx.globalAlpha *= wet * (1 - k); ctx.fillStyle = '#cfeaff'; el(ctx, (hash(i * 3) - .5) * 170, -250 + hash(i * 5) * 160 + k * 70, 4, 7); ctx.fill(); ctx.restore(); }
    if (holdL) holdL(ctx, hl[0], hl[1]); if (holdR) holdR(ctx, hr[0], hr[1]); ctx.restore();
  });
}
// ---- Postmaster frog -------------------------------------------------------------
function frog(ctx, o) {
  const { t = 0, m = 0, kid = false, hat = !kid, emo = 'normal', look = 0, armL = .3, armR = .3, holdL, holdR } = o, G = '#86b957', GD = '#4d7a39', L = '#e9f0bd', bl = o.blink ?? blink(t, 7);
  wrap(ctx, o, () => {
    const bob = Math.sin(t * 1.7) * 2.5; for (const s of [-1, 1]) { el(ctx, s * 46, -7, 40, 13); fs(ctx, G, GD, 4); }
    const JC = kid ? G : '#3a4f86', JD = kid ? GD : '#22305a';
    ctx.save(); ctx.translate(0, bob); el(ctx, 0, -95, 98, 90); fs(ctx, JC, JD, 4); if (kid) { el(ctx, 0, -82, 66, 66); fs(ctx, L, null); } else { ctx.beginPath(); ctx.moveTo(-26, -178); ctx.lineTo(0, -120); ctx.lineTo(26, -178); fs(ctx, '#fbf7ea', '#22305a', 3); poly(ctx, [[-20, -140], [20, -124], [20, -140], [-20, -124]]); fs(ctx, '#c9564c', '#7c2d2b', 3); for (const y of [-92, -58, -28]) { el(ctx, 0, y, 6); fs(ctx, '#ffd46b', '#b58331', 2); } }
    const hl = limb(ctx, -80, -135, armL, -1, 70, 26, JC, JD), hr = limb(ctx, 80, -135, armR, 1, 70, 26, JC, JD); for (const h of [hl, hr]) { el(ctx, h[0], h[1], 17); fs(ctx, G, GD, 4); }
    if (o.blanket) { ctx.beginPath(); ctx.moveTo(-112, -150); ctx.quadraticCurveTo(0, -196, 112, -150); ctx.quadraticCurveTo(150, -60, 128, 4); ctx.quadraticCurveTo(64, -12, 0, 6); ctx.quadraticCurveTo(-64, -12, -128, 4); ctx.quadraticCurveTo(-150, -60, -112, -150); fs(ctx, o.blanket, '#7a3b34', 4); ctx.save(); ctx.clip(); ctx.globalAlpha = .5; for (let i = -3; i < 4; i++) line(ctx, [[i * 42, -200], [i * 50, 20]], '#fff3dc', 7); for (let i = 0; i < 4; i++) line(ctx, [[-150, -150 + i * 44], [150, -150 + i * 44]], '#fff3dc', 7); ctx.restore(); }
    ctx.translate(look * 6, -228); ctx.rotate(Math.sin(t * 1.1) * .012 + (o.headRot || 0));
    for (const s of [-1, 1]) { el(ctx, s * 66, -62, 42); fs(ctx, G, GD, 4); } el(ctx, 0, 0, 134, 78); fs(ctx, G, GD, 4); ctx.save(); el(ctx, 0, 0, 132, 76); ctx.clip(); ctx.fillStyle = L; el(ctx, look * 6, 58, 112, 48); ctx.fill(); ctx.restore();
    for (const s of [-1, 1]) {
      const x = s * 66 + look * 5; el(ctx, x, -64, 30); fs(ctx, '#fffdf2', null);
      if (emo === 'sleep') { ctx.beginPath(); ctx.arc(x, -70, 17, Math.PI * .12, Math.PI * .88); ctx.lineCap = 'round'; fs(ctx, null, '#2b2a24', 6); } else if (emo === 'happy' || bl > .6) { ctx.beginPath(); ctx.arc(x, -58, 15, Math.PI * 1.1, Math.PI * 1.9); fs(ctx, null, '#2b2a24', 6); } else { el(ctx, x + look * 9, -62, emo === 'surprise' ? 11 : 15, (emo === 'surprise' ? 12 : 17) * (1 - bl * .8)); fs(ctx, '#2b2a24', null); ctx.fillStyle = '#fff'; el(ctx, x + look * 9 - 5, -69, 5); ctx.fill(); }
      if ((emo === 'tear' || emo === 'cry')) { ctx.fillStyle = 'rgba(170,220,255,.95)'; el(ctx, x, -46, 19, 8); ctx.fill(); } if (!kid) { el(ctx, x, -64, 33); fs(ctx, 'rgba(255,255,255,.1)', '#d0a03f', 5); } ctx.save(); ctx.globalAlpha *= .45; ctx.fillStyle = '#f29a84'; el(ctx, s * 96 + look * 4, 6, 19, 11); ctx.fill(); ctx.restore();
    } if (!kid) line(ctx, [[-33 + look * 5, -64], [33 + look * 5, -64]], '#d0a03f', 5); if (emo === 'cry') tears(ctx, t, -34, 66, look, 1.4);
    ctx.fillStyle = GD; for (const s of [-1, 1]) { el(ctx, s * 9 + look * 8, -16, 3.5, 2.6); ctx.fill(); }
    if (m > .12) { ctx.beginPath(); ctx.moveTo(-70, 16); ctx.quadraticCurveTo(0, 26, 70, 16); ctx.bezierCurveTo(56, 24 + m * 62, -56, 24 + m * 62, -70, 16); fs(ctx, '#8d2f36', GD, 4); } else { ctx.beginPath(); ctx.moveTo(-74, 14); ctx.quadraticCurveTo(0, 42, 74, 14); ctx.lineCap = 'round'; fs(ctx, null, GD, 5); }
    if (!kid) for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(look * 6, 2); ctx.bezierCurveTo(s * 24, -12, s * 52, -2, s * 64, 17 + m * 3); ctx.bezierCurveTo(s * 42, 20, s * 18, 19, look * 6, 8); fs(ctx, '#fffaf0', '#c9c2ae', 3); }
    if (emo === 'sleep') { const k = .5 + .5 * Math.sin(t * 1.7); const br = 6 + 12 * k; el(ctx, 12 + look * 6 + br * .7, -22 + br * .4, br, br); fs(ctx, 'rgba(205,232,255,.6)', 'rgba(255,255,255,.85)', 3); }
    if (hat) { ctx.save(); ctx.translate(0, -74); ctx.beginPath(); ctx.moveTo(-40, 6); ctx.bezierCurveTo(-54, -42, 54, -42, 40, 6); ctx.closePath(); fs(ctx, '#2f4478', '#1f2c52', 4); rr(ctx, -42, -5, 84, 13, 6); fs(ctx, '#d0a03f', '#8d6824', 3); el(ctx, 0, -17, 8); fs(ctx, '#ffd46b', '#b58331', 2); ctx.restore(); }
    ctx.translate(-look * 6, 228); if (holdL) holdL(ctx, hl[0], hl[1]); if (holdR) holdR(ctx, hr[0], hr[1]); ctx.restore();
  });
}
// ---- humans -------------------------------------------------------------------------
const PEOPLE = {
  haru: { hair: '#5a3a30', hd: '#3a2420', style: 'bob', top: '#d8564f', td: '#8f302f', blouse: '#fdf3e0', boots: '#f2b93f', eye: '#3a2420' },
  haruW: { hair: '#5a3a30', hd: '#3a2420', style: 'bob', top: '#d8564f', td: '#8f302f', blouse: '#d8564f', boots: '#8a5a44', eye: '#3a2420', coat: 1 },
  haruFb: { hair: '#5a3a30', hd: '#3a2420', style: 'bob', top: '#7fb0d8', td: '#44719a', blouse: '#fdf3e0', boots: '#e8e2d4', eye: '#3a2420' },
  yuta: { hair: '#3b3238', hd: '#241d22', style: 'short', top: '#4f9a78', td: '#2f6049', blouse: '#4f9a78', boots: '#fff', eye: '#2a2226', pants: '#5a5f86' },
  tome: { hair: '#d9d5d3', hd: '#9a9391', style: 'bun', top: '#fbf6ec', td: '#b5a994', blouse: '#8a6fa0', boots: '#fff', eye: '#3a2d2c', old: 1 },
  gen: { hair: '#c9c6c6', hd: '#8f8a8a', style: 'gen', top: '#3f618f', td: '#263d5e', blouse: '#3f618f', boots: '#26303f', eye: '#33272a', old: 1, skin: '#dea57c' },
  // ---- seasonal cast
  kiyo: { hair: '#c4bcc4', hd: '#857b88', style: 'bun', top: '#7a8f6a', td: '#4c5f42', blouse: '#7a8f6a', boots: '#6b5560', eye: '#3a2d2c', old: 1, kimono: '#c98f5a' },
  tomeC: { hair: '#d9d5d3', hd: '#9a9391', style: 'bun', top: '#8a6fa0', td: '#584468', blouse: '#8a6fa0', boots: '#6b5560', eye: '#3a2d2c', old: 1, kimono: '#e0c08a' },
  tomeY: { hair: '#4a3530', hd: '#2d1f1c', style: 'pony', top: '#b48ac0', td: '#765088', blouse: '#b48ac0', boots: '#8a4a44', eye: '#3a2420', kimono: '#f0d08a' },
  kiyoY: { hair: '#3a3036', hd: '#231c22', style: 'long', top: '#8fb07a', td: '#587846', blouse: '#8fb07a', boots: '#8a4a44', eye: '#2a2226', kimono: '#e8a070' },
  nana: { hair: '#5b4038', hd: '#3b2824', style: 'long', top: '#3d4560', td: '#232a40', blouse: '#3d4560', boots: '#2b2b36', eye: '#3a2420', collar: 1 },
  nanaF: { hair: '#5b4038', hd: '#3b2824', style: 'up', top: '#d9576a', td: '#8f2f44', blouse: '#d9576a', boots: '#f3e3c8', eye: '#3a2420', kimono: '#e9c25a', furi: 1 },
  nanaK: { hair: '#5b4038', hd: '#3b2824', style: 'twin', top: '#f2b84f', td: '#b07a25', blouse: '#fff6e6', boots: '#e0605a', eye: '#3a2420' },
  mother: { hair: '#5b4038', hd: '#3b2824', style: 'long', top: '#f0cfd0', td: '#b98a92', blouse: '#fff6f0', boots: '#a07868', eye: '#3a2420' },
  dad: { hair: '#4a4448', hd: '#2d282c', style: 'short', top: '#6f8a78', td: '#45594c', blouse: '#6f8a78', boots: '#d8d2c6', eye: '#2a2226', pants: '#6b6458', glasses: '#3a3038', stubble: 1 },
  papa: { hair: '#3b3238', hd: '#241d22', style: 'short', top: '#55617f', td: '#343d55', blouse: '#55617f', boots: '#2b2b33', eye: '#2a2226', pants: '#434d68', tie: '#c9554c' },
  shigeru: { hair: '#dcd8d6', hd: '#9a9391', style: 'bald', top: '#8a6a4c', td: '#573f2c', blouse: '#e8e0cc', boots: '#4a3a30', eye: '#33272a', pants: '#5b5a60', old: 1, glasses: '#8d6824', apron: '#5f7a6a' },
  shigeruY: { hair: '#3f363a', hd: '#271f23', style: 'short', top: '#8a6a4c', td: '#573f2c', blouse: '#e8e0cc', boots: '#4a3a30', eye: '#33272a', pants: '#5b5a60', glasses: '#8d6824', apron: '#5f7a6a' },
  setsu: { hair: '#e6e0de', hd: '#a89d9b', style: 'bun', top: '#c987a0', td: '#87536a', blouse: '#f0dfe4', boots: '#8a5a5a', eye: '#3a2d2c', old: 1 },
  setsuY: { hair: '#6b4438', hd: '#452a22', style: 'pony', top: '#d987a0', td: '#93506a', blouse: '#fff0f0', boots: '#8a5a5a', eye: '#3a2420' },
  mama: { hair: '#4a302b', hd: '#2f1d1a', style: 'long', top: '#e7cfa2', td: '#a08355', blouse: '#fff6e6', boots: '#7a5548', eye: '#3a2420' },
  // ---- cast of the "every holiday" episodes
  kei: { hair: '#6a4a58', hd: '#452e3a', style: 'twin', top: '#e8c25a', td: '#a8842c', blouse: '#fffaf0', boots: '#6fa3c8', eye: '#3a2430' },
  tasuke: { hair: '#2f2a30', hd: '#1c191d', style: 'short', top: '#4f86b0', td: '#2f5674', blouse: '#4f86b0', boots: '#c9a877', eye: '#241c1e', pants: '#5a6a86' },
  chiyo: { hair: '#33282c', hd: '#1f181b', style: 'long', top: '#cf4a42', td: '#852a28', blouse: '#cf4a42', boots: '#c9a877', eye: '#2a1e20', kimono: '#e9b96a' },
  osa: { hair: '#8d8886', hd: '#5d5856', style: 'bald', top: '#6b5a48', td: '#40342a', blouse: '#6b5a48', boots: '#b8986a', eye: '#2f2626', old: 1, kimono: '#a08a60', stubble: 1 },
  osaB: { hair: '#5a5452', hd: '#353130', style: 'short', top: '#4f6470', td: '#2c3a44', blouse: '#4f6470', boots: '#b8986a', eye: '#2a2424', old: 1, kimono: '#8fa0a0', stubble: 1 },
  sota: { hair: '#5b4a3a', hd: '#3a2e24', style: 'short', top: '#7a8fd0', td: '#4a5a94', blouse: '#7a8fd0', boots: '#f0ece0', eye: '#2f2420', pants: '#6b5c50' },
  sensei: { hair: '#6b4a3a', hd: '#462e24', style: 'pony', top: '#8fb8a0', td: '#557a66', blouse: '#fff8ec', boots: '#8a5a4a', eye: '#3a2420', glasses: '#a05a4a' },
  kidA: { hair: '#7a5a40', hd: '#4f3a28', style: 'bob', top: '#c98fc0', td: '#865a80', blouse: '#fff4fa', boots: '#c98fc0', eye: '#3a2824' },
  kidB: { hair: '#2f2c34', hd: '#1d1b21', style: 'short', top: '#e09a4a', td: '#94602a', blouse: '#e09a4a', boots: '#fff', eye: '#2a2226', pants: '#4f5a6a', glasses: '#3a4a6a' },
  nurse: { hair: '#5a3f38', hd: '#3a2824', style: 'bun', top: '#f4a9b8', td: '#b06a7c', blouse: '#f4a9b8', boots: '#fff', eye: '#3a2420' },
  yoru: { hair: '#36427f', hd: '#1c244f', style: 'short', top: '#3a4896', td: '#1f2858', blouse: '#3a4896', boots: '#8fa0e8', eye: '#22285a', kimono: '#ffe08a', skin: '#e9e6fb' },
  hiru: { hair: '#f7bd4a', hd: '#c07f22', style: 'twin', top: '#ff9f5c', td: '#c4602c', blouse: '#ff9f5c', boots: '#ffe9b0', eye: '#7a4320', kimono: '#fff0b8', skin: '#ffe2c4' },
  yui: { hair: '#4a3438', hd: '#2d1f22', style: 'pony', top: '#f0a0a8', td: '#a85f6c', blouse: '#fff6f0', boots: '#b86a78', eye: '#33242a' },
  driver: { hair: '#4a4046', hd: '#2d262b', style: 'short', top: '#3f5a86', td: '#253858', blouse: '#3f5a86', boots: '#2b2b33', eye: '#2a2226', pants: '#33415c', tie: '#c9554c' },
  ume: { hair: '#efeae6', hd: '#ada39e', style: 'bun', top: '#fffaf0', td: '#b5a994', blouse: '#6f8a9a', boots: '#7a5548', eye: '#3a2d2c', old: 1, glasses: '#8d6824' },
  umeY: { hair: '#4a3530', hd: '#2d1f1c', style: 'bun', top: '#fffaf0', td: '#b5a994', blouse: '#c9705a', boots: '#7a5548', eye: '#3a2420' },
  ken: { hair: '#4a3a34', hd: '#2d2220', style: 'short', top: '#b89a78', td: '#7a6048', blouse: '#fff6ea', boots: '#4a3a30', eye: '#33272a', pants: '#55617f', tie: '#4f7f9a' },
  kenK: { hair: '#4a3a34', hd: '#2d2220', style: 'short', top: '#c9705a', td: '#85443a', blouse: '#c9705a', boots: '#e8dcc4', eye: '#33272a', pants: '#6b7a5a' },
  riku: { hair: '#5a4538', hd: '#382a22', style: 'short', top: '#f2b84f', td: '#b07a25', blouse: '#f2b84f', boots: '#d8564f', eye: '#33272a', pants: '#4f7f9a' },
  mamaY: { hair: '#4a342e', hd: '#2d1f1b', style: 'pony', top: '#8fb07a', td: '#587846', blouse: '#fff6e6', boots: '#7a5548', eye: '#3a2420', apron: '#fbeede' },
  baker: { hair: '#8a5f42', hd: '#5a3c28', style: 'bun', top: '#fff6ea', td: '#b0987c', blouse: '#fff6ea', boots: '#7a5548', eye: '#3a2420', apron: '#6fa88a' },
  railman: { hair: '#3f3638', hd: '#272022', style: 'short', top: '#4f6a9a', td: '#2f4266', blouse: '#4f6a9a', boots: '#2b2b33', eye: '#2a2226', pants: '#4f6a9a', stubble: 1, hat: '#ffd24a', hatD: '#b98a1e', vest: 1, dirty: 1 },
  railman2: { hair: '#5a4a40', hd: '#382c26', style: 'short', top: '#4f6a9a', td: '#2f4266', blouse: '#4f6a9a', boots: '#2b2b33', eye: '#2a2226', pants: '#4f6a9a', hat: '#fff', hatD: '#8a93a5', vest: 1 },
  otosan: { hair: '#3f3638', hd: '#272022', style: 'short', top: '#8a9ab0', td: '#5a6a80', blouse: '#8a9ab0', boots: '#e8e2d4', eye: '#2a2226', pants: '#6b7488', stubble: 1 },
  rider: { hair: '#4a4448', hd: '#2d282c', style: 'short', top: '#5b5f7a', td: '#383b50', blouse: '#5b5f7a', boots: '#2b2b33', eye: '#2a2226', pants: '#4a4e66', tie: '#8a5a7a', glasses: '#3a3038' },
  riderW: { hair: '#7a4a3a', hd: '#4f2f25', style: 'bob', top: '#a07ab0', td: '#6a4a78', blouse: '#f6eefa', boots: '#6a4a5a', eye: '#3a2420' },
  masaru: { hair: '#d6d2ce', hd: '#96908c', style: 'short', top: '#6b7a5a', td: '#434f38', blouse: '#6b7a5a', boots: '#4a3a30', eye: '#33272a', pants: '#5b5a60', old: 1 },
  masaruK: { hair: '#2f2a30', hd: '#1c191d', style: 'short', top: '#e6dcc4', td: '#9a8a6a', blouse: '#e6dcc4', boots: '#8a6a4c', eye: '#241c1e', pants: '#6b5a4a' },
  oldboy: { hair: '#4a4448', hd: '#2d282c', style: 'short', top: '#b5804a', td: '#6f4a26', blouse: '#b5804a', boots: '#4a3a30', eye: '#2a2226', pants: '#4f5a6a', glasses: '#3a3038', stubble: 1 },
  genK: { hair: '#3a3034', hd: '#221b1e', style: 'short', top: '#4f7fa8', td: '#2f5270', blouse: '#4f7fa8', boots: '#c9a877', eye: '#33272a', pants: '#6b5a4a', skin: '#e8b48c' },
  littleT: { hair: '#4a3530', hd: '#2d1f1c', style: 'bob', top: '#c98fb0', td: '#86567a', blouse: '#fff4fa', boots: '#c9a877', eye: '#3a2420' },
  little: { hair: '#7a4f38', hd: '#4f3222', style: 'twin', top: '#e88fb0', td: '#a0567a', blouse: '#fff8fb', boots: '#e8596a', eye: '#3a2420' },
  guest: { hair: '#7a5548', hd: '#4f342b', style: 'bob', top: '#7fa08a', td: '#4c6a58', blouse: '#7fa08a', boots: '#6b4f45', eye: '#3a2824', coat: 0 },
};
function human(ctx, o) {
  const P = PEOPLE[o.who], { t = 0, m = 0, emo = 'normal', look = 0, lookY = 0, armL = .22, armR = .22, walk = null, sit = false, holdL, holdR, wet = 0, headRot = 0 } = o, S = P.skin || '#ffdcc2', SD = '#a9705c', bl = o.blink ?? blink(t, o.seed || o.who.length);
  wrap(ctx, o, () => {
    const ph = walk === null ? 0 : walk * TAU, bob = walk === null ? Math.sin(t * 1.9) * 1.6 : -Math.abs(Math.sin(ph)) * 9;
    for (const s of [-1, 1]) {
      const f = walk === null ? 0 : Math.sin(ph + (s > 0 ? Math.PI : 0)), up = walk === null ? 0 : Math.max(0, Math.cos(ph + (s > 0 ? Math.PI : 0))) * 12;
      const sw = sit ? Math.sin(t * 1.5 + s) * 5 : 0, fx = s * 20 + f * 20 + sw, fy = -up;
      line(ctx, [[s * 18, -80], [fx, fy - 22]], SD, 24); line(ctx, [[s * 18, -80], [fx, fy - 22]], P.pants || S, 18); rr(ctx, fx - 17, fy - 32, 36, 34, 11); fs(ctx, o.bootCol || P.boots, P.td, 4);
    }
    ctx.save(); ctx.translate(0, bob);
    ctx.save(); ctx.translate(look * 4, -236); ctx.rotate(headRot); // back hair
    if (P.style === 'bob') { ctx.beginPath(); ctx.moveTo(-88, -10); ctx.bezierCurveTo(-96, -108, 96, -108, 88, -10); ctx.bezierCurveTo(94, 30, 90, 62, 76, 74); ctx.quadraticCurveTo(0, 90, -76, 74); ctx.bezierCurveTo(-90, 62, -94, 30, -88, -10); fs(ctx, P.hd, P.hd, 4); }
    if (P.style === 'long') { rr(ctx, -84, -80, 168, 215, 70); fs(ctx, P.hd, P.hd, 4); }
    if (P.style === 'bun') { el(ctx, 0, -92, 34, 28); fs(ctx, P.hair, P.hd, 4); }
    if (P.style === 'pony') { ctx.beginPath(); ctx.moveTo(40, -70); ctx.bezierCurveTo(150, -90, 130 + Math.sin(t * 1.7) * 5, 40, 96 + Math.sin(t * 1.7) * 9, 84); ctx.bezierCurveTo(84, 40, 86, -10, 40, -30); ctx.closePath(); fs(ctx, P.hair, P.hd, 4); }
    if (P.style === 'twin') for (const q of [-1, 1]) { ctx.beginPath(); ctx.moveTo(q * 66, -40); ctx.bezierCurveTo(q * 140, -50, q * 136, 40, q * (104 + Math.sin(t * 2) * 5), 66); ctx.bezierCurveTo(q * 96, 30, q * 90, 10, q * 66, 0); ctx.closePath(); fs(ctx, P.hair, P.hd, 4); }
    if (P.style === 'up') { el(ctx, 26, -88, 46, 34, .3); fs(ctx, P.hair, P.hd, 4); for (let i = 0; i < 3; i++) for (let k = 0; k < 5; k++) { const a = k / 5 * TAU; el(ctx, 66 + i * 14 - (i === 1 ? 10 : 0) + Math.cos(a) * 9, -72 + i * 22 + Math.sin(a) * 9, 7.5); fs(ctx, ['#fff', '#ffd46b', '#ffb3c0'][i], null); } } ctx.restore();
    const ds = P.pants ? 36 : P.kimono ? 52 : 64, hy = P.kimono ? -26 : -58; ctx.beginPath(); ctx.moveTo(-34, -166); ctx.lineTo(34, -166); ctx.quadraticCurveTo(48, -110, ds, hy); ctx.quadraticCurveTo(0, hy + 14, -ds, hy); ctx.quadraticCurveTo(-48, -110, -34, -166); ctx.closePath(); fs(ctx, P.top, P.td, 4);
    if (sit) { for (const q of [-1, 1]) { el(ctx, q * 26, -66, 38, 24, q * .1); fs(ctx, P.top, P.td, 4); } ctx.fillStyle = P.top; ctx.fillRect(-40, -96, 80, 26); }
    if (P.style === 'bob') { ctx.beginPath(); ctx.moveTo(-30, -166); ctx.quadraticCurveTo(0, -128, 30, -166); fs(ctx, P.blouse, P.td, 3); for (const x of [-1, 1]) { el(ctx, x * 13, -110, 4.5); fs(ctx, '#ffe6a8', null); } }
    if (P.style === 'gen') { ctx.beginPath(); ctx.moveTo(-14, -166); ctx.lineTo(0, -120); ctx.lineTo(14, -166); fs(ctx, '#f5efe2', P.td, 3); }
    if (P.kimono) { // collar, obi, and hem pattern
      ctx.save(); ctx.beginPath(); ctx.moveTo(-34, -166); ctx.lineTo(34, -166); ctx.quadraticCurveTo(48, -110, ds, hy); ctx.quadraticCurveTo(0, hy + 14, -ds, hy); ctx.quadraticCurveTo(-48, -110, -34, -166); ctx.clip();
      if (P.furi) for (let i = 0; i < 20; i++) { const fx = (hash(i * 3) - .5) * 110, fy = -88 + hash(i * 7) * 66; for (let k = 0; k < 5; k++) { const a = k / 5 * TAU + i; el(ctx, fx + Math.cos(a) * 6, fy + Math.sin(a) * 6, 5); fs(ctx, ['#fff', '#ffd9a0', '#ffc2d0'][i % 3], null); } el(ctx, fx, fy, 3); fs(ctx, '#e9a53a', null); }
      ctx.fillStyle = P.kimono; ctx.fillRect(-60, -136, 120, 34); ctx.fillStyle = P.furi ? '#4a8f7a' : P.td; ctx.fillRect(-60, -122, 120, 6); ctx.restore(); line(ctx, [[-20, -166], [8, -136]], '#fffaf0', 9); line(ctx, [[20, -166], [-8, -136]], '#fffaf0', 9); line(ctx, [[4, -100], [14, hy + 6]], P.td, 3);
    }
    if (P.collar) { poly(ctx, [[-16, -166], [16, -166], [0, -128]]); fs(ctx, '#fff', P.td, 3); line(ctx, [[0, -128], [0, -60]], P.td, 3); }
    if (P.tie) { poly(ctx, [[-18, -166], [18, -166], [0, -122]]); fs(ctx, '#fff', P.td, 3); poly(ctx, [[-5, -160], [5, -160], [8, -118], [0, -108], [-8, -118]]); fs(ctx, P.tie, P.td, 2); }
    if (P.apron) { rr(ctx, -30, -140, 60, 82, 8); fs(ctx, P.apron, P.td, 3); line(ctx, [[-22, -140], [-20, -166]], P.apron, 6); line(ctx, [[22, -140], [20, -166]], P.apron, 6); }
    if (P.vest) { for (const q of [-1, 1]) { line(ctx, [[q * 24, -166], [q * 26, -62]], '#ffe04a', 13); line(ctx, [[q * 24, -160], [q * 26, -66]], '#fffbe0', 4); } line(ctx, [[-37, -96], [37, -96]], '#ffe04a', 13); line(ctx, [[-36, -96], [36, -96]], '#fffbe0', 4); }
    const hl = limb(ctx, -36, -150, armL, -1, 62, 19, P.blouse, P.td), hr = limb(ctx, 36, -150, armR, 1, 62, 19, P.blouse, P.td); if (P.kimono) for (const [h, q] of [[hl, -1], [hr, 1]]) { const len = P.furi ? 74 : 26, sw = Math.sin(t * 1.8 + q) * 4, ax = q * 36, ay = -146; poly(ctx, [[lerp(ax, h[0], .3), lerp(ay, h[1], .3)], [lerp(ax, h[0], .9), lerp(ay, h[1], .9) - 4], [lerp(ax, h[0], .92) + q * 7 + sw, lerp(ay, h[1], .9) + len], [lerp(ax, h[0], .4) + sw, lerp(ay, h[1], .45) + len]]); fs(ctx, P.top, P.td, 3.5); if (P.furi) for (let k = 0; k < 5; k++) { const a = k / 5 * TAU; el(ctx, lerp(ax, h[0], .68) + sw + Math.cos(a) * 7, lerp(ay, h[1], .7) + len * .62 + Math.sin(a) * 7, 6); fs(ctx, '#fff', null); } } for (const h of [hl, hr]) { el(ctx, h[0], h[1], 11.5); fs(ctx, P.dirty ? '#7a665c' : S, P.dirty ? '#4a3c36' : SD, 3); }
    if (P.coat) { ctx.beginPath(); ctx.moveTo(-64, -58); ctx.quadraticCurveTo(0, -44, 64, -58); ctx.lineCap = 'round'; fs(ctx, null, P.td, 19); fs(ctx, null, '#fffaf0', 13); }
    if (o.scarf) scarf(ctx, -160, 46, o.scarf[0], o.scarf[1], look, t);
    ctx.save(); ctx.translate(look * 5, -236); ctx.rotate(headRot + Math.sin(t * 1.2) * .012);
    if (P.style !== 'bob') for (const s of [-1, 1]) { el(ctx, s * 78, 8, 13, 16); fs(ctx, S, SD, 3); }
    ctx.beginPath(); ctx.moveTo(-78, -12); ctx.bezierCurveTo(-80, -92, 80, -92, 78, -12); ctx.bezierCurveTo(82, 42, 40, 70, 0, 70); ctx.bezierCurveTo(-40, 70, -82, 42, -78, -12); ctx.closePath(); fs(ctx, S, SD, 3);
    ctx.save(); ctx.globalAlpha *= .5; ctx.fillStyle = '#ff9d8c'; for (const s of [-1, 1]) { el(ctx, s * 48 + look * 9, 30, 15, 9); ctx.fill(); } ctx.restore();
    if (P.old && emo === 'normal') { eyes(ctx, 6, 32, 10, bl > .5 ? 'closed' : 'normal', bl, look, P.eye); } else eyes(ctx, 6, 32, P.old ? 12 : 15, emo, bl, look, P.eye, lookY);
    brows(ctx, -22, 32, 10, emo, look, P.hd); if (P.old) for (const s of [-1, 1]) { ctx.beginPath(); ctx.arc(s * 50 + look * 8, 10, 14, s > 0 ? -.5 : Math.PI - .5, s > 0 ? .5 : Math.PI + .5); fs(ctx, null, 'rgba(150,95,75,.5)', 3); }
    ctx.beginPath(); ctx.arc(look * 12, 22, 4, .2, Math.PI - .2); fs(ctx, null, '#c98469', 3.5); mouth(ctx, look * 10, 38, 27, m, emo, '#9c4a43'); if (emo === 'cry') tears(ctx, t, 22, 32, look);
    if (P.stubble) { ctx.fillStyle = 'rgba(80,70,80,.35)'; for (let i = -4; i < 5; i++) { el(ctx, i * 8 + look * 8, 57 - Math.abs(i) * 1.5, 2); ctx.fill(); } }
    if (P.glasses) { for (const q of [-1, 1]) { rr(ctx, q * 33 + look * 9 - 25, -14, 50, 40, 16); fs(ctx, 'rgba(255,255,255,.12)', P.glasses, 4.5); } line(ctx, [[-8 + look * 9, 2], [8 + look * 9, 2]], P.glasses, 4.5); }
    // front hair
    if (P.style === 'bald') { for (const q of [-1, 1]) { el(ctx, q * 78, -8, 15, 30); fs(ctx, P.hair, P.hd, 3); } if (P.old) for (const q of [-1, 1]) line(ctx, [[q * 22 + look * 8, -26], [q * 46 + look * 8, -26]], P.hd, 8); }
    if (['bob', 'long', 'pony', 'twin', 'up'].includes(P.style)) { ctx.beginPath(); ctx.moveTo(-84, 34); ctx.bezierCurveTo(-100, -40, -84, -104, 0, -104); ctx.bezierCurveTo(84, -104, 100, -40, 84, 34); ctx.quadraticCurveTo(74, 8, 70, -22); ctx.quadraticCurveTo(48, -20, 34, -40); ctx.quadraticCurveTo(24, -20, -2, -18); ctx.quadraticCurveTo(-8, -28, -10, -40); ctx.quadraticCurveTo(-30, -18, -68, -18); ctx.quadraticCurveTo(-74, 10, -84, 34); ctx.closePath(); fs(ctx, P.hair, P.hd, 4); ctx.beginPath(); ctx.arc(0, -20, 68, -2.4, -1.4); fs(ctx, null, 'rgba(255,215,180,.3)', 9); if (P.style === 'bob' && (o.bow ?? o.who.startsWith('haru'))) { poly(ctx, [[52, -78], [76, -92], [76, -60]]); fs(ctx, '#f2b93f', '#a87a1f', 3); poly(ctx, [[52, -78], [30, -96], [30, -64]]); fs(ctx, '#f2b93f', '#a87a1f', 3); el(ctx, 52, -78, 8); fs(ctx, '#ffd977', '#a87a1f', 3); } }
    if (P.coat) { ctx.beginPath(); ctx.arc(0, -14, 91, Math.PI * 1.06, Math.PI * 1.94); fs(ctx, null, '#8f302f', 9); for (const q of [-1, 1]) { el(ctx, q * 90, 2, 21, 24); fs(ctx, '#fffaf0', '#cfc4b4', 4); } }
    if (P.style === 'short') { ctx.beginPath(); ctx.moveTo(-82, 4); ctx.bezierCurveTo(-98, -110, 98, -110, 82, 4); ctx.lineTo(68, -26); ctx.lineTo(46, -18); ctx.lineTo(30, -42); ctx.lineTo(6, -20); ctx.lineTo(-16, -44); ctx.lineTo(-40, -18); ctx.lineTo(-66, -28); ctx.closePath(); fs(ctx, P.hair, P.hd, 4); }
    if (P.style === 'bun') { ctx.beginPath(); ctx.moveTo(-82, 6); ctx.bezierCurveTo(-94, -100, 94, -100, 82, 6); ctx.bezierCurveTo(70, -40, 30, -54, 0, -54); ctx.bezierCurveTo(-30, -54, -70, -40, -82, 6); fs(ctx, P.hair, P.hd, 4); }
    if (o.mask) o.mask(ctx, look);
    if (P.hat && o.hat !== false) { ctx.beginPath(); ctx.moveTo(-90, -34); ctx.bezierCurveTo(-92, -132, 92, -132, 90, -34); ctx.closePath(); fs(ctx, P.hat, P.hatD, 5); rr(ctx, -100, -46, 200, 18, 9); fs(ctx, P.hat, P.hatD, 5); line(ctx, [[0, -106], [0, -52]], P.hatD, 5); el(ctx, look * 14, -70, 15); fs(ctx, o.lamp ? '#fffbd8' : '#cfd6dc', '#5a5a62', 4); if (o.lamp) glow(ctx, look * 14, -70, 150 * o.lamp, .8, '255,244,200'); }
    if (P.style === 'gen') { for (const s of [-1, 1]) { el(ctx, s * 74, -6, 13, 26); fs(ctx, P.hair, P.hd, 3); } ctx.beginPath(); ctx.moveTo(-80, -26); ctx.bezierCurveTo(-76, -96, 76, -96, 80, -26); ctx.closePath(); fs(ctx, P.hair, P.hd, 4); rr(ctx, -84, -48, 168, 24, 10); fs(ctx, '#fff', '#9aa4b5', 3); for (let i = -3; i < 4; i++) { ctx.fillStyle = '#5c83bd'; el(ctx, i * 23, -36, 4.5); ctx.fill(); } line(ctx, [[-34 + look * 8, -12], [-22 + look * 8, -15]], P.hd, 8); line(ctx, [[34 + look * 8, -12], [22 + look * 8, -15]], P.hd, 8); }
    ctx.restore();
    if (wet) for (let i = 0; i < 8; i++) { const k = (t * 1.1 + hash(i)) % 1; ctx.save(); ctx.globalAlpha *= wet * (1 - k); ctx.fillStyle = '#cfeaff'; el(ctx, (hash(i * 3) - .5) * 150, -300 + hash(i * 5) * 190 + k * 70, 4, 7); ctx.fill(); ctx.restore(); }
    if (holdL) holdL(ctx, hl[0], hl[1]); if (holdR) holdR(ctx, hr[0], hr[1]); ctx.restore();
  });
}
function cat(ctx, o) { // calico, sitting
  const { t = 0, look = 0, emo = 'normal', m = 0 } = o, bl = o.blink ?? blink(t, 5), I = '#6b5148';
  wrap(ctx, o, () => {
    ctx.beginPath(); ctx.moveTo(46, -16); ctx.bezierCurveTo(120, -10, 112 + Math.sin(t * 2) * 12, -80, 88 + Math.sin(t * 2) * 16, -100); fs(ctx, null, I, 25); fs(ctx, null, '#e79a4c', 18);
    ctx.beginPath(); ctx.moveTo(-34, -110); ctx.bezierCurveTo(-74, -40, -62, 0, -40, 0); ctx.lineTo(46, 0); ctx.bezierCurveTo(74, -10, 62, -70, 34, -110); ctx.closePath(); fs(ctx, '#fffaf1', I, 4); ctx.save(); ctx.clip(); ctx.fillStyle = '#e79a4c'; el(ctx, 58, -46, 34, 40); ctx.fill(); ctx.fillStyle = '#4b3f42'; el(ctx, -58, -72, 26, 28); ctx.fill(); ctx.restore(); for (const s of [-1, 1]) { el(ctx, s * 18, -5, 17, 10); fs(ctx, '#fffaf1', I, 3.5); }
    ctx.translate(look * 6, -142); for (const s of [-1, 1]) { poly(ctx, [[s * 66, -14], [s * 60, -78], [s * 18, -46]]); fs(ctx, s < 0 ? '#4b3f42' : '#e79a4c', I, 4); } el(ctx, 0, 0, 70, 56); fs(ctx, '#fffaf1', I, 4); ctx.save(); ctx.clip(); ctx.fillStyle = '#4b3f42'; el(ctx, -56, -40, 46, 40, .3); ctx.fill(); ctx.fillStyle = '#e79a4c'; el(ctx, 54, -42, 44, 42, -.3); ctx.fill(); ctx.restore();
    eyes(ctx, 0, 28, 12, emo, bl, look, '#33302a'); poly(ctx, [[look * 9 - 6, 13], [look * 9 + 6, 13], [look * 9, 20]]); fs(ctx, '#e58a86', null); mouth(ctx, look * 9, 25, 18, m, emo, I); for (const s of [-1, 1]) for (const d of [-5, 6]) line(ctx, [[s * 44, 16 + d * .4], [s * 88, 14 + d * 2]], 'rgba(107,81,72,.7)', 2.5);
    if (emo === 'sad') { ctx.fillStyle = '#a9dcff'; el(ctx, 66, -30 + Math.sin(t * 4) * 3, 6, 10); ctx.fill(); }
  });
}
// ---- Santa, reindeer, sleigh ---------------------------------------------------------
function santa(ctx, o) {
  const { t = 0, m = 0, emo = 'normal', look = 0, lookY = 0, armL = .3, armR = .3, walk = null, holdL, holdR, sit = false, headRot = 0 } = o, RD = '#d2453f', DK = '#7d2424', WH = '#fffaf0', WD = '#cfc4b4', S = '#ffd9bd', SD = '#a9705c', bl = o.blink ?? blink(t, 3);
  wrap(ctx, o, () => {
    const ph = walk === null ? 0 : walk * TAU, bob = walk === null ? Math.sin(t * 1.6) * 2.5 : -Math.abs(Math.sin(ph)) * 8;
    const legs = () => { for (const s of [-1, 1]) { rr(ctx, s * 50 - 31, -66, 62, 56, 22); fs(ctx, RD, DK, 4); el(ctx, s * 54, -2, 33, 29); fs(ctx, '#3a2f35', '#1d171b', 4); el(ctx, s * 54, -30, 34, 11); fs(ctx, WH, WD, 3); } };
    if (!sit) for (const s of [-1, 1]) { const f = walk === null ? 0 : Math.sin(ph + (s > 0 ? Math.PI : 0)); const x = s * 40 + f * 20; rr(ctx, x - 27, -64, 54, 50, 14); fs(ctx, RD, DK, 4); rr(ctx, x - 31 + (sit ? s * 6 : 0), -34, 62, 38, 15); fs(ctx, '#3a2f35', '#1d171b', 4); }
    ctx.save(); ctx.translate(0, bob); ctx.beginPath(); ctx.moveTo(-58, -232); ctx.bezierCurveTo(-128, -190, -136, -70, -104, -44); ctx.quadraticCurveTo(0, -20, 104, -44); ctx.bezierCurveTo(136, -70, 128, -190, 58, -232); ctx.closePath(); fs(ctx, RD, DK, 4);
    ctx.save(); ctx.clip(); ctx.fillStyle = WH; ctx.fillRect(-15, -240, 30, 210); ctx.beginPath(); ctx.moveTo(-120, -54); ctx.quadraticCurveTo(0, -26, 120, -54); fs(ctx, null, WH, 30); ctx.fillStyle = '#3a2f35'; ctx.beginPath(); ctx.moveTo(-140, -124); ctx.quadraticCurveTo(0, -98, 140, -124); ctx.lineTo(140, -98); ctx.quadraticCurveTo(0, -70, -140, -98); ctx.fill(); ctx.restore(); rr(ctx, -23, -113, 46, 36, 6); fs(ctx, null, '#ffd46b', 8); if (sit) legs();
    const arm = (a, s) => { const h = limb(ctx, s * 84, -192, a, s, 88, 36, RD, DK); el(ctx, s * 84 + (h[0] - s * 84) * .84, -192 + (h[1] + 192) * .84, 23); fs(ctx, WH, WD, 3); el(ctx, h[0], h[1], 19); fs(ctx, '#5b8a5e', '#335238', 4); return h; }, hl = arm(armL, -1), hr = arm(armR, 1);
    ctx.save(); ctx.translate(look * 7, -292); ctx.rotate(headRot + Math.sin(t * 1.1) * .012);
    ctx.save(); ctx.translate(26, -86); ctx.rotate(.5 + Math.sin(t * 1.4) * .05); ctx.beginPath(); ctx.moveTo(-78, 34); ctx.bezierCurveTo(-60, -60, 10, -76, 92, -14); ctx.quadraticCurveTo(60, 0, 44, 34); ctx.closePath(); ctx.restore();
    ctx.beginPath(); ctx.moveTo(-82, -44); ctx.bezierCurveTo(-72, -150, 40, -170, 128, -72); ctx.quadraticCurveTo(92, -78, 82, -44); ctx.closePath(); fs(ctx, RD, DK, 4); el(ctx, 130, -58 + Math.sin(t * 2) * 3, 24); fs(ctx, WH, WD, 4);
    for (const s of [-1, 1]) { el(ctx, s * 86, 0, 14, 17); fs(ctx, S, SD, 3); } el(ctx, 0, -4, 86, 76); fs(ctx, S, SD, 3);
    ctx.save(); ctx.globalAlpha *= .6; ctx.fillStyle = '#ff8f80'; for (const s of [-1, 1]) { el(ctx, s * 52 + look * 9, 20, 18, 12); ctx.fill(); } ctx.restore();
    ctx.beginPath(); ctx.moveTo(-90, 0); ctx.bezierCurveTo(-112, 60, -86, 128, -34, 132); ctx.quadraticCurveTo(-14, 154, 0, 154); ctx.quadraticCurveTo(14, 154, 34, 132); ctx.bezierCurveTo(86, 128, 112, 60, 90, 0); ctx.bezierCurveTo(74, 34, 40, 34, look * 9, 30); ctx.bezierCurveTo(-40, 34, -74, 34, -90, 0); ctx.closePath(); fs(ctx, WH, WD, 4);
    mouth(ctx, look * 10, 56, 34, m, emo === 'normal' ? 'happy' : emo, '#8d5348'); for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(look * 10, 30); ctx.bezierCurveTo(s * 22 + look * 8, 22, s * 52, 28, s * 62, 52); ctx.bezierCurveTo(s * 44, 60, s * 14, 58, look * 10, 44); fs(ctx, WH, WD, 3.5); }
    el(ctx, look * 13, 20, 15, 12); fs(ctx, '#f2a48c', SD, 3); eyes(ctx, -6, 34, 13, emo, bl, look, '#3a2a28', lookY); for (const s of [-1, 1]) line(ctx, [[s * 24 + look * 8, -30 - (emo === 'sad' || emo === 'cry' || emo === 'tear' ? 8 : 0)], [s * 46 + look * 8, -30 + (emo === 'sad' || emo === 'cry' || emo === 'tear' ? 5 : 0)]], WD, 14), line(ctx, [[s * 24 + look * 8, -30 - (emo === 'sad' || emo === 'cry' || emo === 'tear' ? 8 : 0)], [s * 46 + look * 8, -30 + (emo === 'sad' || emo === 'cry' || emo === 'tear' ? 5 : 0)]], WH, 9);
    if (emo === 'cry') tears(ctx, t, 8, 34, look, 1.1);
    rr(ctx, -94, -64, 188, 34, 17); fs(ctx, WH, WD, 4); ctx.restore(); if (holdL) holdL(ctx, hl[0], hl[1]); if (holdR) holdR(ctx, hr[0], hr[1]); ctx.restore();
  });
}
function deer(ctx, o) { // three-quarter view, faces right; use flip to face left
  const { t = 0, emo = 'normal', run = null, lookY = 0 } = o, F = '#a8744c', D = '#5b3a2c', LT = '#f0dcc0', bl = blink(t, 9);
  ctx.save(); ctx.translate(o.x, o.y); ctx.scale((o.flip ? -1 : 1) * (o.s || 1), o.s || 1); if (o.rot) ctx.rotate(o.rot); if (!o.noShadow) { ctx.save(); ctx.globalAlpha *= .22; ctx.fillStyle = '#0a1024'; el(ctx, 0, 2, 120, 13); ctx.fill(); ctx.restore(); }
  const ph = run === null ? 0 : run * TAU; [[-66, 0], [58, Math.PI], [-38, Math.PI * .9], [82, .3]].forEach(([x, p]) => { const f = run === null ? 0 : Math.sin(ph + p) * 38, k = run === null ? 0 : Math.max(0, Math.cos(ph + p)) * 22; line(ctx, [[x, -90], [x + f * .4, -48], [x + f, -8 - k]], D, 25); line(ctx, [[x, -90], [x + f * .4, -48], [x + f, -8 - k]], F, 17); line(ctx, [[x + f - 2, -8 - k], [x + f + 4, -4 - k]], '#3a2620', 20); });
  el(ctx, 0, -122, 108, 52); fs(ctx, F, D, 4); el(ctx, 10, -96, 74, 24); fs(ctx, LT, null); el(ctx, -108, -142, 16, 11, .6); fs(ctx, LT, D, 4); rr(ctx, -44, -176, 66, 66, 12); fs(ctx, '#c9453f', '#7d2424', 4); line(ctx, [[-40, -118], [18, -118]], '#ffd46b', 7);
  ctx.beginPath(); ctx.moveTo(62, -150); ctx.lineTo(92, -226); ctx.lineTo(140, -200); ctx.lineTo(112, -108); ctx.closePath(); fs(ctx, F, D, 4); line(ctx, [[74, -164], [122, -144]], '#c9453f', 15); el(ctx, 104, -138, 11); fs(ctx, '#ffd46b', '#a8781f', 3);
  ctx.translate(122, -244 + Math.sin(t * 1.8) * 2); ctx.rotate(lookY * .12); for (const s of [-1, 1]) { const q = s * 26; line(ctx, [[q, -40], [q + s * 20, -78], [q + s * 14, -116]], D, 11); line(ctx, [[q + s * 18, -76], [q + s * 44, -96]], D, 9); el(ctx, s * 56, -26, 24, 12, s * -.35); fs(ctx, F, D, 4); }
  el(ctx, 0, -10, 50, 47); fs(ctx, F, D, 4); el(ctx, 12, 18, 35, 25); fs(ctx, LT, D, 4); el(ctx, 20, 8, 14, 10); fs(ctx, '#4a2f28', null); ctx.fillStyle = 'rgba(255,255,255,.6)'; el(ctx, 16, 5, 4, 2.5); ctx.fill(); eyes(ctx, -14, 21, 9.5, emo, bl, .6, '#2a1d1c', lookY); ctx.beginPath(); ctx.arc(18, 22, 9, .3, 2.7); fs(ctx, null, D, 3.5); ctx.restore();
}
function sleigh(ctx, x, y, { s = 1, sack = true } = {}) { // seat floor is about y-70, occupants are drawn between back() and front()
  const run = () => { ctx.beginPath(); ctx.moveTo(-190, -8); ctx.lineTo(150, -8); ctx.quadraticCurveTo(214, -8, 206, -70); ctx.quadraticCurveTo(200, -98, 178, -84); fs(ctx, null, '#7a5420', 17); fs(ctx, null, '#f0c25a', 10); for (const q of [-120, 0, 110]) line(ctx, [[q, -10], [q + 8, -56]], '#c9963c', 10); };
  const w = fn => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); fn(); ctx.restore(); };
  return { back: () => w(() => { if (sack) { ctx.beginPath(); ctx.moveTo(-196, -90); ctx.bezierCurveTo(-262, -210, -196, -296, -128, -286); ctx.bezierCurveTo(-60, -290, -40, -170, -70, -84); ctx.closePath(); fs(ctx, '#b98a5a', '#6f4b2c', 5); line(ctx, [[-168, -262], [-96, -262]], '#c9453f', 11); } ctx.beginPath(); ctx.moveTo(-200, -190); ctx.quadraticCurveTo(-150, -210, -140, -150); ctx.lineTo(-130, -60); ctx.lineTo(-180, -60); ctx.closePath(); fs(ctx, '#a83632', '#6b1f1f', 5); }),
    front: () => w(() => { run(); ctx.beginPath(); ctx.moveTo(-206, -196); ctx.bezierCurveTo(-196, -110, -120, -112, -40, -112); ctx.bezierCurveTo(60, -112, 116, -118, 138, -190); ctx.quadraticCurveTo(176, -180, 168, -130); ctx.bezierCurveTo(158, -70, 110, -50, 40, -50); ctx.lineTo(-110, -50); ctx.bezierCurveTo(-190, -52, -214, -130, -206, -196); ctx.closePath(); fs(ctx, '#d2453f', '#7d2424', 5); ctx.beginPath(); ctx.moveTo(-190, -160); ctx.bezierCurveTo(-176, -92, -110, -92, -40, -92); ctx.bezierCurveTo(70, -92, 126, -96, 146, -152); fs(ctx, null, '#f0c25a', 6); }) };
}
// ---- little oni and the hina dolls ------------------------------------------------------
function oni(ctx, o) {
  const { t = 0, m = 0, emo = 'normal', look = 0, lookY = 0, armL = .25, armR = .25, walk = null, holdL, holdR, headRot = 0 } = o, S = '#f07a68', D = '#94382f', bl = o.blink ?? blink(t, 6);
  wrap(ctx, o, () => {
    const ph = walk === null ? 0 : walk * TAU, bob = walk === null ? Math.sin(t * 2) * 2 : -Math.abs(Math.sin(ph)) * 10;
    for (const q of [-1, 1]) { const f = walk === null ? 0 : Math.sin(ph + (q > 0 ? Math.PI : 0)), up = walk === null ? 0 : Math.max(0, Math.cos(ph + (q > 0 ? Math.PI : 0))) * 13; line(ctx, [[q * 20, -56], [q * 21 + f * 20, -18 - up]], D, 30); line(ctx, [[q * 20, -56], [q * 21 + f * 20, -18 - up]], S, 22); el(ctx, q * 24 + f * 20, -8 - up, 22, 12); fs(ctx, S, D, 4); }
    ctx.save(); ctx.translate(0, bob); el(ctx, 0, -92, 47, 52); fs(ctx, S, D, 4); ctx.save(); el(ctx, 0, -92, 47, 52); ctx.clip(); ctx.fillStyle = '#ffd257'; ctx.fillRect(-60, -84, 120, 60); ctx.fillStyle = '#3d2f2a'; for (let i = 0; i < 7; i++) { ctx.beginPath(); const X = -50 + i * 17, Y = -76 + (i % 2) * 22; ctx.moveTo(X, Y); ctx.lineTo(X + 14, Y + 6); ctx.lineTo(X + 3, Y + 16); ctx.fill(); } ctx.restore(); line(ctx, [[-45, -84], [45, -84]], D, 4);
    if (o.under) o.under(ctx); const hl = limb(ctx, -38, -116, armL, -1, 56, 20, S, D), hr = limb(ctx, 38, -116, armR, 1, 56, 20, S, D);
    ctx.save(); ctx.translate(look * 5, -196); ctx.rotate(headRot + Math.sin(t * 1.3) * .015);
    for (let i = 0; i < 9; i++) { const a = Math.PI * (.98 + i * 1.04 / 8); el(ctx, Math.cos(a) * 72, Math.sin(a) * 56 - 12, 31); fs(ctx, '#f4c64e', '#a8781f', 4); }
    for (const q of [-1, 1]) { poly(ctx, [[q * 72, -8], [q * 108, -20], [q * 74, 22]]); fs(ctx, S, D, 4); }
    ctx.beginPath(); ctx.moveTo(-78, -8); ctx.bezierCurveTo(-80, -80, 80, -80, 78, -8); ctx.bezierCurveTo(82, 44, 42, 66, 0, 66); ctx.bezierCurveTo(-42, 66, -82, 44, -78, -8); ctx.closePath(); fs(ctx, S, D, 4);
    ctx.save(); ctx.globalAlpha *= .5; ctx.fillStyle = '#d9483c'; for (const q of [-1, 1]) { el(ctx, q * 48 + look * 9, 30, 15, 9); ctx.fill(); } ctx.restore();
    eyes(ctx, 6, 32, 15, emo, bl, look, '#3a1f1c', lookY); brows(ctx, -22, 32, 10, emo, look, '#8a5a1f'); mouth(ctx, look * 10, 36, 27, m, emo, '#8f2f2a'); if (emo !== 'cry') { poly(ctx, [[look * 10 + 12, 40], [look * 10 + 21, 40], [look * 10 + 17, 29]]); fs(ctx, '#fff', '#8f2f2a', 2); } if (emo === 'cry') tears(ctx, t, 22, 32, look, 1.2);
    for (let i = 0; i < 6; i++) { el(ctx, -60 + i * 24, -56 - Math.sin(i / 5 * Math.PI) * 16, 25); fs(ctx, '#f4c64e', '#a8781f', 4); } for (let i = 0; i < 6; i++) { el(ctx, -60 + i * 24, -60 - Math.sin(i / 5 * Math.PI) * 16, 20); fs(ctx, '#f4c64e', null); }
    ctx.beginPath(); ctx.moveTo(-20, -80); ctx.quadraticCurveTo(-8, -110, 6, -134); ctx.quadraticCurveTo(18, -108, 22, -80); ctx.closePath(); fs(ctx, '#fff3d0', '#a8781f', 4); line(ctx, [[-13, -93], [16, -93]], '#e0c080', 5); line(ctx, [[-6, -109], [13, -109]], '#e0c080', 4); ctx.restore();
    if (holdL) holdL(ctx, hl[0], hl[1]); if (holdR) holdR(ctx, hr[0], hr[1]); ctx.restore();
  });
}
const oniMask = (ctx, x, y, s, rot = 0) => { ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s); for (const q of [-1, 1]) { poly(ctx, [[q * 20, -42], [q * 46, -48], [q * 42, -86]]); fs(ctx, '#ffe08a', '#7d5a1f', 4); } ctx.beginPath(); ctx.moveTo(-58, -20); ctx.bezierCurveTo(-56, -66, 56, -66, 58, -20); ctx.bezierCurveTo(60, 30, 30, 52, 0, 52); ctx.bezierCurveTo(-30, 52, -60, 30, -58, -20); fs(ctx, '#e0524a', '#7d2424', 4); for (const q of [-1, 1]) { el(ctx, q * 22, -10, 14, 11); fs(ctx, '#fff', '#7d2424', 3); el(ctx, q * 22, -10, 5); fs(ctx, '#2b1d18', null); line(ctx, [[q * 8, -26], [q * 38, -36]], '#3d2020', 8); } rr(ctx, -30, 18, 60, 18, 8); fs(ctx, '#fff', '#7d2424', 3); for (let i = -2; i < 3; i++) line(ctx, [[i * 11, 19], [i * 11, 35]], '#7d2424', 2.5); ctx.restore(); };
function doll(ctx, o) { // seated hina doll; who: hime | tono | lady ; y = base
  const { t = 0, m = 0, emo = 'normal', look = 0, who = 'hime', alive = 1, worn = 0, headRot = 0 } = o, bl = alive ? (o.blink ?? blink(t, who.length)) : 0, S = worn ? '#e8c9a4' : '#fff1e6', D = '#6b3a44', K = who === 'hime' ? ['#d9485a', '#f3a23c', '#6fae6a', '#8a6fc0'] : who === 'tono' ? (worn ? ['#4f5a70', '#7d8698', '#8a7f6a', '#6b7a8a'] : ['#2f4478', '#6f8fc8', '#e9c25a', '#4a6aa0']) : ['#fff', '#d9485a', '#fff', '#d9485a'];
  wrap(ctx, o, () => {
    ctx.save(); ctx.translate(0, alive ? Math.sin(t * 1.8) * 1.5 : 0); if (who !== 'lady') K.slice().reverse().forEach((c, i) => { const w = 118 - i * 9, h = 96 + i * 5; ctx.beginPath(); ctx.moveTo(-w, 0); ctx.quadraticCurveTo(-w * .86, -h * .8, -32, -h - 8); ctx.lineTo(32, -h - 8); ctx.quadraticCurveTo(w * .86, -h * .8, w, 0); ctx.closePath(); fs(ctx, c, D, 3.5); }); else { ctx.beginPath(); ctx.moveTo(-70, 0); ctx.quadraticCurveTo(-60, -70, -28, -104); ctx.lineTo(28, -104); ctx.quadraticCurveTo(60, -70, 70, 0); ctx.closePath(); fs(ctx, '#fff', D, 3.5); ctx.beginPath(); ctx.moveTo(-70, 0); ctx.lineTo(-46, -46); ctx.lineTo(46, -46); ctx.lineTo(70, 0); ctx.closePath(); fs(ctx, '#d9485a', D, 3.5); }
    if (who === 'hime') for (let i = 0; i < 9; i++) { const X = -64 + (i * 47) % 130, Y = -14 - (i * 31) % 60; for (let k = 0; k < 5; k++) { const a = k / 5 * TAU; el(ctx, X + Math.cos(a) * 5, Y + Math.sin(a) * 5, 4.4); fs(ctx, '#ffd9a0', null); } } line(ctx, [[-22, -112], [0, -78]], '#fff', 8); line(ctx, [[22, -112], [0, -78]], '#fff', 8);
    if (who === 'hime') { ctx.beginPath(); ctx.moveTo(-40, -44); ctx.lineTo(0, -66); ctx.lineTo(40, -44); ctx.quadraticCurveTo(0, -20, -40, -44); fs(ctx, '#ffd46b', '#a8781f', 3); el(ctx, 0, -42, 8); fs(ctx, '#d9485a', null); } if (who === 'tono') { line(ctx, [[0, -86], [0, -30]], '#a8703f', 11); for (const q of [-1, 1]) { el(ctx, q * 13, -52, 12, 9); fs(ctx, S, D, 2.5); } }
    ctx.translate(look * 4, -164); ctx.rotate(headRot); if (who !== 'tono') { ctx.beginPath(); ctx.moveTo(-70, 0); ctx.bezierCurveTo(-84, -86, 84, -86, 70, 0); ctx.bezierCurveTo(78, 40, 70, 62, 54, 76); ctx.lineTo(-54, 76); ctx.bezierCurveTo(-70, 62, -78, 40, -70, 0); fs(ctx, '#2d2630', '#1b161d', 3); } else { el(ctx, 0, -34, 64, 40); fs(ctx, '#2d2630', '#1b161d', 3); }
    el(ctx, 0, 4, 60, 55); fs(ctx, S, '#b98a7a', 3); ctx.save(); ctx.globalAlpha *= .45; ctx.fillStyle = '#ff9d8c'; for (const q of [-1, 1]) { el(ctx, q * 36 + look * 7, 22, 12, 7); ctx.fill(); } ctx.restore(); eyes(ctx, 6, 24, 10.5, emo, bl, look, '#2b2026', o.lookY || 0); for (const q of [-1, 1]) { el(ctx, q * 23 + look * 6, -24, 9, 4.5); fs(ctx, 'rgba(60,45,55,.55)', null); } mouth(ctx, look * 8, 27, 15, m, emo, '#c2374a'); if (emo === 'cry') tears(ctx, t, 18, 24, look, .8);
    if (who !== 'tono') { ctx.beginPath(); ctx.moveTo(-62, 10); ctx.bezierCurveTo(-68, -66, 68, -66, 62, 10); ctx.quadraticCurveTo(56, -24, 0, -42); ctx.quadraticCurveTo(-56, -24, -62, 10); fs(ctx, '#2d2630', '#1b161d', 3); } if (who === 'hime') { poly(ctx, [[-40, -50], [-30, -84], [-14, -62], [0, -98], [14, -62], [30, -84], [40, -50]]); fs(ctx, '#ffd46b', '#a8781f', 3); el(ctx, 0, -66, 6); fs(ctx, '#d9485a', null); } if (who === 'tono') { ctx.beginPath(); ctx.moveTo(-58, -18); ctx.bezierCurveTo(-50, -64, 50, -64, 58, -18); ctx.quadraticCurveTo(0, -42, -58, -18); fs(ctx, '#2d2630', '#1b161d', 3); if (!worn) { rr(ctx, -20, -86, 40, 36, 8); fs(ctx, '#2d2630', '#1b161d', 3); ctx.beginPath(); ctx.moveTo(12, -80); ctx.quadraticCurveTo(26, -140, 6, -160); fs(ctx, null, '#2d2630', 11); } } ctx.restore();
  });
}
// ---- a spoken word, seen on a rainy day: a floating ball with its name on it. spike 0..1, core = red light inside, bloom 0..1 = turns into a carnation
function carnation(ctx, x, y, s, { stem = 1, t = 0, col = '#e2434a' } = {}) { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); if (stem) { line(ctx, [[0, 20], [4, 170]], '#4f8a4a', 11); for (const q of [-1, 1]) { ctx.beginPath(); ctx.moveTo(3, 110); ctx.quadraticCurveTo(q * 50, 90, q * 66, 40); ctx.quadraticCurveTo(q * 30, 70, 3, 120); fs(ctx, '#6fae5a', '#3f6f3a', 3); } ctx.beginPath(); ctx.moveTo(-26, 14); ctx.lineTo(-13, 58); ctx.lineTo(15, 58); ctx.lineTo(28, 14); fs(ctx, '#5f9f54', '#3f6f3a', 4); } const L = [[84, 13, col, -8], [66, 11, '#ee5a5c', -18], [46, 9, '#f67a74', -28], [26, 7, '#fb9a8e', -34]]; for (const [r, n, c, yy] of L) { ctx.beginPath(); for (let i = 0; i <= n * 4; i++) { const a = i / (n * 4) * TAU, k = r * (1 + .1 * Math.cos(a * n + r)) * (Math.sin(a) > 0 ? .78 : 1); ctx[i ? 'lineTo' : 'moveTo'](Math.cos(a) * k * 1.05, yy + Math.sin(a) * k * .86); } ctx.closePath(); fs(ctx, c, '#a02a36', 4); } ctx.restore(); }
function word(ctx, o) { const { t = 0, name = '', col = '#fff', ink = '#4a3a4a', spike = 0, emo = 'normal', m = 0, look = 0, lookY = 0, core = 0, bloom = 0, r = 100, lift = 210, gl = 0, blink: bk } = o, bl = bk ?? blink(t, name.length + 2);
  wrap(ctx, o, () => { ctx.translate(0, -lift + Math.sin(t * 1.8) * 8); if (gl) glow(ctx, 0, 0, r * 3, gl, '255,240,190'); if (o.walk != null) ctx.rotate(Math.sin(o.walk * TAU) * .12);
    if (bloom > .5) { carnation(ctx, 0, 0, (bloom - .5) * 2 * r / 78, { stem: 1, t }); } else { if (spike > 0) for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + .1 * Math.sin(t * 3 + i), h = r * (.42 + .16 * Math.sin(t * 5 + i * 2)) * spike, c = Math.cos(a), q = Math.sin(a); ctx.beginPath(); ctx.moveTo(c * r - q * 19, q * r + c * 19); ctx.lineTo(c * (r + h), q * (r + h)); ctx.lineTo(c * r + q * 19, q * r - c * 19); ctx.closePath(); fs(ctx, col, ink, 5); } el(ctx, 0, 0, r * (1 - bloom * .6)); fs(ctx, col, ink, 6); el(ctx, -r * .38, -r * .5, r * .3, r * .16, -.5); fs(ctx, 'rgba(255,255,255,.28)', null); if (core) { glow(ctx, 0, r * .1, r * .9, core * (.75 + .25 * Math.sin(t * 5)), '255,90,90'); }
      const dk = o.dark, c = dk ? '#fff6e6' : '#33242e'; if (dk) { for (const q of [-1, 1]) { el(ctx, q * 34 + look * 9, -16, 23, 27); fs(ctx, '#fffaf0', null); } } eyes(ctx, -16, 34, 17, emo, bl, look, dk ? '#33242e' : c, lookY); brows(ctx, -48, 34, 16, emo, look, c); mouth(ctx, look * 7, 14, 30, m, emo, dk ? '#fff6e6' : ink); for (const q of [-1, 1]) { el(ctx, q * 66, 10, 15, 9); fs(ctx, 'rgba(255,130,130,.55)', null); } if (emo === 'cry' || emo === 'tear') tears(ctx, t, -2, 34, look);
      if (name) text(ctx, name, 0, r * .62, Math.min(34, r * 1.5 / name.length), 'KiwiB', c); } }); }
module.exports = { word, carnation, eyes, brows, mouth, tears, blink, oni, oniMask, doll, PEOPLE, scarf, santa, deer, sleigh, poko, frog, human, cat, umbrella, leaf, envelope, INK };
Object.assign(module.exports, require('./chars2'));

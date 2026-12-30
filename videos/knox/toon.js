// The drawn look: round white eyes with ink rims, brush strokes on the clothes, sculpted hair, soft painted fire, cobblestones.
import * as THREE from './assets/vendor/three.module.js';
import { canvasTex, rng } from './world.js';
import { relief, dome, normalOf } from './solid.js';
const INK = '#141014', HB = '#17141d', PI = Math.PI;
export const hex = c => typeof c === 'string' ? c : '#' + c.toString(16).padStart(6, '0');

// a brush stroke through points: thin at both ends, thick in the middle
export function brush(g, pts, w = 6, c = INK) {
  const n = 22, P = [], q = u => { const m = pts.length / 2 - 1; if (m === 1) return [pts[0] + (pts[2] - pts[0]) * u, pts[1] + (pts[3] - pts[1]) * u]; if (m === 2) { const v = 1 - u; return [v * v * pts[0] + 2 * v * u * pts[2] + u * u * pts[4], v * v * pts[1] + 2 * v * u * pts[3] + u * u * pts[5]]; } const v = 1 - u; return [0, 1].map(k => v ** 3 * pts[k] + 3 * v * v * u * pts[2 + k] + 3 * v * u * u * pts[4 + k] + u ** 3 * pts[6 + k]); };
  for (let i = 0; i <= n; i++) P.push(q(i / n)); g.fillStyle = c; g.beginPath(); const S = [1, -1].map(s => P.map((p, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(n, i + 1)], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1, k = s * w / 2 * (.18 + .82 * Math.sin(PI * i / n) ** .7); return [p[0] - dy / l * k, p[1] + dx / l * k]; }));
  S[0].forEach(p => g.lineTo(...p)); S[1].reverse().forEach(p => g.lineTo(...p)); g.closePath(); g.fill();
}

// ---------- faces: 512 x 512 units. gx = where the pupils look (-1, 0, 1) ----------
export function toonFace(name, closed = false, gx = 0, skin = '#ffe9d6', say = -1) {
  let mute = say >= 0;
  const up = [], stroke = (pts, w, v) => up.push(q => { q.globalCompositeOperation = 'lighten'; q.filter = 'blur(1.5px)'; brush(q, pts, w * 1.5, `rgb(${v},${v},${v})`); });
  const lidC = '#' + new THREE.Color(skin).multiplyScalar(.74).getHexString(), T = canvasTex(768, 768, g => {
    g.scale(1.5, 1.5); g.lineCap = g.lineJoin = 'round'; const A = 184, B = 328, Y = 214;
    // lid: 0 open .. 1 shut from above; tilt slants the lid; low: the cheek pushes up from below
    const eye = (x, { rx = 58, ry = 66, y = Y, pr = 11, ph = 23, lid = 0, tilt = 0, low = 0, px = 0, py = 0, ir = '#7a4424' } = {}) => {
      up.push(dome(x, y, rx * 1.03, ry * 1.03, closed ? .8 : 1)); const cap = () => { g.fillStyle = lidC; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(70,24,24,.55)'; g.lineWidth = 5; g.stroke(); }; if (closed) { cap(); brush(g, [x - 52, y + 18, x, y + 58, x + 52, y + 18], 13); return; } if (lid || low) cap();
      const s = x < 256 ? 1 : -1, ly = y - ry + 2 * ry * lid, lh = y + ry - 2 * ry * low; g.save(); g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.clip(); if (lid || low) { g.beginPath(); g.moveTo(x - rx - 9, lid ? ly - s * tilt : 0); g.lineTo(x + rx + 9, lid ? ly + s * tilt : 0); g.lineTo(x + rx + 9, lh); g.lineTo(x - rx - 9, lh); g.clip(); }
      g.fillStyle = '#fff'; g.fillRect(x - 90, y - 90, 180, 180); g.fillStyle = 'rgba(90,110,170,.22)'; g.beginPath(); g.rect(x - 90, y - 90, 180, 180); g.ellipse(x, y + 12, rx * 1.02, ry * 1.02, 0, 0, 7, true); g.fill('evenodd');
      const X = x + px + gx * 21, Q = y + 4 + py; { const R = pr > 6 ? 1.22 : 1, P = pr * R, K = ph * (R * .5 + .5), q = g.createLinearGradient(0, Q - K, 0, Q + K); q.addColorStop(0, '#0c0610'); q.addColorStop(.55, '#1a0d14'); q.addColorStop(1, pr > 6 ? ir : '#1a0d14'); g.fillStyle = q; g.beginPath(); g.ellipse(X, Q, P, K, 0, 0, 7); g.fill(); g.strokeStyle = '#0c0610'; g.lineWidth = 3; g.stroke(); if (pr > 6) { g.fillStyle = '#fff'; g.beginPath(); g.ellipse(X - P * .28, Q - K * .45, P * .4, K * .26, -.3, 0, 7); g.fill(); g.globalAlpha = .75; g.beginPath(); g.arc(X + P * .38, Q + K * .48, P * .2, 0, 7); g.fill(); g.globalAlpha = 1; } }
      g.strokeStyle = INK; g.lineWidth = 17; g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, 7); g.stroke(); g.restore();
      if (lid) brush(g, [x - rx - 7, ly - s * tilt, x, ly - 4, x + rx + 7, ly + s * tilt], 13); if (low) brush(g, [x - rx, lh + 3, x, lh - 5, x + rx, lh + 3], 9);
    };
    const shut = x => { up.push(dome(x, Y + 4, 54, 50, .75)); g.fillStyle = lidC; g.beginPath(); g.ellipse(x, Y + 4, 54, 50, 0, 0, 7); g.fill(); brush(g, [x - 52, Y + 24, x, Y - 22, x + 52, Y + 24], 14); };
    const eyes = o => { eye(A, o); eye(B, o); };
    const brow = (k = 0, y = 122, w = 12, len = 42) => { for (const [x, s] of [[A, 1], [B, -1]]) stroke([x - s * len, y + k, x, y - 12, x + s * len, y - k], w, 88), brush(g, [x - s * len, y + k, x, y - 12, x + s * len, y - k], w); };           // k > 0: worried, k < 0: angry
    const CE = { pr: 14, ph: 27, ir: '#58e01f' }, cb = (tilt, up2 = 0, up1 = 0) => { brush(g, [A - 48, 132 - up1 - tilt * .4, A, 118 - up1, A + 50, 130 - up1 - tilt], 21, HB); brush(g, [B - 50, 130 - up2 - tilt, B, 118 - up2, B + 48, 132 - up2 - tilt * .4], 21, HB); g.strokeStyle = skin; g.lineWidth = 7; g.beginPath(); g.moveTo(B + 22, 140 - up2); g.lineTo(B + 14, 104 - up2); g.stroke(); };
    const line = (w, ...p) => brush(g, p, w), stress = () => { for (const [x, s] of [[A, -1], [B, 1]]) { line(6, x + s * 40, 292, x + s * 58, 300, x + s * 74, 292); line(5, x + s * 48, 306, x + s * 60, 312, x + s * 70, 307); } };
    const rim = f => mute || up.push(q => { q.globalCompositeOperation = 'lighten'; q.filter = 'blur(2px)'; q.strokeStyle = '#3c3c3c'; q.lineWidth = 20; const s = g; g = q; q.beginPath(); f(); q.closePath(); q.stroke(); g = s; }), mouth = (f, fill = '#3a0d16', w = 9) => { rim(f); g.fillStyle = fill; g.strokeStyle = INK; g.lineWidth = w; g.beginPath(); f(); g.closePath(); g.fill(); g.stroke(); }, inside = (f, h) => { g.save(); g.beginPath(); f(); g.closePath(); g.clip(); h(); g.restore(); };
    const tongue = (x, y, r) => { g.fillStyle = '#ee6f86'; g.beginPath(); g.ellipse(x, y, r, r * .62, 0, 0, 7); g.fill(); }, teeth = (x, y, w, h) => { g.fillStyle = '#fff'; g.fillRect(x, y, w, h); };
    const grin = () => { g.moveTo(182, 334); g.quadraticCurveTo(256, 356, 330, 334); g.quadraticCurveTo(322, 424, 256, 426); g.quadraticCurveTo(190, 424, 182, 334); }, sm = (w = 10) => { line(w, 204, 350, 256, 398, 308, 350); line(8, 196, 344, 202, 354, 213, 355); line(8, 316, 344, 310, 354, 299, 355); };
    const F = {
      smile() { brow(-2, 118, 10); eyes(); sm(); },
      happy() { brow(3, 108, 11); eyes({ ph: 25, pr: 13 }); mouth(grin); inside(grin, () => { teeth(170, 330, 180, 30); tongue(256, 428, 40); }); g.strokeStyle = INK; g.lineWidth = 9; g.beginPath(); grin(); g.closePath(); g.stroke(); },
      talk() { brow(0, 114, 11); eyes(); const f = () => { g.moveTo(212, 346); g.quadraticCurveTo(256, 338, 302, 346); g.quadraticCurveTo(300, 408, 256, 412); g.quadraticCurveTo(214, 408, 212, 346); }; mouth(f); inside(f, () => { teeth(200, 338, 110, 20); tongue(256, 412, 28); }); },
      talk2() { brow(0, 118, 11); eyes(); mouth(() => g.ellipse(256, 368, 27, 16, 0, 0, 7)); },
      shock() { brow(12, 100, 11, 38); eyes({ rx: 67, ry: 73, pr: 5, ph: 9, y: 212 }); stress(); const f = () => { g.moveTo(222, 352); g.quadraticCurveTo(256, 326, 292, 352); g.quadraticCurveTo(312, 440, 256, 448); g.quadraticCurveTo(200, 440, 222, 352); }; mouth(f); inside(f, () => tongue(256, 446, 32)); line(5, 236, 300, 244, 286, 240, 272); line(5, 276, 300, 268, 286, 272, 272); },
      gasp() { brow(16, 112, 12); eyes({ pr: 9, ph: 17 }); const f = () => { g.moveTo(196, 420); g.quadraticCurveTo(206, 340, 262, 338); g.quadraticCurveTo(312, 346, 324, 416); g.quadraticCurveTo(290, 398, 262, 410); g.quadraticCurveTo(230, 424, 196, 420); }; mouth(f); inside(f, () => { teeth(190, 332, 140, 24); }); stress(); },
      wonder() { brow(6, 100, 11); eyes({ pr: 13, ph: 26, py: -8 }); mouth(() => g.ellipse(256, 380, 15, 19, 0, 0, 7)); },
      sad() { brow(20, 124, 12); eyes({ lid: .3, tilt: -13, py: 14, pr: 12, ph: 22 }); line(11, 208, 398, 256, 350, 304, 398); line(6, 236, 418, 256, 412, 276, 418); },
      worried() { brow(20, 108, 12); eyes({ pr: 8, ph: 15 }); line(10, 206, 392, 226, 352, 256, 374); line(10, 250, 372, 284, 398, 308, 358); stress(); },
      deadpan() { eyes({ lid: .4, pr: 12, ph: 22, py: 10 }); line(11, 210, 374, 256, 370, 304, 374); line(6, 244, 392, 256, 395, 270, 392); },
      smug() { brush(g, [A - 44, 108, A, 82, A + 44, 104], 12); brush(g, [B - 44, 140, B, 130, B + 46, 112], 12); eye(A, { lid: .24, tilt: 5, py: 6, px: 10 }); eye(B, { lid: .38, tilt: 9, py: 8, px: 10 }); const f = () => { g.moveTo(216, 372); g.quadraticCurveTo(276, 378, 326, 334); g.quadraticCurveTo(326, 398, 270, 404); g.quadraticCurveTo(232, 402, 216, 372); }; mouth(f, '#fff'); line(6, 252, 376, 254, 388, 256, 400); line(6, 288, 366, 292, 380, 292, 396); line(8, 318, 326, 330, 330, 336, 342); },
      blink() { brow(-2, 126, 11); for (const x of [A, B]) shut(x); sm(); },
      wink() { brow(-2, 112, 11); eye(A); shut(B); sm(); },
      // ---------- the faces of Knox: almost nothing moves, that is the joke ----------
      cool() { cb(0, 0); eyes({ ...CE, lid: .4 }); line(12, 214, 382, 262, 380, 304, 372); line(8, 302, 364, 308, 370, 306, 380); },
      side() { cb(2, 0); eyes({ ...CE, lid: .4, px: 28 }); line(12, 224, 382, 262, 378, 300, 382); },
      brow() { cb(-4, 46); eye(A, { ...CE, lid: .4 }); eye(B, { ...CE, lid: .14 }); line(12, 214, 380, 262, 384, 306, 372); },
      smirk() { cb(0, 14); eyes({ ...CE, lid: .38, px: 8 }); const f = () => { g.moveTo(216, 374); g.quadraticCurveTo(280, 382, 330, 338); g.quadraticCurveTo(326, 396, 268, 402); g.quadraticCurveTo(230, 400, 216, 374); }; mouth(f, '#fff'); line(8, 322, 328, 334, 332, 340, 346); },
      sip() { cb(0, 0); eyes({ ...CE, lid: .5 }); mouth(() => g.ellipse(256, 380, 17, 14, 0, 0, 7), '#8a2f3a', 9); for (const s of [-1, 1]) line(6, 256 + s * 62, 366, 256 + s * 72, 380, 256 + s * 62, 394); },
      huh() { cb(4, 20); eyes({ ...CE, lid: .08, pr: 9, ph: 17 }); line(11, 226, 382, 256, 379, 288, 382); },
      twitch() { cb(8, 34); eye(A, { ...CE, lid: .48, low: .1 }); eye(B, { rx: 64, ry: 70, pr: 7, ph: 13 }); g.strokeStyle = INK; g.lineWidth = 11; g.beginPath(); g.moveTo(212, 384); for (let i = 1; i <= 5; i++) g.lineTo(212 + i * 18, 382 + (i % 2 ? 7 : -5)); g.stroke(); stress(); },
      shook() { cb(16, 62, 62); eye(A, { rx: 70, ry: 78, pr: 5, ph: 8, y: 208 }); eye(B, { rx: 70, ry: 78, pr: 5, ph: 8, y: 208 }); const f = () => { g.moveTo(206, 340); g.quadraticCurveTo(256, 322, 306, 340); g.quadraticCurveTo(334, 456, 256, 460); g.quadraticCurveTo(178, 456, 206, 340); }; mouth(f); inside(f, () => { teeth(180, 322, 160, 26); tongue(256, 456, 46); }); stress(); },
      frozen() { brow(18, 104, 11); eyes({ pr: 5, ph: 9 }); mouth(() => g.roundRect(196, 346, 120, 50, 12), '#fff', 9); line(6, 196, 371, 256, 371, 316, 371); for (const x of [226, 256, 286]) line(6, x, 348, x, 371, x, 394); },
    }; for (const x of [A - 62, B + 62]) { const q = g.createRadialGradient(x, 306, 2, x, 306, 44); q.addColorStop(0, 'rgba(255,96,96,.3)'); q.addColorStop(1, 'rgba(255,96,96,0)'); g.fillStyle = q; g.fillRect(x - 46, 260, 92, 92); } if (say < 0) F[name](); else { g.save(); g.beginPath(); g.rect(0, 0, 512, 322); g.clip(); F[name](); g.restore(); mute = false;
      // the mouth follows the word
      const m = [() => { line(11, 214, 368, 256, 378, 298, 368); line(6, 238, 390, 256, 394, 274, 390); },
        () => { const f = () => g.roundRect(198, 346, 116, 36, 17); mouth(f); inside(f, () => { teeth(190, 340, 140, 17); teeth(190, 369, 140, 16); }); },
        () => { const f = () => g.ellipse(256, 370, 40, 25, 0, 0, 7); mouth(f); inside(f, () => { teeth(206, 338, 100, 18); tongue(256, 396, 26); }); },
        () => { const f = () => { g.moveTo(200, 346); g.quadraticCurveTo(256, 332, 312, 346); g.quadraticCurveTo(314, 432, 256, 436); g.quadraticCurveTo(198, 432, 200, 346); }; mouth(f); inside(f, () => { teeth(190, 330, 132, 26); tongue(256, 432, 38); }); },
        () => { const f = () => g.ellipse(256, 374, 24, 28, 0, 0, 7); mouth(f, '#3a0d16', 13); inside(f, () => tongue(256, 402, 16)); },
        () => { const f = () => g.roundRect(212, 350, 88, 26, 12); mouth(f); inside(f, () => teeth(200, 344, 112, 19)); line(7, 226, 392, 256, 398, 286, 392); }][say]; m(); }
  }); T.userData = relief(up); return T;
}

// ---------- brush work shared by all clothes. 256 x 256 units for a torso, 128 x 256 for a limb ----------
export const air = (g, W, H, k = .3) => { // airbrushed shade: dark sides and hem, a soft light from above
  let q = g.createLinearGradient(0, 0, W, 0); q.addColorStop(0, `rgba(12,8,40,${k})`); q.addColorStop(.16, 'rgba(12,8,40,0)'); q.addColorStop(.84, 'rgba(12,8,40,0)'); q.addColorStop(1, `rgba(12,8,40,${k})`); g.fillStyle = q; g.fillRect(0, 0, W, H);
  q = g.createLinearGradient(0, 0, 0, H); q.addColorStop(0, 'rgba(255,255,255,.17)'); q.addColorStop(.3, 'rgba(255,255,255,0)'); q.addColorStop(.7, 'rgba(12,8,40,0)'); q.addColorStop(1, `rgba(12,8,40,${k * .9})`); g.fillStyle = q; g.fillRect(0, 0, W, H);
};
export const folds = (g, W, H, seed = 1) => { g.filter = 'blur(2.5px)'; const c = 'rgba(14,8,40,.3)', s = 'rgba(14,8,40,.2)', R = rng(seed + 3), j = () => (R() - .5) * 10;
  for (const [a, d] of [[0, 1], [W, -1]]) { brush(g, [a + d * 2, 52 + j(), a + d * 26, 66, a + d * 44, 92 + j()], 15, s); brush(g, [a, 50 + j(), a + d * 22, 60, a + d * 40, 84 + j()], 5, c); brush(g, [a, 78, a + d * 12, 84, a + d * 20, 98 + j()], 4, c); brush(g, [a, 206 + j(), a + d * 22, 200, a + d * 46, 212], 13, s); brush(g, [a, 202 + j(), a + d * 18, 196, a + d * 38, 206], 4.5, c); brush(g, [a, 64 + j(), a + d * 24, 74, a + d * 40, 100 + j()], 8, 'rgba(255,255,255,.2)'); brush(g, [a, 216 + j(), a + d * 22, 211, a + d * 44, 221], 8, 'rgba(255,255,255,.18)'); brush(g, [a + d * 8, 130 + j(), a + d * 34, 142, a + d * 62, 134], 13, s); brush(g, [a + d * 8, 140 + j(), a + d * 34, 152, a + d * 62, 144], 8, 'rgba(255,255,255,.14)'); } g.filter = 'none'; };
export const belt = (c = '#6b3a1c') => (g, W, H) => { g.fillStyle = c; g.fillRect(0, H * .885, W, H * .115); g.fillStyle = 'rgba(255,255,255,.14)'; g.fillRect(0, H * .89, W, 5); g.fillStyle = INK; g.fillRect(0, H * .878, W, 4); };
export const buckle = (g, W, H) => { g.strokeStyle = INK; g.lineWidth = 13; g.strokeRect(W * .5 - 14, H * .9, 28, 20); g.strokeStyle = '#e8edf5'; g.lineWidth = 7; g.strokeRect(W * .5 - 14, H * .9, 28, 20); };
export const inkHem = (g, W, H) => { g.fillStyle = 'rgba(14,8,26,.75)'; g.fillRect(0, H * .892, W, 3); };
export const sleeveInk = cuff => (g, W, h) => { const y = h * cuff, c = 'rgba(14,8,40,.3)'; g.filter = 'blur(2.5px)'; g.fillStyle = 'rgba(14,8,40,.24)'; g.fillRect(0, y, W, 15);  if (cuff > .3) { brush(g, [-4, y - 12, W * .3, y - 9, W * .62, y - 13], 3.6, c); brush(g, [W * .12, y * .52, W * .4, y * .6, W * .5, y * .78], 5, c); brush(g, [W, y * .3, W * .74, y * .36, W * .62, y * .56], 4.6, c); brush(g, [W, y * .3, W * .7, y * .42, W * .6, y * .62], 14, 'rgba(14,8,40,.17)'); } };
export const legInk = (g, W, h) => { const c = 'rgba(8,5,30,.34)'; g.filter = 'blur(2.5px)'; brush(g, [0, 106, W * .3, 115, W * .52, 108], 8, 'rgba(255,255,255,.16)'); brush(g, [W, 123, W * .66, 133, W * .5, 125], 8, 'rgba(255,255,255,.16)'); brush(g, [0, 96, W * .3, 104, W * .52, 98], 4.5, c); brush(g, [W, 112, W * .66, 122, W * .5, 114], 4.5, c); brush(g, [0, 176, W * .24, 184, W * .42, 178], 4, c); brush(g, [W * .5, 10, W * .53, 90, W * .48, 190], 9, 'rgba(255,255,255,.08)'); };
export const kicks = (c, side) => (g, W, h) => { const y = h * .845; g.fillStyle = hex(c); g.fillRect(0, y, W, h); g.fillStyle = '#fbfbfb'; g.fillRect(0, y, W, 7); g.fillRect(0, h * .952, W, h); g.fillStyle = INK; g.fillRect(0, y - 4, W, 4); g.fillRect(0, h * .945, W, 3); if (side === 'f') { g.fillStyle = '#fbfbfb'; g.fillRect(W * .28, y + 12, W * .44, 5); g.fillRect(W * .33, y + 20, W * .34, 4); } else brush(g, [W * .2, h * .93, W * .5, h * .87, W * .84, h * .885], 7, '#fbfbfb'); };

// ---------- hair ----------
const streaks = canvas => { }; let hairTex = null, hairN = null;
export function hairMat(color) {
  hairTex ??= canvasTex(256, 256, g => { g.fillStyle = '#e4e4e4'; g.fillRect(0, 0, 256, 256); const R = rng(77); for (let i = 0; i < 260; i++) { const x = R() * 256, k = R(), w = 1.2 + R() * 3.6; brush(g, [x, -10 + R() * 60, x + (R() - .5) * 26, 130, x + (R() - .5) * 34, 150 + R() * 120], w, k < .5 ? `rgba(40,20,20,${.12 + R() * .3})` : `rgba(255,255,255,${.2 + R() * .5})`); } });
  hairTex.wrapS = hairTex.wrapT = THREE.RepeatWrapping; const c = new THREE.Color(color), h = {}; c.getHSL(h); c.setHSL(h.h, Math.min(1, h.s * 1.08), Math.min(.93, h.l * 1.12 + .025)); return new THREE.MeshStandardMaterial({ color: c, map: hairTex, normalMap: hairN ??= normalOf(hairTex, 1.6, 256), roughness: .46, side: THREE.DoubleSide });
}
const V = (x, y, z) => new THREE.Vector3(x, y, z);
// locks: [x,y,z, dx,dy,dz, length, width, bendx,bendy,bendz]
export function locks(list, thick = .5) {
  const pos = [], uv = [], idx = [], N = 12, M = 12; list.forEach(([x, y, z, dx, dy, dz, len, wd, bx = 0, by = 0, bz = 0], li) => { const b = V(x, y, z), d = V(dx, dy, dz).normalize(), be = V(bx, by, bz), out = V(x, y * .5 + .15, z).normalize(), at = pos.length / 3, u0 = (li * .37) % 1;
    for (let i = 0; i <= M; i++) { const t = i / M, p = b.clone().addScaledVector(d, len * t).addScaledVector(be, len * t * t), T = d.clone().multiplyScalar(len).addScaledVector(be, 2 * len * t).normalize(), S = V().crossVectors(T, out); if (S.lengthSq() < 1e-4) S.set(1, 0, 0); S.normalize(); const Nn = V().crossVectors(S, T).normalize(), w = wd * Math.pow(Math.max(0, 1 - Math.pow(t, 2.1)), .8) * (.82 + .3 * Math.sin(PI * Math.min(1, t * 1.5))) + .004;
      for (let k = 0; k <= N; k++) { const a = k / N * 2 * PI, c = Math.cos(a), s = Math.sin(a), r = s > 0 ? 1.15 - .3 * Math.abs(c) : .6; const q = p.clone().addScaledVector(S, c * w).addScaledVector(Nn, s * w * thick * r); pos.push(q.x, q.y, q.z); uv.push(u0 + c * .13, t * .9); } }
    for (let i = 0; i < M; i++) for (let k = 0; k < N; k++) { const a = at + i * (N + 1) + k, c = a + N + 1; idx.push(a, a + 1, c, c, a + 1, c + 1); } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
export function hairLocks(style, seed = 1) {
  const R = rng(seed * 91 + 7), r = (a, b) => a + (b - a) * R(), L = [], ring = (n, a0, a1, f) => { for (let i = 0; i < n; i++) f(a0 + (a1 - a0) * (n > 1 ? i / (n - 1) : .5), i); };   // angle 0 = front, + = her left
  const on = (a, y, k = .64) => [Math.sin(a) * k, y, Math.cos(a) * k];
  if (style === 'swoop') { // short sides, a thick tousled top swept to one side
    const sw = seed % 2 ? 1 : -1;
    ring(7, -1.25, 1.25, (a, i) => { const [x, , z] = on(a, 0, .5); L.push([x, .4, z, x * .5 + sw * .35, .8, z * .9, r(.42, .52), .27, sw * .35, -.05, -.3]); });
    ring(6, -1.7, 1.7, a => { const [x, , z] = on(a, 0, .34); L.push([x, .5, z, x * .8 + sw * .3, 1, z * .3, r(.44, .6), .29, sw * .3, -.1, -.2]); });
    ring(5, -2.4, 2.4, a => { const [x, , z] = on(a, 0, .16); L.push([x, .54, z - .16, x * 1.4 + sw * .3, 1, -.3, r(.42, .56), .3, sw * .25, -.12, -.3]); });
    ring(8, 1.7, 4.58, a => { const [x, , z] = on(a, 0, .56); L.push([x, .4, z, x * .9, .5, z * .9, r(.3, .4), .27, 0, -.1, 0]); L.push([x * 1.1, .42, z * 1.1, x * .2, -1, z * .2, r(.55, .7), .26, -x * .15, 0, -z * .15]); });
    for (const s of [-1, 1]) for (const [z, l] of [[.3, .42], [.1, .5], [-.12, .56]]) L.push([s * .63, .42, z, s * .12, -1, .05, l, .19, -s * .1, 0, 0]);
  }
  if (style === 'bowl') { // a heavy mop falling over the brow
    ring(11, -1.4, 1.4, (a, i) => { const [x, , z] = on(a, 0, .34); L.push([x * .6, .66, z * .5, x * 1.4 + .25, .1, z * 1.5, .66, .2, .12, -.62, .1]); });
    ring(10, 1.5, 4.78, a => { const [x, , z] = on(a, 0, .3); L.push([x, .66, z, x * 1.6, .05, z * 1.6, .95, .24, 0, -.95, 0]); });
    for (const s of [-1, 1]) for (const z of [.34, .12, -.12]) L.push([s * .6, .42, z, s * .25, -1, .1, r(.5, .66), .16, s * .1, 0, .1]);
    ring(6, -1.1, 1.1, a => { const [x, , z] = on(a, 0, .1); L.push([x, .7, z, x + r(-.5, .5), .35, .3, .5, .16, r(-.3, .3), -.3, .2]); });
  }
  if (style === 'long') { // side parting, straight locks to the shoulders
    ring(7, -1.45, .5, a => { const [x, , z] = on(a, 0, .62); L.push([.2, .68, .3, x - .2, -.05, z - .1, .74, .2, -.12, -.42, .2]); }); ring(4, .4, 1.4, a => { const [x, , z] = on(a, 0, .62); L.push([.2, .68, .28, x, 0, z * .7, .62, .19, .22, -.5, .1]); });
    ring(16, 1.15, 5.13, a => { const [x, , z] = on(a, 0, .66); L.push([x, .4, z, x * .22, -1, z * .22, r(1.25, 1.5), .24, -x * .12, 0, -z * .1]); }); ring(9, 1.6, 4.68, a => { const [x, , z] = on(a, 0, .2); L.push([x, .68, z, x * 2.6, .1, z * 2.6, .8, .26, 0, -.6, 0]); });
    for (const s of [-1, 1]) for (const z of [.4, .24]) L.push([s * .62, .38, z, s * .14, -1, .05, 1.2, .16, -s * .1, 0, .05]);
  }
  if (style === 'bun') { // combed back into a knot
    ring(13, -1.75, 1.75, a => { const [x, , z] = on(a, 0, .68); L.push([x, .34, z, -x * .5, 1, -z * .55, .82, .2, -x * .5, -.12, -.5]); }); ring(9, 1.8, 4.48, a => { const [x, , z] = on(a, 0, .68); L.push([x, -.05, z, -x * .3, 1, -z * .1, .9, .24, -x * .2, 0, .1]); });
    ring(7, 0, 5.4, a => { L.push([Math.sin(a) * .36, 1.0, -.12 + Math.cos(a) * .36, Math.cos(a), .35, -Math.sin(a), .5, .16, -Math.sin(a) * .75, .05, -Math.cos(a) * .75]); });
    for (const s of [-1, 1]) L.push([s * .62, .3, .3, s * .1, -1, .1, .55, .07, -s * .2, 0, .1]);
  }
  if (style === 'pigtails') { ring(9, -1.4, 1.4, a => { const [x, , z] = on(a, 0, .62); L.push([0, .7, .28, x, 0, z * .8, .72, .2, x * .15, -.42, .1]); }); ring(9, 1.5, 4.78, a => { const [x, , z] = on(a, 0, .66); L.push([x, .1, z, -x * .3, 1, -z * .3, .75, .24, 0, 0, 0]); });
    for (const s of [-1, 1]) ring(5, -1, 1, a => L.push([s * .74, .4, a * .1, s * .7, .1 + a * .25, a * .35, .78, .17, s * .05, -1.0, 0])); }
  if (style === 'fluff') { // a big soft mop: the fringe falls in points between the eyes, the crown stands up in tufts
    for (const [x, dx, l, w] of [[-.5, -.35, .54, .19], [-.3, -.1, .48, .19], [-.1, .16, .6, .2], [.12, .02, .44, .18], [.3, .3, .5, .19], [.48, .42, .48, .18]]) L.push([x * .8, .66, .36, dx * .8 + x * .3, .12, .95, l, w, dx * .25, -.78, -.12]);
    ring(8, -1.3, 1.3, (a, i) => { const [x, , z] = on(a, 0, .3); L.push([x, .62, z, x * 1.6, .85, z * 1.2 + .1, r(.5, .64), .25, x * .5, -.5, .22]); });
    ring(9, 0, 5.6, a => { const [x, , z] = on(a, 0, .26); L.push([x * .8, .66, z - .06, x * 1.1 + r(-.35, .35), 1.5, z * 1.1 - .05, r(.52, .8), .26, x * .9, -.2, z * .5]); });
    ring(11, 1.35, 4.93, a => { const [x, , z] = on(a, 0, .56); L.push([x, .45, z, x * 1.1, .3, z * 1.1, r(.5, .62), .29, 0, -.55, 0], [x * 1.08, .3, z * 1.08, x * .45, -1, z * .45, r(.6, .82), .26, x * .12, .05, z * .12]); });
    for (const s of [-1, 1]) for (const [z, l] of [[.36, .6], [.2, .66], [0, .7], [-.2, .7]]) L.push([s * .6, .46, z, s * .42, -1, .06, l, .2, -s * .2, .02, .05]);
  }
  if (style === 'bald') for (const s of [-1, 1]) for (let i = 0; i < 5; i++) L.push([s * (.63 - i * .035), .2, .16 - i * .15, s * .25, -1, -.1, r(.34, .46), .13, s * .1, 0, 0]);
  return L;
}
export function moustache(list = 7) { const L = []; for (const s of [-1, 1]) for (let i = 0; i < list; i++) L.push([s * .02, .04 - i * .012, 0, s, .12 - i * .1, 0, .34 - i * .02, .075, s * .1, i < 3 ? .25 : -.1, -.35]); return locks(L, .8); }

// ---------- painted fire ----------
export function flameTex(cs = ['#ff3b0a', '#ff9a14', '#ffe45a', '#fffbe0']) {
  return canvasTex(256, 256, g => { const tongue = (x, w, h, c, bl) => { g.shadowColor = c; g.shadowBlur = bl; g.fillStyle = c; g.beginPath(); g.moveTo(x, 246 - h); g.bezierCurveTo(x + w * .35, 246 - h * .62, x + w * 1.05, 246 - h * .4, x + w * .62, 232); g.quadraticCurveTo(x, 252, x - w * .62, 232); g.bezierCurveTo(x - w * 1.0, 246 - h * .36, x - w * .15, 246 - h * .5, x, 246 - h); g.fill(); };
    for (const [c, k, b] of [[cs[0], 1, 22], [cs[1], .76, 14], [cs[2], .52, 12], [cs[3], .28, 10]]) { tongue(128, 84 * k, 214 * k, c, b); tongue(128 - 48 * k, 42 * k, 140 * k, c, b); tongue(128 + 50 * k, 40 * k, 156 * k, c, b); } });
}

// ---------- cobblestones: hand-cut stones with dark joints ----------
export function cobbleTex(n = 9) {
  const P = [], R = rng(41); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) P.push([(i + .5 + (j % 2) * .5 + (R() - .5) * .62) / n, (j + .5 + (R() - .5) * .62) / n, R(), R()]);
  const t = canvasTex(768, 768, (g, W) => { const I = g.createImageData(W, W), d = I.data; for (let y = 0; y < W; y++) for (let x = 0; x < W; x++) { const u = x / W, v = y / W; let a = 9, b = 9, id = 0; for (let k = 0; k < P.length; k++) { let dx = Math.abs(u - P[k][0] % 1), dy = Math.abs(v - P[k][1]); if (dx > .5) dx = 1 - dx; if (dy > .5) dy = 1 - dy; const q = dx * dx + dy * dy; if (q < a) { b = a; a = q; id = k; } else if (q < b) b = q; }
      const e = (Math.sqrt(b) - Math.sqrt(a)) * n, j = Math.min(1, Math.max(0, (e - .055) / .07)), rim = Math.min(1, Math.max(0, (e - .1) / .3)), nz = Math.sin(x * .19 + Math.sin(y * .11) * 3) * Math.sin(y * .23 + id) * 5 + (((x * 7919 + y * 104729) % 97) / 97 - .5) * 9, L = 176 + P[id][2] * 34 + rim * 26 + nz, w = P[id][3], o = (y * W + x) * 4; d[o] = (1 - j) * 128 + j * (L + 12); d[o + 1] = (1 - j) * 112 + j * (L + 1 - w * 6); d[o + 2] = (1 - j) * 110 + j * (L - 22 + w * 14); d[o + 3] = 255; } g.putImageData(I, 0, 0); });
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t;
}

// ---------- soft smoke and jagged energy ----------
export const smokeTex = () => canvasTex(256, 256, g => { const R = rng(8); for (const [dx, dy, c, k] of [[0, 8, '120,112,140', .5], [0, 0, '255,255,255', .55], [-10, -14, '255,255,255', .6]]) for (let i = 0; i < 11; i++) { const a = i / 11 * 2 * PI, d = 46 + R() * 14, x = 128 + Math.cos(a) * d * (dy < 0 ? .7 : 1) + dx, y = 128 + Math.sin(a) * d * (dy < 0 ? .7 : 1) + dy, r = 44 + R() * 16, q = g.createRadialGradient(x, y, r * .35, x, y, r); q.addColorStop(0, `rgba(${c},${k})`); q.addColorStop(1, `rgba(${c},0)`); g.fillStyle = q; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); } });
export const billboard = m => { m.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <project_vertex>', 'vec4 mvPosition = modelViewMatrix * instanceMatrix * vec4(0., 0., 0., 1.); mvPosition.xy += position.xy * length(instanceMatrix[0].xyz); gl_Position = projectionMatrix * mvPosition;'); }; return m; };
export const boltTex = seed => canvasTex(256, 256, g => { const R = rng(seed); const go = (x, y, a, w, n) => { for (let i = 0; i < n; i++) { const l = 13 + R() * 22, X = x + Math.cos(a) * l, Y = y + Math.sin(a) * l; for (const [c, k, b] of [['rgba(255,255,255,.5)', 2.6, 16], ['#fff', 1, 5]]) { g.shadowColor = '#fff'; g.shadowBlur = b; g.strokeStyle = c; g.lineWidth = w * k; g.beginPath(); g.moveTo(x, y); g.lineTo(X, Y); g.stroke(); } if (w > 3 && R() < .45) go(X, Y, a + (R() < .5 ? -1 : 1) * (.6 + R() * .6), w * .55, 3); x = X; y = Y; a += (R() - .5) * 1.5; w *= .9; } }; g.lineCap = 'round'; go(128 - 100, 128 + (R() - .5) * 60, (R() - .5) * .5, 6.5, 9); });

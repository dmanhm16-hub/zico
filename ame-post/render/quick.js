// Fast scene builder: scene(A, {bg, cast, beats, cam...}). Characters look at whoever speaks, the camera follows the talk and never leaves the painting.
const K = require('./kit'), { W, H, lerp, clamp, seg, hash, el, fs, glow, tint, rain, sh, ref, bob, hop, sparkle, B, D } = K;
const em = v => typeof v === 'string' ? { emo: v } : v;
const R = k => /^\d+$/.test(k) ? `a${k}-.15` : /^[\d.]+s$/.test(k) ? parseFloat(k) : k;   // beat key: '2' = just before line 2, 'b2+.3', '1.5s'
const fit = ([x, y, z]) => { z = Math.max(1, z); const p = 960 / z, q = 540 / z; return [clamp(x, p, W - p), clamp(y, q, H - q), z]; };
// automatic camera: opens wide, cuts to a new speaker, pushes in slowly while the same person goes on; per-line override via o.at = {line: [x, y, z, cut]}
const autoCam = (o, s, code) => {
  const P = Object.values(o.cast || {}), xs = P.map(p => p[0]), lo = Math.min(...xs, 960), hi = Math.max(...xs, 960), zc = o.z || 1.58;
  const wide = fit(o.wide || (P.length ? [(Math.min(...xs) + Math.max(...xs)) / 2, 590, clamp(1920 / (hi - lo + 760), 1, 1.35)] : [960, 540, 1])), K0 = [[0, ...wide]]; let last = null, z = zc;
  s.L.forEach((l, i) => { const v = o.at && o.at[i], c = o.cast && o.cast[code[l.who]]; if (v) { K0.push([`a${i}-.12`, ...fit(v), v[3] ?? 1]); K0.push([`b${i}`, ...fit([v[0], v[1], v[2] * 1.05])]); last = 'v'; return; }
    if (!c || o.still) { if (last !== 'n' && last !== null && !o.still) { K0.push([`a${i}-.12`, ...wide, 1]); K0.push([`b${i}`, ...fit([wide[0], wide[1], wide[2] * 1.06])]); } last = 'n'; return; }
    const f = zz => fit([c[0] + (c[0] < 960 ? 80 : -80), c[1] - 295 * c[2], zz]); if (last === l.who) { z = Math.min(z + .12, 2.2); K0.push([`b${i}`, ...f(z)]); } else { z = zc; if (i === 0 && !o.cut0) K0.push(['a0+.3', ...f(z)]); else K0.push([`a${i}-.12`, ...f(z), 1]); K0.push([`b${i}`, ...f(z + .06)]); } last = l.who; });
  return K0; };
const scene = (A, o) => { let f = null; const code = {}; Object.entries(A.cfg).forEach(([k, v]) => { code[v[1]] = k; });
  let beats = null;
  const draw = (x, t, s, d) => {
    if (!beats) beats = Object.entries(o.beats || {}).map((b, i) => [...b, ref(R(b[0]), d, s), i]).sort((u, v) => u[2] - v[2] || u[3] - v[3]);   // in order of time
    if (o.bg) o.bg(x, t, s, d); const a = A(x, t, s); if (o.back) o.back(x, t, s, d, a);
    let sp = null, pv = null; for (const l of s.L) if (t >= l.a - .1 && o.cast && o.cast[code[l.who]]) { if (sp !== code[l.who]) pv = sp; sp = code[l.who]; }
    for (const [k, [X, Y, sc, b]] of Object.entries(o.cast || {})) { let c = { ...(b ? em(b) : {}) }; for (const [, m, r] of beats) if (m[k] !== undefined && t >= r) c = { ...c, ...em(m[k]) }; if (c.hide) continue;
      if (c.look === undefined) { const others = Object.entries(o.cast).filter(q => q[0] !== k); let q = sp && sp !== k ? o.cast[sp] : pv && pv !== k ? o.cast[pv] : others.length ? others.reduce((u, v) => Math.abs(v[1][0] - X) < Math.abs(u[1][0] - X) ? v : u)[1] : null; c.look = q ? (q[0] > X ? .8 : -.8) : 0; }
      let px = X, py = Y; const go = (x0, x1, t0, t1) => { const k = (t - t0) / (t1 - t0); px = lerp(x0, x1, clamp(k)); if (k > 0 && k < 1) { c.walk = t * (c.pace || 1.5); c.look = x1 > x0 ? .85 : -.85; } };
      if (c.in) go(c.in[0], X, ref(c.in[1] ?? 0, d, s), ref(c.in[2] ?? 2, d, s)); if (c.out && t >= ref(c.out[1], d, s)) go(X, c.out[0], ref(c.out[1], d, s), ref(c.out[2] ?? 'd', d, s));
      if (c.walk === true) c.walk = t * (c.pace || 1.5); if (c.hop) py -= hop(t + k.charCodeAt(0) * .13, 1, c.hop === true ? 26 : c.hop, 8); if (c.wave) c.armR = bob(t); if (c.up) c.armL = c.armR = 2.4 + .15 * Math.sin(t * 9); if (c.nod) c.headRot = .09 * Math.max(0, Math.sin(t * 5)); if (c.bow) c.lean = 0, c.headRot = .22 * (px > 960 ? -1 : 1);
      a[k](px, py, sc, c); if (c.after) c.after(x, px, py, sc, t); }
    if (o.front) o.front(x, t, s, d, a); };
  return (x, t, d, s) => { if (!f) f = sh(o.cam || autoCam(o, s, code), draw, (x, t, s, d) => { if (o.rain) rain(x, t, typeof o.rain === 'function' ? o.rain(t, s, d) : o.rain, { a: .5 }); if (o.mem) K.memory(x, .2 * (o.mem === true ? 1 : o.mem)); if (o.over) o.over(x, t, s, d); }); f(x, t, d, s); }; };
const actors = cfg => { const f = K.actors(cfg); f.cfg = cfg; return f; };
// falling things: petals, leaves, light, confetti
const fall = (x, t, n, { cols = ['#ffb9cc', '#ffd9e2'], w = 12, h = 7, v = .13, sway = 60, a = 1, spin = 2 } = {}) => { for (let i = 0; i < n; i++) { const k = (t * v * (.7 + .6 * hash(i * 9)) + hash(i)) % 1; x.save(); x.globalAlpha *= a; x.translate(-100 + hash(i * 3) * 2100 + Math.sin(k * 9 + i) * sway, -40 + k * 1160); x.rotate(t * spin * (i % 2 ? 1 : -1) + i); el(x, 0, 0, w * (.7 + .6 * hash(i * 5)), h * (.7 + .6 * hash(i * 5))); fs(x, cols[i % cols.length], null); x.restore(); } };
const rise = (x, t, n, c = '255,230,170', a = 1, r = 40) => { for (let i = 0; i < n; i++) { const q = (t * .14 + hash(i * 5)) % 1; x.globalAlpha = a * Math.sin(q * Math.PI); const X = 120 + hash(i * 7) * 1680, Y = 1020 - q * 900; glow(x, X, Y, r, .9, c); x.globalAlpha = 1; } };
// a raindrop that turns into a letter at (X, Y0)->(X, Y1); k 0..1
const dropLetter = (x, t, k, X, Y0, Y1, env = {}) => { if (k <= 0) return; const Y = lerp(Y0, Y1, k); glow(x, X, Y, 170, .9, env.gc || '255,220,140'); if (k < .5) { el(x, X, Y, 15, 24); fs(x, '#dff0ff', '#fff', 4); } else K.envelope(x, X, Y, { s: 1.15 * K.back(seg(k, .5, .95)), rot: .06 * Math.sin(t * 2), g: 1, ...env }); };
const hold = (o = {}) => (g, q, w) => K.envelope(g, q + 4, w - 10, { s: .72, g: .7, gc: '255,214,130', ...o });
// letter in close-up: rows are written along with the spoken lines. rows: [text, from, to, colour?]
const letterShot = (bg, rows, { col = '#fffdf4', edge = '#d6c39c', w = 1080, h = 620, size = 50, lh = 84, rot = -.02, deco, tintc, ink = '#3b4a6b', top } = {}) => (x, t, d, s) => { const r = v => ref(v, d, s); x.drawImage(typeof bg === 'function' ? K.blurBG('ls' + rows[0][0] + rows.length, g => bg(g, 2)) : bg, 0, 0); tint(x, tintc || '#1a2250', .25); const z = lerp(1, 1.06, seg(t, 0, d)); K.cam(x, 960, 540, z, () => { glow(x, 960, 440, 800, .35, '255,236,190'); K.sheet(x, 960, 450 + Math.sin(t * .9) * 4, w, h, rot, g => { if (deco) deco(g, t, w, h); const y0 = top ?? -((rows.length - 1) * lh) / 2; rows.forEach(([str, a, b, c], i) => K.write(g, str, -w / 2 + 90, y0 + i * lh, size, seg(t, r(a), r(b)), { align: 'left', col: c || ink })); }, { col, edge }); }); };
// shared closing in front of the camphor tree
const closing = (A, cast, { mood = 'dusk', extra, amt = .4 } = {}) => scene(A, { cam: [[0, 960, 590, 1.36], ['d', 960, 510, 1.08]], bg: (x, t) => B.treeHouse(x, t, { mood, lit: 1, amt }), cast, beats: { 1: Object.fromEntries(Object.keys(cast).map(k => [k, { emo: 'happy', wave: 1, look: 0 }])) }, front: (x, t, s) => { if (extra) extra(x, t, s); if (s.L[1] && s.on('a1-.2')) sparkle(x, 960, 560, t - s.t('a1'), 24, 620, '255,220,170'); } });
const vil = (x, t, o = {}) => { B.sky(x, t, o.mood || 'dusk'); B.village(x, t, o); };
const officeBG = (o = {}) => (x, t) => B.office(x, t, { amt: 1, ...o });
const XFall = (S, def = .7, over = {}) => { const o = {}; Object.keys(S).forEach(k => { o[k] = def; }); S.XF = { ...o, ...over }; };
module.exports = { ...K, scene, actors, fall, rise, dropLetter, hold, letterShot, closing, vil, officeBG, XFall, fit };

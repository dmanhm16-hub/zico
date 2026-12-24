// Shared kit for seasonal episodes: camera key-frames, timed expressions, title and credits.
const L = require('./lib'), C = require('./chars'), B = require('./sets'), G = require('./shots')._h; const { W, H, TAU, clamp, lerp, ease, seg, back, hash, el, rr, poly, fs, line, glow, tint, cam, rain, text } = L;
// time reference: number = seconds, 'a1' = line 1 starts, 'b1' = line 1 ends, 'd' = end of shot; may carry an offset: 'a1-.3'
const ref = (v, d, s) => { if (typeof v === 'number') return v; const m = /^([abd])(\d*)((?:[+-][\d.]+)*)$/.exec(v); return (m[1] === 'd' ? d : s.L[+m[2]][m[1]]) + (m[3].match(/[+-][\d.]+/g) || []).reduce((q, u) => q + +u, 0); };
// sh([[time, x, y, zoom, cut?], ...], draw) : eased camera moves between keys; a key flagged 1 is a hard cut
const camAt = (keys, t, d, s) => { const K = keys.map(k => [ref(k[0], d, s), ...k.slice(1)]); let i = 0; while (i < K.length - 1 && t >= K[i + 1][0]) i++; const p = K[i], n = K[i + 1]; if (!n || n[4]) return p.slice(1, 4); const k = seg(t, p[0], n[0]); return [1, 2, 3].map(q => lerp(p[q], n[q], k)); };
const sh = (keys, fn, over) => (x, t, d, s) => { s.t = r => ref(r, d, s); s.k = (a, b) => seg(t, ref(a, d, s), ref(b, d, s)); s.on = (a, b = 'd+9') => t >= ref(a, d, s) && t < ref(b, d, s); s.e = (def, ...L) => { let v = def; for (const [r, e] of L) if (t >= ref(r, d, s)) v = e; return v; }; const [a, b, z] = camAt(keys, t, d, s); cam(x, a, b, z, () => fn(x, t, s, d)); if (over) over(x, t, s, d); };
const scRain = (amt = 1, o = {}) => (x, t) => rain(x, t, amt, { a: .5, ...o });
const WARM = '255,220,150', LEAF = '205,255,185';
const leafU = (o = {}) => (g, a, b) => C.leaf(g, a, b, { rot: .1, s: .8, h: 200, glowA: .15, ...o });
const env = (o = {}) => (g, a, b) => C.envelope(g, a + 8, b - 10, { s: .8, g: .7, gc: WARM, ...o });
// title card: letters drop in, ribbon carries the episode name
const title = (no, name, bg, extra, { ribbon = '#c9423c', shade = '#101a44', edge = '#2b3f7a', a = .42 } = {}) => (x, t, d) => {
  bg(x, t); tint(x, shade, a * seg(t, 0, 1)); if (extra) extra(x, t, d);
  [...'あめふり郵便局'].forEach((c, i) => { const k = (t - .5 - i * .13) / .7; if (k <= 0) return; const px = 960 + (i - 3) * 152, py = 330 - (1 - clamp(back(k), 0, 1.2)) * 220 + Math.sin(t * 1.6 + i * .7) * 6; glow(x, px, py, 150, .35 * clamp(k)); text(x, c, px, py, 138, 'Kiwi', '#fff7df', { stroke: edge, sw: 24, a: clamp(k * 2) }); });
  const k = seg(t, 1.9, 2.7), w = Math.max(560, [...name].length * 68 + 130); if (k > 0) { x.save(); x.translate(960, 505); x.scale(back(k), 1); rr(x, -w / 2, -54, w, 108, 22); fs(x, ribbon, '#fff3dc', 7); x.restore(); text(x, name, 960, 507, 62, 'Kiwi', '#fffaf0', { a: seg(t, 2.3, 2.9) }); }
  text(x, no, 960, 185, 46, 'Kiwi', '#ffe9b8', { stroke: edge, sw: 12, a: seg(t, .2, .9) });
};
const credits = (no, others, last, bg, { X = 1270, end = 'また、雨の日に。' } = {}) => (x, t, d, s) => {
  bg(x, t, d); const Y0 = 1080 - (t - .3) * 122; let y = 0;
  [['h', 'あめふり郵便局'], ['n', no], ['g'], ['s', '— こえ（音声合成） —'], ['n', 'ナレーター　小春音アミ'], ['n', 'ポコ　あみたろ'], ['c', 'あみたろの声素材工房'], ['c', 'https://amitaro.net/'], ...others.map(o => ['n', o]), ['c', 'JVNVコーパスモデル（CC BY-SA 4.0）'], ['c', 'Style-Bert-VITS2 使用'], ['g'], ['s', '— 音楽・効果音 —'], ['n', 'オリジナル'], ['c', 'FluidR3 GM SoundFont'], ['g'], ['s', '— 脚本・映像 —'], ['n', 'あめふり郵便局 制作室'], ['g'], ['n', last], ['s', end]].forEach(([k, v]) => { y += { h: 90, s: 74, n: 66, c: 50, g: 60 }[k]; const Q = Y0 + y; if (v && Q > -80 && Q < H + 80) text(x, v, X, Q, { h: 78, s: 38, n: 43, c: 30 }[k], k === 'h' ? 'Kiwi' : 'Zen', k === 's' ? '#ffe0a0' : k === 'c' ? '#d4def8' : '#fff7e4', { stroke: 'rgba(16,24,66,.8)', sw: 9 }); });
  if (t > d - 1.8) tint(x, '#0b1030', seg(t, d - 1.8, d - .2));
};
// thumbnail text block
const thumbText = (x, rows, ribbon, { ink = '#1b2660', col = '#c9423c', rs = 56 } = {}) => { const T = (s, y, z, f, st) => { text(x, s, 60, y, z, 'ZenB', f, { align: 'left', stroke: '#fff', sw: 44 }); text(x, s, 60, y, z, 'ZenB', f, { align: 'left', stroke: st, sw: 28 }); }; rows.forEach(([s, z, hot], i) => T(s, 200 + i * 198, z, hot ? '#ffe14d' : '#fffdf2', hot ? '#b3322f' : ink)); x.font = `${rs}px ZenB`; const w = x.measureText(ribbon).width + 90; x.fillStyle = col; rr(x, 60, 850, w, 130, 26); x.fill(); text(x, ribbon, 60 + w / 2, 917, rs, 'ZenB', '#fff'); };
const saveThumb = (c, out) => { const o = L.createCanvas(1280, 720); o.getContext('2d').drawImage(c, 0, 0, 1280, 720); require('fs').writeFileSync(out, o.toBuffer('image/jpeg', 92)); };
const shade = (x, c = '14,20,62', w = 1000) => { const v = x.createLinearGradient(0, 0, w, 0); v.addColorStop(0, `rgba(${c},.85)`); v.addColorStop(1, `rgba(${c},0)`); x.fillStyle = v; x.fillRect(0, 0, w, H); };
const D = require('./sets2'), E = require('./sets3'); const Z = require('./sets4');
// actors: cfg = { P: ['poko', 'PO', {defaults}], ... } ; const a = A(x, t, s); a.P(X, Y, scale, {emo...}) lip-syncs by speaker code
const actors = cfg => (x, t, s) => Object.fromEntries(Object.entries(cfg).map(([k, [fn, sp, base]]) => [k, (X, Y, sc, o = {}) => C[fn](x, { ...base, x: X, y: Y, s: sc, t: t + k.charCodeAt(0) * .37, m: s && s.m ? s.m(sp) : 0, ...o })]));
const RS = ['#d9534a', '#8a2c28'], YS = ['#f2c14a', '#a87a1f'], RED = '#d9534a', FX = 580, HX = 960, PX = 1230, FY = 930;
const CO = [['#ffffff', '#b9c6e6'], ['#dff0ff', '#8fb8dc'], ['#fff3e0', '#d8b888'], ['#e9e4ff', '#a9a0d8']];
const pile = (x, cx, base, w, n, { s = .62, seed = 0, hk = .42, co = CO, seal = '#d9645a' } = {}) => { for (let i = 0; i < n; i++) { const u = i / n, q = (hash(i * 3.1 + seed) - .5) * w * (1 - u * .72), c = co[i % co.length]; C.envelope(x, cx + q, base - u * w * hk - 14 + hash(i + seed) * 10, { s, rot: (hash(i * 7 + seed) - .5) * 1.3, col: c[0], edge: c[1], seal }); } };
// letters gliding in an arc from (x0,y0) to (x1,y1)
const stream = (x, t, t0, n, [x0, y0], [x1, y1], { gap = .3, dur = 2.6, s0 = .8, s1 = .3, arc = 200, spread = 500, co = CO, gc = '255,230,170' } = {}) => { for (let i = 0; i < n; i++) { const k = clamp((t - t0 - i * gap) / dur); if (k <= 0 || k >= 1) continue; const e = ease(k), c = co[i % co.length]; C.envelope(x, lerp(x0 + (hash(i) - .5) * spread, x1, e) + Math.sin(k * 8 + i) * 34, lerp(y0 + (hash(i * 3) - .5) * spread * .3, y1, e) - Math.sin(k * Math.PI) * arc, { s: lerp(s0, s1, k), rot: Math.sin(t * 2 + i) * .5, g: .6, gc, col: c[0], edge: c[1], a: seg(k, 0, .1) * (1 - seg(k, .88, 1)) }); } };
// warm vignette for memories
const memory = (x, a = .3, c = '255,226,170') => { x.save(); x.setTransform(x.canvas.width / W, 0, 0, x.canvas.height / H, 0, 0); const g = x.createRadialGradient(W / 2, H / 2, 420, W / 2, H / 2, 1180); g.addColorStop(0, `rgba(${c},0)`); g.addColorStop(1, `rgba(${c},.85)`); x.fillStyle = `rgba(255,214,150,${a * .5})`; x.fillRect(0, 0, W, H); x.fillStyle = g; x.fillRect(0, 0, W, H); x.restore(); }; // in screen space, whatever the camera does
const write = (x, str, X, Y, size, k, { col = '#3b4a6b', font = 'Klee', align = 'center', a = 1 } = {}) => { x.font = `${size}px ${font}`; const w = x.measureText(str).width, c = [...str].slice(0, Math.floor(clamp(k) * [...str].length + .001)).join(''); if (c) L.text(x, c, align === 'center' ? X - w / 2 : X, Y, size, font, col, { align: 'left', a }); };
const sheet = (x, X, Y, w, h, rot, fn, { col = '#fffdf4', edge = '#d6c39c', r = 8 } = {}) => { x.save(); x.translate(X, Y); x.rotate(rot); x.fillStyle = 'rgba(20,20,50,.28)'; rr(x, -w / 2 + 12, -h / 2 + 16, w, h, r); x.fill(); rr(x, -w / 2, -h / 2, w, h, r); fs(x, col, edge, 4); if (fn) fn(x); x.restore(); };
const hop = (t, on, a = 14, f = 6) => on ? Math.abs(Math.sin(t * f)) * a : 0;
const bob = (t, w = .28, f = 6) => 2.3 + w * Math.sin(t * f);
module.exports = { Y: require('./sets5'), J: require('./sets6'), Z, actors, RS, YS, RED, FX, HX, PX, FY, CO, pile, stream, memory, write, sheet, hop, bob, ...L, ...C, B, D, E, L, ...G, ref, sh, scRain, WARM, LEAF, leafU, env, title, credits, thumbText, saveThumb, shade };

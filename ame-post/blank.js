// EP=… WORK=… node blank.js : lists the moments where the picture is nearly empty (few outlines), and shots that throw an error
process.env.NOSUB = 1; const R = require('./render/render'), { createCanvas } = require('./render/lib'), w = 320, h = 180, c = createCanvas(w, h), g = c.getContext('2d', { willReadFrequently: true }), out = {};
for (const s of R.TL.shots) for (let t = 1.1; t < s.d - .2; t += 2) {
  try { R.frame(Math.round((s.t0 + t) * R.FPS)); } catch (e) { console.log('ERROR', s.id, t.toFixed(1), e.message); break; }
  g.drawImage(R.cv, 0, 0, w, h); const d = g.getImageData(0, 0, w, h).data, L = (x, y) => { const i = (y * w + x) * 4; return .3 * d[i] + .59 * d[i + 1] + .11 * d[i + 2]; }; let k = 0, n = 0;
  for (let y = 6; y < 140; y++) for (let x = 20; x < 300; x++) { n++; if (Math.abs(L(x, y) - L(x + 1, y)) + Math.abs(L(x, y) - L(x, y + 1)) > 26) k++; }
  const f = k / n * 100; if (f < 2.2) (out[s.id] = out[s.id] || []).push((s.t0 + t).toFixed(0) + 's:' + f.toFixed(1)); }
for (const k in out) console.log(k, out[k].join(' '));

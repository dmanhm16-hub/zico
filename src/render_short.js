// node src/render_short.js <name> <startFrame> <endFrame> <out.mp4>  |  node src/render_short.js <name> still <t,t,..> <outdir>   (still times are scene time 0-36)
import { spawn } from 'node:child_process'; import { writeFileSync, mkdirSync, existsSync } from 'node:fs'; import { createCanvas } from '@napi-rs/canvas';
import { cv, g, W, H, SC, reset, post, seg } from './engine.js';
const [, , name, a, b, out] = process.argv, S = existsSync(new URL(`./shorts/${name}.js`, import.meta.url)) ? await import(`./shorts/${name}.js`) : (await import('./films/load.js')).film(name), FPS = +(process.env.FPS || 60), K = S.bpm / 100, acc = createCanvas(W * SC, H * SC), ag = acc.getContext('2d');
function frame(t, f) { // t = scene time
  const n = S.blur.some(([x, y]) => t >= x && t < y) ? 4 : 1; if (n === 1) { reset(); S.draw(t); } else { for (let i = 0; i < n; i++) { reset(); S.draw(t + i / n * .7 / FPS * K); ag.globalAlpha = 1 / (i + 1); ag.drawImage(cv, 0, 0); } reset(); g.drawImage(acc, 0, 0, W, H); }
  const d = S.bright ? S.bright(t) : t >= S.day ? 1 : 0; post(f, (.85 - .57 * d) * (S.bloom ? S.bloom(t) : 1), (.5 - .3 * d) * (1 - (S.white ? S.white(t) : 0))); S.hud(t); const e = seg(t, 35.3, 36); if (e > 0) { g.fillStyle = `rgba(0,0,0,${e})`; g.fillRect(0, 0, W, H); }
}
if (a === 'still') { mkdirSync(out, { recursive: true }); for (const t of b.split(',')) { const T = Date.now(); frame(+t + 1e-4, Math.round(t * 60)); const c = createCanvas(W / 3, H / 3); c.getContext('2d').drawImage(cv, 0, 0, W / 3, H / 3); writeFileSync(`${out}/${name}_${(+t).toFixed(2).padStart(5, '0')}.jpg`, c.toBuffer('image/jpeg', 90)); console.log(name, t, Date.now() - T); } }
else {
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W * SC}x${H * SC}`, '-r', FPS, '-i', '-', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', process.env.PRESET || 'faster', '-crf', process.env.CRF || '22', '-threads', '1', '-bf', '2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = +a; f < +b; f++) { frame(f / FPS * K + 1e-4, f); if (!ff.stdin.write(Buffer.from(cv.data()))) await new Promise(r => ff.stdin.once('drain', r)); } ff.stdin.end(); await new Promise(r => ff.on('close', r));
}

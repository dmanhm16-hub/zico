// node src/solo/run.js <film> dur | still <t,t,..> <dir> | <startFrame> <endFrame> <out.mp4>     (t in seconds)
import { spawn } from 'node:child_process'; import { writeFileSync, mkdirSync } from 'node:fs'; import { createCanvas, cv, g, W, H, SC, reset } from './kit.js';
const [, , name, a, b, out] = process.argv, S = await import(`./${name}.js`), FPS = +(process.env.FPS || 60);
if (a === 'dur') console.log(S.dur);
else if (a === 'still') { mkdirSync(out, { recursive: true }); for (const t of b.split(',')) { const T = Date.now(); reset(); S.draw(+t, Math.round(t * FPS)); const c = createCanvas(W / 2.4, H / 2.4); c.getContext('2d').drawImage(cv, 0, 0, W / 2.4, H / 2.4); writeFileSync(`${out}/${name}_${(+t).toFixed(2).padStart(5, '0')}.jpg`, c.toBuffer('image/jpeg', 92)); console.log(name, t, Date.now() - T); } }
else {
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W * SC}x${H * SC}`, '-r', FPS, '-i', '-', '-vf', 'scale=out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', process.env.PRESET || 'faster', '-crf', process.env.CRF || S.crf || '20', '-threads', '1', '-bf', '2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = +a; f < +b; f++) { reset(); S.draw(f / FPS, f); if (!ff.stdin.write(Buffer.from(cv.data()))) await new Promise(r => ff.stdin.once('drain', r)); } ff.stdin.end(); await new Promise(r => ff.on('close', r));
}

// node src/render.js <lang> <startFrame> <endFrame> <out.mp4>   |   node src/render.js <lang> still <t1,t2,...> <outdir>
import { spawn } from 'node:child_process'; import { writeFileSync, mkdirSync } from 'node:fs';
import { createCanvas } from '@napi-rs/canvas';
import { cv, g, W, H, post, seg, SC, reset } from './engine.js';
import { building, buildingLabels, riskDoor } from './office.js'; import { setStrings, voidScene, freedom } from './journey.js';
export const FPS = +(process.env.FPS || 30), DUR = 52.8;
const STR = {
  en: { emp: 'EMPLOYEES', mgr: 'MANAGEMENT', ceo: 'CEO', risk: 'RISK', coin: 'COIN A DAY', coins: 'COINS A DAY', doubt: [['STAY SAFE'], ['WHAT IF', 'YOU FAIL?'], ['TOO LATE'], ['GIVE UP']], hope: ['WHAT IF', 'IT WORKS?'] },
  vi: { emp: 'NHÂN VIÊN', mgr: 'QUẢN LÝ', ceo: 'CEO', risk: 'RỦI RO', coin: 'XU MỖI NGÀY', coins: 'XU MỖI NGÀY', doubt: [['Ở YÊN ĐI'], ['LỠ THẤT', 'BẠI THÌ SAO?'], ['MUỘN RỒI'], ['BỎ CUỘC ĐI']], hope: ['LỠ THÀNH', 'CÔNG THÌ SAO?'] },
};
const [, , lang, a, b, out] = process.argv, S = STR[lang]; setStrings(S);
const acc = createCanvas(W * SC, H * SC), ag = acc.getContext('2d');
const BLUR = [[4.0, 4.9], [7.7, 8.5], [11.9, 12.75], [13.8, 14.7], [23.3, 23.95], [25.6, 27.6], [29.75, 30.6], [31.2, 32.1], [32.7, 33.6], [41.1, 42.3]]; // motion-blurred windows
const scene = t => { reset(); t < 21.6 ? building(t, S) : t < 24 ? riskDoor(t, S) : t < 44.4 ? voidScene(t) : freedom(t, S); };
function frame(f) {
  const t = f / FPS + 1e-4, n = BLUR.some(([x, y]) => t >= x && t < y) ? 5 : 1;
  if (n === 1) scene(t); else { for (let i = 0; i < n; i++) { scene(t + i / n * .8 / FPS); ag.globalAlpha = 1 / (i + 1); ag.drawImage(cv, 0, 0); } reset(); g.drawImage(acc, 0, 0, W, H); scene.last = t; }
  const day = t >= 44.4; post(f, day ? .28 : .85, (day ? .28 : .5) * (1 - Math.min(seg(t, 43.2, 44.2), 1 - seg(t, 44.6, 45.6))));
  if (t < 21.6) buildingLabels(t, S);
  const e = seg(t, 52.3, 52.8); if (e > 0) { g.fillStyle = `rgba(0,0,0,${e})`; g.fillRect(0, 0, W, H); }
}
if (a === 'still') { mkdirSync(out, { recursive: true }); const c = createCanvas(W / 3, H / 3); for (const t of b.split(',')) { const T = Date.now(); frame(Math.round(+t * FPS)); c.getContext('2d').drawImage(cv, 0, 0, W / 3, H / 3); writeFileSync(`${out}/${(+t).toFixed(2).padStart(5, '0')}.jpg`, process.env.FULL ? cv.toBuffer('image/jpeg', 92) : c.toBuffer('image/jpeg', 90)); console.log(t, Date.now() - T, 'ms'); } }
else {
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W * SC}x${H * SC}`, '-r', FPS, '-i', '-', '-vf', 'format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', process.env.CRF || '20', '-threads', '1', '-bf', '2', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = +a; f < +b; f++) { frame(f); if (!ff.stdin.write(Buffer.from(cv.data()))) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}

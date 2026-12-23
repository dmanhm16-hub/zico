// node render/render.js still <thư mục> <cột> t1 t2 ...   → bảng ảnh xem thử
// node render/render.js part <i> <n> <tệp.mp4>            → dựng đoạn i trong n đoạn
const { createCanvas, W, H } = require('./lib'), { frame, T } = require('./story'), fs = require('fs'), { spawn } = require('child_process'), { once } = require('events');
const cv = createCanvas(W, H), c = cv.getContext('2d'), [, , mode, ...a] = process.argv;
if (mode === 'still') {
  const cols = +a[1], ts = a.slice(2).map(Number), k = cols > 4 ? .25 : 1 / 3, w = W * k, h = H * k, S = createCanvas(cols * w, Math.ceil(ts.length / cols) * h), g = S.getContext('2d');
  ts.forEach((t, i) => { frame(c, t); g.drawImage(cv, (i % cols) * w, Math.floor(i / cols) * h, w, h); }); fs.writeFileSync(a[0], S.toBuffer('image/png'));
} else (async () => {
  const [i, n] = [+a[0], +a[1]], f0 = Math.floor(T.frames * i / n), f1 = Math.floor(T.frames * (i + 1) / n);
  const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${W}x${H}`, '-r', T.fps, '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-tune', 'animation', '-crf', '24', '-threads', '1', '-pix_fmt', 'yuv420p', '-g', '60', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-vf', 'scale=out_color_matrix=bt709', a[2]], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = f0; f < f1; f++) { frame(c, f / T.fps); if (!ff.stdin.write(Buffer.from(cv.data()))) await once(ff.stdin, 'drain'); if ((f - f0) % 150 === 0) console.log(f - f0, '/', f1 - f0); }
  ff.stdin.end(); await once(ff, 'close'); console.log('xong', a[2]);
})();

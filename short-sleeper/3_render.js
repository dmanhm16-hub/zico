// node 3_render.js            -> render toàn bộ (4 tiến trình song song) ra short-sleeper.mp4
// node 3_render.js still 1 5  -> xuất ảnh kiểm tra build/still_*.jpg
const {chromium}=require('playwright'),fs=require('fs'),{spawn,execFileSync}=require('child_process'),path=require('path');
const tl=JSON.parse(fs.readFileSync('build/timeline.json')),N=Math.round(tl.dur*tl.fps),OUT='short-sleeper.mp4';
async function page(b){const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+path.resolve('index.html'));
 await p.evaluate(async tl=>{await Promise.all(['DelaJ','DelaL','MpJ','MpL'].map(f=>document.fonts.load('40px '+f,'あA')));init(tl)},tl);
 return async(t,q=.93)=>Buffer.from((await p.evaluate(([t,q])=>{render(t);return cv.toDataURL('image/jpeg',q)},[t,q])).split(',')[1],'base64')}
(async()=>{const a=process.argv.slice(2);
 if(a[0]=='still'){const b=await chromium.launch(),s=await page(b);for(const t of a.slice(1))fs.writeFileSync(`build/still_${t.padStart(5,'0')}.jpg`,await s(+t));return b.close()}
 const K=4;await Promise.all([...Array(K).keys()].map(async k=>{const b=await chromium.launch(),s=await page(b),ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',tl.fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-threads','1','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`build/part${k}.mp4`],{stdio:['pipe','inherit','inherit']});
  for(let f=Math.floor(N*k/K);f<Math.floor(N*(k+1)/K);f++){if(!ff.stdin.write(await s(f/tl.fps)))await new Promise(r=>ff.stdin.once('drain',r))}
  ff.stdin.end();await new Promise((r,j)=>ff.on('close',c=>c?j(c):r()));await b.close()}));
 fs.writeFileSync('build/list.txt',[...Array(K).keys()].map(k=>`file part${k}.mp4`).join('\n'));
 execFileSync('ffmpeg',['-y','-loglevel','error','-f','concat','-i','build/list.txt','-i','build/mix.wav','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],{stdio:'inherit'});console.log('done',OUT)})();

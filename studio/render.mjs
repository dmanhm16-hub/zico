// node render.mjs [--still 0.5,3] [--w 720 --h 1280 --jobs 2 --out out/demo.mp4]
import { createRequire } from 'module'; import fs from 'fs'; import path from 'path'; import { execFileSync } from 'child_process';
const { chromium }=createRequire(import.meta.url)('playwright');
const A=process.argv.slice(2),opt=(k,d)=>{ const i=A.indexOf('--'+k); return i<0?d:A[i+1]; };
const w=+opt('w',720),h=+opt('h',1280),jobs=+opt('jobs',2),out=opt('out','out/demo.mp4'),dir=opt('dir','out/frames'); fs.rmSync(dir,{recursive:true,force:true}); fs.mkdirSync(dir,{recursive:true});
const br=[]; const page=async()=>{ const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); br.push(b); const p=await b.newPage(); p.on('pageerror',e=>console.error(e.message)); p.on('console',m=>m.type()==='error'&&console.error(m.text())); await p.setContent('<html><body></body></html>'); await p.addScriptTag({path:'dist/main.js'}); return [p,await p.evaluate(([w,h])=>init(w,h),[w,h])]; };
const shoot=async(p,i,f)=>fs.writeFileSync(f,Buffer.from(await p.evaluate(i=>frame(i),i),'base64'));
const T=Date.now();
if(A.includes('--still')){ const ts=opt('still','0').split(',').map(Number); const [p,m]=await page(); for(const t of ts){ const a=Date.now(); await shoot(p,Math.round(t*m.fps),`out/still-${t}.jpg`); console.log(t,Date.now()-a,'ms'); } }
else { const ps=await Promise.all([...Array(jobs)].map(page)),m=ps[0][1],N=Math.round(m.dur*m.fps); fs.writeFileSync('out/meta.json',JSON.stringify(m));
  await Promise.all(ps.map(async([p],j)=>{ for(let i=Math.floor(N*j/jobs);i<Math.floor(N*(j+1)/jobs);i++) await shoot(p,i,path.join(dir,String(i).padStart(5,'0')+'.jpg')); }));
  const wav='out/audio.wav',a=!A.includes('--silent')&&fs.existsSync(wav)?['-i',wav,'-c:a','aac','-b:a','160k','-shortest']:['-an'];
  execFileSync('ffmpeg',['-v','error','-y','-framerate',''+m.fps,'-i',dir+'/%05d.jpg',...a,'-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',out]); console.log(N,'frames',((Date.now()-T)/1000).toFixed(0)+'s ->',out); }
await Promise.all(br.map(b=>b.close()));

# xem.sh <scene> <t1,t2..> <out.jpg> <cols> [w] [h]
cd /home/user/zico/studio; S=$1 T=$2 O=$3 C=$4 W=${5:-720} H=${6:-1280}; D=dist/xl-$S-$$; mkdir -p $D
npx esbuild src/main.js --bundle --alias:film=./scenes/$S.js --format=iife --outfile=$D/main.js --loader:.woff2=dataurl --log-level=error || exit 1
node --input-type=module - "$D" "$T" "$O" "$C" "$W" "$H" <<'J'
import { createRequire } from 'module'; import fs from 'fs'; import { execFileSync } from 'child_process'; const { chromium }=createRequire('/home/user/zico/studio/render.mjs')('playwright');
const [D,T,O,C,w,h]=process.argv.slice(2),ts=T.split(',').map(Number),J=Math.min(4,ts.length); let e=0;
await Promise.all([...Array(J)].map(async(_,j)=>{ const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage(); p.on('pageerror',x=>console.error(x.message)); p.on('console',m=>m.type()==='error'&&e++<6&&console.error(m.text().slice(0,500))); await p.setContent('<html><body></body></html>'); await p.addScriptTag({path:D+'/main.js'}); await p.evaluate(([w,h])=>init(w,h),[+w,+h]);
  for(let i=Math.floor(ts.length*j/J);i<Math.floor(ts.length*(j+1)/J);i++) fs.writeFileSync(`${D}/${String(i).padStart(3,'0')}.jpg`,Buffer.from(await p.evaluate(i=>frame(i),Math.round(ts[i]*30)),'base64')); await b.close(); }));
execFileSync('ffmpeg',['-v','error','-y','-framerate','1','-i',D+'/%03d.jpg','-vf',`scale=${Math.min(+w,Math.floor(2560/C))}:-1,tile=${C}x${Math.ceil(ts.length/C)}`,'-frames:v','1','-q:v','2',O]);
J
rm -rf $D

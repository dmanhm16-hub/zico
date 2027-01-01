// node soat-can.mjs <phim> [cảnh,cảnh] : vật chắn sát ống kính (người đi ngang, cột, mái). Chia 3 luồng, chạy cỡ nửa phút
import { createRequire } from 'module'; import { execFileSync } from 'child_process'; import fs from 'fs'; const { chromium }=createRequire(import.meta.url)('playwright');
const P=process.argv[2],D=`dist/can-${P}-${process.pid}.js`; execFileSync('npx',['esbuild','src/soat-can.js','--bundle',`--alias:film=./scenes/${P}.js`,'--format=iife',`--outfile=${D}`,'--loader:.woff2=dataurl','--log-level=error'],{stdio:'inherit'});
const n=JSON.parse(fs.readFileSync(`scenes/${P}.giong.json`)).length,S=process.argv[3]?process.argv[3].split(',').map(Number):Array.from({length:n},(_,i)=>i+1),J=3; const b=await chromium.launch();
const R=(await Promise.all(Array.from({length:J},async(_,j)=>{ const p=await b.newPage(); p.on('pageerror',x=>console.error(x.message)); await p.setContent('<html></html>'); await p.addScriptTag({path:D}); return p.evaluate(s=>soat(720,1280,s,.1),S.filter((_,i)=>i%J===j)); }))).flat(); await b.close(); fs.unlinkSync(D);
R.sort((a,b)=>parseInt(a.slice(5))-parseInt(b.slice(5))).forEach(x=>console.log(x)); console.log(R.length,'chỗ chắn ống kính');

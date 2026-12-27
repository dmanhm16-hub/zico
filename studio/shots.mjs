// In mốc giữa mỗi cảnh: node shots.mjs [0..1] — dùng để chụp ảnh tĩnh kiểm tra
import {createRequire} from 'module'; const {chromium}=createRequire(import.meta.url)('playwright');
const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage(); await p.setContent('<body></body>'); await p.addScriptTag({path:'dist/main.js'}); const m=await p.evaluate(()=>init(64,64)); const k=+(process.argv[2]??.6);
console.log(m.cuts.map((c,i)=>(c+((m.cuts[i+1]??m.dur)-c)*k).toFixed(2)).join(',')); console.error('dur',m.dur,'shots',m.cuts.length); await b.close();

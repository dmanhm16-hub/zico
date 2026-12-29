// Ảnh bìa tập 18 "Cái nút của dòng sông": 1 = Tèo với vịt kéo sợi xích dưới đáy sông, nút ĐỪNG RÚT to đùng phía trước; 2 = cú nhảy trước tường nước. Chữ ghép bằng bia.mjs
import { film as F } from './cai-nut.js';
import { datMay } from '../src/may-quay.js';
const lay=(i,t,cam)=>{ const s=F.shots[i-1]; return { dur:1, fov:s.fov, net:1, bam:1, khe:0, bloom:.12, build(sc,c){ const up=s.build(sc,c),m=(s.at||[]).map(q=>q[0]); return ()=>{ for(const q of[t-.05,t])up(q,q/s.dur,m); cam(c); }; } }; };
export const film={ v3:1, v4:1, vignette:.05, shots:[
 lay(4,1.38,c=>datMay(c,0,[-.62,1.60,6.3],[.0,1.72,.2],{fov:39,tay:0,mo:.10})),
 lay(39,1.9,c=>datMay(c,0,[.1,.75,6.2],[-.05,3.85,0],{fov:49,tay:0,mo:.10})),
 lay(19,1.35,c=>{}),
]};

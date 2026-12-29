// Ảnh bìa tập 19 "Ai cắn mặt trăng?": 1 = Tèo nhe răng sún (không dùng); 2 = trăng vừa bị cắn, hai con mắt trong chỗ tối. Chữ ghép bằng bia.mjs
import { film as F } from './can-trang.js';
import { datMay } from '../src/may-quay.js';
const lay=(i,t,cam)=>{ const s=F.shots[i-1]; return { dur:1, fov:s.fov, net:s.net||0, bam:1, khe:0, bloom:s.bloom??.14, build(sc,c){ const up=s.build(sc,c),m=(s.at||[]).map(q=>q[0]); return ()=>{ for(const q of[t-.05,t])up(q,q/s.dur,m); cam(c); }; } }; };
export const film={ v3:1, v4:1, vignette:.05, shots:[
 lay(23,1.72,c=>datMay(c,0,[.05,1.52,3.7],[0,1.72,0],{fov:36,tay:0,mo:.12})),
 lay(3,1.6,c=>{}),
 lay(20,4.2,c=>{ c.rotateX(.15); c.updateMatrixWorld(true); }),
 lay(16,3.0,c=>{}),
 lay(43,3.2,c=>{}),
]};

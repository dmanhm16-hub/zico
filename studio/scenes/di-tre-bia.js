// Ảnh bìa "Sáng nào Tèo cũng đi trễ". Mỗi giây là một phương án; chữ ghép sau bằng bia.mjs
import { put, P, V, may } from './con-do.js';
import { san, buiTre, bun, vac, dan, TEO, XOM, SANG } from './di-tre.js';
const nen=(sc)=>{ const y=san(sc,{...SANG,fogD:.02}); for(const [x,z,s] of[[-2.9,-5,6],[2.9,-5.6,9]]){ const b=buiTre(9,s); b.position.set(x,y(x,z),z); sc.add(b); } return y; };
export const film={ vignette:.2, shots:[
 // A: Tèo lấm bùn vác tre chạy, cả xóm rượt phía sau
 { dur:1, fov:30, net:1, bloom:.12, build(sc,c){ const y=nen(sc); const L=dan(sc,y,[[XOM[0],.98,-3.3,1],[XOM[1],-.95,-3.4,1],[XOM[3],1.75,-4.0,1]]); const h=bun(put(sc,TEO,-.05,y(0,0)-.01,0,.90,.12),1),nam=vac(h,1,3.0,12);
   return t=>{ L.forEach((p,i)=>P(p,.15+i*.13,{run:4,mood:'angry',mouth:'open',level:.8,look:[-.1,0]})); P(h,.12,{run:4.4,mood:'shock',mouth:'open',level:.8,sweat:true,look:[.3,.05],hands:[null,nam()]}); may(c,0,0,[[.25,.95,6.6],[.05,1.98,0]],[[0,0,0],[0,0,0]],{net:[0,1.3,.4],mo:.3}); }; } },
 // B: Tèo gãi đầu cười trừ, người đầy bùn
 { dur:1, fov:30, net:1, bloom:.12, build(sc,c){ const y=nen(sc); const L=dan(sc,y,[[XOM[0],1.05,-2.4,1],[XOM[1],-1.15,-2.8,1]]); const h=bun(put(sc,TEO,0,y(0,0)-.01,0,.92),1);
   return t=>{ L.forEach((p,i)=>P(p,.1+i,{pose:'idle',mood:'angry',mouth:'flat',look:[i?.4:-.4,-.1]})); P(h,.1,{pose:'scratch',mood:'happy',mouth:'open',level:.7,sweat:true}); may(c,0,0,[[0,1.05,6.6],[0,1.98,0]],[[0,0,0],[0,0,0]],{net:[0,1.3,.4],mo:.3}); }; } },
]};

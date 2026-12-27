// Ảnh bìa "Nhà hoang sáng đèn". Mỗi giây là một phương án; chữ ghép sau bằng bia.mjs
import { put, P, V, bong, pl, may } from './con-do.js';
import { dong, datNha, TI, DEM } from './nha-hoang.js';
export const film={ vignette:.42, shots:[
 // A: Tí hoảng hốt trước nhà hoang, cửa sổ sáng có bóng người
 { dur:1, fov:30, net:1, bloom:.2, build(sc,c){ const y=dong(sc,{...DEM,hemiI:2.6},{moon:false,cay:[[-3.6,-9,1],[3.9,-10,2]]}); const n=datNha(sc,y,-.55,-6.2,1.35,-.06),h=put(sc,TI,0,y(0,0)-.01,0,.86); pl(sc,'#ffb878',6,8,1.0,1.3,2.8);
   return t=>{ n.userData.set(1.15,0,1); P(h,.1,{pose:'hoang',mood:'shock',mouth:'scream',level:.9,look:[.1,.05],sweat:true}); may(c,0,0,[[0,1.05,6.6],[0,1.95,0]],[[0,0,0],[0,0,0]],{net:[0,1.3,.5],mo:.35}); }; } },
 // B: Tí rón rén, quay đầu liếc về ngôi nhà
 { dur:1, fov:30, net:1, bloom:.2, build(sc,c){ const y=dong(sc,{...DEM,hemiI:2.6},{moon:false,cay:[[-3.6,-9,1],[3.9,-10,2]]}); const n=datNha(sc,y,-.9,-5.6,1.35,-.10),h=put(sc,TI,-.42,y(0,0)-.01,0,.86,.15); pl(sc,'#ffb878',6,8,.4,1.3,2.8);
   return t=>{ n.userData.set(1.15,0,1); P(h,.1,{pose:'ngam',mood:'shock',mouth:'wavy',look:[.9,.2],sweat:true,crouch:.03}); may(c,0,0,[[.05,1.05,6.6],[.05,1.95,0]],[[0,0,0],[0,0,0]],{net:[-.4,1.3,.5],mo:.35}); }; } },
]};

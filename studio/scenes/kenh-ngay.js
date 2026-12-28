// Ảnh bìa ngang kênh "Xóm Lá" bản ban ngày (2560x1440): cả xóm đứng hai bên tên kênh, bầy kiến khiêng hạt cơm đi trên nóc chữ. Chữ ghép bằng bia.mjs kiểu "kenh"
import * as THREE from 'three';
import { put, P, V, SAU, MAN } from './con-do.js';
import { TEO, NA } from './di-tre.js';
import { BATU, BI } from './chen-com.js';
import { khieng } from './bi-teo.js';
import * as C from '../src/cho.js';
import * as L from '../src/lang-que.js';
import * as X from '../src/ti-hon.js';
import { dieu } from '../src/troi.js';
import { datMay } from '../src/may-quay.js';
const nguoi=(sc,o,s,x,z,ry)=>{ const h=put(sc,o,x,0,z,s,ry),b=L.bongChan(.36*s/.86); b.position.set(x,.012,z+.02); sc.add(b); return h; };
export const film={ v3:1, vignette:.04, shots:[
 { dur:1, fov:26, net:1, bam:1, bloom:.12, build(sc,c){ L.lang(sc,{m:L.SANG,hoa:160,phan:30,duong:2.6,uon:0,cay:[[-5.6,-6,4.9,1.0],[5.7,-6.5,5.0,-1.0],[-2.9,-13,5.6,.7],[3.6,-14,5.8,-.8]],nha:[[-3.9,-9,1.25,.40],[4.1,-9.5,1.25,-.40]]});
   const A=[[SAU,1.0,-1.98,.1,.16,{mood:'joy',mouth:'open',level:.8,pose:'wave',look:[.3,0]}],[BATU,.97,-2.86,-.75,.20,{mood:'happy',mouth:'smile',look:[.5,0],seed:3}],[BI,.86,-3.72,.15,.24,{mood:'joy',mouth:'open',level:.9,dai:1.25,tayThan:[V(-.72,1.95,.10),V(.70,2.0,.10)],lean:.06,look:[.5,0],seed:5}],
     [TEO,.92,1.95,.15,-.18,{mood:'happy',mouth:'open',level:1,dai:1.25,tayThan:[V(-.72,2.05,.10),V(.74,1.34,.26)],look:[-.25,.2],seed:2}],[NA,.90,3.86,.05,-.26,{mood:'joy',mouth:'open',level:.7,pose:'wave',look:[-.5,0],seed:7}],[MAN,1.0,2.96,-.75,-.20,{mood:'happy',mouth:'smile',look:[-.6,0],seed:9}]].map(([o,s,x,z,r,p])=>[nguoi(sc,o,s,x,z,r),p]);
   const k=khieng(sc,10); k.G.scale.setScalar(.34); k.G.position.set(.02,2.21,.0); k.G.rotation.y=-.45;
   const v=C.vit({}); v.position.set(-.72,0,1.35); v.rotation.y=.35; sc.add(v); const g=X.gaCon(); g.scale.setScalar(.42); g.position.set(.80,0,1.4); g.rotation.y=-.30; sc.add(g);
   const d=dieu(); d.position.set(1.05,4.15,-3); d.rotation.z=-.30; d.scale.setScalar(.30); sc.add(d);
   return ()=>{ A.forEach(([h,p])=>P(h,.2,{blinkAt:9,...p})); k.set(.3,{di:3,cao:1,mood:'vui'}); g.userData.set(.6,{look:[-.2,.1],vui:1}); v.userData.set&&v.userData.set(.3,{}); datMay(c,0,[0,1.55,11.2],[0,1.62,0],{fov:26,tay:0,mo:.12}); }; } },
]};

// Ảnh bìa tập 13 "Lỡ bán ông Sáu!": cảnh 1 = Tèo ôm đầu, sau lưng ghe chở ông Sáu ngủ bị kéo đi; cảnh 2 = Tèo tự treo mình lên cây sào với bảng BÁN. Chữ ghép bằng bia.mjs
import { V, P } from './con-do.js';
import { CHO, GS, SEVEN, teo, ong, cobay, nguOng, vit, VIT, wp, TREO, SA, NHE } from './cho-noi.js';
import { datMay } from '../src/may-quay.js';
export const film={ v3:1, v4:1, vignette:.05, shots:[
 { dur:1, fov:40, net:1, bam:1, bloom:.12, build(sc,c){ const T=CHO(sc,SA,{nen:[[0,-6.4,-9,.9],[3,6.6,-9.6,-.9]]}); const g=GS(T,-.35,-1.7,1.30,{hang:0,la:1,moi:1}),ng=nguOng(g,{z:.35}); const s7=SEVEN(T,-.72,2.6,1.35),h=teo(s7,.0,.25,.12),v=vit(s7,.0,1.20,1.05,-1.75,.30); return ()=>{ ng.ngu(.6); P(h,.2,{mood:'shock',mouth:'open',level:1,blinkAt:9,look:[.1,.05],tayThan:[V(-.50,1.66,.30),V(.50,1.66,.30)],tilt:.07}); VIT(v,.4,{mood:'shock',look:[-.3,.4],vo:.5,ha:.8}); datMay(c,0,[.0,3.6,8.3],[.15,2.05,0],{fov:40,tay:0,mo:.10,xoay:.03}); }; } },
 { dur:1, fov:38, net:1, bam:1, bloom:.12, build(sc,c){ const T=CHO(sc,SA,{nen:NHE}); const R=TREO(T,sc),p=R.p; return ()=>{ R.set(.3,{mood:'joy',mouth:'smile',blinkAt:9},.10); datMay(c,0,[p[0]+.35,2.6,p[2]+5.3],[p[0]+.18,3.38,p[2]],{fov:38,tay:0,mo:.12}); }; } },
]};

// Ảnh bìa tập 8 "Cá sấu nuốt Tèo?!": cảnh 1 = Tèo mũi sưng nhìn ra từ giữa hàm cá sấu, cả xóm vác đồ nghề phía sau; cảnh 2 = vòng mặt cả xóm chụm xuống. Chữ ghép bằng bia.mjs
import { V, P } from './con-do.js';
import { nv } from './con-dieu.js';
import { nghe, film as PH } from './ca-sau.js';
import { duongLang, muiSung, hamSau } from '../src/tin-don.js';
import { datMay } from '../src/may-quay.js';
export const film={ vignette:.02, shots:[
 { dur:1, fov:40, net:1, bloom:.08, build(sc,c){ duongLang(sc,{z:[-5,-30]}); const e=muiSung(nv(sc,0,0,0,.6,0)),A=[[1,.98,-.75],[2,-.98,-.75],[6,.30,-1.7],[4,-.50,-1.9]].map(([i,x,z])=>nghe(nv(sc,i,x,0,z,-x*.2),i)); return ()=>{ P(e,.2,{pose:'panic',mood:'shock',mouth:'open',level:1,blinkAt:9}); A.forEach((h,j)=>P(h,.2,{pose:'up',tayThan:h.userData.tay,mood:'shock',mouth:'open',level:1,blinkAt:9,seed:j})); datMay(c,0,[0,1.36,4.05],[0,1.46,0],{fov:42,tay:0,mo:.12}); }; }, ve(x,o){ x.save(); x.translate(0,o.H*.125); hamSau(x,o,.56); x.fillStyle='#3f8a34'; x.fillRect(0,-o.H*.13,o.W,o.H*.135); x.restore(); } },
 { dur:1, fov:86, net:1, bloom:.08, build(sc,c){ const up=PH.shots[31].build(sc,c); return ()=>{ up(.5,.5,[.1]); c.setViewOffset(1080,1920,0,-330,1080,1920); }; } },
]};

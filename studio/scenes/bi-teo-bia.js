// Ảnh bìa tập 11 "Tèo bị teo": cảnh 1 = Tèo bé xíu bị hạt cơm khổng lồ rượt; cảnh 2 = gà con khổng lồ cúi nhìn Tèo và kiến Út. Chữ ghép bằng bia.mjs
import { V, P } from './con-do.js';
import { rung, teo, kien, HL } from './bi-teo.js';
import * as X from '../src/ti-hon.js';
import { bui } from '../src/cho.js';
import { datMay } from '../src/may-quay.js';
export const film={ v3:1, vignette:.05, shots:[
 { dur:1, fov:46, net:1, bam:1, bloom:.2, build(sc,c){ rung(sc,{w:3.4,n:90,locCo:(x,z)=>Math.abs(x)>3.6&&z<-1.5}); const h=teo(sc,-.55,1.6,.12),g=X.hatCom(4.9,{mat:true}),B=bui(sc,20),u=kien(sc,X.UT,1.05,1.9,-.15); g.position.set(.15,3.05,-2.0); g.rotation.set(.25,0,-.16); sc.add(g); return ()=>{ g.userData.set(.6,{gian:1,mieng:.85,look:[-.2,-.7]}); P(h,.27,{run:3.6,pose:'panic',mood:'shock',mouth:'open',level:1,blinkAt:9,look:[.3,.5]}); h.position.y=.10; u.userData.set(.6,{di:3,tay:'reo',mood:'so',lv:.9}); B(.25,[[0,-1.8,0,-1.2,.62,-1],[0,1.9,0,-1.2,.62,1],[.05,-2.4,0,-.2,.45,-1],[.05,2.4,0,-.2,.45,1],[0,-.8,0,-1.6,.6,-1],[0,.8,0,-1.6,.6,1]],.6); datMay(c,0,[.1,.75,7.4],[.1,2.65,0],{fov:48,tay:0,mo:.15,xoay:.04}); }; } },
 { dur:1, fov:46, net:1, bam:1, bloom:.16, build(sc,c){ rung(sc,{n:70,w:4.5,cao:[5,8.5]}); const g=X.gaCon(); g.scale.setScalar(5.5); g.position.set(.1,0,-5.0); sc.add(g); const h=teo(sc,-1.15,2.4,.35),u=kien(sc,X.UT,1.15,2.3,-.35),o=X.ot(2.3); sc.add(o); return ()=>{ g.userData.set(.6,{ha:.75,look:[-.25,-.55],to:1,guc:.10,k:0,buoc:0}); P(h,.2,{mood:'shock',mouth:'open',level:1,blinkAt:9,look:[.5,.6],dai:1.4,tayThan:[V(-.58,2.34,-.02),V(.58,2.34,-.02)]}); o.position.set(-1.15,2.12,2.4); o.rotation.z=.10; u.userData.set(.6,{tay:'so',mood:'so',lv:.8}); datMay(c,0,[0,1.5,9.6],[0,4.35,-2],{fov:52,tay:0,mo:.12}); }; } },
]};

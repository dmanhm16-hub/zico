// Ảnh bìa tập 15 "Cái giếng trả hai": cảnh 1 = Tèo ôm đầu giữa hai bà Tư, giếng phun nước; cảnh 2 = Tèo cầm một viên kẹo, giếng nhả hai. Chữ ghép bằng bia.mjs
import { V, P } from './con-do.js';
import { SAN, SG, GI, batu, teo } from './gieng.js';
import { toe } from '../src/doi-nguoi.js';
import * as G from '../src/gieng.js';
import { datMay } from '../src/may-quay.js';
export const film={ v3:1, v4:1, vignette:.05, shots:[
 { dur:1, fov:38, net:1, bam:1, bloom:.12, build(sc,c){ SAN(sc,SG); const g=GI(sc,{z:-1.1}),h=teo(sc,0,1.75,0),a=batu(sc,-1.02,.35,.30),b=batu(sc,1.02,.35,-.30),tt=toe(sc,0,.6,-1.1,110,3,1.9); return ()=>{ g.userData.set(.3,{muc:.1,sang:.5,rung:0}); tt(.42); P(h,.2,{mood:'shock',mouth:'open',level:1,blinkAt:9,tayThan:[V(-.50,1.62,.30),V(.50,1.62,.30)]}); [a,b].forEach((w,i)=>P(w,.2,{pose:'hip',mood:'angry',mouth:'flat',look:[i?-.5:.5,-.15],blinkAt:9,seed:i*2})); datMay(c,0,[0,1.55,8.4],[0,1.62,.4],{fov:38,tay:0,mo:.12}); }; } },
 { dur:1, fov:38, net:1, bam:1, bloom:.14, build(sc,c){ SAN(sc,SG); const g=GI(sc,{z:.2}),h=teo(sc,0,-1.05,0),k1=G.keo(1.25),k2=G.keo(1.25,'#f5a400'),tt=toe(sc,0,.55,.2,34,5,.8); sc.add(k1,k2); return ()=>{ g.userData.set(.3,{muc:.1,sang:.08,rung:0}); tt(.30); k1.position.set(-.86,1.72,.55); k2.position.set(.86,1.72,.55); k1.rotation.set(.1,.2,.35); k2.rotation.set(.1,-.2,-.35); P(h,.2,{mood:'shock',mouth:'open',level:.9,blinkAt:9,tayThan:[V(-.46,1.05,.50),V(.46,1.05,.50)],look:[0,0]}); datMay(c,0,[0,1.75,7.0],[0,1.45,0],{fov:38,tay:0,mo:.10}); }; } },
]};

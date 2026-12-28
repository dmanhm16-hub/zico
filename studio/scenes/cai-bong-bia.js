// Ảnh bìa tập 14 "Cái bóng nghỉ chơi": cảnh 1 = Tèo ôm đầu, cái bóng khoanh tay giận quay đi; cảnh 2 = cái bóng khổng lồ sau lưng Tèo tỉnh bơ. Chữ ghép bằng bia.mjs
import { V, P } from './con-do.js';
import { XOM, CH, HO, teo, bong, matTroi } from './cai-bong.js';
import { datMay } from '../src/may-quay.js';
export const film={ v3:1, v4:1, vignette:.05, shots:[
 { dur:1, fov:36, net:1, bam:1, bloom:.12, build(sc,c){ XOM(sc,CH); const h=teo(sc,-.62,.35,.30),b=bong(sc,.68,.35,0); return ()=>{ P(h,.2,{mood:'shock',mouth:'open',level:1,blinkAt:9,look:[.7,.05],tayThan:[V(-.50,1.66,.30),V(.50,1.66,.30)],tilt:.06}); b.set(.2,{k:1,x:.68,z:.35,ry:.10,mat:'gian',look:[.6,.1],nham:false,rim:1.1,dang:{pose:'hip',tilt:-.07}}); datMay(c,0,[0,1.35,7.1],[.02,1.62,.3],{fov:36,tay:0,mo:.12}); }; } },
 { dur:1, fov:44, net:1, bam:1, bloom:.14, build(sc,c){ XOM(sc,{...HO,nang:[-8,4.4,4.5]},{duong:4.2}); matTroi(sc,-13,7,-52,4,'#ff8a2e'); const h=teo(sc,-.30,2.5,.1),b=bong(sc); return ()=>{ P(h,.2,{mood:'happy',mouth:'smile',blinkAt:9,look:[.9,.5],pose:'idle'}); b.set(.2,{s:2.15,k:1,x:.38,z:-1.4,ry:-.05,mat:'gian',look:[-.25,-.8],nham:false,rim:1.2,dang:{pose:'hip',lean:.10}}); datMay(c,0,[.05,.95,8.6],[.05,2.75,0],{fov:44,tay:0,mo:.16}); }; } },
]};

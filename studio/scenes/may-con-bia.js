// Ảnh bìa tập 17 "Đám mây đi lạc": cảnh 1 = trời nắng mà mưa trút đúng một mình Tèo; cảnh 2 = Tèo ôm Bông tí hon giữa sân ướt soi bóng. Chữ ghép bằng bia.mjs
import { V, P } from './con-do.js';
import { SAN, HAN, SG, MUA_, teo, batu, ong, vt, by, mua1, duoi, uotDat, muaTo, ngoiDat, tayCua } from './may-con.js';
import { uotNguoi } from '../src/nuoc-that.js';
import { datMay } from '../src/may-quay.js';
export const film={ v3:1, v4:1, vignette:.05, shots:[
 { dur:1, fov:40, net:1, bam:1, bloom:.12, build(sc,c){ SAN(sc,SG); const h=teo(sc,0,.4,0),b=by(sc,0,2.76,.4,.70),m=mua1(sc,460),A=[batu(sc,-1.42,-1.5,.5),ong(sc,1.46,-1.5,-.5)],v=vt(sc,1.12,.9,.85,-.7); return ()=>{ const t=2.2; P(h,t,{mood:'panic',mouth:'open',level:.9,look:[0,.9],tayThan:[V(-.52,1.30,.34),V(.52,1.30,.34)],blinkAt:9}); b.userData.set(t,{mood:'khoc',mo:1,voi:1.2,look:[0,-.5]}); m(t,h,duoi(b,h,t,{k:1,r:.72,vung:1.25})); A.forEach((q,i)=>P(q,t,{mood:'shock',mouth:'open',level:.8,look:[i?-.7:.7,.3],blinkAt:9})); v.userData.set(t,{mood:'squint',look:[-.5,.6]}); datMay(c,0,[.25,1.45,7.7],[0,2.46,.2],{fov:40,tay:0,mo:.10}); }; } },
 { dur:1, fov:34, net:1, bam:1, bloom:.13, build(sc,c){ HAN(sc,{},MUA_); uotDat(sc,.95); const h=teo(sc),b=by(sc,0,1,.6,.24),mu=muaTo(sc,420); uotNguoi(h); ngoiDat(h,0,0,.05); return ()=>{ const t=2.2; P(h,t,{mood:'sad',mouth:'smile',look:[0,-.5],lean:.06,blinkAt:9,tayThan:[V(-.20,1.00,.62),V(.20,1.00,.62)]}); const A=tayCua(h,0),B=tayCua(h,1); b.position.set((A.x+B.x)/2,A.y+.17,A.z+.08); b.userData.set(t,{mood:'buon',mo:.1,look:[0,.7],troi:0}); mu(t+2,.6); datMay(c,0,[.10,1.05,4.7],[0,1.28,.2],{fov:34,tay:0,mo:.12}); }; } },
]};

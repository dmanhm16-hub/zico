// Ảnh bìa tập 10 "Đổi người": cảnh 1 = hai hồn bay chéo sang người nhau dưới trái dừa cười; cảnh 2 = ông Sáu đánh đu phía sau, Tèo ngồi uống trà nghiêm trang. Chữ ghép bằng bia.mjs
import * as THREE from 'three';
import { V, P } from './con-do.js';
import { chen } from './chen-com.js';
import { ong, teo, hieu, traBan, diem, NHO, LUNG } from './doi-nguoi.js';
import { ngoiGhe } from './chen-com.js';
import * as L from '../src/lang-que.js';
import * as X from '../src/doi-nguoi.js';
import { datMay } from '../src/may-quay.js';
export const film={ v3:1, vignette:.05, shots:[
 { dur:1, fov:40, net:1, bam:1, bloom:.35, build(sc,c){ L.lang(sc,{...NHO,m:L.SANG,phan:20}); const g=ong(sc,-.62,0,.18),h=teo(sc,.62,.05,-.18),a=X.hon('teo',.98),b=X.hon('ong',.98),va=X.vet(sc,'#ffe063'),vb=X.vet(sc,'#8ff5df'); sc.add(a,b);
   const q=(k,s)=>[s*(.72-1.44*k),2.15+.95*Math.sin(Math.PI*k),.35+s*.10];
   return ()=>{ P(g,.2,{mood:'shock',mouth:'open',level:1,pose:'panic',blinkAt:9,look:[.3,.6]}); P(h,.2,{mood:'shock',mouth:'open',level:1,pose:'panic',blinkAt:9,seed:2,look:[-.3,.6]}); a.position.set(...q(.87,1)); b.position.set(...q(.87,-1)); a.rotation.z=.45; b.rotation.z=-.45; a.userData.set(.1,1); b.userData.set(.1,1); va(.78,t=>q(t,1),1,.62); vb(.78,t=>q(t,-1),1,.62); datMay(c,0,[0,1.35,6.4],[0,2.02,0],{fov:42,tay:0,mo:.15}); }; } },
 { dur:1, fov:40, net:1, bam:1, bloom:.15, build(sc,c){ L.lang(sc,{...NHO,duong:0,m:L.TRUA,phan:20,cay:[[-3.8,-6.5,5.2,.8],[4.4,-7,5.6,-.9]],nha:[[-4.6,-10,1.2,.5]]}); const x=X.xichDu(); x.position.set(.80,0,-1.3); x.rotation.y=-.30; sc.add(x); const o=ong(sc); x.userData.ghe.add(o); traBan(sc,-.52,1.0); const h=ngoiGhe(sc,teo(sc),-.52,.95,.10,.24),ch=chen(0); ch.scale.setScalar(.78); sc.add(ch);
   return ()=>{ x.userData.set(-.62); o.position.set(0,-x.userData.dai-.60*.815+.02,.02); P(o,.2,{mood:'joy',mouth:'open',level:1,tayThan:[V(-.50,1.60,-.04),V(.50,1.60,-.04)],chanThan:[V(-.24,.78,.70),V(.24,.82,.70)],lean:-.12}); hieu(h,.2,'_',{lean:.03,mood:'calm',mouth:'flat',blinkAt:9,tayThan:[V(-.12,1.14,.50),V(.12,1.14,.50)]}); const p=diem(h,0,1.20,.54,'bob'); ch.position.set(p[0],p[1]-.05,p[2]); datMay(c,0,[.0,1.75,7.4],[.18,2.05,0],{fov:42,tay:0,mo:.10}); }; } },
]};

// Ảnh bìa tập 12 "Để mai!": cảnh 1 = Tèo ôm đầu giữa cơn lốc tờ lịch số 8; cảnh 2 = Ngày Mai khổng lồ giận dữ, Tèo bé xíu. Chữ ghép bằng bia.mjs
import { V, P } from './con-do.js';
import { XOM, teo, ong, vt, gaRom, te, TE } from './de-mai.js';
import * as X from '../src/de-mai.js';
import { lang, SANG } from '../src/lang-que.js';
import { datMay } from '../src/may-quay.js';
export const film={ v3:1, vignette:.05, shots:[
 { dur:1, fov:40, net:1, bam:1, bloom:.18, build(sc,c){ lang(sc,XOM(SANG)); const h=teo(sc,.0,1.55,.0),o=ong(sc,1.25,-.6),v=X.voChuoi(1.2),g=gaRom(sc,-6,-2.4,1.15,.35); g.scale.setScalar(1.15); sc.add(v); v.position.set(1.05,.42,.6); v.rotation.set(-.8,.4,.3); const L=[[-1.02,2.36,-.3,.66,.20,.22],[1.10,2.40,-.5,.70,-.2,-.20],[-1.12,1.05,1.0,.50,.4,-.18],[-.92,.05,2.2,.42,.3,.16],[.98,-.05,2.3,.42,-.3,-.14]].map(([x,y,z,s,a,b])=>{ const p=X.trang(X.TO8,{w:.9,h:1.2}); p.scale.setScalar(s*1.25); p.position.set(x,y+.4,z); p.rotation.set(-.10,a,b); sc.add(p); return p; }); return ()=>{ g.userData.set(.3,{ha:1,vo:.8,look:[.3,.2]}); const k=te(o,.34,1.18,-.6); P(o,.3,{...TE(k,.3),level:.95,mouth:'open',tayThan:[V(-.74,1.62,.18),V(.74,1.70,.12)]}); P(h,.2,{mood:'shock',mouth:'open',level:1,blinkAt:9,look:[0,.1],tayThan:[V(-.50,1.66,.30),V(.50,1.66,.30)],tilt:.08}); datMay(c,0,[0,1.35,6.6],[0,2.05,0],{fov:40,tay:0,mo:.2,xoay:.03}); }; } },
 { dur:1, fov:46, net:1, bam:1, bloom:.16, build(sc,c){ lang(sc,XOM(SANG)); const n=X.toNguoi(X.TO9); n.scale.setScalar(2.65); n.position.set(.25,0,-2.0); sc.add(n); const h=teo(sc,-.95,1.7,.35),v=vt(sc,1.15,1.9,.8,-.5); return ()=>{ n.userData.set(.6,{gian:1,to:1.12,koChop:1,mieng:.95,cong:-1,look:[-.45,-.45],nga:.12,tay:[[-.72,.72,.30],[.72,.72,.30]]}); P(h,.2,{mood:'shock',mouth:'wavy',sweat:true,blinkAt:9,look:[.5,.6],tayThan:[V(-.22,1.22,.46),V(.22,1.22,.46)],lean:-.12}); v.userData.set(.6,{ha:.8,vo:.6,mood:'shock',look:[-.4,.6]}); datMay(c,0,[0,.95,7.6],[0,2.92,0],{fov:46,tay:0,mo:.15}); }; } },
]};

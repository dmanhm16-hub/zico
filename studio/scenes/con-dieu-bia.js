// Ảnh bìa tập 7 "Con diều to nhất xóm": cảnh 1 = cả xóm nắm chân nhau đu dưới diều, xa bên dưới là xóm hình chiếc lá; cảnh 2 = cả xóm rớt. Chữ ghép bằng bia.mjs
import { V, may } from './con-do.js';
import { doan, SO, vitBay, BT, film as PH } from './con-dieu.js';
import { vt } from './vit-so-chuong.js';
import * as T from '../src/troi.js';
export const film={ vignette:.02, shots:[
 { dur:1, fov:34, net:1, bloom:.08, build(sc,c){ T.troi(sc,BT); const D=doan(sc,3,{no:6,dy:4.05,dx:.05}),v=vt(sc,0,0,1.35),my=T.dayMay(sc,[[-4.2,-3.4,-6,1.7,0],[4.4,1.6,-8,1.9,1],[-5,5.6,-9,2.0,2],[4.6,-5,-7,1.7,0]]),B=[0,1].map(i=>{ const q=T.conCo(); q.scale.setScalar(2.2); q.position.set([2.35,2.6][i],[-.6,-3.2][i],-1); q.rotation.y=-.7; q.userData.set(.1+.25*i,{ngac:1,look:[-.5,.2]}); sc.add(q); return q; }); return ()=>{ my(0); D.set(.35,{lac:.05,cong:.05,lech:-2.4,f:j=>({mood:['joy','shock','shock'][j],mouth:'open',level:.95,look:[0,0],blinkAt:9})}); D.d.rotation.z=-.06; vitBay(v,.3,-2.1,-3.6,.6,{quay:.45,mood:'happy',ha:1}); may(c,0,0,[[0,1.35,23],[0,2.35,0]],[[0,1.35,23],[0,2.35,0]],{tay:0,mo:0}); }; } },
 { dur:1, fov:44, net:1, bloom:.08, build(sc,c){ const up=PH.shots[28].build(sc,c); return ()=>{ up(.72,.5,[.2]); may(c,0,0,[[0,12.9,-1.3],[0,0,-2.15]],[[0,12.9,-1.3],[0,0,-2.15]],{tay:0,mo:0}); }; } },
]};

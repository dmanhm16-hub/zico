// Ảnh bìa "Ngày bị khoanh đỏ" (tập 5, Tết Dương lịch). Mỗi giây là một phương án; chữ ghép sau bằng bia.mjs
import * as THREE from 'three';
import { put, P, V, MAN, SAU, pl, may } from './con-do.js';
import { TI } from './nha-hoang.js';
import { TEO } from './di-tre.js';
import { BATU, khanRan } from './chen-com.js';
import { hoi, denDay, lich, phao, mayNghi, veDieu, veNo, veChe } from './khoanh-do.js';
const no=(sc)=>phao(sc,[[0,-3.4,9.5,-36,'#ff5a4a',5],[0,3.6,10,-36,'#ffd24a',5],[0,-6,16,-36,'#6fe0ff',4.6],[0,6,16.5,-36,'#ff8ad0',4.6]]);
export const film={ vignette:.35, shots:[
 // A: Tí giơ cuốn lịch to có ngày mùng 5 khoanh đỏ, Mận và Tèo hai bên, đèn lồng, pháo hoa
 { dur:1, fov:30, net:1, bloom:.02, build(sc,c){ const y=hoi(sc,{den:false}); denDay(sc,[-3,2.95,-1.6],[3,2.95,-1.6],9,.25,1.1); const p=no(sc); const Y=y(0,0),h=put(sc,TI,0,Y,0,.86),a=put(sc,MAN,-.72,y(-.7,-.35),-.35,.84,.2),b=put(sc,TEO,.74,y(.7,-.35),-.35,.90,-.2),L=lich({n:5,k:1},{day:false}); L.scale.setScalar(1.48); L.position.set(0,Y+1.02,.62); L.rotation.x=-.06; sc.add(L); pl(sc,'#ffe0bc',17,9,.3,2.6,3.6);
   return ()=>{ p(.55); P(h,.6,{hands:[V(-.38,Y+.55,.62),V(.38,Y+.55,.62)],mood:'shock',mouth:'open',level:.7,look:[0,-.1]}); P(a,.4,{pose:'panic',mood:'shock',mouth:'open',level:.6,look:[.7,-.4]}); P(b,.8,{pose:'think',mood:'happy',mouth:'smile',look:[-.7,-.4]}); may(c,0,0,[[.0,1.70,6.2],[0,1.88,0]],[[0,0,0],[0,0,0]],{net:[0,1.4,.4],mo:.2,tay:0}); }; } },
 // B: ba người đoán ba kiểu, mỗi người một bóng nghĩ
 { dur:1, fov:30, net:1, bloom:.02, build(sc,c){ const y=hoi(sc,{den:false}); denDay(sc,[-3,3.5,-2.6],[3,3.5,-2.6],9,.25,1.0); const Y=y(0,0),t=put(sc,TEO,-.70,Y,.10,.86,.2),s=put(sc,SAU,.0,Y,-.40,1,0),b=khanRan(put(sc,BATU,.74,Y,.05,.93,-.2)),L=lich({n:5,k:1},{day:false}); L.scale.setScalar(1.18); L.position.set(0,Y+.86,.72); L.rotation.x=-.06; sc.add(L); [[veDieu,-.66,2.36,.1],[veNo,.02,2.66,-.4],[veChe,.70,2.36,.05]].forEach(([v,x,h,z])=>{ const g=mayNghi(sc,v,.86,.64,0)(1); g.position.set(x,Y+h,z); }); pl(sc,'#ffe0bc',17,9,.3,2.6,3.6);
   return ()=>{ P(t,.5,{pose:'up',mood:'joy',mouth:'open',level:.8}); P(s,.5,{hands:[V(-.31,Y+.48,.72),V(.31,Y+.48,.72)],mood:'shock',mouth:'open',level:.4}); P(b,.5,{mood:'joy',mouth:'smile'}); may(c,0,0,[[.0,1.9,8.0],[0,2.56,0]],[[0,0,0],[0,0,0]],{net:[0,1.4,.2],mo:.2,tay:0}); }; } },
]};

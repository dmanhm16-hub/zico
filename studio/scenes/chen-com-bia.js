// Ảnh bìa "Chén cơm thứ hai". Mỗi giây là một phương án; chữ ghép sau bằng bia.mjs
import { put, P, V, MAN, pl, may } from './con-do.js';
import { TI } from './nha-hoang.js';
import { TEO } from './di-tre.js';
import { BATU, khanRan, nha, ban, ghe, chen, tayMa } from './chen-com.js';
const bay=(sc)=>{ ban(sc,0,.42,1.5,.66); const a=chen(1.7); a.position.set(.10,.44,.36); a.scale.setScalar(1.55); sc.add(a); return a; };
export const film={ vignette:.5, shots:[
 // A: bàn tay ma thò lên lấy chén cơm, bà Tư mù vẫn cười, ba đứa nhỏ hét ngoài cửa sổ
 { dur:1, fov:30, net:1, bloom:.04, build(sc,c){ nha(sc,{so:[.55,1.25],bac:1.02,cua:null,anh:false,song:false,toi:.60,Z:-1.3,tx:1.2}); bay(sc); ghe(sc,.62,-.30,-.42,'#cf4b34',1.05); const h=khanRan(put(sc,BATU,-.52,0,-.28,.95,.28)); const g=tayMa(); g.position.set(.53,.47,-.01); g.rotation.y=-.80; g.scale.setScalar(1.75); sc.add(g); const t=put(sc,TI,.56,0,-1.75,.84,-.12); pl(sc,'#ffb060',5,5,.1,1.5,1.9);
   return ()=>{ g.userData.bo(.35); P(h,.6,{blinkAt:.6,mood:'joy',mouth:'smile',hands:[null,null],look:[.3,0]}); P(t,.3,{pose:'panic',mood:'shock',mouth:'open',level:1,sweat:true}); may(c,0,0,[[.05,1.15,6.3],[0,1.42,0]],[[0,0,0],[0,0,0]],{net:[.1,.9,.2],mo:.15,tay:0}); }; } },
 // B: cận chén cơm và bàn tay, ghế đỏ trống, bà Tư phía sau
 { dur:1, fov:30, net:1, bloom:.04, build(sc,c){ nha(sc,{so:null,cua:.62,mo:1,anh:false,toi:.66,Z:-1.7}); bay(sc); ghe(sc,.60,-.45,-.42,'#cf4b34',1.05); const h=khanRan(put(sc,BATU,-.40,0,-.50,.95,.22)); const g=tayMa(); g.position.set(.56,.50,-.02); g.rotation.y=-.80; g.scale.setScalar(2.0); sc.add(g); pl(sc,'#ffb060',5,5,.1,1.4,2.0);
   return ()=>{ g.userData.bo(.35); P(h,.6,{blinkAt:.6,mood:'joy',mouth:'smile',look:[.3,-.1]}); may(c,0,0,[[.12,1.0,4.6],[.05,1.20,0]],[[0,0,0],[0,0,0]],{net:[.1,.8,.2],mo:.2,tay:0}); }; } },
]};

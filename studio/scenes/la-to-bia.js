// Ảnh bìa tập 9 "Cuộc thi la to nhất xóm": cảnh 1 = bà Tư hét, vịt và mấy đứa nhỏ bay; cảnh 2 = ba thí sinh la quanh cái máy đo. Chữ ghép bằng bia.mjs
import { V, P, put } from './con-do.js';
import { nv } from './con-dieu.js';
import { vt, nonLa } from './vit-so-chuong.js';
import { canh, dayCo } from '../src/cho.js';
import * as H from '../src/hoi-la.js';
import { datMay } from '../src/may-quay.js';
const nen=sc=>{ canh(sc,{co:'#7fb545',nha:[[-3.9,-6.5,1.25,.35],[4.0,-7.6,1.3,-.35]],cay:[[-2.6,-4.4,5],[2.9,-5.2,5.4]]}); };
export const film={ vignette:.02, shots:[
 { dur:1, fov:40, net:1, bloom:.08, build(sc,c){ nen(sc); const b=nv(sc,6,0,0,0,0),A=[[4,-1.30,.12,.25,-.50],[5,1.36,.30,.0,.50]].map(([i,x,y,z,r])=>{ const h=nv(sc,i,x,y,z,0); h.rotation.z=r; return h; }),v=vt(sc,.72,1.0,.8),n=nonLa(.8); v.position.y=-.12; v.rotation.set(-.2,-.5,-.35); n.position.set(-1.0,2.0,-1.6); n.rotation.set(.5,0,-.6); sc.add(n); const s=H.songAm({to:1.5,xa:2,v:3,n:5}); s.position.set(0,1.2,.45); sc.add(s);
   return ()=>{ b.scale.multiplyScalar(1.22/(b.userData.q??1)); b.userData.q=1.22; P(b,.2,{mood:'angry',level:1,blinkAt:9,lean:.10,tayThan:[V(-.62,1.05,.1),V(.62,1.05,.1)]}); A.forEach((h,i)=>P(h,.2,{pose:'up',mood:'shock',mouth:'open',level:1,blinkAt:9,seed:i})); v.userData.rom.visible=false; v.userData.set(.35,{vo:1,mood:'shock',ha:1}); s.visible=false; datMay(c,0,[0,1.05,4.5],[0,1.62,0],{fov:46,tay:0,mo:.15}); }; }, ve(x,o){ x.save(); x.globalCompositeOperation='destination-over'; x.restore(); H.vongSong(x,o,360,735,.75,{n:4,v:420,a:.55}); } },
 { dur:1, fov:40, net:1, bloom:.08, build(sc,c){ nen(sc); dayCo(sc,[-2.6,2.95,-1.4],[2.6,2.95,-1.4],12,.35); const A=[nv(sc,1,0,0,-.35,0),nv(sc,4,-.72,0,.25,.18),nv(sc,2,.80,0,.15,-.18)],m=H.mayDo(),f=H.ca(); m.scale.setScalar(1.0); m.position.set(0,.10,1.25); f.position.set(1.02,1.75,.75); f.rotation.y=-.5; sc.add(m);
   return ()=>{ A.forEach((h,i)=>P(h,.2,{mood:i===1?'squint':'angry',level:1,blinkAt:9,tilt:[0,.10,-.10][i],tayThan:i===2?[V(-.24,1.36,.46),V(.30,1.72,.55)]:[V(-.24,1.36,.46),V(.24,1.36,.46)]})); m.userData.set(.2,1.05,{rung:1}); f.userData.set(.2,{so:1}); datMay(c,0,[0,1.15,4.4],[0,1.30,0],{fov:44,tay:0,mo:.12}); }; }, ve(x,o){ } },
]};

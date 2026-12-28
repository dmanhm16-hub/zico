// Soi đạo cụ thế giới tí hon (tập 11)
import * as THREE from 'three';
import * as X from '../src/ti-hon.js';
import * as M from '../src/may-quay.js';
import { vienSang } from '../src/lang-que.js';
import { put, P } from './con-do.js';
import { TEO } from './di-tre.js';
vienSang(.4);
const co=(sc,f)=>{ X.datGan(sc,{loc:(x,z,s)=>s<.3||Math.abs(x)>4}); X.rungCo(sc,60,[-18,18,-28,-3]); return f; };
export const film={ v3:1, vignette:.14, ten:()=>null, shots:[
 {dur:1,fov:34,net:1,bloom:.16,build(sc,c){ co(sc); const t=put(sc,TEO,-1.5,0,0,.86,.2),k=X.kien(X.UT),h=X.hatCom(1.3,{mat:true}); k.position.set(.2,0,.3); h.position.set(1.7,.32,.4); sc.add(k,h); const q=X.DAN.slice(0,4).map((o,i)=>{ const z=X.kien(o); z.position.set(-1.8+i*1.2,0,-1.8); sc.add(z); return z; }); return u=>{ P(t,u,{mood:'happy'}); k.userData.set(u,{tay:'chong',mood:'gian',lv:.6}); h.userData.set(u,{}); q.forEach((z,i)=>z.userData.set(u,{tay:['nang','chao','so','om'][i],mood:['vui','joy','so','thuong'][i],lv:i%2*.5})); M.datMay(c,u,[.2,1.5,6.6],[.1,1.0,-.3],{mo:.4}); }; }},
 {dur:1,fov:40,net:1,bloom:.16,build(sc,c){ co(sc); const g=X.gaCon(); g.scale.setScalar(9); g.position.set(0,0,-6); sc.add(g); const t=put(sc,TEO,0,0,4,.86,0); return u=>{ g.userData.set(u,{ha:.5,buoc:.2}); P(t,u,{mood:'shock'}); M.datMay(c,u,[1.5,1.6,13],[0,4.8,-4],{mo:.3}); }; }},
 {dur:1,fov:42,net:1,bloom:.16,build(sc,c){ X.datGan(sc,{soi:0}); X.chieu(sc); const b=X.chenGa(); b.position.set(3,0,-11); sc.add(b); const d=X.dua(); d.position.set(-6,.5,-3.5); d.rotation.y=.25; sc.add(d); const t=put(sc,TEO,-1.5,0,1,.86,.2); const o=X.ot(); o.position.set(1.8,.2,1.5); sc.add(o); return u=>{ P(t,u,{mood:'shock'}); M.datMay(c,u,[-.5,1.5,9],[.5,3.8,-3],{mo:.3}); }; }},
 {dur:1,fov:40,net:1,bloom:.2,build(sc,c){ X.hang(sc); const h=X.hatCom(2.0); h.position.set(0,1,-1); sc.add(h); const q=X.DAN.map((o,i)=>{ const z=X.kien(o); const a=i/10*4.6-2.3; z.position.set(Math.sin(a)*2.6,0,-1-Math.cos(a)*2.2); z.lookAt(0,0,-1); sc.add(z); return z; }); const l=X.long(); l.position.set(0,4,-1); sc.add(l); return u=>{ q.forEach((z,i)=>z.userData.set(u,{tay:'reo',mood:'joy',seed:i})); M.datMay(c,u,[0,2.6,7.4],[0,1.6,-1],{mo:.3}); }; }},
 {dur:1,fov:36,net:1,bloom:.16,build(sc,c){ X.datGan(sc,{soi:0}); X.chieu(sc); const a=X.banTay(); a.position.set(-1.8,2.1,0); sc.add(a); const b=X.banTay(); b.position.set(-1.8,7.6,-1); b.userData.set(1); sc.add(b); const h=X.hatCom(1.3,{mat:true}); h.position.set(2.6,.3,0); sc.add(h); return u=>M.datMay(c,u,[1,4,16],[0,4.6,0],{mo:.2}); }},
 {dur:1,fov:40,net:1,bloom:.16,build(sc,c){ co(sc); const v=X.vung(sc,0,-1,5); const k=X.canh(12); k.position.set(0,.5,-1); sc.add(k); const d=X.dep(.6); d.position.set(-5,0,-7); sc.add(d); const l=X.coBaLa(4,1.1); l.position.set(3.6,0,-4); sc.add(l); const g=X.giot(.6); g.position.set(3.3,1.5,1); sc.add(g); return u=>{ v(u,[[0,0,1]]); M.datMay(c,u,[-1,4,9],[0,1,-2],{mo:.2}); }; }},
]};

import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { put, P } from './con-do.js';
import { TEO } from './di-tre.js';
import * as L from '../src/lang-que.js';
import * as B from '../src/cai-bong.js';
const DA=['vui','gian','buon','ngo','so','le','cuoi','thuong'];
export const film={ v3:1, v4:1, vignette:.1, shots:[
 { dur:1, fov:40, net:1, bloom:.14, build(sc,c){ L.lang(sc,{m:L.SANG}); const T=put(sc,TEO,-1.0,0,0,.86,0),b=[0,.25,.6,1].map((k,i)=>[B.bongNguoi(sc,TEO,.86,-1.0+i*.95,i?0:0,0),k]); T.traverse(q=>q.castShadow=false); return t=>{ P(T,t,{pose:'wave',mood:'joy'}); b.forEach(([q,k],i)=>q.set(t,{k,L:[.55,.75],mat:DA[i],mo:i===1?.6:0,nham:false,dang:{pose:i===3?'hip':'wave'}})); c.position.set(.5,2.6,6.6); c.lookAt(.5,.7,.3); c.userData.net=6.6; }; } },
 { dur:1, fov:30, net:1, bloom:.14, build(sc,c){ L.lang(sc,{m:L.CHIEU}); const b=DA.map((m,i)=>B.bongNguoi(sc,TEO,.86,(i%4-1.5)*1.0,i<4?0:-1.8,0)); return t=>{ b.forEach((q,i)=>q.set(t,{k:1,mat:DA[i],mo:i%2?.55:0,nham:false,y:i<4?0:.9,look:[.4,.2]})); c.position.set(0,2.0,8.2); c.lookAt(0,1.35,0); c.userData.net=8; }; } },
 { dur:1, fov:44, net:1, bloom:.14, build(sc,c){ L.lang(sc,{m:L.SANG}); const d=B.diaBanh(6,1.6); d.position.set(-1,0,1.2); const l=B.luBe(); l.position.set(.6,0,1); const v=B.hinhVe(); v.position.set(-1.6,.02,-.6); const a=B.daTo(); a.position.set(1.4,0,-5); const w=B.taiVai(); w.rotation.x=-1.5; w.position.set(1.8,.05,1.6); sc.add(d,l,v,a,w); return t=>{ v.userData.set(1); w.userData.set(t); c.position.set(0,2.9,6.6); c.lookAt(.2,1.6,-1); c.userData.net=6; c.userData.mo=.2; }; } },
]};

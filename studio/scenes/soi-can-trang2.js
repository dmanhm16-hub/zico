// soi đạo cụ tập 19
import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import * as K from '../src/can-trang.js';
import { datMay } from '../src/may-quay.js';
import { P, V, put } from './con-do.js';
import { TEO } from './di-tre.js';
import * as C from '../src/cho.js';
import { teo, vt } from './cai-nut.js';
const PI=Math.PI, nen=(sc)=>{ const s=K.troiDem(sc,{tren:'#141a63',giua:'#3a3aa0',duoi:'#8a6ad0'}),k=new THREE.DirectionalLight('#fff0c8',2.9); k.position.set(-4,6,6); k.castShadow=true; k.shadow.mapSize.set(2048,2048); Object.assign(k.shadow.camera,{left:-5,right:5,top:6,bottom:-4}); sc.add(k,new THREE.HemisphereLight('#cfd6ff','#c08a50',1.4)); return s; };
const CUOI={skin:'#e2a077',shoe:'#e2a077',shirt:'#8c86c8',pants:'#6b5646',hair:'spiky',hairColor:'#5a3522',build:{w:.90,h:1}};
export const film={ v3:1, v4:1, vignette:.12, shots:[
 { dur:1, fov:34, net:0, bloom:.10, build(sc,c){ const s=nen(sc),m=K.trang(9,{dat:1,sang:.16,seed:5}); m.position.y=-9; sc.add(m); const y=(x,z)=>m.userData.cao(x,z)-9; const a=teo(sc,-.62,.6,.35),b=put(sc,CUOI,.55,0,.6,.84,-.35); a.position.y=y(-.62,.6); b.position.y=y(.55,.6); K.va(b,[[-.12,.62,.17,'#e8b04a',.2],[.13,.42,.15,'#5aa08a',-.15]]); const sa=K.cuoiSun(a),sb=K.cuoiSun(b),d=K.daGia(1); d.position.set(.0,y(0,-2.2),-2.2); sc.add(d); const e=K.quaDat(5); e.position.set(6,5,-26); sc.add(e); return t=>{ s(t); P(a,t,{mood:'happy',mouth:'flat',level:0}); P(b,t,{mood:'happy',mouth:'flat',level:0}); datMay(c,0,[0,1.5,5.6],[0,1.35,0],{fov:36,tay:0,mo:0}); }; } },
 { dur:1, fov:34, net:0, bloom:.10, build(sc,c){ const s=nen(sc); const g=K.caMen(1.3); g.position.set(-.55,0,0); g.userData.mo(1); const v=K.cayVa(1); v.position.set(.05,.35,0); const b=K.banhTrang(.42); b.position.set(.62,.45,0); b.userData.can([[.8]]); const o=K.ongTre(); o.position.set(0,1.35,0); o.rotation.y=1.0; const L=['xeo','u','it','tet'].map((n,i)=>{ const q=K.banh(n); q.position.set(-.75+.5*i,-.45,0); q.rotation.set(.3,.3,0); sc.add(q); return q; }); sc.add(g,v,b,o); const R=K.rungDen(sc,4,i=>[-.9+.6*i,2.3,0,.7,0]); const w=vt(sc,.95,.2,1,-.3); w.position.y=1.0; K.moChay(w); return t=>{ s(t); R(t); w.userData.set(t,{mood:'sad'}); datMay(c,0,[0,1.2,5.0],[0,.85,0],{fov:38,tay:0,mo:0}); }; }, ve(x,o){ [1,.8,.6,.4,.2].forEach((k,i)=>K.bieuTuong(x,o,k,{X:80+130*i,Y:80})); } },
]};

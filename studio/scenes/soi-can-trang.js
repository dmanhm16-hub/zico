// thử hình tập 19: ba giây đầu
import * as THREE from 'three';
const PI=Math.PI;
import * as K from '../src/can-trang.js';
import { datMay } from '../src/may-quay.js';
import * as CN from '../src/cho-noi.js';
import { matNuoc } from '../src/nuoc-that.js';
import { teo, batu, ong, bi, vt } from './cai-nut.js';
import { P, V } from './con-do.js';
const mix=(a,b,k)=>a+(b-a)*k;
const nen=(sc)=>{ sc.background=new THREE.Color('#0b1550'); sc.fog=null; const s=K.troiDem(sc),k=new THREE.DirectionalLight('#fff0c8',2.9); k.position.set(-4,5,7); sc.add(k,new THREE.HemisphereLight('#bcd0ff','#6a4a8a',.9)); return s; };
const A=K.cu(.70);
const duong=u=>new THREE.Vector3(8.5*Math.cos(PI*u)*(1-.62*u),11.2*Math.pow(u,2.3),mix(15,-31,u));
export const film={ v3:1, v4:1, vignette:.12, shots:[
 { dur:1, fov:30, net:0, bloom:.10, build(sc,c){ const s=nen(sc),q=K.quang(3.2),m=K.trang(3.2); q.position.z=-2; m.rotation.y=.4; sc.add(q,m); return t=>{ s(t); datMay(c,0,[0,0,25.5],[0,0,0],{fov:30,tay:0,mo:0}); }; } },
 { dur:1, fov:30, net:0, bloom:.10, build(sc,c){ const s=nen(sc),q=K.quang(3.2),m=K.trang(3.2),v=K.vun(sc,110,{O:[1.9,1.6,2.2],huong:[.35,.1,1],v:11,to:.17,rong:.8}); q.position.z=-2; sc.add(q,m); m.userData.set(A,{toi:.35}); return t=>{ s(t); v(.55,0); datMay(c,0,[0,0,25.5],[0,0,0],{fov:30,tay:0,mo:0}); }; } },
 { dur:1, fov:30, net:0, bloom:.10, build(sc,c){ const s=nen(sc),q=K.quang(3.2),m=K.trang(3.2),e=K.haiMat(); q.position.z=-2; sc.add(q,m,e); m.userData.set(A,{toi:1}); e.position.set(1.72,1.42,1.42); e.scale.setScalar(1.05); e.rotation.set(-.12,.2,0); return t=>{ s(t); e.userData.set(t,{mo:1,look:[-.2,-.1]}); datMay(c,0,[1.2,1.0,14.5],[1.35,1.05,0],{fov:30,tay:0,mo:0}); }; } }, 
 { dur:1, fov:38, net:0, bam:1, bloom:.16, build(sc,c){ const s=nen(sc),q=K.quang(7.6,'255,190,90',.13),m=K.trang(9.5),v=K.vetTrang(sc,duong,{w0:5,w1:1.1}); m.position.set(-1.0,19.5,-40); q.position.set(-1,19.5,-44); m.userData.set(K.lat(.30,PI*1.30)); sc.add(q,m); const n=new THREE.Mesh(new THREE.PlaneGeometry(240,240),new THREE.MeshStandardMaterial({color:'#12307e',roughness:.25,metalness:.2})); n.rotation.x=-PI/2; n.position.y=-.06; sc.add(n);
   const d=CN.ghe({L:2.3,w:.84,mau:'#1f7f78',mui:0,beo:0}); sc.add(d); const N=[[ong,0,-1.45],[batu,.0,-.55],[teo,0,1.15],[bi,0,.35]].map(([f,x,z])=>{ const h=f(sc); h.userData.koBong=1; d.add(h); h.position.set(x,CN.SAN+.02,z); h.rotation.y=0; return h; });
   return t=>{ s(t); v(t); const u=.49,a=duong(u),b=duong(u+.02); d.position.copy(a).add(V(0,.1,0)); d.lookAt(b); d.updateMatrixWorld(true); N.forEach((h,i)=>P(h,t+i*.2,{mood:'joy',mouth:'open',level:.6,tayThan:[V(-.50,1.2,.5),V(.50,1.35,.4)]})); const p=new THREE.PointLight('#ffc860',18,14); if(!d.userData.den){ d.userData.den=1; p.position.set(2.5,3,2); d.add(p); } datMay(c,0,[-1.7,1.5,5.2],[1.6,10.6,-26],{fov:50,tay:0,mo:0}); }; } },
]};

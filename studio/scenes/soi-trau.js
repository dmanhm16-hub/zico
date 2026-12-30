import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { put, P } from './con-do.js';
import { TEO } from './di-tre.js';
import * as L from '../src/lang-que.js';
import * as DL from '../src/dan-lon.js';
import * as CT from '../src/con-trau.js';
L.vienSang();
const san=(sc)=>{ L.nang(sc,L.SANG,{bong:7}); const m=new THREE.Mesh(new THREE.PlaneGeometry(40,40),new THREE.MeshStandardMaterial({color:'#8fb050',roughness:1})); m.rotation.x=-Math.PI/2; m.receiveShadow=true; sc.add(m); };
const N=(cam,l,f,s,o={},teo=0,ry=0)=>({dur:1,fov:f,net:1,bloom:.1,build(sc,c){ san(sc); const b=CT.trau(o); b.rotation.y=ry; sc.add(b); if(teo){ const h=put(sc,TEO,1.6,0,2.2,.86,-.3); P(h,.1,{mood:'happy'}); } return t=>{ b.userData.set(t+(s.t||0),s); c.position.set(...cam); c.lookAt(...l); c.fov=f; c.updateProjectionMatrix(); c.userData.net=c.position.distanceTo(new THREE.Vector3(...l)); c.userData.mo=.2; }; }});
export const film={ v3:1,v4:1,vignette:.1,shots:[
 {dur:1,fov:30,net:1,bloom:.1,build(sc,c){ san(sc); const d=DL.dan(); d.position.set(-.9,.6,0); sc.add(d); d.userData.set(.3,{rung:.05}); const b=DL.bang(); b.position.set(.2,.5,-.3); sc.add(b); const g1=DL.ga(),g2=DL.ga(); g1.position.set(-.5,0,1.0); g2.position.set(.35,0,1.0); g1.userData.set(.2,{}); g2.userData.set(.2,{trui:1,che:1}); sc.add(g1,g2); const n=DL.buNhin(); n.position.set(1.3,0,-1.2); sc.add(n); const bi=DL.banhIt(1.4); bi.position.set(1.0,0,1.2); sc.add(bi); const tn=DL.tayNai(); tn.position.set(1.0,.5,.4); sc.add(tn); const k=DL.khe(1.5); k.position.set(-1.2,.35,1.0); sc.add(k); return t=>{ c.position.set(0,1.2,6.2); c.lookAt(0,.95,0); c.userData.net=5.6; c.userData.mo=.1; }; }},
 {dur:1,fov:30,net:1,bloom:.1,build(sc,c){ san(sc); const d=DL.ngoacTay(); d.position.set(0,1.6,0); sc.add(d); return t=>{ c.position.set(0,1.6,5.0); c.lookAt(0,1.5,0); c.userData.net=5; c.userData.mo=.1; }; }},
 {dur:1,fov:36,net:1,bloom:.1,build(sc,c){ san(sc); const d=DL.caiCay(); d.position.set(0,0,-1); d.rotation.y=.9; sc.add(d); const a=DL.ach(); a.position.set(0,1.9,0); sc.add(a); return t=>{ c.position.set(0,1.6,6.0); c.lookAt(0,1.0,0); c.userData.net=6; c.userData.mo=.1; }; }},
 {dur:1,fov:36,net:0,bloom:.12,build(sc,c){ L.nang(sc,{...L.SANG,top:'#071a55',mid:'#17408f',low:'#3f66ad',fog:'#4a72b0',fogD:.03,key:'#bcd0ff',keyI:1.6,hemi:'#7f9fe0',hemiI:1},{bong:7}); const b=CT.trau(); b.position.z=-2; sc.add(b); const f=DL.suong(sc,150,[-5,5,0,3.4,-6,4]),v=DL.vongSuong(sc); return t=>{ b.userData.set(t,{mo:.05,hat:1,dau:[0,-.2,0],sang:1}); f(t,{den:[[1.6,1.2,1,1]]}); v(t,[[[0,1.7,1.2],[0,0,1],.35,.9,0,0],[[0,1.8,2.2],[0,0,1],.6,.8,0,0],[[-.2,2.0,3.2],[0,0,1],.9,.75,1,0]]); c.position.set(0,1.7,7.0); c.lookAt(0,2.0,0); }; }},
 {dur:1,fov:40,net:0,bloom:.12,build(sc,c){ L.nang(sc,{...L.SANG,top:'#071a55',mid:'#17408f',low:'#3f66ad',fog:'#4a72b0',fogD:.01,key:'#bcd0ff',keyI:1.6,hemi:'#7f9fe0',hemiI:1},{bong:7}); const f=DL.bienSuong(sc,90,90); return t=>{ f.userData.set(t,{den:[[0,0,0,1],[3,0,-4,1],[-4,0,2,1],[2,0,6,1]]}); c.position.set(0,26,14); c.lookAt(0,0,0); }; }},
 N([0,2.1,9.5],[0,2.0,0],32,{mo:.6,nhai:1,t:.2},{},1),
 N([7.5,2.6,6],[0,1.7,0],34,{mo:.5}),
 N([0,2.2,6.2],[0,2.2,2],28,{mo:.95}),
 N([0,2.1,6.2],[0,2.2,2],28,{mo:.72,cuoi:1}),
 N([1.4,2.1,6.0],[0,2.2,2],28,{mo:.05,hat:1,dau:[0,-.25,0]}),
 N([0,2.1,6.2],[0,2.2,2],28,{mo:.52,nhan:1}),
 N([-5,2.6,-6.5],[0,1.6,0],34,{mo:.5,duoi:x=>1.0*Math.sin(x*7),lac:1,go:[0,1,0,0],tai:[1,-.6]}),
 N([6.5,1.8,3.5],[0,1.6,.3],36,{mo:.5,di:1,t:.35}),
 N([3.2,2.2,7.6],[0,1.9,.3],34,{mo:.5,ngoi:1}),
 N([0,2.2,5.6],[0,2.2,2],28,{mo:.8,do_:1},{mi:1}),
]};

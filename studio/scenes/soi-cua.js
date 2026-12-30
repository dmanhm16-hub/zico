import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { put, P, SAU } from './con-do.js';
import { TEO } from './di-tre.js';
import { BATU } from './chen-com.js';
import * as L from '../src/lang-que.js';
import * as U from '../src/cua-xua.js';
L.vienSang();
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const SG={...L.SANG,top:'#1a69cf',mid:'#62b4f0',low:'#d6ecf0',fog:'#c3e2ee',fogD:.0065,key:'#ffe3ac',keyI:4.5,hemi:'#b9d6ff',ground:'#8c8650',hemiI:1.42,nang:[-6,6.6,4.6]};
const XU={...L.CHIEU,top:'#e8a24a',mid:'#ffc66e',low:'#fff0c0',fog:'#ffe0a0',fogD:.012,key:'#ffd07a',keyI:4.6,hemi:'#ffe9c0',ground:'#a07a3a',hemiI:1.6,nang:[4,5,-6]};
const DAO={hair:'dao',tai:1,shirt:'#8a4a34',pants:'#3f3a36',skin:'#d9945f',shoe:'#d9945f'};
const dong=(sc,m,o={})=>{ L.lang(sc,{m,duong:0,hoa:0,co_:.15,phan:20,cay:[[-6,-16,5.4,.8],[7,-18,5.8,-.9]],nha:[[-7,-19,1.3,.5]],bui:[],...o}); return U.lua(sc,{loc:(x,z)=>Math.abs(x)>1.3||z<-.6||z>3.4,...o.lua}); };
const may=(c,p,l,f)=>{ c.position.set(...p); c.lookAt(...l); c.fov=f; c.updateProjectionMatrix(); c.userData.net=V(...p).distanceTo(V(...l)); c.userData.mo=.15; };
export const film={ v3:1,v4:1,vignette:.1,shots:[
 {dur:1,fov:36,net:1,bloom:.1,build(sc,c){ dong(sc,SG); const d=U.cua(sc,null); const b=U.buiRoi(sc); return t=>{ d.go(t,[.1,.35]); b(t,[.1,.35]); may(c,[2.2,1.1,6.2],[0,1.35,0],36); }; }},
 {dur:1,fov:36,net:1,bloom:.12,build(sc,c){ dong(sc,SG); const B=new THREE.Scene(); dong(B,XU,{lua:{mau:['#e0b23a','#f0c850','#c99a2e','#ffe08a'],bong:'#ffd86a',nb:1600}}); const h=put(B,DAO,.05,0,-1.4,.72,.1); const e=put(sc,TEO,.9,0,1.3,.86,-2.4); const d=U.cua(sc,B); d.mo(1); return t=>{ P(h,t,{mood:'happy'}); P(e,t,{mood:'shock'}); may(c,[-1.0,1.5,6.4],[0,1.25,0],36); }; }},
 {dur:1,fov:30,net:1,bloom:.1,build(sc,c){ L.nang(sc,SG,{bong:4}); const g=U.matGo(); sc.add(g); return t=>{ g.userData.set(t<.35?0:t<.65?.55:1,[t>.8?.5:0,.1]); may(c,[.3,.1,3.0],[0,0,0],34); }; }},
 {dur:1,fov:40,net:1,bloom:.12,build(sc,c){ const b=U.bep(sc); const m=U.noiDat(); m.position.set(-.3,.45,.15); sc.add(m); const k=U.caKho(); k.position.set(.25,.45,.3); sc.add(k); const h=put(sc,DAO,-1.6,0,.9,.72,.8); const hh=U.hoi(sc); return t=>{ b.st(t+3); hh(t+3,[-.3,.72,.15]); P(h,t,{mood:'calm'}); may(c,[-1.2,1.7,5.0],[.2,1.1,-.4],44); }; }},
 {dur:1,fov:30,net:0,bloom:.05,build(sc,c){ L.nang(sc,SG,{bong:4}); const H=[0,.8,1.57,3.14].map((r,i)=>put(sc,DAO,(i-1.5)*1.0,0,0,.86,r)); const o=put(sc,{...SAU,tai:1},2.6,0,0,.95,.3); return t=>{ P(o,t,{mood:'calm'}); H.forEach(h=>P(h,t,{mood:'happy',mouth:'smile'})); may(c,[0,1.4,9],[0,1.15,0],30); }; }},
]};

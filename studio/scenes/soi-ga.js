// Soi đạo cụ tập 25
import * as THREE from 'three';
import { sang4 } from '../src/ve4.js'; sang4();
import * as L from '../src/lang-que.js';
import * as M from '../src/may-quay.js';
import * as G5 from '../src/ga-troi.js';
const cam=(c,t,p,l,f)=>M.datMay(c,t,p,l,{fov:f,tay:0,mo:.05});
export const film={v3:1,v4:1,shots:[
{dur:1,net:1,build(sc,c){ L.nang(sc,L.SANG,{bong:7}); const a=G5.ga('dt'),b=G5.ga('tp'),d=G5.ga('dt'),e=G5.ga('tp'); a.position.x=-1.1; b.position.x=-.25; d.position.x=.45; e.position.x=1.25; a.rotation.y=.35; b.rotation.y=.3; d.rotation.y=1.2; e.rotation.y=1.2; sc.add(a,b,d,e); return t=>{ a.userData.set(.3,{}); b.userData.set(.3,{}); d.userData.set(.3,{}); e.userData.set(.3,{}); cam(c,t,[0,1.0,4.6],[0,.68,0],34); }; }},
{dur:1,net:1,build(sc,c){ L.nang(sc,L.SANG,{bong:7}); const a=G5.ga('dt'),b=G5.ga('tp'),d=G5.ga('dt'),e=G5.ga('tp'); a.position.x=-1.15; b.position.x=-.25; d.position.x=.5; e.position.x=1.3; a.rotation.y=.9; b.rotation.y=.9; d.rotation.y=.2; e.rotation.y=.2; sc.add(a,b,d,e); return t=>{ a.userData.set(.3,{ngua:1,ha:1,phong:.6,nham:1,xoe:3}); b.userData.set(.3,{ngua:1,ha:1,phong:.5,nham:1,vo:1}); d.userData.set(.3,{che:1,mi:.4}); e.userData.set(.3,{cui:.5,run:1,cao:1}); cam(c,t,[0,1.0,5.0],[0,.78,0],34); }; }},
{dur:1,net:1,build(sc,c){ L.nang(sc,L.SANG,{bong:7}); const L_=['cuoi','met','ngu','so','le','im'].map((m,i)=>{ const s=G5.matTroi(.62); s.position.set((i%3-1)*1.9,2.75-Math.floor(i/3)*1.9,0); sc.add(s); return [s,m]; }); return t=>{ L_.forEach(([s,m],i)=>s.userData.set(.4+i,{mat:m,tham:m==='met'?1:0,moHoi:m==='met'?1:0,non:m==='ngu'||m==='so',tho:m==='ngu'?1:0,tay:m==='met'?[new THREE.Vector3(-1.2,-.3,.6),new THREE.Vector3(1.2,.2,.6)]:null})); cam(c,t,[0,1.8,6.6],[0,1.8,0],40); }; }},
{dur:1,net:1,build(sc,c){ L.nang(sc,L.SANG,{bong:7}); const a=G5.gaBong(1),b=G5.gaBong(0),e=G5.gaBong(0); a.position.x=-.35; e.position.x=.35; e.rotation.y=.9; sc.add(a,b,e); return t=>{ a.userData.set(.3,{}); b.userData.set(.3,{ha:.8}); e.userData.set(.3,{vo:1}); cam(c,t,[0,.35,1.5],[0,.17,0],34); }; }},
{dur:1,net:0,build(sc,c){ sc.background=new THREE.Color('#000'); const a=G5.matTo(),b=G5.matTo({vit:1}); a.position.x=-1.02; b.position.x=1.02; sc.add(a,b); return t=>{ a.userData.set(1,{mo:1,lua:1}); b.userData.set(1,{mo:.8,lua:1}); cam(c,t,[0,0,6],[0,0,0],34); }; }},
]};

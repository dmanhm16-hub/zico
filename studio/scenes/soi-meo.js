// Soi đạo cụ tập 26
import * as THREE from 'three';
import { sang4 } from '../src/ve4.js'; sang4();
import * as L from '../src/lang-que.js';
import * as M from '../src/may-quay.js';
import * as E from '../src/meo-duoi.js';
const V=(...a)=>new THREE.Vector3(...a), cam=(c,t,p,l,f)=>M.datMay(c,t,p,l,{fov:f,tay:0,mo:.05});
const D=(sc,m,n=40)=>{ const d=E.duoi(.046,n); sc.add(d); return (t,L_)=>{ const [a,h]=m.userData.gocTG(); d.userData.dat([a.clone().addScaledVector(h,-.05),a.clone().addScaledVector(h,.12),...L_(a,h)]); }; };
export const film={v3:1,v4:1,shots:[
{dur:1,net:1,build(sc,c){ L.nang(sc,L.SANG,{bong:7}); const a=E.meo(); sc.add(a); a.rotation.y=.35; const d=D(sc,a); return t=>{ a.userData.set(.6,{}); d(t,()=>[V(.35,.06,-.25),V(.55,.07,.02),V(.50,.10,.25)]); cam(c,t,[0,.75,2.6],[.08,.44,0],30); }; }},
{dur:1,net:1,build(sc,c){ L.nang(sc,L.SANG,{bong:7}); const a=E.meo(),b=E.meo(); a.position.x=-.6; a.rotation.y=1.45; b.position.x=.55; b.rotation.y=.9; sc.add(a,b); const d=D(sc,a),e=D(sc,b); return t=>{ a.userData.set(.6,{tu:'dung'}); b.userData.set(.62,{chay:2.4,to:1,ha:.5}); d(t,(p)=>[V(p.x-.12,.62,p.z),V(p.x-.05,.85,p.z)]); e(t,p=>[V(p.x-.25,.45,p.z-.2),V(p.x-.45,.55,p.z-.35)]); cam(c,t,[0,.75,3.4],[0,.40,0],32); }; }},
{dur:1,net:1,build(sc,c){ L.nang(sc,L.SANG,{bong:7}); const O=[{venh:1,ha:.8,nham:1},{to:1,ha:.0,look:[.6,.4]},{to:.0,mi:.45},{tai:1,buon:1,mi:.35,look:[0,-.8]},{nham:2,nghieng:.2},{liem:1,nham:2}]; const A=O.map((s,i)=>{ const a=E.meo(); a.position.set((i%3-1)*.85,i<3?.95:0,0); sc.add(a); return a; }); return t=>{ A.forEach((a,i)=>a.userData.set(.6,O[i])); cam(c,t,[0,.95,4.6],[0,.95,0],32); }; }},
{dur:1,net:1,build(sc,c){ L.nang(sc,L.SANG,{bong:7}); const d=E.duoi(.5,90,{m:36,lop:26,day:17}); sc.add(d); return t=>{ d.userData.dat([V(-2.6,-.5,-2),V(-1.2,.3,-1),V(0,1.2,0),V(.1,2.0,.5),V(-.3,2.7,.9)]); cam(c,t,[0,1.6,4.6],[-.2,1.7,0],34); }; }},
{dur:1,net:1,build(sc,c){ L.nang(sc,L.SANG,{bong:7}); const a=E.chuot(),b=E.chuot({mau:'#b08a6a'}),e=E.chuot({mau:'#7a86a0'}); a.position.x=-.42; e.position.x=.42; b.rotation.y=.9; e.rotation.y=-.5; sc.add(a,b,e); return t=>{ a.userData.set(.3,{}); b.userData.set(.3,{di:2}); e.userData.set(.3,{to:.6,ha:1,cup:1}); cam(c,t,[0,.5,2.0],[0,.25,0],32); }; }},
{dur:1,net:1,build(sc,c){ L.nang(sc,L.SANG,{bong:12}); const P=[]; for(let i=0;i<40;i++)P.push(V(Math.sin(i*.7)*3,.3+.25*Math.sin(i*1.3),-i*.6+3)); const w=E.duongDai(P),d=E.duoi(.15,360,{m:12,lop:9}); sc.add(d); d.userData.dung(w.khuc(0,w.L,360),w.L); const a=E.meo(); a.position.set(0,0,3.4); a.scale.setScalar(.8); sc.add(a); return t=>{ a.userData.set(.6,{}); cam(c,t,[0,3.2,8],[0,.4,0],40); }; }},
]};

import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { put, P } from './con-do.js';
import * as L from '../src/lang-que.js';
import * as U from '../src/cua-xua.js';
import * as J from '../src/do-xua.js';
import * as C from '../src/cho.js';
import * as G from '../src/gieng.js';
L.vienSang();
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const SG={...L.SANG,top:'#1a69cf',mid:'#62b4f0',low:'#d6ecf0',fog:'#c3e2ee',fogD:.0065,key:'#ffe3ac',keyI:4.5,hemi:'#b9d6ff',ground:'#8c8650',hemiI:1.42,nang:[-6,6.6,4.6]};
const san=sc=>{ L.nang(sc,SG,{bong:5}); const m=new THREE.Mesh(new THREE.PlaneGeometry(40,40),new THREE.MeshStandardMaterial({color:'#b98a5a',roughness:1})); m.rotation.x=-Math.PI/2; m.receiveShadow=true; sc.add(m); };
const may=(c,p,l,f)=>{ c.position.set(...p); c.lookAt(...l); c.fov=f; c.updateProjectionMatrix(); c.userData.net=V(...p).distanceTo(V(...l)); c.userData.mo=.12; };
const d=(sc,o,x,y,z,ry=0,s=1)=>{ o.position.set(x,y,z); o.rotation.y=ry; o.scale.multiplyScalar(s); sc.add(o); return o; };
export const film={ v3:1,v4:1,vignette:.1,shots:[
 {dur:1,fov:30,net:0,bloom:.08,build(sc,c){ san(sc); d(sc,J.buoi(),-.8,.17,0); d(sc,J.banh(),-.3,.19,0,.4); d(sc,J.moCau(),.4,0,0,.3); d(sc,J.denPin(),1.0,.16,0); const v=d(sc,J.voTrung(),-.9,.2,.6); d(sc,G.depTrai(1),-.45,.04,.6); const b=d(sc,J.binh(),.0,0,.6); b.userData.mo(1); d(sc,J.kenLa(),.35,.1,.5,.8); const c1=d(sc,J.comChay(),.85,.02,.6); c1.userData.tach(1); d(sc,J.no(),1.25,.3,.3); d(sc,J.rom(),.6,.02,.95,0,1.6); return t=>may(c,[0,1.5,3.4],[.1,.15,.35],32); }},
 {dur:1,fov:30,net:0,bloom:.08,build(sc,c){ san(sc); const h=d(sc,J.heo(),-1.0,0,0,.7); const o=d(sc,J.ongDia(),1.0,0,-.6,-.3); o.userData.ve(1); const k=d(sc,J.cho(),-.9,0,1.3,.6); d(sc,J.luBe(),.9,0,1.5); return t=>{ h.userData.set(t,{run:2}); k.userData.set(t,1); may(c,[0,1.9,5.8],[0,.6,.4],36); }; }},
 {dur:1,fov:30,net:0,bloom:.08,build(sc,c){ L.nang(sc,SG,{bong:6}); J.muong(sc); const g=new THREE.Group(),k=U.khung(),l=U.canh(); g.add(k,l); g.rotation.x=-Math.PI/2; g.position.set(0,.12,.55); sc.add(g); const v=J.vanMuc(); v.position.set(0,.06,1.05); sc.add(v); v.userData.nut(1); const w=J.vanMuc(); w.position.set(1.8,.06,1.05); w.userData.gay(1); sc.add(w); return t=>may(c,[1.4,2.2,5.2],[.2,0,.2],40); }},
 {dur:1,fov:30,net:0,bloom:.08,build(sc,c){ san(sc); const a=J.tayUt('#dc9c6e','#8a5f3c',{gia:1}),b=J.tayUt('#d9945f','#8a4a34',{r:.075}); a.position.set(-.25,.8,0); b.position.set(.25,.745,.0); b.rotation.y=Math.PI; sc.add(a,b); return t=>may(c,[0,.8,1.6],[0,.75,0],34); }},
]};

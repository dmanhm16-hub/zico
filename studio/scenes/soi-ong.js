import * as THREE from 'three';
import { sang4 } from '../src/ve4.js'; sang4();
import * as O from '../src/ong-mat.js';
import { put } from './con-do.js'; import { TEO } from './di-tre.js';
import { datMay } from '../src/may-quay.js';
const nen=(sc,m='#8cc6ea')=>{ sc.background=new THREE.Color(m); const k=new THREE.DirectionalLight('#ffe8c0',3.6); k.position.set(-3,5,5); sc.add(k,new THREE.HemisphereLight('#cfe4ff','#a08a60',1.6)); };
const sh=(build)=>({dur:1,net:0,bloom:.1,khe:0,build});
export const film={v3:1,v4:1,shots:[
 sh((sc,c)=>{ nen(sc); const S=[[{},0,.0],[{bay:1},.9,.2],[{uot:1,xu:.55},-2.2,0],[{lac:1},Math.PI,0],[{vui:1,vay:1},.3,0],[{xu:1.5},1.5,0]].map(([s,r],i)=>{ const b=O.ong({}); b.position.set(i%2*1.5-.75,1.6-Math.floor(i/2)*1.45,0); b.rotation.y=r; sc.add(b); return [b,s]; }); return t=>{ S.forEach(([b,s])=>b.userData.set(t+.2,s)); datMay(c,t,[0,.6,9],[0,.1,0],{fov:32,tay:0,mo:0}); }; }),
 sh((sc,c)=>{ nen(sc,'#5a9fe0'); const n=9000,b=O.bay(sc,n),h=O.taySao(n); return t=>{ b.userData.dat(t,(i,o)=>{ h(i,t,o); o.s=.115; }); datMay(c,t,[-1.3,-.9,6.6],[.2,.3,0],{fov:36,tay:0,mo:0}); }; }),
 sh((sc,c)=>{ nen(sc); const PO=[{pose:'idle'},{pose:'wave'},{pose:'hip'},{tayThan:[new THREE.Vector3(-.40,.84,.16),new THREE.Vector3(.86,.92,.16)]},{tayThan:[new THREE.Vector3(-.34,.88,.30),new THREE.Vector3(.62,1.18,.50)]},{tayThan:[new THREE.Vector3(-.62,1.62,.20),new THREE.Vector3(.34,1.04,.60)]}],L=PO.map((p,i)=>{ const h=O.tayRong(put(sc,TEO,(i%3-1)*1.75,i<3?0:0,0,.86,[0,.5,-.6,0,0,-.7][i])); h.position.y=i<3?1.15:-1.35; Object.assign(h.userData.ong[1],{to:i===2?0:.06,sang:i===2?0:1.7,u:.64}); return h; }); return t=>{ L.forEach((h,i)=>h.userData.pose(t,{...PO[i],mood:'happy',mouth:'smile'})); datMay(c,t,[0,1.2,9.4],[0,1.1,0],{fov:34,tay:0,mo:0}); }; }),
 sh((sc,c)=>{ nen(sc,'#ffe6b0'); const g=O.longTay(),b=O.ong({}); b.position.set(0,-.72,.4); b.scale.setScalar(1.1); b.rotation.y=.4; sc.add(g,b); return t=>{ b.userData.set(t,{}); datMay(c,t,[0,.1,-3.4],[0,-.2,2],{fov:52,tay:0,mo:0}); }; }),
 sh((sc,c)=>{ nen(sc); const k=O.kieu(),q=O.ong({chua:1}); q.position.set(0,.50,.1); k.add(q); sc.add(k); [O.gio(),O.noiNho(),O.chieuCuon(),O.vali(),O.denLong(),O.quat()].forEach((p,i)=>{ p.position.set((i%3-1)*.9,-1.0-Math.floor(i/3)*.8,.4); sc.add(p); }); return t=>{ q.userData.set(t,{}); datMay(c,t,[1.6,.9,6.4],[0,-.1,0],{fov:36,tay:0,mo:0}); }; }),
]};

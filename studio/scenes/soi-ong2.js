import * as THREE from 'three';
import { sang4 } from '../src/ve4.js'; sang4();
import * as O from '../src/ong-mat.js'; import * as N from '../src/ong-xom.js'; import * as C from '../src/cho.js';
import { put } from './con-do.js'; import { TEO } from './di-tre.js'; import { datMay } from '../src/may-quay.js';
const nen=(sc,m='#8cc6ea')=>{ sc.background=new THREE.Color(m); const k=new THREE.DirectionalLight('#ffe8c0',3.6); k.position.set(-3,5,5); sc.add(k,new THREE.HemisphereLight('#cfe4ff','#a08a60',1.6)); };
const sh=(build)=>({dur:1,net:0,bloom:.1,khe:0,build});
export const film={v3:1,v4:1,shots:[
 sh((sc,c)=>{ nen(sc); const g=N.nhaOng(),a=N.cuaAo(); a.position.set(0,N.CUA,g.userData.Z-.03); g.userData.sang(1); g.add(a); g.rotation.y=-.35; sc.add(g); return t=>{ a.userData.set(t,{sang:.4}); datMay(c,t,[0,1.6,5.6],[0,1.15,0],{fov:34,tay:0,mo:0}); }; }),
 sh((sc,c)=>{ nen(sc,'#5a2c0c'); const g=N.toSap(); g.userData.moc(1,1); sc.add(g); return t=>{ datMay(c,t,[-1.2,-.6,3.4],[.2,.1,0],{fov:46,tay:0,mo:0}); }; }),
 sh((sc,c)=>{ nen(sc); const a=N.nhaMo(sc,-1.6,-2,0.2),v=N.vitSoc(C.vit({}),{sung:4}); a.mo(.8); v.position.set(1.0,0,1); v.scale.setScalar(1.5); v.rotation.y=-.3; sc.add(v); const m=N.giotMat(.3); m.position.set(1.7,2.2,0); sc.add(m); const h=O.tayRong(put(sc,TEO,-.2,0,1.2,.8,.2),{cut:1}),h2=O.tayRong(put(sc,TEO,2.1,0,0.2,.8,-.2),{mau2:[null,'#2f9a72']}); return t=>{ v.userData.set(t,{}); h.userData.pose(t,{pose:'wave'}); h2.userData.pose(t,{pose:'wave'}); datMay(c,t,[0,1.5,7.6],[0,1.2,0],{fov:40,tay:0,mo:0}); }; }),
 sh((sc,c)=>{ nen(sc); const n=5200,b=O.bay(sc,n,{ky:1,bong:1,sang:.1}),f=N.chumOng(n),A=new THREE.Vector3(-.55,1.5,0),B=new THREE.Vector3(.55,1.5,0); return t=>{ b.userData.dat(t,(i,o)=>{ f(i,t,o,A,B); o.s=.125; }); datMay(c,t,[0,1.0,4.6],[0,.85,0],{fov:34,tay:0,mo:0}); }; }),
]};

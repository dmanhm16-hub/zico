import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { put, P, SAU, MAN } from './con-do.js';
import { TEO, NA } from './di-tre.js';
import { BATU, BI, khanRan } from './chen-com.js';
import * as L from '../src/lang-que.js';
const san=(sc)=>{ L.nang(sc,L.SANG,{bong:4}); const m=new THREE.Mesh(new THREE.PlaneGeometry(40,40),new THREE.MeshStandardMaterial({color:'#c79a5e',roughness:1})); m.rotation.x=-Math.PI/2; m.receiveShadow=true; sc.add(m); };
const ONG={...SAU,hat:null,skin:'#e6ac80',shirt:'#8a5f3c'};
export const film={ v3:1, v4:1, vignette:.1, shots:[
 { dur:1, fov:24, net:1, bloom:.12, build(sc,c){ san(sc); const h=put(sc,TEO,0,0,0,.86,.25); P(h,.1,{mood:'happy',mouth:'smile'}); return ()=>{ c.position.set(0,1.55,3.1); c.lookAt(0,1.38,0); c.userData.net=3; c.userData.mo=.3; }; } },
 { dur:1, fov:24, net:1, bloom:.12, build(sc,c){ san(sc); const h=put(sc,TEO,-.75,0,0,.86,-.2),o=khanRan(put(sc,ONG,.7,0,-.1,.97,-.3)); P(h,.1,{pose:'wave',mood:'joy',level:.8}); P(o,.1,{pose:'think',mood:'calm',mouth:'flat'}); return ()=>{ c.position.set(0,1.3,6.6); c.lookAt(0,1.05,0); c.userData.net=6.6; c.userData.mo=.3; }; } },
 { dur:1, fov:24, net:1, bloom:.12, build(sc,c){ san(sc); [[BATU,-1.2,.95],[MAN,-.35,.8],[NA,.45,.8],[BI,1.2,.68]].forEach(([o,x,s],i)=>{ const h=put(sc,o,x,0,0,s,.1); P(h,.1,{mood:i%2?'happy':'calm',mouth:'smile',seed:i}); }); return ()=>{ c.position.set(0,1.3,8.2); c.lookAt(0,1.0,0); c.userData.net=8; c.userData.mo=.3; }; } },
 { dur:1, fov:24, net:1, bloom:.12, build(sc,c){ san(sc); const h=put(sc,TEO,-.6,0,0,.86,1.2),k=put(sc,TEO,.7,0,0,.86,2.7); P(h,.1,{mood:'shock',mouth:'open',level:.9,run:2.5}); P(k,.1,{pose:'panic'}); return ()=>{ c.position.set(0,1.3,5.2); c.lookAt(0,1.15,0); c.userData.net=5; c.userData.mo=.3; }; } } ]};

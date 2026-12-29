import * as THREE from 'three';
import { sang4 } from '../src/ve4.js'; sang4();
import * as L from '../src/lang-que.js'; import * as B from '../src/may-con.js'; import * as X from '../src/de-mai.js';
const san=sc=>L.lang(sc,{m:{...L.SANG,nang:[-5,8,4]},duong:3,hoa:40});
export const film={ v3:1, v4:1, vignette:.1, shots:[
 { dur:1, net:0, build(sc,c){ san(sc); const M=['vui','cuoi','khoc','buon','gian','so','ngu','hit','ngo','dong'],A=M.map((m,i)=>{ const b=B.bong(sc,{s:.62}); b.position.set((i%2-.5)*1.5,4.35-Math.floor(i/2)*.98,0); return b; }); return t=>{ A.forEach((b,i)=>b.userData.set(t+1,{mood:M[i],mo:.6,voi:M[i]==='khoc'?1:0})); c.fov=40; c.position.set(0,2.4,8.6); c.lookAt(0,2.4,0); c.updateProjectionMatrix(); }; } },
 { dur:1, net:0, build(sc,c){ san(sc); const v=B.cauVong(sc,{z:-20,R:11,w:2.4}),n=B.datNut(5,3.4); n.position.z=1.2; sc.add(n); const P=B.dayPhoi(sc,-1.9,1.9,-1.6,2.3); const it=[B.am(),B.kieng(),B.chao(),B.hanh(),B.khoanh_(),B.thot(),B.dao(),B.ma(1.4),B.ma(1.4),B.no_()]; it.forEach((q,i)=>{ q.position.set((i%5-2)*.72,.02,i<5?.5:1.7); sc.add(q); }); it[4].rotation.x=1.1; it[7].userData.set(1); it[8].userData.set(0); const mu=B.cotMua(sc),se=B.tiaSet(sc),b=B.bong(sc,{s:.55,me:1}); b.position.set(-1,3.4,-.6); return t=>{ b.userData.set(t+.4,{mood:'gian'}); it[1].userData.set(t); mu(t+3,{x:-1,z:-.6,y0:3.1}); se(new THREE.Vector3(1.2,3.6,-.8),new THREE.Vector3(1.0,1.0,-.8),1); v(1); c.fov=42; c.position.set(0,2.6,7.6); c.lookAt(0,1.75,0); c.updateProjectionMatrix(); }; } },
]};

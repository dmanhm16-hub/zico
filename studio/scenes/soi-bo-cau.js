import * as THREE from 'three';
import * as BC from '../src/bo-cau.js';
import * as L from '../src/lang-que.js';
import * as N2 from '../src/ong-xom.js';
import { cl, ez } from '../src/cho.js';
const nen=(sc,s=1)=>{ sc.background=new THREE.Color('#9fc4dc'); sc.add(new THREE.HemisphereLight('#eef4ff','#b89a7a',1.7)); const d=new THREE.DirectionalLight('#fff0d4',3); d.position.set(-3*s,5*s,4*s); d.castShadow=true; d.shadow.mapSize.set(2048,2048); Object.assign(d.shadow.camera,{left:-3*s,right:3*s,top:3*s,bottom:-3*s,far:30*s}); d.shadow.normalBias=.02; sc.add(d); const m=new THREE.Mesh(new THREE.PlaneGeometry(40,40).rotateX(-1.5708),new THREE.MeshStandardMaterial({color:'#d9b27a',roughness:1})); m.receiveShadow=true; sc.add(m); return m; };
const may=(c,p,l,f)=>{ c.position.set(...p); c.fov=f; c.updateProjectionMatrix(); c.lookAt(...l); };
const K=[{mat:'thuong'},{mat:'ngu'},{mat:'vui',mo:.4},{mat:'gian',nhin:[.6,.2]},{mat:'ngac',mo:.8},{mat:'met'},{vo:1,mat:'gian'},{mo:1,ngua:.8,mat:'ngac'},{bay:1,vo:1}];
export const film={ shots:[
 {dur:4,build(sc,c){ nen(sc); const g=[...Array(9)].map((_,i)=>{ const q=BC.cuc(); q.position.set((i%3-1)*1.25,2.6-Math.floor(i/3)*1.3,0); sc.add(q); q.rotation.y=[0,-.7,.7,0,1.57,-2.4,0,.5,.7][i]; return q; }); return t=>{ g.forEach((q,i)=>q.userData.set(t,K[i])); may(c,[0,1.9,7.2],[0,1.9,0],36); }; }},
 {dur:4,build(sc,c){ nen(sc); const q=BC.cuc(); sc.add(q); return t=>{ q.userData.set(t,{}); q.rotation.y=-.35; may(c,[0,.75,2.6],[0,.55,0],30); }; }},
 {dur:4,build(sc,c){ nen(sc); const B=BC.bapBenh(); sc.add(B); B.position.z=-1.5; B.userData.nghieng(-B.userData.toi); const a=BC.binhTra(),b=BC.binhTra({keo:1}),d=BC.binhTra(); a.position.set(-1.3,0,1.9); b.position.set(-.55,0,2.0); d.position.set(.2,0,1.9); sc.add(a,b,d); const l=BC.laThu(); l.position.set(1.1,.3,1.6); l.rotation.x=-.4; l.userData.sang([1,.5,0,0]); sc.add(l); const u=BC.cuonThu(); u.position.set(.9,.04,2.3); sc.add(u); const n=BC.nut(sc,1.4,.2,.8),v=BC.voLong(sc,40); [a,b,d].forEach(q=>q.scale.setScalar(1.6)); return t=>{ d.userData.bung(t*.4); n(t,-1); v(t,0,[1.4,1.2,.2]); may(c,[0,2.2,5.6],[0,.6,0],44); }; }},
 {dur:4,build(sc,c){ const m=nen(sc,4); m.material.color.set('#4f9ab0'); m.position.y=-1.2; const D=BC.diaXom(N2); sc.add(D); D.rotation.z=-.22; return t=>{ may(c,[0,11,26],[0,0,0],44); }; }},
]};

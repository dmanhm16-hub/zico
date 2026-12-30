// Soi đạo cụ tập 27: con Đốm và con chữ khối.
import * as THREE from 'three'; import { sang4 } from '../src/ve4.js'; sang4();
import * as DM from '../src/dom-dom.js';
const nen=(sc,c)=>{ sc.background=new THREE.Color('#0d1c4a'); sc.add(new THREE.HemisphereLight('#a9bcf6','#4a4468',1.5)); const k=new THREE.DirectionalLight('#e4e8ff',2.0); k.position.set(-3,5,5); sc.add(k); const f=new THREE.Mesh(new THREE.CircleGeometry(5,60).rotateX(-Math.PI/2),new THREE.MeshStandardMaterial({color:'#5a6aa0'})); f.position.y=-.65; sc.add(f); };
const nhin=(c,p,l,f)=>{ c.position.set(...p); c.fov=f; c.updateProjectionMatrix(); c.lookAt(...l); };
const S=[[{mat:'thuong'},[0,.2,3.2],{}],[{mat:'them',mo:.8,nhin:[.3,.3]},[1.8,.4,2.7],{}],[{mat:'ngu',bay:0,sang:.6,phinh:1.35},[-2.9,.7,1.4],{}],[{mat:'so',sang:.12},[0,.3,3.2],{}],[{mat:'vui',phinh:1.6,sang:1.3},[2.4,.5,-2.2],{}],[{mat:'met',sang:.3,bay:0},[.6,.2,3.0],{}]];
export const film={v3:1,v4:1,vignette:.1,shots:[...S.map(([s,p])=>({dur:1,net:0,bloom:.12,build(sc,c){ nen(sc); const d=DM.dom3({chuTrong:'LẸ'}); sc.add(d); return t=>{ d.userData.set(t,s); nhin(c,p,[0,-.05,0],34); }; }})),
 {dur:1,net:0,bloom:.12,build(sc,c){ nen(sc); const a=DM.chu('NÓ ĂN CHỮ!',{co:.62}),b=DM.chu('SÁNG',{co:.9,an:1}); a.position.y=.55; b.position.y=-.2; b.rotation.y=.4; sc.add(a,b); const f=DM.lichCan(a,[[0,0,.25,.25,.22],[0,1,-.1,-.2,.2],[0,3,.2,.1,.3],[0,4,-.3,.3,.25],[0,5,.3,-.3,.28]]); return t=>{ f(1); b.userData.set({K:.55}); nhin(c,[.3,.3,4.2],[0,.2,0],44); }; }},
 {dur:1,net:0,bloom:.12,build(sc,c){ nen(sc); const b=DM.chu('DẦU',{co:1.0}),e=DM.chu('TƯ',{co:.8}); b.position.y=.6; e.position.y=-.2; e.userData.set({xam:1}); b.rotation.y=-.5; sc.add(b,e); return t=>nhin(c,[.3,.3,4.2],[0,.2,0],44); }}]};

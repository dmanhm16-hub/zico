// Soi đồ vật tập 31
import * as THREE from 'three';
import { sang4 } from '../src/ve4.js'; sang4();
import * as CT_ from '../src/com-tam.js';
import * as L from '../src/lang-que.js';
import { std } from '../src/character.js';
const M=(g,m)=>new THREE.Mesh(g,m);
const nen=(sc,c='#d9a86a',t='#9fd0ee')=>{ sc.background=new THREE.Color(t); sc.fog=new THREE.FogExp2(t,.01); sc.add(new THREE.HemisphereLight('#dfeaff','#9a7a50',1.5)); const d=new THREE.DirectionalLight('#ffe6b8',4); d.position.set(-3.5,6,4.5); d.castShadow=true; d.shadow.mapSize.set(2048,2048); d.shadow.bias=-.0004; d.shadow.normalBias=.02; Object.assign(d.shadow.camera,{left:-5,right:5,top:5,bottom:-5}); sc.add(d); const f=M(new THREE.PlaneGeometry(40,40).rotateX(-Math.PI/2),std(c,{roughness:1})); f.receiveShadow=true; sc.add(f); };
const at=(sc,o,x,y,z,ry=0,s=1)=>{ o.position.set(x,y,z); o.rotation.y=ry; o.scale.multiplyScalar(s); sc.add(o); return o; };
const cam=(c,p,l,f)=>()=>{ c.position.set(...p); c.fov=f; c.lookAt(...l); c.updateProjectionMatrix(); };
const S=[];
S.push((sc,c)=>{ nen(sc); const a=at(sc,CT_.hatGao(),-.62,.52,0),b=at(sc,CT_.hatGao({be:0,tay:1}),.55,.68,0),d=at(sc,CT_.hatGao({tay:1}),0,.40,-1.2,.0,.8); const k=cam(c,[0,.9,4.2],[0,.6,0],34); return t=>{ a.userData.set(t,{look:[.3,.2],mieng:'cuoi'}); b.userData.set(t,{may:1,mieng:'thang',look:[-.5,-.2]}); d.userData.set(t,{mieng:'ha',to:1.1,may:-1}); k(); }; });
S.push((sc,c)=>{ nen(sc,'#d9a86a'); at(sc,CT_.sang(.62),-.7,.3,0,0).rotation.x=1.1; at(sc,CT_.coi(),.75,0,.2); at(sc,CT_.bao({mo:1}),-.9,0,-1.4); at(sc,CT_.bao({chu:'TẤM'}),0,0,-1.5); at(sc,CT_.mang(),.1,0,1.0); at(sc,CT_.xung(),1.1,0,-1.2); at(sc,CT_.napNhom(),1.8,0,-.4); return cam(c,[.2,2.2,5.2],[.1,.5,0],40); });
S.push((sc,c)=>{ nen(sc,'#8a5a34','#6a4a3a'); const l=at(sc,CT_.loNuong(),0,0,0); const Y=l.userData.Y; for(const [x,z,a] of[[-.42,0,.3],[.28,.02,-.4]]){ const q=at(sc,CT_.suon(.9),x,Y,z,a); q.rotation.y=a; } const f=CT_.luoiLua(sc,[[-.5,Y-.10,.1,.5],[0,Y-.1,0,.7],[.45,Y-.1,.1,.55]]); const k=cam(c,[.1,1.5,2.0],[0,.66,0],40); return t=>{ l.userData.set(t,{nong:1}); f.set(t,.8); k(); }; });
S.push((sc,c)=>{ nen(sc,'#b9793c'); at(sc,CT_.diaCom(),0,0,0); at(sc,CT_.chenMam(),.52,0,.42); return cam(c,[0,1.75,1.05],[0,0,.05],38); });
S.push((sc,c)=>{ nen(sc,'#d6b07a'); const x=at(sc,CT_.xeDo(),0,0,0,-.0); x.rotation.y=.62; return cam(c,[0,1.9,8.6],[0,1.1,0],36); });
S.push((sc,c)=>{ nen(sc,'#8d8a92'); at(sc,CT_.xeDay({sang:.5}),0,0,-1); at(sc,CT_.gheNhua(),-.7,0,.9,.3); at(sc,CT_.gheNhua('#2f7ad0'),.6,0,1.1); at(sc,CT_.banInox(),0,0,.5); return cam(c,[.3,1.7,5.2],[0,.7,0],38); });
export const film={ v3:1, v4:1, vignette:.1, shots:S.map(f=>({ dur:1, fov:36, net:0, bloom:.09, build(sc,c){ return f(sc,c); } })) };

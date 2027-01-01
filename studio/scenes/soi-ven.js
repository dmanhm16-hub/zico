// Soi con Vện, con chó xương, khúc xương nở bông (tập 33)
import * as THREE from 'three';
import { sang5 } from '../src/ve5.js';
globalThis.__V5=1; sang5();
import * as L from '../src/lang-que.js';
import * as CV from '../src/cho-ven.js';
L.vienSang();
const san=(sc,m=L.SANG)=>{ L.nang(sc,m,{bong:7}); const q=new THREE.Mesh(new THREE.PlaneGeometry(60,60),new THREE.MeshStandardMaterial({color:'#8fb050',roughness:1})); q.rotation.x=-Math.PI/2; q.receiveShadow=true; sc.add(q); };
const K=(cam,l,f,fn)=>({dur:1,fov:f,net:1,bloom:.1,build(sc,c){ san(sc); const u=fn(sc); return t=>{ u(t+.6); c.position.set(...cam); c.lookAt(...l); c.fov=f; c.updateProjectionMatrix(); c.userData.net=c.position.distanceTo(new THREE.Vector3(...l)); c.userData.mo=.05; }; }});
const V1=(s,ry=0,o={})=>sc=>{ const v=CV.ven(o); v.rotation.y=ry; sc.add(v); return t=>v.userData.set(t,typeof s==='function'?s(t):s); };
const X1=(s,ry=0,k=1)=>sc=>{ const v=CV.choXuong({to:5}); v.rotation.y=ry; v.scale.setScalar(k); sc.add(v); return t=>v.userData.set(t,s); };
export const film={ v3:1,v4:1,v5:1,vignette:.05,shots:[
 K([0,.9,3.2],[0,.60,0],28,V1({},-.75)), K([0,.8,3.2],[0,.55,0],28,V1({ngoi:1,mat:'thuong',dau:[.3,0,.15]},-.35)), K([0,.7,3.2],[0,.50,0],28,V1({di:2.6,ha:.5,luoi:.6},-PI_())), K([0,.9,2.3],[0,.84,.3],26,V1({ngoi:0,mat:'thuong'},-.2)),
 K([0,.9,2.3],[0,.80,.3],26,V1({ha:.7,luoi:1,mat:'vui'},-.5)), K([0,.9,2.3],[0,.80,.3],26,V1({ngam:1,mat:'buon',mieng:'buon'},-.35)), K([0,.8,3.2],[0,.50,0],28,V1({chom:1,ha:.5,mat:'vui'},-1.2)), K([0,.8,3.2],[0,.40,0],28,V1({nam:1,mat:'buon'},-.9)),
 K([0,.9,3.2],[0,.60,0],28,X1({},-.75)), K([0,.8,3.2],[0,.60,0],28,X1({ngoi:1,bat:1},-.5)), K([0,.9,2.3],[0,.84,.3],26,X1({},-.3)), K([0,.9,2.3],[0,.80,.3],26,X1({ha:.8,mat:'vui'},-.6)),
 K([0,.6,2.3],[0,.28,0],32,sc=>{ const q=[0,.16,.5,1].map((k,i)=>{ const h=CV.noHoa({seed:i+1}); h.position.x=(i-1.5)*.34; h.rotation.y=.5; sc.add(h); return [h,k]; }); return t=>q.forEach(([h,k])=>h.userData.set(k,t)); }),
 K([0,.35,1.3],[0,.15,0],30,sc=>{ const a=CV.xuong({dai:.5}),b=CV.xuong({dai:.4,mon:1}); a.position.set(-.2,.2,0); a.rotation.z=.6; b.position.set(.22,.2,0); b.rotation.z=-.7; sc.add(a,b); return ()=>{}; }),
 K([0,.7,2.4],[0,.40,0],28,V1({ngoi:1,mat:'vui',ha:.5,luoi:.6},-.5,{con:1,bac:0,vong:0})), K([0,1.2,4],[0,.3,0],34,sc=>{ const L_=[...Array(70)].map((_,i)=>[Math.sin(i*2.4)*Math.sqrt(i)*.16,Math.cos(i*2.4)*Math.sqrt(i)*.16,.8+.4*((i*7)%5)/5,i]); const v=CV.vatHoa(L_); sc.add(v); return t=>v.userData.set(t); }),
]};
function PI_(){ return Math.PI/2; }

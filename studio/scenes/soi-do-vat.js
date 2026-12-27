// Soi đạo cụ ở cỡ lớn: đèn bão, đèn bàn, nón lá, dây thừng, con đò.
import * as THREE from 'three';
import { lamp, denTreo, denBan, rope, boat, lights, MOODS, palm } from '../src/world.js';
import { nhanVat } from '../src/nhan-vat.js';
const N={...MOODS.night,hemi:'#6f92d0',hemiI:2.6,ground:'#3a2a30',keyI:2.6};
const nen=(sc,sang)=>{ sc.background=new THREE.Color(sang?'#cdbfcb':'#0d3263'); if(sang){ sc.add(new THREE.HemisphereLight('#f0f0ff','#8a7480',2.3)); const d=new THREE.DirectionalLight('#fff0dc',2.4); d.position.set(-3,6,7); sc.add(d); } else sc.add(lights(N)); };
const SAU={shirt:'#77573c',pants:'#3a2a30',beard:true,old:true,hat:'non',hatUp:true,skin:'#dc9c70'}, SE={hat:'non',hatUp:true,shirt:'#2f7480',pants:'#231a28'};
export const film={ vignette:0, shots:[
 { dur:1, fov:20, build(sc,c){ nen(sc); const a=lamp(true); a.position.set(-.33,0,0); const b=denBan(true); b.position.set(.33,0,0); sc.add(a,b); return ()=>{ c.position.set(0,.42,2.2); c.lookAt(0,.235,0); }; } },
 { dur:1, fov:20, bloom:0, build(sc,c){ nen(sc,1); [[SAU,0,0],[SAU,.8,0],[SE,0,0],[SE,1.5,0],[SE,3.14,0],[SAU,0,.35]].forEach(([o,r,q],i)=>{ const h=nhanVat(o); h.position.set((i%3-1)*1.6,-Math.floor(i/3)*2.6,0); h.rotation.set(-q,r,0,'YXZ'); h.userData.pose(.1,{mood:'happy',mouth:'smile',frozen:true}); sc.add(h); }); return ()=>{ c.position.set(0,-.05,15.5); c.lookAt(0,-.05,0); }; } },
 { dur:1, fov:26, build(sc,c){ nen(sc); const b=boat(); b.rotation.y=.9; sc.add(b); const l=new THREE.PointLight('#ffc58a',6,9,1.5); l.position.set(1.5,1.6,3); sc.add(l); const r=rope(.035,5); r.userData.set([[-1.6,-.2,2],[-.4,-.35,2.1],[.6,-.2,2],[1.7,-.05,1.9]]); sc.add(r); return ()=>{ b.userData.float(.3); c.position.set(0,1.5,7.5); c.lookAt(0,.6,0); }; } } ]};

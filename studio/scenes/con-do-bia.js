// Ảnh bìa "Con đò không người lái". Mỗi giây là một phương án; chữ ghép sau bằng bia.mjs
import * as THREE from 'three'; import { glow, boat } from '../src/world.js';
import { river, inBoat, bong, pl, may, put, P, cam_den, N, MAN } from './con-do.js';
const nen=(sc,o={})=>{ const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glow(),color:o.c||'#8fb8ff',blending:THREE.AdditiveBlending,depthWrite:false,fog:false,opacity:o.a??.35,transparent:true})); s.scale.setScalar(o.s||17); s.position.set(o.x||0,o.y||4.5,-12); sc.add(s); };
const trang=(sc,x,y,r,q=1)=>{ const m=new THREE.Mesh(new THREE.CircleGeometry(r,96),new THREE.MeshBasicMaterial({color:new THREE.Color('#ffb04a').multiplyScalar(q),fog:false})); m.position.set(x,y,-20); m.layers.set(1); sc.add(m); }; // đĩa trăng phẳng, dưới ngưỡng bloom để không làm bạc hình
// bóng đen khổng lồ, chân chìm trong sương; hai tay vươn về phía đò
const den=(sc,x,y,z,s)=>{ const h=bong(put(sc,{hat:'non',hatUp:false},x,y,z,s)); h.traverse(q=>{ if(q.material){ q.material.fog=false; q.material.color.set('#040a1c'); } }); return h; };
export const film={ vignette:.42, shots:[
 // A: Mận xách đèn trên đò, bóng đen đội nón sừng sững phía sau
 { dur:1, fov:30, net:1, bloom:.12, build(sc,c){ river(sc,{...N,hemiI:1.7},{moon:false,mist:12,mz:[-9,-4]}); trang(sc,0,5.55,3.5); nen(sc,{y:3.6,s:14}); const m=den(sc,0,-.86,-7,2.55); const b=boat(false); b.rotation.y=.36; b.position.x=-.08; sc.add(b); const h=cam_den(inBoat(b,MAN,.35,.95,-.42)); pl(sc,'#ffab62',7,9,1.1,1.5,3.0); pl(sc,'#ffb870',4,7,-.6,1.1,3.4);
   return t=>{ b.userData.float(.4); P(m,.1,{pose:'idle',frozen:true}); P(h,.1,{pose:'lamp',mood:'shock',mouth:'scream',level:.8,look:[0,.05],sweat:true}); may(c,0,0,[[0,1.05,7.7],[0,2.34,0]],[[0,0,0],[0,0,0]],{net:[0,1.4,.5],mo:.5}); }; } },
 // B: cận Mận hoảng hốt, hai tay ôm má; bóng đen vươn tay sau lưng
 { dur:1, fov:28, net:1, bloom:.12, build(sc,c){ river(sc,{...N,hemiI:1.7},{moon:false,mist:12,mz:[-9,-4]}); trang(sc,-.1,5.55,3.5); nen(sc,{y:3.6,s:14}); const m=den(sc,-.05,-.92,-7,2.55); const b=boat(); b.rotation.y=2.75; sc.add(b); const h=inBoat(b,MAN,-.5,.86,-2.75); pl(sc,'#ffab62',8,9,1.0,1.3,3.2);
   return t=>{ b.userData.float(.4); P(m,2,{pose:'panic',frozen:true}); P(h,.1,{pose:'hoang',mood:'shock',mouth:'scream',level:.95,look:[-.1,0],sweat:true}); may(c,0,0,[[.1,1.05,7.5],[.0,2.32,0]],[[0,0,0],[0,0,0]],{net:[0,1.4,.5],mo:.5}); }; } },
]};

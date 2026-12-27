// Soi nhân vật từ nhiều góc: hàng = góc quay, cột = tư thế. Dùng để bắt lỗi hở khớp, xuyên thân.
import * as THREE from 'three';
import { nhanVat, TU_DO } from '../src/nhan-vat.js';
const light=(sc,bg)=>{ sc.background=new THREE.Color(bg); sc.add(new THREE.HemisphereLight('#f0f0ff','#8a7480',2.3)); const d=new THREE.DirectionalLight('#fff0dc',2.4); d.position.set(-3,6,7); sc.add(d); };
const SAU={shirt:'#77573c',pants:'#3a2a30',beard:true,old:true,hat:'non',hatUp:true,skin:'#dc9c70'}, MAN={shirt:'#d23c48',pants:'#2f3a5e',hair:'pigtail',blush:true};
const PO=['idle','lamp','pull','panic','think','wave','bam','reach'];
import { FOLK_THU } from './soi-nhan-vat.kieu.js';
export const film={ vignette:0, shots:[
 { dur:1, fov:16, bloom:0, build(sc,c){ light(sc,'#cdbfcb'); [0,.45,.8,1.2].forEach((r,j)=>PO.forEach((p,i)=>{ const h=nhanVat(i%2?SAU:MAN); h.position.set((i-3.5)*1.95,-j*3.3,0); h.rotation.y=r; h.userData.pose(.1,{pose:p,mood:'happy',mouth:'smile',frozen:true}); sc.add(h); })); return ()=>{ c.position.set(0,-3.6,60); c.lookAt(0,-3.6,0); }; } },
 { dur:1, fov:16, bloom:0, build(sc,c){ light(sc,'#cdbfcb'); [['smile','happy',0],['sad','worry',0],['teeth','squint',.3],['flat','calm',.7]].forEach(([m,md,r],i)=>{ const h=nhanVat({...SAU,hat:i===1?null:'non',hatUp:i!==1}); h.position.set((i%2-.5)*1.8,-Math.floor(i/2)*1.95,0); h.rotation.y=r; h.userData.pose(.1,{pose:i%2?'lamp':'pull',mouth:m,mood:md,level:i===3?.7:0,frozen:true}); sc.add(h); }); return ()=>{ c.position.set(0,.98,14); c.lookAt(0,.98,0); }; } } ,
 // dáng chạy: 8 thời điểm trong một chu kỳ, nhìn thẳng và nhìn nghiêng
 { dur:1, fov:16, bloom:0, build(sc,c){ light(sc,'#cdbfcb'); [0,1.2].forEach((r,j)=>[...Array(8)].forEach((_,i)=>{ const h=nhanVat(j?SAU:MAN); h.position.set((i-3.5)*1.95,-j*3.3,0); h.rotation.y=r; h.userData.pose(i/8/2.4,{pose:j?'idle':'lamp',run:2.6,mood:'worry',mouth:'wavy'}); sc.add(h); })); return ()=>{ c.position.set(0,-.4,60); c.lookAt(0,-.4,0); }; } },
 { dur:1, fov:16, bloom:0, build(sc,c){ light(sc,'#cdbfcb'); FOLK_THU.forEach((o,i)=>[0,.7,3.14].forEach((r,j)=>{ const h=nhanVat(o); h.position.set((i-3.5)*1.95,-j*3.3,0); h.rotation.y=r; h.userData.pose(.1,{mood:'calm',mouth:'smile'}); sc.add(h); })); return ()=>{ c.position.set(0,-2,60); c.lookAt(0,-2,0); }; } } ]};

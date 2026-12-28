// Soi bối cảnh làng v2 + máy dựng v3
import * as THREE from 'three';
import * as L from '../src/lang-que.js';
import { put, P, SAU, MAN } from './con-do.js';
import { TEO } from './di-tre.js';
import { khanRan } from './chen-com.js';
import * as M from '../src/may-quay.js';
L.vienSang();
const loi=[{v:'S',s:'Từ từ con. Lưng ông đau.',a:0,b:9,het:2,m:'k',w:[0,.2,.4,.6,.8,1.0]}];
const hai=(sc)=>{ const s=khanRan(put(sc,{...SAU,hat:null},-.42,0,0,.97,.1)),t=put(sc,TEO,.55,0,.15,.86,-.1); for(const [x,z] of[[-.42,0],[.55,.15]]){ const b=L.bongChan(); b.position.x=x; b.position.z=z; sc.add(b); } return [s,t]; };
export const film={ v3:1, vignette:.12, ten:r=>({ten:'ÔNG SÁU',phu:'trong người Tèo',mau:'#5fe3c4'}), shots:[
 {dur:1,fov:30,net:1,bloom:.16,loi,build(sc,c){ L.lang(sc); const [s,t]=hai(sc); return u=>{ P(s,u,{talk:true,mood:'worry'}); P(t,u,{pose:'hip',mood:'happy',mouth:'smile'}); M.datMay(c,u,[.1,1.35,4.9],[0,1.15,0],{mo:.5}); }; },ve:(x,o)=>{ L.tiaNang(x,o); L.loe(x,o); }},
 {dur:1,fov:46,net:1,bloom:.16,build(sc,c){ L.lang(sc,{m:L.CHIEU}); const [s,t]=hai(sc); s.position.z=t.position.z=-3; return u=>{ P(s,u,{walk:.6}); P(t,u,{walk:.6}); M.datMay(c,u,[-.6,.55,3.6],[0,1.7,-3],{mo:.4}); }; },ve:(x,o)=>L.loe(x,o,.8,.2,.6)},
 {dur:1,fov:50,net:1,bloom:.16,build(sc,c){ L.lang(sc,{song:[1,0,2.6],duong:1.8,dx:-.6}); hai(sc).forEach(h=>P(h,.5,{})); return u=>M.datMay(c,u,[-3.4,5.2,6.4],[.8,.2,-2.5],{mo:.2}); }},
 {dur:1,fov:26,net:1,bloom:.16,build(sc,c){ L.lang(sc); const [s,t]=hai(sc); return u=>{ P(s,u,{mood:'happy',mouth:'smile'}); P(t,u,{}); M.datMay(c,u,[-.4,1.5,2.6],[-.42,1.55,0],{mo:.9}); }; }},
 {dur:1,fov:34,net:1,bloom:.16,build(sc,c){ L.lang(sc); const d=L.dua(3,3.4,{nga:.5}); d.position.set(0,0,-1); sc.add(d); return u=>M.datMay(c,u,[0,.9,3.2],[.4,3.1,-1],{mo:.5}); }},
 {dur:1,fov:40,net:1,bloom:.16,build(sc,c){ L.lang(sc); const [s,t]=hai(sc); return u=>{ P(s,u,{}); P(t,u,{}); M.datMay(c,u,[-3+u*18,1.3,5],[-2.8+u*17,1.2,0],{mo:.5}); }; }}
]};

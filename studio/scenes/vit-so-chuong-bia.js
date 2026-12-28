// Ảnh bìa tập 6 "Vịt sổng chuồng": cảnh 1 = vịt chạy trước, cả chợ rượt sau; cảnh 2 = vịt đứng trên đầu Tèo giữa vũng bùn. Chữ ghép bằng bia.mjs
import * as THREE from 'three';
import { put, P, V, SAU, MAN, may } from './con-do.js';
import { TEO } from './di-tre.js';
import * as C from '../src/cho.js';
import { vt, doi, SOI } from './vit-so-chuong.js';
const { cho, bui, vach, longVu }=C;
export const film={ vignette:.02, shots:[
 { dur:1, fov:32, net:1, bloom:.10, build(sc,c){ const S=cho(sc,{sap:SOI}); const v=vt(sc,.02,1.75,1.25,0),bd=bui(sc,30); const A=doi(sc,{n:5}); [[-.78,-.35],[.80,-.45],[.02,-.95],[-1.25,-1.55],[1.25,-1.6]].forEach(([x,z],i)=>A[i].position.set(x,0,z)); return (t)=>{ S.co(.7); A.forEach((h,i)=>P(h,.62,{run:3.2,pose:['reach','panic','up','panic','panic'][i],mood:['angry','angry','shock','angry','shock'][i],mouth:'open',level:.95,seed:i+1,look:[-h.position.x*.4,-.4]})); v.userData.set(.31,{run:4,vo:1.1,mood:'shock',ha:.9,vuon:.3}); bd(.22,[[0,-.5,0,1.3,.17],[0,.55,0,1.25,.17],[.05,-.95,0,.7,.15],[.05,1.0,0,.65,.15],[.02,-.25,0,1.2,.13],[.04,.3,0,1.15,.13]]); may(c,0,0,[[0,.95,6.9],[0,1.62,0]],[[0,.95,6.9],[0,1.62,0]],{net:[0,1,.6],mo:.2,tay:0}); }; }, ve(x,o){ vach(x,o.W,o.H,.3,.55,.5,.62); } },
 { dur:1, fov:32, net:1, bloom:.10, build(sc,c){ const S=cho(sc,{sap:SOI}); const v=vt(sc,-.42,.75,1.20,.30); const h=put(sc,SAU,.50,0,-.1,.95,-.15),e=put(sc,TEO,-.95,0,-1.3,.86,.2),lv=longVu(sc,16); return ()=>{ S.co(.7); P(h,.6,{pose:'hoang',mood:'shock',mouth:'open',level:1,look:[-.8,-.5]}); P(e,.6,{pose:'panic',mood:'shock',mouth:'open',level:.9,look:[.2,-.6]}); v.userData.set(.31,{vo:1.1,mood:'happy',ha:.8}); lv(.55,0,-.4,1.2,.5); may(c,0,0,[[0,1.0,6.0],[0,1.58,0]],[[0,1.0,6.0],[0,1.58,0]],{net:[0,1,.6],mo:.2,tay:0}); }; } },
]};

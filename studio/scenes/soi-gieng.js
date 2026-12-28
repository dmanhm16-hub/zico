import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { XOM } from './cai-bong.js';
import { put, P, V } from './con-do.js';
import { TEO } from './di-tre.js';
import * as L from '../src/lang-que.js';
import * as G from '../src/gieng.js';
import { quay } from '../src/may-quay.js';
const R=(sc,m)=>XOM(sc,m||{...L.SANG,nang:[-5,8,4]});
export const film={v3:1,v4:1,vignette:.14,shots:[
 {dur:1,fov:36,build(sc,c){ R(sc); const g=G.gieng(sc,{muc:-1.4}); put(sc,TEO,-1.45,0,-.5,.86,.6); const q=quay(c,[[0,[1.2,2.6,5.4],[-.3,.7,0]]]); return t=>{ g.userData.set(t+1,{}); q(t); }; }},
 {dur:1,fov:40,build(sc,c){ R(sc); const g=G.gieng(sc,{}); const k=G.trongLong(G.keo(1)); k.position.set(.1,-.9,.1); sc.add(k); const q=quay(c,[[0,[.25,3.4,1.5],[0,-.3,0]]]); return t=>{ g.userData.set(t+1,{muc:-1.9}); q(t); }; }},
 {dur:1,fov:32,build(sc,c){ R(sc); const g=G.gieng(sc,{}); const q=quay(c,[[0,[0,1.1,3.4],[0,.5,0]]]); return t=>{ g.userData.set(t+1,{muc:.5,sang:1,reu:t<.5?.6:0,chu:.0}); q(t); }; }},
 {dur:1,fov:32,build(sc,c){ R(sc); const g=G.gieng(sc,{}); const q=quay(c,[[0,[.3,1.0,3.0],[0,.42,0]]]); return t=>{ g.userData.set(t+1,{muc:.4,sang:.5,reu:0,chu:1}); q(t); }; }},
 {dur:1,fov:34,build(sc,c){ R(sc); const A=[[G.keo(1.2),-.7,.9,0],[G.nuaKeo(1.3,1),-.1,.9,0],[G.nuaKeo(1.3,-1),.45,.9,0],[G.noiCom(1),-.6,.15,.3],[G.voBT(1),.75,.55,-.1],[G.depTrai(1.3),.1,.05,.7],[G.gheDau(1),1.4,0,-.8],[G.napGieng(),-1.9,.06,-1.2]]; A.forEach(([m,x,y,z])=>{ m.position.set(x,y,z); sc.add(m); }); const b=G.bup(sc,1); const q=quay(c,[[0,[0,1.9,4.2],[0,.5,0]]]); return t=>{ b(t,[[.35,1.0,1.5,-1,1]]); q(t); }; }},
 {dur:1,fov:62,build(sc,c){ const g=G.dayGieng(sc,{H:5.2}); const h=put(sc,TEO,0,5.25,-1.75,.86,0); h.rotation.x=1.35; const k=G.keo(1.2); sc.add(k); const q=quay(c,[[0,[0,.1,.45],[0,5,0]]],{}); return t=>{ P(h,t,{mood:'happy',mouth:'smile'}); k.position.set(.1,2.2,.1); k.rotation.set(.5,.4,.6); q(t); }; }},
]};
film.shots.forEach(s=>{s.net=0;s.bloom=.12;});

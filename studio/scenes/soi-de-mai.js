// Soi đạo cụ tập 12
import * as THREE from 'three';
import { put, P, V } from './con-do.js';
import { TEO } from './di-tre.js';
import { canh } from '../src/cho.js';
import * as X from '../src/de-mai.js';
import { datMay } from '../src/may-quay.js';
const M=(c,t,p,l,f)=>datMay(c,t,p,l,{fov:f,tay:0,mo:0});
export const film={ v3:1, vignette:.05, shots:[
 { dur:1, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const a=X.lichTreo(),b=X.toNguoi(),d=X.lichTreo(); a.position.set(-1.35,2.3,0); d.position.set(1.5,2.3,0); d.userData.nang(.9); sc.add(a,b,d); return t=>{ b.userData.set(t,{gian:.7,cong:-1,look:[-.4,.2]}); M(c,t,[0,1.4,5.6],[0,1.35,0],36); }; } },
 { dur:1, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const v=X.voChuoi(1.8),u=X.chuoi(1.8),x=X.xo(1.5),p=X.phaoCau(),r=X.canCau(1.8),b=X.bua(); v.position.set(-.9,0,.9); u.position.set(-.8,1.3,.2); x.position.set(.1,0,.4); p.position.set(.1,1.2,.4); p.scale.setScalar(2); r.position.set(1.2,.4,0); b.position.set(.75,.8,.4); b.scale.setScalar(1.5); sc.add(v,u,x,p,r,b); return t=>{ M(c,t,[0,2.0,4.8],[0,.95,0],36); }; } },
 { dur:1, net:1, bloom:.08, build(sc,c){ canh(sc,{}); X.vong(sc,[-1.9,1.9],1.7,0); const h=put(sc,TEO,.75,.98,0,.86); h.rotation.order='YXZ'; h.rotation.set(-1.15,-Math.PI/2,0); const k=X.kinhMat(h); return t=>{ P(h,t,{mood:'happy',mouth:'smile'}); M(c,t,[0,1.9,5.6],[0,1.2,0],36); }; } },
 { dur:1, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const m=X.maiLa(); m.position.y=1.2; sc.add(m); m.userData.va(.5); return t=>{ M(c,t,[0,5.2,4.6],[0,1.2,0],44); }; } },
 { dur:1, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const v=X.vachDem(); v.userData.so(100); v.position.z=-.6; sc.add(v); return t=>{ M(c,t,[0,1.5,5.6],[0,1.3,0],40); }; } },
 { dur:1, net:1, bloom:.08, build(sc,c){ canh(sc,{m:X.DEM}); const g=X.giuong(),h=put(sc,TEO,0,0,0,.86); sc.add(g); X.nam(h,0,.46,1.02); const r=X.mua(sc,[-3,3,0,5,-4,2]),d=X.dot(sc,1.1,3,.3,.6),x=X.xo(.9); x.position.set(1.1,0,.6); sc.add(x); return t=>{ P(h,t,{mood:'calm'}); r(t); d(t+.9); M(c,t,[2.2,3.6,5.4],[0,.6,0],40); }; } },
]};

// Soi đạo cụ tập 8
import { put, P, V, may, SAU } from './con-do.js';
import { TEO } from './di-tre.js';
import { canh } from '../src/cho.js';
import * as D from '../src/tin-don.js';
const M=(c,t,p,l)=>may(c,0,t,[p,l],[p,l],{tay:0,mo:0});
export const film={ vignette:.05, shots:[
 { dur:1, fov:30, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const A=[0,1,2].map(i=>{ const m=D.muoi(); m.position.set([-.75,.15,.95][i],1.2,0); m.rotation.y=[.5,0,-1.35][i]; sc.add(m); return m; }); return t=>{ A[0].userData.set(t,{vo:1,may:.6}); A[1].userData.set(t,{vo:0,mi:.5,cuoi:1,no:1}); A[2].userData.set(t,{vo:1,look:[.5,0],ngu:.6,may:-.5}); M(c,t,[0,1.35,4.2],[0,1.15,0]); }; } },
 { dur:1, fov:34, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const h=D.muiSung(put(sc,TEO,-.6,0,0,.86,.15)),g=D.muiSung(put(sc,TEO,.75,0,0,.86,-.9)); return t=>{ P(h,t,{mood:'shock',mouth:'open'}); P(g,t,{mood:'sad',mouth:'sad',tear:1}); M(c,t,[0,1.5,3.4],[0,1.3,0]); }; } },
 { dur:1, fov:40, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const s=D.saoDo([['ao','#e8483a',-1.5],['quan','#3f6fb0',-.75],['ao','#f2b93f',.25],['khan','#5aa9a0',1.1]]); s.position.z=-1; sc.add(s); const n=D.noiChe(); n.position.set(-.9,0,1.2); sc.add(n); const k=D.khoi(sc,-.9,.7,1.2); const l=D.lu(); l.position.set(.1,0,1); sc.add(l); const r=D.rao(.6,2.2,1.4); sc.add(r); return t=>{ s.userData.set(t); n.userData.set(t); k(t); M(c,t,[0,2.1,6.2],[0,1.15,0]); }; } },
 { dur:1, fov:34, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const a=D.chao(),b=D.choi(),d=D.cayTre(1.8),e=D.ech(),f=D.ech('#8cc63f'),g=D.khucGo(2.2),k=D.kien(); a.position.set(-1.1,.9,0); a.rotation.x=1.2; b.position.set(-.2,.95,-.2); d.position.set(.5,.95,-.2); g.position.set(1.0,.3,-.6); g.rotation.y=.5; e.position.set(-.7,0,1); f.position.set(-.2,0,1.05); k.position.set(.35,0,1.3); k.scale.setScalar(1.4); sc.add(a,b,d,e,f,g,k); return t=>{ e.userData.set(t); f.userData.set(t,{phong:1,look:[.5,.3]}); k.userData.set(t,{}); M(c,t,[0,1.5,5],[0,.75,0]); }; } },
 { dur:1, fov:60, net:1, bloom:.08, build(sc,c){ D.duongLang(sc); const h=put(sc,SAU,0,0,0,1); return t=>{ P(h,t,{}); M(c,t,[0,1.6,5],[0,1.7,-6]); }; }, ve(x,o){ D.bong(x,o.u,150,200,1,'mui'); D.bong(x,o.u,440,200,1,'cho',{duoi:[40,140]}); D.bong(x,o.u,150,480,1,'trau'); D.bong(x,o.u,440,480,1,'sau'); D.bong(x,o.u,150,760,1,'voi'); D.bong(x,o.u,470,760,1,'CÁ SẤU!',{chu:190}); } },
 { dur:1, fov:40, net:1, bloom:.08, build(sc,c){ canh(sc,{}); return t=>M(c,t,[0,2,6],[0,1,0]); }, ve(x,o){ D.hamSau(x,o,o.t*1.2); } },
]};

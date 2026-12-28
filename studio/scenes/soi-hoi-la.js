// Soi đạo cụ tập 9
import { put, P, SAU } from './con-do.js';
import { canh } from '../src/cho.js';
import * as H from '../src/hoi-la.js';
import { datMay } from '../src/may-quay.js';
const M=(c,t,p,l,f)=>datMay(c,t,p,l,{fov:f,tay:0,mo:0});
export const film={ vignette:.05, shots:[
 { dur:1, fov:34, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const m=H.mayDo(),l=H.loaTay(1),b=H.bucQua(); m.position.set(-1.1,.2,0); l.position.set(.15,.6,.3); l.rotation.y=-.6; b.position.set(1.2,0,-.2); sc.add(m,l,b); return t=>{ m.userData.set(t,.7); M(c,t,[0,1.5,5],[0,.75,0],36); }; } },
 { dur:1, fov:34, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const a=H.ca(),b=H.ca('#e8a03a'),g=H.gaTrong(),h=H.gaTrong({vali:1}); a.position.set(-1.1,.5,.4); a.rotation.y=.7; b.position.set(-1.1,1.4,.3); g.position.set(.1,0,.2); g.rotation.y=.4; h.position.set(1.05,0,.2); h.rotation.y=-.7; sc.add(a,b,g,h); return t=>{ a.userData.set(t); b.userData.set(t,{so:1}); g.userData.set(t,{ha:1}); h.userData.set(t,{buon:1,di:1}); M(c,t,[0,1.2,4.4],[0,.75,0],36); }; } },
 { dur:1, fov:34, net:1, bloom:.08, build(sc,c){ H.vuTru(sc); const m=H.matTrang(4),d=H.cayDa(),e=H.traiDat(.8),h=put(sc,SAU,-.7,0,.4,1); m.position.y=-4; d.position.set(.9,-.05,-.4); e.position.set(-3.2,3.4,-6); sc.add(m,d,e); return t=>{ P(h,t,{}); M(c,t,[0,1.9,7],[0,1.1,0],46); }; } },
 { dur:1, fov:34, net:1, bloom:.08, build(sc,c){ canh(sc,{}); const n=H.nui(),b=H.buong(),q=H.quaDua(),s=H.songAm(); n.position.set(1.5,0,-6); b.position.set(-1.2,1,0); q.position.set(-.3,.3,.5); s.position.set(-1.5,2,-1); s.rotation.y=1; sc.add(n,b,q,s); return t=>{ n.userData.set(1,t); s.userData.set(t+2,()=>1); M(c,t,[0,2,7],[0,1.6,0],46); }; }, ve(x,o){ H.chuHet(x,o,'TÈO ƠI!!!',.6,{Y:210}); H.cotDo(x,o,72,{}); H.vongSong(x,o,360,640,.6); } },
]};

import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { put, P, SAU, MAN, V } from './con-do.js';
import { TEO } from './di-tre.js';
import * as K from '../src/cho-noi.js';
const kh=(sc,m,o)=>K.choNoi(sc,{m,...o});
export const film={ v3:1, v4:1, vignette:.1, shots:[
 { dur:1, fov:36, net:1, bloom:.14, build(sc,c){ const T=kh(sc,K.BM); const g=T.them(K.gheHang('khom','#1f7f78'),0,0,.55),h=T.them(K.gheHang('bi','#2f5fa8'),-4.2,-5,-.6),q=T.them(K.gheHang('dua','#3f8a3a'),3.8,-6.5,1.0); return ()=>{ c.position.set(4.6,1.5,7.2); c.lookAt(.5,1.15,0); c.userData.net=8.6; c.userData.mo=.35; }; } },
 { dur:1, fov:36, net:1, bloom:.14, build(sc,c){ const T=kh(sc,K.SA); const g=T.them(K.gheHang('khom','#1f7f78'),0,0,1.1); const h=put(sc,TEO,1.45,K.SAN,.95,.86,.2); g.updateMatrixWorld(true); return ()=>{ P(h,.1,{pose:'wave',mood:'joy',level:.7}); c.position.set(.2,2.0,6.0); c.lookAt(.2,1.25,0); c.userData.net=6; c.userData.mo=.35; }; } },
 { dur:1, fov:40, net:1, bloom:.14, build(sc,c){ const T=kh(sc,K.CH); [['khom','#1f7f78',0,-2,.4],['bi','#a83a5a',-3.2,-5,-.9],['cai','#2f5fa8',3.4,-6,.8],['cam','#7a5aa8',-1.0,-9.5,1.3],['dua','#3f8a3a',4.6,-11,-.6]].forEach(([n,m,x,z,r],i)=>T.them(K.gheHang(n,m),x,z,r,{v:i%2})); return ()=>{ c.position.set(0,4.6,9.5); c.lookAt(0,.8,-5); c.userData.net=12; c.userData.mo=.2; }; } },
 { dur:1, fov:30, net:1, bloom:.10, build(sc,c){ const T=kh(sc,K.SA,{nha:3,dua:3}); ['khom','bi','dua','khoai','cam','cai','chuoi'].forEach((n,i)=>{ const t=K.trai(n,1.6); t.position.set((i%3-1)*.85,2.6-Math.floor(i/3)*.85,0); sc.add(t); }); const q=K.quan(); q.position.set(.3,.9,0); q.scale.setScalar(1.4); const a=K.ao(); a.position.set(.95,.9,0); a.scale.setScalar(1.4); sc.add(q,a); const th=K.thung('khom'); th.position.set(-.9,.25,.6); sc.add(th); return ()=>{ c.position.set(0,1.7,6); c.lookAt(0,1.5,0); c.userData.net=6; c.userData.mo=.2; }; } } ]};

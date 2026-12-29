// Ảnh bìa tập 16 "Con vịt cướp remote": cảnh 1 = con vịt cầm remote đứng trước, cả xóm hoảng phía sau; cảnh 2 = Tèo cầm remote, vịt và dép đứng hình giữa trời. Chữ ghép bằng bia.mjs
import * as THREE from 'three';
import { V, P } from './con-do.js';
import { SAN, SG, CH, teo, batu, ong, vt, rem, cr } from './remote.js';
import * as R from '../src/remote.js';
import * as G from '../src/gieng.js';
import { datMay } from '../src/may-quay.js';
export const film={ v3:1, v4:1, vignette:.05, shots:[
 { dur:1, fov:36, net:1, bam:1, bloom:.12, build(sc,c){ SAN(sc,CH); const v=vt(sc,-.42,1.5,1.75,.10),r=R.remote(1.35),w=R.vuongLa(),A=[batu(sc,-1.15,-1.6,.2),ong(sc,1.25,-1.6,-.2),teo(sc,.10,-1.9,0)]; w.position.set(0,.135,-.01); w.scale.setScalar(1.12); v.userData.dau.add(w); sc.add(r); return ()=>{ v.userData.set(.3,{mood:'squint',vuon:.5,look:[.1,0],vo:.1}); r.position.set(.66,.72,1.75); r.rotation.set(-.10,-.14,-.10); r.userData.set({pin:46,doSang:.4,sang:[.3,.3,.3,.3]}); A.forEach((h,i)=>P(h,.2,{pose:'panic',mood:'shock',mouth:'open',level:1,blinkAt:9,seed:i*2})); datMay(c,0,[0,1.55,8.4],[.02,1.55,.4],{fov:36,tay:0,mo:.14}); }; } },
 { dur:1, fov:38, net:1, bam:1, bloom:.12, build(sc,c){ SAN(sc,SG); const h=teo(sc,0,.9,0),r=rem(sc,.86),d=cr(h,r),v=vt(sc,.98,-.5,1.05,-.4),dp=G.depTrai(1.7),b=batu(sc,-1.12,-.9,.5); sc.add(dp); return ()=>{ d(.2,{mood:'joy',mouth:'smile',blinkAt:9,tayThan:[null,V(.30,1.02,.60)]},{dir:[-.10,.86,.5],mat:[0,-.45,.88],nut:0,k:0,set:{pin:88}}); v.position.y=1.02; v.userData.set(.3,{mood:'shock',vo:1,nhipVo:6,ha:1,vuon:1,look:[-.4,0]}); P(b,.2,{mood:'angry',mouth:'open',level:1,frozen:true,blinkAt:9,tayThan:[V(-.55,1.40,.34),V(.50,1.70,.42)]}); dp.position.set(-.52,2.36,.3); dp.rotation.set(.9,.4,.9); datMay(c,0,[0,1.75,7.9],[0,2.02,.2],{fov:38,tay:0,mo:.10}); }; } },
]};

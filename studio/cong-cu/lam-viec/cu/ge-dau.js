// "Cái giếng trả hai" — phim 15 của kênh Xóm Lá. Bỏ xuống một, giếng trả hai; giành thì thêm, nhường thì còn một. Truyện hư cấu.
import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { std, outlined } from '../src/character.js';
import { rng } from '../src/world.js';
import { put, P, V, SAU, MAN, FOLK, cam_den } from './con-do.js';
import { TEO, NA } from './di-tre.js';
import { BATU, BI, khanRan, ban, chen } from './chen-com.js';
import * as C from '../src/cho.js';
import * as M from '../src/may-quay.js';
import * as D from '../src/tin-don.js';
import * as L from '../src/lang-que.js';
import * as X from '../src/de-mai.js';
import * as T_ from '../src/troi.js';
import * as HL_ from '../src/hoi-la.js';
import * as G from '../src/gieng.js';
import { toe, oc, saoChoang } from '../src/doi-nguoi.js';
import GIONG from './gieng.giong.json';
import MIENG from './gieng.mieng.json';
const TAU=6.2832, PI=Math.PI, { cl, ez, nay, bui, vongBui, vach, nhan }=C, { quay, vongQuanh, vertigo, datMay, on }=M, { tiaNang, loe }=L, mix=(a,b,k)=>a+(b-a)*k, sm=(t,a,d)=>ez((t-a)/d);
const LOI=[]; { let a=0; for(const g of GIONG){ for(const r of g.loi)LOI.push([r.v,a+r.a,a+r.het+.05]); a+=g.dur; } }
const ml=t=>MIENG[Math.max(0,Math.round(((film.T0||0)+t)*60))]||0;
const lv=(v,t)=>{ const T=(film.T0||0)+t; if(!LOI.some(([w,a,b])=>v.includes(w)&&T>=a&&T<b))return 0; const e=ml(t); return e>.10?.28+.72*e:0; };
const quac=(t,m)=>t>m&&t<m+.62?(((t-m)*5.2)%1<.62?1:0):0;
const N=(h,t,v,s={})=>P(h,t,{...s,level:lv(v,t)});
const K0=h=>{ h.userData.k0=h.scale.x; return h; };
const chan=(sc,h,r=.40)=>{ const b=L.bongChan(r); b.userData.tick=()=>{ b.position.x=h.position.x; b.position.z=h.position.z+.02; const y=Math.max(0,h.position.y); b.visible=y<1.2&&h.visible&&Math.abs(h.rotation.x)<.8&&Math.abs(h.rotation.z)<.8&&!h.userData.koBong; b.material.opacity=Math.max(0,1-y*1.1); }; sc.add(b); return h; };
const nguoi=(sc,o,s,x=0,z=0,ry=0)=>chan(sc,K0(put(sc,o,x,0,z,s,ry)),.36*s/.86);
const teo=(sc,x=0,z=0,ry=0,s=.86)=>nguoi(sc,TEO,s,x,z,ry);
const ONG={...SAU,hat:null,skin:'#e6ac80',shirt:'#8a5f3c'}, ong=(sc,x=0,z=0,ry=0)=>chan(sc,K0(khanRan(put(sc,ONG,x,0,z,.97,ry))));
const batu=(sc,x=0,z=0,ry=0)=>nguoi(sc,BATU,.95,x,z,ry), bi=(sc,x=0,z=0,ry=0)=>nguoi(sc,BI,.68,x,z,ry), na=(sc,x=0,z=0,ry=0)=>nguoi(sc,NA,.80,x,z,ry), man=(sc,x=0,z=0,ry=0)=>nguoi(sc,MAN,.80,x,z,ry);
const vt=(sc,x=0,z=0,k=1,ry=0)=>{ const v=C.vit({}); v.position.set(x,0,z); v.scale.setScalar(k); v.rotation.y=ry; sc.add(v); return v; };
const W3=new THREE.Vector3(), diem=(h,x,y,z,o='head')=>{ h.updateWorldMatrix(true,true); return (o?h.userData[o]:h).localToWorld(W3.set(x,y,z)).toArray(); };
const bup=(t,f,b=.10)=>b*Math.abs(Math.sin(t*f*PI)), net2=n=>[...Array(n)].map((_,i)=>i), W=.722;
const chieu2=(o,p)=>{ const v=new THREE.Vector3(...p).project(o.cam); return [(v.x*.5+.5)*720,(-v.y*.5+.5)*720*o.H/o.W]; };
const chop=(x,o,a,d=.22,mau='#fff')=>{ const k=o.t-a; if(k<0||k>d)return; x.save(); x.globalAlpha=1-k/d; x.fillStyle=mau; x.fillRect(0,0,o.W,o.H); x.restore(); };
const S2D=(x,o,f)=>{ x.save(); x.scale(o.u,o.u); f(); x.restore(); };
const toi=(x,o,k,mau='20,8,50')=>{ if(k<=0)return; const g=x.createRadialGradient(o.W/2,o.H*.44,o.H*.12,o.W/2,o.H*.44,o.H*.62); g.addColorStop(0,`rgba(${mau},${.05*k})`); g.addColorStop(1,`rgba(${mau},${.78*k})`); x.fillStyle=g; x.fillRect(0,0,o.W,o.H); };
/** chữ mồi to ở nửa trên hình */
const chu=(x,o,L_,k,{Y=210,co=92,mau='#ffe14a',xoay=-.04}={})=>S2D(x,o,()=>{ if(k<=0)return; const q=nay(cl(k)); x.translate(360,Y); x.rotate(xoay); x.scale(q,q); x.textAlign='center'; x.lineJoin='round'; L_.forEach((s,i)=>{ x.font=`800 ${co}px Ttl`; const w=x.measureText(s).width,z=Math.min(1,650/w); x.save(); x.translate(0,i*co*1.06); x.scale(z,z); x.lineWidth=co*.26; x.strokeStyle='#20140f'; x.strokeText(s,0,0); x.fillStyle=i%2?'#fff':mau; x.fillText(s,0,0); x.restore(); }); });
// ---- ÁNH SÁNG: hướng nắng quyết định cái bóng ngả về đâu
const nangL=n=>[-n[0]/n[1],-n[2]/n[1]];
const SG={...L.SANG,nang:[-5,8,4]}, LS=[.62,-.50], TR={...L.TRUA,nang:[-5,10,2]}, CH={...L.CHIEU,nang:[-5.6,6.6,4.2]}, LC=[.85,-.64], HO={...T_.HOANG,top:'#5a6fd0',mid:'#ff9f6e',low:'#ffd28a',fog:'#ffbf8a',key:'#ffc07a',keyI:4.0,hemi:'#ffe2d8',hemiI:2.3,nang:[-9,4.2,-4]}, LH=[2.1,.95], DEM=X.DEM;
const XOM=(sc,m=SG,o={})=>L.lang(sc,{hoa:80,phan:36,m,duong:2.6,cay:[[-4.2,-6.8,5.2,.8],[4.4,-8,5.8,-.9],[-7.2,-13,6,1],[6.6,-15,6.2,-1]],nha:[[-4.8,-10.5,1.25,.5],[5.2,-14,1.25,-.5]],bui:[[-3.4,-4.2,1.0,'#ff5a6e'],[3.4,-5.2,1.1,'#ffd23f'],[-3.9,-8,1.3],[3.9,-10,1.4,'#ff8ab0'],[4.6,-2.4,1.2,'#fff'],[-4.6,-1.2,1.1,'#ffd23f']],...o});
const SAN=(sc,m=SG,o={})=>XOM(sc,m,{nha:[[-3.5,-7.2,1.4,.35],[4.6,-10.5,1.25,-.4]],cay:[[3.4,-6.4,5.0,-.8],[-5.6,-5.5,5.6,.8],[2.0,-13,6,.6]],bui:[[1.7,-3.9,1.0,'#ff5a6e'],[3.3,-4.6,1.1,'#ffd23f'],[-4.6,-2.6,1.2,'#ff8ab0'],[4.4,-2.0,1.1,'#fff']],...o});
const matTroi=(sc,x,y,z,r=3,mau='#ffb52e')=>{ const g=new THREE.Group(),m=new THREE.Mesh(new THREE.SphereGeometry(r,40,28),new THREE.MeshBasicMaterial({color:new THREE.Color(mau).multiplyScalar(1.25),fog:false,toneMapped:false})); g.add(m); for(const [k,a] of[[1.35,.28],[1.9,.14],[2.8,.07]]){ const q=new THREE.Mesh(new THREE.CircleGeometry(r*k,48),new THREE.MeshBasicMaterial({color:'#ffd070',transparent:true,opacity:a,fog:false,depthWrite:false})); q.position.z=.2; g.add(q); } g.position.set(x,y,z); sc.add(g); return g; };
/** cầm vật bằng tay phải/trái, đẩy khỏi mặt */
const cam=(h,vat,i=1,dy=.10,dz=.05)=>{ h.parent.add(vat); return (rx=0,ry=0,rz=0)=>{ h.updateWorldMatrix(true,true); h.userData.an.tay[2+i].getWorldPosition(W3); vat.position.set(W3.x+Math.sin(h.rotation.y)*dz,W3.y+dy,W3.z+Math.cos(h.rotation.y)*dz); vat.rotation.set(rx,ry,rz); }; };
const denTay=(h,s=1)=>cam_den(h,3,s);


/** giếng ở giữa sân, tâm (0,0,0), miệng cao .64, bán kính lòng .66 */
const GI=(sc,o={})=>G.gieng(sc,o);
/** bay theo cung: từ a tới b, đỉnh cao thêm h */
const cung=(h,t,t0,d,a,b,cao)=>{ const u=cl((t-t0)/d); h.position.set(mix(a[0],b[0],u),mix(a[1],b[1],u)+4*cao*u*(1-u),mix(a[2],b[2],u)); return u; };
/** bật từ lòng giếng ra, đáp xuống p */
const bat=(h,t,t0,p,cao=1.5,d=.72)=>{ const u=cung(h,t,t0,d,[p[0]*.10,-2.4,p[1]*.10],[p[0],0,p[1]],cao); h.visible=t>=t0; return u; };
/** nhào vô giếng: trọng tâm đi theo cung từ mép giếng vô giữa lòng, thân xoay góc r quanh trọng tâm */
const lonNhao=(h,u,r,[y0,z0],cao,vz=1.2)=>{ const y=y0+4*cao*u*(1-u)-(y0+2.2)*u*u*u,z=mix(z0,0,cl(u*vz)); h.rotation.x=r; h.position.set(0,y-y0*Math.cos(r),z-y0*Math.sin(r)); };
/** nước nhỏ giọt từ tóc và áo (mới từ giếng lên) */
const nhoGiot=(sc,h,n=9)=>{ const m=std('#8fe0f5',{roughness:.1,emissive:'#4fb8d8',emissiveIntensity:.3}),r=rng(7),L_=net2(n).map(()=>{ const g=new THREE.SphereGeometry(.026,12,9); g.scale(1,1.5,1); const q=new THREE.Mesh(g,m); sc.add(q); return [q,r()*TAU,.30+.18*r(),r(),.9+1.2*r()]; }); return t=>{ const s=h.scale.x; L_.forEach(([q,a,d,p,y],i)=>{ const k=((t*1.25+p)%1); q.visible=h.visible&&h.position.y>-.3; q.position.set(h.position.x+Math.cos(a)*d*s*1.1,h.position.y+(y*(1-k*k)+.02)*s,h.position.z+Math.sin(a)*d*s*1.1); }); }; };
/** ôm nồi cơm trước bụng */
const omNoi=(h,day=1,s=1.15)=>{ const n=G.noiCom(day); n.scale.setScalar(s); n.position.set(0,.66,.66); h.userData.bob.add(n); return n; }, TAYNOI=[V(-.42,.90,.62),V(.42,.90,.62)];
const NG=.42, ngoiDat=(h,x,z,ry=0,k=1)=>{ h.userData.ngoi=NG*k; h.position.set(x,-NG*h.scale.y*k,z); h.rotation.y=ry; return h; };
const LIN=(o,s,a,X,Y,co,mau)=>{ if(o.t>a)nhan(o.x_,o.u,s,X,Y,(o.t-a)/.35,{co,mau}); };
// ==== PHIM ====

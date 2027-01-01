// ==== TẬP 36: TIỆM SỬA ĐỒ CHƠI ====
import * as CC from '../src/chung-cu.js';
import * as XG from '../src/xom-gia.js';
import * as XB from '../src/xe-buyt.js';
import * as DC from '../src/do-choi.js';
import * as TD from '../src/tiem-do-choi.js';
for(const k in Z)delete Z[k];
const GD=0;
const a0=(n,j=0)=>GIONG[n-1].loi[j]?.a??0, a1=(n,j=0)=>GIONG[n-1].loi[j]?.het??0, D36=n=>GIONG[n-1].dur;
const nho=(a,b,t)=>ez((t-a)/(b-a)), Tc=a=>Math.round(a*30)/30-.0166, lop=(t,L_)=>L_.reduce((n,a)=>t>=Tc(a)?n+1:n,0);
const ten=(h,s)=>{ h.userData.ten=s; return h; };
/** đặt người ở cao độ y (0 sàn xe, GD mặt đường, HE vỉa hè): dời cả bóng chân */
const cao=(sc,h,y)=>{ h.userData.y0=y; h.position.y=y; const b=h.userData.bongC; if(b){ b.userData.yb??=b.position.y; b.position.y=b.userData.yb+y; b.userData.y0=y; } return h; };
const chanB=(sc,h,r)=>{ const b=L.bongChan(r); b.userData.tick=()=>{ const y0=h.userData.y0||0; b.position.x=h.position.x; b.position.z=h.position.z+.02; const y=Math.max(0,h.position.y-y0); b.visible=y<1.2&&h.visible&&(h.parent?.visible??true)&&Math.abs(h.rotation.x)<.8&&Math.abs(h.rotation.z)<.8&&!h.userData.koBong; b.material.opacity=Math.max(0,1-y*1.1); }; sc.add(b); h.userData.bongC=b; return h; };
const dat35=(sc,o,s,x,z,ry)=>chanB(sc,K0(put(sc,o,x,0,z,s,ry)),.36*s/.86);
const m5=(sc,t_,x=0,z=0,ry=0,nhan_)=>{ const h=moi5(t_); h.scale.setScalar(KHO5[t_].s*.84); h.position.set(x,0,z); h.rotation.y=ry; sc.add(h); return ten(K0(chanB(sc,h,.38*KHO5[t_].s)),nhan_||t_); };
const HAI34={shirt:'#3f6fb0',pants:'#2a2a38',hair:'side',v5:{dau:.96}}, H34=(sc,x=0,z=0,ry=0)=>ten(dat35(sc,HAI34,.95,x,z,ry),'anhHai');
const T34=(sc,x=0,z=0,ry=0)=>ten(dat35(sc,TEO,.86,x,z,ry),'tèo'), B34=(sc,x=0,z=0,ry=0)=>ten(dat35(sc,BATU,.95,x,z,ry),'bàTư');
const V34=(sc,x=0,z=0,ry=0,k=.92)=>{ const v=ten(vt(sc,x,z,k,ry),'vịt'); const b=L.bongChan(.30*k); b.userData.yb=b.position.y; b.userData.tick=()=>{ const y0=v.userData.y0||0; b.position.set(v.position.x,b.userData.yb+y0,v.position.z); b.visible=v.visible&&v.position.y-y0<.3&&!v.userData.koBong; }; sc.add(b); return v; };
const ov=(sc,x,z,ry)=>m5(sc,'ongVit',x,z,ry,'ôngVít'), ovT=(sc,x,z,ry)=>m5(sc,'ongVitTre',x,z,ry,'ôngVítTrẻ'), nhi=(sc,x,z,ry)=>m5(sc,'coNhi',x,z,ry,'côNhi'), nhi6=(sc,x,z,ry)=>m5(sc,'nhi6',x,z,ry,'béNhi');
/** ngồi: mông ở mặt ghế cao c (kể từ cao độ y0) */
const NGOI=(h,x,z,ry,c=.42,y0=0)=>{ ngoiGhe(h,x,z,ry,c+.02); h.position.y+=y0; h.userData.y0=y0; h.userData.koBong=1; return h; };
/** tay chạm đúng bề mặt */
const CHAM=(h,P,d,kieu='chi',he=.006)=>{ const s=h.userData.k0||h.scale.x,D=V(...d).normalize(),l=(kieu==='chi'?.098:kieu==='nam'?.074:.060)*s+he; return {h:V(...P).addScaledVector(D,-l),n:D.clone().applyAxisAngle(V(0,1,0),-h.rotation.y)}; };
const NHIN=(h,P,k=1)=>{ const a=Math.atan2(P[0]-h.position.x,P[2]-h.position.z)-h.rotation.y,q=Math.atan2(Math.sin(a),Math.cos(a)),y=P[1]-h.position.y-1.69*(h.userData.k0||.86)/.86,dx=Math.hypot(P[0]-h.position.x,P[2]-h.position.z); return [Math.max(-1,Math.min(1,q*1.1))*k,Math.max(-1,Math.min(1,y/Math.max(.4,dx)*1.3))*k]; };
const phu=(x,o,mau,k=1,op='multiply')=>{ if(k<=0)return; x.save(); x.globalCompositeOperation=op; x.globalAlpha=k; x.fillStyle=mau; x.fillRect(0,0,o.W,o.H); x.restore(); };
// ---- ÁNH SÁNG TẬP 36
const TOP=TD.TOP, HEM=TD.HEM, QX0=TD.KQ.x0, QX1=TD.KQ.x1, QZ=TD.KQ.z;
const NEN36={top:'#070b2a',mid:'#1b2458',low:'#4a4a80',cloud:'#3a4068',fog:'#2a2750',fogD:.013};
const LUC36={
  tiem:{...NEN36,key:'#ffdfae',keyI:1.75,hemi:'#d8c8dc',ground:'#6a5048',hemiI:1.05,nang:[-2.4,6.0,4.6]},      // trong tiệm, đèn bàn vàng
  cho:{...NEN36,key:'#ffdcb0',keyI:2.1,hemi:'#c8c0ea',ground:'#7a5c64',hemiI:1.25,nang:[4.6,5.6,2.4]},       // giữa hẻm chợ sáng trưng
  van:{...NEN36,top:'#050924',mid:'#121c4c',low:'#2c3a74',fog:'#161f48',key:'#9fb8ff',keyI:1.25,hemi:'#7f95d8',ground:'#2c3354',hemiI:.95,nang:[-4.0,7.0,3.6]},  // chợ vãn xanh lam
  xua:{top:'#3f8fe0',mid:'#9fd0f0',low:'#ffe7b4',cloud:'#fff4dc',fog:'#ffe0a8',fogD:.020,key:'#ffd486',keyI:3.4,hemi:'#ffeccb',ground:'#a07a4a',hemiI:1.35,nang:[-4.2,6.0,5.0]},  // hai mươi bốn năm trước, nắng vàng
  nha:{...NEN36,key:'#ffc98a',keyI:1.1,hemi:'#8f96d0',ground:'#4a3c50',hemiI:.75,nang:[2.0,5.0,3.0]},
};
const SANG36=(sc,l='tiem',b=7)=>L.nang(sc,LUC36[l],{bong:b});
/** TIỆM + chợ trước cửa. o: {l, tiem:{…}, cho:{…}|0, den: cường độ đèn bàn} → {T: userData tiệm, C: chợ, up(t,c)} */
const TIEM=(sc,o={})=>{ SANG36(sc,o.l||'tiem',o.b||6); const R={}; R.g=TD.tiem(o.tiem||{}); R.T=R.g.userData; sc.add(R.g); if(o.cho!==0)R.C=TD.choDem(sc,{x:[-7,7],khach:4,nhaB:0,...(o.cho||{})}); if(R.T.den){ const p=V(.28,.70,0).add(R.T.den.position); R.ld=am(sc,p.x+.05,p.y-.02,p.z+.62,(o.den??3.4)*.62,4.2,'#ffc27a'); R.ld.decay=1.1; } /* khách đứng ngoài hẻm cũng có đèn rọi mặt */ R.lk=am(sc,o.lk?.[0]??.2,2.1,o.lk?.[1]??.15,o.lk?.[2]??1.6,3.6,'#ffd2a0'); R.lk.decay=1; R.lt=am(sc,.2,2.95,-1.15,o.tr??2.6,4.6,'#ffd6a0'); R.up=(t,c,p={})=>{ R.T.the?.(t,p.the??1); R.C?.up(t,c,{di:p.di??1}); }; return R; };
/** HẺM CHỢ nhìn dọc trục x */
const CHO=(sc,o={})=>{ SANG36(sc,o.l||'cho',o.b||8); const C=TD.choDem(sc,{x:[-9,12],khach:6,bo:[0,0],...o}); const A=[[-2,3.0],[3,3.0],[8,3.0]].slice(0,o.nl??3).map(([x,y])=>am(sc,x,y,HEM,o.I??3.4,6.5,'#ffbd72')); return {C,A,up:(t,c,p)=>C.up(t,c,p)}; };
const DAT=(h,x,z,ry,y)=>{ h.position.x=x; h.position.z=z; if(ry!==undefined)h.rotation.y=ry; if(y!==undefined)h.position.y=y; return h; };
/** đặt đồ chơi: DC2(sc,'thoTrong',x,y,z,ry,s) */
const DO_=(sc,k,x=0,y=0,z=0,ry=0,s=1,o)=>{ const g=typeof k==='string'?DC[k](o):k; g.position.set(x,y,z); g.rotation.y=ry; g.scale.setScalar(s); sc.add(g); return g; };
/** điểm theo toạ độ người (đơn vị gốc) → thế giới */
const TG_=(h,x,y,z)=>V(x,y,z).multiplyScalar(h.userData.k0).applyAxisAngle(V(0,1,0),h.rotation.y).add(h.position);
/** cầm cán đồ bằng tay i: cán dọc trục y của đồ, diem = điểm nắm trên đồ, huong = hướng trục +y (thế giới) */
const CAMCAN=(h,i,g,huong=V(0,1,0),diem_=.04,lech=V())=>{ const p=tayCua(h,i).add(lech),d=huong.clone().normalize(); g.quaternion.setFromUnitVectors(V(0,1,0),d); g.position.copy(p).addScaledVector(d,-diem_*g.scale.x); return g; };
/** đưa cán đồ tới chỗ G (thế giới): chỗ đặt cổ tay để bàn tay ôm cán từ phía sau */
const TAYCAN=(h,G)=>{ const d=G.clone().sub(h.position); d.y=0; d.normalize(); return G.clone().addScaledVector(d,-.045*h.userData.k0/.9); };
/** hai tay bưng đồ bề ngang 2r ở (y,z) trước ngực (đơn vị người) */
const TAYBE=(h,r,y,z,kx=0)=>{ const s=h.userData.k0,w=(r+.062*s)/s; return tt([-w+kx,y,z],[w+kx,y,z]); };
/** đặt đồ giữa hai bàn tay: dy hạ đáy đồ xuống so với tay */
const DATBE=(h,g,dy=0,ry=0,tr=0)=>{ h.updateWorldMatrix(true,true); const a=tayCua(h,0),b=tayCua(h,1),r=h.rotation.y; g.position.copy(a).add(b).multiplyScalar(.5).add(V(Math.sin(r)*tr,dy,Math.cos(r)*tr)); g.rotation.set(0,r+ry,0); return g; };
const DI=(t,T0,x0,x1,v)=>x0+(x1-x0)*cl((t-T0)*v/Math.abs(x1-x0));
/** hai đầu khung tối lại */
const TOIGOC=(x,o,k,y0=0,y1=.5)=>{ if(k<=0)return; const g=x.createLinearGradient(0,o.H*y0,0,o.H*y1); g.addColorStop(0,`rgba(8,5,18,${k})`); g.addColorStop(1,'rgba(8,5,18,0)'); x.fillStyle=g; x.fillRect(0,0,o.W,o.H); };
/** khuỷu chỉ xuống và ra ngoài khi tay với đồ trên bàn */
const KHUYU=[V(-.9,-.8,-.35),V(.9,-.8,-.35)];
/** điện thoại trong tay phải của anh Hai (h): màn hình hướng về mặt */
const DIENTHOAI=(sc,h,i=1)=>{ const g=XG.dienThoai(.17,.32); g.userData.ten='điệnthoại'; sc.add(g); const l=am(sc,0,1,0,.025,1.3,'#a8d8ff'); return (nghieng=-.62,ry=0)=>{ h.updateWorldMatrix(true,true); const p=tayCua(h,i),r=h.rotation.y; g.position.copy(p).add(V(Math.sin(r)*.050,.13,Math.cos(r)*.050)); g.rotation.order='YXZ'; g.rotation.set(nghieng,r+PI+ry,0); l.position.copy(g.position).add(V(-Math.sin(r)*.10,.12,-Math.cos(r)*.10)); return g; }; };
/** ghế đẩu gỗ cao c */
const GHEDAU=(sc,x,z,c=.5)=>{ const g=new THREE.Group(),m=std('#a8693c'),m2=std('#8a5230'); g.userData.ten='ghếđẩu'; const a=outlined(new THREE.CylinderGeometry(.19,.185,.045,30),m,.006); a.position.y=c-.0225; g.add(a); for(let i=0;i<4;i++){ const q=PI/4+i*PI/2,l=outlined(new THREE.CylinderGeometry(.018,.020,c-.045,10),m2,.005); l.position.set(Math.sin(q)*.145,(c-.045)/2,Math.cos(q)*.145); l.rotation.set(Math.cos(q)*.07,0,-Math.sin(q)*.07); g.add(l); } g.position.set(x,0,z); sc.add(g); return g; };

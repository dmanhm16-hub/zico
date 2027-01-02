// ==== TẬP 37: QUẦY ĐỒ THẤT LẠC ====
import { nhanAo } from '../src/kho-nhan-vat.js'; import { hinhCuoi } from '../src/hinh-cuoi.js';
import * as CC from '../src/chung-cu.js';
import * as XG from '../src/xom-gia.js';
import * as XB from '../src/xe-buyt.js';
import * as DC from '../src/do-choi.js';
import * as TD from '../src/tiem-do-choi.js';
import * as NG_ from '../src/nha-ga.js';
for(const k in Z)delete Z[k];
const GD=0;
const a0=(n,j=0)=>GIONG[n-1].loi[j]?.a??0, a1=(n,j=0)=>GIONG[n-1].loi[j]?.het??0, D37=n=>GIONG[n-1].dur;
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
/** ngồi: mông ở mặt ghế cao c (kể từ cao độ y0) */
const NGOI=(h,x,z,ry,c=.42,y0=0)=>{ ngoiGhe(h,x,z,ry,c+.02); h.position.y+=y0; h.userData.y0=y0; h.userData.koBong=1; return h; };
/** tay chạm đúng bề mặt */
const CHAM=(h,P,d,kieu='chi',he=.006)=>{ const s=h.userData.k0||h.scale.x,D=V(...d).normalize(),l=(kieu==='chi'?.098:kieu==='nam'?.074:.060)*s+he; return {h:V(...P).addScaledVector(D,-l),n:D.clone().applyAxisAngle(V(0,1,0),-h.rotation.y)}; };
const NHIN=(h,P,k=1)=>{ const a=Math.atan2(P[0]-h.position.x,P[2]-h.position.z)-h.rotation.y,q=Math.atan2(Math.sin(a),Math.cos(a)),y=P[1]-h.position.y-1.69*(h.userData.k0||.86)/.86,dx=Math.hypot(P[0]-h.position.x,P[2]-h.position.z); return [Math.max(-1,Math.min(1,q*1.1))*k,Math.max(-1,Math.min(1,y/Math.max(.4,dx)*1.3))*k]; };
const phu=(x,o,mau,k=1,op='multiply')=>{ if(k<=0)return; x.save(); x.globalCompositeOperation=op; x.globalAlpha=k; x.fillStyle=mau; x.fillRect(0,0,o.W,o.H); x.restore(); };
// ---- ÁNH SÁNG TẬP 37
const TOP=NG_.TOP;
const NEN37={top:'#3f8fe0',mid:'#9fd0f4',low:'#ffeecb',cloud:'#ffffff',fog:'#f4e2c0',fogD:.010};
const LUC37={
  sang:{...NEN37,key:'#ffe2a6',keyI:3.3,hemi:'#dfeaff',ground:'#b08a5c',hemiI:1.25,nang:[-4.2,7.4,5.4]},      // nắng sớm xiên qua vòm kính
  trua:{...NEN37,key:'#fff2d2',keyI:2.6,hemi:'#e8f2ff',ground:'#b8986c',hemiI:1.12,nang:[2.4,8.6,4.6]},       // trưa nắng gắt
  chieu:{...NEN37,top:'#4a7fd0',mid:'#ffc07c',low:'#ffd99c',fog:'#ffd09a',fogD:.013,key:'#ffc476',keyI:3.3,hemi:'#ffdcc0',ground:'#a0704a',hemiI:1.18,nang:[-5.6,5.4,4.8]},
  toi:{...NEN37,top:'#3a5a9a',mid:'#8a98c0',low:'#d8b8a0',fog:'#a89ab0',fogD:.016,key:'#ffd8b0',keyI:2.0,hemi:'#b8c0e4',ground:'#7a6470',hemiI:1.10,nang:[-3.0,8.0,3.6]},   // biển người, trời sầm lại
  dem:{top:'#070b2a',mid:'#1b2458',low:'#3a4480',cloud:'#3a4068',fog:'#232a56',fogD:.014,key:'#a8b8ff',keyI:1.15,hemi:'#8f9ce0',ground:'#4a3c50',hemiI:.95,nang:[-3.4,7.0,4.0]},
  hem:{top:'#1c2a68',mid:'#6a5a98',low:'#f0a070',cloud:'#8a78a8',fog:'#5a4a78',fogD:.014,key:'#ffb878',keyI:2.0,hemi:'#b8b0ea',ground:'#7a5c5c',hemiI:1.25,nang:[-3.6,5.0,5.0]},   // chiều tàn cuối hẻm
  mua:{top:'#0a1230',mid:'#1c2a58',low:'#34487c',cloud:'#2c3a64',fog:'#1e2c56',fogD:.030,key:'#9fb8f0',keyI:1.5,hemi:'#7f98d8',ground:'#2c3658',hemiI:.95,nang:[-3.0,7.0,5.0]},
  bui:{...NEN37,top:'#39405e',mid:'#6a6a80',low:'#a89a8c',fog:'#6a6270',fogD:.030,key:'#ffe0b0',keyI:1.7,hemi:'#9aa0b8',ground:'#4f4640',hemiI:.72,nang:[3.4,6.0,3.4]},
};
const SANG37=(sc,l='sang',b=8)=>L.nang(sc,LUC37[l],{bong:b});
/** NHÀ GA + QUẦY. o: {l, b, ga:{…}|0, q:{…}|0, den} → {g: userData nhà ga, Q: userData quầy, up(t,{lat,tia})} */
const GA37=(sc,o={})=>{ SANG37(sc,o.l||'sang',o.b||8); const R={}; if(o.ga!==0){ R.N=NG_.nhaGa(sc,{dem:o.l==='dem'?1:0,...(o.ga||{})}); R.g=R.N.userData; } if(o.q!==0){ const q=NG_.quay(o.q||{}); sc.add(q); R.Q=q.userData; R.ld=am(sc,R.Q.den.x,2.35,.95,o.den??2.4,4.6,'#ffd9a0'); R.ld.decay=1; R.lt=am(sc,0,2.5,-1.3,o.tr??2.0,4.2,'#ffdcae'); R.lt.decay=1; } R.up=(t,p={})=>{ R.g?.tia?.(t,p.tia??1); R.g?.bang?.userData.lat(t,p.lat??0); }; return R; };
const bs=(sc,x,z,ry)=>m5(sc,'baSen',x,z,ry,'bàSen'), od=(sc,x,z,ry)=>m5(sc,'ongDoi',x,z,ry,'ôngĐợi'), odx=(sc,x,z,ry)=>m5(sc,'ongDoiXi',x,z,ry,'ôngĐợiXi');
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

const odv=(sc,x,z,ry,non=0)=>{ const h=m5(sc,'ongDoiVe',x,z,ry,'ôngĐợi'); if(non){ const n=NG_.nonNi(); n.position.set(0,.285,-.005); n.rotation.x=-.10; h.userData.head.add(n); h.userData.nonNi=n; } return h; };
/** thẻ số 37 đeo cổ vịt */
const THEV=(v,s='37')=>{ const g=new THREE.Group(); g.userData.ten='thẻvịt'; const t=NG_.the(s,1.15,{d:0}); t.position.set(0,.470,.352); t.rotation.x=-.12; g.add(t); for(const q of[-1,1]){ const c=new THREE.CatmullRomCurve3([V(q*.098,.600,.215),V(q*.085,.570,.300),V(q*.045,.520,.345),V(0,.468,.358)]); g.add(new THREE.Mesh(new THREE.TubeGeometry(c,18,.0042,6),std('#a8322e'))); } v.userData.bob.add(g); v.userData.the37=g; return g; };
/** vịt ngồi trong ngăn 37 */
const VITNGAN=(sc,k=.90,the=1)=>{ const n=NG_.NGANVIT,v=V34(sc,n.x,n.z-.02,0,k); cao(sc,v,n.y); if(the)THEV(v); v.userData.koBong=1; return v; };
/** túi cói trong tay i của bà, đi theo tay */
const TUIC=(sc,h,i=0)=>{ const g=NG_.tuiCoi(); sc.add(g); return (lx=0)=>{ h.updateWorldMatrix(true,true); const p=tayCua(h,i); g.position.copy(p).add(V(0,-.045,0)); g.rotation.set(0,h.rotation.y,0); return g; }; };
/** cú quất máy: k lớn ngay sau mốc cắt rồi tắt */
const QUAT=(t,T,w=.16)=>{ const u=t-T; return u<0?0:Math.exp(-u/w*2.2); };
const TAYQ=[V(-.9,-.8,-.35),V(.9,-.8,-.35)];
/** đặt hai tay xoè trên mặt quầy: x1,x2 thế giới, z */
const TREN=(x1,x2,z,z2)=>[V(x1,TOP+.055,z),V(x2,TOP+.055,z2??z)];
const KHOILY=(sc,x,z,y=TOP+.24)=>TD.khoiLy(sc,x,y,z);

/** đốm tối mờ viền (nền cho nét phấn) */
let toi_; const anhToi=()=>{ if(toi_)return toi_; const c=document.createElement('canvas'); c.width=c.height=256; const x=c.getContext('2d'),g=x.createRadialGradient(128,128,20,128,128,126); g.addColorStop(0,'rgba(24,16,40,.92)'); g.addColorStop(.6,'rgba(24,16,40,.72)'); g.addColorStop(1,'rgba(24,16,40,0)'); x.fillStyle=g; x.fillRect(0,0,256,256); toi_=new THREE.CanvasTexture(c); return toi_; };

// ---- CHỈNH KHUNG: CANH37[cảnh]=(t)=>[dời máy sang phải (m), lên (m), cộng thêm góc nhìn (độ)]
globalThis.CUR37=0; const len_=(a,b,t)=>nho(a,b,t);
const CANH37={ 13:t=>[0,0,5*len_(.9,1.4,t)], 12:t=>[t>1.02?.03:0,0,t>1.02?7:0], 3:t=>[t<1.25?-.10:0,0,t<1.25?3:0], 18:t=>[t>1.45?.26:0,0,t>1.45?2:0], 21:t=>[.03*len_(2.6,3.6,t),0,5*len_(2.6,3.6,t)], 14:t=>t<.9?[-.09,0,3]:[0,0,4], 19:t=>[.10*t/4.8,0,3+5*t/4.8], 20:t=>t>a0(20)-.10?[.03,0,16]:t>1.28?[-.05,0,7]:[0,0,0], 22:t=>[t>a0(22,1)-.25?.09*len_(3,6.5,t):0,0,t>a0(22,1)-.25?2:0], 23:t=>[t<4.2?.18*len_(1.9,2.9,t):0,0,0], 24:t=>[t>3.45?-.24*len_(4.2,5.8,t):0,0,0], 25:t=>[t<.85?.10:0,0,t<.85?11:0], 27:t=>[t>a0(27,3)-.28?-.05:0,0,t>a0(27,3)-.28?9:0], 28:t=>[0,0,t>.62?5:0], 29:t=>[0,0,t<.5?0:t<1.5?3:t<a0(29,2)-.14?9:4],
 30:t=>[t<1.5?-.16*(1-len_(1.1,1.5,t)):0,0,4], 31:t=>[0,0,t<1.35?6:t>a0(31,1)+.55?9:0], 32:t=>[t>1.72?.07:0,0,t>1.72?11:7], 34:t=>[0,0,t>2.45?6*len_(2.6,4.4,t):0], 38:t=>[0,0,t>2.5?5:0], 39:t=>{ const q=t<a0(39)-.30; return [q?.05:0,0,q?3:5]; }, 40:t=>[0,0,t<1.75?4:t>=6.05?8:0], 43:t=>[0,0,9*(1-len_(0,2.6,t))], 44:t=>[0,0,t>.72&&t<a0(44,1)-.42?5:0], 45:t=>[t>1.98?-.14:0,0,t>1.98?8:t>1.28?4:0], 10:t=>[t>.98?.12:0,0,t>.98?2:0] };
const DM37=(c,t,p,l,o={})=>{ const q=CANH37[CUR37]?.(t); if(!q)return datMay(c,t,p,l,o); const d=V(l[0]-p[0],0,l[2]-p[2]).normalize(),x=-d.z*q[0],z=d.x*q[0]; return datMay(c,t,[p[0]+x,p[1]+q[1],p[2]+z],[l[0]+x,l[1]+q[1],l[2]+z],{...o,fov:(o.fov||c.fov)+q[2]}); };
/** nước mắt: LE bản cũ nổi cách má vài phân, nhìn nghiêng thấy lơ lửng; bản này dò tia cho ôm đúng mặt má */
const LE37=(sc,h)=>{ const m=giot(),L_=[-1,1].map(s=>{ const q=new THREE.Mesh(new THREE.SphereGeometry(.019,18,14),m),v=new THREE.Mesh(new THREE.BufferGeometry(),m); sc.add(q); h.userData.head.add(v); return {q,v,s,Z:null,k:-1}; }); return (t,t0)=>L_.forEach(L=>{ const u=t-t0-(L.s>0?.35:0),k=cl(u/1.1); L.q.visible=u>0; L.v.visible=u>.15; if(u<=0)return; const X=j=>L.s*(.175+.05*j/12),Y=j=>mix(-.085,-.30,j/12); L.Z??=[...Array(13)].map((_,j)=>DA_Z(h,X(j),Y(j))+.004); const y=k*k*12,zt=j=>{ const a=Math.min(11,Math.floor(j)); return mix(L.Z[a],L.Z[a+1],j-a); }; L.q.position.copy(h.userData.head.localToWorld(V(X(y),Y(y),zt(y)+.006))); L.q.scale.set(1,1.25,.6); L.q.quaternion.copy(h.userData.head.getWorldQuaternion(new THREE.Quaternion())); if(y>.3&&Math.abs(y-L.k)>.02){ L.k=y; const P_=[...Array(10)].map((_,i)=>V(X(y*i/9),Y(y*i/9),zt(y*i/9))); L.v.geometry.dispose(); L.v.geometry=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P_),16,.0065,8); } L.v.visible=y>.3; }); };

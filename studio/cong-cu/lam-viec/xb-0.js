// ==== TẬP 35: CHUYẾN XE BUÝT CUỐI ====
import * as CC from '../src/chung-cu.js';
import * as XG from '../src/xom-gia.js';
import * as XB from '../src/xe-buyt.js';
for(const k in Z)delete Z[k];
const KT=XB.KT, GD=KT.gd, HE=KT.gd+.14;   // mặt đường, mặt vỉa hè (mặt sàn xe là 0)
const a0=(n,j=0)=>GIONG[n-1].loi[j]?.a??0, a1=(n,j=0)=>GIONG[n-1].loi[j]?.het??0, D35=n=>GIONG[n-1].dur;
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
const cn=(sc,x,z,ry)=>m5(sc,'chuNam',x,z,ry,'chúNăm'), cnT=(sc,x,z,ry)=>m5(sc,'chuNamTre',x,z,ry,'chúNămTrẻ'), ut=(sc,x,z,ry)=>m5(sc,'chiUt',x,z,ry,'chịÚt'), be=(sc,x,z,ry)=>m5(sc,'beUt',x,z,ry,'béÚt'), vy=(sc,x,z,ry)=>m5(sc,'coVy',x,z,ry,'côVy'), kh=(sc,x,z,ry)=>m5(sc,'anhKhoa',x,z,ry,'anhKhoa'), cmai=(sc,x,z,ry)=>m5(sc,'coMai',x,z,ry,'côMai');
/** ngồi: mông ở mặt ghế cao c (kể từ cao độ y0) */
const NGOI=(h,x,z,ry,c=KT.ghe,y0=0)=>{ ngoiGhe(h,x,z,ry,c+.02); h.position.y+=y0; h.userData.y0=y0; h.userData.koBong=1; return h; };
/** tay chạm đúng bề mặt */
const CHAM=(h,P,d,kieu='chi',he=.006)=>{ const s=h.userData.k0||h.scale.x,D=V(...d).normalize(),l=(kieu==='chi'?.098:kieu==='nam'?.074:.060)*s+he; return {h:V(...P).addScaledVector(D,-l),n:D.clone().applyAxisAngle(V(0,1,0),-h.rotation.y)}; };
const NHIN=(h,P,k=1)=>{ const a=Math.atan2(P[0]-h.position.x,P[2]-h.position.z)-h.rotation.y,q=Math.atan2(Math.sin(a),Math.cos(a)),y=P[1]-h.position.y-1.69*(h.userData.k0||.86)/.86,dx=Math.hypot(P[0]-h.position.x,P[2]-h.position.z); return [Math.max(-1,Math.min(1,q*1.1))*k,Math.max(-1,Math.min(1,y/Math.max(.4,dx)*1.3))*k]; };
const phu=(x,o,mau,k=1,op='multiply')=>{ if(k<=0)return; x.save(); x.globalCompositeOperation=op; x.globalAlpha=k; x.fillStyle=mau; x.fillRect(0,0,o.W,o.H); x.restore(); };
// ---- ÁNH SÁNG
const NEN35={top:'#060a22',mid:'#15214c',low:'#3c4a80',cloud:'#3a4068',fog:'#1b2448',fogD:.016};
const LUC35={
  trong:{...NEN35,key:'#ffe2b4',keyI:1.5,hemi:'#c8cdea',ground:'#5a5468',hemiI:1.15,nang:[1.0,6.5,2.2]},      // trong xe, đèn vàng
  mua:{...NEN35,key:'#a9c0ff',keyI:1.15,hemi:'#7f95d8',ground:'#2c3354',hemiI:1.15,nang:[-4.0,7.0,3.6]},       // ngoài đường đêm mưa
  xua:{...NEN35,top:'#040818',mid:'#101c44',low:'#22336a',fog:'#121c40',fogD:.026,key:'#8fb0ff',keyI:.95,hemi:'#6f88d0',ground:'#20284a',hemiI:1.0,nang:[-3.6,7.0,3.2]},  // mười hai năm trước
  ben:{...NEN35,fogD:.010,key:'#b4c6ff',keyI:1.25,hemi:'#8796d0',ground:'#3a3c58',hemiI:1.15,nang:[-5.0,8.5,4.2]},  // bến xe khuya
};
const NANG=(sc,l='trong',b=7)=>{ const d=L.nang(sc,LUC35[l],{bong:b}); return d; };
// ---- XE
/** đặt xe. Trả U (userData): U.g nhóm */
const XE=(sc,o={})=>{ const g=XB.xeBuyt(o); g.userData.ten='xe'; sc.add(g); return g.userData; };
/** TRẠM CÂY BÀNG trọn bộ: phố, mưa, trạm, cây, quán, xe. o: {mua, uot, seed, quan, tram, cay, l, xe:{}, cayH, k}. trả {U,F,mu,up(t,{xe,s,mua})} */
const TRAM=(sc,o={})=>{ NANG(sc,o.l||'mua',o.b||10); const R={}; if(o.xe!==null){ R.U=XE(sc,o.xe||{}); R.g=R.U.g; } R.F=XB.pho(sc,{seed:2,k:.62,...(o.pho||{})}); if(o.tram!==0){ R.nc=XB.nhaCho({cu:o.cu}); R.nc.position.set(...(o.ncP||[-3.45,HE,.55])); R.nc.userData.ten='trạm'; sc.add(R.nc); } if(o.cay!==0){ R.cb=HN.cayBang(o.cayH||4.4,3); R.cb.position.set(-3.75,HE,-5.3); R.cb.traverse(e=>{ if(e.material?.color&&!e.userData.toi){ e.material=e.material.clone(); e.material.color.multiplyScalar(.72); e.userData.toi=1; } }); sc.add(R.cb); } if(o.quan!==0){ R.q=XB.quanUt(TM); R.q.position.set(...(o.qP||[-5.0,HE,-3.5])); R.q.rotation.y=o.qR??PI/2-.15; R.q.userData.ten='quán'; sc.add(R.q); R.lq=am(sc,-4.3,1.5,-3.3,o.lq??3.2,4.5,'#ffb060'); } R.mu=o.mua===0?null:XB.muaDem(sc,o.muaO||{}); R.up=(t,p={})=>{ R.U?.up(t,p.u); R.F.up(p.s||0); if(R.mu)R.mu(t,p.mua??1,{xe:R.g?{x:R.g.position.x,z:R.g.position.z,ry:R.g.rotation.y,y:0}:undefined,tam:p.tam,pha:p.pha}); }; return R; };
/** TRONG XE đang chạy hoặc đứng: xe đứng yên, phố trôi. */
const TRONGXE=(sc,o={})=>{ NANG(sc,'trong',8); const R={}; R.U=XE(sc,o.xe||{}); R.g=R.U.g; R.F=XB.pho(sc,{seed:o.seed||3,uot:0,cay:0,...(o.pho||{})}); R.mu=o.mua===0?null:XB.muaDem(sc,{n:900}); R.up=(t,p={})=>{ R.U.up(t,p.u); R.F.up(p.s||0); R.mu&&R.mu(t,p.mua??1,{xe:{}}); }; return R; };
/** hộp cơm + khói. HOP(sc,x,y,z,ry,o) → {g,khoi(t,k)} khói bám theo hộp */
const HOP=(sc,x=0,y=0,z=0,ry=0,o={})=>{ const g=XB.hopCom(o); g.position.set(x,y,z); g.rotation.y=ry; g.scale.setScalar(o.s||1); sc.add(g); const k=TM.khoiBay(sc,[[x,y+.26,z]],{n:8,co:.26,cao:o.cao||.85,op:o.op||.30,gio:.10,seed:o.seed||2}); return {g,khoi:(t,q=1)=>k(t,q,[g.position.x,g.position.y+.26*(o.s||1),g.position.z])}; };
/** chỗ ngồi: hàng i (0 sau..2 trước), bên s (-1 cửa, 1 tài), ngồi chính giữa băng đôi */
const NGX=(h,i,s,ry=0,dx=0)=>{ if(h.userData.non){ h.userData.non.visible=false; dx-=.02; } return NGOI(h,s*(KT.cot-.06+dx),KT.hang[i]+.115,ry,KT.ghe+.022); };
/** tài xế ngồi lái: hai tay trên vô lăng */
const LAI=(h)=>{ NGOI(h,KT.lai[0],KT.lai[1]+.06,0,KT.ghe+.03); return h; };
const VL=(ry=0)=>{ const [x,y,z]=KT.volang,c=Math.cos(.62),s_=Math.sin(.62); return [-1,1].map(s=>{ const a=s*1.15+ry,X=Math.sin(a)*.265,Y=Math.cos(a)*.265; return V(x-X*-1*1,y+Y*c,z+Y*s_*1).add(V(0,.02,-.045)); }); };
/** phút gật gù theo xe */
const GATXE=(t,i=0)=>.012*Math.sin(t*5.1+i*1.7)+.008*Math.sin(t*8.3+i);
/** mảnh giấy trên hộp: điểm (x ngang, v dọc mảnh giấy) và pháp tuyến, hộp không xoay */
const GIAYP=(g,x,v)=>{ const p=V(x,.196+.557*v+.006,.118-.83*v); return { p:p.applyAxisAngle(V(0,1,0),g.rotation.y).add(g.position), n:V(0,.83,.557).applyAxisAngle(V(0,1,0),g.rotation.y) }; };
/** tay bưng hộp cơm trước bụng: dùng với BUNGH */
const TAYHOP=(h,y=.92,z=.50)=>TAYBUNG35(h,.245,y,z);
const TAYBUNG35=(h,r,y,z)=>{ const s=h.userData.k0,w=(r+.060*s)/s; return tt([-w,y,z],[w,y,z]); };
const BUNGH=(h,g,d=.09,tr=.0)=>{ h.updateWorldMatrix(true,true); const a=tayCua(h,0),b=tayCua(h,1),r=h.rotation.y; g.position.copy(a).add(b).multiplyScalar(.5).add(V(Math.sin(r)*tr,-d,Math.cos(r)*tr)); g.rotation.set(0,r,0); };
const TAYTHO=(h,i)=>{ const giu=new Set(); h.updateWorldMatrix(true,true); h.userData.an.tay[i].traverse(q=>giu.add(q)); (h.userData.an.tay[i+2])?.traverse(q=>giu.add(q)); h.traverse(q=>{ if(q.isMesh&&!giu.has(q))q.visible=false; }); return h; };

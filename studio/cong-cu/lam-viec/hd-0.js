// ==== TẬP 38: NGỌN ĐÈN NHÁY BA CÁI ====
import { nhanAo } from '../src/kho-nhan-vat.js'; import { hinhCuoi } from '../src/hinh-cuoi.js';
import * as CC from '../src/chung-cu.js';
import * as XG from '../src/xom-gia.js';
import * as XB from '../src/xe-buyt.js';
import * as DC from '../src/do-choi.js';
import * as TD from '../src/tiem-do-choi.js';
import * as NG_ from '../src/nha-ga.js';
for(const k in Z)delete Z[k];
const GD=0;
const a0=(n,j=0)=>GIONG[n-1].loi[j]?.a??0, a1=(n,j=0)=>GIONG[n-1].loi[j]?.het??0, D38=n=>GIONG[n-1].dur;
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
import * as HD from '../src/hai-dang.js'; import { aoPhao, phaoVit } from '../src/kho-nhan-vat.js';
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

/** cú quất máy: k lớn ngay sau mốc cắt rồi tắt */
const QUAT=(t,T,w=.16)=>{ const u=t-T; return u<0?0:Math.exp(-u/w*2.2); };
const TAYQ=[V(-.9,-.8,-.35),V(.9,-.8,-.35)];
/** đốm tối mờ viền (nền cho nét phấn) */
let toi_; const anhToi=()=>{ if(toi_)return toi_; const c=document.createElement('canvas'); c.width=c.height=256; const x=c.getContext('2d'),g=x.createRadialGradient(128,128,20,128,128,126); g.addColorStop(0,'rgba(24,16,40,.92)'); g.addColorStop(.6,'rgba(24,16,40,.72)'); g.addColorStop(1,'rgba(24,16,40,0)'); x.fillStyle=g; x.fillRect(0,0,256,256); toi_=new THREE.CanvasTexture(c); return toi_; };

// ---- CHỈNH KHUNG: CANH38[cảnh]=(t)=>[dời máy sang phải (m), lên (m), cộng thêm góc nhìn (độ)]
globalThis.CUR38=0; const len_=(a,b,t)=>nho(a,b,t);
const CANH38={4:t=>{ const k=nho(1.1,2.3,t); return [-.42*k,0,4*k]; },30:t=>{ const k=nho(1.6,3.4,t); return [.17*k,0,3*k]; },39:t=>t>4.72?[.07,0,2]:null,40:t=>t>7.36?[.17,0,2]:null,12:t=>t<2.66?[0,0,10]:null,33:t=>t<1.5?[.10,0,13]:null};
const DM38=(c,t,p,l,o={})=>{ const q=CANH38[CUR38]?.(t); if(!q)return datMay(c,t,p,l,o); const d=V(l[0]-p[0],0,l[2]-p[2]).normalize(),x=-d.z*q[0],z=d.x*q[0]; return datMay(c,t,[p[0]+x,p[1]+q[1],p[2]+z],[l[0]+x,l[1]+q[1],l[2]+z],{...o,fov:(o.fov||c.fov)+q[2]}); };
const DA_Z=(h,x,y)=>{ const r=new THREE.Raycaster(),hd=h.userData.head,o=hd.localToWorld(V(x,y,1.2)),d=hd.localToWorld(V(x,y,0)).sub(o).normalize(); r.set(o,d); const q=r.intersectObject(hd,true).filter(k=>k.object.visible&&k.object.material?.side!==THREE.BackSide&&!k.object.material?.transparent)[0]; return q?hd.worldToLocal(q.point.clone()).z:.46; };
/** nước mắt: LE bản cũ nổi cách má vài phân, nhìn nghiêng thấy lơ lửng; bản này dò tia cho ôm đúng mặt má */
const LE38=(sc,h,day=-.30)=>{ const m=giot(),L_=[-1,1].map(s=>{ const q=new THREE.Mesh(new THREE.SphereGeometry(.019,18,14),m),v=new THREE.Mesh(new THREE.BufferGeometry(),m); sc.add(q); h.userData.head.add(v); return {q,v,s,Z:null,k:-1}; }); return (t,t0)=>L_.forEach(L=>{ const u=t-t0-(L.s>0?.35:0),k=cl(u/1.1); L.q.visible=u>0; L.v.visible=u>.15; if(u<=0)return; const X=j=>L.s*(.175+.05*j/12),Y=j=>mix(-.085,day,j/12); L.Z??=[...Array(13)].map((_,j)=>DA_Z(h,X(j),Y(j))+.004); const y=k*k*12,zt=j=>{ const a=Math.min(11,Math.floor(j)); return mix(L.Z[a],L.Z[a+1],j-a); }; L.q.position.copy(h.userData.head.localToWorld(V(X(y),Y(y),zt(y)+.006))); L.q.scale.set(1,1.25,.6); L.q.quaternion.copy(h.userData.head.getWorldQuaternion(new THREE.Quaternion())); if(y>.3&&Math.abs(y-L.k)>.02){ L.k=y; const P_=[...Array(10)].map((_,i)=>V(X(y*i/9),Y(y*i/9),zt(y*i/9))); L.v.geometry.dispose(); L.v.geometry=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P_),16,.0065,8); } L.v.visible=y>.3; }); };

// ---- NGƯỜI, NƠI CHỐN TẬP 38
const CAO=HD.CAO, NUT_=V(0,1.048,HD.NUTZ);
const ut=(sc,x,z,ry,k='ongThuc')=>m5(sc,k,x,z,ry,'ôngThức'), sg=(sc,x,z,ry)=>m5(sc,'ongSang',x,z,ry,'ôngSáng'), cho_=(sc,x,z,ry,k=1)=>{ const h=m5(sc,'beChop',x,z,ry,'Chớp'); if(k!==1){ h.scale.multiplyScalar(k); K0(h); } return h; };
const S34=(sc,x=0,z=0,ry=0)=>ten(dat35(sc,SAU,.95,x,z,ry),'ôngSáu');
/** ông Sáng: mắt lúc nào cũng khép */
const PS=(h,t,s={})=>P(h,t,{mouth:'smile',wink:[1,1],seed:6,...s,...(s.level>.02?{mouth:'open'}:{})});
const NS38=(h,t,s={})=>PS(h,t,{...s,level:lv('SG',t)});
/** PHÒNG ĐÈN nhìn ra biển đêm. o: {l:'dem', ph:{…}, song, x:{…KHOI}} → {K, ph, u: userData phòng, N: bệ nút, b: biển, up(t,{k,c,goc})} ; cao=độ cao sàn so mặt biển */
const PHONG=(sc,o={})=>{ const K=HD.KHOI(sc,o.l||'dem',{bong:o.b||5,y:-CAO-1.5,...(o.x||{})}),ph=HD.phongDen(sc,o.ph||{}),u=ph.userData; const R={K,ph,u,N:u.N,b:K.b}; ph.traverse(q=>{ if(q.userData.ten==='kính'){ q.material.clearcoat=0; q.material.roughness=.7; q.material.opacity=.03; if((o.boK||[]).some(i=>Math.abs(q.rotation.y-i/14*TAU)<.01))q.visible=false; } }); R.up=(t,p={})=>{ u.sang(p.k??1,p.c??0,p.goc??t*.5); K.b?.userData.tick(t); K.tr.userData.tick(t); if(K.b)K.b.userData.chop=(p.c??0)*.8; K.tr.userData.loe(p.c??0); }; return R; };
/** đốm đèn bên kia biển (nhìn từ phòng đèn hay ban công): chấm + quầng + vệt trên nước. up(k sáng thường, c chớp) */
const DOMX=(sc,K,x=0,y=-9.4,z=-95,s=1)=>{ const a=HD.quang('#ffe6b0',3.4*s,1),b=HD.quang('#fff3d4',9*s,0,1),p={p:V(x,y,z),c:'#ffe2a6',k:0}; a.position.set(x,y,z); b.position.set(x,y,z); sc.add(a,b); K.b?.userData.den.push(p); return {a,b,p,up(k=1,c=0){ a.material.opacity=Math.min(1,.55*k+c); a.scale.setScalar((2.6*k+7*c+.01)*s); b.material.opacity=.9*c; b.scale.setScalar((6+9*c)*s); p.k=(.5*k+2.2*c); }}; };
/** ngón tay trỏ bấm nút: T mốc các cú bấm; h người; trả điểm đặt cổ tay (thế giới) và độ lún */
const BAM=(h,t,T,{x=0,z=HD.NUTZ,y=1.048,cao=.10,d=[0,-1,.35],ng=.06}={})=>{ let k=0,lui=1; for(const a of T){ const u=t-a; if(u>-ng&&u<ng+.08){ const q=u<0?ez((u+ng)/ng):1-ez((u-.05)/(ng+.03)); if(q>k)k=q; } if(u>-.6&&u<.5)lui=Math.min(lui,.42); } const Y=y-.020*k+cao*lui*(1-k); const c=CHAM(h,[x,Y,z],d,'chi',.004); return {h:c.h,n:c.n,k}; };
/** gốc mặt ghế mây */
const MAY_=HD.MAYC+.06;
/** ba tiếng cạch bật lên cạnh nút */
const CACH=(x,o,T,X=470,Y=560,co=62)=>T.forEach((a,i)=>sfx(x,o,'cạch',X+(i%2?64:-34)+i*6,Y-i*66,a,{co:co+i*5,mau:i===3?'#ff9a6a':'#ffe9b8',d:.55,xoay:(i%2?.10:-.10)}));
/** đèn bão nhỏ cầm tay: gốc ở quai */
const DENB=(sc,I=1.6)=>{ const g=new THREE.Group(); g.userData.ten='đènbão'; const m=std('#c8452f',{roughness:.4}),v=std('#c9962e',{roughness:.35,metalness:.3}); const a=(e,q,y,o=.005)=>{ const k=outlined(e,q,o); k.position.y=y; g.add(k); return k; }; a(new THREE.CylinderGeometry(.070,.078,.055,22),m,-.300); a(new THREE.CylinderGeometry(.052,.070,.030,22),m,-.258); a(new THREE.CylinderGeometry(.034,.060,.055,20),m,-.110); a(new THREE.CylinderGeometry(.020,.030,.024,16),v,-.074); for(const s of[-1,1]){ const c=new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(s*.066,-.290,0),V(s*.094,-.20,0),V(s*.066,-.105,0)]),16,.0065,8); g.add(outlined(c,v,.003)); } g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(-.066,-.112,0),V(-.060,-.03,0),V(0,.0,0),V(.060,-.03,0),V(.066,-.112,0)]),24,.0055,8),v)); const k=new THREE.Mesh(new THREE.CylinderGeometry(.050,.048,.120,22,1,true),new THREE.MeshPhysicalMaterial({color:'#fff2d0',transparent:true,opacity:.22,roughness:.05,clearcoat:1,depthWrite:false,side:THREE.DoubleSide})); k.position.y=-.188; k.renderOrder=5; g.add(k); const l=new THREE.Mesh(new THREE.SphereGeometry(.022,14,12).scale(1,1.7,1),new THREE.MeshBasicMaterial({color:new THREE.Color('#ffd27a').multiplyScalar(1.6),toneMapped:false})); l.position.y=-.195; g.add(l); const q=HD.quang('#ffbe6a',.72,.75); q.position.y=-.19; g.add(q); let L_=null; if(I){ L_=new THREE.PointLight('#ffb765',I,4.6,1.25); L_.position.y=-.16; g.add(L_); } g.userData.den=L_; g.userData.set=(t,k=1)=>{ const f=k*(1+.05*Math.sin(t*13)+.04*Math.sin(t*7.3)); q.material.opacity=.75*f; l.scale.setScalar(.9+.12*f); if(L_)L_.intensity=I*f; }; sc.add(g); return g; };
/** treo đèn bão vào bàn tay i: quai nằm trong nắm tay, đèn rủ thẳng */
const XACH=(h,i,g,lac=0)=>{ const p=tayCua(h,i); g.position.copy(p).add(V(0,-.012,0)); g.rotation.set(lac*.6,h.rotation.y,lac); return g; };
/** cắt khuôn tròn ống nhòm trên khung */
const ONGNHOM=(x,o,k=1)=>{ if(k<=0)return; const W=o.W,H=o.H,r=W*.40*k,dx=W*.085*k,f=Math.acos(dx/r),y=H*.44; x.save(); const ve_=(n)=>{ x.beginPath(); if(n)x.rect(-4,-4,W+8,H+8); x.moveTo(W/2,y+Math.sin(f)*r); x.arc(W/2-dx,y,r,f,TAU-f,false); x.arc(W/2+dx,y,r,PI+f,PI*3-f,false); x.closePath(); }; x.fillStyle='#05060c'; ve_(1); x.fill('evenodd'); x.lineWidth=W*.05; x.strokeStyle='rgba(5,6,12,.55)'; ve_(0); x.stroke(); x.restore(); };

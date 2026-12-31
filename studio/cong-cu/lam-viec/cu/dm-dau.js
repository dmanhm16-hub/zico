// "Để mai!" — phim 12 của kênh Xóm Lá. Tèo cái gì cũng để mai, nên Ngày Mai giận, không thèm tới: ngày thứ bảy lặp lại một trăm lần. Truyện hư cấu.
import * as THREE from 'three';
import { std, outlined } from '../src/character.js';
import { rng } from '../src/world.js';
import { put, P, V, SAU } from './con-do.js';
import { TEO, NA } from './di-tre.js';
import { BATU, BI, khanRan, chen, ngoiGhe } from './chen-com.js';
import * as C from '../src/cho.js';
import * as M from '../src/may-quay.js';
import * as D from '../src/tin-don.js';
import * as L from '../src/lang-que.js';
import * as X from '../src/de-mai.js';
import * as T_ from '../src/troi.js';
import * as HL_ from '../src/hoi-la.js';
import { gayTre, saoChoang, tuaLai, toe } from '../src/doi-nguoi.js';
import { hatCom, giot } from '../src/ti-hon.js';
import { phong } from './khoanh-do.js';
import { MAN, FOLK } from './con-do.js';
import GIONG from './de-mai.giong.json';
import MIENG from './de-mai.mieng.json';
L.vienSang(.40);
const TAU=6.2832, PI=Math.PI, { cl, ez, nay, bui, vongBui, vach, nhan }=C, { quay, vongQuanh, vertigo, datMay, beGio, on }=M, { lang, SANG, TRUA, CHIEU, tiaNang, loe }=L, mix=(a,b,k)=>a+(b-a)*k, sm=(t,a,d)=>ez((t-a)/d);
const LOI=[]; { let a=0; for(const g of GIONG){ for(const r of g.loi)LOI.push([r.v,a+r.a,a+r.het+.05]); a+=g.dur; } }
const ml=t=>MIENG[Math.max(0,Math.round(((film.T0||0)+t)*60))]||0;
const lv=(v,t)=>{ const T=(film.T0||0)+t; if(!LOI.some(([w,a,b])=>v.includes(w)&&T>=a&&T<b))return 0; const e=ml(t); return e>.10?.28+.72*e:0; };
const N=(h,t,v,s={})=>P(h,t,{...s,level:lv(v,t)});
const K0=h=>{ h.userData.k0=h.scale.x; return h; };
const chan=(sc,h,r=.40)=>{ const b=L.bongChan(r); b.userData.tick=()=>{ b.position.x=h.position.x; b.position.z=h.position.z+.02; const y=Math.max(0,h.position.y-(h.userData.san||0)); b.position.y=.012+(h.userData.san||0); b.visible=y<1.2&&h.visible&&Math.abs(h.rotation.x)<.8&&Math.abs(h.rotation.z)<.8&&!h.userData.koBong; b.material.opacity=Math.max(0,1-y*1.1); }; sc.add(b); return h; };
const nguoi=(sc,o,s,x=0,z=0,ry=0)=>chan(sc,K0(put(sc,o,x,0,z,s,ry)),.36*s/.86);
const teo=(sc,x=0,z=0,ry=0)=>nguoi(sc,TEO,.86,x,z,ry);
const batu=(sc,x=0,z=0,ry=0,s=.95)=>nguoi(sc,BATU,s,x,z,ry), bi=(sc,x=0,z=0,ry=0)=>nguoi(sc,BI,.68,x,z,ry), na=(sc,x=0,z=0,ry=0)=>nguoi(sc,NA,.80,x,z,ry), man=(sc,x=0,z=0,ry=0)=>nguoi(sc,MAN,.80,x,z,ry);
const nen=(h,k)=>{ const s=h.userData.k0; h.scale.set(s*(1+k*.55),s*(1-k),s*(1+k*.55)); };
const W3=new THREE.Vector3(), diem=(h,x,y,z,o='head')=>{ h.updateMatrixWorld(true); return (o?h.userData[o]:h).localToWorld(W3.set(x,y,z)).toArray(); };
const lon=(h,x,y,z,a,tr='z')=>{ const c=1.12*h.scale.y; if(tr==='z'){ h.rotation.z=a; h.position.set(x+Math.sin(a)*c,y-Math.cos(a)*c,z); } else { h.rotation.x=a; h.position.set(x,y-Math.cos(a)*c,z-Math.sin(a)*c); } };
const bup=(t,f,b=.10)=>b*Math.abs(Math.sin(t*f*PI)), net2=n=>[...Array(n)].map((_,i)=>i);
const chieu2=(o,p)=>{ const v=new THREE.Vector3(...p).project(o.cam); return [(v.x*.5+.5)*720,(-v.y*.5+.5)*720*o.H/o.W]; };
const chop=(x,o,a,d=.22,mau='#fff')=>{ const k=o.t-a; if(k<0||k>d)return; x.save(); x.globalAlpha=1-k/d; x.fillStyle=mau; x.fillRect(0,0,o.W,o.H); x.restore(); };
const toi=(x,o,k,mau='8,6,18')=>{ if(k<=0)return; const g=x.createRadialGradient(o.W/2,o.H*.46,o.H*.10,o.W/2,o.H*.46,o.H*.60); g.addColorStop(0,`rgba(${mau},${.10*k})`); g.addColorStop(1,`rgba(${mau},${.88*k})`); x.fillStyle=g; x.fillRect(0,0,o.W,o.H); };
const GN={};
/** chùm hạt bắn ra theo quỹ đạo ném. D=[[t0,x,y,z]] */
const ban=(sc,n,geo,mat,{v=3,cao=3,g=7,seed=3,s=1,xoay=1}={})=>{ const r=rng(seed),A=new THREE.InstancedMesh(geo,mat,n),B=new THREE.InstancedMesh(geo,new THREE.MeshBasicMaterial({color:'#20140f',side:THREE.BackSide}),n),o=new THREE.Object3D(),Q=net2(n).map(()=>{ const a=r()*TAU,q=.35+.65*r(); return [Math.cos(a)*q,.45+.55*r(),Math.sin(a)*q,.6+.6*r(),r()*6,r()*.12]; }); A.castShadow=true; A.frustumCulled=B.frustumCulled=false; sc.add(A,B); return (t,p,d=1.4,san=0)=>{ Q.forEach((q,i)=>{ const k=t-q[5],on_=k>0&&k<d; let y=p[1]+cao*q[1]*k-g*.5*k*k; const nam=y<san; if(nam)y=san; o.position.set(p[0]+q[0]*v*Math.min(k,nam?k:9),y,p[2]+q[2]*v*k); o.rotation.set(q[4]+k*9*xoay,q[4]*2+k*6*xoay,k*7*xoay); const S=on_?s*q[3]*Math.min(1,(d-k)*5):1e-4; o.scale.setScalar(S); o.updateMatrix(); A.setMatrixAt(i,o.matrix); o.scale.setScalar(S*1.16); o.updateMatrix(); B.setMatrixAt(i,o.matrix); }); A.instanceMatrix.needsUpdate=B.instanceMatrix.needsUpdate=true; }; };
const GIOTG=new THREE.SphereGeometry(1,14,10), DATG=new THREE.IcosahedronGeometry(1,1);
const nuocBan=(sc,n,o)=>ban(sc,n,GIOTG,std('#a8e8f5',{roughness:.1,emissive:'#6fcbe6',emissiveIntensity:.45}),{xoay:0,...o}), datBan=(sc,n,o)=>ban(sc,n,DATG,std('#a8713f',{roughness:1}),o);
const ONG={...SAU,hat:null,skin:'#e6ac80',shirt:'#8a5f3c'}, ong=(sc,x=0,z=0,ry=0)=>chan(sc,K0(khanRan(put(sc,ONG,x,0,z,.97,ry))));
const LUNG=(k=1)=>V(-.10*k,.98,-.36), { TO8, TO9, TO10, TO11, DEM, RANG }=X;
const vt=(sc,x=0,z=0,k=1,ry=0)=>{ const v=C.vit({}); v.position.set(x,0,z); v.scale.setScalar(k); v.rotation.y=ry; sc.add(v); return v; };
const NHO={ hoa:70, phan:36 }, S2D=(x,o,f)=>{ x.save(); x.scale(o.u,o.u); f(); x.restore(); };
// ---- BỐI CẢNH dùng lại nhiều lần (ngày nào cũng y như ngày nào)
const XOM=m=>({...NHO,m,duong:2.4,cay:[[-3.7,-6.5,5.2,.8],[4.3,-8,5.8,-.9],[-6.8,-13,6,1],[6.6,-15,6.2,-1]],nha:[[-4.6,-10.5,1.25,.5],[5.2,-14,1.25,-.5]],bui:[[-3.0,-4.2,1.0,'#ff5a6e'],[3.2,-5.2,1.1,'#ffd23f'],[-3.6,-8,1.3],[3.8,-10,1.4,'#ff8ab0'],[4.4,-2.4,1.2,'#fff']]});
/** gà trống đứng trên ngọn cây rơm. trả về {g,y} */
const gaRom=(sc,x=0,z=0,s=1.25,ry=0)=>{ const r=T_.cayRom(1.35,1.75),g=HL_.gaTrong(); r.position.set(x,0,z); g.position.set(x,2.50,z); g.scale.setScalar(s); g.rotation.y=ry; sc.add(r,g); return g; };
const gaGay=(g,t,s={})=>{ const e=lv('R',t); g.userData.set(t,{ha:e,vo:e>.3?.6:.1,look:[0,0],...s}); g.scale.set(1.25*(1-.10*e),1.25*(1+.14*e),1.25*(1-.10*e)); };
/** cột có treo lịch */
const cotLich=(sc,x=0,z=0,ry=0,s=.92)=>{ const G=new THREE.Group(); G.position.set(x,0,z); G.rotation.y=ry; const c=X.cot(3.0,.085); G.add(c); const l=X.lichTreo({s}); l.position.set(0,2.55,.13); G.add(l); sc.add(G); return l; };
/** té ngửa vì vỏ chuối. q = giây tính từ lúc trượt, mặt quay về +z */
const te=(h,q,x,z,{lui=.35}={})=>{ const c=1.12*h.scale.y,a=-1.50*ez(cl(q/.40)),y=q<=0?c:Math.max(.36*h.scale.y+.04,c+2.7*q-7.4*q*q); lon(h,x,y,z+lui*Math.min(Math.max(q,0),.58),a,'x'); h.userData.koBong=q>.05; return ez(cl(q/.22)); };
const TE=(k,t)=>({pose:'panic',mood:'shock',chanThan:k>.02?[V(-.17,mix(.09,.34,k),mix(0,.52,k)),V(.17,mix(.09,.52,k),mix(0,.44,k))]:undefined});
/** bảng số "LẦN THỨ / NGÀY THỨ" */
const demSo=(x,o,n,k,{Y=178,nhanh='LẦN THỨ',X0=360,s=1,mau='#d8392b'}={})=>{ if(k<=0)return; const q=nay(cl(k)); x.save(); x.scale(o.u,o.u); x.translate(X0,Y); x.scale(q*s,q*s); x.rotate(-.035); x.fillStyle='rgba(0,0,0,.28)'; x.beginPath(); x.roundRect(-150,-88,300,190,30); x.fill(); x.fillStyle='#20140f'; x.beginPath(); x.roundRect(-152,-98,304,190,32); x.fill(); x.fillStyle=mau; x.beginPath(); x.roundRect(-143,-89,286,172,26); x.fill(); x.textAlign='center'; x.textBaseline='middle'; x.fillStyle='#ffe9b8'; x.font='800 34px Ttl'; x.fillText(nhanh,0,-56); x.fillStyle='#fffaf0'; x.beginPath(); x.roundRect(-124,-32,248,102,16); x.fill(); x.fillStyle='#20140f'; x.font='800 98px Ttl'; x.fillText(String(n),0,24,230); x.restore(); };
/** cần câu vác vai */
const vacCan=(h,n=2)=>{ const g=new THREE.Group(); for(let i=0;i<n;i++){ const c=X.canCau(2.1,i?'#d8ae5a':'#b98438'); c.position.set(.05*i,0,-.03*i); c.rotation.z=-.10*i; g.add(c); } g.position.set(.33,1.02,.30); g.rotation.set(-.62,0,-.10); h.userData.bob.add(g); return g; };
const TAYCAN=()=>V(.33,1.02,.33);
/** chuối cầm tay phải */
const camChuoi=(sc)=>{ const c=X.chuoi(.62); sc.add(c); return (h,vi=.0)=>{ h.updateMatrixWorld(true); const p=h.userData.an.tay[3].getWorldPosition(new THREE.Vector3()); c.position.copy(p); c.position.y+=.06; c.rotation.set(0,h.rotation.y,1.1+vi); c.visible=true; }; };
const thang=(sc,x,z,h=2.6,nga=-.28)=>{ const g=new THREE.Group(); g.position.set(x,0,z); g.rotation.x=nga; for(const s of[-1,1]){ const c=X.cot(h,.035,'#b98a4a'); c.position.x=s*.20; g.add(c); } for(let i=1;i<8;i++){ const c=outlined(new THREE.CylinderGeometry(.022,.022,.42,10),std('#d0a058'),.008); c.rotation.z=PI/2; c.position.y=i*h/8; g.add(c); } sc.add(g); return g; };
const Z3=(x,o,X0,Y0,co=1)=>S2D(x,o,()=>{ x.textAlign='center'; for(let i=0;i<3;i++){ const k=((o.t*.55+i/3)%1); x.globalAlpha=Math.sin(k*PI); x.font=`800 ${(38+44*k)*co}px Ttl`; x.lineWidth=10; x.lineJoin='round'; x.strokeStyle='#20140f'; x.fillStyle='#fff'; const a=X0+70*k*co+14*Math.sin(k*9),b=Y0-150*k*co; x.strokeText('Z',a,b); x.fillText('Z',a,b); } });
// ==== PHIM ====

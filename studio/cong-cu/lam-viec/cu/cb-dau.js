// "Cái bóng nghỉ chơi" — phim 14 của kênh Xóm Lá. Tèo cái gì cũng đổ thừa cho cái bóng, nên cái bóng bỏ đi. Truyện hư cấu.
import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { std, outlined } from '../src/character.js';
import { rng } from '../src/world.js';
import { put, P, V, SAU, MAN, FOLK, cam_den } from './con-do.js';
import { TEO, NA } from './di-tre.js';
import { BATU, BI, khanRan, ban } from './chen-com.js';
import * as C from '../src/cho.js';
import * as M from '../src/may-quay.js';
import * as D from '../src/tin-don.js';
import * as L from '../src/lang-que.js';
import * as X from '../src/de-mai.js';
import * as T_ from '../src/troi.js';
import * as HL_ from '../src/hoi-la.js';
import * as B from '../src/cai-bong.js';
import { tuaLai, saoChoang } from '../src/doi-nguoi.js';
import GIONG from './cai-bong.giong.json';
import MIENG from './cai-bong.mieng.json';
const TAU=6.2832, PI=Math.PI, { cl, ez, nay, bui, vongBui, vach, nhan }=C, { quay, vongQuanh, vertigo, datMay, on }=M, { tiaNang, loe }=L, mix=(a,b,k)=>a+(b-a)*k, sm=(t,a,d)=>ez((t-a)/d);
const LOI=[]; { let a=0; for(const g of GIONG){ for(const r of g.loi)LOI.push([r.v,a+r.a,a+r.het+.05]); a+=g.dur; } }
const ml=t=>MIENG[Math.max(0,Math.round(((film.T0||0)+t)*60))]||0;
const lv=(v,t)=>{ const T=(film.T0||0)+t; if(!LOI.some(([w,a,b])=>v.includes(w)&&T>=a&&T<b))return 0; const e=ml(t); return e>.10?.28+.72*e:0; };
const quac=(t,m)=>t>m&&t<m+.62?(((t-m)*5.2)%1<.62?1:0):0;
const N=(h,t,v,s={})=>P(h,t,{...s,level:lv(v,t)});
const K0=h=>{ h.userData.k0=h.scale.x; return h; };
const chan=(sc,h,r=.40)=>{ const b=L.bongChan(r); b.userData.tick=()=>{ b.position.x=h.position.x; b.position.z=h.position.z+.02; const y=Math.max(0,h.position.y); b.visible=y<1.2&&h.visible&&Math.abs(h.rotation.x)<.8&&Math.abs(h.rotation.z)<.8&&!h.userData.koBong; b.material.opacity=Math.max(0,1-y*1.1); }; sc.add(b); return h; };
const nguoi=(sc,o,s,x=0,z=0,ry=0)=>chan(sc,K0(put(sc,o,x,0,z,s,ry)),.36*s/.86);
/** Tèo KHÔNG CÓ BÓNG: không đổ bóng, không có vệt tối dưới chân */
const teo=(sc,x=0,z=0,ry=0,s=.86)=>{ const h=K0(put(sc,TEO,x,0,z,s,ry)); h.traverse(q=>q.castShadow=false); return h; };
const ONG={...SAU,hat:null,skin:'#e6ac80',shirt:'#8a5f3c'}, ong=(sc,x=0,z=0,ry=0)=>chan(sc,K0(khanRan(put(sc,ONG,x,0,z,.97,ry))));
const batu=(sc,x=0,z=0,ry=0)=>nguoi(sc,BATU,.95,x,z,ry), bi=(sc,x=0,z=0,ry=0)=>nguoi(sc,BI,.68,x,z,ry), na=(sc,x=0,z=0,ry=0)=>nguoi(sc,NA,.80,x,z,ry), man=(sc,x=0,z=0,ry=0)=>nguoi(sc,MAN,.80,x,z,ry);
const vt=(sc,x=0,z=0,k=1,ry=0)=>{ const v=C.vit({}); v.position.set(x,0,z); v.scale.setScalar(k); v.rotation.y=ry; sc.add(v); return v; };
const bong=(sc,x=0,z=0,ry=0,s=.86)=>B.bongNguoi(sc,TEO,s,x,z,ry);
/** Tèo và cái bóng còn dính nhau, làm y như nhau */
const doi=(sc,x=0,z=0,ry=0)=>{ const h=teo(sc,x,z,ry),b=bong(sc,x,z,ry); return {h,b,set:(t,s={},e={})=>{ P(h,t,s); b.set(t,{x:h.position.x,z:h.position.z,ry:h.rotation.y,k:0,mat_:0,dang:{...s,...(e.dang||{})},...e,...(e.dang?{dang:{...s,...e.dang}}:{})}); }}; };
const W3=new THREE.Vector3(), diem=(h,x,y,z,o='head')=>{ h.updateWorldMatrix(true,true); return (o?h.userData[o]:h).localToWorld(W3.set(x,y,z)).toArray(); };
const bup=(t,f,b=.10)=>b*Math.abs(Math.sin(t*f*PI)), net2=n=>[...Array(n)].map((_,i)=>i), W=.722;
const chieu2=(o,p)=>{ const v=new THREE.Vector3(...p).project(o.cam); return [(v.x*.5+.5)*720,(-v.y*.5+.5)*720*o.H/o.W]; };
const chop=(x,o,a,d=.22,mau='#fff')=>{ const k=o.t-a; if(k<0||k>d)return; x.save(); x.globalAlpha=1-k/d; x.fillStyle=mau; x.fillRect(0,0,o.W,o.H); x.restore(); };
const S2D=(x,o,f)=>{ x.save(); x.scale(o.u,o.u); f(); x.restore(); };
const toi=(x,o,k,mau='20,8,50')=>{ if(k<=0)return; const g=x.createRadialGradient(o.W/2,o.H*.44,o.H*.12,o.W/2,o.H*.44,o.H*.62); g.addColorStop(0,`rgba(${mau},${.05*k})`); g.addColorStop(1,`rgba(${mau},${.78*k})`); x.fillStyle=g; x.fillRect(0,0,o.W,o.H); };
/** thước mặt trời: 3 giờ chiều chạy tới lúc lặn (g = 0..1). Thứ giữ người xem đếm giờ cùng Tèo */
const dongHo=(x,o,g,k=1,rung=0)=>S2D(x,o,()=>{ if(k<=0)return; const q=nay(cl(k)); x.translate(360+rung*5*Math.sin(o.t*50),112); x.scale(q,q); x.fillStyle='#20140f'; x.beginPath(); x.roundRect(-236,-50,472,104,52); x.fill(); const e=x.createLinearGradient(-226,0,226,0); e.addColorStop(0,'#5cc0f5'); e.addColorStop(.55,'#ffc04a'); e.addColorStop(.85,'#ff6a4a'); e.addColorStop(1,'#4a2a7a'); x.fillStyle=e; x.beginPath(); x.roundRect(-226,-40,452,84,42); x.fill(); x.strokeStyle='rgba(255,255,255,.55)'; x.lineWidth=5; x.setLineDash([4,14]); x.lineCap='round'; x.beginPath(); const Y=u=>-14+44*u*u; for(let i=0;i<=30;i++){ const u=i/30; x[i?'lineTo':'moveTo'](-180+360*u,Y(u)); } x.stroke(); x.setLineDash([]); const X_=-180+360*g; x.save(); x.beginPath(); x.roundRect(-226,-40,452,84,42); x.clip(); x.translate(X_,Y(g)); x.rotate(o.t*.8); x.fillStyle='#fff3b0'; for(let i=0;i<10;i++){ x.rotate(TAU/10); x.beginPath(); x.moveTo(-7,-28); x.lineTo(0,-42); x.lineTo(7,-28); x.fill(); } x.fillStyle='#ffe14a'; x.strokeStyle='#20140f'; x.lineWidth=5; x.beginPath(); x.arc(0,0,25,0,TAU); x.fill(); x.stroke(); x.restore(); x.font='800 24px Ttl'; x.textAlign='center'; x.fillStyle='#fff'; x.strokeStyle='#20140f'; x.lineWidth=7; x.lineJoin='round'; for(const [s,a] of [['3 GIỜ',-172],['LẶN',184]]){ x.strokeText(s,a,32); x.fillText(s,a,32); } });
/** chữ mồi to ở nửa trên hình */
const chu=(x,o,L_,k,{Y=210,co=92,mau='#ffe14a',xoay=-.04}={})=>S2D(x,o,()=>{ if(k<=0)return; const q=nay(cl(k)); x.translate(360,Y); x.rotate(xoay); x.scale(q,q); x.textAlign='center'; x.lineJoin='round'; L_.forEach((s,i)=>{ x.font=`800 ${co}px Ttl`; const w=x.measureText(s).width,z=Math.min(1,650/w); x.save(); x.translate(0,i*co*1.06); x.scale(z,z); x.lineWidth=co*.26; x.strokeStyle='#20140f'; x.strokeText(s,0,0); x.fillStyle=i%2?'#fff':mau; x.fillText(s,0,0); x.restore(); }); });
// ---- ÁNH SÁNG: hướng nắng quyết định cái bóng ngả về đâu
const nangL=n=>[-n[0]/n[1],-n[2]/n[1]];
const SG={...L.SANG,nang:[-5,8,4]}, LS=[.62,-.50], TR={...L.TRUA,nang:[-5,10,2]}, CH={...L.CHIEU,nang:[-5.6,6.6,4.2]}, LC=[.85,-.64], HO={...T_.HOANG,top:'#5a6fd0',mid:'#ff9f6e',low:'#ffd28a',fog:'#ffbf8a',key:'#ffc07a',keyI:4.0,hemi:'#ffe2d8',hemiI:2.3,nang:[-9,4.2,-4]}, LH=[2.1,.95], DEM=X.DEM;
const XOM=(sc,m=SG,o={})=>L.lang(sc,{hoa:80,phan:36,m,duong:2.6,cay:[[-4.2,-6.8,5.2,.8],[4.4,-8,5.8,-.9],[-7.2,-13,6,1],[6.6,-15,6.2,-1]],nha:[[-4.8,-10.5,1.25,.5],[5.2,-14,1.25,-.5]],bui:[[-3.4,-4.2,1.0,'#ff5a6e'],[3.4,-5.2,1.1,'#ffd23f'],[-3.9,-8,1.3],[3.9,-10,1.4,'#ff8ab0'],[4.6,-2.4,1.2,'#fff'],[-4.6,-1.2,1.1,'#ffd23f']],...o});
const SAN=(sc,m=SG,o={})=>XOM(sc,m,{nha:[[-3.5,-7.2,1.4,.35],[4.6,-10.5,1.25,-.4]],cay:[[3.4,-6.4,5.0,-.8],[-5.6,-5.5,5.6,.8],[2.0,-13,6,.6]],bui:[[1.7,-3.9,1.0,'#ff5a6e'],[3.3,-4.6,1.1,'#ffd23f'],[-4.6,-2.6,1.2,'#ff8ab0'],[4.4,-2.0,1.1,'#fff']],...o});
const matTroi=(sc,x,y,z,r=3,mau='#ffb52e')=>{ const g=new THREE.Group(),m=new THREE.Mesh(new THREE.SphereGeometry(r,40,28),new THREE.MeshBasicMaterial({color:new THREE.Color(mau).multiplyScalar(1.25),fog:false,toneMapped:false})); g.add(m); for(const [k,a] of[[1.35,.28],[1.9,.14],[2.8,.07]]){ const q=new THREE.Mesh(new THREE.CircleGeometry(r*k,48),new THREE.MeshBasicMaterial({color:'#ffd070',transparent:true,opacity:a,fog:false,depthWrite:false})); q.position.z=.2; g.add(q); } g.position.set(x,y,z); sc.add(g); return g; };
/** râu vẽ bậy trên mặt vịt */
const rauVit=v=>{ const g=new THREE.Group(),m=std('#1c1210',{roughness:.6}); for(const s of[-1,1]){ const c=new THREE.CatmullRomCurve3([V(s*.02,0,0),V(s*.09,-.012,0),V(s*.15,.012,-.01),V(s*.185,.055,-.02)]); g.add(new THREE.Mesh(new THREE.TubeGeometry(c,20,.017,10),m)); const e=new THREE.Mesh(new THREE.TorusGeometry(.055,.010,8,30),m); e.position.set(s*.062,.125,-.045); g.add(e); } const n=new THREE.Mesh(new THREE.CylinderGeometry(.006,.006,.05,6),m); n.rotation.z=PI/2; n.position.set(0,.125,-.035); g.add(n); v.userData.dau.add(g); g.position.set(0,-.015,.205); return g; };
const tuongNha=(sc,x=0,z=0,ry=0,w=3.6,h=2.5)=>{ const G=new THREE.Group(),n=Math.round(w/.24); for(let i=0;i<n;i++){ const q=outlined(new THREE.BoxGeometry(.228,h,.07),std(['#b07a46','#a87040','#b98450'][i%3],{roughness:.9}),.007); q.position.set(-w/2+.12+i*.24,h/2,0); q.children[0].receiveShadow=true; G.add(q); } for(const y of[.35,h-.3]){ const q=outlined(new THREE.BoxGeometry(w,.09,.05),std('#7a4f2a'),.007); q.position.set(0,y,.055); G.add(q); } const r=L.tauDua; const m=outlined(new THREE.BoxGeometry(w+.5,.16,.9),std('#d3a452',{roughness:1}),.012); m.position.set(0,h+.06,.18); m.rotation.x=.32; G.add(m); G.position.set(x,0,z); G.rotation.y=ry; sc.add(G); return G; };
const giay=(sc,n=16)=>{ const L_=net2(n).map(i=>{ const g=new THREE.Group(),c=['#e8534a','#3f86c8','#f2c23a','#4fae5a','#8a62c8'][i%5]; const d=new THREE.CapsuleGeometry(.075,.13,6,18); d.rotateX(PI/2); d.scale(1,.24,1); g.add(outlined(d,std(c),.008)); const q=new THREE.Mesh(new THREE.TorusGeometry(.062,.012,8,20,PI),std('#fff4dc')); q.position.set(0,.012,.035); g.add(q); sc.add(g); return g; }); const r=rng(6),A=L_.map(()=>[r()*2-1,r(),r(),r()]); return t=>L_.forEach((g,i)=>{ const [a,b,c,d]=A[i],k=((t*.75+d)%1); g.position.set(Math.sign(a)*(1.75+Math.abs(a)*1.1),.06+2.5*4*k*(1-k)*(.5+.5*b),1.2-c*4+k*1.4); g.rotation.set(t*9*b,t*5,t*7*c); }); };
const chuoiB=(h,mau)=>{ const b=B.banh(mau); b.scale.setScalar(1.15); h.userData.bob.add(b); return b; };
/** cầm vật bằng tay phải/trái, đẩy khỏi mặt */
const cam=(h,vat,i=1,dy=.10,dz=.05)=>{ h.parent.add(vat); return (rx=0,ry=0,rz=0)=>{ h.updateWorldMatrix(true,true); h.userData.an.tay[2+i].getWorldPosition(W3); vat.position.set(W3.x+Math.sin(h.rotation.y)*dz,W3.y+dy,W3.z+Math.cos(h.rotation.y)*dz); vat.rotation.set(rx,ry,rz); }; };
/** vụn bánh dính quanh miệng */
const vun=h=>{ const r=rng(4),m=std('#ffcf7a'),g=new THREE.Group(); for(let i=0;i<9;i++){ const q=new THREE.Mesh(new THREE.IcosahedronGeometry(.013+.008*r(),0),m),a=r()*TAU; q.position.set(Math.cos(a)*(.12+.05*r()),-.20+Math.sin(a)*.075,.47-.02*r()); g.add(q); } h.userData.head.add(g); return g; };
const denTay=(h,s=1)=>cam_den(h,3,s);
/** nhiều cặp mắt mở ra trong bóng râm */
const matDat=(sc,x,z,s=1,ry=0)=>{ const cv=document.createElement('canvas'); cv.width=256; cv.height=160; const c=cv.getContext('2d'),t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.SRGBColorSpace; const m=new THREE.Mesh(new THREE.PlaneGeometry(.62*s,.39*s),new THREE.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,toneMapped:false,polygonOffset:true,polygonOffsetFactor:-6})); m.rotation.set(-PI/2,0,ry); m.position.set(x,.035,z); m.renderOrder=8; sc.add(m); let cu=''; m.userData.set=(k,lx=0,ly=0,cuoi=0)=>{ const q=[k.toFixed(2),lx.toFixed(2),ly.toFixed(2),cuoi].join(); if(q===cu)return; cu=q; c.clearRect(0,0,256,160); if(k>.03)for(const a of[-1,1]){ c.save(); c.translate(128+a*56,70); c.shadowColor='rgba(255,236,170,.8)'; c.shadowBlur=12; c.fillStyle='#fff6d6'; c.beginPath(); c.ellipse(0,0,38,42*k,0,0,TAU); c.fill(); c.shadowBlur=0; c.clip(); c.fillStyle='#1c1440'; c.beginPath(); c.arc(lx*14,-ly*12,18,0,TAU); c.fill(); c.fillStyle='#fff'; c.beginPath(); c.arc(lx*14-6,-ly*12-7,5,0,TAU); c.fill(); c.restore(); } if(cuoi&&k>.5){ c.strokeStyle='#fff6d6'; c.lineWidth=9; c.lineCap='round'; c.beginPath(); c.moveTo(94,124); c.quadraticCurveTo(128,152,162,124); c.stroke(); } t.needsUpdate=true; }; return m; };
// ==== PHIM ====

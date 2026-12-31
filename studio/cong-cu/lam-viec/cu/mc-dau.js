// "Đám mây đi lạc" — phim 17 của kênh Xóm Lá. Trời nắng chang chang mà mưa đúng một mình Tèo, vì có đám mây con đi lạc bám theo. Truyện hư cấu.
import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { std, outlined } from '../src/character.js';
import { rng, lamp } from '../src/world.js';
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
import * as R from '../src/remote.js';
import { toe, oc, saoChoang } from '../src/doi-nguoi.js';
import { giayMau, phong } from './khoanh-do.js';
import * as Y from '../src/may-con.js';
import { matNuoc, vatGiot, uotNguoi } from '../src/nuoc-that.js';
import * as CN from '../src/cho-noi.js';
import GIONG from './may-con.giong.json';
import MIENG from './may-con.mieng.json';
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
const SG={...L.SANG,top:'#1a69cf',mid:'#62b4f0',low:'#d6ecf0',fog:'#c3e2ee',fogD:.0065,key:'#ffe3ac',keyI:4.5,hemi:'#b9d6ff',ground:'#8c8650',hemiI:1.42,nang:[-6,6.6,4.6]}, LS=[.62,-.50], TR={...L.TRUA,top:'#1a6fd6',mid:'#66b9f2',low:'#d8edf0',fog:'#c6e4ee',fogD:.0065,key:'#ffe8ba',keyI:4.4,hemi:'#bcd8ff',ground:'#8c8650',hemiI:1.42,nang:[-5.5,8,3.6]}, CH={...L.CHIEU,nang:[-5.6,6.6,4.2]}, LC=[.85,-.64], HO={...T_.HOANG,top:'#5a6fd0',mid:'#ff9f6e',low:'#ffd28a',fog:'#ffbf8a',key:'#ffc07a',keyI:4.0,hemi:'#ffe2d8',hemiI:2.3,nang:[-9,4.2,-4]}, LH=[2.1,.95], DEM=X.DEM;
const XOM=(sc,m=SG,o={})=>{ const s=L.lang(sc,{hoa:80,phan:36,m,duong:2.6,cay:[[-4.2,-6.8,5.2,.8],[4.4,-8,5.8,-.9],[-7.2,-13,6,1],[6.6,-15,6.2,-1]],nha:[[-4.8,-10.5,1.25,.5],[5.2,-14,1.25,-.5]],bui:[[-3.4,-4.2,1.0,'#ff5a6e'],[3.4,-5.2,1.1,'#ffd23f'],[-3.9,-8,1.3],[3.9,-10,1.4,'#ff8ab0'],[4.6,-2.4,1.2,'#fff'],[-4.6,-1.2,1.1,'#ffd23f']],...o}); chatLieu(sc,m===MUA_?1:0); return s; };
/** thớ gỗ cho ván, mặt đất gồ ghề, đá cuội rải lề đường. uot: gỗ thấm nước */
const chatLieu=(sc,uot=0)=>{ const r=rng(31),M=new Map(); sc.traverse(q=>{ const m=q.material,g=q.geometry; if(!q.isMesh||!m?.isMeshStandardMaterial)return; if(g.type==='BoxGeometry'&&g.parameters.height>=.95&&!m.map){ let c=M.get(m); if(!c){ c=m.clone(); c.defines={...(m.defines||{}),GO4:''}; c.roughness=uot?.34:.72; if(uot)c.color.multiplyScalar(.72); else c.color.multiplyScalar(1.22); M.set(m,c); } q.material=c; } else if(g.type==='PlaneGeometry'&&g.parameters.width===130&&q.receiveShadow){ m.defines={...(m.defines||{}),DAT4:''}; const k=m.customProgramCacheKey; m.customProgramCacheKey=()=>k.call(m)+'D4'; } });
  const n=70,da=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,2),new THREE.MeshStandardMaterial({color:'#fff',roughness:.85}),n),o=new THREE.Object3D(),c=new THREE.Color(); for(let i=0;i<n;i++){ const s=r()<.5?-1:1,x=s*(.95+1.1*r()),z=3.2-8*r(),k=.022+.055*r()*r(); o.position.set(x,k*.25,z); o.rotation.set(r()*.5,r()*6,r()*.5); o.scale.set(k*(1.1+.7*r()),k*.68,k*(1+.5*r())); o.updateMatrix(); da.setMatrixAt(i,o.matrix); c.set(['#b79a78','#9c8b7a','#c9b08c','#87786c'][i%4]).multiplyScalar(uot?.62:1); da.setColorAt(i,c); } da.castShadow=da.receiveShadow=true; sc.add(da); };
/** thớ gỗ cho buồng: vách đứng, sàn chạy dọc */
const goBuong=sc=>{ const cv=document.createElement('canvas'); cv.width=128; cv.height=1024; const x=cv.getContext('2d'),r=rng(77); x.fillStyle='#fff'; x.fillRect(0,0,128,1024); for(let i=0;i<520;i++){ const X=r()*128,Y=r()*1024,l=120+r()*500; x.strokeStyle=`rgba(${70+r()*40|0},${38+r()*22|0},14,${.05+r()*.15})`; x.lineWidth=.6+r()*1.8; const a=(r()-.5)*8; for(const o of[0,-1024]){ x.beginPath(); x.moveTo(X,Y+o); x.bezierCurveTo(X+a,Y+o+l*.3,X-a,Y+o+l*.7,X+a*.4,Y+o+l); x.stroke(); } } for(let i=0;i<5;i++){ const X=20+r()*88,Y=r()*1024; for(let k=7;k>0;k--){ x.strokeStyle=`rgba(80,40,14,${.10+.05*(7-k)})`; x.beginPath(); x.ellipse(X,Y,k*1.6,k*4,0,0,7); x.stroke(); } } x.fillStyle='rgba(40,18,6,.55)'; x.fillRect(0,0,3,1024); x.fillRect(125,0,3,1024);
  const T0=new THREE.CanvasTexture(cv); T0.colorSpace=THREE.SRGBColorSpace; T0.wrapS=T0.wrapT=THREE.RepeatWrapping; T0.anisotropy=8; sc.traverse(q=>{ const g=q.geometry,m=q.material; if(!q.isMesh||!m?.isMeshStandardMaterial||m.map||!g?.parameters)return; const {width:w,height:h,depth:d}=g.parameters; if(!(d&&(h>.9&&w<.5||d>3&&w<.6)))return; const c=m.clone(); c.onBeforeCompile=m.onBeforeCompile; const t=T0.clone(); t.offset.set(0,r()); t.repeat.set(1,h>.9?.45:1); c.map=t; c.bumpMap=t; c.bumpScale=1.6; c.roughness=.58; c.color.multiplyScalar(1.12); q.material=c; }); };
/** ba góc xóm khác nhau, để cảnh không lặp lại hai cái chòi */
const G2={nha:[[4.3,-8.2,1.35,-.5]],cay:[[-3.3,-5.6,5.4,.8],[-5.4,-9.5,6.0,1],[2.2,-14,6,-.5]],bui:[[-2.6,-3.8,1.2,'#ff8ab0'],[-4.2,-5.4,1.3],[3.0,-3.6,1.0,'#ffd23f']]}, G3={nha:[[-6.8,-17,1.2,.5]],cay:[[4.6,-9,5.8,-.9],[-4.4,-12,6,.8],[6.4,-14,6.2,-1],[1.9,-20,6,.5]],bui:[[3.2,-4.4,1.2,'#ff5a6e'],[-3.2,-5.0,1.1,'#ffd23f'],[4.6,-6.4,1.4],[-5.0,-8,1.4]]};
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
const nhoGiot=(sc,h,n=14)=>{ uotNguoi(h); const m=vatGiot(),r=rng(7),L_=net2(n).map(()=>{ const g=new THREE.SphereGeometry(.0115,16,12); g.scale(1,1.7,1); const q=new THREE.Mesh(g,m); sc.add(q); return [q,r()*TAU,.24+.16*r(),r(),.8+1.1*r()]; }); return t=>{ const s=h.scale.x; L_.forEach(([q,a,d,p,y])=>{ const k=((t*1.15+p)%1); q.visible=h.visible&&h.position.y>-.3; q.position.set(h.position.x+Math.cos(a)*d*s*1.1,h.position.y+(y*(1-k*k)+.02)*s,h.position.z+Math.sin(a)*d*s*1.1); q.scale.set(1,1+.9*k,1); }); }; };
/** ôm nồi cơm trước bụng */
const omNoi=(h,day=1,s=1.15)=>{ const n=G.noiCom(day); n.scale.setScalar(s); n.position.set(0,.66,.66); h.userData.bob.add(n); return n; }, TAYNOI=[V(-.42,.90,.62),V(.42,.90,.62)];
const NG=.42, ngoiDat=(h,x,z,ry=0,k=1)=>{ h.userData.ngoi=NG*k; h.position.set(x,-NG*h.scale.y*k,z); h.rotation.y=ry; return h; };
const LIN=(o,s,a,X,Y,co,mau)=>{ if(o.t>a)nhan(o.x_,o.u,s,X,Y,(o.t-a)/.35,{co,mau}); };
const ngoiGhe=(h,x,z,ry,cao)=>ngoiDat(h,x,z,ry,1-cao/h.scale.y/.42);
/** đặt remote: đầu tia hướng dir, mặt nút hướng mat (toạ độ thế giới) */
const mX=new THREE.Vector3(), mY=new THREE.Vector3(), mZ=new THREE.Vector3(), mB=new THREE.Matrix4();
const chia=(r,p,dir,mat)=>{ mY.set(...dir).normalize(); mZ.set(...mat).addScaledVector(mY,-mY.dot(mZ.set(...mat))).normalize(); mX.crossVectors(mY,mZ); r.quaternion.setFromRotationMatrix(mB.makeBasis(mX,mY,mZ)); r.position.set(...p); r.updateMatrixWorld(true); };
const rem=(sc,s=.62)=>{ const r=R.remote(s); sc.add(r); return r; };
/** nhân vật cầm remote bằng tay i (1 phải), tay kia bấm nút; dir/mat theo hướng người */
const cr=(h,r,i=1)=>(t,s,{dir=[0,.35,.94],mat=[0,1,0],nut=-1,k=0,vai,xa=.26,cach=.115,set={}}={})=>{ const go=z=>vai?N(h,t,vai,z):P(h,t,z), a=h.rotation.y,q=v=>[v[0]*Math.cos(a)+v[2]*Math.sin(a),v[1],-v[0]*Math.sin(a)+v[2]*Math.cos(a)], sc_=r.scale.x; go(s); h.updateWorldMatrix(true,true); h.userData.an.tay[2+i].getWorldPosition(W3); chia(r,[W3.x,W3.y,W3.z],q(dir),q(mat)); r.position.addScaledVector(mY,xa*sc_).addScaledVector(mZ,cach); r.updateMatrixWorld(true); const N4=[0,0,0,0]; if(nut>=0&&nut<4)N4[nut]=k; r.userData.set({nhan:N4,led:k,...set}); if(nut>=0){ const p=r.localToWorld(r.userData.nut[nut].clone()).addScaledVector(mZ,.03+.11*(1-k)); go({...s,hands:i?[p,null]:[null,p],tayThan:s.tayThan&&(i?[null,s.tayThan[1]]:[s.tayThan[0],null])}); } };
const an=(t,a,d=.10)=>t<a-d?0:t<a?ez((t-a+d)/d):Math.max(0,1-(t-a-.10)/.14);   // nhịp ấn nút: chạm đáy lúc a
const LOA=s=>(x,o,X,Y,k,co=90,z=-.08)=>nhan(x,o.u,s,X,Y,k,{co,xoay:z,mau:'#d8392b'});
const quacChu=(x,o,L0)=>{ const L_=L0.map(([a,X,Y,co=86,s='QUẠC!',z=-.08])=>{ const w=co*(.36*s.length+.62)*1.09+16; return [a,Math.max(w,Math.min(720-w,X)),Y,co,s,z,w,co*1.0]; }),song=(i)=>{ const q=o.t-L_[i][0]; return q>0&&q<1.0; },cham=(p,q)=>Math.abs(p[1]-q[1])<(p[6]+q[6])*.90&&Math.abs(p[2]-q[2])<(p[7]+q[7])*.90; L_.forEach(([a,X,Y,co,s,z],i)=>{ if(L_.some((p,j)=>j!==i&&song(j)&&cham(p,L_[i])&&(p[3]>co*1.3||(p[0]>a&&co<=p[3]*1.3))))return; const q=o.t-a; if(q>0&&q<1.0){ x.save(); x.globalAlpha=cl((1.0-q)/.2); nhan(x,o.u,s,X,Y,q/.32,{co,xoay:z,mau:'#e2571a'}); x.restore(); } }); };
/** bong bóng thoại rỗng: vịt há mỏ mà không có tiếng */
const cam3=(x,o,X,Y,k,s='…',duoi=1)=>{ if(k<=0)return; const q=nay(cl(k)); S2D(x,o,()=>{ x.translate(X,Y); x.scale(q,q); x.lineJoin='round'; for(const [d,c] of[[9,'#20140f'],[0,'#fff']]){ x.fillStyle=c; x.beginPath(); x.ellipse(0,0,104+d,66+d,0,0,TAU); x.fill(); x.beginPath(); x.moveTo(-26*duoi-d,48); x.lineTo(-74*duoi,112+d*1.6); x.lineTo(16*duoi+d,58); x.fill(); } x.fillStyle='#9a8f96'; x.font='800 96px Ttl'; x.textAlign='center'; x.textBaseline='middle'; x.fillText(s,0,s==='…'?-20:6); }); };
// ==== PHIM ====
/** Tèo khựng giữa bước chạy */
const khung=(h,s={})=>P(h,3.0,{frozen:true,mood:'shock',mouth:'open',level:.6,lean:.16,tayThan:[V(-.34,1.30,.46),V(.56,1.02,-.14)],chanThan:[V(-.15,.32,-.40),V(.17,.14,.40)],...s});
/** vịt mổ xuống nút: e = 0..1 */
const mo_=(v,t,e,s={})=>v.userData.set(t,{mood:'squint',nga:.62*e,vuon:.25+.5*e,look:[0,-.5*e],...s});
/** người đi lạch bạch như vịt: ve vẩy hai tay, lắc hông */
const lach=(h,t,f,s={})=>{ const e=t*f*TAU; h.rotation.z=.13*Math.sin(e); P(h,t,{crouch:.10,lean:.10,tayThan:[V(-.50-.06*Math.sin(e*2),.98+.14*Math.sin(e*2),-.12),V(.50+.06*Math.sin(e*2),.98+.14*Math.sin(e*2),-.12)],...s}); };
const RQ=(sc,s=1,pin=46)=>{ const r=R.remote(s); r.userData.pin=pin; r.userData.set({}); sc.add(r); return r; };
const gay_=()=>{ const g=new THREE.Group(),c=outlined(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V(0,-.78,0),V(0,0,0),V(0,.10,0),V(.05,.18,0),V(.13,.17,0),V(.15,.10,0)]),40,.028,12),std('#a9662f'),.010); g.add(c); return g; };
/** bụi cây có lá: rung(t,k) */
const bui_=(sc,x,z,s=1)=>{ const g=new THREE.Group(),r=rng(17),L_=[[-.62,.34,.02,.40],[.62,.34,.02,.40],[-.34,.40,-.26,.42],[.34,.40,-.26,.42],[0,.30,.30,.36],[-.36,.26,.32,.32],[.36,.26,.32,.32],[-.86,.20,.10,.26],[.86,.20,.10,.26]].map(([X,Y,Z,R_],i)=>{ const m=outlined(new THREE.IcosahedronGeometry(R_,3),std(['#5fae45','#6fc04f','#4f9c3f'][i%3],{roughness:.9}),.013); m.position.set(X,Y,Z); m.userData.R_=R_; g.add(m); return m; }); { const e=new THREE.SphereGeometry(1,10,7); e.scale(.050,.095,.014); e.translate(0,.055,0); const n=L_.length*62,A=new THREE.InstancedMesh(e,new THREE.MeshStandardMaterial({color:'#fff',roughness:.85}),n),B=new THREE.InstancedMesh(e,new THREE.MeshBasicMaterial({color:'#1f4a1c',side:THREE.BackSide}),n),o=new THREE.Object3D(),d=new THREE.Vector3(),y1=new THREE.Vector3(0,1,0),qx=new THREE.Quaternion(); A.frustumCulled=B.frustumCulled=false; A.castShadow=A.receiveShadow=true; let i=0; L_.forEach(m=>{ const R_=m.userData.R_; for(let k=0;k<62;k++,i++){ d.set(r()*2-1,r()*1.5-.45,r()*1.6-.45).normalize(); o.position.copy(m.position).addScaledVector(d,R_*.98); d.x+=(r()-.5)*1.5; d.y+=.35+r()*.5; d.z+=(r()-.5)*1.2; o.quaternion.setFromUnitVectors(y1,d.normalize()); qx.setFromAxisAngle(y1,r()*TAU); o.quaternion.multiply(qx); const s_=.75+.6*r(); o.scale.setScalar(s_); o.updateMatrix(); A.setMatrixAt(i,o.matrix); A.setColorAt(i,new THREE.Color(['#6fc04f','#86d160','#57a53f','#9adf6c'][Math.floor(r()*4)])); o.scale.set(s_*1.20,s_*1.10,s_*1.7); o.updateMatrix(); B.setMatrixAt(i,o.matrix); } }); g.add(A,B); } for(const [X,Y,Z] of[[-.55,.62,.34],[.60,.58,.36],[-.16,.44,.66],[.88,.36,.30]]){ const f=outlined(new THREE.SphereGeometry(.05,14,10),std('#ff6f91'),.008); f.position.set(X,Y,Z); g.add(f); } g.position.set(x,0,z); g.scale.setScalar(s); sc.add(g); return (t,k=0)=>{ g.rotation.z=.06*k*Math.sin(t*31); g.scale.set(s*(1+.05*k*Math.sin(t*27)),s*(1-.04*k*Math.sin(t*27)),s); }; };

// ==== TẬP 17 ====
const DAM=(sc)=>[batu(sc,-1.15,.10,.22),ong(sc,1.18,-.05,-.22),teo(sc,0,.75,0),bi(sc,-.55,1.65,.12),na(sc,.62,-1.35,-.1),man(sc,-.62,-1.55,.1)];
const by=(sc,x,y,z,s=.62,o={})=>{ const b=Y.bong(sc,o); b.scale.setScalar(s); b.position.set(x,y,z); return b; };
/** cột mưa từ đám mây (hoặc từ trên trời khi y0 cho sẵn) rớt lên đầu người h */
const mua1=(sc,n=150)=>{ const f=Y.cotMua(sc,{n}); return (t,h,e={})=>{ const H=h?diem(h,0,.50,0):null; f(t+5,{x:h?h.position.x:0,z:h?h.position.z:0,y0:7.5,r:.50,...e,dau:H?[H[0],H[1]+.10,H[2],.40]:undefined}); }; };
const KHO_={...TR};
/** mưa khắp sân, giọt to thấy rõ */
const muaTo=(sc,n=900,mau='#a9d4ee',R_=3.8)=>{ const f=Y.cotMua(sc,{n,mau,dat:1}); return (t,k=1,e={})=>f(t+5,{x:0,z:-.4,y0:7,r:R_,k,...e}); };
/** nắng chiều xiên, bóng dài */
const KHO2={...KHO_,top:'#3f62ad',mid:'#eda768',low:'#ffd08e',cloud:'#ffdcb0',fog:'#e9ac74',fogD:.012,key:'#ffb25c',keyI:5.2,hemi:'#c9b6c4',ground:'#80502f',hemiI:1.15,nang:[-7.4,3.7,4.6]};
/** chạng vạng: trời tím hồng, chỉ còn lửa bếp hắt lên mặt */
const TOI_={...KHO_,top:'#0b2166',mid:'#28509c',low:'#f0a070',cloud:'#5f78b4',fog:'#4a659e',fogD:.014,key:'#b9c8ff',keyI:2.1,hemi:'#a9b8ea',ground:'#5c5064',hemiI:1.65,nang:[-6,6,-1.5]};
const DEM2={...DEM,top:'#071a55',mid:'#17408f',low:'#3f66ad',cloud:'#3a5c9c',fog:'#21457f',key:'#bcd0ff',keyI:1.5,hemi:'#7f9fe0',ground:'#33406a',hemiI:1.0};
/** lửa hắt lên người: đèn cam rung nhẹ */
const luaHat=(sc,x,y,z,I=3.2,d=5)=>{ const l=new THREE.PointLight('#ffbf86',I,d,1.7); l.position.set(x,y,z); sc.add(l); return t=>{ l.intensity=I*(1+.10*Math.sin(t*13+x*3)+.07*Math.sin(t*23+x)); }; };
/** đất còn ướt sau mưa: vũng soi bóng, chỗ sẫm chỗ bóng */
const uotDat=(sc,k=.6,y=.024)=>{ const w=matNuoc(11,11,{kieu:1}); w.position.y=y; w.material.uniforms.k.value=k; w.material.uniforms.mua.value=0; w.userData.tick=t=>{ w.material.uniforms.t.value=t; }; sc.add(w); return w; };
/** trời mưa: xám xanh, nắng rọi xiên, đất sẫm */
const MUA_={...KHO_,top:'#34557f',mid:'#7f9fb8',low:'#d9d3bd',cloud:'#c9d3da',fog:'#aebfc6',fogD:.014,key:'#ffe3b4',keyI:2.7,hemi:'#a9c2dc',ground:'#5f4c34',hemiI:1.35};
const duoi=(b,h,t,e={})=>({tx:b.position.x,tz:b.position.z,y0:b.position.y-.30*b.scale.x,r:.72*b.scale.x+.06,...e});
const KHO={...TR,top:'#2a78cc',mid:'#f0c886',low:'#ffe2a6',cloud:'#fff0d2',fog:'#f6d69a',fogD:.0095,key:'#ffcf86',keyI:4.9,hemi:'#e6dccf',ground:'#a0763f',hemiI:1.36,nang:[-6.4,5.8,4.4]};
/** sân khô hạn: cỏ úa, đất nứt */
const HAN=(sc,o={},md=KHO)=>{ const s=SAN(sc,md,{co:'#d2b75e',co2:'#b8984a',co3:'#e0cb80',dat:'#d6a666',dat2:'#bd8748',co_:.10,hoa:false,duong:3.4,bui:[],...o}); const n=Y.datNut(9,9,{o_:12}); n.position.z=.2; n.material.bumpMap=n.material.map; n.material.bumpScale=2.2; if(md===MUA_){ n.material.color.multiplyScalar(.78); n.material.roughness=.45; } sc.add(n); for(const [x,z,k] of[[2.9,-3.6,.9],[-3.2,-2.4,.8],[3.6,-1.6,.7]]){ const b=L.buiCay(k,1,'#b8964a'); b.position.set(x,-.03,z); sc.add(b); } return s; };
/** bến sông: cạn (nuoc=-1.2) hoặc đầy (nuoc=-.22). trả về {xg: chiếc xuồng, nuoc(y)} */
const BEN=(sc,m=KHO,o={})=>{ const kho=m===KHO; L.lang(sc,{hoa:kho?false:80,co_:kho?.12:1,m,duong:1.6,song:[0,1,.35],cay:[[-3.6,-4.4,5.2,.8],[3.8,-6,5.6,-.9]],nha:[[4.2,-8.5,1.25,-.4]],bui:kho?[]:[[-2.6,-2.6,1,'#ff5a6e'],[2.8,-3,1.1,'#ffd23f']],...(kho?{co:'#d2b75e',co2:'#b8984a',co3:'#e0cb80',dat:'#d6a666',dat2:'#bd8748'}:{}),...o}); let nc; sc.traverse(q=>{ const u=q.material?.uniforms; if(u&&u.A&&u.B&&u.S)nc=q; }); const d=Y.datNut(12,9,{o_:14,mem:0,mau:'#b98a58',vet:'#5a3820'}); d.position.set(0,-.62,3.6); sc.add(d); let song_=null; if(!kho){ song_=matNuoc(26,11,{kieu:2,day:'#2f6f78'}); song_.position.set(0,-.3,5.6); song_.material.uniforms.song.value=1; song_.material.uniforms.mua.value=.6; song_.userData.tick=t=>{ song_.material.uniforms.t.value=t; }; sc.add(song_); if(nc)nc.visible=false; } const xg=CN.xuong('#a5642f',1.65,.50); sc.add(xg); return {xg,nuoc:y=>{ if(nc)nc.position.y=y; if(song_)song_.position.y=y; }}; };
/** sợi dây mềm có độ chùng */
const soi=(sc,mau='#e8534a',r=.014)=>{ const d=X.ongMem(r,std(mau),22,8); sc.add(d); return (a,b,ch=.25)=>{ const m=a.clone().lerp(b,.5); m.y-=ch; d.userData.dat([a,a.clone().lerp(b,.25).add(V(0,-ch*.8,0)),m,a.clone().lerp(b,.75).add(V(0,-ch*.7,0)),b]); }; };
const tayCua=(h,i=1)=>{ h.updateWorldMatrix(true,true); return h.userData.an.tay[2+i].getWorldPosition(new THREE.Vector3()); };
const vui=(h,t,f=1.35,s={})=>{ const e=t*f*PI,y=.24*Math.abs(Math.sin(e)); h.position.y=y; P(h,t,{pose:'up',mood:'joy',mouth:'open',level:.6,tayThan:[V(-.52,1.78+.10*Math.sin(e*2),.05),V(.52,1.78-.10*Math.sin(e*2),.05)],...s}); };
const sfx=(x,o,s,X,Y_,a,{co=100,xoay=-.06,mau='#ffe14a',d=1.0}={})=>{ const k=o.t-a; if(k>0&&k<d){ x.save(); x.globalAlpha=cl((d-k)/.2); nhan(x,o.u,s,X,Y_,k/.28,{co,xoay,mau}); x.restore(); } };

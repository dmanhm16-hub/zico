// Tập 26 "Mèo khen mèo dài đuôi" của kênh Xóm Lá. Truyện hư cấu.
import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { std, outlined } from '../src/character.js';
import { rng, lamp, hut } from '../src/world.js';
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
import { giayMau, phong, dongHo } from './khoanh-do.js';
import * as Y from '../src/may-con.js';
import { mergeGeometries as mergeG } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { matNuoc, vatGiot, uotNguoi } from '../src/nuoc-that.js';
import * as CN from '../src/cho-noi.js';
import * as Q from '../src/cai-nut.js';
import * as K from '../src/can-trang.js';
import { dinh } from './di-tre.js';
import * as DN from '../src/doi-nguoi.js';
import * as TG from '../src/thuyen-giay.js';
import * as O from '../src/ong-mat.js';
import * as N2 from '../src/ong-xom.js';
import { nonLa } from './vit-so-chuong.js';
import { hullMat } from '../src/character.js';
import * as T5 from '../src/con-tam.js';
import * as CT from '../src/con-trau.js';
import * as DL from '../src/dan-lon.js';
import * as U from '../src/cua-xua.js';
import * as J from '../src/do-xua.js';
import * as E from '../src/dan-kien.js';
import * as TH from '../src/ti-hon.js';
import { lu } from './chen-com.js';
import * as G5 from '../src/ga-troi.js';
import * as MD from '../src/meo-duoi.js';
import { phao } from './khoanh-do.js';
import GIONG from './meo-dai-duoi.giong.json';
import MIENG from './meo-dai-duoi.mieng.json';
const TAU=6.2832, PI=Math.PI, { cl, ez, nay, bui, vongBui, vach, nhan }=C, { quay, vongQuanh, vertigo, datMay, on }=M, { tiaNang, loe }=L, mix=(a,b,k)=>a+(b-a)*k, sm=(t,a,d)=>ez((t-a)/d);
const LOI=[]; { let a=0; for(const g of GIONG){ for(const r of g.loi)LOI.push([r.v,a+r.a,a+r.het+.05]); a+=g.dur; } }
const ml=t=>MIENG[Math.max(0,Math.round(((film.T0||0)+t)*60))]||0;
const lv=(v,t)=>{ const T=(film.T0||0)+t; if(!LOI.some(([w,a,b])=>v.includes(w)&&T>=a&&T<b))return 0; const e=ml(t); return e>.10?.28+.72*e:0; };
const quac=(t,m)=>{ const u=t-m,e=x=>{ x=x<0?0:x>1?1:x; return x*x*(3-2*x); }; return u<=0||u>=.50?0:e(u/.08)*(1-e((u-.30)/.20))*(.88+.12*Math.cos(u*26)); };
const N=(h,t,v,s={})=>P(h,t,{...s,level:lv(v,t)});
const K0=h=>{ h.userData.k0=h.scale.x; return h; };
const chan=(sc,h,r=.40)=>{ const b=L.bongChan(r); b.userData.tick=()=>{ b.position.x=h.position.x; b.position.z=h.position.z+.02; const y=Math.max(0,h.position.y); b.visible=y<1.2&&h.visible&&Math.abs(h.rotation.x)<.8&&Math.abs(h.rotation.z)<.8&&!h.userData.koBong; b.material.opacity=Math.max(0,1-y*1.1); }; sc.add(b); return h; };
const nguoi=(sc,o,s,x=0,z=0,ry=0)=>chan(sc,K0(put(sc,o,x,0,z,s,ry)),.36*s/.86);
const teo=(sc,x=0,z=0,ry=0,s=.86)=>nguoi(sc,TEO,s,x,z,ry);
const ONG={...SAU,hat:null,skin:'#e6ac80',shirt:'#8a5f3c'}, ong=(sc,x=0,z=0,ry=0)=>chan(sc,K0(khanRan(put(sc,ONG,x,0,z,.97,ry))));
const batu=(sc,x=0,z=0,ry=0)=>nguoi(sc,BATU,.95,x,z,ry), bi=(sc,x=0,z=0,ry=0)=>nguoi(sc,BI,.68,x,z,ry), na=(sc,x=0,z=0,ry=0)=>nguoi(sc,NA,.80,x,z,ry), man=(sc,x=0,z=0,ry=0)=>nguoi(sc,MAN,.80,x,z,ry);
const vt=(sc,x=0,z=0,k=1,ry=0)=>{ const v=C.vit({}); v.position.set(x,0,z); v.scale.setScalar(k); v.rotation.y=ry; sc.add(v); const dat0=v.userData.set; v.userData.set=(t,s={})=>dat0(t,{nhipVo:3.6,...s}); return v; };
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
/** ba góc xóm khác nhau, để cảnh không lặp lại hai cái chòi */
const G2={nha:[[4.3,-8.2,1.35,-.5]],cay:[[-3.3,-5.6,5.4,.8],[-5.4,-9.5,6.0,1],[2.2,-14,6,-.5]],bui:[[-2.6,-3.8,1.2,'#ff8ab0'],[-4.2,-5.4,1.3],[3.0,-3.6,1.0,'#ffd23f']]}, G3={nha:[[-6.8,-17,1.2,.5]],cay:[[4.6,-9,5.8,-.9],[-4.4,-12,6,.8],[6.4,-14,6.2,-1],[1.9,-20,6,.5]],bui:[[3.2,-4.4,1.2,'#ff5a6e'],[-3.2,-5.0,1.1,'#ffd23f'],[4.6,-6.4,1.4],[-5.0,-8,1.4]]};
const SAN=(sc,m=SG,o={})=>XOM(sc,m,{nha:[[-3.5,-7.2,1.4,.35],[4.6,-10.5,1.25,-.4]],cay:[[3.4,-6.4,5.0,-.8],[-5.6,-5.5,5.6,.8],[2.0,-13,6,.6]],bui:[[1.7,-3.9,1.0,'#ff5a6e'],[3.3,-4.6,1.1,'#ffd23f'],[-4.6,-2.6,1.2,'#ff8ab0'],[4.4,-2.0,1.1,'#fff']],...o});
const matTroi=(sc,x,y,z,r=3,mau='#ffb52e')=>{ const g=new THREE.Group(),m=new THREE.Mesh(new THREE.SphereGeometry(r,40,28),new THREE.MeshBasicMaterial({color:new THREE.Color(mau).multiplyScalar(1.25),fog:false,toneMapped:false})); g.add(m); for(const [k,a] of[[1.35,.28],[1.9,.14],[2.8,.07]]){ const q=new THREE.Mesh(new THREE.CircleGeometry(r*k,48),new THREE.MeshBasicMaterial({color:'#ffd070',transparent:true,opacity:a,fog:false,depthWrite:false})); q.position.z=.2; g.add(q); } g.position.set(x,y,z); sc.add(g); return g; };
/** cầm vật bằng tay phải/trái, đẩy khỏi mặt */
const cam=(h,vat,i=1,dy=.10,dz=.05)=>{ h.parent.add(vat); return (rx=0,ry=0,rz=0)=>{ h.updateWorldMatrix(true,true); h.userData.an.tay[2+i].getWorldPosition(W3); vat.position.set(W3.x+Math.sin(h.rotation.y)*dz,W3.y+dy,W3.z+Math.cos(h.rotation.y)*dz); vat.rotation.set(rx,ry,rz); }; };
const denTay=(h,s=1)=>cam_den(h,3,s);


/** giếng ở giữa sân, tâm (0,0,0), miệng cao .64, bán kính lòng .66 */
/** bay theo cung: từ a tới b, đỉnh cao thêm h */
const cung=(h,t,t0,d,a,b,cao)=>{ const u=cl((t-t0)/d); h.position.set(mix(a[0],b[0],u),mix(a[1],b[1],u)+4*cao*u*(1-u),mix(a[2],b[2],u)); return u; };
/** bật từ lòng giếng ra, đáp xuống p */
/** nhào vô giếng: trọng tâm đi theo cung từ mép giếng vô giữa lòng, thân xoay góc r quanh trọng tâm */
/** nước nhỏ giọt từ tóc và áo (mới từ giếng lên) */
const nhoGiot=(sc,h,n=14)=>{ uotNguoi(h); const m=vatGiot(),r=rng(7),L_=net2(n).map(()=>{ const g=new THREE.SphereGeometry(.0115,16,12); g.scale(1,1.7,1); const q=new THREE.Mesh(g,m); sc.add(q); return [q,r()*TAU,.24+.16*r(),r(),.8+1.1*r()]; }); return t=>{ const s=h.scale.x; L_.forEach(([q,a,d,p,y])=>{ const k=((t*1.15+p)%1); q.visible=h.visible&&h.position.y>-.3; q.position.set(h.position.x+Math.cos(a)*d*s*1.1,h.position.y+(y*(1-k*k)+.02)*s,h.position.z+Math.sin(a)*d*s*1.1); q.scale.set(1,1+.9*k,1); }); }; };
/** ôm nồi cơm trước bụng */
const NG=.42, ngoiDat=(h,x,z,ry=0,k=1)=>{ h.userData.ngoi=NG*k; h.position.set(x,-NG*h.scale.y*k,z); h.rotation.y=ry; return h; };
const LIN=(o,s,a,X,Y,co,mau)=>{ if(o.t>a)nhan(o.x_,o.u,s,X,Y,(o.t-a)/.35,{co,mau}); };
const ngoiGhe=(h,x,z,ry,cao)=>ngoiDat(h,x,z,ry,1-cao/h.scale.y/.42);
/** đặt remote: đầu tia hướng dir, mặt nút hướng mat (toạ độ thế giới) */
/** nhân vật cầm remote bằng tay i (1 phải), tay kia bấm nút; dir/mat theo hướng người */
const quacChu=(x,o,L0)=>{ const L_=L0.map(([a,X,Y,co=86,s='QUẠC!',z=-.08])=>{ const w=co*(.36*s.length+.62)*1.09+16; return [a,Math.max(w,Math.min(720-w,X)),Y,co,s,z,w,co*1.0]; }),song=(i)=>{ const q=o.t-L_[i][0]; return q>0&&q<1.0; },cham=(p,q)=>Math.abs(p[1]-q[1])<(p[6]+q[6])*.90&&Math.abs(p[2]-q[2])<(p[7]+q[7])*.90; L_.forEach(([a,X,Y,co,s,z],i)=>{ if(L_.some((p,j)=>j!==i&&song(j)&&cham(p,L_[i])&&(p[3]>co*1.3||(p[0]>a&&co<=p[3]*1.3))))return; const q=o.t-a; if(q>0&&q<1.0){ x.save(); x.globalAlpha=cl((1.0-q)/.2); nhan(x,o.u,s,X,Y,q/.32,{co,xoay:z,mau:'#e2571a'}); x.restore(); } }); };
/** bong bóng thoại rỗng: vịt há mỏ mà không có tiếng */
// ==== PHIM ====
/** Tèo khựng giữa bước chạy */
/** vịt mổ xuống nút: e = 0..1 */
const mo_=(v,t,e,s={})=>v.userData.set(t,{mood:'squint',nga:.62*e,vuon:.25+.5*e,look:[0,-.5*e],...s});
/** người đi lạch bạch như vịt: ve vẩy hai tay, lắc hông */
/** bụi cây có lá: rung(t,k) */// ==== TẬP 17 ====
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

// ==== TẬP 18 ====
const col=c=>new THREE.Color(c), VX=(a)=>V(...a), KN=.135;   // tỉ lệ kính lặn của vịt con so với đầu người
/** ánh sáng từng phần */
const SANGX={...TR,top:'#1a6fd6',mid:'#66b9f2',nang:[-4.6,8,3.8],keyI:4.3}, TRUAX={...TR,nang:[-3.4,8.6,4.2],keyI:4.5,hemiI:1.5},
 XIEN={...KHO2,top:'#2574d0',mid:'#7cc3ee',low:'#ffe9bd',cloud:'#fff7e6',fog:'#e6dcb8',fogD:.008,key:'#ffdca2',keyI:4.7,hemi:'#d2e2f0',ground:'#8a6040',hemiI:1.45,nang:[-6.6,5.2,3.6]},
 CHIEUX={...KHO2,fogD:.011,hemiI:1.32,nang:[-6.8,4.3,4.4]},
 LUA={...KHO2,top:'#3a3f96',mid:'#e58a6a',low:'#ffcf7e',cloud:'#ffc49a',fog:'#dba07e',fogD:.008,key:'#ffc48c',keyI:4.6,hemi:'#d6cdec',ground:'#7d5a50',hemiI:1.75,nang:[-6.4,3.4,4.6]},
 TIMX={...KHO2,top:'#26327c',mid:'#a4648f',low:'#ffb877',cloud:'#ffb0a0',fog:'#c98a88',fogD:.012,key:'#ffb489',keyI:3.6,hemi:'#b8a8dc',ground:'#4c4468',hemiI:1.55,nang:[-6.5,3.6,3.4]};
/** Tèo đeo kính lặn (len = kính đẩy lên trán) */
const deoKinh=(h,len=0)=>{ const g=Q.kinhLan(h.userData.head,{y:len?.30:.012,z:len?.405:.475}); if(len){ g.rotation.x=-.52; g.scale.setScalar(1.05); } return g; };
const vk=(sc,x=0,z=0,k=.62,ry=0,kinh=1)=>{ const v=C.vit({con:1}); v.position.set(x,0,z); v.scale.setScalar(k); v.rotation.y=ry; if(kinh){ v.userData.kinh=Q.kinhLan(v.userData.dau,{k:.52,y:.074,z:.232,mau:'#38b6e0',R:.186,cong:.62,ep:1}); v.userData.dau.children.forEach(q=>{ if(q.geometry?.type==='CapsuleGeometry')q.scale.setScalar(.001); }); } sc.add(v); return v; };
const giot=(()=>{ let m; return ()=>m??=vatGiot(); })(), bun=(()=>{ let m; return ()=>m??=new THREE.MeshStandardMaterial({color:'#6b4a30',roughness:.32}); })();
const NS=.80, LR=.46;   // cỡ cái nút, bán kính lỗ
const RC=new THREE.Raycaster(); /** độ cao mặt đáy tại (x,z) */
const dayY=(sc,x,z)=>{ let y=0; sc.updateMatrixWorld(true); const L_=[]; sc.traverse(q=>{ if(q.isMesh&&q.geometry.type==='PlaneGeometry'&&(q.geometry.parameters.width===30||q.userData.laDat))L_.push(q); }); RC.set(V(x,20,z),V(0,-1,0)); RC.camera=null; const k=RC.intersectObjects(L_,false)[0]; if(k)y=k.point.y; return y; };
const XICH=(sc,n=40,s=.62)=>Q.xich(sc,n,s), NUTX=(sc,s=NS)=>{ const n=Q.nut(s); sc.add(n); return n; }, kho=n=>{ n.updateWorldMatrix(true,true); return n.localToWorld(n.userData.khoen.clone().add(V(0,-.03,0))); };
/** đáy sông tối, đúng một vệt nắng */
const duoiSau=(sc,toi=1,cao=5)=>{ const n=TG.duoiNuoc(sc,cao),M='#0a4a68'; if(toi){ sc.background.set(M); sc.fog.color.set(M); sc.fog.density=.17; sc.traverse(q=>{ if(q.isHemisphereLight)q.intensity=.55; if(q.isDirectionalLight)q.intensity=.75; if(q.isMesh&&q.geometry.type==='PlaneGeometry'&&q.geometry.parameters.width===30)q.material.color.set('#5f7f72'); const u=q.material?.uniforms; if(u?.S)u.S.value.set(M); }); } return n; };
/** tay thò vô khung hình cực cận: ống tay, cổ tay, bàn tay có ngón cái */
const canhTay=(sc,da='#e8a878',ao='#ef7f2d',r=.075)=>{ const o=X.ongMem(r*1.12,std(ao),22,14),c=X.ongMem(r*.80,std(da),14,12),co=outlined(new THREE.TorusGeometry(r*1.06,r*.30,12,28),std(ao),.007),g=new THREE.Group(),b=outlined(new THREE.SphereGeometry(r*1.45,28,20),std(da),.009); b.scale.set(1.0,.62,1.12); g.add(b); const n=[-.62,-.21,.21,.62].map((x,i)=>{ const q=outlined(new THREE.CapsuleGeometry(r*.33,r*.72,6,14).rotateX(PI/2),std(da),.007); q.position.set(x*r*1.25,-r*.12,-r*(1.62-.35*Math.abs(x))); g.add(q); return q; }); const ca_=outlined(new THREE.CapsuleGeometry(r*.36,r*.62,6,14).rotateX(PI/2),std(da),.007); ca_.position.set(-r*1.45,-r*.18,-r*.35); ca_.rotation.y=.75; g.add(ca_); sc.add(o,c,co,g); return (h,v,k=0)=>{ const d=v.clone().sub(h).normalize(),t=h.clone().addScaledVector(d,r*3.0); c.userData.dat([h.clone().addScaledVector(d,r*.4),h.clone().addScaledVector(d,r*1.6),t.clone().addScaledVector(d,r*.6)]); o.userData.dat([t,t.clone().lerp(v,.4).add(V(0,.03,0)),v]); co.position.copy(t); co.quaternion.setFromUnitVectors(V(0,0,1),d); g.position.copy(h); g.rotation.set(0,Math.atan2(d.x,d.z),0); n.forEach((q,i)=>q.rotation.x=.25+k*(.35+.1*Math.sin(i))); }; };
/** hạt bị hút xoắn về cái lỗ */
const hutVe=(sc,n=70,seed=4)=>{ const r=rng(seed),L_=net2(n).map(()=>{ const q=new THREE.Mesh(new THREE.SphereGeometry(1,14,10),giot()); q.visible=false; sc.add(q); return [q,r()*TAU,1.0+2.0*r(),.2+1.9*r(),.014+.030*r()*r(),r()]; }); return (t,[X_,Y_,Z_],k=1)=>L_.forEach(([q,a,R_,h,s,p])=>{ const u=(t*(.7+.5*p)+p)%1,e=1-Math.pow(u,1.6); q.visible=k>.02&&t>0; const R=R_*e+.08,b=a+(1-e)*4.5; q.position.set(X_+Math.cos(b)*R,Y_+h*e*e,Z_+Math.sin(b)*R); q.scale.setScalar(s*k*Math.min(1,u*8)*(1-.4*u)); }); };
/** chiếc đò của ông Sáu */
const DO=(sc,o={})=>{ const g=CN.ghe({L:2.3,w:.84,mau:'#1f7f78',mui:0,beo:0,...o}); sc.add(g); return g; };
const cheo=(k=1)=>{ const g=new THREE.Group(),m=std('#b9783c',{roughness:.6}),a=outlined(new THREE.CylinderGeometry(.026,.030,2.0,14),m,.009),b=outlined(new THREE.SphereGeometry(1,20,14),std('#d29a52',{roughness:.6}),.010); b.scale.set(.11,.33,.022); b.position.y=-1.18; g.add(a,b); g.scale.setScalar(k); return g; };
/** đặt cây chèo xiên giữa hai tay (toạ độ thế giới) */
const cam2=(g,a,b,lech=0)=>{ const d=b.clone().sub(a).normalize(); g.position.copy(a).lerp(b,.5).addScaledVector(d,lech); g.quaternion.setFromUnitVectors(V(0,1,0),d); };
/** đất dốc nghiêng theo bờ: đứng trên bờ đúng độ cao */
const tren=(S_,h,x,z,ry=0)=>{ h.position.set(x,S_.cao(x,z),z); h.rotation.y=ry; h.userData.koBong=1; return h; };
/** cả xóm đứng hai bờ ngó xuống */
const HAIBO=(sc,S_,ds)=>ds.map(([f,x,z,s],i)=>{ const h=typeof f==='function'?f(sc):put(sc,f,0,0,0,s||.88,0); tren(S_,h,x,z,-Math.sign(x)*1.05); h.userData.i=i; return h; });
const caGiay=(sc,[x,y,z],mau='#5ac8e8',s=.42,p=0)=>{ const f=HL_.ca(mau); f.scale.setScalar(s); f.rotation.order='YXZ'; sc.add(f); return t=>{ const e=Math.abs(Math.sin(t*5.2+p)),n=Math.max(0,e-.25); f.position.set(x+.05*Math.sin(t*2+p),y+.10*s+.34*n*s*1.6,z); f.rotation.set(0,p*2,PI/2*(p%2>1?1:-1)+.45*Math.sin(t*10.4+p*2)); f.userData.set(t,{so:.55}); }; };
/** bùn văng ra từ một nguồn đang chạy: P(t)→[x,y,z], hướng văng H=[x,y,z] */
const vangBun=(sc,n=60,{to=1,seed=5,v=1,mat}={})=>{ const r=rng(seed),L_=net2(n).map(i=>{ const q=new THREE.Mesh(new THREE.SphereGeometry(1,12,9),mat||bun()); q.visible=false; q.castShadow=true; sc.add(q); return [q,i/n,r()-.5,r(),r()-.5,(.012+.034*r()*r())*to]; }); return (t,P_,H_=[0,1,1],k=1,D=.62)=>L_.forEach(([q,p,a,b,c,s])=>{ const u=((t/D+p)%1+1)%1,T=u*D,t0=t-T; q.visible=t0>0&&k>.02; if(!q.visible)return; const o=P_(t0); const y=o[1]+(H_[1]*(1.1+1.7*b)*T-4.9*T*T)*v; if(y<-.02){ q.visible=false; return; } q.position.set(o[0]+(H_[0]+a*1.9)*T*v+a*.3,y,o[2]+(H_[2]*(.6+b)+c*1.3)*T*v+c*.1); const e=s*k*Math.min(1,u*10); q.scale.set(e,e*(1.2+.5*Math.abs(H_[1]-9.8*T)*.10),e); }); };
/** một cú văng tròn (đáp xuống bùn) */
const toeBun=(sc,n=50,to=2,seed=3)=>TG.toe(sc,n,bun(),seed,to);
/** nằm sấp trượt bằng bụng: đầu hướng +z của người, ngóc cổ nhìn tới */
const nam=(h,x,y,z,ry,ngoc=.95,ng=0)=>{ h.rotation.order='YXZ'; h.userData.koBong=1; h.position.set(x-Math.sin(ry)*1.05*h.scale.x,y+.30*h.scale.x,z-Math.cos(ry)*1.05*h.scale.x); h.rotation.set(PI/2-.10,ry,ng); h.userData.head.rotation.x=-ngoc; h.userData.head.position.z=.10; };
/** ván trượt: cái nút nằm nghiêng mũi lên, vịt đứng trên. trả hàm (x,y,z,ry,ngua,nghieng) */
const vanTruot=(sc,s=.62,kv=.60)=>{ const g=new THREE.Group(),n=Q.nut(s),v=vk(sc,0,0,kv,0); n.rotation.y=PI/2; g.add(n,v); g.rotation.order='YXZ'; sc.add(g); v.position.set(0,.13*s+.03,-.12); n.userData.khoen; g.userData={v,n}; return g; };
const datVan=(g,x,y,z,ry,ngua=.16,ng=0)=>{ g.position.set(x,y+.20,z); g.rotation.set(-ngua,ry,ng); };
/** người cầm vật chứa chìa ra trước */
const cua=(h,g,y=.92,z=.72)=>{ h.updateMatrixWorld(true); g.position.copy(h.localToWorld(V(0,y,z))); g.rotation.y=h.rotation.y; };
const nhoCa=(sc,mau,s)=>{ const f=HL_.ca(mau); f.scale.setScalar(s); f.rotation.order='YXZ'; sc.add(f); return f; };
/** cá phóng theo cung từ a tới b, đầu chúi theo đường bay */
const bayCa=(f,t,t0,d,a,b,cao)=>{ const u=cl((t-t0)/d),p=q=>[mix(a[0],b[0],q),mix(a[1],b[1],q)+4*cao*q*(1-q),mix(a[2],b[2],q)]; const x=p(u),y=p(Math.min(1,u+.02)),z=p(Math.max(0,u-.02)),dx=y[0]-z[0],dy=y[1]-z[1],dz=y[2]-z[2]; f.position.set(...x); f.rotation.set(-Math.atan2(dy,Math.hypot(dx,dz)),Math.atan2(dx,dz),.3*Math.sin(t*20)); f.userData.set(t*3,{so:.3}); return u; };
/** vạch vẽ trên bùn, hiện dần theo k */
const veBun=(w=1.9)=>{ const cv=document.createElement('canvas'); cv.width=cv.height=900; const x=cv.getContext('2d'),t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.SRGBColorSpace; t.anisotropy=8; const vong=(X,Y,r,n=26,a0=0,a1=TAU,k=1)=>net2(n+1).map(i=>{ const a=a0+(a1-a0)*i/n; return [X+Math.cos(a)*r,Y+Math.sin(a)*r*k]; });
  const N_=[vong(330,610,150,30,0,TAU,.42),[[205,330],[455,330],[430,372],[230,372],[205,330]],[[262,372],[285,450],[375,450],[398,372]],[[330,480],[330,572]],[[296,536],[330,576],[364,536]],[[40,760],[110,730],[180,760],[250,730],[320,760],[390,730],[460,760],[530,730],[600,760]],[[60,830],[130,800],[200,830],[270,800],[340,830],[410,800],[480,830],[550,800],[620,830]],vong(700,250,86,28),...net2(8).map(i=>{ const a=i/8*TAU; return [[700+Math.cos(a)*112,250+Math.sin(a)*112],[700+Math.cos(a)*156,250+Math.sin(a)*156]]; }),[[700,440],[700,640]],[[655,590],[700,645],[745,590]],[[600,690],[850,690]]]; const LL=N_.map(p=>p.slice(1).reduce((s,q,i)=>s+Math.hypot(q[0]-p[i][0],q[1]-p[i][1]),0)),T=LL.reduce((a,b)=>a+b,0); let cu=-1;
  const m=new THREE.Mesh(new THREE.PlaneGeometry(w,w),new THREE.MeshStandardMaterial({map:t,transparent:true,roughness:.35,polygonOffset:true,polygonOffsetFactor:-6,depthWrite:false})); m.rotation.x=-PI/2; m.renderOrder=3; m.receiveShadow=true;
  m.userData.ve=k=>{ k=cl(k); let e=k*T,dau=N_[0][0]; if(Math.abs(k-cu)>1e-4){ x.clearRect(0,0,900,900); x.lineCap=x.lineJoin='round'; for(const [ox,oy,c,lw] of[[5,7,'rgba(255,214,160,.75)',26],[0,0,'#3a2316',24]]){ let e1=k*T; N_.forEach((p,i)=>{ if(e1<=0)return; let q=Math.min(e1,LL[i]); e1-=LL[i]; x.strokeStyle=c; x.lineWidth=lw; x.beginPath(); x.moveTo(p[0][0]+ox,p[0][1]+oy); for(let j=1;j<p.length&&q>0;j++){ const d=Math.hypot(p[j][0]-p[j-1][0],p[j][1]-p[j-1][1]),u=Math.min(1,q/d); x.lineTo(mix(p[j-1][0],p[j][0],u)+ox,mix(p[j-1][1],p[j][1],u)+oy); q-=d; } x.stroke(); }); } t.needsUpdate=true; cu=k; } for(let i=0;i<N_.length;i++){ if(e<=0)break; let q=Math.min(e,LL[i]); e-=LL[i]; const p=N_[i]; for(let j=1;j<p.length&&q>0;j++){ const d=Math.hypot(p[j][0]-p[j-1][0],p[j][1]-p[j-1][1]),u=Math.min(1,q/d); dau=[mix(p[j-1][0],p[j][0],u),mix(p[j-1][1],p[j][1],u)]; q-=d; } } return [(dau[0]/900-.5)*w,(dau[1]/900-.5)*w]; }; return m; };
/** tờ giấy vẽ tay (canvas), hơi cong */
const toGiay=(w,h,ve,cong=.06)=>{ const cv=document.createElement('canvas'); cv.width=620; cv.height=Math.round(620*h/w); ve(cv.getContext('2d'),cv.width,cv.height); const t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.SRGBColorSpace; t.anisotropy=8; const e=new THREE.PlaneGeometry(w,h,12,16),p=e.attributes.position; for(let i=0;i<p.count;i++)p.setZ(i,cong*(Math.cos(p.getY(i)/h*PI*2)+.5*Math.sin(p.getX(i)/w*5))); e.computeVertexNormals(); const m=new THREE.Mesh(e,new THREE.MeshStandardMaterial({map:t,roughness:.85,side:THREE.DoubleSide})); m.castShadow=true; return m; };
const bai2=(w=.62)=>toGiay(w,w*1.38,(x,W,H)=>{ x.fillStyle='#fbf3dc'; x.fillRect(0,0,W,H); x.fillStyle='rgba(150,110,60,.13)'; for(const [a,b,r] of[[90,760,120],[540,120,90],[470,620,70]]){ x.beginPath(); x.arc(a,b,r,0,7); x.fill(); } x.strokeStyle='#b9cfe0'; x.lineWidth=3; for(let y=250;y<H-30;y+=52){ x.beginPath(); x.moveTo(30,y); x.lineTo(W-30,y); x.stroke(); } x.fillStyle='#22345c'; x.font='700 62px "Tay"'; x.fillText('Bài kiểm tra',44,92); x.font='600 50px "Tay"'; x.fillText('Tên: Tèo',44,172); x.strokeStyle='#39507e'; x.lineWidth=5; const r=rng(4); for(let y=286;y<H-120;y+=52){ x.beginPath(); for(let X=50;X<W-60-r()*160;X+=9)x.lineTo(X,y-10+7*Math.sin(X*.23+y)*(.4+r())); x.stroke(); } x.strokeStyle='#d8261c'; x.lineWidth=13; x.beginPath(); x.ellipse(488,430,112,120,.1,0,7); x.stroke(); x.fillStyle='#d8261c'; x.font='900 190px "Tay"'; x.textAlign='center'; x.fillText('2',486,498); });
/** cầm kèn đưa lên miệng */
const thoiKen=(h,k,dy=0)=>{ h.updateMatrixWorld(true); const a=V(...diem(h,-.27,-.215+dy,.55,'head')),b=V(...diem(h,.27,-.215+dy,.55,'head')); k.position.copy(a).lerp(b,.5); k.quaternion.copy(h.userData.head.getWorldQuaternion(new THREE.Quaternion())); return [a,b]; };
/** nốt nhạc bay lên từ một điểm 3D (lớp 2D) */
const notNhac=(x,o,p,t0,n=7,nh=.62)=>{ for(let i=0;i<n;i++){ const q=(o.t-t0-i*nh)/2.1; if(q<=0||q>=1)continue; const s=chieu2(o,p); if(!s)return; const X=(s[0]+(60+120*q)*(i%2?1:-1)+26*Math.sin(q*7+i))*o.u,Y=(s[1]-(40+330*q))*o.u,e=(34+16*q)*o.u; x.save(); x.globalAlpha=Math.min(1,q*6,(1-q)*2.4); x.translate(X,Y); x.rotate(.22*Math.sin(q*6+i)); x.lineJoin='round'; for(const [w,c] of[[9*o.u,'#3a1d10'],[0,'#ffe9a8']]){ x.fillStyle=x.strokeStyle=c; x.lineWidth=5.5*o.u+w*1.3; x.beginPath(); x.ellipse(0,0,e*.34,e*.25,-.4,0,7); x.fill(); if(w)x.stroke(); x.beginPath(); x.moveTo(e*.31,-e*.05); x.lineTo(e*.31,-e*1.15); if(i%3)x.quadraticCurveTo(e*.42,-e*.85,e*.72,-e*.72); x.stroke(); } x.restore(); } };
/** hơi phụt lên từ lỗ: cụm khói nước trắng */
const phut=(sc,n=26,seed=3)=>{ const r=rng(seed),L_=net2(n).map(()=>{ const s=new THREE.Sprite(new THREE.SpriteMaterial({map:TG.glow(),color:'#fff6ea',transparent:true,depthWrite:false})); s.renderOrder=6; s.userData.khongSoi=1; s.visible=false; sc.add(s); return [s,r(),r()*TAU,r()]; }); return (t,x,y,z,t0,k=1,cao=2.2)=>L_.forEach(([s,p,a,b])=>{ const u=(t-t0-p*.22)/(.45+.35*b); s.visible=u>0&&u<1; if(!s.visible)return; const e=1-(1-u)*(1-u),R=(.08+.55*e)*k; s.position.set(x+Math.cos(a)*R*(.3+b),y+cao*k*e*(.45+.6*p),z+Math.sin(a)*R*(.3+b)); s.scale.setScalar((.25+.85*e)*k); s.material.opacity=.85*(1-u)*Math.min(1,u*9); }); };
/** nồi úp lên đầu làm mũ */
const noiDau=(h,n,k=1,ng=0)=>{ h.updateMatrixWorld(true); const q=h.userData.head.getWorldQuaternion(new THREE.Quaternion()); n.position.copy(V(...diem(h,0,.60,-.02,'head'))); n.quaternion.copy(q).multiply(new THREE.Quaternion().setFromEuler(new THREE.Euler(PI-.10+ng,0,0))); };
/** cả nhóm ngồi/đứng trên đò: trả hàm đặt theo ma trận đò */
const LENDO=(sc,d,ds)=>ds.map(([f,x,z,ry,s])=>{ const h=typeof f==='function'?f(sc):put(sc,f,0,0,0,s||.82,0); h.rotation.order='YXZ'; h.userData.koBong=1; d.add(h); h.position.set(x,CN.SAN+.02,z); h.rotation.y=ry; return h; });

// ==== TẬP 19 ====
const CUOI={skin:'#e2a077',shoe:'#e2a077',shirt:'#8c86c8',pants:'#6b5646',hair:'spiky',hairColor:'#5a3522',build:{w:.90,h:1}};
const cuoi=(sc,x=0,z=0,ry=0,s=.76)=>{ const h=nguoi(sc,CUOI,s,x,z,ry); K.va(h,[[-.13,.80,.17,'#e8b04a',.2],[.14,1.02,.14,'#5aa08a',-.15],[.05,.82,.18,'#e8b04a',.1,-1],[-.12,1.05,.15,'#d8705a',-.2,-1]]); return h; };
/** đêm xanh trong, rõ mặt người */
const DEMX={...DEM,top:'#050f45',mid:'#163a92',low:'#6a7fd0',cloud:'#3f62b4',fog:'#2c5aa6',fogD:.010,key:'#e4e8ff',keyI:2.0,hemi:'#a9bcf6',ground:'#6a6a92',hemiI:1.75,nang:[-3.6,5.6,6.8]};
const RANG={...SG,top:'#3f8fe0',mid:'#a8d8f6',low:'#ffe7c2',fog:'#d6e6ea',key:'#ffe2b0',hemiI:1.5};
const BINH={...HO,top:'#4d7fd8',mid:'#ffb67c',low:'#ffd99a',fog:'#ffcf9a',hemiI:2.0};
/** nhuộm cảnh vật thành đêm (người thêm vào sau thì không bị nhuộm) */
const nhuom=(sc,mau='#6f86d8')=>{ const T=new THREE.Color(mau),M=new Map(); sc.traverse(q=>{ if(!q.isMesh||q.userData.nhuom)return; q.userData.nhuom=1; const f=m=>{ if(!(m?.isMeshStandardMaterial||(m?.isMeshBasicMaterial&&!m.transparent)))return m; let c=M.get(m); if(!c){ c=m.clone(); c.onBeforeCompile=m.onBeforeCompile; c.customProgramCacheKey=m.customProgramCacheKey; if(m.defines)c.defines={...m.defines}; c.color.multiply(T); M.set(m,c); } return c; }; q.material=Array.isArray(q.material)?q.material.map(f):f(q.material); }); };
/** trăng treo trên trời xóm */
const treoTrang=(sc,x,y,z,R,L=[],{q=.22,mau,...o}={})=>{ const m=K.trang(R,{sang:.42,...o}),h=K.quang(R,mau,q); m.position.set(x,y,z); h.position.set(x,y,z-R*.6); m.userData.set(L); const k=new THREE.DirectionalLight('#fff0c8',0); sc.add(m,h); m.traverse(e=>{ if(e.isMesh)e.layers.enable(0); }); m.userData.q=h; return m; };
/** khoảng không quanh trăng */
const KG=(sc,o={})=>{ const s=K.troiDem(sc,{tren:'#141a63',giua:'#3a3aa0',duoi:'#8a6ad0',...o}); sc.background=new THREE.Color('#1a1f6a'); const k=new THREE.DirectionalLight(o.key||'#ffeec4',o.keyI||3.0),n=o.nang||[-4,6.5,5.5]; k.position.set(...n); k.castShadow=true; k.shadow.mapSize.set(2048,2048); k.shadow.bias=-.0004; k.shadow.normalBias=.02; const r=o.bong||5; Object.assign(k.shadow.camera,{left:-r,right:r,top:r+1,bottom:-r,near:.1,far:40}); const hm=new THREE.HemisphereLight(o.hemi||'#cfd6ff',o.ground||'#d09a58',o.hemiI||1.45); sc.add(k,hm); return Object.assign(t=>s(t),{k,hm}); };
/** mặt đất trăng: đứng trên quả trăng bán kính 9 */
const MT=(sc,o={})=>{ const R=o.R||9,m=K.trang(R,{dat:1,sang:.16,seed:5,max:o.max||26,...o}); m.position.y=-R; sc.add(m); const y=(x,z)=>m.userData.cao(x,z)-R; return {m,y,dat(h,x,z,ry=h.rotation.y,dy=0){ h.position.set(x,y(x,z)+dy,z); h.rotation.y=ry; return h; }}; };
const dungMT=(G_,h,x,z,ry=0,dy=0)=>{ h.rotation.order='YXZ'; h.userData.koBong=1; return G_.dat(h,x,z,ry,dy); };
/** Tèo/Cuội mở miệng bằng cái miệng sún */
const SUN=h=>{ const s=K.cuoiSun(h); s.visible=false; return s; };
const NS_=(h,s,t,v,o={},nen=.0)=>{ const e=Math.max(nen,v?lv(v,t):0); s.visible=e>.02; if(s.visible){ s.userData.set(e); P(h,t,{...o,mouth:'flat',level:0}); } else P(h,t,o); };
/** ngửa đầu nhìn lên */
const ngua=(h,k=.5)=>{ h.userData.head.rotation.x-=k; };
const tt=(...a)=>a.map(p=>p&&V(...p));
const CAN=[K.cu(.70),K.cu(.05,{ra:.84,r:.44}),K.cu(1.40,{ra:.84,r:.42})], CAN2=[...CAN[0],...CAN[1]];
const ROP=(x,o,a,X=360,Y=930,co=170,z=-.07)=>sfx(x,o,'RỘP!',X,Y,a,{co,xoay:z,d:.8,mau:'#fff0a0'});
const TRG=(k,bat=0)=>(x,o)=>K.bieuTuong(x,o,typeof k==='function'?k(o.t):k,{bat});
const DOI=(q,t,a,b=1e9)=>{ q.visible=t>=a&&t<b; };
/** muỗng có cơm để đút */
const Rm=()=>{ const g=DN.muong(),com=new THREE.Group(),r=rng(3),m=new THREE.MeshStandardMaterial({color:'#fffaf0',roughness:.8,emissive:'#fff0d0',emissiveIntensity:.18}); for(let i=0;i<34;i++){ const q=new THREE.Mesh(new THREE.CapsuleGeometry(.0085,.017,4,8),m); q.position.set((r()-.5)*.075,.020+.040*r(),(r()-.5)*.10); q.rotation.set(r()*6,r()*6,r()*6); com.add(q); } g.add(com); g.userData.com=com; g.rotation.order='YXZ'; g.scale.setScalar(1.5); return g; };

// ==== TẬP 20: ONG ====
const am=(sc,x,y,z,I=5,d=7,mau='#ffb870')=>{ const l=new THREE.PointLight(mau,I,d,1.6); l.position.set(x,y,z); sc.add(l); return l; };
const uTT=(sc,k=.2,o={})=>{ const b=O.ong(o); b.scale.setScalar(k); b.rotation.order='YXZ'; b.traverse(q=>{ if(q.isMesh)q.receiveShadow=false; }); sc.add(b); return b; };
/** Tèo mặc áo tay rộng, có Út bên trong */
const teoO=(sc,x=0,z=0,ry=0,s=.86)=>O.tayRong(teo(sc,x,z,ry,s));
const MAT_='#ffc23a', VANGX={...SG,top:'#2f7fdc',mid:'#8fcdf4',low:'#ffeec0',fog:'#e9e2bd',fogD:.0065,key:'#ffd98e',keyI:4.8,hemi:'#c8dcff',ground:'#96804a',hemiI:1.40,nang:[-6,5.6,4.6]}, TRANGO={...VANGX,nang:[5.4,6.2,4.8]};
/** bầy ong bay lửng lơ đứng im quanh trời */
const loLung=(sc,n,B,seed=3,s=.12)=>{ const r=rng(seed),I=O.bay(sc,n,{sang:.35}),L_=net2(n).map(()=>[mix(B[0],B[1],r()),mix(B[2],B[3],r()),mix(B[4],B[5],r()),r()*TAU,.75+.5*r(),r()*TAU]); return {I,L:L_,set:(t,k=1)=>I.userData.dat(t,(i,o)=>{ const [x,y,z,a,q,f]=L_[i]; o.p.set(x+.05*Math.sin(t*2.1+f),y+.06*Math.sin(t*2.7+f*2),z); o.d.set(Math.sin(a)*.6-x*.10,0,1.2); o.s=s*q*k; })}; };
/** bàn tay ong: dat(t,{k: tụ 0..1, dau: đầu ngón [x,y,z], nhin: hướng chỉ tới [x,y,z], ngang, gat, s}) */
const banTayOng=(sc,n=9000,{s0=.115,R=11,tam=[0,6,-10],seed=5}={})=>{ const I=O.bay(sc,n,{sang:.10,bong:1,ky:1}),h=O.taySao(n),r=rng(seed),g=new THREE.Object3D(),C0=net2(n).map(()=>{ const a=r()*TAU,q=Math.acos(2*r()-1),d=R*(.45+.75*r()); return [tam[0]+Math.sin(q)*Math.cos(a)*d,tam[1]+Math.cos(q)*d*.55,tam[2]+Math.sin(q)*Math.sin(a)*d*.8,r(),.5+r()]; }),Q=V(),D=V(),T1=V(),Ng=V(); { const c=new THREE.Color(),o={p:V(),d:V()}; for(let i=0;i<n;i++){ h(i,0,o); c.setScalar(o.lop<.7?.34:o.lop<1?.58:.88+.24*r()); I.setColorAt(i,c); } } sc.add(g); g.rotation.order='YXZ';
  return (t,{k=1,dau,nhin,ngang=0,gat=0,lan=0,s=1,co=1})=>{ g.position.set(0,0,0); g.scale.setScalar(s); T1.set(...dau); D.set(...nhin).sub(T1).normalize(); g.rotation.set(-Math.asin(D.y)+gat,Math.atan2(D.x,D.z)+ngang,lan); g.updateMatrixWorld(true); Ng.copy(O.TRO).applyMatrix4(g.matrixWorld); g.position.copy(T1).sub(Ng); g.updateMatrixWorld(true);
    I.userData.dat(t,(i,o)=>{ const [x,y,z,f,w]=C0[i]; h(i,t,o); o.p.applyMatrix4(g.matrixWorld); o.d.transformDirection(g.matrixWorld); o.n.transformDirection(g.matrixWorld); const e=ez(cl((k*1.55-f*.55)/1)); o.len=1; if(e<1)o.n.lerp(T1.set(0,1,0),1-e).normalize(); if(e<1){ Q.set(x+.08*Math.sin(t*2+f*9),y+.08*Math.sin(t*2.6+f*20),z); const xo=(1-e)*e*4,a=f*TAU+e*3; const px=o.p.x,py=o.p.y,pz=o.p.z; T1.set(px-Q.x,py-Q.y,pz-Q.z).normalize(); o.p.lerp(Q,1-e); o.p.x+=Math.cos(a)*xo*.8*w; o.p.y+=Math.sin(a)*xo*.8*w; o.d.lerp(T1,1-e*e); if(o.d.lengthSq()<1e-4)o.d.set(0,0,1); } o.s=s0*s*co*(.8+.4*f); }); return g; }; };
/** nước bắn, giọt văng tròn từ một điểm */
const vang=(sc,n,O_,{v=1.6,to=.022,mat,seed=6,g=5}={})=>{ const r=rng(seed),L_=net2(n).map(()=>{ const q=new THREE.Mesh(new THREE.SphereGeometry(1,12,9),mat||giot()); q.visible=false; sc.add(q); return [q,r()*TAU,.3+.9*r(),.3+r(),.5+.8*r()]; }); return (t,t0)=>L_.forEach(([q,a,h,u,s])=>{ const d=t-t0; q.visible=d>0&&d<.8; if(!q.visible)return; const y=O_[1]+v*u*d*1.3-g*d*d/2; if(y<.01){ q.visible=false; return; } q.position.set(O_[0]+Math.cos(a)*h*v*d,y,O_[2]+Math.sin(a)*h*v*d); q.scale.setScalar(to*s*(1-d/.9)); }); };
/** nón lá rời: nhấc nón ra khỏi đầu */
const NHA_=(sc,o={})=>XOM(sc,VANGX,{...G2,...o});
/** mẹt tre úp trên đầu: trả hàm đặt theo người */
const met_=sc=>{ const g=T_.met(.52); sc.add(g); return h=>{ h.updateMatrixWorld(true); const q=h.userData.head.getWorldQuaternion(new THREE.Quaternion()); g.position.set(...diem(h,0,.60,0,'head')); g.quaternion.copy(q); }; };

// ==== TẬP 23: CÁNH CỬA GIỮA ĐỒNG ====
const Z={}, SCREEN=(x,f)=>{ x.save(); x.globalCompositeOperation='screen'; f(); x.restore(); };
const LOE=(sc,x,y,z,s=1,o=.5,mau='#ffb45a')=>{ const q=TG.dom(mau,s,o); q.position.set(x,y,z); sc.add(q); return q; };
const LUAX={co:'#6f9c36',co2:'#567f2c',co3:'#8cb648'};
const LTAI=[.60,1.60,.08];   // tay trái đưa lên gãi tai trái (toạ độ thân)
const gaiTai=(t,f=1)=>V(LTAI[0]+.02*Math.sin(t*22*f),LTAI[1]+.045*Math.sin(t*22*f),LTAI[2]);
/** Sáu nhỏ: đầu cạo chừa chỏm trái đào, khăn rằn, quần vá, sún răng */
const DAO={hair:'dao',tai:1,shirt:'#8a4a34',pants:'#4a4650',skin:'#dd9a66',shoe:'#dd9a66'};
const sau=(sc,x=0,z=0,ry=0,s=.74)=>{ const h=khanRan(put(sc,DAO,x,0,z,s,ry)); K0(h); chan(sc,h,.32); K.va(h,[[.13,.78,.17,'#4f86a8',.2],[-.15,1.02,.14,'#c9a24a',-.15],[.10,1.00,.15,'#4f86a8',.15,-1]]); h.userData.sun=SUN(h); return h; };
const NA_=(h,t,o={},nen=0)=>{ if(['sad','worry'].includes(o.mood)){ h.userData.sun.visible=false; const l=lv('A',t); return P(h,t,{...o,level:l,mouth:l>.02?'open':(o.mouth==='smile'?'smile':'flat')}); } return NS_(h,h.userData.sun,t,'A',o,nen); };
const ongT=(sc,x=0,z=0,ry=0)=>chan(sc,K0(khanRan(put(sc,{...ONG,tai:1},x,0,z,.97,ry))));
/** má ông Sáu: áo bà ba tím sẫm, tóc búi, khăn rằn */
const MA_={hair:'side',hairColor:'#2a1c1a',shirt:'#8a4f7c',pants:'#2b2430',skin:'#ecb68c',lashes:true};
const ma=(sc,x=0,z=0,ry=0,s=.92)=>{ const h=khanRan(put(sc,MA_,x,0,z,s,ry)); K0(h); chan(sc,h,.36); const b=outlined(new THREE.SphereGeometry(.17,26,20),std('#2a1c1a',{roughness:.6}),.013),v=outlined(new THREE.TorusGeometry(.105,.026,10,26),std('#3a2622'),.007); b.scale.set(1.1,.95,.8); b.position.set(0,.06,-.50); v.position.set(0,.06,-.43); h.userData.head.add(b,v); const tr=outlined(new THREE.CylinderGeometry(.011,.011,.44,10),std('#d8b04a'),.005); tr.position.set(0,.06,-.52); tr.rotation.z=1.15; h.userData.head.add(tr); return h; };
/** đồng lúa bây giờ: khoảng trống quanh cửa để đứng */
const TRUAX3={...TRUAX,hemiI:1.95,keyI:4.2,nang:[-4.2,7.4,5.6]};
const DONG=(sc,m=VANGX,o={})=>{ if(m===TRUAX)m=TRUAX3;  const tr=o.trong_||((x,z)=>Math.abs(x)<1.55&&z>-.42&&z<3.6); L.lang(sc,{m,duong:0,hoa:0,co_:.10,phan:26,...LUAX,cay:[[-7,-17,5.6,.8],[8,-19,6,-.9],[-12,-24,6,.6]],nha:[[-8,-20,1.3,.5],[7,-24,1.3,-.5]],bui:[[-10,-19,1.6],[10,-21,1.7],[4,-23,1.5]],...o}); sc.userData.lu0=sc.children.length; const q=U.lua(sc,{loc:(x,z)=>!tr(x,z),...o.lua}); sc.userData.lu1=sc.children.length; return q; };
/** thời xưa bên kia cửa: lúa chín, đường đất nhỏ, sân, nhà lá, khói bếp */
const XU={...L.CHIEU,top:'#e39a44',mid:'#ffc56c',low:'#fff1c4',cloud:'#fff0cc',fog:'#ffdf9e',fogD:.013,key:'#ffd486',keyI:3.5,hemi:'#ffe7bd',ground:'#a07838',hemiI:1.62,nang:[4.6,5.4,-5.0]};
const XUA=(B,o={})=>{ const m=o.m||XU,ZN=o.ZN??-11; L.lang(B,{m,duong:0,hoa:0,co_:.10,phan:30,trong:[-30,30,-.10,30],co:'#c9ae52',co2:'#ab8a3c',co3:'#dcc672',cay:[[-3.6,ZN-1.5,5.6,.8],[3.9,ZN-3,6,-.9],[-8,ZN-8,6,.6]],nha:[],bui:[],...o});
  const dt=new THREE.Mesh(new THREE.PlaneGeometry(1.35,-ZN,1,1),std('#d9ab6c',{roughness:1})); dt.rotation.x=-PI/2; dt.position.set(0,.012,ZN/2-.1); dt.receiveShadow=true; const s=new THREE.Mesh(new THREE.CircleGeometry(4.2,60),std('#dcb074',{roughness:1})); s.rotation.x=-PI/2; s.scale.y=.72; s.position.set(0,.014,ZN+2.0); s.receiveShadow=true; B.add(dt,s);
  const san=(x,z)=>Math.abs(x)<.78||((x/4.3)**2+((z-ZN-2)/3.1)**2<1)||z>-.32; U.lua(B,{B:[-7,7,ZN-4,0],mau:['#e0b23a','#f0c850','#cf9f32','#ffe08a'],bong:'#ffdc74',nb:1300,may:.4,loc:(x,z)=>!san(x,z),...o.lua});
  const n=N2.nhaMo(B,0,ZN,0,1.45,{seed:4,mai:'#c49a52',sang:4}); n.mo(1); const b=J.luBe(.80); b.position.set(o.lx??-1.35,0.016,o.lz??ZN+3.6); b.scale.multiplyScalar(o.lk||1); B.add(b); const kh=U.hoi(B,16,{mau:'#fff2dc',op:.50,seed:3}); const k=new THREE.Group(); k.userData.tick=t=>kh(t+9,[.9,3.1,ZN-.6],{cao:4.2,to:1.7,rong:.12,nhanh:.13,lech:.9}); B.add(k); return {n,b}; };
const vit_=(sc,x=0,z=0,ry=0,k=.80,tr=1)=>{ const v=C.vit({}); v.position.set(x,0,z); v.rotation.y=ry; v.scale.setScalar(k); sc.add(v); if(tr){ const e=C.trungNo(.13,2); e.position.set(0,.30,.02); v.userData.dau.add(e); v.userData.trung=e; } return v; };
/** cầu: cánh cửa nằm ngang mương + miếng ván mục phía trước */
const CAU=(sc)=>{ const g=new THREE.Group(),l=U.canh(); g.add(U.khung(),l); g.rotation.x=-PI/2; g.position.set(0,.10,.42); sc.add(g); const v=J.vanMuc(.90,1.05); v.position.set(0,.045,1.02); sc.add(v); for(const s of[-1,1]){ const c=outlined(new THREE.CylinderGeometry(.06,.07,1.5,16),std('#6d4a2c'),.010); c.position.set(s*.62,-.72,.42); sc.add(c); } return {g,v}; };
const CANHCAU=(sc,m=VANGX,o={})=>{ L.nang(sc,m,{bong:7}); const s=J.muong(sc,{z0:-1.75,z1:1.35}); const kx=(x,z)=>z<-2.0||z>1.75; sc.add(L.coGio(1500,[-6,6,-6,5.4],{loc:kx,cao:[.10,.24]})); const f=U.lua(sc,{n:3000,B:[-8,8,-16,-3.0],nb:700,loc:(x,z)=>!(Math.abs(x)<.95&&z>-7),...o.lua}); if(o.truoc!==0)U.lua(sc,{n:700,B:[-7,7,2.6,6],nb:120,xa:0,seed:9,loc:(x,z)=>Math.abs(x)>1.5}); for(const [x,z,h,g] of[[-5,-13,5.6,.8],[5.5,-15,6,-.9]]){ const p=L.dua(Math.abs(x)|0,h,{nga:g}); p.position.set(x,0,z); sc.add(p); } const h=new THREE.Group(); sc.add(h); N2.nhaMo(sc,-4.2,-14,.4,1.2,{sang:0}); for(const [x,z,k,m_] of[[-3.4,-3.4,1.0,'#ff5a6e'],[3.5,-3.8,1.1,'#ffd23f'],[4.6,2.3,1.0,'#fff']]){ const b=L.buiCay(k,1,'#5ea338',m_); b.position.set(x,-.03,z); sc.add(b); } return {...s,...CAU(sc)}; };
/** gậy của ông trong tay trái (ngả về trước) */
const GAY=(sc,h,i=1)=>{ const o_=new THREE.Group(); DN.gayTre(o_); const g=o_.userData.gay; sc.add(g); g.scale.setScalar(h.scale.x); return (rx=0,rz=0,dy=0)=>{ h.updateWorldMatrix(true,true); const p=h.userData.an.tay[2+i].getWorldPosition(V()); g.position.copy(p); g.position.y+=dy; g.rotation.order='YXZ'; g.rotation.set(rx,h.rotation.y,rz); return g; }; };
/** ba tiếng gõ cửa trong 1 cảnh */
const GOC=[.16,.52,.66];

// ==== TẬP 24: KIẾN ====
const KN_=.13;  // cỡ kiến trong cảnh người (phóng to cho thấy rõ)
/** dòng kiến chảy theo đường f(u)->[x,y,z]. set(t,f,{v: vòng/giây, tu, den, rg}) */
const dongK=(sc,n,{s=KN_,rong=.20,ky=0,seed=4,bong=1,sang}={})=>{ const r=rng(seed),I=E.bay(sc,n,{ky,bong,...(sang?{sang}:{})}),L_=net2(n).map(i=>[(i+.6*r())/n,(r()-.5)*2,.80+.42*r(),r()*TAU]),A=V(),B_=V(); const f_=(t,f,{v=.06,tu=0,den=1,rg=rong,k=1}={})=>I.userData.dat(t,(i,o)=>{ const [p,e,q,z]=L_[i],u=((p+t*v)%1+1)%1; if(u<tu||u>den){ o.s=0; return; } A.set(...f(u)); B_.set(...f(Math.min(1,u+.006))); if(u>.994){ B_.set(...f(u-.006)); o.d.copy(A).sub(B_); } else o.d.copy(B_).sub(A); if(v<0)o.d.negate(); o.d.normalize(); o.p.copy(A); const w=e*rg+.10*rg*Math.sin(t*3+z); o.p.x-=o.d.z*w; o.p.z+=o.d.x*w; const a=.28*Math.sin(t*2.6+z); o.d.x+=a*o.d.z; o.d.z-=a*o.d.x; o.s=s*q*k*Math.min(1,(u-tu)*26,(den-u)*26); }); f_.I=I; return f_; };
/** kiến khiêng: đội n con dưới món đồ rộng w×d (tràn ra mép cho thấy). set(t,x,y,z,ry, hướng đi góc) */
const khieng=(sc,n,w,d,{s=KN_,ky=0,seed=7,tran=.55}={})=>{ const r=rng(seed),I=E.bay(sc,n,{ky,bong:0}),L_=net2(n).map(i=>{ const vien=i<n*tran; let x,z; if(vien){ const a=(i+.5*r())/(n*tran)*4,k=Math.floor(a),q=(a-k)*2-1; [x,z]=k===0?[q,1]:k===1?[1,-q]:k===2?[-q,-1]:[-1,q]; x*=1+.10*(r()-.3); z*=1+.10*(r()-.3); } else { x=2*r()-1; z=2*r()-1; } return [x*w/2,z*d/2,.85+.35*r(),(r()-.5)*.5]; }); const f_=(t,x,y,z,ry=0,di=0,k=1,cao)=>{ const c=Math.cos(ry),q_=Math.sin(ry); I.userData.dat(t,(i,o)=>{ const [a,b,q,e]=L_[i]; const X_=x+a*c+b*q_,Z_=z-a*q_+b*c; o.p.set(X_,cao?cao(X_,Z_):y,Z_); o.d.set(Math.sin(di+e),0,Math.cos(di+e)); o.s=s*q*k; }); }; f_.I=I; return f_; };
const LUNG=KN_*.40;  // món đồ nằm trên lưng kiến
/** đêm trăng để thấy rõ kiến */
const DEMK={...DEMX,top:'#08185a',mid:'#1d48a8',low:'#7f94e0',fog:'#3a66b4',fogD:.010,key:'#eef0ff',keyI:2.7,hemi:'#b4c6ff',ground:'#7a7aa2',hemiI:1.95,nang:[-4.2,5.4,5.6]};
const trangTo=(sc,x,y,z,R)=>{ const m=HL_.matTrang(R); m.position.set(x,y,z); m.traverse(o=>{ if(o.isMesh){ o.material=o.material.clone(); o.material.fog=false; if(o.material.emissive){ o.material.emissiveIntensity=.72; o.material.emissive.set('#fff0c0'); } } }); const q=TG.dom('#ffe9b0',R*5.2,.34); q.position.set(x,y,z-R*.8); sc.add(m,q); return m; };
/** mặt ván gỗ nhìn sát (thế giới của Mè): hai tấm ván cách nhau một khe rộng w theo trục z ở giữa */
const VANTO=(sc,m=TRUAX,{khe=1.5,dai=26,rong=22,sau=2.2,bong=8}={})=>{ L.nang(sc,m,{bong}); const map=N2.thoGo().clone(); map.wrapS=map.wrapT=THREE.RepeatWrapping; map.repeat.set(2.2,1); map.needsUpdate=true; const t=(z0,z1)=>{ const q=outlined(new THREE.BoxGeometry(dai,.9,z1-z0),std('#d29a5c',{map,roughness:.62}),.03); q.position.set(0,-.45,(z0+z1)/2); q.traverse(o=>o.receiveShadow=true); sc.add(q); return q; }; if(khe>0){ t(khe/2,khe/2+7); t(-khe/2-rong,-khe/2); const d=new THREE.Mesh(new THREE.PlaneGeometry(dai,khe+.6),new THREE.MeshBasicMaterial({color:'#170b08'})); d.rotation.x=-PI/2; d.position.y=-sau; sc.add(d); } else t(-rong,8); };
/** Mè */
const Mx_=(sc,x=0,y=0,z=0,ry=0,s=1)=>{ const m=E.me(); m.position.set(x,y,z); m.rotation.y=ry; m.scale.setScalar(s); sc.add(m); return m; };
const NHA3={nha:[[-3.2,-6.4,1.45,.42],[5.4,-12,1.25,-.5]],cay:[[3.9,-7.4,5.4,-.8],[-6.2,-9,6,.8],[2.0,-16,6,.6]],bui:[[1.9,-4.6,1.1,'#ff5a6e'],[3.6,-3.4,1.1,'#ffd23f'],[-4.8,-3.2,1.3,'#ff8ab0'],[4.9,-5.8,1.4]]};
/** gò tổ kiến ở gốc xoài: ụ đất có miệng, cạnh gốc cây */
const TO_=(sc,x,z,s=1)=>{ const g=new THREE.Group(),n=22,P_=[]; for(let i=0;i<=n;i++){ const u=i/n; P_.push(new THREE.Vector2(mix(.62,.085,Math.pow(u,.75)),.30*Math.sin(u*PI*.5))); } P_.push(new THREE.Vector2(.055,.27),new THREE.Vector2(.045,.12)); const e=new THREE.LatheGeometry(P_,46),p=e.attributes.position,r=rng(4); for(let i=0;i<p.count;i++){ const a=Math.atan2(p.getZ(i),p.getX(i)),k=1+.10*Math.sin(a*3+1)+.05*Math.sin(a*7); p.setX(i,p.getX(i)*k); p.setZ(i,p.getZ(i)*k); } e.computeVertexNormals(); const m=outlined(e,std('#b06a3c',{roughness:1,side:THREE.DoubleSide}),.010); g.add(m); const h=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,1),std('#c98250',{roughness:1}),260),O_=new THREE.Object3D(); for(let i=0;i<260;i++){ const a=r()*TAU,d=.10+.75*Math.sqrt(r()); O_.position.set(Math.cos(a)*d,d<.62?.30*Math.sin((1-Math.pow((d-.085)/.535,1.33))*PI*.5):.01,Math.sin(a)*d); O_.scale.setScalar(.012+.016*r()); O_.updateMatrix(); h.setMatrixAt(i,O_.matrix); } h.castShadow=true; g.add(h); const lo=new THREE.Mesh(new THREE.CircleGeometry(.06,20),new THREE.MeshBasicMaterial({color:'#1a0c08'})); lo.rotation.x=-PI/2; lo.position.y=.20; g.add(lo); g.position.set(x,0,z); g.scale.setScalar(s); sc.add(g); return g; };
const XOAI=(sc,x,z,s=1)=>{ const g=E.daTo({k:s*.62,seed:5,la:1500}); g.position.set(x,-.02,z); sc.add(g); return g; };
/** tia nắng xoè quanh một điểm (2D, phía sau chữ) */
const HATIA=(x,o,t,X,Y_,mau='255,240,170')=>{ const k=Math.min(1,t/.25); x.save(); x.globalCompositeOperation='screen'; x.translate(X*o.u,Y_*o.u); x.rotate(t*.25); for(let i=0;i<14;i++){ const g=x.createLinearGradient(0,0,0,-820*o.u*k); g.addColorStop(0,`rgba(${mau},0)`); g.addColorStop(.28,`rgba(${mau},.30)`); g.addColorStop(1,`rgba(${mau},0)`); x.fillStyle=g; x.rotate(TAU/14); x.beginPath(); x.moveTo(0,0); x.lineTo(-62*o.u,-820*o.u*k); x.lineTo(62*o.u,-820*o.u*k); x.fill(); } x.restore(); };

// ==== TẬP 25: GÀ VÀ MẶT TRỜI ====
/** gà đứng đất: set(t,{…}) đã gắn sẵn */
const GA=(sc,loai,x=0,y=0,z=0,ry=0,s=.80)=>{ const g=G5.ga(loai); g.position.set(x,y,z); g.rotation.y=ry; g.scale.setScalar(s); sc.add(g); return g; };
/** tiếng gáy: từ a tới b. ra {ngua, ha, phong, nham…}: hít trước .3s, rướn, há mỏ, rồi thả */
const GAY25=(t,a,b,o={})=>{ const h=ez((t-a+.34)/.26)*(1-ez((t-a-.05)/.2)),r=ez((t-a+.03)/.13)*(1-ez((t-b)/.24)),on_=t>a-.02&&t<b+.06; const v=on_?ml(t):0; return {ngua:r-.25*h*(1-r),phong:Math.max(1.0*h,.75*r),ha:on_?.45+.75*v:.0,nham:r>.45?1:0,run:r>.5?.7:0,xoe:2*r,cao:h,...o}; };
/** mồm bể tiếng của Tép: khựng, trợn mắt */
const BE=(t,e)=>{ const k=t-e; return k>-.30&&k<.25?{nham:0,to:.45,mi:-.5,cao:1,run:2.2,ngheo:.35*Math.sin((k+.3)*24)}:{}; };
const NUI_=(sc,L_)=>L_.map(([x,z,w,h,o={}])=>{ const m=G5.nui(w,h,{seed:Math.abs(x*3+z|0)+2,...o}); m.position.set(x,-.4,z); sc.add(m); return m; });
/** cảnh có mặt trời là nhân vật: núi xa, sao, đổi giờ liền mạch. gio(g,s) đặt giờ; vi:{X,W,Y0,H,Z} đường đi */
const TG25=(sc,{R=2.6,vi={},n=[[-13,-31,13,7.2],[2,-34,14,8.6],[16,-31,12,6.6]],den=0,sa=1,...o}={},mk=XOM,md=TR)=>{ const s=mk(sc,{...md,fogD:.0052},o); if(n)NUI_(sc,n); const m=G5.matTroi(R,den?{den}:{}); m.traverse(q=>{ if(q.isMesh)q.castShadow=false; }); sc.add(m); const S_=sa?G5.sao(sc,170,64):()=>{}, D_=G5.doiGio(sc),V_={X:0,W:9,Y0:2.2,H:15,Z:-40,...vi}; return {s,m,sao:S_,V_,gio(g,e={}){ D_(g,e); const h=((g%1)+1)%1; S_(cl((Math.abs(h-.5)-.29)/.06)); if(!e.dung){ m.position.set(...G5.viTri(h,V_)); m.visible=h>.17&&h<.83; } }}; };
/** một ngày sau mỗi tiếng gáy: a = lúc bật lên, d = dài một ngày. ra giờ trong ngày */
const NGAY=(t,L_,nen=.12)=>{ let g=nen; for(const [a,d] of L_)if(t>=a){ const u=cl((t-a)/d); g=mix(nen+.05,1+nen-.02,u<.5?.5*(1-Math.pow(1-2*u,1.7)):.5+.5*Math.pow(2*u-1,1.7)); } return g; };
/** hàng rào tre có thanh ngang phẳng để gà đi: mặt trên cao y */
const RAO25=(sc,x0,x1,z,y=1.05)=>{ const g=new THREE.Group(),m=std('#c9964c',{roughness:.7}),m2=std('#a87434',{roughness:.7}),r=rng(9); const doc=(X,Y,L_,R_,mm,rz)=>{ const q=outlined(new THREE.CylinderGeometry(R_,R_*1.05,L_,16),mm,.008); q.position.set(X,Y,z); q.rotation.z=rz; q.traverse(e=>e.castShadow=true); g.add(q); }; doc((x0+x1)/2,y-.045,x1-x0,.045,m,PI/2); doc((x0+x1)/2,y*.45,x1-x0,.032,m2,PI/2); for(let x=x0+.15;x<x1;x+=.62){ doc(x,y*.5-.05,y+.02,.040,m,.04*(r()-.5)); for(const Y of[y-.05,y*.45]){ const t=new THREE.Mesh(new THREE.TorusGeometry(.050,.010,8,18),std('#e8d09a')); t.position.set(x,Y,z); t.rotation.y=.8; g.add(t); } } sc.add(g); return y; };
/** độ cao nóc nhà ngay tại (x,z) */
const NOC=(sc,nha,x,z)=>{ sc.updateMatrixWorld(true); RC.set(V(x,30,z),V(0,-1,0)); RC.camera=null; const L_=[]; nha.traverse(q=>{ if(q.isMesh&&!q.isInstancedMesh)L_.push(q); }); const k=RC.intersectObjects(L_,false)[0]; return k?k.point.y:0; };
const NHA25=(sc,x,z,ry=0,s=1,mai='#c49a52')=>{ const h=N2.nhaMo(sc,x,z,ry,s,{sang:0,mai}).g; return h; };
/** một cọng lông rời */
const longG=(c='#12504e',l=.34)=>{ const g=new THREE.Group(); g.add(G5.thamLong([{p:V(0,0,l/2),n:V(0,1,0),d:V(0,0,-1),w:l*.34,l,c}],{r:.3,kim:.15})); return g; };
/** khói/hơi thở: L=[[t0,x,y,z,hướng x]] */
const HOI25=(sc,n=20,mau='#eaf2ff',a=.42)=>{ const L_=net2(n).map(()=>{ const s=new THREE.Sprite(new THREE.SpriteMaterial({map:TG.glow(),color:mau,transparent:true,depthWrite:false,fog:false})); s.visible=false; s.renderOrder=6; sc.add(s); return s; }); return (t,P_,{cao=.5,to=.35,d=1.1,k=1}={})=>L_.forEach((s,i)=>{ const p=P_[i%P_.length],u=((t/d+i/n*1.0+(i%P_.length)*.13)%1); s.visible=k>.02; s.position.set(p[0]+(p[3]||0)*u+.08*Math.sin(i*4+t*2)*u,p[1]+cao*u,p[2]+.05*Math.cos(i*3)); s.scale.setScalar(to*(.35+1.1*u)); s.material.opacity=a*k*Math.sin(PI*Math.min(1,u*1.05))*(1-u*.5); }); };
/** nét chữ nổ */
const NO=(x,o,s,X,Y,a,co=96,d=.8,mau='#ffe14a',z=-.06)=>{ let w=co*(.40*s.length+.70)+14; if(w>338){ co*=(338-14)/(w-14); w=338; } return sfx(x,o,s,Math.max(w+6,Math.min(714-w,X)),Y,a,{co,d,mau,xoay:z}); };
/** tấm mền mây: cụm mây dẹt lớn */
const MEN=(w=4,d=3,h=.55,seed=3)=>{ const r=rng(seed),L_=[],n=Math.round(40+w*d*2.2); for(let i=0;i<n;i++){ const a=((i+.5)/n*7.0%1-.5)*2+.08*(r()-.5),b=((Math.floor(i/n*7)+.5)/7-.5)*2+.16*(r()-.5),rr=Math.max(Math.abs(a),Math.abs(b)); const s=(.80+.60*r())*Math.sqrt(w*d/n)*1.12; const q=new THREE.SphereGeometry(s,20,16); q.scale(1,.92,1); q.translate(a*w*.5,h*(1-.75*rr*rr)+(r()-.5)*s*.7-s*.35,b*d*.5); L_.push(q); } const e=mergeG(L_),g=new THREE.Group(),m=new THREE.Mesh(e,new THREE.MeshStandardMaterial({color:'#f2e2cc',roughness:1,emissive:'#ffc890',emissiveIntensity:.05})),v=new THREE.Mesh(e,hullMat(.016,'#a07a62')); m.castShadow=m.receiveShadow=true; g.add(v,m); return g; };
/** râu dài của ông Sáu: nhiều lọn từ cằm rủ xuống, trải dài trên đất tới (0,0,zc) */
const RAUDAI=(h,sc,zc=2.0,n=13)=>{ h.updateWorldMatrix(true,true); const a=V(...diem(h,0,-.40,.40,'head')); const g=new THREE.Group(),r=rng(5); for(let i=0;i<n;i++){ const u=(i/(n-1)-.5)*2,w=.20*u,zz=zc*(1-.22*Math.abs(u))+.25*r(); const P_=[V(a.x+w*.55,a.y+.10,a.z+.03),V(a.x+w*1.05,a.y-.45,a.z+.13-.05*u*u),V(a.x+w*1.15,.46,a.z+.10),V(a.x+w*1.3+.03*(r()-.5),.10,a.z+.34),V(a.x+w*1.5+.06*(r()-.5),.055,mix(a.z+.4,a.z+zz,.5)),V(a.x+w*1.1+.10*(r()-.5),.045,a.z+zz)]; const c=new THREE.CatmullRomCurve3(P_),K_=36,e=new THREE.TubeGeometry(c,K_,.062,12),p=e.attributes.position; for(let k=0;k<=K_;k++){ const f=k/K_,q=c.getPointAt(f),s=(f<.12?.6+f*3.3:1)*(f>.72?Math.max(.12,1-(f-.72)*3.1):1); for(let j=0;j<=12;j++){ const m=k*13+j; p.setXYZ(m,q.x+(p.getX(m)-q.x)*s,q.y+(p.getY(m)-q.y)*s,q.z+(p.getZ(m)-q.z)*s); } } e.computeVertexNormals(); g.add(outlined(e,std(['#f4efe6','#e6dfd4','#fffaf2'][i%3],{roughness:.7}),.008)); } sc.add(g); return {g,a}; };
/** các cặp mắt chớp trong bóng tối (2D): L=[[X,Y,cỡ,lệch pha,màu tròng]] */
const MATDEM=(x,o,L_,t,look=[0,0])=>S2D(x,o,()=>L_.forEach(([X,Y,s,p,mau='#17100c',xa=.62])=>{ const c=(t*1.0+p)%1.55,m=c<.13?Math.abs(c/.065-1):1; if(m<.12){ x.strokeStyle='#5a5a78'; x.lineWidth=s*.10; for(const q of[-1,1]){ x.beginPath(); x.moveTo(X+q*s*xa-s*.40,Y); x.lineTo(X+q*s*xa+s*.40,Y); x.stroke(); } return; } for(const q of[-1,1]){ x.save(); x.translate(X+q*s*xa,Y); x.scale(1,m); x.fillStyle='#fffaf0'; x.beginPath(); x.arc(0,0,s*.50,0,7); x.fill(); x.fillStyle=mau; x.beginPath(); x.arc(look[0]*s*.18,look[1]*s*.18,s*.24,0,7); x.fill(); x.fillStyle='#fff'; x.beginPath(); x.arc(look[0]*s*.18-s*.08,look[1]*s*.18-s*.09,s*.07,0,7); x.fill(); x.restore(); } }));
const LAMP=(sc,x,y,z,I=4,d=6)=>{ const l=lamp(); l.position.set(x,y,z); const L_=[]; l.traverse(q=>{ if(q.isPointLight)L_.push(q); }); L_.forEach(q=>q.removeFromParent()); sc.add(l); const f=luaHat(sc,x,y+.32,z,I,d); return {l,set:f}; };

// ==== TẬP 26: MÈO MƯỚP ====
const DEMN={...DEM2,top:'#040c34',mid:'#0f2768',low:'#2c4488',fog:'#1c3366',keyI:1.25,hemi:'#8ea6e8',hemiI:1.05,nang:[-3.6,5.6,5.8]};
const NUIDEN=(sc)=>NUI_(sc,[[-13,-31,13,7.2,{mau:'#33476e',mau2:'#26385c',da:'#4a5a80'}],[1.6,-33,13,9.4,{mau:'#33476e',mau2:'#26385c',da:'#4a5a80'}],[16,-31,12,6.6,{mau:'#33476e',mau2:'#26385c',da:'#4a5a80'}]]);
const DEM26={...DEMX,top:'#07185c',mid:'#1c4aa8',low:'#7d94e2',fog:'#3463b0',fogD:.011,keyI:2.2,hemiI:1.65};
const SANDEM=(sc,o={},m=DEM26)=>{ SAN(sc,m,{hoa:20,...o}); nhuom(sc,'#8294de'); G5.sao(sc,220,60,5)(1); return NUIDEN(sc); };
/** đuôi: chui dần ra theo đường có sẵn */
const DUOI=(sc,R=.045,n=64,o)=>{ const d=MD.duoi(R,n,o); sc.add(d); d.userData.n=n; return d; };
const moc=(d,w,L_,a=0)=>{ const n=d.userData.n; d.userData.dung(w.khuc(a,a+Math.max(.02,L_),n),Math.max(.02,L_)); };
const MEO=(sc,x=0,y=0,z=0,ry=0,s=.85,o)=>{ const m=MD.meo(o); m.position.set(x,y,z); m.rotation.y=ry; m.rotation.order='YXZ'; m.scale.setScalar(s); sc.add(m); return m; };
/** hai điểm gốc đuôi của mèo (để làm đầu đường cong) */
const GOCD=m=>{ const [a,h]=m.userData.gocTG(),k=m.scale.x; return [a.clone().addScaledVector(h,-.05*k),a.clone().addScaledVector(h,.12*k)]; };
const noiD=(d,m,P_,s)=>d.userData.dat([...GOCD(m),...P_],s);
/** cú PHỤT: 0 -> 1 vọt lố rồi rung về */
const VOT=(t,a,d=.16)=>{ const q=t-a; return q<=0?0:q<d?1.12*ez(q/d):1+.12*Math.exp(-(q-d)*7)*Math.cos((q-d)*26); };
const CHU=(sc,i,x=0,y=0,z=0,ry=0,s=.55,o={})=>{ const c=MD.chuot({mau:['#9a93a8','#b08a6a','#7a86a0'][i%3],p:i*2.1,...o}); c.position.set(x,y,z); c.rotation.y=ry; c.scale.setScalar(s); sc.add(c); return c; };
/** vách ván có lỗ (cửa sổ / cửa) */
const VACH=(sc,z,{w=9,h=3.4,cx=0,cy=1.7,cw=1.7,ch=1.5,mau='#a8703a',khung='#7a4a24'}={})=>{ const g=new THREE.Group(),n=Math.round(w/.36); g.position.z=z; for(let i=0;i<n;i++){ const x=-w/2+(i+.5)*w/n,ww=w/n-.012,m_=new THREE.Color(mau).multiplyScalar(.86+.22*((i*7%5)/5)); if(Math.abs(x-cx)<cw/2){ const a=cy-ch/2,b=h-(cy+ch/2); if(a>.05)N2.van(ww,a,.07,m_,x,a/2,0,g); if(b>.05)N2.van(ww,b,.07,m_,x,h-b/2,0,g); } else N2.van(ww,h,.07,m_,x,h/2,0,g); } for(const s of[-1,1]){ N2.van(.12,ch+.24,.16,khung,cx+s*(cw/2+.04),cy,0,g); if(s>0||cy-ch/2>.05)N2.van(cw+.2,.12,.16,khung,cx,cy+s*(ch/2+.04),0,g); } sc.add(g); return g; };
/** ống cống xi măng nằm dọc trục z */
const CONG=(sc,z0,z1,r=1.0,y=1.15)=>{ const L_=Math.abs(z1-z0),m=std('#a9a39a',{roughness:.95,side:THREE.DoubleSide}),g=new THREE.Group(),e=new THREE.CylinderGeometry(r,r,L_,56,1,true).rotateX(PI/2),e2=new THREE.CylinderGeometry(r*1.16,r*1.16,L_,56,1,true).rotateX(PI/2); const a=new THREE.Mesh(e,m),b=outlined(e2,std('#b8b1a4',{roughness:.95}),.02); a.receiveShadow=true; g.add(a,b); for(const s of[-1,1]){ const v=outlined(new THREE.TorusGeometry(r*1.10,r*.13,16,60),std('#c4bcae',{roughness:.9}),.014); v.position.z=s*L_/2; g.add(v); } g.position.set(0,y,(z0+z1)/2); sc.add(g); return g; };
/** méo khung hình như nhìn qua mặt nước */
let CV2; const GON=(x,o,k=1,y0=0,y1=1)=>{ if(k<=.01)return; const c=x.canvas; CV2??=document.createElement('canvas'); if(CV2.width!==c.width||CV2.height!==c.height){ CV2.width=c.width; CV2.height=c.height; } const q=CV2.getContext('2d'); q.drawImage(c,0,0); const h=Math.max(2,Math.round(4*o.u)),A=9*o.u*k; for(let y=Math.floor(y0*o.H);y<y1*o.H;y+=h){ const v=y/o.u,d=A*(Math.sin(v*.021+o.t*5.1)+.6*Math.sin(v*.052-o.t*7.3)+.35*Math.sin(v*.11+o.t*9.7)),dy=A*.7*Math.sin(v*.034+o.t*4.2); x.drawImage(CV2,0,Math.max(0,Math.min(o.H-h,y+dy)),o.W,h,d-A*2,y,o.W+A*4,h+1); } };
/** vòng gợn nước loang (2D, cộng sáng) */
const VONGNUOC=(x,o,X,Y_,a,k=1,n=4)=>SCREEN(x,()=>{ for(let i=0;i<n;i++){ const q=(o.t-a-i*.28)/1.5; if(q<=0||q>=1)continue; x.lineWidth=(9*(1-q)+2)*o.u; x.strokeStyle=`rgba(190,235,255,${.55*k*(1-q)})`; x.beginPath(); x.ellipse(X*o.u,Y_*o.u,560*q*o.u,560*q*o.u,0,0,7); x.stroke(); } });
/** quần áo bằng vải mềm: ve hình lên canvas, cắt theo hình, phất theo gió */
const VAI=(loai,mau='#e8655a',s=1)=>{ const W_=512,cv=document.createElement('canvas'); cv.width=cv.height=W_; const x=cv.getContext('2d'); x.lineJoin='round'; x.lineCap='round'; const P2=new Path2D(); if(loai==='ao'){ P2.moveTo(150,20); P2.quadraticCurveTo(256,86,362,20); P2.lineTo(492,96); P2.lineTo(446,214); P2.lineTo(384,186); P2.lineTo(394,486); P2.lineTo(118,486); P2.lineTo(128,186); P2.lineTo(66,214); P2.lineTo(20,96); P2.closePath(); } else if(loai==='quan'){ P2.moveTo(120,18); P2.lineTo(392,18); P2.lineTo(428,490); P2.lineTo(284,490); P2.lineTo(256,190); P2.lineTo(228,490); P2.lineTo(84,490); P2.closePath(); } else P2.roundRect(16,16,480,480,14); x.fillStyle=mau; x.fill(P2); x.save(); x.clip(P2); if(loai==='khan'){ x.fillStyle='#2a2230'; for(let i=0;i<16;i++)for(let j=0;j<16;j++)if((i+j)%2)x.fillRect(i*32,j*32,32,32); } else if(loai==='hoa'){ const r=rng(6); for(let i=0;i<34;i++){ const X=30+452*r(),Y_=30+452*r(); x.fillStyle=i%3?'#fff3c8':'#ffd23f'; for(let k=0;k<5;k++){ x.beginPath(); x.arc(X+11*Math.cos(k*1.257),Y_+11*Math.sin(k*1.257),9,0,7); x.fill(); } x.fillStyle='#e8553a'; x.beginPath(); x.arc(X,Y_,7,0,7); x.fill(); } } x.globalAlpha=.16; x.strokeStyle='#000'; x.lineWidth=16; for(const u of[.32,.5,.70]){ x.beginPath(); x.moveTo(W_*u,60); x.quadraticCurveTo(W_*(u+.05),W_*.5,W_*(u-.02),W_); x.stroke(); } x.globalAlpha=1; if(loai==='ao'){ x.strokeStyle='rgba(40,16,10,.55)'; x.lineWidth=7; x.beginPath(); x.moveTo(256,60); x.lineTo(256,486); x.stroke(); x.fillStyle='#fff6e0'; for(let i=0;i<4;i++){ x.beginPath(); x.arc(256,120+i*94,11,0,7); x.fill(); x.stroke(); } x.strokeRect(150,330,76,84); x.strokeRect(286,330,76,84); } x.restore(); x.strokeStyle='#2a140e'; x.lineWidth=13; x.stroke(P2);
  const tx=new THREE.CanvasTexture(cv); tx.colorSpace=THREE.SRGBColorSpace; tx.anisotropy=8; const e=new THREE.PlaneGeometry(s,s,20,20); e.translate(0,-s/2,0); const p=e.attributes.position,B_=p.array.slice(),m=new THREE.Mesh(e,new THREE.MeshStandardMaterial({map:tx,alphaTest:.5,side:THREE.DoubleSide,roughness:.92})); m.castShadow=m.receiveShadow=true; m.customDepthMaterial=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking,map:tx,alphaTest:.5}); m.userData.gio=(t,k=1,pha=0)=>{ for(let i=0;i<p.count;i++){ const X=B_[i*3],Y_=B_[i*3+1],u=-Y_/s; p.setXYZ(i,X+.05*s*u*Math.sin(t*4+pha)*k,Y_+.02*s*u*k,(.16*u*Math.sin(t*5.2+pha-u*2.6+X*2.2/s)+.10*u*u*Math.sin(t*3.1+pha))*s*k+.03*s*Math.sin(X/s*9)); } p.needsUpdate=true; e.computeVertexNormals(); }; m.userData.gio(0); return m; };
/** chiếc dép to có lỗ */
const DEPLO=(k=1)=>{ const s=new THREE.Shape(); s.moveTo(0,-.62); s.bezierCurveTo(.27,-.62,.25,-.30,.22,-.08); s.bezierCurveTo(.20,.12,.35,.24,.29,.46); s.bezierCurveTo(.22,.69,-.18,.70,-.26,.48); s.bezierCurveTo(-.32,.26,-.20,.10,-.22,-.08); s.bezierCurveTo(-.25,-.30,-.27,-.62,0,-.62); const h=new THREE.Path(),r=rng(12); for(let i=0;i<=30;i++){ const a=-i/30*TAU,q=.128*(1+.10*Math.sin(a*5+1)+.07*Math.sin(a*9)); h[i?'lineTo':'moveTo'](.02+Math.cos(a)*q,.24+Math.sin(a)*q*1.05); } s.holes.push(h); const g=new THREE.Group(),L_=(d,z,c)=>{ const e=new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:.012,bevelThickness:.012,bevelSegments:3,curveSegments:24}); e.translate(0,0,z); return outlined(e,std(c,{roughness:.75}),.010); }; g.add(L_(.045,.0,'#3f7fc0'),L_(.020,-.055,'#f4e6c8')); for(const [y,a] of[[-.40,.0],[-.28,0],[-.16,0],[-.04,0],[.52,0]]){ const q=outlined(new THREE.CapsuleGeometry(.014,.22,6,12).rotateZ(PI/2),std('#2f639c'),.003); q.position.set(0,y,.058); g.add(q); } g.scale.setScalar(k); return g; };
/** khúc cá kho */
const CAKHO=(k=1)=>{ const g=new THREE.Group(),s=new THREE.Shape(); s.absellipse(0,0,.20,.135,0,PI*2); const e=new THREE.ExtrudeGeometry(s,{depth:.045,bevelEnabled:true,bevelSize:.022,bevelThickness:.022,bevelSegments:5,curveSegments:40}).rotateX(-PI/2); g.add(outlined(e,std('#8f5426',{roughness:.25}),.010)); const t=new THREE.Mesh(new THREE.CircleGeometry(1,40).rotateX(-PI/2),std('#e0a25c',{roughness:.45})); t.scale.set(.165,1,.105); t.position.y=.069; g.add(t); for(let i=0;i<4;i++){ const v=new THREE.Mesh(new THREE.TorusGeometry(.05+.034*i,.0055,8,40,PI*.9).rotateX(-PI/2),std('#a85a24',{roughness:.4})); v.scale.z=.62; v.position.set(0,.072,.01); v.rotation.y=.2; g.add(v); } const x=outlined(new THREE.SphereGeometry(.024,16,12),std('#f6ead0'),.005); x.position.set(0,.075,0); g.add(x); for(const [a,b,r] of[[.10,.03,.4],[-.09,-.04,1.2],[.02,-.07,2.2]]){ const o=outlined(new THREE.TorusGeometry(.024,.009,8,20).rotateX(PI/2),std('#e02a1c',{roughness:.25}),.003); o.position.set(a,.081,b); o.rotation.y=r; g.add(o); } g.scale.setScalar(k); return g; };
/** mèo ướt nhẹp: lông bết, sẫm màu */
const uotMeo=(m,k)=>m.userData.U.forEach(u=>{ u.DAI.userDai??=u.DAI.value; u.DAI.value=u.DAI.userDai*mix(1,.42,k); u.A.value.set(MD.CAM).multiplyScalar(mix(1,.50,k)); u.B.value.set(MD.NAU).multiplyScalar(mix(1,.45,k)); u.C.value.set(MD.KEM).multiplyScalar(mix(1.12,.66,k)); });
const VAN=(sc,n,o)=>{ const O=[0,0,0],f=vang(sc,n,O,o); return (t,x,y,z,t0)=>{ O[0]=x; O[1]=y; O[2]=z; f(t,t0); }; };

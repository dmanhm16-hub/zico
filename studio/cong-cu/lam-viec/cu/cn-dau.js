// "Treo gì bán nấy" — phim 13 của kênh Xóm Lá. Chợ nổi: Tèo bán khóm, lỡ bán luôn chiếc ghe có ông Sáu đang ngủ. Truyện hư cấu.
import * as THREE from 'three';
import { sang4 } from '../src/ve4.js';
sang4();
import { std, outlined } from '../src/character.js';
import { rng } from '../src/world.js';
import { put, P, V, SAU, MAN, FOLK } from './con-do.js';
import { TEO, NA } from './di-tre.js';
import { BATU, BI, khanRan } from './chen-com.js';
import * as C from '../src/cho.js';
import * as M from '../src/may-quay.js';
import * as D from '../src/tin-don.js';
import * as L from '../src/lang-que.js';
import * as T_ from '../src/troi.js';
import * as K from '../src/cho-noi.js';
import { saoChoang, tuaLai, toe } from '../src/doi-nguoi.js';
import GIONG from './cho-noi.giong.json';
import MIENG from './cho-noi.mieng.json';
const TAU=6.2832, PI=Math.PI, { cl, ez, nay, bui, vongBui, vach, nhan }=C, { quay, vongQuanh, vertigo, datMay, beGio, on }=M, { tiaNang, loe }=L, { SAN, BM, SA, CH }=K, mix=(a,b,k)=>a+(b-a)*k, sm=(t,a,d)=>ez((t-a)/d);
const LOI=[]; { let a=0; for(const g of GIONG){ for(const r of g.loi)LOI.push([r.v,a+r.a,a+r.het+.05]); a+=g.dur; } }
const ml=t=>MIENG[Math.max(0,Math.round(((film.T0||0)+t)*60))]||0;
const lv=(v,t)=>{ const T=(film.T0||0)+t; if(!LOI.some(([w,a,b])=>v.includes(w)&&T>=a&&T<b))return 0; const e=ml(t); return e>.10?.28+.72*e:0; };
const N=(h,t,v,s={})=>P(h,t,{...s,level:lv(v,t)});
const net2=n=>[...Array(n)].map((_,i)=>i), W3=new THREE.Vector3(), wp=(g,x,y,z)=>{ g.updateWorldMatrix(true,false); return g.localToWorld(W3.set(x,y,z)).toArray(); }, cong=(a,b)=>a.map((v,i)=>v+b[i]);
const bup=(t,f,b=.10)=>b*Math.abs(Math.sin(t*f*PI));
const lon=(h,x,y,z,a)=>{ const c=1.12*h.scale.y; h.rotation.x=a; h.position.set(x,y-Math.cos(a)*c,z-Math.sin(a)*c); };
const S2D=(x,o,f)=>{ x.save(); x.scale(o.u,o.u); f(); x.restore(); };
const chieu2=(o,p)=>{ const v=new THREE.Vector3(...p).project(o.cam); return [(v.x*.5+.5)*720,(-v.y*.5+.5)*720*o.H/o.W]; };
const chop=(x,o,a,d=.22,mau='#fff')=>{ const k=o.t-a; if(k<0||k>d)return; x.save(); x.globalAlpha=1-k/d; x.fillStyle=mau; x.fillRect(0,0,o.W,o.H); x.restore(); };
const ZZ=(x,o,X0,Y0,co=1)=>S2D(x,o,()=>{ x.textAlign='center'; for(let i=0;i<3;i++){ const k=((o.t*.5+i/3)%1); x.globalAlpha=Math.sin(k*PI); x.font=`800 ${(38+44*k)*co}px Ttl`; x.lineWidth=10; x.lineJoin='round'; x.strokeStyle='#20140f'; x.fillStyle='#fff'; const a=X0+70*k*co+14*Math.sin(k*9),b=Y0-150*k*co; x.strokeText('Z',a,b); x.fillText('Z',a,b); } });
// ---- người trên ghe. ry = hướng nhìn trong THẾ GIỚI
const ONGD={...SAU,hat:null,skin:'#e6ac80',shirt:'#8a5f3c'}, COBAY={shirt:'#8a4fb8',pants:'#2a2340',hat:'non',quai:'#ff9cc0',hair:'long',blush:true,skin:'#e8b088'};
const len=(g,o,s,x=0,z=0,ry=0,y=SAN)=>put(g,o,x,y,z,s,ry-g.rotation.y);
const teo=(g,x,z,ry,y)=>len(g,TEO,.86,x,z,ry,y), ong=(g,x,z,ry,y)=>khanRan(len(g,ONGD,.97,x,z,ry,y)), batu=(g,x,z,ry,y)=>len(g,BATU,.95,x,z,ry,y), cobay=(g,x,z,ry,y)=>len(g,COBAY,.95,x,z,ry,y);
/** ông Sáu nằm ngủ, đầu gối lên gối ngay cửa mui. trả về {h,ngu(t,{mo})} */
const nguOng=(g,o={})=>{ const G=new THREE.Group(); G.position.set(o.x??-.05,SAN,o.z??-.86); G.rotation.y=PI; g.add(G); if(g.userData.goi)g.userData.goi.position.z=(o.z??-.86)+.96; const h=khanRan(put(G,ONGD,0,0,0,.97,0)); lon(h,0,.33,0,-1.50); return {h,G,ngu:(t,s={})=>{ const n=Math.sin(t*2.2); P(h,t,{frozen:true,mood:'calm',blinkAt:t-.05,level:lv('S',t)||(n>.1?.18+.22*n:0),mouth:'flat',tayThan:[V(-.13,.80,.33),V(.13,.92,.35)],...s}); h.userData.bob.scale.set(1,1,1+.05*n); }}; };
const vit=(sc,x=0,z=0,k=1,ry=0,y=0)=>{ const v=C.vit({}); v.position.set(x,y,z); v.scale.setScalar(k); v.rotation.y=ry; sc.add(v); return v; };
/** cầm vật bằng tay (0 trái, 1 phải); dy nâng vật lên khỏi lòng bàn tay */
const cam=(h,vat,i=1,dy=.12)=>{ (h.userData.sc||h.parent).add(vat); return (rx=0,ry=0,rz=0)=>{ h.updateWorldMatrix(true,true); h.userData.an.tay[2+i].getWorldPosition(W3); vat.parent.worldToLocal(W3); vat.position.copy(W3); vat.position.y+=dy; vat.rotation.set(rx,ry,rz); ne(h,vat); }; };
/** đẩy vật cầm ra khỏi đầu và thân người cầm (khối bầu dục), để không bao giờ dính vào mặt */
const ne=(h,vat)=>{ if(vat.userData.bk==null){ const q=vat.rotation.clone(); vat.rotation.set(0,0,0); vat.updateWorldMatrix(true,true); const b=new THREE.Box3().setFromObject(vat).getSize(new THREE.Vector3()); vat.userData.bk=Math.min(b.x,b.z)*.5; vat.rotation.copy(q); } const s=h.getWorldScale(new THREE.Vector3()).x,b=h.userData.bob; const p=vat.parent.localToWorld(vat.position.clone()); for(const [y,R] of [[1.94,.50],[.98,.37]]){ const c=b.localToWorld(new THREE.Vector3(0,y,.03)),d=p.clone().sub(c),k=y>1.5?1:.8; d.y*=k; const l=d.length(),m=R*s+vat.userData.bk*.96; if(l<m&&l>.001){ d.multiplyScalar(m/l-1); d.y*=.4; p.add(d); } } vat.position.copy(vat.parent.worldToLocal(p)); };
const nhay=(h,p0,p1,k,cao=1.1)=>{ h.position.set(mix(p0[0],p1[0],k),mix(p0[1],p1[1],k)+cao*4*k*(1-k),mix(p0[2],p1[2],k)); };
// ---- ghe hàng xóm
const FO=i=>FOLK[i%FOLK.length];
const GH=[['bi','#2f5fa8'],['cam','#7a4fa8'],['cai','#a83a5a'],['dua','#3f8a3a'],['chuoi','#c8742a'],['khoai','#3a7f9a'],['khom','#8a3a3a']];
const them=(T,i,x,z,ry,o={})=>{ const [n,m]=GH[i%7],g=T.them(K.gheHang(n,m,o.g),x,z,ry,{v:o.v||0,s:o.s||.95}); if(o.nguoi!==0){ const h=len(g,FO(i*3+1),.92,.18,i%2?1.92:-.10,ry+(o.quay||0)); h.userData.tick=t=>P(h,t,{pose:['idle','hip','wave'][i%3],mood:i%2?'happy':'calm',mouth:'smile',seed:i*3.1}); } return g; };
/** chợ: nền có sẵn các ghe quanh. nen = danh sách [loại,x,z,hướng] */
const NEN=[[0,-4.6,-6.0,.9],[3,4.6,-7.4,-.9],[1,-1.6,-11,1.35],[4,6.6,-12,.4],[2,-7.4,-10.5,-.5]];
const CHO=(sc,m,o={})=>{ const T=K.choNoi(sc,{m,...o}); (o.nen||NEN).forEach(([i,x,z,r,v])=>them(T,i,x,z,r,{v})); return T; };
const HUT=(T,x,z,ry,o={})=>{ const g=T.them(K.ghe({mau:'#c2405a',L:3.0,w:1.05,mui:[-2.2,-.62],beo:o.beo??3.7,beoX:.55,beoZ:1.45}),x,z,ry,o); const n=D.noiChe(); n.scale.setScalar(1.05); n.position.set(-.52,SAN,.62); g.add(n); const b=K.bien('HỦ TIẾU','#ffe27a','#b0281c',430); b.scale.setScalar(2.1); b.position.set(0,2.32,-.59); g.add(b); const b2=K.bien('HỦ TIẾU','#ffe27a','#b0281c',430); b2.scale.setScalar(1.9); b2.position.set(-1.10,1.42,-1.25); b2.rotation.y=-PI/2; g.add(b2); const kh=D.khoi(g,-.52,1.15,.62,12,.8); net2(4).forEach(i=>{ const t=K.toHu(); t.position.set(.62-.02*i,SAN+.02,-.05+.0*i); t.position.y+=i*.075; t.scale.setScalar(.95); if(i<3)t.children.slice(1).forEach(q=>q.visible=false); g.add(t); }); g.userData.noiNau=n; g.userData.khoi=kh; if(g.userData.beo&&o.do!==0){ const M=g.userData.beo.userData.moc; M[1].add(K.treo(K.quan('#4f86d8',1.25),.10,-.06)); M[2].add(K.treo(K.ao('#ff9a3c',1.15),.10,-.10)); } const tk=g.userData.tick; g.userData.tick=t=>{ tk?.(t); n.userData.set?.(t); kh(t,o.hoi??.30); }; return g; };
const SEVEN=(T,x,z,ry,o={})=>T.them(K.xuong('#c06aa0',1.95,.62),x,z,ry,o);
const GS=(T,x=0,z=0,ry=.45,o={},e={})=>T.them(K.gheSau(o),x,z,ry,e);
/** dây kéo võng xuống: f(a,b) mỗi khung */
const day=(sc,r=.018,vong_=.22)=>{ const m=new THREE.Mesh(new THREE.BufferGeometry(),std('#d9b36a',{roughness:.9})); m.frustumCulled=false; sc.add(m); return (a,b,v=vong_)=>{ m.geometry.dispose(); m.geometry=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(net2(9).map(i=>{ const k=i/8; return V(mix(a[0],b[0],k),mix(a[1],b[1],k)-v*4*k*(1-k),mix(a[2],b[2],k)); })),24,r,7); }; };
const VIT=(v,t,s={})=>v.userData.set(t,{mood:'calm',...s});
const co=(sc,n,F)=>{ const L_=net2(n).map(i=>{ const c=T_.conCo(); c.scale.setScalar(1.3); sc.add(c); return c; }); return t=>L_.forEach((c,i)=>{ const [p,ry]=F(t,i); c.position.set(...p); c.rotation.y=ry; c.userData.set(t,{seed:i*.7}); }); };
// ==== PHIM ====
/** cái vá múc canh làm mái chèo */
const vaCanh=()=>{ const g=new THREE.Group(),m=std('#a8743a',{roughness:.6}); const c=outlined(new THREE.CylinderGeometry(.022,.026,1.15,10),m,.009); c.position.y=-.28; g.add(c); const b=outlined(new THREE.SphereGeometry(.15,24,12,0,TAU,PI*.45,PI*.55),std('#cfd8e0',{metalness:.4,roughness:.3,side:THREE.DoubleSide}),.009); b.position.set(0,-.86,.02); g.add(b); return g; };
/** nước bắn liên tục phía sau: F(t) = điểm phun trong thế giới; v = hướng văng */
const phun=(sc,n,F,v=[-1.6,2.6,0],r0=.05)=>{ const g=new THREE.SphereGeometry(1,10,8),r=rng(9),A=new THREE.InstancedMesh(g,std('#dff6fb',{roughness:.15,emissive:'#8fd8e8',emissiveIntensity:.35}),n),B=new THREE.InstancedMesh(g,new THREE.MeshBasicMaterial({color:'#2b7f92',side:THREE.BackSide}),n),o=new THREE.Object3D(); A.frustumCulled=B.frustumCulled=false; sc.add(A,B); const R=net2(n).map(()=>[r()-.5,r(),r()-.5,.4+r()]); return (t,k=1)=>{ R.forEach(([a,b,c,s],i)=>{ const q=((t*1.7+i/n)%1),d=q*.62,p=F(t-d); const sz=k*r0*s*(1-q*.6)*(p?1:0)+1e-5; o.position.set((p?.[0]||0)+(v[0]+a*1.7)*d,(p?.[1]||0)+(v[1]*(.5+b*.8))*d-4.6*d*d,(p?.[2]||0)+(v[2]+c*2.2)*d); o.scale.setScalar(sz); o.updateMatrix(); A.setMatrixAt(i,o.matrix); o.scale.setScalar(sz*1.22+.0001); o.updateMatrix(); B.setMatrixAt(i,o.matrix); }); A.instanceMatrix.needsUpdate=B.instanceMatrix.needsUpdate=true; }; };
/** cụm rượt đuổi: thau + Tèo + vịt máy đuôi tôm. set(t,[x,z],ry,{v,mood,level,look,quac}) */
const THAU=(T,sc,o={})=>{ const G=new THREE.Group(),t0=K.thau(); t0.scale.setScalar(1.22); G.add(t0); sc.add(G); const h=put(t0,TEO,0,.04,.02,.86/1.22,0),v=vit(G,0,o.xa??-1.02,1.15,0,-.20),w=vaCanh(); sc.add(w); if(T)T.nuoc.userData.ghe.push({o:G,L:.62,w:.60,v:o.v??3,an:1}); return {G,h,v,w,t0,set:(t,p,ry,s={})=>{ G.position.set(p[0],s.y||0,p[1]); G.rotation.y=ry; t0.rotation.set((s.nga??-.10)+.05*Math.sin(t*13),0,(s.ngh||0)+.06*Math.sin(t*9)); t0.position.y=.05+.04*Math.abs(Math.sin(t*12)); VIT(v,t,{vo:s.vo??1,nhipVo:9,ha:s.ha??0,mood:s.vm||'squint',vuon:.5,ngoi:0,...(s.vit||{})}); const c=Math.sin(t*9); P(h,t,{mood:'shock',mouth:'flat',look:[0,.1],lean:-.06,...s.teo,level:s.level??lv('T',t),tayThan:s.tay||[V(-.30,1.18+.10*c,.50),V(.22,.92+.10*c,.55)]}); G.updateMatrixWorld(true); h.userData.an.tay[2].getWorldPosition(W3); const a=W3.clone(); h.userData.an.tay[3].getWorldPosition(W3); w.position.copy(a).lerp(W3,.6); w.quaternion.setFromUnitVectors(V(0,1,0),a.sub(W3).normalize()); w.visible=s.va!==false; }}; };
/** Tèo tự treo mình lên cây sào: dây buộc ngang lưng, bảng BÁN trước ngực. set(t, tư thế, biên độ, tay) */
const TREO=(T,sc)=>{ const g=GS(T,0,0,.12,{la:0,hang:[-.86,-.3,.2,.9],tang:2}),b=g.userData.beo,mc=b.userData.moc[0],x=new THREE.Group(); mc.add(x); const h=put(x,TEO,0,-2.42,.44,.86,-g.rotation.y),d=new THREE.Mesh(new THREE.CylinderGeometry(.018,.018,1.66,8),std('#d9b36a')); d.position.set(0,-.83,.035); d.rotation.x=-.03; x.add(d); const dai_=outlined(new THREE.TorusGeometry(.335,.026,10,48),std('#d9b36a'),.008); dai_.rotation.x=PI/2; dai_.scale.set(1.06,.80,1); dai_.position.set(0,1.02,0); h.userData.bob.add(dai_); const bn=K.bien('BÁN','#ffe27a','#b0281c',230); bn.scale.setScalar(1.75); h.userData.bob.add(bn); bn.position.set(0,.80,.50); bn.rotation.x=-.14; g.updateMatrixWorld(true); const p=h.getWorldPosition(new THREE.Vector3()).toArray(); return {g,h,x,p,set:(t,s={},bd=.12,ta=0)=>{ x.rotation.z=bd*Math.sin(t*2.1); x.rotation.x=.05*Math.sin(t*1.7); const a=Math.sin(t*2.1-.6)*bd; N(h,t,'T',{...s,tayThan:ta?[V(-.62,1.05+.1*Math.sin(t*5),.22),V(.66,1.55+.1*Math.sin(t*6),.20)]:[V(-.52,.72,.10),V(.52,.72,.10)],chanThan:[V(-.14-a*.6,.02,.06+.10*Math.sin(t*5)),V(.14-a*.6,.02,.06-.10*Math.sin(t*5))]}); }}; };
/** con đê cặp sông để Tèo đạp xe: mặt đường y = Y, chạy dọc x từ -W tới W, mép nước ở z0 */
const DE=(sc,z0=-1.0,Y=.55,W=26)=>{ const m=(w,h,d,c,x,y,z)=>{ const q=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),std(c,{roughness:1})); q.position.set(x,y,z); q.receiveShadow=true; sc.add(q); return q; }; m(W*2,1.2,9,'#7fae4a',0,Y-.62,z0-4.6); m(W*2,.06,1.5,'#dcb07a',0,Y,z0-1.35); m(W*2,.03,.10,'#c4965e',0,Y+.025,z0-1.05); m(W*2,.03,.10,'#c4965e',0,Y+.025,z0-1.65); const tg=new THREE.ConeGeometry(.035,.34,4); tg.translate(0,.17,0); const n=1500,a=new THREE.InstancedMesh(tg,std('#ffffff',{roughness:1}),n),o=new THREE.Object3D(),r=rng(4); for(let i=0;i<n;i++){ const z=r()<.45?z0-.12-r()*.42:z0-2.2-r()*2.2; o.position.set((r()*2-1)*W,Y-.04,z); o.rotation.set((r()-.5)*.5,r()*6,(r()-.5)*.6); o.scale.setScalar(.6+r()*.9); o.updateMatrix(); a.setMatrixAt(i,o.matrix); a.setColorAt(i,new THREE.Color(['#8fc24a','#6fa83a','#a8d05a'][i%3])); } a.receiveShadow=true; a.frustumCulled=false; sc.add(a); const hm=['#ff6f91','#ffd23f','#ffffff','#ff8a3c']; for(let i=0;i<70;i++){ const h=new THREE.Mesh(new THREE.SphereGeometry(.05,10,8),std(hm[i%4])); h.position.set((r()*2-1)*W,Y+.24+r()*.1,i%2?z0-.2-r()*.3:z0-2.3-r()*1.4); h.scale.y=.6; sc.add(h); } };
/** Tèo ngồi đạp xe. set(t, quãng đường) đặt X.g theo ý; hướng xe = +z của X.g */
const DAPXE=(sc,mau)=>{ const g=new THREE.Group(),x=K.xeDap(mau); sc.add(g); x.scale.setScalar(1.18); g.add(x); const h=put(g,TEO,0,.50,-.26,.86,0); return {g,x,h,set:(t,s,o={})=>{ const P2=x.userData.quay(s/.39); g.updateWorldMatrix(true,true); const k=.86*.84,L_=P2.map(v=>{ const w=x.localToWorld(v.clone()); h.updateWorldMatrix(true,false); return h.worldToLocal(w).add(V(0,.10,0)); }); P(h,t,{mood:'joy',mouth:'open',lean:.12,...o,hands:o.hands||x.userData.tay.map(v=>x.localToWorld(v.clone())),dai:1.3,chanThan:L_}); }}; };
const EM={...TEO,shirt:'#ffe27a',pants:'#fff6e0',hair:'short',hairColor:'#2a1c18',blush:true};
const LEN55=GIONG[54].dur;
/** chiếc xe đạp treo trên sào ghe ông Sáu, Tèo đứng dưới */
const XETREO=(T,sc,gan=0)=>{ const g=GS(T,0,0,.12,{la:0,khom:0,hang:0}),b=wp(g,-.10,0,1.92),mc=g.userData.beo.userData.moc[0],x=K.xeDap(),d=[-1,1].map(s=>{ const q=new THREE.Mesh(new THREE.CylinderGeometry(.012,.012,.62,6),std('#d9b36a')); q.rotation.x=-s*.62; q.position.set(0,-.24,s*.17); return q; }),n=new THREE.Group(); n.add(x,...d); x.scale.setScalar(1.05); x.position.set(0,-1.30,.0); n.rotation.y=-PI/2+.25; mc.add(n); const h=teo(g,.42,1.25,gan?.35:-.25); return {g,b,h,x,set:(t,s={})=>{ n.rotation.z=.03*Math.sin(t*1.9); n.rotation.y=-PI/2+.25+.14*Math.sin(t*.9); x.userData.quay(t*1.2); N(h,t,'T',{pose:t>1.9?'up':'idle',from:'idle',k:sm(t,1.9,.4),mood:t>1.5?'joy':'shock',mouth:t>1.5?'open':'flat',look:[-.5,1],...s}); }}; };

// Nhân vật v4 — tay chân tính bằng khớp xương (IK), nét mặt ôm mặt cong, dáng đi không trượt chân.
// Tỉ lệ nhìn thẳng giữ theo số đo trung bình 22 mẫu (docs/phan-tich-nhan-vat.md).
// Đơn vị: bề ngang đầu (kể cả viền) = 1. Chân chạm đất ở y = 0, cao tổng ~2.57.
import * as THREE from 'three';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import { std, flat, ink, hullMat, outlined, ellipse, shape, line } from './character.js';
import { V4, vien4, the4, mat4, lonToc, hullToc } from './ve4.js';
export const TILE={ headH:1.09, bodyW:.73, bodyH:.93, arm:.125, hand:.146, leg:.139, legVis:.52, eye:.19, gap:.251, pupil:.43, eyeShock:.237, pupilShock:.059, line:.022, eyeLine:.011 };
const O=TILE.line, V=(x,y,z=0)=>new THREE.Vector3(x,y,z), INKC='#170508', DARK='#1d1020', BAC='#cfc8c2';
const RX=.5-O, RY=TILE.headH/2-O, RZ=.42, CY=TILE.legVis+TILE.bodyH+TILE.headH/2-.035, HZ=.07; // HZ: đầu chỉ nhích ra trước một chút, nhìn nghiêng không gãy cổ
const fz=(x,y)=>RZ*Math.sqrt(Math.max(0,1-(x/RX)**2-(y/RY)**2));
const onFace=(g,dz=.01)=>{ const p=g.attributes.position; for(let i=0;i<p.count;i++) p.setZ(i,fz(p.getX(i),p.getY(i))+dz+p.getZ(i)); g.computeVertexNormals(); return g; };
const curve=(pts,r,dz=.01)=>new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(([x,y])=>V(x,y,fz(x,y)+dz))),24,r,8);
const M=(g,m)=>new THREE.Mesh(g,m);
/** nét vẽ hai đầu tròn (toạ độ 2D trên mặt) */
const net=(pts,r)=>{ const e=[pts[0],pts[pts.length-1]].map(([x,y])=>{ const g=new THREE.SphereGeometry(r,10,8); g.translate(x,y,0); return g; }); return mergeGeometries([line(pts,r),...e]); };
/** Miếng dán mặt: hình 2D được uốn theo mặt cong của đầu, nên quay nghiêng không chìa ra ngoài. */
const dan=(g,m,dz)=>{ const q=new THREE.Mesh(g,m); q.userData.dz=dz; q.frustumCulled=false; return q; };
const doi=(q,g)=>{ q.geometry.dispose(); q.geometry=g; q.userData.b=null; };
function dat(q,x=0,y=0,rot=0,sx=1,sy=sx){ const u=q.userData,key=x.toFixed(4)+y.toFixed(4)+rot.toFixed(3)+sx.toFixed(3)+sy.toFixed(3); if(u.b&&u.key===key)return q; const p=q.geometry.attributes.position; if(!u.b){ u.b=p.array.slice(); } u.key=key; let nr=q.geometry.attributes.normal; const c=Math.cos(rot),s=Math.sin(rot),b=u.b;
  for(let i=0;i<p.count;i++){ const a=b[i*3]*sx,d=b[i*3+1]*sy; let X=x+a*c-d*s,Y=y+a*s+d*c; const h=Math.hypot(X/RX,Y/RY); if(h>.985){ X*=.985/h; Y*=.985/h; } const Z=fz(X,Y); let nx=X/RX/RX,ny=Y/RY/RY,nz=Z/RZ/RZ; const l=Math.hypot(nx,ny,nz); nx/=l;ny/=l;nz/=l; const o=u.dz+b[i*3+2]; p.setXYZ(i,X+nx*o,Y+ny*o,Z+nz*o); nr?.setXYZ(i,nx,ny,nz); } p.needsUpdate=true; if(nr)nr.needsUpdate=true; return q; }
/** Khớp hai xương: trả về khuỷu/gối và đầu mút (kéo về nếu quá tầm với) */
function xuong(p,q,L1,L2,pole){ const d=q.clone().sub(p); let l=d.length(); const mx=(L1+L2)*.995; if(l>mx){ d.multiplyScalar(mx/l); l=mx; } const Q=p.clone().add(d),n=d.clone().divideScalar(l||1),a=(L1*L1-L2*L2+l*l)/(2*l),h=Math.sqrt(Math.max(0,L1*L1-a*a)),v=pole.clone().addScaledVector(n,-pole.dot(n)).normalize(); return [p.clone().addScaledVector(n,a).addScaledVector(v,h),Q]; }
const dim=(c,k)=>new THREE.Color(c).multiplyScalar(k);

/** ống tay: hai đoạn thẳng nối bằng cung tròn ở khuỷu */
class Elbow extends THREE.Curve{ constructor(p,e,q){ super(); const k=(x)=>Math.min(.5,.13/Math.max(.001,x.distanceTo(e))); this.p=p.clone(); this.q=q.clone(); this.e=e; this.a=e.clone().lerp(p,k(p)); this.b=e.clone().lerp(q,k(q)); const l1=this.p.distanceTo(this.a),l3=this.b.distanceTo(this.q),l2=this.a.distanceTo(this.b)*1.12,L=l1+l2+l3; this.t1=l1/L; this.t2=(l1+l2)/L; }
  getPoint(t,o=new THREE.Vector3()){ if(t<=this.t1) return o.copy(this.p).lerp(this.a,this.t1?t/this.t1:1); if(t>=this.t2) return o.copy(this.b).lerp(this.q,(t-this.t2)/Math.max(1e-6,1-this.t2)); const u=(t-this.t1)/(this.t2-this.t1); return o.set(0,0,0).addScaledVector(this.a,(1-u)*(1-u)).addScaledVector(this.e,2*u*(1-u)).addScaledVector(this.b,u*u); } }
function limb(col,r){ const g=new THREE.Group(),a=M(new THREE.BufferGeometry(),std(col)),b=M(new THREE.BufferGeometry(),new THREE.MeshBasicMaterial({color:V4.on?vien4(col):INKC,side:THREE.BackSide})),c1=M(new THREE.SphereGeometry(r-O,16,12),a.material),c2=M(new THREE.SphereGeometry(r,16,12),b.material); a.castShadow=true; g.add(a,b,c1,c2); const gau=V4.on?[M(new THREE.TorusGeometry(r-O*.55,.0135,8,24),std(dim(col,.80))),M(new THREE.TorusGeometry(r-O*.62,.0045,6,24),std(dim(col,.42)))]:null; if(gau)g.add(...gau); const dg=new THREE.Vector3(),Z1=new THREE.Vector3(0,0,1);   // gấu tay, gấu quần may viền
  g.userData.set=(p,q,e)=>{ const c=new Elbow(p,e,q);
    a.geometry.dispose();b.geometry.dispose(); a.geometry=new THREE.TubeGeometry(c,30,r-O,14); b.geometry=new THREE.TubeGeometry(c,30,r,14); c1.position.copy(p); c2.position.copy(p); if(gau){ dg.copy(q).sub(e).normalize(); gau.forEach((m,i)=>{ m.position.copy(q).addScaledVector(dg,-.082-.022*i); m.quaternion.setFromUnitVectors(Z1,dg); }); } }; return g; }
/** Mũ/tóc: vỏ bán cầu, mép dưới theo hàm edge(x) */
function cap(col,edge,k=1.05){ const g=new THREE.SphereGeometry(1,56,28,0,Math.PI*2,0,Math.PI/2); const p=g.attributes.position; for(let i=0;i<p.count;i++){ const x=p.getX(i),y=p.getY(i),z=p.getZ(i),X=x*RX*k,e=edge(X)+(-.475-edge(X))*Math.min(1,Math.max(0,(-z-.02)/.42)); /* gáy: tóc hạ thấp dần ra sau */ const Y=e+(RY*k-e)*y, w=Math.sqrt(Math.max(0,1-(Y/(RY*k))**2)), h=Math.hypot(x,z)||1; p.setXYZ(i,x/h*w*RX*k*(y>.999?0:1),Y,z/h*w*RZ*k*1.04*(y>.999?0:1)); } g.computeVertexNormals(); const m=the4(std(col,{roughness:.6}),'TOC4'); m.side=THREE.DoubleSide; const a=M(g,m); a.castShadow=true; const G=new THREE.Group(); G.add(a,M(g,hullMat(.016,V4.on?vien4(col):undefined))); return G; }

// lá nón: các phiến lá xoè từ chóp + sợi gân + đường khâu vòng (kiểu 0 = màu, 1 = độ gồ)
const NON=[]; function laNon(k){ if(NON[k])return NON[k]; const w=2048,h=512,cv=document.createElement('canvas'); cv.width=w; cv.height=h; const x=cv.getContext('2d'); let sd=7; const rd=()=>(sd=(sd*16807)%2147483647)/2147483647; x.fillStyle=k?'#808080':'#e8c07a'; x.fillRect(0,0,w,h);
  // phiến lá rộng hẹp khác nhau, chồng mí, chuyển sắc trong từng phiến
  for(let a=0;a<w;){ const b=Math.min(w,a+34+rd()*52),g=x.createLinearGradient(a,0,b,0),l=rd(); if(k){ g.addColorStop(0,'rgba(20,20,20,.55)'); g.addColorStop(.12,'rgba(190,190,190,.35)'); g.addColorStop(1,'rgba(120,120,120,.2)'); } else { g.addColorStop(0,'rgba(128,80,30,.52)'); g.addColorStop(.10,`rgba(255,${225+l*20|0},${165+l*40|0},.42)`); g.addColorStop(1,`rgba(${205+l*40|0},${160+l*40|0},${90+l*40|0},.30)`); } x.fillStyle=g; x.fillRect(a,0,b-a,h); a=b; }
  for(let i=0;i<2600;i++){ x.fillStyle=k?`rgba(${rd()>.5?255:0},128,128,.10)`:rd()>.5?'rgba(255,244,212,.13)':'rgba(140,95,42,.11)'; x.fillRect(rd()*w,rd()*h,1+rd(),50+rd()*230); }
  for(let i=0;i<5;i++){ const X=rd()*w,Y=h*.35+rd()*h*.5; if(!k){ const g=x.createRadialGradient(X,Y,2,X,Y,70); g.addColorStop(0,'rgba(150,95,40,.20)'); g.addColorStop(1,'rgba(150,95,40,0)'); x.fillStyle=g; x.fillRect(X-70,Y-70,140,140); } }   // vết nắng mưa
  for(let j=1;j<17;j++){ const y=j/17*h; if(k){ x.fillStyle='rgba(255,255,255,.6)'; x.fillRect(0,y-3,w,6); } else { x.fillStyle='rgba(255,246,218,.30)'; x.fillRect(0,y-3.4,w,3); x.fillStyle='rgba(122,76,30,.44)'; x.fillRect(0,y,w,2.6); x.fillStyle='rgba(110,68,28,.42)'; for(let i=0;i<w;i+=13)x.fillRect(i+j%2*6,y-.4,5,2.2); } }   // nan vòng hằn nhẹ + mũi khâu
  if(!k){ const g=x.createLinearGradient(0,0,0,h); g.addColorStop(0,'rgba(120,72,26,.50)'); g.addColorStop(.16,'rgba(120,72,26,.10)'); g.addColorStop(.55,'rgba(255,240,200,.10)'); g.addColorStop(.93,'rgba(120,72,26,.08)'); g.addColorStop(1,'rgba(100,58,20,.42)'); x.fillStyle=g; x.fillRect(0,0,w,h); }
  const t=new THREE.CanvasTexture(cv); t.wrapS=THREE.RepeatWrapping; if(!k)t.colorSpace=THREE.SRGBColorSpace; t.anisotropy=8; return NON[k]=t; }

let CHI; const chiNon=()=>{ if(CHI)return CHI; const cv=document.createElement('canvas'); cv.width=64; cv.height=32; const x=cv.getContext('2d'); x.fillStyle='#c08a45'; x.fillRect(0,0,64,32); x.fillStyle='#e2b56e'; x.fillRect(6,0,30,32); x.strokeStyle='#6f4520'; x.lineWidth=7; x.beginPath(); x.moveTo(44,0); x.lineTo(56,32); x.stroke(); const t=new THREE.CanvasTexture(cv); t.wrapS=t.wrapT=THREE.RepeatWrapping; t.repeat.set(72,1); t.colorSpace=THREE.SRGBColorSpace; t.anisotropy=8; return CHI=t; };
let BONG; const bongNon=()=>{ if(BONG)return BONG; const cv=document.createElement('canvas'); cv.width=64; cv.height=128; const x=cv.getContext('2d'),g=x.createLinearGradient(0,0,0,128); g.addColorStop(0,'rgba(22,8,18,.72)'); g.addColorStop(.35,'rgba(22,8,18,.50)'); g.addColorStop(1,'rgba(22,8,18,0)'); x.fillStyle=g; x.fillRect(0,0,64,128); const t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.SRGBColorSpace; return BONG=t; };

/** o: skin shirt pants hair(kiểu) hat pocket beard scarf old brow build:{w,h} scale blush braid lashes */
export function nhanVat(o={}){
  const c={skin:'#e6a67c',shirt:'#8fb0d6',pants:'#2b2f4c',hairColor:null,scarfColor:DARK,hair:'bowl',hat:null,pocket:false,beard:false,scarf:false,old:false,blush:false,braid:false,hatUp:true,build:{w:1,h:1},...o}; c.hairColor??=c.old?BAC:DARK;
  const root=new THREE.Group(),bob=new THREE.Group(),head=new THREE.Group(),face=new THREE.Group(); root.add(bob); const bw=c.build.w, y0=TILE.legVis;
  // THÂN: hình quả lê/viên thuốc, rộng nhất ở ~55% từ đáy, thu hẹp dần lên vai
  const R=(TILE.bodyW/2-O), prof=[[0,.0],[.12,.014],[.215,.06],[.29,.15],[.332,.27],[R,.39],[.335,.52],[.305,.66],[.268,.78],[.205,.875],[.11,.93],[.0,.945]].map(([r,y])=>new THREE.Vector2(r,y+O)); const sp=new THREE.SplineCurve(prof).getPoints(46).map(p=>new THREE.Vector2(Math.max(0,p.x),p.y));
  const bg=new THREE.LatheGeometry(sp,48); bg.scale(bw,1,.74*Math.sqrt(bw)); bg.computeVertexNormals(); const body=outlined(bg,the4(std(c.shirt,V4.on?{roughness:.9}:{}),'VAI4'),O); body.position.y=y0; bob.add(body);
  const rAt=y=>{ if(V4.on){ for(let i=0;i<sp.length-1;i++){ const a=sp[i],d=sp[i+1]; if(y>=a.y&&y<=d.y)return a.x+(d.x-a.x)*(y-a.y)/Math.max(1e-6,d.y-a.y); } } let b=sp[0]; for(const p of sp) if(Math.abs(p.y-y)<Math.abs(b.y-y)) b=p; return b.x; }, bz=(x,y)=>{ const r=rAt(y); return .74*Math.sqrt(bw)*r*Math.sqrt(Math.max(0,1-(x/(r*bw))**2)); };
  const seam=(ps,r,col)=>{ const pts=ps.slice(0,-1).flatMap((a,i)=>[...Array(12)].map((_,k)=>[a[0]+(ps[i+1][0]-a[0])*k/12,a[1]+(ps[i+1][1]-a[1])*k/12])).concat([ps.at(-1)]); const q=M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(([x,y])=>V(x,y,bz(x,y)+.007)),false,'catmullrom',.02),80,r,6),new THREE.MeshBasicMaterial({color:col})); body.add(q); };
  if(V4.on){ // cổ áo hai ve, nẹp cúc, cúc khuy, gấu áo, đường chỉ
    const dk=dim(c.shirt,.42),mep=(ps,r)=>seam(ps,r,dk);
    for(const s of[-1,1]){ const A=[.010*s,.728],B=[.118*s,.905],C_=[.205*s,.845],D=[.098*s,.695],n=8,P=[],I=[]; for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){ const u=i/n,v=j/n,x=(A[0]*(1-u)+B[0]*u)*(1-v)+(D[0]*(1-u)+C_[0]*u)*v,y=(A[1]*(1-u)+B[1]*u)*(1-v)+(D[1]*(1-u)+C_[1]*u)*v; P.push(x,y,bz(x,y)+.024+.016*Math.sin(v*Math.PI)); if(i<n&&j<n){ const a=i*(n+1)+j; s>0?I.push(a,a+1,a+n+1,a+1,a+n+2,a+n+1):I.push(a,a+n+1,a+1,a+1,a+n+1,a+n+2); } } const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); g.setIndex(I); g.computeVertexNormals(); const m=std(new THREE.Color(c.shirt).lerp(new THREE.Color('#fff'),.05),{side:THREE.DoubleSide}); body.add(M(g,m));  { const q=[A,D,C_].map(([x,y])=>V(x,y,bz(x,y)+.026)); const t=M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(q,false,'catmullrom',.02),30,.0055,6),new THREE.MeshBasicMaterial({color:dk})); body.add(t); } }
    mep([[.034,.705],[.036,.10]],.0038); mep([[-.034,.705],[-.036,.10]],.0038);
    for(const y of[.64,.50,.36,.22]){ const b=M(new THREE.CylinderGeometry(.0185,.0185,.010,18),std(new THREE.Color(c.shirt).lerp(new THREE.Color('#fff4dc'),.62),{roughness:.35})); b.rotation.x=Math.PI/2; b.position.set(0,y,bz(0,y)+.009); const e=M(new THREE.TorusGeometry(.0185,.0042,6,20),new THREE.MeshBasicMaterial({color:dk})); e.position.set(0,y,bz(0,y)+.012); body.add(b,e); }
    const vong=(y,r,m,o=.004)=>{ const R_=rAt(y),pt=[...Array(48)].map((_,i)=>{ const a=i/48*6.2832; return V(Math.cos(a)*(R_*bw+o),y,Math.sin(a)*(R_*.74*Math.sqrt(bw)+o)); }); body.add(M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pt,true),80,r,6,true),m)); }; vong(.150,.0045,new THREE.MeshBasicMaterial({color:dk})); vong(.120,.0045,new THREE.MeshBasicMaterial({color:dim(c.shirt,.60)}));
  } else for(const y of[.66,.51,.36]){ const b=M(new THREE.SphereGeometry(.016,12,8),ink()); b.position.set(0,y,bz(0,y)+.006); body.add(b); }           // 3 cúc
  if(!V4.on)seam([[-.11,.90],[0,.735],[.11,.90]],.011,dim(c.shirt,.35));                                                                            // cổ chữ V
  if(c.pocket) for(const s of[-1,1]){ const x=.175*s; seam([[x-.075,.49],[x+.075,.49],[x+.075,.32],[x-.075,.32],[x-.075,.49]],.0065,dim(c.shirt,.3)); }  // 2 túi
  // ĐẦU
  head.position.set(0,CY,HZ); bob.add(head); const hg=new THREE.SphereGeometry(1,56,40); hg.scale(RX,RY,RZ); hg.computeVertexNormals(); head.add(outlined(hg,the4(std(c.scarf?c.scarfColor:c.skin,V4.on?{roughness:.62}:{}),c.scarf?'VAI5':'DA4'),O),face);
  const edge=x=>.262-Math.abs(x)*.47; const hairM=the4(std(c.hairColor,{roughness:.6}),'TOC4');
  const low=c.hat==='non'&&c.hatUp===false; // nón đội thấp: vành che nửa mắt
  if(!c.scarf){ head.add(cap(c.hairColor,c.hair==='side'?x=>.2-(x+.12)*(x>-.12?.42:-.7):edge)); }
  if(c.hair==='spiky'&&V4.on){ // tóc Tèo v4: tóc bờm mềm. Lọn dẹt ôm theo da đầu toả từ xoáy, ngọn hơi vểnh; mái hất một bên; ba lọn nhỏ dựng ở xoáy
    const E=(p,a,l)=>[Math.sin(p)*Math.sin(a)*RX*(1.05+l),Math.cos(p)*RY*(1.05+l),Math.sin(p)*Math.cos(a)*RZ*1.09*(1.05+l)],L=[],D2=Math.PI/180;
    const lo=(a0,a1,p0,p1,r,v,n=5)=>L.push({p:[...Array(n)].map((_,q)=>{ const k=q/(n-1); return E((p0+(p1-p0)*k)*D2,(a0+(a1-a0)*k*k)*D2,-.035+.075*Math.sin(Math.min(1,k*1.5)*1.57)+v*k*k*k); }),r,d:.36,mu:.62,om:1});
    // sau gáy và hai bên
    for(let q=0;q<9;q++){ const a=100+q*20; lo(a,a+(a>180?8:-8),18,96+6*(q%2),.112,.05); }
    for(const [a,p,v] of[[-92,88,.07],[92,90,.07],[-74,84,.05],[74,86,.05]])lo(a*.9,a,20,p,.105,v);
    // mái: năm lọn hất sang phải, dài ngắn so le
    for(const [a0,a1,p,r,v] of[[-60,-50,82,.105,.01],[-40,-24,77,.110,.015],[-18,4,71,.115,.02],[6,30,74,.112,.015],[32,56,82,.105,.01]])lo(a0,a1,14,p,r,v);
    // tầng trên: chồng lên cho dày tóc
    for(const [a0,a1,p,r,v] of[[-120,-128,52,.115,.11],[-75,-84,50,.115,.12],[-30,-18,42,.110,.07],[20,38,43,.110,.08],[70,82,50,.115,.12],[120,130,52,.115,.11],[170,176,52,.115,.10]])lo(a0,a1,2,p,r,v);
    L.push({p:[[-.05,.46,-.02],[-.08,.60,-.02],[-.02,.70,-.01],[.08,.73,.0]],r:.078,d:.6,mu:.7},{p:[[.04,.46,.02],[.06,.58,.03],[.13,.65,.03],[.22,.66,.03]],r:.072,d:.6,mu:.7},{p:[[-.10,.44,.03],[-.17,.54,.04],[-.17,.62,.04],[-.11,.67,.04]],r:.064,d:.6,mu:.7});
    const g=lonToc(L),a=M(g,hairM); a.castShadow=true; head.add(a,M(g,hullToc(.0125,vien4(c.hairColor)))); }
  else if(c.hair==='spiky') [[-.2,.40],[-.02,.47],[.17,.43],[.31,.30]].forEach(([x,y],i)=>{ const dir=[-.17,-.04,.13,.24][i],g=new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(V(x*.7,y-.08),V(x*.92,y+.09),V(x+dir*.8,y+.2)),14,.068,12); const p=g.attributes.position,n=15,seg=13; for(let a=0;a<n;a++){ const k=1-(a/(n-1))*.62,cx=[0,0,0]; for(let b=0;b<12;b++){ cx[0]+=p.getX(a*seg+b)/12;cx[1]+=p.getY(a*seg+b)/12;cx[2]+=p.getZ(a*seg+b)/12; } for(let b=0;b<seg;b++) p.setXYZ(a*seg+b,cx[0]+(p.getX(a*seg+b)-cx[0])*k,cx[1]+(p.getY(a*seg+b)-cx[1])*k,cx[2]+(p.getZ(a*seg+b)-cx[2])*k); } g.computeVertexNormals(); const e=M(new THREE.SphereGeometry(.0258,10,8),hairM); e.position.set(x+dir*.8,y+.2,0); head.add(outlined(g,hairM,.014),e); });
  if(c.hair==='long'){ const P=[],I=[],nu=40,nv=22; for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){ const u=i/nu*6.2832,v=j/nv,W=.465+.035*Math.sin(v*3.14)-.13*v*v,D=.24-.15*v,wv=1+.03*Math.cos(u*9+v*3)*v; P.push(Math.cos(u)*W*wv,.12-.84*v+.03*Math.cos(u*5)*v*v,-.17-.02*v+Math.sin(u)*D*wv); if(i<nu&&j<nv){ const a=j*(nu+1)+i; I.push(a,a+1,a+nu+1,a+1,a+nu+2,a+nu+1); } } const n=P.length/3; P.push(0,-.70,-.19); for(let i=0;i<nu;i++)I.push(nv*(nu+1)+i,nv*(nu+1)+i+1,n);
    const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); g.setIndex(I); g.computeVertexNormals(); head.add(outlined(g,hairM,.016)); }
  if(c.braid){ const cu=new THREE.CatmullRomCurve3([V(-.40,-.12,-.12),V(-.415,-.36,-.02),V(-.33,-.56,.16),V(-.235,-.76,.235),V(-.2,-1.0,.262)]),n=11; for(let i=0;i<n;i++){ const k=i/(n-1),p=cu.getPointAt(k),T=cu.getTangentAt(k),r=.066*(1-.35*k)*(i?1:1.1),g=new THREE.SphereGeometry(1,16,12); g.scale(r,r*1.02,r*.85); g.computeVertexNormals(); const m=outlined(g,hairM,.011); m.position.copy(p); m.position.x+=(i%2?1:-1)*r*.3; m.quaternion.setFromUnitVectors(V(0,-1,0),T); m.rotateZ((i%2?1:-1)*.5); head.add(m); }
    const e=cu.getPointAt(1),b=outlined(new THREE.TorusGeometry(.036,.02,10,18),std('#c8323a'),.01),t=new THREE.ConeGeometry(.05,.13,14); b.rotation.x=1.57; b.position.set(e.x,e.y-.045,e.z); const q=outlined(t,hairM,.011); q.position.set(e.x,e.y-.115,e.z); head.add(b,q); }
  const duoi=[]; if(c.hair==='pigtail') for(const s of[-1,1]){ const G=new THREE.Group(); G.position.set(s*.455,.11,.0); const g=new THREE.SphereGeometry(1,24,20); g.scale(.112,.215,.112); { const p=g.attributes.position; for(let i=0;i<p.count;i++){ const k=1-.38*Math.max(0,p.getY(i)/.215); p.setX(i,p.getX(i)*k); p.setZ(i,p.getZ(i)*k); } } g.computeVertexNormals(); const m=outlined(g,hairM,.016),b=outlined(new THREE.TorusGeometry(.05,.026,12,22),std(c.ribbon||'#e8b23a'),.011); m.position.set(0,-.2,0); b.rotation.x=1.57; G.add(m,b); G.userData.s=s; head.add(G); duoi.push(G); }
  if(c.scarf){ // khăn mỏ quạ: đầu là khăn, khuôn mặt là mảng da hình trám + dải tóc bạc
    const N=64,K=10,P=[0,-.05,0],I=[]; for(let k=1;k<=K;k++)for(let i=0;i<N;i++){ const a=i/N*6.283,dx=Math.cos(a),dy=Math.sin(a); let r=1/Math.hypot(dx/.425,dy/.43); const L=(.215+.05)/Math.max(1e-4,dy+Math.abs(dx)*.72); if(dy+Math.abs(dx)*.72>0) r=Math.min(r,L); P.push(dx*r*k/K,-.05+dy*r*k/K,0); } for(let i=0;i<N;i++) I.push(0,1+i,1+(i+1)%N); for(let k=1;k<K;k++)for(let i=0;i<N;i++){ const a=1+(k-1)*N+i,b=1+(k-1)*N+(i+1)%N; I.push(a,a+N,b,b,a+N,b+N); }
    const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); g.setIndex(I); face.add(M(onFace(g,.008),the4(std(c.skin),'DA4')),M(curve([[-.36,-.02],[-.29,.075],[-.15,.195],[0,.275],[.15,.195],[.29,.075],[.36,-.02]],.021,.012),flat('#d9d2ca',.08))); }
  // MŨ: vành ở ngay trên mắt (0.71 đầu tính từ cằm)
  const by=c.hatUp?.285:.175;
  if(c.hat==='non'){ // nón lá: chóp ôm đỉnh đầu, ngả ra sau; có lòng nón, nan vòng, cạp vành và quai vải vòng dưới cằm
    const R0=.70,H=.545,ng=new THREE.Group(),pf=[[0,H],[.018,H-.008],[.10,H-.075],[.30,H*(1-.30/R0)+.010],[.52,H*(1-.52/R0)+.010],[R0,0]].map(p=>new THREE.Vector2(...p)),sm=new THREE.SplineCurve(pf.reverse()).getPoints(40).map(p=>new THREE.Vector2(Math.max(0,p.x),p.y));
    const go=new THREE.LatheGeometry(sm,96); go.computeVertexNormals(); const ngoai=M(go,new THREE.MeshPhysicalMaterial({map:laNon(0),bumpMap:laNon(1),bumpScale:1.6,roughness:.72,clearcoat:.28,clearcoatRoughness:.42,emissive:'#ffcf86',emissiveMap:laNon(0),emissiveIntensity:.11})); ngoai.castShadow=true; ng.add(ngoai,M(go,hullMat(.013)));   // lá phủ lớp dầu bóng
    // lòng nón: lá lót + 9 nan vòng + 16 nan dọc
    ng.add(M(new THREE.LatheGeometry(sm.map(p=>new THREE.Vector2(p.x*.985,p.y-.014)),96),new THREE.MeshStandardMaterial({map:laNon(0),color:'#d9a765',roughness:.95,side:THREE.BackSide,emissive:'#a8662a',emissiveMap:laNon(0),emissiveIntensity:.10})));
    const nan=new THREE.MeshStandardMaterial({color:'#96652f',roughness:.85}); for(let q=0;q<9;q++){ const k=.24+q*.087,t=M(new THREE.TorusGeometry(R0*k-.016,.0058,6,72),nan); t.rotation.x=Math.PI/2; t.position.y=H*(1-k)-.004; ng.add(t); }
    { const g=new THREE.CylinderGeometry(.0046,.0046,Math.hypot(R0,H)*.93,5),I=new THREE.InstancedMesh(g,nan,16),O3=new THREE.Object3D(); for(let q=0;q<16;q++){ const a=q/16*6.2832; O3.position.set(Math.cos(a)*(R0*.50-.02),H*.50-.014,Math.sin(a)*(R0*.50-.02)); O3.rotation.set(0,-a,Math.atan2(R0,H),'YXZ'); O3.updateMatrix(); I.setMatrixAt(q,O3.matrix); } ng.add(I); }
    // cạp vành: vòng tre quấn chỉ; chóp nón: mũ lá nhỏ + ba vòng chỉ
    const chi=new THREE.MeshStandardMaterial({map:chiNon(),roughness:.8}),cap_=outlined(new THREE.TorusGeometry(R0-.002,.0165,12,120),chi,.009); cap_.rotation.x=Math.PI/2; ng.add(cap_);
    { const g=new THREE.LatheGeometry([[.078,-.056],[.052,-.034],[.026,-.010],[.012,.010],[0,.015]].map(p=>new THREE.Vector2(...p)),32); g.computeVertexNormals(); const m=outlined(g,std('#c99a55',{roughness:.7}),.009); m.position.y=H+.004; ng.add(m); for(const [r,y] of[[.072,-.049],[.079,-.055]]){ const t=M(new THREE.TorusGeometry(r,.0046,6,36),std('#8a5a2a')); t.rotation.x=Math.PI/2; t.position.y=H+.004+y; ng.add(t); } }
    ng.position.set(0,low?.15:.188,-.025); ng.rotation.x=low?.02:-.185; head.add(ng); head.userData.non=ng;
    if(!low){ const b=dan(new THREE.PlaneGeometry(.90,.20,48,10),new THREE.MeshBasicMaterial({map:bongNon(),transparent:true,depthWrite:false}),.054); dat(b,0,.205); face.add(b); }   // bóng nón đổ lên tóc và trán
    // quai lụa: ôm má từ hai bên vành xuống cằm, thắt nút dưới cằm
    const n=60,w=.030,P=[],I=[],mq=c.quai||'#c98aa0',qm=std(mq,{side:THREE.DoubleSide,roughness:.55}); qm.emissive=new THREE.Color(mq); qm.emissiveIntensity=.12;
    const qd=(a,e,o)=>{ const z=.175+.05*Math.sin(Math.max(0,Math.min(Math.PI,a)))+e*w,co=Math.sqrt(Math.max(0,1-(z/RZ)**2)); return [Math.cos(a)*(RX*co+o),-Math.sin(a)*(RY*co+o),z]; };
    for(let q=0;q<=n;q++){ const a=Math.PI*(-.16+1.32*q/n); for(const e of[-1,1]) P.push(...qd(a,e,.020)); if(q<n){ const k=q*2; I.push(k,k+1,k+2,k+1,k+3,k+2); } } const q=new THREE.BufferGeometry(); q.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); q.setIndex(I); q.computeVertexNormals(); head.add(M(q,qm));
    for(const e of[-1,1]) head.add(M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([...Array(31)].map((_,k)=>V(...qd(Math.PI*(-.16+1.32*k/30),e,.021)))),70,.0052,6),new THREE.MeshBasicMaterial({color:dim(mq,.38)})));   // mép vải cùng tông, không dùng nét đen
    if(!c.beard){ const [kx,ky,kz]=qd(Math.PI/2,0,.02),K=outlined(new THREE.SphereGeometry(.030,16,12),qm,.007); K.position.set(kx,ky+.012,kz+.05); head.add(K); for(const e of[-1,1]){ const g=new THREE.SphereGeometry(1,16,12); g.scale(.052,.024,.014); g.computeVertexNormals(); const m=outlined(g,qm,.007); m.position.set(e*.058,ky+.016,kz+.052); m.rotation.z=e*.35; head.add(m); } } }
  if(c.hat==='coi'){ const col=c.hatColor||'#5f8a3a',d=new THREE.SphereGeometry(1,40,20,0,6.2832,0,Math.PI/2); d.scale(.475,.40,.46); const m=outlined(d,std(col),.018),b=new THREE.LatheGeometry([[.40,.055],[.48,.045],[.635,-.01],[.62,-.045],[.4,-.01]].map(p=>new THREE.Vector2(...p)),48),r=outlined(b,std(col,{side:THREE.DoubleSide}),.016); m.position.y=by+.03; r.position.y=by; const band=M(new THREE.TorusGeometry(.478,.012,6,48),ink()); band.rotation.x=Math.PI/2; band.scale.y=.97; band.position.y=by+.075; head.add(m,r,band); }
  if(c.hat==='taibeo'){ const col=c.hatColor||'#6f8f3e',d=new THREE.SphereGeometry(1,40,20,0,6.2832,0,Math.PI/2); d.scale(.485,.4,.47); const m=outlined(d,std(col),.018),b=new THREE.LatheGeometry([[.43,.09],[.56,.03],[.68,-.05],[.66,-.075],[.44,.02]].map(p=>new THREE.Vector2(...p)),72),p=b.attributes.position; for(let i=0;i<p.count;i++){ const a=Math.atan2(p.getZ(i),p.getX(i)),q=Math.hypot(p.getX(i),p.getZ(i)); p.setY(i,p.getY(i)+Math.sin(a*5+.6)*.05*Math.max(0,(q-.43)/.25)); } b.computeVertexNormals(); m.position.y=by+.06; const r=outlined(b,std(col,{side:THREE.DoubleSide}),.016); r.position.y=by; head.add(m,r); }
  // MẮT: tròng trắng có viền mảnh, con ngươi đen + đốm sáng lệch trên-trái
  const er=TILE.eye/2,ey=low?.05:-.005,pr=er*TILE.pupil; const eyes=[-1,1].map(s=>{ const e={s,x:TILE.gap/2*s,vo:dan(V4.on?ellipse(er*1.03,er*1.06,48).translate(0,.0055,0):ellipse(er,er,48),ink(),.006),tr:dan(ellipse(er-TILE.eyeLine,er-TILE.eyeLine,48),V4.on?mat4('tr',.34):flat('#fff6ec',.4),.010),ng:dan(V4.on?ellipse(pr*1.26,pr*1.32,40):ellipse(pr,pr*1.06,36),V4.on?mat4('ng',.42):ink(),.014),dom:dan(ellipse(pr*(V4.on?.40:.32),pr*(V4.on?.40:.32),20),new THREE.MeshBasicMaterial({color:'#fff'}),.018),
      bl:dan(net([[-.082,.004],[0,-.012],[.082,.004]],.0115),ink(),.012),sq:dan(net(s<0?[[-.06,.05],[.0,.022],[.05,0],[.0,-.022],[-.06,-.05]]:[[.06,.05],[0,.022],[-.05,0],[0,-.022],[.06,-.05]],.0135),ink(),.012),hp:dan(net([[-.075,-.02],[-.04,.028],[.04,.028],[.075,-.02]],.0135),ink(),.012)}; for(const q of['vo','tr','ng','dom','bl','sq','hp']) face.add(e[q]); for(const q of['bl','sq','hp']) dat(e[q],e.x,ey); return e; });
  if(low){ const pts=[];for(let i=-10;i<=10;i++)pts.push([i*.0415,.115]); const b=M(curve(pts,.034,.022),new THREE.MeshBasicMaterial({color:'#1c0d0d'})); face.add(b); } // bóng vành nón che nửa trên mắt
  const bm=c.old?flat('#f0e6da',.12):ink(),brows=[-1,1].map(()=>{ const w=c.old?.07:.074,m=dan(net([[-w,-.008],[0,.012],[w,-.008]],c.old?.017:.0145),bm,.012); face.add(m); m.visible=!low; return m; });
  face.add(M(curve([[.002,-.06],[.008,-.1],[.0,-.13]],.009,.004),std(dim(c.skin,.62)))); // mũi: một gạch cùng tông da
  if(c.old) for(const s of[-1,1]) face.add(M(curve([[.07*s,-.115],[.14*s,-.135],[.22*s,-.11]],.006,.004),std(dim(c.skin,.68))));
  const blush=[-1,1].map(s=>{ const m=dat(dan(ellipse(.06,.036,32),new THREE.MeshStandardMaterial({color:'#ff7a63',transparent:true,opacity:.6,depthWrite:false}),.004),.225*s,-.125); face.add(m); return m; });
  // MIỆNG: các hình nét + miệng nói có ĐỘ MỞ LIÊN TỤC (0..1)
  const mg=new THREE.Group(),MY=-.215; face.add(mg); const mo={}; const add=(k,...m)=>{ const g=new THREE.Group(); m.forEach(q=>g.add(dat(q,0,MY))); mo[k]=g; mg.add(g); }, N=(p,w,dz=.012)=>dan(net(p,w),ink(),dz);
  add('flat',N([[-.055,0],[0,.001],[.055,0]],.014)); add('smile',N([[-.115,.035],[-.07,-.018],[0,-.036],[.07,-.018],[.115,.035]],.0155)); add('sad',N([[-.085,-.03],[-.04,.012],[.04,.012],[.085,-.03]],.014));
  add('wavy',N([[-.1,-.012],[-.066,.02],[-.033,-.016],[0,.02],[.033,-.016],[.066,.02],[.1,-.012]],.013));
  add('teeth',dan(ellipse(.112,.06,48),ink(),.008),dan(ellipse(.099,.047,48),flat('#fffaf2',.4),.012),...[-.05,0,.05].map(x=>N([[x,-.041],[x,.0],[x,.041]],.0035,.014)),N([[-.095,0],[0,.001],[.095,0]],.0035,.014));
  const talk=new THREE.Group(),tk=['ink','red','teeth','tongue'].map((k,i)=>{ const m=dan(new THREE.BufferGeometry(),[ink(),flat('#8a0f1c',.2),flat('#fffaf2',.4),flat('#e0596c',.25)][i],.008+i*.004); talk.add(m); return m; }); mo.talk=talk; mg.add(talk);
  if(c.scarf)face.traverse(o=>{ if(o.userData.dz!=null){ o.userData.dz+=.007; o.userData.key=null; } }); // mảng da trên khăn cao hơn đầu: nâng mắt, mày, miệng lên để không bị cắt vụn
  let lastA=-1; const setTalk=(a,shock)=>{ const key=a+(shock?9:0); if(Math.abs(key-lastA)<.02)return; lastA=key; const w=shock?.062+.028*a:.105-.028*a,top=shock?.055*a+.02:.034,bot=-(shock?.05+.12*a:.022+.115*a); // trên gần như cố định, hàm dưới hạ xuống
    const sh=(k)=>shock?(()=>{ const g=ellipse(w+k,(top-bot)/2+k); g.translate(0,(top+bot)/2,0); return g; })():shape(s=>{ s.moveTo(-w-k,top*(shock?0:.6)); s.bezierCurveTo(-w-k,top+k*1.2,w+k,top+k*1.2,w+k,top*(shock?0:.6)); s.bezierCurveTo(w+k,bot*1.28-k*1.3,-w-k,bot*1.28-k*1.3,-w-k,top*(shock?0:.6)); });
    const T=[sh(.013),sh(0),shape(s=>{ if(shock){ s.moveTo(0,0); s.lineTo(.0001,0); s.lineTo(0,.0001); return; } s.moveTo(-w*.86,top*.72); s.lineTo(w*.86,top*.72); s.quadraticCurveTo(w*.7,-.002,0,-.004); s.quadraticCurveTo(-w*.7,-.002,-w*.86,top*.72); }),ellipse(w*.55,Math.max(.006,-bot*.26))]; T[3].translate(0,bot*.62,0); tk.forEach((m,i)=>{ doi(m,T[i]); dat(m,0,MY); }); }; setTalk(0,false);
  if(c.beard){ // râu tóc bạc: khối 3D có lọn, gốc ôm cằm, ngọn thuôn và so le
    const LI=new THREE.Color(c.beardColor||'#fbf6ee'),DK=new THREE.Color(c.beardDark||'#a99c92'),hm=()=>new THREE.MeshStandardMaterial({vertexColors:true,roughness:.95,side:THREE.DoubleSide,emissive:c.beardColor||'#f0e6da',emissiveIntensity:.07});
    const soft=(a,b,x)=>{ x=Math.min(1,Math.max(0,(x-a)/(b-a))); return x*x*(3-2*x); };
    // khối râu: u quanh thân lọn, v từ gốc (0) tới ngọn (1)
    const loft=(nu,nv,fn)=>{ const P=[],C=[],I=[]; for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){ const [x,y,z,k]=fn(i/nu*6.2832,j/nv); P.push(x,y,z); const q=DK.clone().lerp(LI,Math.min(1,Math.max(0,k))); C.push(q.r,q.g,q.b); } const n=nu+1; for(let j=0;j<nv;j++)for(let i=0;i<nu;i++){ const a=j*n+i; I.push(a,a+1,a+n,a+1,a+n+1,a+n); } const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); g.setAttribute('color',new THREE.Float32BufferAttribute(C,3)); g.setIndex(I); g.computeVertexNormals(); return g; };
    const cam=loft(180,36,(u,v)=>{ const lock=Math.cos(u*13+Math.sin(v*4)*.9),fine=Math.cos(u*47+v*7),gr=soft(.05,.4,v);
      const W=(.2*(1+.12*Math.sin(3.1416*v))*Math.pow(1-v*.985,.68)+.004)*(1+.055*lock*gr), D=(.012+.092*Math.pow(Math.sin(3.1416*Math.min(1,v*.62+.05)),.9)*Math.pow(1-v*.97,.4))*(1+.12*lock*gr);
      const x=Math.cos(u)*W+.02*Math.sin(v*2.6)*v, top=-.292+.1*Math.min(1,(x/.2)**2), bot=-.80+.075*(.5-.5*lock)+.05*Math.abs(Math.cos(u)), y=top+(bot-top)*v;
      const zf=fz(Math.max(-.44,Math.min(.44,x)),Math.max(-.5,y)), zh=.285+.05*v*v, cz=zf+(zh-zf)*soft(.0,.42,v);
      return [x,y,cz+Math.sin(u)*D,.62+.30*lock*(.35+.65*gr)+.16*fine]; });
    face.add(outlined(cam,hm(),.013));
    // lọn thuôn dần (ria, tóc mai)
    const lon=(pts,r0,flatZ=1,seed=0)=>{ const cu=new THREE.CatmullRomCurve3(pts.map(p=>V(...p))),nv=26,F=cu.computeFrenetFrames(nv,false),c0=[...Array(nv+1)].map((_,i)=>cu.getPointAt(i/nv)); return loft(40,nv,(u,v)=>{ const k=Math.round(v*nv),lock=Math.cos(u*5+seed+v*2),R=r0*(.62+.55*Math.sin(3.1416*Math.min(1,v*.75+.12)))*Math.pow(1-v*.97,.55)*(1+.1*lock),a=F.normals[k],b=F.binormals[k],p=c0[k]; return [p.x+(a.x*Math.cos(u)+b.x*Math.sin(u))*R,p.y+(a.y*Math.cos(u)+b.y*Math.sin(u))*R,p.z+(a.z*Math.cos(u)+b.z*Math.sin(u))*R*flatZ,.68+.28*lock+.12*Math.cos(u*17)]; }); };
    const on=(x,y,d)=>[x,y,fz(x,y)+d];
    for(const s of[-1,1]){ // ria: 3 lọn mỗi bên, rẽ giữa, rủ xuống nhập vào râu cằm
      [[.034,0,.26,0],[.027,.014,.215,1.7],[.022,-.016,.29,3.1]].forEach(([r0,dy,xe,sd])=>face.add(outlined(lon([on(.004*s,-.148+dy*.5,.018),on(.075*s,-.142+dy,.03),on(.15*s,-.172+dy,.03),on(xe*.86*s,-.235+dy*1.6,.022),on(xe*.9*s,-.30+dy*2,.012)],r0,.8,sd),hm(),.009)));
      // tóc mai: 4 lọn rủ từ chân tóc
      [[0,.05,-.2,.046],[-.05,.02,-.24,.042],[.05,.0,-.14,.036],[-.1,.04,-.17,.038]].forEach(([dz,y0,y1,r0],i)=>head.add(outlined(lon([[.462*s,y0+.05,.05+dz],[.492*s,(y0+y1)/2+.03,.055+dz],[.455*s,y1+.02,.07+dz],[.425*s,y1-.03,.085+dz]],r0,1,i*1.3),hm(),.010))); } }
  const giot=k=>shape(s=>{ s.moveTo(0,.075+k*1.3);s.bezierCurveTo(.055+k,-.01,.042+k,-.06-k,0,-.06-k);s.bezierCurveTo(-.042-k,-.06-k,-.055-k,-.01,0,.075+k*1.3); }),dr=[dan(giot(.013),ink(),.014),dan(giot(0),flat('#a9d0f5',.45),.018),dan(ellipse(.009,.018,14),flat('#ffffff',.7),.022)]; dr.forEach(q=>face.add(q));
  // TAY CHÂN
  const aL=limb(c.shirt,TILE.arm/2),aR=limb(c.shirt,TILE.arm/2),lL=limb(c.pants,TILE.leg/2),lR=limb(c.pants,TILE.leg/2); bob.add(aL,aR); root.add(lL,lR); const hand=()=>outlined(new THREE.SphereGeometry(TILE.hand/2-O*.85,22,16),the4(std(c.tay||c.skin),'DA4'),O*.85),hL=hand(),hR=hand(); bob.add(hL,hR); const hold=new THREE.Group(); root.add(hold);
  const foot=()=>{ const g=new THREE.SphereGeometry(1,22,14); g.scale(.088,.036,.13); g.computeVertexNormals(); return outlined(g,std(c.shoe||'#5a2b22'),.014); },fL=foot(),fR=foot(); root.add(fL,fR);
  const VAI=V(.235*bw,1.305,-.01), LA=.385, HONG=.142*Math.sqrt(bw), LL=.276;   // khớp vai nằm TRONG thân: tay mọc ra từ cạnh vai, không thấy đầu ống
  // tư thế: vị trí bàn tay [x,y,z] + hướng khuỷu [x,y,z] cho tay trái rồi tay phải (tự co về nếu quá tầm với)
  const W=bw, idL=[-.42*W,.79,.10,-1,.1,-.5], idR=[.42*W,.79,.10,1,.1,-.5];
  const POSE={ idle:[idL,idR], lamp:[idL,[.52*W,1.17,.40,1,-.7,-.1]], soi:[idL,[.50,1.12,.60,1,-.5,0]], hip:[[-.345*W,.86,.13,-1,.2,-.3],[.345*W,.86,.13,1,.2,-.3]], up:[[-.68,1.78,.2,-1,-.6,0],[.68,1.78,.2,1,-.6,0]], panic:[[-.70,1.66,.16,-.5,-1,0],[.70,1.66,.16,.5,-1,0]], hoang:[[-.70,1.66,.16,-.5,-1,0],[.66,1.32,.34,.6,-1,0]],
    wave:[idL,[.74,1.72,.14,.6,-1,0]], think:[[-.02,1.02,.36,-1,-.3,.2],[.13,1.36,.43,1,-.8,0]], carry:[[-.6,1.0,.2,-1,0,0],[.44,2.02,.14,1,-.3,0]], run:[[-.42,1.15,.3,-1,-.6,-.4],[.42,1.15,.3,1,-.6,-.4]], reach:[[-.2,1.50,.72,-1,-.6,0],[.22,1.28,.74,1,-.6,0]], pull:[[-.05,1.10,.46,-1,-.35,0],[.07,1.02,.36,1,-.35,0]], bam:[[-.56,.80,.18,-1,.4,-.2],[.56,.80,.18,1,.4,-.2]], goi:[[-.17,1.42,.46,-1,-.5,0],[.68,1.70,.16,.6,-1,0]], ngam:[[-.09,1.24,.36,-1,-.6,0],[.09,1.24,.36,1,-.6,0]] };
  const m4=new THREE.Matrix4(), smooth=k=>{ k=Math.min(1,Math.max(0,k)); return k*k*(3-2*k); };
  root.userData={ non:head.userData.non, hold, head, face, body, bob, kieu:c, an:{tay:[aL,aR,hL,hR],chan:[lL,lR,fL,fR]},
    /** t: giây TỪ ĐẦU CẢNH. s: {pose, from+k (chuyển tư thế), mood, mouth, level(0..1 độ mở miệng), look:[x,y], sweat, blush, walk|run = vận tốc theo đơn vị nhân vật/giây, shake, tilt, lean, crouch, frozen, seed, hands:[V|null,V|null] toạ độ THẾ GIỚI để nắm vật,
        root.userData.ngoi = D: ngồi ghế thấp, gốc nhân vật đặt THẤP hơn sàn D (đơn vị nhân vật), gối gập, bàn chân nằm đúng mặt sàn;
        tayThan:[V|null,V|null] như hands nhưng theo toạ độ thân (bob), dai = hệ số tay kéo dài kiểu cao su (treo lủng lẳng), chanThan:[V,V] cổ chân theo toạ độ gốc nhân vật + dc = hệ số chân dài;
        hong:true giữ hông trên bàn chân khi khom} */
    pose(t,s={}){ s={pose:'idle',mood:'calm',mouth:'flat',look:[0,0],sweat:false,blush:c.blush,walk:0,run:0,shake:0,tilt:0,tear:false,lean:0,crouch:0,frozen:false,seed:0,eye:1,blinkAt:.35,...s};
      const v=s.run||s.walk, f=s.run?2.4:2.1, dut=s.run?.42:.58, ph=t*f+s.seed*.37, cyc=x=>x-Math.floor(x), shock=s.mood==='shock', sk=s.shake?Math.sin(t*6.4*6.2832):0, keo=s.pose==='pull', nhip=Math.sin(t*3.6+(s.seed||0)*.15), tho=s.frozen?0:Math.sin(t*2.1+s.seed*1.7);
      // THÂN: thở nhẹ, dồn trọng tâm; đi thì nhún theo bước; kéo dây thì ngả ra sau theo nhịp
      const nun=v?(s.run?.055:.022)*(1-Math.cos(ph*2*6.2832))/2:0;
      bob.position.z=0; bob.position.set(sk*.03*s.shake+(v||keo||s.frozen?0:Math.sin(t*.9+s.seed)*.008), nun-s.crouch-(v?.03:0)-(keo?.075:0), 0);
      bob.rotation.set((s.run?.13:v?.04:0)+s.lean+(keo?-.17-.07*nhip:0), v?Math.sin(ph*6.2832)*(s.run?.12:.07):0, v?Math.sin(ph*6.2832)*.025:0);
      if(s.hong) bob.position.z=-Math.sin(bob.rotation.x)*.62; body.scale.set(1-.006*tho,1+.012*tho,1-.006*tho); bob.updateMatrix();
      // ĐẦU: bù lại độ nghiêng thân để mặt luôn hướng về trước, chạy thì trễ nửa nhịp
      head.rotation.set(-bob.rotation.x*.75-s.look[1]*.10+(v?Math.cos(ph*2*6.2832)*.03:0)+tho*.008, s.look[0]*.28-bob.rotation.y*.8, s.tilt-bob.rotation.z+(v?Math.sin(t*1.45*6.2832+s.seed)*.045:s.frozen?0:Math.sin(t*1.38+s.seed)*.03)+sk*.03*s.shake);
      head.position.y=CY+tho*.006+(v?Math.sin(ph*2*6.2832-.9)*.012:0);
      duoi.forEach(G=>{ const q=v?Math.sin(ph*2*6.2832-1.2)*.22+.15:s.frozen?0:Math.sin(t*1.38+s.seed-.8)*.05+sk*.12*s.shake; G.rotation.z=G.userData.s*(.36+Math.max(-.1,q)); G.rotation.x=v?.25:0; });
      // TAY
      const A=POSE[s.run&&s.pose==='idle'?'run':s.pose]||POSE.idle, B=s.from?POSE[s.from]:null, k=B?smooth(s.k??1):1; const inv=m4.copy(bob.matrix).invert(); root.updateMatrixWorld();
      [[aL,hL,-1,0],[aR,hR,1,1]].forEach(([L,H,q,i])=>{ const a=A[i],b=B?B[i]:a,g=n=>b[n]+(a[n]-b[n])*k, h=V(g(0),g(1),g(2)), pole=V(g(3),g(4),g(5)), nam=s.hands&&s.hands[i];
        if(v&&(s.pose==='idle'||(s.pose==='lamp'&&!i))){ const w=Math.sin(ph*6.2832+(i?Math.PI:0)); if(s.run) h.set(q*(.37-.10*w),1.10+.22*w,.12+.32*w); else h.set(q*.41,.83+.05*Math.abs(w),.06+.24*w); pole.set(q*(s.run?.45:.8),-.8,-.9); }
        if(s.pose==='panic'||(s.pose==='hoang'&&!i)){ h.y+=Math.sin(t*2.4*6.2832+s.seed+i*Math.PI)*.07*k; h.x+=q*Math.cos(t*2.4*6.2832+i)*.02; }
        if(s.pose==='wave'&&i){ h.x+=Math.sin(t*2.2*6.2832)*.10; h.y+=Math.cos(t*4.4*6.2832)*.015; }
        if(s.pose==='reach'){ const w=Math.sin(t*3.2+i*Math.PI); h.z+=.10*w; h.y+=.07*Math.cos(t*3.2+i*Math.PI); }
        if(keo&&!nam) h.z+=nhip*.05; if(nam) h.copy(nam).applyMatrix4(m4.copy(root.matrixWorld).invert()).applyMatrix4(m4.copy(bob.matrix).invert());
        const tt=s.tayThan&&s.tayThan[i]; if(tt){ h.copy(tt); pole.set(q*(s.dai?1:.9),s.dai?.25:-.1,s.dai?-.35:-1); } const p=V(VAI.x*q,VAI.y,VAI.z),[e,Q]=xuong(p,h,LA*(s.dai||1),LA*(s.dai||1),pole); H.position.copy(Q); L.userData.set(p,Q,e); });
      // vật cầm tay treo thẳng đứng dưới bàn tay, lắc theo quán tính
      hold.position.copy(hR.position).applyMatrix4(bob.matrix); hold.rotation.set(v?Math.sin(ph*2*6.2832-.6)*.16-.08:Math.sin(t*2.6+s.seed)*.035, 0, v?Math.sin(ph*6.2832-.5)*.14:Math.sin(t*2.1+s.seed+1)*.05+sk*.08*s.shake);
      // CHÂN: pha trụ bàn chân lùi đúng bằng vận tốc nên không trượt; pha đưa nhấc gối
      const bien=v*dut/f/2; [[lL,fL,-1,0],[lR,fR,1,.5]].forEach(([L,F,q,o])=>{ let z=0,y=0,rx=0; const x=HONG*q;
        if(v){ const c=cyc(ph+o); if(c<dut) z=bien*(1-2*c/dut); else { const w=(c-dut)/(1-dut),e=smooth(w); z=-bien+2*bien*e; y=Math.sin(Math.PI*w)*(s.run?.20:.10); rx=(1-w)*.7*Math.sin(Math.PI*w)-.25*w*Math.sin(Math.PI*w); } }
        else if(keo){ z=q<0?.20:-.16; }
        else if(s.step){ const w=Math.min(1,Math.max(0,s.step*2-(q>0?0:1))); y=Math.sin(Math.PI*w)*.13; }
        const hip=V(HONG*q,TILE.legVis+.10,0).applyMatrix4(bob.matrix), D=root.userData.ngoi||0, ct=s.chanThan&&s.chanThan[q<0?0:1], ank=ct||(D?V(x*1.15,.085+D,.43):V(x,.085+y,z)), [e,Q]=xuong(hip,ank,LL*(s.dc||1),LL*(s.dc||1),D?V(q*.35,1,.1):V(q*.12,.0,1)); L.userData.set(hip,Q,e); F.position.set(Q.x+.008*q,Q.y-.045,Q.z+.045); F.rotation.x=ct?.75:rx; });
      // chớp mắt: đóng/mở tức thì, giữ 5 khung; đứng sốc thì không chớp
      const bt=t-s.blinkAt, blink=(!shock||!!s.run)&&bt>=0&&(bt%4)<1/6, sq=s.mood==='squint', hap=s.mood==='joy', mo_=!blink&&!sq&&!hap;
      const kE=shock?TILE.eyeShock/TILE.eye:s.eye, kp=shock?TILE.pupilShock/(TILE.eye*TILE.pupil):s.eye; eyes.forEach(e=>{ for(const q of['vo','tr','ng','dom']) e[q].visible=mo_; e.bl.visible=blink&&!sq&&!hap; e.sq.visible=sq; e.hp.visible=hap; if(mo_){ const px=e.x+s.look[0]*.036*kE-(shock?.006*e.s:0),py=ey+s.look[1]*.036*kE; dat(e.vo,e.x,ey,0,kE); dat(e.tr,e.x,ey,0,kE*(shock?1.03:1)); dat(e.ng,px,py,0,kp); dat(e.dom,px-pr*.3*kp,py+pr*.4*kp,0,kp); } });
      const b={calm:[.142,0],worry:[.165,.3],shock:[.152,.24],angry:[.128,-.42],squint:[.13,-.5],happy:[.16,.06],joy:[.17,.1],sad:[.15,.32]}[s.mood]||[.142,0]; brows.forEach((m,i)=>{ const q=i?1:-1; dat(m,.137*q,b[0],-q*b[1]); });
      const op=s.level!=null&&s.level>.06; if(op||s.mouth==='open') setTalk(op?s.level:.8,shock); const show=op||s.mouth==='open'?'talk':s.mouth; for(const q in mo) mo[q].visible=q===show;
      const gk=(t*.55+.25)%1, le=!!s.tear; dr.forEach((m,i)=>{ m.visible=!!s.sweat||le; if(m.visible) dat(m,(le?(c.beard?-.295-gk*.012:-.165-gk*.02):-.335)+(i===2?-.012:0),(le?(c.beard?-.06-gk*.13:-.135-gk*.17):.13-gk*.16)-(i===2?.028:0),-.06,Math.min(1,gk*6)*(le?.72:1)); }); blush.forEach(m=>m.visible=!!s.blush||shock); } };
  root.userData.pose(0); if(c.scale) root.scale.setScalar(c.scale); return root;
}
const T=(o)=>o; export const TU_DO={ // tủ đồ rút từ video tham khảo (khuôn áo giống nhau, khác màu + phụ kiện)
  thanhNien:T({hair:'spiky',shirt:'#93b4dc',pants:'#2f3a5e',pocket:true}), ongLao:T({beard:true,old:true,shirt:'#77573c',pants:'#3a2a30'}), baCu:T({scarf:true,old:true,shirt:'#8a5a30',pants:'#241a2c'}),
  traiLang:T({shirt:'#a08a4c',pants:'#33242a'}), phuKhieng:T({hat:'non',shirt:'#2e6470',pants:'#231a28'}), coNonLa:T({hat:'non',shirt:'#a83258',pants:'#2a1c38'}), chuNonCham:T({hat:'non',shirt:'#3b5a94',pants:'#20243c'}),
  coTocTet:T({braid:true,shirt:'#b0a05a',pants:'#2a2238'}), boDoi:T({hat:'coi',shirt:'#6f9a44',pants:'#5f8a3c'}), taiBeo:T({hat:'taibeo',shirt:'#87a548',pants:'#5f7a34'}), chiXanh:T({hair:'side',shirt:'#5f7f3c',pants:'#2f3a28'}), beTrai:T({shirt:'#c9803e',pants:'#5a3a2a',scale:.62}) };

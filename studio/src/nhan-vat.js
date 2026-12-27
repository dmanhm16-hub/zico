// Nhân vật v3 — dựng theo số đo trung bình 22 mẫu (docs/phan-tich-nhan-vat.md).
// Đơn vị: bề ngang đầu (kể cả viền) = 1. Chân chạm đất ở y = 0, cao tổng ~2.57.
import * as THREE from 'three';
import { std, flat, ink, hullMat, outlined, ellipse, shape, line } from './character.js';
export const TILE={ headH:1.09, bodyW:.73, bodyH:.93, arm:.125, hand:.146, leg:.139, legVis:.52, eye:.19, gap:.251, pupil:.43, eyeShock:.237, pupilShock:.059, line:.022, eyeLine:.011 };
const O=TILE.line, V=(x,y,z=0)=>new THREE.Vector3(x,y,z), INKC='#170508', DARK='#1d1020';
const RX=.5-O, RY=TILE.headH/2-O, RZ=.36, CY=TILE.legVis+TILE.bodyH+TILE.headH/2;
const fz=(x,y)=>RZ*Math.sqrt(Math.max(0,1-(x/RX)**2-(y/RY)**2));
const onFace=(g,dz=.01)=>{ const p=g.attributes.position; for(let i=0;i<p.count;i++) p.setZ(i,fz(p.getX(i),p.getY(i))+dz+p.getZ(i)); g.computeVertexNormals(); return g; };
const curve=(pts,r,dz=.01)=>new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(([x,y])=>V(x,y,fz(x,y)+dz))),24,r,8);
const M=(g,m)=>new THREE.Mesh(g,m);
const dim=(c,k)=>new THREE.Color(c).multiplyScalar(k);

/** ống tay: hai đoạn thẳng nối bằng cung tròn ở khuỷu */
class Elbow extends THREE.Curve{ constructor(p,e,q){ super(); const k=(x)=>Math.min(.5,.13/Math.max(.001,x.distanceTo(e))); this.p=p.clone(); this.q=q.clone(); this.e=e; this.a=e.clone().lerp(p,k(p)); this.b=e.clone().lerp(q,k(q)); const l1=this.p.distanceTo(this.a),l3=this.b.distanceTo(this.q),l2=this.a.distanceTo(this.b)*1.12,L=l1+l2+l3; this.t1=l1/L; this.t2=(l1+l2)/L; }
  getPoint(t,o=new THREE.Vector3()){ if(t<=this.t1) return o.copy(this.p).lerp(this.a,this.t1?t/this.t1:1); if(t>=this.t2) return o.copy(this.b).lerp(this.q,(t-this.t2)/Math.max(1e-6,1-this.t2)); const u=(t-this.t1)/(this.t2-this.t1); return o.set(0,0,0).addScaledVector(this.a,(1-u)*(1-u)).addScaledVector(this.e,2*u*(1-u)).addScaledVector(this.b,u*u); } }
function limb(col,r){ const g=new THREE.Group(),a=M(new THREE.BufferGeometry(),std(col)),b=M(new THREE.BufferGeometry(),new THREE.MeshBasicMaterial({color:INKC,side:THREE.BackSide})),c1=M(new THREE.SphereGeometry(r-O,16,12),a.material),c2=M(new THREE.SphereGeometry(r,16,12),b.material); a.castShadow=true; g.add(a,b,c1,c2);
  g.userData.set=(p,q,bend)=>{ const e=p.clone().add(q).multiplyScalar(.5).add(bend.clone().multiplyScalar(1.25)),c=new Elbow(p,e,q);
    a.geometry.dispose();b.geometry.dispose(); a.geometry=new THREE.TubeGeometry(c,30,r-O,14); b.geometry=new THREE.TubeGeometry(c,30,r,14); c1.position.copy(p); c2.position.copy(p); }; return g; }
/** Mũ/tóc: vỏ bán cầu, mép dưới theo hàm edge(x) */
function cap(col,edge,k=1.05){ const g=new THREE.SphereGeometry(1,56,28,0,Math.PI*2,0,Math.PI/2); const p=g.attributes.position; for(let i=0;i<p.count;i++){ const x=p.getX(i),y=p.getY(i),z=p.getZ(i),X=x*RX*k,e=edge(X)+(-.4-edge(X))*Math.min(1,Math.max(0,(-z-.12)/.5)); /* gáy: tóc hạ thấp dần ra sau */ const Y=e+(RY*k-e)*y, w=Math.sqrt(Math.max(0,1-(Y/(RY*k))**2)), h=Math.hypot(x,z)||1; p.setXYZ(i,x/h*w*RX*k*(y>.999?0:1),Y,z/h*w*RZ*k*1.04*(y>.999?0:1)); } g.computeVertexNormals(); const m=std(col,{roughness:.6}); m.side=THREE.DoubleSide; const a=M(g,m); a.castShadow=true; const G=new THREE.Group(); G.add(a,M(g,hullMat(.016))); return G; }

/** o: skin shirt pants hair(kiểu) hat pocket beard scarf old brow build:{w,h} scale blush braid lashes */
export function nhanVat(o={}){
  const c={skin:'#e6a67c',shirt:'#8fb0d6',pants:'#2b2f4c',hairColor:DARK,hair:'bowl',hat:null,pocket:false,beard:false,scarf:false,old:false,blush:false,braid:false,hatUp:false,build:{w:1,h:1},...o};
  const root=new THREE.Group(),bob=new THREE.Group(),head=new THREE.Group(),face=new THREE.Group(); root.add(bob); const bw=c.build.w, y0=TILE.legVis;
  // THÂN: hình quả lê/viên thuốc, rộng nhất ở ~55% từ đáy, thu hẹp dần lên vai
  const R=(TILE.bodyW/2-O), prof=[[0,.0],[.12,.014],[.215,.06],[.29,.15],[.332,.27],[R,.39],[.335,.52],[.305,.68],[.262,.83],[.215,.97],[.0,1.08]].map(([r,y])=>new THREE.Vector2(r,y+O)); const sp=new THREE.SplineCurve(prof).getPoints(46).map(p=>new THREE.Vector2(Math.max(0,p.x),p.y));
  const bg=new THREE.LatheGeometry(sp,48); bg.scale(bw,1,.74*Math.sqrt(bw)); bg.computeVertexNormals(); const body=outlined(bg,std(c.shirt),O); body.position.y=y0; bob.add(body);
  const rAt=y=>{ let b=sp[0]; for(const p of sp) if(Math.abs(p.y-y)<Math.abs(b.y-y)) b=p; return b.x; }, bz=(x,y)=>{ const r=rAt(y); return .74*Math.sqrt(bw)*r*Math.sqrt(Math.max(0,1-(x/(r*bw))**2)); };
  const seam=(pts,r,col)=>{ const q=M(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(([x,y])=>V(x,y,bz(x,y)+.006)),false,'catmullrom',.02),40,r,6),new THREE.MeshBasicMaterial({color:col})); body.add(q); };
  for(const y of[.73,.56,.40]){ const b=M(new THREE.SphereGeometry(.016,12,8),ink()); b.position.set(0,y,bz(0,y)+.006); body.add(b); }           // 3 cúc
  seam([[-.10,.98],[0,.84],[.10,.98]],.011,dim(c.shirt,.35));                                                                            // cổ chữ V
  if(c.pocket) for(const s of[-1,1]){ const x=.175*s; seam([[x-.075,.49],[x+.075,.49],[x+.075,.32],[x-.075,.32],[x-.075,.49]],.0065,dim(c.shirt,.3)); }  // 2 túi
  // ĐẦU
  head.position.set(0,CY,.29); bob.add(head); const hg=new THREE.SphereGeometry(1,56,40); hg.scale(RX,RY,RZ); hg.computeVertexNormals(); head.add(outlined(hg,std(c.scarf?c.hairColor:c.skin),O),face);
  const edge=x=>.262-Math.abs(x)*.47; const hairM=std(c.hairColor,{roughness:.6});
  const low=c.hat==='non'&&!c.hatUp; // nón đội thấp: vành che nửa mắt
  if(!c.scarf&&(!c.hat||c.hatUp)){ head.add(cap(c.hairColor,c.hair==='side'?x=>.2-(x+.12)*(x>-.12?.42:-.7):edge)); }
  if(c.hair==='spiky') [[-.2,.40],[-.02,.47],[.17,.43],[.31,.30]].forEach(([x,y],i)=>{ const dir=[-.17,-.04,.13,.24][i],g=new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(V(x*.7,y-.08),V(x*.92,y+.09),V(x+dir*.8,y+.2)),14,.068,12); const p=g.attributes.position,n=15,seg=13; for(let a=0;a<n;a++){ const k=1-(a/(n-1))*.62,cx=[0,0,0]; for(let b=0;b<12;b++){ cx[0]+=p.getX(a*seg+b)/12;cx[1]+=p.getY(a*seg+b)/12;cx[2]+=p.getZ(a*seg+b)/12; } for(let b=0;b<seg;b++) p.setXYZ(a*seg+b,cx[0]+(p.getX(a*seg+b)-cx[0])*k,cx[1]+(p.getY(a*seg+b)-cx[1])*k,cx[2]+(p.getZ(a*seg+b)-cx[2])*k); } g.computeVertexNormals(); const e=M(new THREE.SphereGeometry(.0258,10,8),hairM); e.position.set(x+dir*.8,y+.2,0); head.add(outlined(g,hairM,.014),e); });
  if(c.hair==='long'||c.braid){ const g=new THREE.SphereGeometry(1,40,30); g.scale(.5,.56,.3); g.computeVertexNormals(); const m=outlined(g,hairM,O); m.position.set(0,-.05,-.1); head.add(m); }
  if(c.braid){ const m=outlined(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(V(-.2,-.38,.1),V(-.13,-.6,.36),V(-.1,-.93,.31)),20,.05,12),hairM,.014),t=outlined(new THREE.SphereGeometry(.05,14,10),std('#b8323a'),.012); t.position.set(-.1,-.93,.31); head.add(m,t); }
  if(c.hair==='pigtail') for(const s of[-1,1]){ const g=new THREE.SphereGeometry(1,24,18); g.scale(.115,.215,.115); g.computeVertexNormals(); const m=outlined(g,hairM,.016),b=outlined(new THREE.SphereGeometry(.058,16,12),std(c.ribbon||'#e8b23a'),.012); m.position.set(s*.535,-.1,.02); m.rotation.z=s*.42; b.position.set(s*.47,.1,.06); head.add(m,b); }
  if(c.scarf){ // khăn mỏ quạ: đầu là khăn, khuôn mặt là mảng da hình trám + dải tóc bạc
    const N=64,K=10,P=[0,-.05,0],I=[]; for(let k=1;k<=K;k++)for(let i=0;i<N;i++){ const a=i/N*6.283,dx=Math.cos(a),dy=Math.sin(a); let r=1/Math.hypot(dx/.425,dy/.43); const L=(.215+.05)/Math.max(1e-4,dy+Math.abs(dx)*.72); if(dy+Math.abs(dx)*.72>0) r=Math.min(r,L); P.push(dx*r*k/K,-.05+dy*r*k/K,0); } for(let i=0;i<N;i++) I.push(0,1+i,1+(i+1)%N); for(let k=1;k<K;k++)for(let i=0;i<N;i++){ const a=1+(k-1)*N+i,b=1+(k-1)*N+(i+1)%N; I.push(a,a+N,b,b,a+N,b+N); }
    const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); g.setIndex(I); face.add(M(onFace(g,.008),std(c.skin)),M(curve([[-.265,.085],[-.13,.225],[0,.3],[.13,.225],[.265,.085]],.036,.02),flat('#efe3d6',.12))); }
  // MŨ: vành ở ngay trên mắt (0.71 đầu tính từ cằm)
  const by=c.hatUp?.285:.175;
  if(c.hat==='non'){ const g=new THREE.LatheGeometry([[.0,.70],[.03,.685],[.4,.33],[.775,0],[.74,-.015],[.3,.1]].map(p=>new THREE.Vector2(...p)),48); g.computeVertexNormals(); const m=outlined(g,std('#ecc98c',{side:THREE.DoubleSide}),.016); m.position.y=by; m.rotation.x=.06; head.add(m); for(const k of[.25,.45,.65,.85]){ const t=M(new THREE.TorusGeometry(.775*k+.006,.0065,6,56),new THREE.MeshBasicMaterial({color:'#8a6a3a'})); t.rotation.x=Math.PI/2; t.position.y=.70*(1-k)+.004; m.add(t); } }
  if(c.hat==='coi'){ const col=c.hatColor||'#5f8a3a',d=new THREE.SphereGeometry(1,40,20,0,6.2832,0,Math.PI/2); d.scale(.43,.43,.4); const m=outlined(d,std(col),.018),b=new THREE.LatheGeometry([[.36,.055],[.45,.045],[.635,-.01],[.62,-.045],[.4,-.01]].map(p=>new THREE.Vector2(...p)),48),r=outlined(b,std(col,{side:THREE.DoubleSide}),.016); m.position.y=by+.03; r.position.y=by; const band=M(new THREE.TorusGeometry(.43,.012,6,48),ink()); band.rotation.x=Math.PI/2; band.scale.y=.93; band.position.y=by+.075; head.add(m,r,band); }
  if(c.hat==='taibeo'){ const col=c.hatColor||'#6f8f3e',d=new THREE.SphereGeometry(1,40,20,0,6.2832,0,Math.PI/2); d.scale(.46,.4,.4); const m=outlined(d,std(col),.018),b=new THREE.LatheGeometry([[.43,.09],[.56,.03],[.68,-.05],[.66,-.075],[.44,.02]].map(p=>new THREE.Vector2(...p)),72),p=b.attributes.position; for(let i=0;i<p.count;i++){ const a=Math.atan2(p.getZ(i),p.getX(i)),q=Math.hypot(p.getX(i),p.getZ(i)); p.setY(i,p.getY(i)+Math.sin(a*5+.6)*.05*Math.max(0,(q-.43)/.25)); } b.computeVertexNormals(); m.position.y=by+.06; const r=outlined(b,std(col,{side:THREE.DoubleSide}),.016); r.position.y=by; head.add(m,r); }
  if(c.hat){ const g=new THREE.SphereGeometry(1,40,16,0,6.2832,1.2,1.0); g.scale(RX*1.012,RY*1.012,RZ*1.02); const back=M(g,hairM); back.position.z=-.06; head.add(back); }
  // MẮT: tròng trắng có viền mảnh, con ngươi đen + đốm sáng lệch trên-trái
  const er=TILE.eye/2,ey=low?.05:-.005; const eyes=[-1,1].map(s=>{ const g=new THREE.Group(),op=new THREE.Group(); op.add(M(ellipse(er,er),ink())); const w=M(ellipse(er-TILE.eyeLine,er-TILE.eyeLine),flat('#fff6ec',.4)); w.position.z=.004; op.add(w);
    const p=new THREE.Group(),pr=er*TILE.pupil; p.position.z=.008; p.add(M(ellipse(pr,pr*1.06),ink())); const hl=M(ellipse(pr*.32,pr*.32),new THREE.MeshBasicMaterial({color:'#fff'})); hl.position.set(-pr*.3,pr*.4,.003); p.add(hl); op.add(p);
    const bl=M(line([[-.085,0],[0,.001],[.085,0]],.011),ink()),sq=M(line((s<0?[[-.06,.05],[.05,0],[-.06,-.05]]:[[.06,.05],[-.05,0],[.06,-.05]]),.013),ink()),hp=M(line([[-.075,-.015],[-.04,.03],[.04,.03],[.075,-.015]],.013),ink()); g.add(op,bl,sq,hp); const x=TILE.gap/2*s; g.position.set(x,ey,fz(x,ey)+.02); g.rotation.y=x*.8; face.add(g); return {g,op,p,bl,sq,hp,s}; });
  if(low){ const pts=[];for(let i=-10;i<=10;i++)pts.push([i*.0415,.115]); const b=M(curve(pts,.034,.022),new THREE.MeshBasicMaterial({color:'#1c0d0d'})); face.add(b); } // bóng vành nón che nửa trên mắt
  const bm=c.old?flat('#f0e6da',.12):ink(),brows=[-1,1].map(s=>{ const w=c.old?.07:.078,m=M(line([[-w,-.006*1],[0,.012],[w,-.006]],c.old?.017:.015),bm); face.add(m); m.visible=!low; return m; });
  face.add(M(curve([[.002,-.06],[.008,-.1],[.0,-.13]],.009,.004),std(dim(c.skin,.62)))); // mũi: một gạch cùng tông da
  if(c.old) for(const s of[-1,1]) face.add(M(curve([[.07*s,-.115],[.14*s,-.135],[.22*s,-.11]],.006,.004),std(dim(c.skin,.68))));
  const blush=[-1,1].map(s=>{ const g=ellipse(.058,.036,32); g.translate(.205*s,-.125,0); const m=M(onFace(g,.012),new THREE.MeshStandardMaterial({color:'#ff7a63',transparent:true,opacity:.7})); face.add(m); return m; });
  // MIỆNG: các hình nét + miệng nói có ĐỘ MỞ LIÊN TỤC (0..1)
  const mg=new THREE.Group(); mg.position.set(0,-.215,fz(0,-.215)+.038); face.add(mg); const mo={}; const add=(k,...m)=>{ const g=new THREE.Group(); m.forEach(q=>g.add(q)); mo[k]=g; mg.add(g); };
  add('flat',M(line([[-.06,0],[0,.001],[.06,0]],.015),ink())); add('smile',M(line([[-.115,.035],[-.07,-.018],[0,-.036],[.07,-.018],[.115,.035]],.016),ink())); add('sad',M(line([[-.085,-.03],[-.04,.012],[.04,.012],[.085,-.03]],.014),ink()));
  add('wavy',M(line([[-.1,-.012],[-.066,.02],[-.033,-.016],[0,.02],[.033,-.016],[.066,.02],[.1,-.012]],.013),ink()));
  { const T=M(ellipse(.11,.058),ink()); const w=M(ellipse(.098,.046),flat('#fffaf2',.4)); w.position.z=.004; add('teeth',T,w,...[-.05,0,.05].map(x=>{ const l=M(line([[x,-.042],[x,.0],[x,.042]],.004),ink()); l.position.z=.007; return l; })); }
  const talk=new THREE.Group(),tk=['ink','red','teeth','tongue'].map((k,i)=>{ const m=M(new THREE.BufferGeometry(),[ink(),flat('#8a0f1c',.2),flat('#fffaf2',.4),flat('#e0596c',.25)][i]); m.position.z=i*.003; talk.add(m); return m; }); mo.talk=talk; mg.add(talk);
  let lastA=-1; const setTalk=(a,shock)=>{ const key=a+(shock?9:0); if(Math.abs(key-lastA)<.02)return; lastA=key; const w=shock?.062+.028*a:.105-.028*a,top=shock?.055*a+.02:.034,bot=-(shock?.05+.12*a:.022+.115*a); // trên gần như cố định, hàm dưới hạ xuống
    const sh=(k)=>shock?(()=>{ const g=ellipse(w+k,(top-bot)/2+k); g.translate(0,(top+bot)/2,0); return g; })():shape(s=>{ s.moveTo(-w-k,top*(shock?0:.6)); s.bezierCurveTo(-w-k,top+k*1.2,w+k,top+k*1.2,w+k,top*(shock?0:.6)); s.bezierCurveTo(w+k,bot*1.28-k*1.3,-w-k,bot*1.28-k*1.3,-w-k,top*(shock?0:.6)); });
    const T=[sh(.013),sh(0),shape(s=>{ if(shock){ s.moveTo(0,0); s.lineTo(.0001,0); s.lineTo(0,.0001); return; } s.moveTo(-w*.86,top*.72); s.lineTo(w*.86,top*.72); s.quadraticCurveTo(w*.7,-.002,0,-.004); s.quadraticCurveTo(-w*.7,-.002,-w*.86,top*.72); }),ellipse(w*.55,Math.max(.006,-bot*.26))]; T[3].translate(0,bot*.62,0); tk.forEach((m,i)=>{ m.geometry.dispose(); m.geometry=T[i]; }); }; setTalk(0,false);
  if(c.beard){ // râu tóc bạc: khối 3D có lọn, gốc ôm cằm, ngọn thuôn và so le
    const LI=new THREE.Color(c.beardColor||'#fbf6ee'),DK=new THREE.Color(c.beardDark||'#a99c92'),hm=()=>new THREE.MeshStandardMaterial({vertexColors:true,roughness:.95,side:THREE.DoubleSide,emissive:'#f0e6da',emissiveIntensity:.07});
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
  const drop=M(shape(s=>{ s.moveTo(0,.075);s.bezierCurveTo(.055,-.01,.042,-.06,0,-.06);s.bezierCurveTo(-.042,-.06,-.055,-.01,0,.075); }),flat('#a9d0f5',.45)),dropI=M(shape(s=>{ s.moveTo(0,.093);s.bezierCurveTo(.07,-.01,.055,-.074,0,-.074);s.bezierCurveTo(-.055,-.074,-.07,-.01,0,.093); }),ink()),dr=new THREE.Group(); dropI.position.z=-.003; dr.add(dropI,drop); dr.position.set(-.2,.14,fz(-.2,.14)+.05); face.add(dr);
  // TAY CHÂN
  const aL=limb(c.shirt,TILE.arm/2),aR=limb(c.shirt,TILE.arm/2),lL=limb(c.pants,TILE.leg/2),lR=limb(c.pants,TILE.leg/2); bob.add(aL,aR); root.add(lL,lR); const hand=()=>outlined(new THREE.SphereGeometry(TILE.hand/2-O*.85,22,16),std(c.skin),O*.85),hL=hand(),hR=hand(); bob.add(hL,hR); const hold=new THREE.Group(); hold.position.set(0,.13,.06); hR.add(hold);
  const foot=()=>{ const g=new THREE.SphereGeometry(1,22,14); g.scale(.088,.036,.13); g.computeVertexNormals(); return outlined(g,std(c.shoe||'#5a2b22'),.014); },fL=foot(),fR=foot(); root.add(fL,fR);
  const S={x:.236*bw,y:1.33,z:.135} /* tâm khớp vai nằm sát mặt áo: nhìn nghiêng không hở */;
  // tư thế: [tay trái, tay phải] = [x,y,z, khuỷu x, khuỷu y]
  const POSE={ idle:[[-.41*bw,.8,.27,-.19,0],[.41*bw,.8,.27,.19,0]], lamp:[[-.41*bw,.8,.27,-.19,0],[.27*bw,1.03,.4,.27,-.02]], hip:[[-.36*bw,.95,.24,-.24,-.03],[.36*bw,.95,.24,.24,-.03]], up:[[-.5,1.95,.27,-.12,-.1],[.5,1.95,.27,.12,-.1]], panic:[[-.72,1.62,.27,-.1,-.17],[.72,1.62,.27,.1,-.17]], wave:[[-.41*bw,.8,.27,-.19,0],[.62,1.8,.27,.1,-.14]], think:[[-.36*bw,.95,.24,-.24,-.03],[.1,1.53,.42,.15,-.25]], carry:[[-.6,1.0,.2,-.1,.13],[.44,2.02,.14,.1,-.05]], run:[[-.66,1.5,.27,-.06,-.12],[.66,1.5,.27,.06,-.12]], reach:[[-.16,1.46,.98,-.02,-.05],[.2,1.16,.96,.02,-.05]], pull:[[-.08,1.12,.5,-.24,-.05],[.1,1.02,.54,.24,-.05]] };
  root.userData={ hold, head, face, kieu:c,
    /** t: giây TỪ ĐẦU CẢNH. s: {pose, mood, mouth, level(0..1 độ mở miệng), look:[x,y], sweat, blush, walk|run, shake, tilt, frozen, seed} */
    pose(t,s={}){ s={pose:'idle',mood:'calm',mouth:'flat',look:[0,0],sweat:false,blush:c.blush,walk:0,run:0,shake:0,tilt:0,frozen:false,seed:0,eye:1,blinkAt:.35,...s};
      const mv=s.walk||s.run, f=s.run?2.4:2.1, ph=t*f*6.2832+s.seed, sw=Math.sin(ph), shock=s.mood==='shock', sk=s.shake?Math.sin(t*6.4*6.2832):0;
      bob.position.set(sk*.05*s.shake+(mv?Math.sin(ph)*.012:0), mv?Math.abs(Math.sin(ph))*(s.run?.05:.035):0, 0); bob.rotation.z=s.run?-.09:0;
      // đi: đầu lắc 1.45 Hz ±3.5° (chậm hơn nhịp chân); đứng: đung đưa rất chậm ±2°; run sợ: 6.4 Hz ±1.7°
      head.rotation.z=s.tilt+(mv?Math.sin(t*1.45*6.2832+s.seed)*.061:s.frozen?0:Math.sin(t*.22*6.2832+s.seed)*.035)+sk*.03*s.shake; head.rotation.y=s.look[0]*.12;
      const [A,B]=POSE[s.run?'run':s.pose]; const l=V(A[0],A[1],A[2]),r=V(B[0],B[1],B[2]); const amp=s.run?.21:.32;
      const eL=V(A[3],A[4],.02),eR=V(B[3],B[4],.02); const swing=(h,e,q,k)=>{ const u=k*.5+.5; h.set(q*(.46+.17*u)*bw,.72+.61*u,.3); const dx=(h.x-S.x*q)*q,dy=h.y-S.y,n=Math.hypot(dx,dy); e.set(q*-dy/n,dx/n,0).multiplyScalar(.17); };
      if(mv){ if(s.run){ l.y+=sw*amp; r.y-=sw*amp; } else { swing(l,eL,-1,sw); if(s.pose==='idle') swing(r,eR,1,-sw); } }
      if(s.pose==='reach'){ const q=Math.sin(t*5)*.06; l.y+=q; r.y-=q; }
      if(s.pose==='panic'){ const q=Math.sin(t*2.4*6.2832+s.seed)*.09; l.y+=q; r.y-=q; }
      if(s.pose==='wave') r.x+=Math.sin(t*2.2*6.2832)*.09; if(s.pose==='pull'){ const q=Math.sin(t*3.6+s.seed*.15); l.z+=q*.08; r.z+=q*.08; bob.rotation.x=-.06+q*.06; } else bob.rotation.x=0;
      hL.position.copy(l);hR.position.copy(r); aL.userData.set(V(-S.x,S.y,S.z),l,eL); aR.userData.set(V(S.x,S.y,S.z),r,eR);
      [[lL,fL,-1,ph],[lR,fR,1,ph+Math.PI]].forEach(([L,F,q,p])=>{ const a=mv?Math.sin(p):0,up=mv?Math.max(0,Math.cos(p))*(s.run?.2:.13):0,x=.142*q*Math.sqrt(bw)+a*.09*(mv?1:0),fy=.04+up; F.position.set(x+.01*q,fy,a*.2+.05); L.userData.set(V(.142*q*Math.sqrt(bw),y0+.12+bob.position.y,0),V(x,fy+.05,a*.2),V(mv?.03*q:0,0,.03+up*.4)); });
      // chớp mắt: đóng/mở tức thì, giữ 5 khung (1/6 s), lần đầu ~0.35 s sau khi vào cảnh, sau đó ~4 s/lần; đứng sốc thì không chớp, vừa chạy vừa sốc thì có
      const bt=t-s.blinkAt, blink=(!shock||!!s.run)&&bt>=0&&(bt%4)<1/6, sq=s.mood==='squint', hap=s.mood==='joy';
      const k=shock?TILE.eyeShock/TILE.eye:s.eye; eyes.forEach(e=>{ e.op.visible=!blink&&!sq&&!hap; e.bl.visible=blink&&!sq&&!hap; e.sq.visible=sq; e.hp.visible=hap; e.op.scale.setScalar(k); e.p.scale.setScalar(shock?TILE.pupilShock/(TILE.eye*TILE.pupil)/k:1); e.p.position.x=s.look[0]*.034+(shock?-.006*e.s:0); e.p.position.y=s.look[1]*.034; });
      const b={calm:[.142,0],worry:[.165,.3],shock:[.19,.34],angry:[.125,-.5],squint:[.13,-.55],happy:[.16,.06],joy:[.17,.1],sad:[.15,.32]}[s.mood]||[.142,0]; brows.forEach((m,i)=>{ const q=i?1:-1,x=.135*q; m.position.set(x,b[0],fz(x,b[0])+.022); m.rotation.z=-q*b[1]; });
      const op=s.level!=null&&s.level>.06; if(op||s.mouth==='open') setTalk(op?s.level:.8,shock); const show=op||s.mouth==='open'?'talk':s.mouth; for(const q in mo) mo[q].visible=q===show;
      dr.visible=!!s.sweat; blush.forEach(m=>m.visible=!!s.blush||shock); } };
  root.userData.pose(0); if(c.scale) root.scale.setScalar(c.scale); return root;
}
const T=(o)=>o; export const TU_DO={ // tủ đồ rút từ video tham khảo (khuôn áo giống nhau, khác màu + phụ kiện)
  thanhNien:T({hair:'spiky',shirt:'#93b4dc',pants:'#2f3a5e',pocket:true}), ongLao:T({beard:true,old:true,shirt:'#77573c',pants:'#3a2a30'}), baCu:T({scarf:true,old:true,shirt:'#8a5a30',pants:'#241a2c'}),
  traiLang:T({shirt:'#a08a4c',pants:'#33242a'}), phuKhieng:T({hat:'non',shirt:'#2e6470',pants:'#231a28'}), coNonLa:T({hat:'non',shirt:'#a83258',pants:'#2a1c38'}), chuNonCham:T({hat:'non',shirt:'#3b5a94',pants:'#20243c'}),
  coTocTet:T({braid:true,shirt:'#b0a05a',pants:'#2a2238'}), boDoi:T({hat:'coi',shirt:'#6f9a44',pants:'#5f8a3c'}), taiBeo:T({hat:'taibeo',shirt:'#87a548',pants:'#5f7a34'}), chiXanh:T({hair:'side',shirt:'#5f7f3c',pants:'#2f3a28'}), beTrai:T({shirt:'#c9803e',pants:'#5a3a2a',scale:.62}) };

// ==== TẬP 34: TẦNG MƯỜI BA ====
import * as CC from '../src/chung-cu.js';
import * as XG from '../src/xom-gia.js';
for(const k in Z)delete Z[k];
const a0=(n,j=0)=>GIONG[n-1].loi[j]?.a??0, a1=(n,j=0)=>GIONG[n-1].loi[j]?.het??0, D34=n=>GIONG[n-1].dur;
const nho=(a,b,t)=>ez((t-a)/(b-a)), song01=(t,a,b)=>t>=a&&t<b;
const ten=(h,s)=>{ h.userData.ten=s; return h; };
const m5=(sc,t_,x=0,z=0,ry=0,nhan_)=>{ const h=moi5(t_); h.scale.setScalar(KHO5[t_].s*.84); h.position.set(x,0,z); h.rotation.y=ry; sc.add(h); return ten(K0(chan(sc,h,.38*KHO5[t_].s)),nhan_||t_); };
const HAI34={shirt:'#3f6fb0',pants:'#2a2a38',hair:'side',v5:{dau:.96}}, H34=(sc,x=0,z=0,ry=0)=>ten(nguoi(sc,HAI34,.95,x,z,ry),'anhHai');
const T34=(sc,x=0,z=0,ry=0)=>ten(teo(sc,x,z,ry),'tèo'), B34=(sc,x=0,z=0,ry=0)=>ten(batu(sc,x,z,ry),'bàTư'), V34=(sc,x=0,z=0,ry=0,k=.92)=>{ const v=ten(vt(sc,x,z,k,ry),'vịt'); const b=L.bongChan(.30*k); b.userData.tick=()=>{ b.position.x=v.position.x; b.position.z=v.position.z; b.visible=v.visible&&v.position.y<.3&&!v.userData.koBong; }; sc.add(b); return v; };
const bm=(sc,x,z,ry)=>m5(sc,'baMuoi',x,z,ry,'bàMười'), cb=(sc,x,z,ry)=>m5(sc,'chuBay',x,z,ry,'chúBảy'), vy=(sc,x,z,ry)=>m5(sc,'coVy',x,z,ry,'côVy'), kh=(sc,x,z,ry)=>m5(sc,'anhKhoa',x,z,ry,'anhKhoa'), bb=(sc,x,z,ry)=>m5(sc,'beBong',x,z,ry,'béBông');
const MATKHO=sc=>sc.traverse(q=>{ const m=q.material; if(m?.emissiveMap&&m.isMeshStandardMaterial&&m.emissiveMap===m.map&&Math.abs(m.roughness-.35)<.01)m.roughness=1; });
const phu=(x,o,mau,k=1,op='multiply')=>{ if(k<=0)return; x.save(); x.globalCompositeOperation=op; x.globalAlpha=k; x.fillStyle=mau; x.fillRect(0,0,o.W,o.H); x.restore(); };
const NANG=(sc,l='thep',b=6)=>L.nang(sc,CC.LUC[l],{bong:b});
/** tay chạm đúng bề mặt: đầu ngón (chi) hoặc khớp ngón (nam) đặt tại điểm P theo hướng d (toạ độ thế giới). he: hở bề mặt. trả {h, n} cho hands[i] và ngon[i] */
const CHAM=(h,P,d,kieu='chi',he=.006)=>{ const s=h.userData.k0||h.scale.x,D=V(...d).normalize(),l=(kieu==='chi'?.098:kieu==='nam'?.074:.060)*s+he; return {h:V(...P).addScaledVector(D,-l),n:D.clone().applyAxisAngle(V(0,1,0),-h.rotation.y)}; };
/** lời nhắc mắt: nhìn từ đầu h tới điểm P → look [x,y] (-1..1) kể cả xoay người */
const NHIN=(h,P,k=1)=>{ const a=Math.atan2(P[0]-h.position.x,P[2]-h.position.z)-h.rotation.y,q=Math.atan2(Math.sin(a),Math.cos(a)),y=P[1]-1.69*(h.userData.k0||.86)/.86,dx=Math.hypot(P[0]-h.position.x,P[2]-h.position.z); return [Math.max(-1,Math.min(1,q*1.1))*k,Math.max(-1,Math.min(1,y/Math.max(.4,dx)*1.3))*k]; };
/** XÓM GIẢ trọn bộ, tâm sân ở (0,0) của nhóm; z0: dời theo z. bo: danh sách món bỏ ra */
const XOMG=(sc,{z0=0,x0=0,bo=[],nha=1,tr=1,thanh=1,seed=4,cuaZ=null,vongO=[-2.15,-.9,.95],daO=[1.72,-1.35],dua=[[-1.75,-2.9,3.6,.5],[1.95,-3.5,3.3,-.55],[-3.3,-4.6,3.9,.6],[3.5,-5.0,3.8,-.6]]}={})=>{ const g=new THREE.Group(); g.position.set(x0,0,z0); sc.add(g); const co=k=>!bo.includes(k),ad=(q,x,y,z,ry=0)=>{ q.position.set(x,y,z); q.rotation.y=ry; g.add(q); return q; },U=[];
  const be=new THREE.Mesh(new THREE.PlaneGeometry(16,14).rotateX(-PI/2),std('#fff',{map:CC.beTong(),color:'#77737f',roughness:.95})); be.receiveShadow=true; ad(be,0,0,-1); ad(XG.thamCo(8.4,9.2),0,0,-2.4);
  const tran=new THREE.Mesh(new THREE.PlaneGeometry(16,14).rotateX(PI/2),new THREE.MeshBasicMaterial({color:'#141838',fog:false})); ad(tran,0,5.3,-1); const sao=new THREE.InstancedMesh(new THREE.SphereGeometry(.022,8,6),new THREE.MeshBasicMaterial({color:new THREE.Color('#fff2c8').multiplyScalar(1.7),toneMapped:false}),120),o=new THREE.Object3D(),r=rng(3); for(let i=0;i<120;i++){ o.position.set((r()-.5)*14,5.24,-7.6+12*r()); o.scale.setScalar(.5+r()); o.updateMatrix(); sao.setMatrixAt(i,o.matrix); } sao.frustumCulled=false; g.add(sao);
  // vách kiếng nhìn ra thành phố
  const K=[]; for(let i=-4;i<=4;i++)K.push(HN.hop(.09,5.3,.12,'#2c3352',i*1.75,2.65,-7.7)); K.push(HN.hop(16,.12,.14,'#2c3352',0,.06,-7.7),HN.hop(16,.10,.12,'#2c3352',0,3.9,-7.7)); g.add(HN.gop(K,{roughness:.5},0)); for(const s of[-1,1]){ const c=outlined(new RoundedBoxGeometry(.62,5.3,.62,3,.04),std('#8a8692',{map:CC.beTong(),roughness:.95}),.010); ad(c,s*4.6,2.65,-6.2); }
  if(thanh){ const tp=CC.thanhPho(sc,{z0:z0-22,seed}); U.push((t,c,o)=>tp(t,o.nhay||0)); }
  const D=co('dua')?dua.map(([x,z,h,nga],i)=>ad(XG.duaChai(i+1,h,{nga,la:i>1?8:9}),x,0,z)):[]; if(D.length)U.push(t=>D.forEach((d,i)=>d.userData.lac(t+i)));
  const R={g,D}; if(nha)R.nha=ad(XG.nhaBia(1.15),0,0,-5.3); if(tr)R.trang=ad(XG.trangDen(.56,{day:1.6}),.95,3.62,-4.0);
  if(co('ao'))R.ao=ad(XG.aoGuong(.95,.62),daO[0],0,daO[1]); if(co('vong'))R.vong=ad(XG.vong(2.6),vongO[0],0,vongO[1],vongO[2]); if(co('rao')){ ad(XG.raoDua(1.7,1),-2.9,0,1.5,.15); ad(XG.raoDua(1.7,2),2.9,0,1.5,-.15); }
  const f=co('den')?XG.denDay(g,[[[-4,3.9,-1.6],[4,3.7,-2.0],.55],[[-4,3.5,-4.4],[4,3.9,-4.0],.5],[[-4,3.8,.9],[4,3.9,.7],.45]]):null; if(f)U.push((t,c,o)=>f(t,c,o.bat??1));
  if(co('de')&&co('dua')){ const [dx,dz]=dua[0],cx_=dx+.15; g.add(HN.gop([HN.tru(.018,.018,.62,'#8a5a30',cx_+.10,2.13,dz+.24,.95,0,0),HN.tru(.006,.006,.20,'#e8433a',cx_+.10,2.215,dz+.492)],{roughness:.7},.004)); R.de=ad(XG.dienThoai(),cx_+.10,1.93,dz+.50,.25); U.push(t=>R.de.userData.ve(t)); }
  am(g,-1.0,2.6,-.4,3.4,6.5,'#ffcf8a'); am(g,1.6,2.9,-2.6,3.0,6,'#ffd9a0'); if(cuaZ!==null){ R.cua=ad(CC.cuaThang({W:9.5,H:5.3}),0,0,cuaZ,PI); }
  R.up=(t,c,o={})=>U.forEach(q=>q(t,c,o)); return R; };
/** chữ nổi tên phim */
const TEN34=(sc,x,y,z,k=1,ry=0)=>{ const o_={day:.26,sang:.6}; const A=[CK(sc,'TẦNG',x,y+.30*k,z,ry,.34*k,{...o_,mau:'#ffffff',canh:'#8a5a2a'}),CK(sc,'MƯỜI BA',x,y-.20*k,z,ry,.50*k,{...o_,mau:'#ffb51f',canh:'#a8420e'})]; A.forEach(q=>q.userData.ten='chữ'); return (t,t0)=>A.forEach((q,j)=>q.userData.L.forEach((o,i)=>{ const u=(t-t0-j*.26-i*.040)/.20; o.g.visible=u>0; if(u>0){ o.g.scale.setScalar(q.userData.co*nay(cl(u))); o.g.position.y=.010*k*Math.sin(t*3+i*.9+j); } })); };
/** thang máy với Tèo và vịt, cửa ở -z */
const THANG=(sc,tuong='CTPN',o={})=>{ NANG(sc,o.l||'thep'); const g=CC.thangMay({tuong}); sc.add(g); g.userData.ten='thang'; am(sc,0,2.3,.9,1.3,4.5,'#e4efff'); return g; };
const RUNGTM=(t,a=.006)=>[a*Math.sin(t*47),a*Math.sin(t*61+1),0];
/** cắt hình trong cảnh: mốc rơi giữa hai khung nên nhoè không lẫn. lop(t,[a,b]) → 0,1,2… ; Tc(a) = giờ cắt thật */
const Tc=a=>Math.round(a*30)/30-.0166, lop=(t,L_)=>L_.reduce((n,a)=>t>=Tc(a)?n+1:n,0);
/** xách đồ: đỉnh quai (cao top, trong hệ của vật) luôn nằm trong lòng bàn tay i; gọi sau P */
const XACH=(h,vat,i,top,{ry=PI/2,dy=.0}={})=>{ h.parent.add(vat); const s=vat.scale.x; return (t,lac=.03)=>{ const p=tayCua(h,i),a=lac*Math.sin(t*2.3+i); vat.position.set(p.x-Math.sin(a)*top*s*Math.cos(h.rotation.y+ry),p.y-top*s*Math.cos(a)+dy,p.z+Math.sin(a)*top*s*Math.sin(h.rotation.y+ry)); vat.rotation.set(0,h.rotation.y+ry,0); }; };
/** bị vải buộc túm */
const BIVAI=()=>{ const g=new THREE.Group(),L_=outlined(new THREE.LatheGeometry([[0,0],[.16,.005],[.235,.06],[.262,.17],[.235,.29],[.14,.385],[.052,.43],[.050,.45],[.085,.50],[.075,.51]].map(q=>new THREE.Vector2(...q)),40),std('#c98a4a',{roughness:.95,side:THREE.DoubleSide}),.009); { const p=L_.children?.[0]?.geometry?.attributes?.position||L_.geometry?.attributes?.position; } g.add(L_); const d=outlined(new THREE.TorusGeometry(.055,.014,8,24).rotateX(PI/2),std('#8a3a2a'),.004); d.position.y=.438; g.add(d); const q=outlined(new THREE.TorusGeometry(.085,.013,8,30,PI*1.25).rotateZ(-PI*.125),std('#8a3a2a'),.004); q.position.y=.505; g.add(q); for(const [x,y,c] of[[.12,.14,'#e8c06a'],[-.10,.22,'#7fb0a0']]){ const v=new THREE.Mesh(new THREE.CircleGeometry(.055,4),std(c)); const z=.268; v.position.set(x,y,Math.sqrt(Math.max(0,.262*.262-x*x))+.004); v.rotation.y=Math.asin(x/.262); g.add(v); } g.traverse(o=>{ if(o.isMesh&&o.material.side!==THREE.BackSide)o.castShadow=o.receiveShadow=true; }); return g; };
/** giỏ bánh ít: bánh xếp trong lòng giỏ, n cái */
const GIOBANH=(R=.34,n=12,o={})=>{ const g=XG.gio(R,o); const V_=n>8?[[.52,8,.20],[.0,1,.24],[.28,3,.235]]:[[.44,n,.20]]; V_.forEach(([r,m,y])=>{ for(let i=0;i<m;i++){ const a=i/m*TAU+r*2,b=XG.banhIt(.155); b.position.set(Math.cos(a)*R*r,y,Math.sin(a)*R*r); b.rotation.set(.16*Math.sin(a)*(r>0),a,-.16*Math.cos(a)*(r>0)); g.add(b); } }); g.userData.ten='giỏ'; return g; };
const LA1={hair:'side',hairColor:'#2c2630',shirt:'#5a6a86',pants:'#2a2c3a',v5:{co:'so',tay:.9}}, LA2={hair:'long',hairColor:'#4a2c2a',shirt:'#c7a98c',pants:'#3a3440',v5:{co:'so',tay:.9}};
const la_=(sc,i,x,z,ry)=>ten(nguoi(sc,[LA1,LA2,...KHACHS][i],[.99,.93,.9,.92,.95,.9][i%6],x,z,ry),'lạ'+i);
/** điện thoại trên tay phải/trái, màn hình hắt sáng lên mặt */
const DTTAY=(h,i=1,s=.62)=>{ const d=XG.dienThoai(); d.scale.setScalar(s); d.userData.ten='điệnthoại'; h.parent.add(d); return ()=>{ const p=tayCua(h,i),r=h.rotation.y; d.position.set(p.x+Math.sin(r)*.075,p.y+.085,p.z+Math.cos(r)*.075); d.rotation.set(0,r+PI,0); d.rotateX(.55); }; };
/** PHÒNG 1407. nen: 'cuaso' | 'vach' ; l: ánh sáng; hai vách bên luôn có */
const PHONG=(sc,{nen='cuaso',l='phong',hong=[1,1],quat=1,nem=1,bep=1,hinh=1,giay=0,cx=.35,W=4.8}={})=>{ NANG(sc,l,8); const U=[],g=new THREE.Group(); sc.add(g); const ad=(q,x,y,z,ry=0)=>{ q.position.set(x,y,z); q.rotation.y=ry; g.add(q); return q; }; ad(CC.sanGo(W,5.6),0,0,.6); const mau=l==='trongchieu'?'#ecd9b8':'#dccdb4';
  if(nen==='cuaso'){ const tp=CC.thanhPho(sc,{z0:-20,luc:l==='trongchieu'?'chieu':'dem'}); U.push((t,o)=>tp(t,o.nhay||0)); ad(CC.vachLo({W,cx,cw:1.9,ch:1.5,cy:1.85,mau}),0,0,-2.2); } else ad(CC.vachTron(W,3.1,mau),0,0,-2.2);
  for(const s of[-1,1])if(hong[s<0?0:1])ad(CC.vachTron(5.6,3.1,mau),s*(W/2+.06),0,.6,-s*PI/2); const tr=new THREE.Mesh(new THREE.PlaneGeometry(W,5.6).rotateX(PI/2),std('#efe6d6')); ad(tr,0,3.1,.6);
  const R={g,U}; if(nem)R.nem=ad(CC.nem(),-1.62,0,-.85); if(bep)R.bep=ad(CC.keBep(),1.66,0,-1.80); if(quat){ R.quat=ad(CC.quat(),.62,0,-1.78); U.push(t=>R.quat.userData.quay(t)); } if(hinh)R.hinh=ad(CC.khungHinh(),-1.45,2.62,-2.12); if(giay)R.giay=ad(CC.toDan(['ĐỪNG HO!']),giay===1?-1.0:giay[0],giay===1?1.9:giay[1],-2.13);
  const d=new THREE.Mesh(new THREE.SphereGeometry(.10,20,16),new THREE.MeshBasicMaterial({color:new THREE.Color('#ffe2a8').multiplyScalar(1.7),toneMapped:false})); ad(d,-.2,2.72,-.6); const dg=new THREE.Mesh(new THREE.CylinderGeometry(.008,.008,.30,6),std('#3a3440')); ad(dg,-.2,2.95,-.6); R.am=am(g,-.2,2.45,-.2,l==='phong'?6.5:3.2,7,'#ffcf95'); R.up=(t,o={})=>U.forEach(q=>q(t,o)); return R; };
/** HÀNH LANG + đèn. trả H (userData của CC.hanhLang) */
const HLANG=(sc,o={})=>{ NANG(sc,o.buoi==='sang'?'sang':'hanh',8); const g=CC.hanhLang(o); g.userData.ten='hành lang'; sc.add(g); return g.userData; };
/** TỔ ONG: người ở từng ô. ds: [[tầng,cột,kiểu]] kiểu: an | mem | ngoi | dung ; trả up(t,f) */
const TOONG=(sc,{a=10,b=17,ds=[],nguoi_=null}={})=>{ const g=CC.nhaCat({a,b}); g.userData.ten='nhà'; sc.add(g); const dl=new THREE.DirectionalLight('#ffe6c8',1.9); dl.position.set(-4,(b-a)*1.3+6,16); dl.target.position.set(0,(b-a)*1.3,0); sc.add(dl,dl.target); sc.add(new THREE.AmbientLight('#ffe9d8',.55)); const o=g.userData.o; for(const k in o){ const [T,c]=k.split('/').map(Number); if(T===13)continue; const q=CC.doO(Math.abs(T*3+c*5+c*c)); q.position.copy(o[k]); sc.add(q); } const H=ds.map(([T,c,f,x=0,z=.05],i)=>{ const p=o[T+'/'+c],h=f?f(sc):la_(sc,i%7,0,0,0); h.position.set(p.x+x,p.y,z); h.userData.k0??=h.scale.x; h.traverse(q=>{ if(q.isMesh)q.castShadow=false; }); return {h,T,c,y:p.y,x:p.x+x,z}; }); return {g,o,H}; };
const BE34=(sc)=>bb(sc,0,0,0);

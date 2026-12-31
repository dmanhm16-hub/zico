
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

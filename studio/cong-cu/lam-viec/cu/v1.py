exec(open('/home/user/zico/studio/cong-cu/lam-viec/cu/sua.py').read())
s=open('src/cai-nut.js').read(); i=s.index("/** kính lặn: gắn"); j=s.index("/** đàn cá: mỗi con")
s=s[:i]+r'''/** kính lặn: gọng ống tròn ôm mặt, viền cao su áp vô da, mặt kính trong, dây CHỈ vòng ra sau đầu. k cỡ, z độ nhô, R bán kính đầu */
export const kinhLan=(dau,{k=1,y=.012,z=.475,mau='#ffb52e',R=.50,cong=.92,ep=1.3}={})=>{ const g=G_(),A=.330,B=.158,r=.125,N=120,P=[]; const seg=(cx,cy,a0)=>{ for(let i=0;i<=8;i++){ const a=a0+i/8*PI/2; P.push([cx+Math.cos(a)*r,cy+Math.sin(a)*r]); } }; const thang=(a,b,n=7)=>{ for(let i=1;i<n;i++)P.push([mix(a[0],b[0],i/n),mix(a[1],b[1],i/n)]); }; seg(A-r,B-r,0); thang([A-r,B],[-A+r,B]); seg(-A+r,B-r,PI/2); seg(-A+r,-B+r,PI); thang([-A+r,-B],[A-r,-B]); seg(A-r,-B+r,PI*1.5); const zc=x=>-cong*x*x, vong=(s,dz)=>new THREE.CatmullRomCurve3(P.map(([x,y_])=>V(x*s,y_*(1+(s-1)*1.7),zc(x*s)+dz)),true,'centripetal');
  const go=std(mau,{roughness:.34}),cs=std('#2b3640',{roughness:.55}); g.add(outlined(new THREE.TubeGeometry(vong(1,0),N,.036,14,true),go,.009)); const vt=new THREE.Mesh(new THREE.TubeGeometry(vong(.925,.012),N,.012,10,true),cs); g.add(vt);
  { const a=vong(1.0,-.012).getPoints(N),b=vong(1.05,-.115/k**.35).getPoints(N),Q=[],I=[]; for(let i=0;i<=N;i++){ Q.push(a[i].x,a[i].y,a[i].z,b[i].x,b[i].y,b[i].z); if(i<N){ const q=i*2; I.push(q,q+1,q+2,q+1,q+3,q+2); } } const e=new THREE.BufferGeometry(); e.setAttribute('position',new THREE.Float32BufferAttribute(Q,3)); e.setIndex(I); e.computeVertexNormals(); const m=new THREE.Mesh(e,std('#34424e',{roughness:.6,side:THREE.DoubleSide})); m.castShadow=true; g.add(m); }
  const e=new THREE.PlaneGeometry(A*1.9,B*1.92,24,8),p=e.attributes.position; for(let i=0;i<p.count;i++)p.setZ(i,zc(p.getX(i))+.004); const kinh=new THREE.Mesh(e,new THREE.MeshBasicMaterial({map:anh(512,256,(x,w,h)=>{ x.beginPath(); x.roundRect(6,6,w-12,h-12,96); x.clip(); x.fillStyle='rgba(140,220,240,.12)'; x.fillRect(0,0,w,h); for(const [a,b,o] of[[64,40,.42],[122,14,.26]]){ x.fillStyle=`rgba(255,255,255,${o})`; x.beginPath(); x.moveTo(a+44,0); x.lineTo(a+44+b,0); x.lineTo(a-34+b,h*.62); x.lineTo(a-34,h*.62); x.fill(); } }),transparent:true,depthWrite:false})); kinh.renderOrder=4; g.add(kinh);
  // dây: nửa vòng SAU đầu, hai đầu khoá vô khoen bên hông gọng
  const mx=A*k,mz=z+zc(A)*k-.02*k, th=Math.asin(cl(mx/(R*1.02),0,.98)), pt=[]; for(let i=0;i<=40;i++){ const a=th+(TAU-2*th)*i/40,rr=R*1.02; let X_=Math.sin(a)*rr,Z_=Math.cos(a)*rr*.99; const m=Math.min(i,40-i)/5; if(m<1){ const s=i<20?1:-1; X_=mix(s*mx*1.05,X_,m); Z_=mix(mz,Z_,m); } pt.push(V(X_/k,0,(Z_-z)/k)); } const d=G_(),o=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pt,false,'centripetal'),90,.030,10); o.scale(1,ep,1); d.add(outlined(o,cs,.008)); g.add(d); for(const s of[-1,1]){ const q=outlined(new RoundedBoxGeometry(.055,.105,.085,3,.016),cs,.008); q.position.set(s*(A+.030),0,zc(A)-.028); q.rotation.y=s*.65; g.add(q); }
  g.position.set(0,y,z); g.scale.setScalar(k); dau.add(g); return g; };
'''+s[j:]
# xoay nuoc: hai lop pha, khong xoan mai thanh soi
a="float f=-(t*1.9+3.4)*2.3/(r+.55)*k;vec2 q=ro(p,f),q2=ro(p,f*1.06+.4);float a=fb_(q*1.5),b=fb_(q2*vec2(3.4)+7.),c1=n_(q*9.);"
assert s.count(a)==1
s=s.replace(a,"float om=2.3/(r+.55)*k,T=1.5,pa=fract(t/T),pb=fract(t/T+.5),wa=1.-abs(2.*pa-1.);float fa=-(1.6+pa*T*1.9)*om-t*.55,fc=-(1.6+pb*T*1.9)*om-t*.55;vec2 q=ro(p,fa),q2=ro(p,fa*1.03+.4),q3=ro(p,fc)+5.3,q4=ro(p,fc*1.03+.4)+9.1;float a=mix(fb_(q3*1.5),fb_(q*1.5),wa),b=mix(fb_(q4*3.4+7.),fb_(q2*3.4+7.),wa),c1=mix(n_(q3*9.),n_(q*9.),wa);a=.5+(a-.5)*(1.+.42*(1.-abs(2.*wa-1.)));b=.5+(b-.5)*(1.+.42*(1.-abs(2.*wa-1.)));")
open('src/cai-nut.js','w').write(s)
sua(S+'cn8-0.js',[("const g=Q.kinhLan(h.userData.head,{k:1,y:len?.285:.012,z:len?.36:.455}); if(len)g.rotation.x=-.62; return g; };","const g=Q.kinhLan(h.userData.head,{y:len?.30:.012,z:len?.405:.475}); if(len){ g.rotation.x=-.52; g.scale.setScalar(1.05); } return g; };"),
("if(kinh)v.userData.kinh=Q.kinhLan(v.userData.dau,{k:.40,y:.062,z:.180,mau:'#38b6e0',R:.186}); sc.add(v); return v; };","if(kinh){ v.userData.kinh=Q.kinhLan(v.userData.dau,{k:.52,y:.074,z:.232,mau:'#38b6e0',R:.186,cong:.62,ep:1}); v.userData.dau.children.forEach(q=>{ if(q.geometry?.type==='CapsuleGeometry')q.scale.setScalar(.001); }); } sc.add(v); return v; };"),
("if(q.isHemisphereLight)q.intensity=.95; if(q.isDirectionalLight)q.intensity=2.2;","if(q.isHemisphereLight)q.intensity=.55; if(q.isDirectionalLight)q.intensity=.75; if(q.isMesh&&q.geometry.type==='PlaneGeometry'&&q.geometry.parameters.width===30)q.material.color.set('#5f7f72');")])
sua(S+'cn8-1.js',[
("const n=duoiSau(sc,1,5.2),x=XICH(sc,52,.62),K=K1(c); vetNang(sc,-.12,-.5,1.15,1.5,5.4); const l=new THREE.SpotLight('#fff0c8',26,7,.34,.7,1.2); l.position.set(-.5,5.0,1.2); l.target.position.set(0,1.6,0); sc.add(l,l.target);","const n=duoiSau(sc,1,5.2),x=XICH(sc,52,.62),K=K1(c),N_=NUTX(sc,1.0),y0=dayY(sc,0,0); N_.position.set(0,y0+.20,0); Q.reu(N_)([[[[0,0],[.01,0]],0]]); vetNang(sc,-.10,-.5,1.5,1.3,5.4); const l=new THREE.SpotLight('#fff0c8',12,6.5,.22,.8,1.2); l.position.set(-.7,5.0,1.4); l.target.position.set(0,2.1,0); sc.add(l,l.target);"),
("xichDao(x,t);","xichDao(x,t,y0+.52);"),
("new THREE.SpotLight('#fff2cc',20,7,.30,.8,1.2)","new THREE.SpotLight('#fff2cc',7.5,7,.30,.8,1.2)"),
("[-.10,yN+1.55,.62],[-.12,yN,-.16],{f:36,r:-.10}","[-.06,yN+1.75,.74],[-.06,yN,-.10],{f:44,r:-.08}"),("[.06,yN+1.42,.70],[.04,yN,-.10],{f:36}","[.02,yN+1.70,.78],[.01,yN,-.06],{f:44}"),("[-.02,yN+1.30,.92],[-.04,yN,.10],{f:36,r:.05}","[-.02,yN+1.62,.86],[-.02,yN,.0],{f:44,r:.04}"),
(".44+.30*r()]; });",".56+.42*r()]; });"),
("h=teo(sc,.34,-.05,-.62),yh=dayY(sc,.34,-.05)","h=teo(sc,.14,-.05,-.62),yh=dayY(sc,.14,-.05)"),
("d=dayY(sc,1.02,.30),v=vk(sc,1.02,.30,.66,-1.0)","d=dayY(sc,.92,.42),v=vk(sc,.92,.42,.66,-1.0)"),
("[-.10,yh+2.02,1.72],[.16,yh+1.70,0],{f:38,r:.06}","[-.42,yh+1.58,2.05],[.03,yh+1.46,0],{f:36,r:.06}"),("[-.10,yh+1.95,1.85],[.16,yh+1.66,0],{f:38,r:.04}","[-.42,yh+1.56,2.15],[.03,yh+1.45,0],{f:36,r:.04}"),
("[-.62,yh+1.25,5.1],[.04,yh+1.05,.2],{f:36,r:-.05}","[-.50,yh+1.30,5.6],[.0,yh+1.02,.2],{f:39,r:-.05}"),("[-.70,yh+1.20,4.9],[.02,yh+1.02,.2],{f:36,r:-.07}","[-.56,yh+1.25,5.4],[.0,yh+1.0,.2],{f:39,r:-.07}"),
("v.position.x=1.02+.06*y","v.position.x=.92+.06*y"),
(",\n   ve(x,o){ if(o.t<.66)nhan(x,o.u,'KHO BÁU!',360,1010,(o.t-.06)/.25,{co:96,mau:'#d8392b'}); } },"," },"),
("sfx(x,o,'BỤP!',330,400,.36,{co:150,d:.8})","sfx(x,o,'BỤP!',420,190,.36,{co:140,d:.7})"),
("h=teo(sc,.62,-.20,-.62),yh=dayY(sc,.62,-.20)","h=teo(sc,.46,-.20,-.62),yh=dayY(sc,.46,-.20)"),("v=vk(sc,1.0,.75,.66,-1.2),N_","v=vk(sc,.80,.85,.66,-1.2),N_"),("h.position.set(.62+.10*e","h.position.set(.46+.10*e"),("v.position.set(1.0-.05*hut_,dayY.y5??(dayY.y5=dayY(sc,1.0,.75)),.75)","v.position.set(.80-.05*hut_,yv,.85)"),
("const nap=new THREE.Mesh(","const yv=dayY(sc,.80,.85),nap=new THREE.Mesh("),
("const a=2.2+t*1.75+.10*t*t,R_=3.35-.16*t","const a=4.9+t*1.38,R_=3.35-.16*t"),("A=.9-1.5*t*.42","A=.35-.24*t"),
])
f='scenes/cai-nut.loi.json'

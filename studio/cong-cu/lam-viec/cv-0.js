// ==== TẬP 33: CON CHÓ CHÔN LỜI HỨA ====
for(const k in Z)delete Z[k];
const LYT=(sc,s=1.2,o={})=>{ const l=BT.ly(o); l.scale.setScalar(s); sc.add(l); return l; };
const a0=(n,j=0)=>GIONG[n-1].loi[j]?.a??0, a1=(n,j=0)=>GIONG[n-1].loi[j]?.het??0, D33=n=>GIONG[n-1].dur;
const nho=(a,b,t)=>ez((t-a)/(b-a)), song01=(t,a,b)=>t>=a&&t<b;
const m5=(sc,ten,x=0,z=0,ry=0)=>{ const h=moi5(ten); h.scale.setScalar(KHO5[ten].s*.84); h.position.set(x,0,z); h.rotation.y=ry; sc.add(h); return K0(chan(sc,h,.38*KHO5[ten].s)); };
/** sân trước cổng nhà bà Tư. luc: sang | trua | chieu | dem */
const S32=(sc,luc='trua',{cg=1,o={},c5={}}={})=>{ const dem=luc==='dem'; if(dem)SANDEM(sc,{phan:0,bui:[],dat:'#6e5846',...o}); else XOM31(sc,{sang:VANG31,trua:TRUA31,chieu:CHIEU31}[luc],{phan:0,bui:[],...o}); const k5=C5.canh5(sc,{luc:{sang:'ngay',trua:'ngay',chieu:'chieu',dem:'dem'}[luc],lu:0,phoi:0,...c5}); if(cg){ const g=BT.cong(1.08,2.45); g.position.set(0,0,-2.3); sc.add(g); } return k5; };
const MATKHO=sc=>sc.traverse(q=>{ const m=q.material; if(m?.emissiveMap&&m.isMeshStandardMaterial&&m.emissiveMap===m.map&&Math.abs(m.roughness-.35)<.01)m.roughness=1; });
const phu=(x,o,mau,k=1,op='multiply')=>{ if(k<=0)return; x.save(); x.globalCompositeOperation=op; x.globalAlpha=k; x.fillStyle=mau; x.fillRect(0,0,o.W,o.H); x.restore(); };
/** con Vện đứng trên đất: trả v; gọi v.ud(t,{…}) */
const bongVen=(sc,g,k)=>{ const b=L.bongChan(.42*k); b.scale.y*=1.45; b.userData.tick=()=>{ b.position.x=g.position.x; b.position.z=g.position.z; b.rotation.z=g.rotation.y; b.visible=g.visible&&!g.userData.koBong&&g.position.y<1; }; sc.add(b); };
const ven=(sc,x=0,z=0,ry=0,k=.92,o={})=>{ const v=CV.ven(o); v.position.set(x,0,z); v.rotation.y=ry; v.scale.setScalar(k); sc.add(v); bongVen(sc,v,k); v.ud=v.userData.set; return v; };
/** khúc xương mòn của Tèo; khúc thường */
const XM=(sc,d=.30)=>{ const q=CV.xuong({dai:d,mon:1,day:1.1}); sc.add(q); return q; }, XT=(sc,d=.44,o={})=>{ const q=CV.xuong({dai:d,day:1.05,...o}); sc.add(q); return q; };
/** xương rớt: từ p0 rơi xuống đất (y đất yd), nảy ba cái theo các giây L */
const rot=(q,t,p0,T0,{yd=0,vx=.10,vz=.16,ry=.4,g=9,cao=[.30,.12,.05]}={})=>{ const u=t-T0,h=p0[1]-yd-.055*1,T1=Math.sqrt(2*h/g); q.visible=u>0; if(u<=0)return 0; let y,x=p0[0]+vx*Math.min(u,T1+.9),z=p0[2]+vz*Math.min(u,T1+.9),s=u,i=-1,rz; if(u<T1){ y=h-.5*g*u*u; rz=PI/2+(T1-u)*7; } else { s=u-T1; y=0; for(const c of cao){ const d=2*Math.sqrt(2*c/g); i++; if(s<d){ y=4*c*(s/d)*(1-s/d); break; } s-=d; if(i===cao.length-1){ s=9; i=9; } } rz=PI/2+(i<9?.5*Math.sin(s*20)*y/.3:0); } q.position.set(x,yd+.055+y,z); q.rotation.order='YXZ'; q.rotation.set(0,ry+(i<9?u*3:(T1+.9)*3*0+ry),rz); return u-T1; };
/** chữ CỐC nổ ở một điểm 3D */
const COC=(x,o,p,a,co=86,s='CỐC!',dy=-60)=>{ if(o.t<a||o.t>a+.75)return; const q=chieu2(o,p); if(!q)return; const w=co*.36*s.length+30; sfx(x,o,s,Math.max(w,Math.min(720-w,q[0])),Math.max(130,Math.min(1010,q[1]+dy)),a,{co,mau:'#fff3c8',d:.72}); };
/** bụi nhỏ nơi chạm đất */
const bui33=(sc,n=12)=>C.bui(sc,n), BUI=(b,t,T,x,z,r=.22,s=.07)=>{ const u=t-T; b.userData?.set?.(t,T,x,z); };
/** nhà lá to đẹp hơn cho toàn cảnh */
const NHA33=(sc,x,z,ry=0,s=1.3,mai='#c49a52')=>N2.nhaMo(sc,x,z,ry,s,{sang:0,mai}).g;
const TRANG=(sc,x,y,z,R)=>trangTo(sc,x,y,z,R);
/** cửa sổ sổ tung nhìn ra đêm: vách, khung, hai cánh mở */
const CUASO=(sc,z=-.95,{cx=.10,cy=1.92,cw=2.05,ch=1.62,mau='#a8703a'}={})=>{ const g=VACH(sc,z,{w:9,h:4.4,cx,cy,cw,ch,mau}); for(const s of[-1,1]){ const c=new THREE.Group(); c.position.set(cx+s*(cw/2+.02),cy,z+.07); for(let i=0;i<3;i++)N2.van(.27,ch-.06,.045,['#8a5630','#96603a','#7d4c2a'][i],s*(.16+i*.28),0,0,c); for(const y of[-.5,.5])N2.van(.84,.09,.03,'#6a3f22',s*.44,y,.035,c); c.rotation.y=s*.16; sc.add(c); } const b=outlined(C.hop(cw+.34,.10,.36,.025),std('#8a5630'),.012); b.position.set(cx,cy-ch/2-.05,z+.10); sc.add(b); return g; };
/** giường Tèo đặt ngang dưới cửa sổ, Tèo nằm đầu bên trái */
const GIUONG33=(sc,{x=.42,z=.08,y=0}={})=>{ const g=new THREE.Group(); g.position.set(x,y,z); g.rotation.y=PI/2; sc.add(g); const gi=X.giuong({mau:'#3f8fb8'}); g.add(gi); const h=K0(put(sc,TEO,0,0,0,.86)); g.add(h); X.nam(h,0,.46,.67); h.userData.koBong=1; const fl=new THREE.Mesh(new THREE.PlaneGeometry(14,8),std('#8a5f3c',{roughness:.9})); fl.rotation.x=-PI/2; fl.receiveShadow=true; sc.add(fl); return {g,gi,h,men:gi.userData.men,tho(t){ gi.userData.men?.scale.set(1,1+.035*Math.sin(t*2.6),1); }}; };

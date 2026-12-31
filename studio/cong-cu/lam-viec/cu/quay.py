import re,json
def ed(f,ps):
    s=open(f).read()
    for a,b in ps:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w').write(s)
# ---- máy dựng: làm mờ theo chiều sâu + bộ lọc màu hồi tưởng
ed('src/main.js',[
 ("import { film } from 'film';","""import { ShaderPass } from 'three/examples/jsm/postprocessing/ShaderPass.js';
import { film } from 'film';
// Xoá phông: gom 22 điểm quanh mỗi pixel, điểm nào mờ đủ rộng mới lan tới. cam.userData.net = khoảng cách nét, .mo = độ mở ống kính
class Mo extends ShaderPass{ constructor(cam){ super({ uniforms:{tDiffuse:{value:null},dz:{value:null},net:{value:5},mo:{value:1},n:{value:.12},f:{value:200},px:{value:new THREE.Vector2(1/W,1/H)},R:{value:W/720*13}},
  vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`uniform sampler2D tDiffuse,dz;uniform float net,mo,n,f,R;uniform vec2 px;varying vec2 v;
  float Z(vec2 u){float d=texture2D(dz,u).r;return n*f/(f-d*(f-n));} float C(float z){float c=abs(1./net-1./z)*net;return clamp((c-.10)*1.25,0.,1.)*mo*(z<net?1.25:1.);}
  void main(){float z=Z(v),c0=C(z);vec3 s=texture2D(tDiffuse,v).rgb;float w=1.;for(int i=0;i<22;i++){float r=sqrt((float(i)+.5)/22.),a=float(i)*2.39996;vec2 u=v+vec2(cos(a),sin(a))*r*R*px;float zi=Z(u),ci=C(zi);if(zi>z*1.02)ci=min(ci,c0);float k=smoothstep(r-.12,r+.04,ci);s+=min(texture2D(tDiffuse,u).rgb,vec3(3.))*k;w+=k;}gl_FragColor=vec4(s/w,1.);}` }); this.cam=cam; }
  render(r,w,b,...a){ const u=this.uniforms,q=this.cam.userData; u.dz.value=b.depthTexture; u.net.value=q.net||6; u.mo.value=q.mo??1; super.render(r,w,b,...a); } }"""),
 ("{samples:4,type:THREE.HalfFloatType});","{samples:4,type:THREE.HalfFloatType}); if(sh.net) rt.depthTexture=new THREE.DepthTexture(W,H);"),
 ("S.c.addPass(new RenderPass(scene,cam));","S.c.addPass(new RenderPass(scene,cam)); if(sh.net) S.c.addPass(new Mo(cam));"),
 ("ctx.drawImage(R.domElement,0,0);","ctx.filter=sh.loc||'none'; ctx.drawImage(R.domElement,0,0); ctx.filter='none';"),
])
s=open('src/nhan-vat.js').read()
assert s.count("ng.rotation.x=low?.02:-.185; head.add(ng);")==1 and s.count("root.userData={ hold,")==1
s=s.replace("ng.rotation.x=low?.02:-.185; head.add(ng);","ng.rotation.x=low?.02:-.185; head.add(ng); head.userData.non=ng;").replace("root.userData={ hold,","root.userData={ non:head.userData.non, hold,"); open('src/nhan-vat.js','w').write(s)

f='scenes/con-do.js'; s=open(f).read()
i=s.index('export const film='); head,body=s[:i],s[i:]
# ---- phòng ngủ tách thành hàm dùng chung cho 2 cảnh
a=body.index("sc.background=new THREE.Color('#120a0c')"); b=body.index("   const h=put(sc,MAN,-.74,0,.30,.84,.95)")
phong=body[a:b]
assert "'#123a70'" in phong and phong.count("sc.add(tr,mo);")==1
phong=phong.replace("'#123a70'","o.troi||'#123a70'").replace("sc.add(tr,mo);","sc.add(tr); if(!o.troi)sc.add(mo);")
body=body[:a]+"const {m,phap}=phong(sc);\n"+body[b:]
u0=body.index("const th=Math.sin(t*3.4);"); u1=body.index("P(m,t,{mood:'squint',mouth:'wavy',sweat:true,frozen:true")
tho=body[u0:u1]; body=body[:u0]+"phap(t); "+body[u1:]
head+="""
// ==== MÁY QUAY ====
const em=k=>{ k=Math.min(1,Math.max(0,k)); return .4*k+.6*ease(k); }, rung=(t,s)=>Math.sin(t*1.7+s)*.6+Math.sin(t*2.9+s*2.3)*.3+Math.sin(t*4.7+s*1.1)*.1;
/** di máy từ A=[vị trí,điểm nhìn] tới B. o: e (nhịp), tay (rung tay), nghieng [đầu,cuối], fov [đầu,cuối], net (điểm lấy nét), mo (độ xoá phông) */
const may=(c,k,t,A,B,o={})=>{ const e=(o.e||em)(k),h=o.tay??.014,p=mix(A[0],B[0],e),l=mix(A[1],B[1],o.el?o.el(k):e); if(o.fov){ c.fov=o.fov[0]+(o.fov[1]-o.fov[0])*e; c.updateProjectionMatrix(); }
  c.position.set(p[0]+rung(t,1)*h,p[1]+rung(t,5)*h*.8,p[2]); c.lookAt(l[0]+rung(t,3)*h*.7,l[1]+rung(t,8)*h*.7,l[2]); const g=o.nghieng||[0,0]; c.rotateZ(g[0]+(g[1]-g[0])*e+rung(t,9)*h*.22);
  const n=o.net||l; c.userData.net=Math.max(.3,V(...n).sub(c.position).dot(c.getWorldDirection(V()))); c.userData.mo=o.mo??1; };
/** vòng cung quanh tâm: G=[bán kính, góc, cao] */
const vong=(c,k,t,tam,G0,G1,l0,l1,o={})=>{ const e=(o.e||em)(k),G=mix(G0,G1,e),p=[tam[0]+Math.sin(G[1])*G[0],G[2],tam[2]+Math.cos(G[1])*G[0]],l=mix(l0,l1,e); may(c,k,t,[p,l],[p,l],{...o,net:o.net||l}); };
const nonRoi=(s=.5,o={})=>{ const n=nhanVat({hat:'non',...o}).userData.non; n.removeFromParent(); n.position.set(0,0,0); n.rotation.set(0,0,0); n.scale.setScalar(s); return n; };
const doNon=()=>{ const b=boat(),n=nonRoi(.46); n.position.set(.2,1.60,1.42); n.rotation.set(.16,.4,.06); b.add(n); b.userData.non=n; return b; }; // đò có chiếc nón nhỏ úp trên cọc đèn
// con gái ông Sáu năm xưa, được cõng trên lưng, nón tuột sau gáy
const BE={shirt:'#e2a93c',pants:'#3a3350',hair:'pigtail',blush:true};
const cong=(h)=>{ const b=nhanVat(BE); b.scale.setScalar(.58); b.position.set(.27,.70,-.36); b.rotation.z=-.24; h.add(b); const n=nonRoi(1); n.position.set(0,1.62,-.44); n.rotation.set(-1.32,0,0); b.add(n);
  return (t,s={})=>{ h.updateMatrixWorld(true); b.userData.pose(t,{mood:'squint',mouth:'wavy',sweat:true,blinkAt:9,tilt:.16,frozen:true,hands:[h.localToWorld(V(-.12,1.20,.30)),h.localToWorld(V(.26,1.22,.28))],...s}); }; };
// buồng nhà Mận: giường, chăn, bàn đèn, cửa sổ. troi = màu trời ngoài cửa (bỏ trăng)
const phong=(sc,o={})=>{ """+phong+"   const phap=t=>{ "+tho+"}; return {m,h:null,gx,phap,B}; };\n"
# ---- thay lời gọi cam(...) cuối cùng trong từng cảnh
S=[m.start() for m in re.finditer(r'^ \{ dur:',body,re.M)]+[len(body)]
blk=[body[S[i]:S[i+1]] for i in range(30)]; pre=body[:S[0]]
def cam(n,new,opt=''):
    x=blk[n-1]; i=x.rindex('cam(c,'); d=0; j=i+3
    while True:
        d+=(x[j]=='(')-(x[j]==')'); j+=1
        if d==0: break
    x=x[:i]+new+x[j:]
    if opt: x=x.replace(', cap:',', '+opt+', cap:',1) if x.index(', cap:')<x.index('build(') else x
    blk[n-1]=x
def rep(n,a,b):
    assert blk[n-1].count(a)==1,(n,blk[n-1].count(a),a); blk[n-1]=blk[n-1].replace(a,b)
NET='net:1'
rep(1,"sc.add(b);","sc.add(b,reeds(46,[-1.5,-.55,3.9,4.7],()=>-.2,3),reeds(30,[.75,1.4,4.0,4.8],()=>-.3,8));")
cam(1,"may(c,k,t,[[-.45,.24,6.9],[0,.80,-2]],[[.05,1.0,6.1],[.05,1.15,-1.4]],{net:[0,.8,-2]})",NET)
cam(2,"b.updateMatrixWorld(true); const L=d.localToWorld(V(0,.22,0)); const q2=ease((t-1.15)/1.3); may(c,q2,t,[[L.x-.75,L.y-.10,L.z+2.6],[L.x,L.y+.02,L.z]],[[L.x-1.5,L.y-.75,L.z+6.2],[L.x-.15,L.y-.45,L.z]],{e:q=>q,net:[L.x,L.y,L.z],nghieng:[.05,-.02]})",NET)
cam(3,"vong(c,k,t,[0,0,0],[8.9,-.34,.85],[7.9,.12,1.25],[0,1.42,0],[0,1.40,0],{tay:.02})",NET)
cam(4,"may(c,k,t,[[1.15,.42,z+4.3],[.05,1.05,z]],[[-.35,1.35,z+4.7],[0,1.28,z]],{tay:.045,nghieng:[-.09,.04]})",NET)
cam(5,"const q=ease(t/1.15); may(c,k,t,[[-.55,2.75,5.2],[0,0,0]],[[-.05,2.35,6.5],[0,0,0]],{}); const l=mix([-1.0,2.45,-2.2],[.02,1.08,-.35],q); c.lookAt(l[0]+rung(t,3)*.01,l[1],l[2]); c.rotateZ(rung(t,9)*.003); c.userData.net=8+(6.9-8)*q; c.userData.mo=.8",NET)
cam(6,"may(c,k,t,[[.62,1.9,7.0],[.05,1.55,3.2]],[[1.3,4.5,12.6],[0,1.0,-1.5]],{net:[0,1.4,3.4]})",NET)
cam(7,"may(c,k,t,[[-.25,.34,6.4],[0,1.25,-4]],[[.1,.5,5.2],[0,1.3,-4]],{tay:.01,mo:.7})",NET)
cam(8,"const g=-.75+k*.55,r=.25+k*1.5; may(c,k,t,[[Math.sin(g)*r,6.4-k*1.3,Math.cos(g)*r],[0,.3,.1]],[[Math.sin(g)*r,6.4-k*1.3,Math.cos(g)*r],[0,.3,.1]],{mo:.6})",NET)
cam(9,"const z=e*.55,q2=ease((t-.98)/.30); may(c,k,t,[[.0,1.66,3.7],[0,1.66,z]],[[-.12,1.60,3.35],[0,1.60,z]],{}); const l=mix([0,1.62,z],[0,.30,z+.05],q2),p=mix([c.position.x,c.position.y,c.position.z],[.55,.55,3.3],q2); c.position.set(...p); c.lookAt(...l); c.rotateZ(-.05*q2); c.userData.net=3.3",NET)
cam(10,"vong(c,k,t,[0,0,0],[5.4,-.62,.75],[10.2,.28,3.7],[0,1.15,0],[0,.75,0],{fov:[40,34]})",NET)
cam(11,"b.updateMatrixWorld(true); const p=h.userData.head.getWorldPosition(V()),d=[7.0,4.5,2.55][i]-q*.35,va=go*.03; may(c,0,t,[[p.x+[.5,-.35,.12][i]*d/4,p.y+[-.45,.25,.02][i]+va,p.z+d],[p.x,p.y+[-.55,-.22,.02][i]+va,p.z]],[[0,0,0],[0,0,0]],{nghieng:[[0,.05,-.07][i],0],tay:.01,net:[p.x,p.y,p.z+.3]})",NET)
cam(12,"may(c,k,t,[[.75,.42,5.6],[0,1.25,.2]],[[.35,.62,4.7],[0,1.38,.2]],{nghieng:[-.05,-.14],tay:.03})",NET)
cam(13,"may(c,k,t,[[1.35,3.8,4.4],[-.25,.80,.10]],[[1.45,1.95,3.35],[-.22,.62,.28]],{e:ease,nghieng:[0,.06],net:[-.1,.7,.4]})",NET)
rep(14,"b.position.z=-2.6+ease(t/.35)*.3+k*2.9;","b.position.z=-7+k*k*3.4+k*5.0;")
rep(14,"const s=(1-k)*.045;","const s=.015+.05*k;")
cam(14,"may(c,k,t,[[-2.35,.50,4.9],[0,1.0,b.position.z+.8]],[[-2.15,.72,4.6],[0,1.05,b.position.z+.55]],{e:q=>q,nghieng:[.03,-.09],tay:.02,net:[0,1,b.position.z+.8]}); c.position.x+=Math.sin(t*50)*s; c.position.y+=Math.cos(t*43)*s",NET)
rep(15,"return (t,k)=>{","const b=boat(false); b.position.z=3.3; sc.add(b); return (t,k)=>{ b.userData.float(t,1.6);")
cam(15,"const l=b.rotation.z; may(c,k,t,[[.05,1.42,5.1],[0,1.55,-5]],[[-.02,1.36,3.6],[0,1.85,-5]],{fov:[34,22],tay:.02,nghieng:[l,l*.6],net:[0,1.6,-5],mo:.9})",NET)
cam(16,"may(c,k,t,[[.35,.55,1.6],[.08,1.55,-5]],[[.15,.75,-.9],[.12,1.72,-5]],{fov:[30,46],nghieng:[.04,.15],tay:.03})",NET)
cam(17,"const d=4.1-q*2.45; c.fov=2*Math.atan(.90/d)*180/Math.PI; c.updateProjectionMatrix(); may(c,0,t,[[0,1.52,d],[0,1.48,0]],[[0,0,0],[0,0,0]],{nghieng:[.05*q,0],tay:.02,net:[0,1.5,.35]})",NET)
rep(18,"const e=ease(k*1.2-.15);","const e=ease(k*1.18-.10);")
cam(18,"may(c,e,t,[[.42,.62,3.6],[0,.06,.4]],[[.30,1.30,-1.35],[-.06,1.46,-4.6]],{e:q=>q,fov:[46,36],nghieng:[-.07,0],net:e<.6?[0,.1,1.6-e*4]:[-.2,1.4,-4.6]})",NET)
cam(19,"may(c,k,t,[[2.7,.50,5.3],[.05,1.20,0]],[[-.3,.72,5.9],[.02,1.40,0]],{nghieng:[.07,-.04],tay:.025})",NET)
cam(20,"may(c,k,t,[[-.75,.80,4.3],[.30,.95,0]],[[0,1.55,8.0],[0,1.98,0]],{e:q=>ease(q*1.35),net:[0,1.6,.3]})",NET)
cam(21,"may(c,k,t,[[1.55,.20,3.3],[1.0,.16,.9]],[[.05,.42,3.0],[-.05,.22,.86]],{fov:[34,28],tay:.008,nghieng:[.04,-.02],mo:1.1})",NET)
cam(22,"vong(c,k,t,[.2,1.3,1.53],[3.5,-.85,1.62],[2.5,.42,1.22],[.2,1.16,1.53],[.2,1.24,1.53],{fov:[32,26],mo:1.2})",NET)
cam(23,"may(c,k,t,[[.30,1.42,4.3],[.02,1.34,.35]],[[0,1.75,8.3],[0,1.40,-.2]],{e:q=>ease(q*1.15),net:[0,1.4,.3]})",NET)
LOC="loc:'sepia(.42) saturate(.72) contrast(1.04)'"
rep(24,"const h=cam_den(put(sc,SAU_TRE,0,y(0,0)-.01,0));","const h=cam_den(put(sc,SAU_TRE,-.12,y(0,0)-.01,0)),be=cong(h);")
rep(24,"tear:true});","tilt:.05}); be(t);"); rep(24,"tilt:.07,","")
cam(24,"may(c,k,t,[[-1.9,.95,5.7],[.08,1.42,0]],[[-.55,1.45,4.9],[.10,1.62,0]],{tay:.012})",NET+", "+LOC)
rep(25,"pl(sc,'#ffb878',3.4,7,1.3,2.4,5.6);","const be=cong(h); pl(sc,'#ffb878',3.4,7,1.3,2.4,5.6);")
rep(25,"return (t,k)=>{","return (t,k)=>{ setTimeout;"); rep(25,"setTimeout;","")
cam(25,"be(t); may(c,k,t,[[-.55,1.9,7.2],[.05,1.55,3.0]],[[-1.2,4.7,12.8],[0,1.0,-1.5]],{net:[0,1.4,3.2]})",NET+", "+LOC)
cam(26,"may(c,e,t,[[.95,1.0,-2.3],[.02,1.0,-5]],[[2.1,4.6,8.0],[0,.6,-2.5]],{e:q=>q,net:[0,.9,-4.6]})",NET)
cam(27,"const q=ease(t/.95); may(c,k,t,[[.7,.95,6.6],[0,0,0]],[[-.25,1.35,6.9],[0,0,0]],{}); const l=mix([-.4,4.3,0],[0,1.42,0],q); c.lookAt(l[0],l[1],l[2]); c.rotateZ(rung(t,9)*.004); c.userData.net=6.7; c.userData.mo=.8",NET)
cam(28,"may(c,e,t,[[.62,.75,-.9],[.05,1.30,-5.4]],[[2.5,7.0,5.0],[0,.4,-6.4]],{e:q=>q,net:[0,1.2,-5.2],nghieng:[.05,0]})",NET)
rep(29,"const b=boat();","const b=doNon();"); 
cam(29,"vong(c,k,t,[0,0,0],[7.0,-.62,.42],[9.2,.34,2.5],[0,1.05,0],[0,1.0,0],{mo:.6})",NET)
cam(30,"may(c,e,t,[[.45,1.05,-1.1],[-.08,1.42,-5]],[[1.9,6.4,11.6],[0,.6,-3.4]],{e:q=>q,net:[-.2,1.4,-5]})",NET)
head=head.replace("b=boat(); b.rotation.y=Math.PI; sc.add(b); const r=rope(.03,6)","b=(o.non?doNon:boat)(); b.rotation.y=Math.PI; sc.add(b); const r=rope(.03,6)"); assert 'o.non?doNon' in head
rep(30,"pullers(sc,D,1,{face","pullers(sc,D,1,{non:true,face")
# ---- cảnh mới
MOI={}
MOI[6]=""" { dur:2.3, fov:34, net:1, cap:['Muốn qua sông,','chỉ còn con đò ấy.'], build(sc,c){ river(sc,N,{moon:false,mist:6,mz:[12,16]}); const y=bankY(2.2,1); sc.add(mud(y),co(260,[-3,3,2.8,6],y),reeds(120,[-6,-1.5,1.8,4],y),reeds(120,[1.6,6,1.8,4],y,3)); for(const [x,z,q] of[[-2.6,8.5,2],[3.2,10,3]]){ const H=hut(q); H.position.set(x,y(x,z)-.1,z); H.rotation.y=Math.PI-x*.08; sc.add(H); }
   const h=cam_den(put(sc,MAN,0,y(0,3.4)-.01,3.4,.85,Math.PI)); pl(sc,'#ffb878',2.0,7,.8,1.7,1.4); return (t,k)=>{ P(h,t,{pose:'lamp',mood:'worry',mouth:t>1.2?'sad':'wavy',look:[t<.9?-.7:.5,.15],tear:true,tilt:.04}); may(c,k,t,[[1.5,.34,-2.2],[0,1.22,3.4]],[[.35,1.0,-.9],[0,1.36,3.4]],{tay:.02,nghieng:[.05,0]}); }; } },
"""
MOI[27]=""" { dur:2.6, fov:32, net:1, """+LOC+""", cap:['Ông cõng con,','gọi đến khản giọng.'], build(sc,c){ river(sc,{...N,hemiI:2.9},{moon:false,mist:6,mz:[12,16]}); const y=bankY(2.2,1); sc.add(mud(y),co(260,[-3,3,2.8,6],y),reeds(120,[-6,-1.5,1.8,4],y),reeds(120,[1.6,6,1.8,4],y,3)); for(const [x,q] of[[-3,6.5],[2.8,7.5]]){ const p=palm(q|0,4); p.position.set(x,.2,q); sc.add(p); }
   const h=cam_den(put(sc,SAU_TRE,.05,y(0,3.3)-.01,3.3,.95,Math.PI)),be=cong(h); pl(sc,'#ffb878',2.2,8,-.9,1.8,1.0); return (t,k)=>{ const goi=t>.85; P(h,t,{pose:'goi',from:'lamp',k:(t-.6)/.35,mood:goi?'squint':'sad',mouth:goi?'open':'sad',level:goi?.55+.42*Math.abs(Math.sin((t-.85)*4.2)):0,sweat:true,lean:goi?.06:0,look:[.1,.2]}); be(t); may(c,k,t,[[1.7,.40,-2.6],[-.05,1.40,3.3]],[[.55,.80,-1.0],[-.08,1.58,3.3]],{tay:.03,nghieng:[.07,-.03]}); }; } },
"""
MOI[28]=""" { dur:3.3, fov:30, net:1, bloom:.2, loc:'sepia(.25) saturate(.62)', cap:['Sáng ra,','chỉ còn lại chiếc nón nhỏ.'], build(sc,c){ const y=river(sc,{...D,hemiI:1.6,keyI:1.7},{bank:[2.0,-1],palms:false}); const n=nonRoi(.52,{quai:'#c98aa0'}),X=.12,Z=1.0; n.position.set(X,y(X,Z)+.045,Z); n.rotation.set(.16,.5,-.10); sc.add(n); const h=put(sc,SAU_TRE,-.42,y(-.42,-2.6)-.01,-2.6,1,.10);
   return (t,k)=>{ P(h,t,{pose:'idle',mood:'sad',mouth:'sad',look:[.2,-1],lean:.10,tilt:.05,blinkAt:1.6}); may(c,k,t,[[.75,.62,4.6],[.02,.52,1.0]],[[.15,.42,3.5],[.02,.56,1.0]],{tay:.008,net:[X,.3,Z],mo:1.25}); }; } },
"""
HAI="""const y=river(sc,N,{bank:[4,-1],moon:false,mz:[-24,-14]}); const a=cam_den(put(sc,MAN,-.30,y(-.3,-.6)-.01,-.6,.85,.12)),b=put(sc,SAU,.42,y(.42,1.2)-.01,1.2,1,Math.PI+.14);"""
MOI[30]=""" { dur:2.4, fov:32, net:1, cap:['Mận hỏi:','sao ông không nói','cho ai biết?'], build(sc,c){ """+HAI+""" pl(sc,'#ffb878',2.2,7,-.9,1.7,2.4); return (t,k)=>{ P(a,t,{pose:'lamp',mood:'worry',talk:t>.75,mouth:'flat',look:[.35,.75],tilt:.06}); P(b,t,{look:[-.4,-.7],seed:2}); may(c,k,t,[[.05,2.15,5.6],[-.24,1.20,-.6]],[[-.12,1.90,4.7],[-.26,1.26,-.6]],{tay:.016,mo:1.15}); }; } },
"""
MOI[31]=""" { dur:2.7, fov:32, net:1, cap:['Ông cười:','nói ra,','người ta lại mang ơn.'], build(sc,c){ """+HAI+""" pl(sc,'#ffb878',3.0,8,-.5,1.5,-1.4); return (t,k)=>{ P(a,t,{pose:'lamp',look:[.3,.7]}); P(b,t,{mood:t<.75?'joy':'happy',talk:t>.72,mouth:'smile',look:[-.35,-.75],tilt:-.05,seed:2}); may(c,k,t,[[.62,.88,-4.9],[.36,1.58,1.2]],[[.50,1.02,-4.0],[.38,1.62,1.2]],{tay:.014}); }; } },
"""
MOI[32]=""" { dur:2.5, fov:38, net:1, cap:['Ông dắt em','đến nhà thầy thuốc.'], build(sc,c){ const y=river(sc,N,{bank:[8,-1],moonX:9,moonY:26,mz:[-24,-14]}); const H=hut(2); H.position.set(.3,y(.3,-6)-.05,-6.4); sc.add(H); const g=new THREE.Mesh(new THREE.PlaneGeometry(1.0,1.9),new THREE.MeshBasicMaterial({color:new THREE.Color('#ffb45e').multiplyScalar(1.15)})); g.position.set(.15,y(.3,-6)+.9,-7.4); sc.add(g); pl(sc,'#ffab55',9,9,.2,1.6,-4.2); const th=put(sc,THAY,.12,y(.12,-4.7)-.01,-4.7,.95);
   const a=cam_den(put(sc,MAN,-.30,0,0,.8,Math.PI)),b=put(sc,SAU,.40,0,0,1,Math.PI),v=.95; pl(sc,'#ffb878',2.4,8,1.4,2.2,5.4); return (t,k)=>{ const z=1.9-t*v; a.position.set(-.30,y(-.3,z)-.01,z); b.position.set(.40,y(.4,z)-.01,z+.06); const n=V(.055,(a.position.y+b.position.y)/2+.60+.02*Math.sin(t*13),z+.02); P(a,t,{pose:'lamp',walk:v/(.8*U),look:[.25,.25],hands:[n,null]}); P(b,t,{walk:v/U,look:[-.2,-.1],seed:1,hands:[null,n]}); P(th,t,{pose:'wave',from:'idle',k:(t-.5)/.35,mood:'happy',mouth:'smile'}); may(c,k,t,[[1.75,.50,z+4.2],[.05,1.0,z-.4]],[[-.45,2.2,z+5.6],[.08,1.05,z-1.6]],{tay:.02,nghieng:[-.05,0],net:[0,1,z]}); }; } },
"""
MOI[33]=""" { dur:2.6, fov:34, net:1, cap:['Thuốc về tới nhà','trước khi gà gáy.'], build(sc,c){ const {m,phap}=phong(sc,{troi:'#5a6aa8'}); const h=put(sc,MAN,-.70,0,.42,.84,.62); pl(sc,'#ffb870',5,9,1.1,2.5,1.8); const bat=new THREE.Mesh(new THREE.LatheGeometry([[.03,0],[.05,0],[.10,.05],[.125,.11],[.112,.11],[.09,.055],[0,.03]].map(p=>new THREE.Vector2(...p)),32),new THREE.MeshStandardMaterial({color:'#dfe6ea',roughness:.35,side:THREE.DoubleSide})),th=new THREE.Mesh(new THREE.CircleGeometry(.112,32),new THREE.MeshStandardMaterial({color:'#5a3216',roughness:.2})); th.rotation.x=-Math.PI/2; th.position.y=.088; bat.add(th); sc.add(bat); const hoi=[...Array(7)].map((_,i)=>{ const q=new THREE.Sprite(new THREE.SpriteMaterial({map:glow(),color:'#dfe8f5',transparent:true,depthWrite:false})); sc.add(q); return q; });
   return (t,k)=>{ phap(t*.7); h.updateMatrixWorld(true); const p=h.localToWorld(V(0,1.06,.62)); bat.position.copy(p); const vai=x=>h.localToWorld(V(x,1.10,.60)); P(m,t,{mood:t>1.2?'happy':'calm',mouth:t>1.2?'smile':'flat',frozen:true,look:[-.5,.1],tilt:-.08,blinkAt:.8}); P(h,t,{hands:[vai(-.17),vai(.17)],mood:'happy',mouth:'smile',look:[.45,-.5]}); hoi.forEach((q,i)=>{ const u=(t*.5+i/7)%1; q.position.set(p.x+Math.sin(u*6+i)*.05,p.y+.12+u*.5,p.z); q.scale.setScalar(.10+u*.22); q.material.opacity=.32*Math.sin(Math.PI*u); });
     may(c,k,t,[[.25,1.55,3.1],[p.x+.06,p.y+.12,p.z]],[[.05,2.3,6.5],[0,1.10,-.3]],{e:q=>ease(q*1.25-.12),net:k<.35?[p.x,p.y,p.z]:[-.2,1.1,0]}); }; } },
"""
MOI[35]=""" { dur:2.2, fov:34, net:1, bloom:.25, cap:['Mận kể lại','cho cả làng nghe.'], build(sc,c){ const y=river(sc,D,{bank:[6,-1]}); const a=[[-.95,-1.1,FOLK[0],.40,.95],[0,-1.5,FOLK[6],0,.92],[.95,-1.1,FOLK[1],-.40,.95],[-.50,-2.4,FOLK[2],.15,1.12],[.50,-2.4,FOLK[5],-.15,1.12]].map(([x,z,o,r,s])=>put(sc,o,x,y(x,z)-.01,z,s,r)); const h=put(sc,MAN,-.05,y(0,1.5)-.01,1.5,.78,Math.PI); pl(sc,'#ffe2c4',10,12,1.5,3,5);
   return (t,k)=>{ a.forEach((q,i)=>P(q,t,{seed:i+1,mood:i%2?'worry':'calm',mouth:i===1&&t>1?'open':'flat',level:.25,look:[(-.05-q.position.x)*.5,-.5],pose:i===2?'think':'idle'})); P(h,t,{pose:'wave',mood:'happy',look:[Math.sin(t*2.4)*.6,.4]}); vong(c,k,t,[0,0,-.6],[7.4,.52,2.5],[7.0,.10,1.9],[0,1.22,-.7],[0,1.28,-.7],{net:[0,1.4,-1.1],mo:.8}); }; } },
"""
MOI[36]=""" { dur:3.0, fov:24, net:1, bloom:.25, cap:['Không ai','nói một lời.'], build(sc,c){ const y=river(sc,D,{bank:[6,-1]}); const L=[[FOLK[1],.95,{mood:'sad',mouth:'sad',look:[0,-.9]}],[FOLK[6],.88,{mood:'sad',mouth:'wavy',tear:true,look:[.2,-.5]}],[FOLK[0],.95,{mood:'worry',mouth:'flat',look:[.7,-.2]}],[FOLK[3],.93,{pose:'ngam',mood:'sad',mouth:'sad',tear:true,look:[0,-.7]}],[FOLK[5],.97,{mood:'sad',mouth:'flat',look:[-.3,-.9]}]].map(([o,s,p],i)=>{ const x=(i-2)*1.12; return [put(sc,o,x,y(x,0)-.01,(i%2)*-.25,s),p]; }); pl(sc,'#ffe2c4',9,12,-1,2.8,5); pl(sc,'#ffe2c4',7,12,2,2.6,5);
   return (t,k)=>{ L.forEach(([h,p],i)=>P(h,t,{seed:i+3,...p})); may(c,k,t,[[-1.75,1.50,5.4],[-1.55,1.50,0]],[[1.35,1.56,5.0],[1.50,1.52,0]],{tay:.010,net:[0,1.5,.1]}); }; } },
"""
MOI[38]=""" { dur:2.7, fov:30, net:1, cap:['Trên cột đèn,','ai đã treo','một chiếc nón nhỏ.'], build(sc,c){ const y=river(sc,N,{bank:[-6,-1],moon:false}); const b=doNon(); b.rotation.y=-.35; sc.add(b); for(let i=0;i<9;i++){ const x=-3.6+i*.9,z=-7.5-(i%3)*1.4,l=lamp(false,i); l.position.set(x,y(x,z)+.02,z); sc.add(l); } pl(sc,'#ffc58a',3.2,7,-1.2,2.4,4.2);
   return (t,k)=>{ b.userData.float(t); b.updateMatrixWorld(true); const L=b.localToWorld(V(.2,1.42,1.47)); vong(c,k,t,[L.x,L.y,L.z],[3.9,-.55,1.15],[2.75,.30,1.95],[L.x,L.y-.05,L.z],[L.x,L.y+.02,L.z],{mo:1.2,tay:.01}); }; } },
"""
M=lambda n: n if n<=5 else n+1 if n<=25 else {26:29,27:34,28:37,29:39,30:40}[n]
# chú thích phần (// ----) nằm cuối khối trước, giữ nguyên
allb={M(i+1):blk[i] for i in range(30)}; allb.update(MOI); assert sorted(allb)==list(range(1,41))
tail=''
last=blk[29]; 
out=pre+''.join(allb[n] for n in range(1,41))
open(f,'w').write(head+'\n'+out)
C=json.load(open('scenes/con-do.cat.json')); G={M(i+1):C[i] for i in range(30)}
G.update({4:["F",[.11,1.35,2.21],2.73],5:["F",[3.28,4.42,5.0],5.55],6:["F",[6.05,6.9],7.67],7:["F",[8.14,9.19],9.77],25:["G",[.13,1.10,1.60],2.28],26:["G",[2.69,3.39],4.05],27:["G",[4.39,5.22],5.97],28:["G",[6.31,6.97],7.96],29:["G",[8.52,9.60,10.50],11.42],
 30:["H",[.12,.94,1.50],2.02],31:["H",[2.30,3.06,3.73],4.60],32:["H",[4.92,5.45],6.09],33:["H",[6.37,7.04],7.77],34:["H",[8.13,8.91],9.89],35:["H",[10.14,10.65],11.33],36:["H",[11.62,12.02],12.51],38:["I",[3.06,3.96,4.44],5.27],39:["I",[5.63,6.10,6.60],7.27],40:["I",[7.63,8.32],9.31]})
json.dump([G[n] for n in range(1,41)],open('scenes/con-do.cat.json','w'))
K=json.load(open('scenes/con-do.nen.json')); m=lambda x:round(M(int(x))+(x-int(x)),3) if x<31 else 41
K['pad']=[[m(a),m(b),*r] for a,b,*r in K['pad'] if a<24]
K['pad'][-1][1]=25
K['pad']+=[[25,27,"D2 A2 F3 A3",.85,800],[27,28,"Bb1 F2 D3 F3 Bb3",1.05,900],[28,29,"D2 A2 D3 A3",.7,600],[29,30,"Bb1 F2 D3 G3 A3",.95,1000],[30,32,"F2 C3 A3 C4",.8,1000],[32,34,"Bb1 F2 D3 F3 A3",.95,1200],[34,35,"F2 C3 F3 A3 C4",1.1,1400],[35,37,"D2 A2 F3 A3 C4",.8,900],[37,38,"Bb1 F2 D3 F3 A3",1.15,1400],[38,39,"G2 D3 F3 Bb3",1.0,1300],[39,40,"C2 G2 E3 G3 Bb3",1.05,1300],[40,41,"F2 C3 F3 A3 C4 F4",1.15,1500]]
K['tranh']=[[m(a),*r] for a,*r in K['tranh']]+[[30.02,"A4 - C5 A4 G4~",.46,.55],[31.02,"F4 A4 C5~ - A4",.44,.6],[32.02,"F4 A4 C5 D5~ - C5",.42,.8],[33.02,"G4 A4 C5 F5~ - C5",.42,.8],[38.02,"A4 C5 D5 F5~ - D5",.42,.95]]
K['sao']=[[m(a),*r] for a,*r in K['sao']]+[[27.05,"D5",1.7,1],[28.06,"A4",1.1,.8],[28.18,"F4",1.4,.75],[36.05,"A4",1.0,.7],[36.15,"D5",1.4,.8]]
K['trong']=[[m(a),m(b),*r] for a,b,*r in K['trong']]; K['lang']=[[m(a),*r] for a,*r in K['lang']]; K['te_nuoc']=[[m(a),*r] for a,*r in K['te_nuoc']]
for q,new in(('nuoc',{6:.7,27:.9,28:.8,30:.45,31:.5,32:.35,33:.04,35:.3,36:.3,38:.9}),('gio',{6:1,27:1.4,28:.7,30:.6,31:.6,32:.6,33:.2,35:.3,36:.35,38:.6})):
    v={M(i+1):x for i,x in enumerate(K[q])}; v.update(new); K[q]=[v[n] for n in range(1,41)]
json.dump(K,open('scenes/con-do.nen.json','w'),ensure_ascii=False,indent=0)

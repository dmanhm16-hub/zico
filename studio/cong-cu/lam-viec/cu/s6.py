import sys,re; sys.path.insert(0,'/home/user/zico/studio/cong-cu/lam-viec/cu'); from sua import sua; S='/home/user/zico/studio/cong-cu/lam-viec/cu/'
# chất liệu gỗ + đất (chỉ bật khi có define, phim cũ không đổi)
sua('/home/user/zico/studio/src/ve4.js',[("#ifdef DA4\n diffuseColor.rgb*=.975","""#ifdef GO4
 { float u=vO4.x+vO4.z+diffuseColor.r*37.,y=vO4.y,w=u+.050*n4(vec2(u*2.6,y*.9))+.018*n4(vec2(u*9.,y*3.)); float g=.5+.5*sin(w*92.),s=n4(vec2(u*70.,y*2.2))*.6+n4(vec2(u*150.,y*5.))*.4; float mat=smoothstep(.93,.985,n4(vec2(u*4.1+7.,y*1.55))); float e=abs(fract((vO4.x+vO4.z)/.30+.5)-.5)*.30; diffuseColor.rgb*=(.70+.24*g*n4(vec2(u*5.,y*.7))+.36*s)*(1.-.45*mat)*mix(.42,1.,smoothstep(.150,.128,e)); diffuseColor.rgb*=mix(.62,1.,smoothstep(-1.02,-.55,y)); }
#endif
#ifdef DA4
 diffuseColor.rgb*=.975"""),("#ifdef VAI4\n { float x4=vO4.x","""#if defined(DAT4)||defined(GO4)
 {
#ifdef DAT4
 vec2 q5=vO4.xy; float h=.030*f4(q5*2.6)+.011*n4(q5*13.)+.0045*n4(q5*41.);
#else
 float u5=vO4.x+vO4.z,h=.0035*n4(vec2(u5*60.,vO4.y*2.2))-.010*smoothstep(.128,.150,abs(fract(u5/.30+.5)-.5)*.30);
#endif
 vec3 p5=-vViewPosition,sx=dFdx(p5),sy=dFdy(p5),r1=cross(sy,normal),r2=cross(normal,sx); float d5=dot(sx,r1)*faceDirection; vec3 g5=sign(d5)*(dFdx(h)*r1+dFdy(h)*r2); normal=normalize(abs(d5)*normal-g5*clamp(1.6-length(p5)*.07,0.,1.)); }
#endif
#ifdef VAI4
 { float x4=vO4.x""")])
s=open(S+'mc-dau.js').read()
s=s.replace("import { rng } from '../src/world.js';","import { rng, lamp } from '../src/world.js';")
s=s.replace("const SAN=(sc,m=SG,o={})=>XOM(","""/** thớ gỗ cho ván, mặt đất gồ ghề, đá cuội rải lề đường. uot: gỗ thấm nước */
const chatLieu=(sc,uot=0)=>{ const r=rng(31),M=new Map(); sc.traverse(q=>{ const m=q.material,g=q.geometry; if(!q.isMesh||!m?.isMeshStandardMaterial)return; if(g.type==='BoxGeometry'&&g.parameters.height>=.95&&!m.map){ let c=M.get(m); if(!c){ c=m.clone(); c.defines={...(m.defines||{}),GO4:''}; c.roughness=uot?.34:.72; if(uot)c.color.multiplyScalar(.72); else c.color.multiplyScalar(1.22); M.set(m,c); } q.material=c; } else if(g.type==='PlaneGeometry'&&g.parameters.width===130&&q.receiveShadow){ m.defines={...(m.defines||{}),DAT4:''}; const k=m.customProgramCacheKey; m.customProgramCacheKey=()=>k.call(m)+'D4'; } });
  const n=70,da=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,2),new THREE.MeshStandardMaterial({color:'#fff',roughness:.85}),n),o=new THREE.Object3D(),c=new THREE.Color(); for(let i=0;i<n;i++){ const s=r()<.5?-1:1,x=s*(.95+1.1*r()),z=3.2-8*r(),k=.022+.055*r()*r(); o.position.set(x,k*.25,z); o.rotation.set(r()*.5,r()*6,r()*.5); o.scale.set(k*(1.1+.7*r()),k*.68,k*(1+.5*r())); o.updateMatrix(); da.setMatrixAt(i,o.matrix); c.set(['#b79a78','#9c8b7a','#c9b08c','#87786c'][i%4]).multiplyScalar(uot?.62:1); da.setColorAt(i,c); } da.castShadow=da.receiveShadow=true; sc.add(da); };
/** ba góc xóm khác nhau, để cảnh không lặp lại hai cái chòi */
const G2={nha:[[4.3,-8.2,1.35,-.5]],cay:[[-3.3,-5.6,5.4,.8],[-5.4,-9.5,6.0,1],[2.2,-14,6,-.5]],bui:[[-2.6,-3.8,1.2,'#ff8ab0'],[-4.2,-5.4,1.3],[3.0,-3.6,1.0,'#ffd23f']]}, G3={nha:[[-6.8,-17,1.2,.5]],cay:[[4.6,-9,5.8,-.9],[-4.4,-12,6,.8],[6.4,-14,6.2,-1],[1.9,-20,6,.5]],bui:[[3.2,-4.4,1.2,'#ff5a6e'],[-3.2,-5.0,1.1,'#ffd23f'],[4.6,-6.4,1.4],[-5.0,-8,1.4]]};
const SAN=(sc,m=SG,o={})=>XOM(""")
s=s.replace("const XOM=(sc,m=SG,o={})=>L.lang(sc,{","const XOM=(sc,m=SG,o={})=>{ const s=L.lang(sc,{")
i=s.index("const XOM="); j=s.index("\n",i); l=s[i:j]; assert l.endswith("...o});"); s=s[:i]+l[:-1]+"; chatLieu(sc,m===MUA_?1:0); return s; };"+s[j:]
s=s.replace("const MUA_={...KHO_","const MUA_={...KHO_",1)
# MUA_ dùng trong hàm gọi sau nên không lỗi TDZ
s=s.replace("sc.add(n); for(const [x,z,k] of[[2.9,-3.6,.9]","n.material.bumpMap=n.material.map; n.material.bumpScale=2.2; if(md===MUA_){ n.material.color.multiplyScalar(.78); n.material.roughness=.45; } sc.add(n); for(const [x,z,k] of[[2.9,-3.6,.9]")
s=s.replace("/** đất còn ướt","""/** nắng chiều xiên, bóng dài */
const KHO2={...KHO_,top:'#3f62ad',mid:'#eda768',low:'#ffd08e',cloud:'#ffdcb0',fog:'#e9ac74',fogD:.012,key:'#ffb25c',keyI:5.2,hemi:'#c9b6c4',ground:'#80502f',hemiI:1.15,nang:[-7.4,3.7,4.6]};
/** chạng vạng: trời tím hồng, chỉ còn lửa bếp hắt lên mặt */
const TOI_={...KHO_,top:'#1d2c6e',mid:'#8a5a92',low:'#ff9f68',cloud:'#c98a94',fog:'#9a6878',fogD:.016,key:'#ff9a5e',keyI:1.9,hemi:'#7f86c8',ground:'#4a2c2a',hemiI:1.15,nang:[-7.4,3.2,-2.5]};
const DEM2={...DEM,top:'#071a55',mid:'#17408f',low:'#3f66ad',cloud:'#3a5c9c',fog:'#21457f',key:'#bcd0ff',keyI:1.5,hemi:'#7f9fe0',ground:'#33406a',hemiI:1.0};
/** lửa hắt lên người: đèn cam rung nhẹ */
const luaHat=(sc,x,y,z,I=3.2,d=5)=>{ const l=new THREE.PointLight('#ff8a35',I,d,1.7); l.position.set(x,y,z); sc.add(l); return t=>{ l.intensity=I*(1+.10*Math.sin(t*13+x*3)+.07*Math.sin(t*23+x)); }; };
/** đất còn ướt""")
open(S+'mc-dau.js','w').write(s)
def tung(f,ham):
    s=open(S+f).read(); P=re.split(r"(?=\n // \d+ )",s)
    for i,p in enumerate(P):
        m=re.match(r"\n // (\d+) ",p)
        if m: P[i]=ham(int(m[1]),p)
    open(S+f,'w').write(''.join(P))
def h1(n,p):
    if n in(3,10,17,15): p=re.sub(r"XOM\(sc,SG(,\{)?",lambda m:"XOM(sc,SG,{...G3,"+("" if m[1] else "})")[:99] if m[1] else "XOM(sc,SG,G3",p,1)
    if n in(12,14): p=p.replace("XOM(sc,SG)","XOM(sc,SG,G2)",1)
    if n==14: p=p.replace("300,.034","460,.022")
    if n==18:
        p=p.replace("SAN(sc,DEM)","SAN(sc,DEM2,G2)").replace("new THREE.PointLight('#ffd6a0',2.2,6,1.6); p.position.set(-.8,2.2,2.4); sc.add(p);","new THREE.PointLight('#ffb468',4.2,6,1.6); p.position.set(-1.15,1.05,1.35); sc.add(p); const den=lamp(true,3); den.position.set(-1.12,.03,.85); den.scale.setScalar(1.25); sc.add(den);")
    return p
def h2(n,p):
    if n in(20,26): p=p.replace("HAN(sc)","HAN(sc,G2)",1)
    if n in(23,29): p=p.replace("HAN(sc)","HAN(sc,G3)",1)
    if n in(31,32): p=p.replace("HAN(sc)","HAN(sc,G2,KHO2)",1)
    if n in(33,34,35): p=p.replace("HAN(sc)","HAN(sc,G3,KHO2)",1)
    if n==28: p=p.replace("300,.034","520,.021")
    if n==35:
        i=p.index("uot=new THREE.Mesh"); j=p.index("sc.add(G0,uot);"); p=p[:i]+"uot=matNuoc(3,3,{kieu:0,day:'#3a2010',seed:2}); uot.position.y=.034; uot.material.uniforms.mua.value=0; "+p[j:]
        p=p.replace("uot.scale.setScalar(.02+.34*(1-Math.exp(-Math.max(0,w)*7)));","uot.material.uniforms.C.value.set(0,0,.02+.30*(1-Math.exp(-Math.max(0,w)*7))); uot.material.uniforms.t.value=t;").replace("[[0,[.35,1.25,2.6],[0,1.15,0]],[.92,[.28,.42,2.0],[0,.22,0]],[1.7,[.22,.50,1.8],[0,.08,0]]]","[[0,[.35,1.25,2.6],[0,1.15,0],{n:[0,1.2,0]}],[.92,[.28,.62,2.0],[0,.16,0],{n:[0,.05,0]}],[1.7,[.22,.78,1.7],[0,.04,0],{n:[0,.03,0]}]]")
    return p
def h3(n,p):
    if n==41: p=p.replace("HAN(sc,{},MUA_)","HAN(sc,G2,MUA_)")
    if n in(43,44): p=p.replace("HAN(sc);","HAN(sc,G2,KHO2);")
    if n==45:
        p=p.replace("HAN(sc);","HAN(sc,{},TOI_);").replace("q1=R.quatMo","LH_=[-2.6,-.9,.9,2.6].map(x=>luaHat(sc,x,.55,1.55,3.4)),q1=R.quatMo").replace("return t=>{ L_","return t=>{ LH_.forEach(f=>f(t)); L_")
    if n in(46,47):
        p=p.replace("HAN(sc);","HAN(sc,"+("G3" if n==46 else "G2")+",TOI_); const LA=luaHat(sc,-1.6,.7,2.2,4.2,6),LB=luaHat(sc,1.8,.8,2.0,3.6,6);").replace("return (t,k,m)=>{","return (t,k,m)=>{ LA(t); LB(t);",1)
    if n==47: p=p.replace("mix(1.2,.86,u)","mix(1.2,.84,u)").replace("b.position.set(.62*u","b.position.set(.52*u").replace("[.20,1.05,.1],[[0","[.14,1.05,.1],[[0").replace("mix(0,-.56,u)","mix(0,-.60,u)")
    if n==49: p=p.replace("b4=batu(sc,1.24,.05,-.15)","b4=batu(sc,1.08,-.15,-.15)").replace("i=bi(sc,.66,1.55,-.1)","i=bi(sc,.50,1.75,-.1)")
    if n==50: p=p.replace("SAN(sc,TR)","SAN(sc,TR,G3)")
    if n==51: p=p.replace("SAN(sc,TR)","SAN(sc,TR,G2)").replace("mau:'#ffc93a'","mau:'#ffc21a'").replace("z:0,y0:1.95","z:-.10,y0:1.84")
    if n==39: p=p.replace("[3.84,1.12,2.1],[3.82,.97,0]","[3.90,1.12,2.4],[3.88,.98,0]").replace("[3.84,1.08,1.75],[3.82,.97,0]","[3.90,1.10,2.1],[3.88,.98,0]")
    if n==42:
        i=p.index(" { fov:26"); p=p[:i]+""" { fov:30, bloom:.13, build(sc,c){ HAN(sc,G2,MUA_); uotDat(sc,.75); const h=teo(sc),b=by(sc,0,1,.6,.12),gi=new THREE.Mesh(new THREE.SphereGeometry(.026,18,14),vatGiot()); gi.scale.y=1.5; uotNguoi(h); ngoiDat(h,0,0,0); sc.add(gi); const q=quay(c,[[0,[.30,1.55,3.1],[0,1.18,.4],{n:[0,1.05,.7]}],[2.5,[-.05,1.40,2.35],[0,1.10,.5],{n:[0,1.05,.7]}]],{tay:.004}); return t=>{ P(h,t,{mood:'sad',mouth:'sad',look:[0,-.8],lean:.10,tear:true,tayThan:[V(-.13,1.00,.62),V(.13,1.00,.62)]}); const A=tayCua(h,0),B=tayCua(h,1),s=.150-.040*ez(t/2.5),w=t-1.35; b.scale.setScalar(s*(1+.03*Math.sin(t*3))); b.position.set((A.x+B.x)/2,A.y+.115,A.z+.07); const H=diem(h,.10,-.28,.44); gi.visible=w>-.34&&w<0; gi.position.set(H[0],b.position.y+.05+(-w)*1.0,b.position.z); const cuoi=t>.6&&t<1.35; b.userData.set(t,{mood:w>0&&w<.5?'ngo':cuoi?'vui':'buon',mo:cuoi?.15:0,look:[0,.7],nham:w>0&&w<.10||t>2.2,troi:.3,dep:w>0?.25*Math.exp(-w*7):0}); q(t); }; }, ve(x,o){ toi(x,o,.45,'40,60,110'); } },"""
    return p
def h4(n,p):
    if n==55: p=p.replace("[[0,[.25,.55,5.6],[.05,1.9,0],{r:.05}],[1.0,[.1,.50,5.9],[.05,2.75,-1],{r:.02}],[2.5,[0,.45,6.3],[.08,2.9,-1],{r:-.02}]]","[[0,[.25,.55,5.6],[.05,1.9,0],{r:.05,n:[0,1.4,.6],mo:.45}],[1.0,[.1,.50,5.9],[.05,2.75,-1],{r:.02,n:[0,1.8,-.6],mo:.4}],[2.5,[0,.45,6.3],[.08,2.9,-1],{r:-.02,n:[0,1.8,-.6],mo:.4}]]")
    if n==57: p=p.replace("SAN(sc,SG)","SAN(sc,CH,G3)")
    if n==58: p=p.replace("SAN(sc,SG)","SAN(sc,SG,G2)")
    if n==60: p=p.replace("XOM(sc,SG)","XOM(sc,SG,G3)")
    return p
tung('mc-1.js',h1); tung('mc-2.js',h2); tung('mc-3.js',h3); tung('mc-4.js',h4)
sua('/home/user/zico/studio/src/nuoc-that.js',[("varying vec2 v;varying float H;void main(){vec3 c=mix(B,A,position.y),d=normalize(A-B),e=cameraPosition-c;","varying vec2 v;varying float H,nh;void main(){vec3 c=mix(B,A,position.y),d=normalize(A-B),e=cameraPosition-c;nh=1.-smoothstep(.55,.85,abs(dot(d,normalize(e))));"),("uniform vec3 M;varying vec2 v;varying float H;","uniform vec3 M;varying vec2 v;varying float H,nh;"),("vec4(mix(M*.85,vec3(1.),.55),a*.62)","vec4(mix(M*.85,vec3(1.),.55),a*.62*nh)")])

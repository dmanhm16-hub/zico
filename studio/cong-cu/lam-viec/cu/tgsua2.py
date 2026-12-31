exec(open('/home/user/zico/studio/cong-cu/lam-viec/cu/tgsua1.py').read().split("sua('src")[0])
sua('src/thuyen-giay.js',[
("export const toe=(sc,n=46,mat,seed=3)=>{","export const toe=(sc,n=46,mat,seed=3,to=1)=>{"),
(".009+.021*r()*r(),r()]; });","(.009+.021*r()*r())*to,r()]; });"),
("// ==== SUỐI:","""/** cột bọt trắng dựng lên khi vật rơi xuống hoặc trồi lên: cụm bọt mềm, nở ra rồi tan */
export const cotBot=(sc,n=34,seed=5)=>{ const r=rng(seed),L=[...Array(n)].map(()=>{ const s=new THREE.Sprite(new THREE.SpriteMaterial({map:glow(),color:'#f6fdff',transparent:true,depthWrite:false})); s.renderOrder=5; s.visible=false; sc.add(s); return [s,r()*TAU,r(),r(),r()]; }); return (t,x,y,z,t0,k=1)=>L.forEach(([s,a,b,c,e])=>{ const T=t-t0-c*.08,d=.65+.5*e,q=T/d; s.visible=q>0&&q<1; if(!s.visible)return; const v=(b<.5?1.0:.35)*k; s.position.set(x+Math.cos(a)*(.12+.55*T*(b<.5?.45:1.5))*k,y+Math.max(0,(3.3*(.5+.6*e)*T-4.6*T*T)*v),z+Math.sin(a)*(.12+.55*T*(b<.5?.45:1.5))*k); s.scale.setScalar((.28+.75*q)*k); s.material.opacity=.95*(1-q)*Math.min(1,q*9); }); };

// ==== SUỐI:"""),
("mix(vec3(.10,.42,.50),vec3(.42,.78,.88),a*1.25)","mix(vec3(.05,.31,.40),vec3(.30,.68,.80),a*1.25)"),
("smoothstep(.42,.80,a*.55+b*.45+.22*d+.16*(l-.5))","smoothstep(.50,.84,a*.55+b*.45+.16*d+.22*(l-.5))"),
])
sua('scenes/thuyen-giay.js',[
("D.vach(sc,{H:TH}); const f=","D.vach(sc,{H:TH}); for(const s of[-1,1]){ const q=new THREE.Mesh(new THREE.BoxGeometry(11,.6,12),std('#6a9a3e',{roughness:.95})); q.position.set(s*7.05,TH-.24,-10.4); q.receiveShadow=true; sc.add(q); } const f="),
("const e=.35; g.rotation.set(","const e=.35; g.position.y=Math.max(y,.5*(D.songY(x,z+.4,t)+y))+.035; g.rotation.set("),
# 7
("[[0,[.35,.95,4.9],[.12,.44,.2],{f:36}],[2.0,[.25,.80,4.2],[.16,.44,.25],{f:34}],[3,[.35,.78,3.7],[.22,.46,.3],{f:34}]]","[[0,[.35,1.0,5.3],[.10,.44,.2],{f:37}],[2.0,[.22,.85,4.8],[.12,.44,.25],{f:35}],[3,[.30,.82,4.4],[.14,.46,.3],{f:35}]]"),
("[[.80,.35,.66,0]","[[.62,.35,.60,0]"),("e.position.set(.78,.045,.42)","e.position.set(.60,.045,.42)"),("mix(-1.1,-.42,sm(t,-.5,1.6))","mix(-1.1,-.40,sm(t,-.5,1.6))"),("G.position.set(.72,y,.50)","G.position.set(.54,y,.50)"),("b(t,.72,.53,.50,2.28,.30)","b(t,.54,.53,.50,2.28,.30)"),
# 11
("[0,[.25,.62,2.0],[0,.52,.15],{f:36}],[.95,[.16,.60,1.75],[0,.53,.18],{f:34}],[1.3,[.10,.58,1.45],[0,.54,.20],{f:33}],[2,[.06,.56,1.36],[0,.54,.20],{f:32}]","[0,[.25,.74,2.1],[0,.44,.15],{f:36}],[.95,[.16,.72,1.95],[0,.42,.18],{f:35}],[1.3,[.10,.70,1.62],[0,.42,.18],{f:34}],[2,[.06,.68,1.5],[0,.44,.18],{f:33}]"),
# 12
("b=D.toe(sc,130,giot(),6),W=D.vongGon(sc,5),r=muaSong(sc,500)","b=D.toe(sc,130,giot(),6,1.9),cb=D.cotBot(sc,46),W=D.vongGon(sc,5),r=muaSong(sc,500)"),
("b(t,0,.02,z,1.52,1.0);","b(t,0,.02,z,1.52,1.0); cb(t,0,.05,z,1.50,1.25);"),
# 14
("-.35*Math.sin(PI*u),.25); f.rotation","-.12*Math.sin(PI*u),mix(.25,.10,Math.sin(PI*u))); f.rotation"),
# 15
("suoi(sc,KHO2,{w:9,z:[-24,8],song:.8,day:'#4c5f58'","suoi(sc,{...KHO2,top:'#3d55a8',mid:'#ee8a66',low:'#ffcf8c',cloud:'#ff9c84',fog:'#efa878'},{w:9,z:[-24,8],song:1.0,day:'#1f5c66'"),
("b=D.toe(sc,150,giot(),8),b2","b=D.toe(sc,150,giot(),8),cb=D.cotBot(sc,40),b2"),
("b(T,0,.02,0,.22,1.05);","b(T,0,.02,0,.22,1.05); cb(T,0,.04,0,.20,1.1);"),
("[1.8,[-.2,.85,2.7],[0,.68,0],{f:36,r:-.02}],[3.0,[-.5,.78,2.4],[0,.48,0],{f:34}]","[1.8,[-.2,.85,2.8],[0,.52,0],{f:36,r:-.02}],[3.0,[-.5,.78,2.4],[0,.42,0],{f:34}]"),
# 19
("const a=sm(t,.35,.95),b=t-1.32;","const a=cl((t-.62)/.72),b=t-1.34,nh=sm(t,.18,.28)-1.7*sm(t,.48,.14);"),
("lean:.18*(1-a),tilt","lean:.10*(1-a),crouch:.22*Math.max(0,nh)*(t<.7?1:0),tilt"),
("tayThan:t<1.42?[V(mix(-.40,-.56,a),mix(.92,2.0,a),mix(.62,.28,a)),V(mix(.40,.56,a),mix(.92,2.0,a),mix(.62,.28,a))]:[","hands:t<.64?[-1,1].map(s=>V(X+.21+s*.20*Math.cos(.42),.98-.10*Math.max(0,nh)+.42*Math.max(0,-nh),.47-s*.20*Math.sin(.42))):undefined,tayThan:t<.64?undefined:t<1.42?[V(-.52,1.72,.34),V(.52,1.72,.34)]:["),
("const k=ez(a); g.position.set(mix(X+.22,H[0],k),mix(.84,H[1]-.02,k)+.20*Math.sin(PI*a),mix(.50,H[2]-.02,k));","const k=a,y0=.84-.10*Math.max(0,nh)+.42*Math.max(0,-nh); g.position.set(mix(X+.21,H[0],k),mix(y0,H[1]-.02,k)+4*.62*a*(1-a),mix(.47,H[2]-.02,k*k)+.25*Math.sin(PI*a));"),
])

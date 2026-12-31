def sua(f,ps):
    s=open(f).read()
    for a,b in ps:
        assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w').write(s)
sua('src/thuyen-giay.js',[
("import { mergeGeometries }","import { mergeGeometries, mergeVertices }"),
("q.scale.setScalar(s); return q; };\n\n// ==== GIẤY","q.scale.setScalar(s); q.renderOrder=5; return q; };\n\n// ==== GIẤY"),
("U[k*2+1]=(L?d:-d)/(2*H)+.5;","U[k*2+1]=(L?-d:d)/(2*H)+.5;"),
("(i,j)=>[.05+i*.9,.30-j*.16]","(i,j)=>[.03+i*.60,.92-j*.20]"),
("(i,j)=>[.95-i*.9,.86-j*.14]","(i,j)=>[.03+i*.60,.68-j*.16]"),
("A=[0,.66,-.24],B=[s*.030,.05,-.50],C=[s*.050,.05,.06]","A=[0,.66,-.28],B=[s*.030,.05,-.50],C=[s*.050,.05,-.05]"),
("v.position.set(0,-.005,.235)","v.position.set(0,.105,.165)"),
("a+=smoothstep(.040+.03*b,0.,abs(d))*step(.0,b+.45-.34*float(i))*(1.-.28*float(i));","d+=.05*(nz-.5)+.03*sin(b*9.-t*7.);a+=smoothstep(.030+.05*max(b,0.),0.,abs(d))*step(.0,b+.45-.34*float(i))*(1.-.30*float(i));"),
("a*=exp(-max(b,0.)*1.15)*(.45+.8*nz);","a*=exp(-max(b,0.)*1.7)*smoothstep(.30,.72,n_(vec2(v.x*11.,v.y*6.+t*6.)))*.75;"),
("new THREE.RingGeometry(.90,1,64)","new THREE.RingGeometry(.955,1,72)"),
("m.material.opacity=.75*(1-k)**1.5","m.material.opacity=.42*(1-k)**1.4"),
("m.visible=false; sc.add(m); return [m,r()*TAU,.35","m.visible=false; m.renderOrder=6; sc.add(m); return [m,r()*TAU,.35"),
(".012+.026*r()*r(),r()]; });",".009+.021*r()*r(),r()]; });"),
("const g=new THREE.IcosahedronGeometry(1,5),p=g.attributes.position,C=[],A=col(mau)","const g0=new THREE.IcosahedronGeometry(1,9); g0.deleteAttribute('uv'); g0.deleteAttribute('normal'); const g=mergeVertices(g0,1e-3),p=g.attributes.position,C=[],A=col(mau)"),
("s.userData.khongSoi=1; sc.add(s); return [s,r(),r(),r(),r()]; });","s.userData.khongSoi=1; s.renderOrder=5; sc.add(s); return [s,r(),r(),r(),r()]; });"),
("[...Array(46)].map(()=>{ const s=new THREE.Sprite","[...Array(64)].map(()=>{ const s=new THREE.Sprite"),
("s.scale.setScalar(.35+1.05*k); s.material.opacity=.62*(1-k)","s.scale.setScalar(.55+1.35*k); s.material.opacity=.85*(1-k)"),
("H*(1-d*d*.25-d*.75)+.02","H*(1-d*d*.25-d*.75)+.02-.14*d"),
("sc.background=col('#0f6f8c'); sc.fog=new THREE.FogExp2('#157a94',.085); sc.add(new THREE.HemisphereLight('#a8f0ff','#1c5a60',2.3)); const d=new THREE.DirectionalLight('#dffcff',2.6);","sc.background=col('#12809c'); sc.fog=new THREE.FogExp2('#12809c',.105); sc.add(new THREE.HemisphereLight('#e6f6f2','#8a9a78',1.9)); const d=new THREE.DirectionalLight('#fff3d2',3.3);"),
("uniforms:u,vertexShader:'varying vec3 w;void main(){vec4 q=modelMatrix","uniforms:{t:u.t,S:{value:col('#12809c')}},vertexShader:'varying vec3 w;void main(){vec4 q=modelMatrix"),
("fragmentShader:`uniform float t;varying vec3 w;${GL}${bong}","fragmentShader:`uniform float t;uniform vec3 S;varying vec3 w;${GL}${bong}"),
("mix(vec3(.052,.20,.29),c,exp(-z*z*.0045))","mix(S,c,exp(-z*z*.0105))"),
("new THREE.Mesh(new THREE.PlaneGeometry(30,30),mm)","new THREE.Mesh(new THREE.PlaneGeometry(70,70),mm)"),
])
sua('scenes/thuyen-giay.js',[
("Math.atan2(D.songY(x,z-e,t)-D.songY(x,z+e,t),2*e)*-1","Math.atan2(D.songY(x,z-e,t)-D.songY(x,z+e,t),2*e)*.7"),
# 2
("[[0,[1.2,1.5,4.6],[.1,3.2,-1.5],{f:44,r:-.05}],[.7,[.9,2.2,3.4],[.05,3.25,-.9],{f:40,r:-.09}],[3.2,[-.5,2.2,3.0],[0,3.02,-.5],{f:38,r:-.02}]]","[[0,[1.1,1.9,3.4],[.1,3.25,-1.6],{f:44,r:-.05}],[.7,[.8,2.5,2.2],[.05,3.32,-1.1],{f:40,r:-.09}],[3.2,[-.45,2.6,2.15],[0,3.22,-.7],{f:38,r:-.02}]]"),
# 3
("[0,[.0,2.75,1.35],[0,.66,.10],{f:36}],[2.6,[.35,2.35,1.95],[0,.74,.02],{f:36,r:.03}]","[0,[.0,2.85,1.95],[0,.80,-.02],{f:38}],[2.6,[.35,2.45,2.2],[0,.80,-.04],{f:37,r:.03}]"),
# 4
("[0,[1.75,1.05,2.9],[-.95,.80,.0],{f:40}],[1.7,[1.55,.80,2.75],[-.75,.55,.05],{f:38,r:-.02}],[3.8,[1.30,.55,2.85],[-.45,.45,.25],{f:36}]","[0,[1.35,1.30,4.1],[-1.12,.92,.0],{f:39}],[1.7,[1.30,1.05,4.0],[-1.05,.82,.05],{f:38,r:-.02}],[3.8,[1.05,.80,3.75],[-.95,.80,.15],{f:38}]"),
("h.position.set(-1.72,.24,-.05)","h.position.set(-1.62,.24,-.10)"),("n0=[-1.42,.26,.62]","n0=[-1.30,.24,.78]"),
# 5
("[[0,[.55,.50,2.35],[-.10,.46,.0],{f:38,mo:.35}],[3,[.95,.62,2.9],[-.18,.60,-.2],{f:38,mo:.25}]]","[[0,[.85,.62,3.2],[-.42,.62,.0],{f:40,mo:.30}],[3,[.95,.70,2.9],[-.24,.62,-.2],{f:38,mo:.22}]]"),
# 7
("[[0,[.55,.62,3.1],[.18,.42,.2],{f:34}],[2.0,[.45,.55,2.55],[.24,.42,.25],{f:32}],[3,[.62,.60,2.2],[.38,.46,.3],{f:31}]]","[[0,[.35,.95,4.9],[.12,.44,.2],{f:36}],[2.0,[.25,.80,4.2],[.16,.44,.25],{f:34}],[3,[.35,.78,3.7],[.22,.46,.3],{f:34}]]"),
("[[.92,.35,.72,0]","[[.80,.35,.66,0]"),("e.position.set(.90,.045,.42)","e.position.set(.78,.045,.42)"),("mix(-1.0,-.36,sm(t,-.5,1.6))","mix(-1.1,-.42,sm(t,-.5,1.6))"),("G.position.set(.86,y,.50)","G.position.set(.72,y,.50)"),("b(t,.86,.53,.50,2.28,.30)","b(t,.72,.53,.50,2.28,.30)"),
# 9
("[0,[2.3,.75,3.3],[.15,1.15,0],{f:40,r:-.05}],[1.6,[1.5,1.0,3.0],[.05,1.25,0],{f:38,r:.03}],[3,[-.4,1.35,2.9],[0,1.35,0],{f:38,r:-.02}]","[0,[2.4,.80,4.1],[.12,1.38,0],{f:40,r:-.05}],[1.6,[1.5,1.05,3.9],[.05,1.45,0],{f:39,r:.03}],[3,[-.5,1.40,3.7],[0,1.52,0],{f:39,r:-.02}]"),
("const r=muaSong(sc,1000),b=bongNuoc(sc,3,.17)","const lf=den(sc,0,1,0,3.4,4,'#ffe2c0'),r=muaSong(sc,1000),b=bongNuoc(sc,3,.17)"),
("h.position.set(0,.25+.0,z);","h.position.set(0,.25+.0,z); lf.position.set(.5,1.25,z+1.3);"),
# 13
("[[0,[1.0,1.0,3.6],[0,2.45,.0],{f:46,r:.12}],[2.0,[.8,.75,3.0],[-.12,1.75,.1],{f:42,r:.03}],[4.2,[-.3,.95,2.55],[-.12,1.55,.1],{f:38,r:-.03}]]","[[0,[1.0,1.1,3.7],[-.2,2.45,.0],{f:46,r:.12}],[2.0,[.7,1.25,3.3],[-.22,1.72,.1],{f:42,r:.03}],[4.2,[-.1,1.55,2.75],[-.20,1.62,.1],{f:38,r:-.03}]]"),
("v.rotation.set(-.35+.3*Math.sin(t*1.1)","v.rotation.set(-.08+.22*Math.sin(t*1.1)"),
# 14
("[[0,[.15,1.25,2.75],[.02,1.32,.2],{f:38}],[1.7,[.05,1.25,2.35],[.02,1.34,.2],{f:36}],[2.6,[.5,.9,2.8],[0,1.8,.1],{f:42,r:.05}],[3.6,[.8,.7,3.0],[0,2.95,0],{f:48,r:.10}]]","[[0,[.10,1.40,4.2],[.04,1.40,.2],{f:38}],[1.7,[.05,1.36,3.6],[.04,1.40,.2],{f:37}],[2.6,[.5,1.35,3.4],[0,1.75,.1],{f:41,r:.05}],[3.6,[.9,1.7,3.3],[0,2.75,0],{f:46,r:.10}]]"),
("f.scale.setScalar(1.15)","f.scale.setScalar(.98)"),("mix(-.34,-.02,u),y+.02","mix(-.42,-.02,u),y+.02"),("mix(1.7,.50,sm(t,-.3,1.0))","mix(1.7,.46,sm(t,-.3,1.0))"),("-.95*sm(t,2.0,.35),mix(-1.25,.15,u)","-.50*sm(t,2.0,.35),mix(-1.15,.45,u)"),
# 15
("[0,[1.1,.35,3.6],[0,.35,0],{f:40}],[.7,[.8,.32,3.4],[0,.95,0],{f:38,r:.04}],[1.8,[-.2,.45,3.0],[0,.75,0],{f:36,r:-.02}],[3.0,[-.5,.62,2.6],[0,.50,0],{f:34}]","[0,[1.1,.55,3.6],[0,.35,0],{f:40}],[.7,[.8,.75,3.2],[0,.85,0],{f:38,r:.04}],[1.8,[-.2,.85,2.7],[0,.68,0],{f:36,r:-.02}],[3.0,[-.5,.78,2.4],[0,.48,0],{f:34}]"),
("cl(-.55+1.3*u,-.6,.35)","cl(-.25+.9*u,-.3,.35)"),
# 16
("[[0,[1.5,1.15,3.4],[-1.05,.98,-.1],{f:36}],[1.9,[1.25,1.0,3.05],[-1.0,.95,-.05],{f:36}],[3.8,[1.0,.88,2.7],[-1.0,.95,0],{f:35}]]","[[0,[1.35,1.35,4.7],[-1.02,.92,-.1],{f:38}],[1.9,[1.15,1.20,4.3],[-1.02,.92,-.05],{f:38}],[3.8,[.85,1.10,3.9],[-1.05,.95,0],{f:37}]]"),
("const z=-3.6+1.05*t-i*1.7;","const z=-2.9+.95*t-i*1.9;"),("cl((z+3.8)/3.4)),.015","cl((z+2.9)/2.8)),.015"),("const z=-3.6+1.05*t,x=mix(1.6,-.28,cl((z+3.8)/3.4));","const z=-2.9+.95*t,x=mix(1.6,-.28,cl((z+2.9)/2.8));"),
# 18
("[[0,[-.55,.62,2.0],[0,.50,.16],{f:36,mo:.9}],[2.8,[.45,.58,1.75],[0,.52,.16],{f:34,mo:.9}]]","[[0,[-.60,1.05,2.05],[0,.46,.10],{f:36,mo:.9}],[2.8,[.45,.92,1.80],[0,.48,.12],{f:34,mo:.9}]]"),
# 19
("hands:t<1.42?[V(X-.05+.0*a,mix(.95,1.95,a),mix(.66,.34,a)),V(X+.62-.10*a,mix(.95,1.95,a),mix(.40,.20,a))]:undefined,tayThan:t>=1.42?[V(-.62,1.30+.10*Math.sin(t*9),.32),V(.62,1.30+.10*Math.sin(t*9+1),.32)]:undefined","tayThan:t<1.42?[V(mix(-.40,-.56,a),mix(.92,2.0,a),mix(.62,.28,a)),V(mix(.40,.56,a),mix(.92,2.0,a),mix(.62,.28,a))]:[V(-.62,1.30+.10*Math.sin(t*9),.32),V(.62,1.30+.10*Math.sin(t*9+1),.32)]"),
("H=diem(h,0,.46,.0); g.userData.set(t,{song:0,duck:{mood:'happy',vo:b>0","H=diem(h,0,.50,.06); g.userData.set(t,{song:0,duck:{mood:'happy',vo:b>0"),
("mix(X+.30,H[0],k),mix(.92,H[1]-.02,k)+.22*Math.sin(PI*a),mix(.62,H[2]-.02,k)","mix(X+.22,H[0],k),mix(.84,H[1]-.02,k)+.20*Math.sin(PI*a),mix(.50,H[2]-.02,k)"),
("g.rotation.set(0,h.rotation.y,t>1.6","g.rotation.set(.16*k,h.rotation.y,t>1.6"),
# 20
("s=1.0+1.9*a+(1-b)*.6","s=.3+1.8*a+(1-b)*.5"),("+.34*u*u*(.6+.7*b)/(1+.16*u)","+.72*u*u*(.5+.9*b)/(1+.12*u)"),
("[0,[X-.5,1.35,3.4],[X+.75,1.45,-2],{f:44}],[2.2,[X-.35,1.8,4.0],[X+1.4,2.2,-6],{f:48}],[4.2,[X-.2,2.6,4.6],[-.8,5.6,-9],{f:52}],[6,[X,3.2,4.9],[-.4,8.4,-10],{f:54}]","[0,[X-.5,1.45,3.6],[X+.75,1.45,-2],{f:44,mo:.25}],[2.2,[X-.35,1.8,4.1],[X+1.4,2.0,-6],{f:48,mo:.2}],[4.2,[X-.2,2.4,4.6],[-.8,4.0,-9],{f:52,mo:.15}],[6,[X,2.9,4.9],[-.4,5.6,-10],{f:54,mo:.15}]"),
("H=diem(h,0,.46,0); g.userData.set(t,{song:0,duck:{mood:'happy',look:[0,.8]","H=diem(h,0,.50,.06); g.userData.set(t,{song:0,duck:{mood:'happy',look:[0,.8]"),
("{w:6.4,cx:SONG,z:[-42,12],song:.45","{w:6.4,cx:SONG,z:[-42,12],song:.9"),
("const q=new THREE.Points(g,new THREE.PointsMaterial({map:D.glow(),color:'#eaf2ff',size:2.6,transparent:true,depthWrite:false,fog:false,blending:THREE.AdditiveBlending})); q.layers.set(1); q.renderOrder=-1; sc.add(q); };","[[1.5,0,.62,'#dfeaff'],[2.6,.62,.90,'#fff4dc'],[5.2,.90,1,'#ffffff']].forEach(([s,a,b,mau])=>{ const e=g.clone(); e.setDrawRange(Math.floor(n*a),Math.floor(n*(b-a))); const q=new THREE.Points(e,new THREE.PointsMaterial({map:D.glow(),color:mau,size:s,transparent:true,depthWrite:false,fog:false,blending:THREE.AdditiveBlending})); q.layers.set(1); q.renderOrder=-1; sc.add(q); }); const tr=new THREE.Mesh(new THREE.CircleGeometry(4.2,48),new THREE.MeshBasicMaterial({color:new THREE.Color('#fff2cf').multiplyScalar(1.35),fog:false,toneMapped:false,depthWrite:false})); tr.position.set(-15,42,-100); tr.lookAt(0,0,0); tr.layers.set(1); const qh=D.dom('#cfe0ff',34,.34); qh.position.set(-15,42,-101); qh.layers.set(1); qh.renderOrder=-1; tr.renderOrder=-1; sc.add(qh,tr); };"),
])

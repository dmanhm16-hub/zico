S='/home/user/zico/studio/cong-cu/lam-viec/cu/'; exec(open(S+'sua.py').read())
sua(S+'bc-0.js',[("{mau:'#aab0c4',canh:'#5b6178',sang:.05,day:.24,...o}); q.userData.set({xam:1});","{mau:'#b4bacb',canh:'#646a80',sang:.16,day:.24,...o});"),
("const s=CN.choNoi(sc,{m,R:27,nha:7,dua:12,lb:26,dn:18,bong:6,song:.55,...o});","const G=new THREE.Group(),s=CN.choNoi(G,{m,R:27,nha:7,dua:12,lb:26,dn:18,bong:6,song:.55,...o}); G.position.y=o.thap??-.40; sc.fog=G.fog; sc.background=G.background; sc.add(G);"),
("const NHA28=","""/** bóng đổ tròn lớn dần, dán lên mọi mặt phẳng dùng chung vật liệu */
const BONGDO=()=>new THREE.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,uniforms:{R:{value:0},K:{value:0},C:{value:new THREE.Vector2()}},vertexShader:'varying vec3 w; void main(){ vec4 q=modelMatrix*vec4(position,1.); w=q.xyz; gl_Position=projectionMatrix*viewMatrix*q; }',fragmentShader:'uniform float R,K; uniform vec2 C; varying vec3 w; void main(){ float d=length((w.xz-C)*vec2(1.,.8)); float a=1.-smoothstep(R*.82,R*1.06,d); gl_FragColor=vec4(.05,.07,.10,a*K); }'});
/** toạ độ 2D 720x1280 của một điểm 3D */
const CHIEU=(o,p)=>{ const v=(p.isVector3?p.clone():V(...p)).project(o.cam); return [(v.x*.5+.5)*720,(.5-v.y*.5)*1280]; };
const NHA28=""")])
sua(S+'bc-1.js',[("const mb_=new THREE.MeshBasicMaterial({map:TG.glow(),color:'#0b2224',transparent:true,opacity:0,depthWrite:false}); const b1=new THREE.Mesh(new THREE.PlaneGeometry(1,1).rotateX(-PI/2),mb_),b2=new THREE.Mesh(new THREE.PlaneGeometry(.62,1).rotateX(-PI/2),mb_.clone()); b1.position.set(0,.075,.2); b1.renderOrder=3; sc.add(b1); b2.position.set(0,.050,.2); B.userData.v.add(b2); b2.material.map=null; const ten=TEN28(sc,1.02,1.55,.62);","const mb_=BONGDO(),b1=new THREE.Mesh(new THREE.PlaneGeometry(16,16).rotateX(-PI/2),mb_),b2=new THREE.Mesh(new THREE.PlaneGeometry(.64,5.4).rotateX(-PI/2),mb_); b1.position.y=.05; sc.add(b1); b2.position.set(0,.050,0); B.userData.v.add(b2); const ten=TEN28(sc,.98,1.55,.43);"),
("mb_.opacity=.30+.50*g; mb_.opacity*=cl((t-.95)/.2); b1.scale.setScalar(mix(.5,6.8,g*g)); b1.position.z=mix(-.9,.6,g); b2.material.opacity=0;","mb_.uniforms.K.value=(.34+.34*g)*cl((t-.95)/.2); mb_.uniforms.R.value=mix(.16,2.9,g*g); mb_.uniforms.C.value.set(0,mix(.9,1.1,g));"),
("w*(17+7*w)","w*(10+10*w)"),("0,2.6,1.3,.42)","0,2.55,1.1,.15)"),
("let P0=null;",""),("P0=null; }","}"),
("kh.position.copy(li.position); kh.material.opacity=0;","Z[2].li=li.position.clone().add(V(0,.8,0));"),(",kh=TG.dom('#ffffff',3,0); sc.add(kh);",";"),
("x.translate(372,232);","x.translate(...CHIEU(o,Z[2].li));"),
])

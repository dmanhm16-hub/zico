import sys,re; sys.path.insert(0,'/home/user/zico/studio/cong-cu/lam-viec/cu'); from sua import sua; S='/home/user/zico/studio/cong-cu/lam-viec/cu/'
sua('/home/user/zico/studio/src/nuoc-that.js',[
("float L=(.26+.34*b.y)*mix(.75,1.,to);","float L=.13+.30*b.y*b.y+.10*b.x;"),("a.w;gl_Position","a.w;if(b.x>.8)s*=.55;gl_Position"),
("max((.0052+.0046*b.x)*to,.00085*z)","max((.0036+.0044*b.x*b.x)*to,.00072*z)"),("n*(dat?2.6:2.3)","n*(dat?2.8:2.0)"),
("float R=(.0075+.0085*r3)","float R=(.0045+.0065*r3*r3)"),
("c.roughness=Math.min(c.roughness,.22)","c.roughness=Math.min(c.roughness,.33)"),
("vec4(c,mix(.62,.95,smoothstep(.3,.9,f)))","vec4(c,mix(.38,.85,smoothstep(.35,.95,f)))"),
])
sua(S+'mc-dau.js',[("new THREE.SphereGeometry(.017,16,12); g.scale(1,1.55,1)","new THREE.SphereGeometry(.0115,16,12); g.scale(1,1.7,1)"),
("/** trời mưa: xám xanh","/** đất còn ướt sau mưa: vũng soi bóng, chỗ sẫm chỗ bóng */\nconst uotDat=(sc,k=.6,y=.024)=>{ const w=matNuoc(11,11,{kieu:1}); w.position.y=y; w.material.uniforms.k.value=k; w.material.uniforms.mua.value=0; w.userData.tick=t=>{ w.material.uniforms.t.value=t; }; sc.add(w); return w; };\n/** trời mưa: xám xanh"),
("const datN=","const datN=") if False else ("const xg=CN.xuong(","let song_=null; if(!kho){ song_=matNuoc(26,11,{kieu:2,day:'#2f6f78'}); song_.position.set(0,-.3,5.6); song_.material.uniforms.song.value=1; song_.material.uniforms.mua.value=.6; song_.userData.tick=t=>{ song_.material.uniforms.t.value=t; }; sc.add(song_); if(nc)nc.visible=false; } const xg=CN.xuong("),
("nuoc:y=>{ if(nc)nc.position.y=y; }","nuoc:y=>{ if(nc)nc.position.y=y; if(song_)song_.position.y=y; }"),
])
sua(S+'mc-1.js',[("{ fov:42, bloom:.07, pd:.84,","{ fov:42, bloom:.07, pd:.90,"),("[[0,[-.7,1.45,4.3],[-.1,1.30,-.3]],[.55,[-.35,1.45,4.7],[0,1.35,-.3]],[2.0,[.35,1.75,5.9],[.05,1.45,-.3]]]","[[0,[-.7,1.45,4.6],[-.1,1.20,-.3]],[.55,[-.35,1.55,5.0],[0,1.20,-.3]],[2.0,[.35,2.05,6.0],[.05,1.18,-.3]]]")])
s=open(S+'mc-2.js').read(); s=re.sub(r"\[\[T\+\.38,0,\.10,\.82,\.5\]\]","[[T+.38,0,.06,.82,.16]]",s); i=s.index("// 36 "); s=s[:i]+s[i:].replace("HAN(sc)","HAN(sc,{},MUA_)",1); open(S+'mc-2.js','w').write(s)
s=open(S+'mc-3.js').read(); P=re.split(r"(?=\n // \d+ )",s)
for i,p in enumerate(P):
    m=re.match(r"\n // (\d+) ",p)
    if not m: continue
    n=int(m[1])
    if n in(37,38,41): p=p.replace("HAN(sc)","HAN(sc,{},MUA_)")
    if n==40: p=p.replace("HAN(sc,{dai:8})","HAN(sc,{dai:8},MUA_)")
    if n in(39,42): p=p.replace("HAN(sc);","HAN(sc,{},MUA_); uotDat(sc,.75);")
    if n==38: p=p.replace("HAN(sc,{},MUA_);","HAN(sc,{},MUA_); uotDat(sc,.6);")
    if n in(43,44,45,46,47): p=p.replace("HAN(sc);","HAN(sc); uotDat(sc,.62);")
    P[i]=p
open(S+'mc-3.js','w').write(''.join(P))

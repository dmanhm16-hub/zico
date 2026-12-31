import sys,re; sys.path.insert(0,'/home/user/zico/studio/cong-cu/lam-viec/cu'); from sua import sua; S='/home/user/zico/studio/cong-cu/lam-viec/cu/'
sua('/home/user/zico/studio/src/nuoc-that.js',[("if(b.x>.8)s*=.55;","if(b.x>.8)s*=.55;s*=smoothstep(1.6,3.4,z);"),("-.5)*song+","-.5)*song*.55+"),("smoothstep(.35,.95,f)))","smoothstep(.35,.95,f))*.9)")])
s=open(S+'mc-dau.js').read(); s=s.replace("ground:'#6f7c42',hemiI:1.18","ground:'#8c8650',hemiI:1.42").replace("ground:'#6f7c42',hemiI:1.22","ground:'#8c8650',hemiI:1.42").replace("ground:'#8a6436',hemiI:1.15","ground:'#a0763f',hemiI:1.36"); open(S+'mc-dau.js','w').write(s)
T="T_.troi(sc,{top:'#1a69cf',mid:'#5cb0ee',low:'#b9def0',fog:'#c3e2ee',keyI:4.2,hemiI:1.5},.003)"
for f in('mc-1.js','mc-4.js'):
    s=open(S+f).read(); s=s.replace("T_.troi(sc,{},.004)",T); open(S+f,'w').write(s)
sua(S+'mc-3.js',[("ho=Y.hoi(sc,60,.12)","ho=Y.hoi(sc,60,.075)")])
sua(S+'mc-4.js',[("me=by(sc,.9,4.1,-4.6,1.15,{me:1})","me=by(sc,1.05,4.75,-4.6,1.15,{me:1})"),("mix(.50,.62,u),mix(1.62,2.95,u*u)","mix(.50,.38,u),mix(1.62,2.62,u*u)"),("tay:t>T?[V(-1.0,.35+.12*Math.sin(t*12),.35),null]","tay:t>T?[V(-.88,.12+.12*Math.sin(t*12),.40),null]")])

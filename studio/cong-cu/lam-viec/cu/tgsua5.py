exec(open('/home/user/zico/studio/cong-cu/lam-viec/cu/tgsua1.py').read().split("sua('src")[0])
sua('src/thuyen-giay.js',[
("for(const [L,t,...p] of T)for(const [x,d] of p){ dat(L,t,x,d); Pz[k++]=q.x; Pz[k++]=q.y; Pz[k++]=q.z; } G.attributes.position.needsUpdate=true;","T.forEach(([L,t,...p],i)=>{ const w=p.map(([x,d])=>[dat(L,t,x,d).clone(),x/(2*a)+.5,((L&&A<.5)?d:-d)/(2*H)+.5]); if((w[1][0].z-w[0][0].z)*(w[2][0].x-w[0][0].x)-(w[1][0].x-w[0][0].x)*(w[2][0].z-w[0][0].z)<0)w.reverse(); w.forEach(([v,x,y],j)=>{ v.toArray(Pz,(i*3+j)*3); U[(i*3+j)*2]=x; U[(i*3+j)*2+1]=y; }); }); G.attributes.uv.needsUpdate=true; G.attributes.position.needsUpdate=true;"),
("S=[A,B,C]; let k=0; ","S=[A,B,C]; "),
])
sua('scenes/thuyen-giay.js',[
("g.position.set(0,BAN+.006,-.12)","g.position.set(0,BAN+.006,.02)"),("t0.position.set(0,BAN,.16)","t0.position.set(0,BAN,.20)"),
("const A=sm(t,.30,.85)","const A=.10+.90*sm(t,.30,.85)"),("look:t>3.4?[.1,-.2]:[.0,-.85],lean:t>3.4?.02:.20","look:t>3.4?[.1,-.2]:[.0,-.85],lean:t>3.4?.02:.12"),
("x=mix(-1.00,-.52,a)","x=mix(-.88,-.52,a)"),
("den(sc,0,1,0,3.4,4,'#ffe2c0')","den(sc,0,1,0,1.5,4,'#ffe2c0')"),
("+4*.62*a*(1-a)","+4*.36*a*(1-a)"),("[0,[X+1.0,1.25,3.6],[X+.22,1.10,.2],{f:38}]","[0,[X+1.0,1.30,3.8],[X+.22,1.24,.2],{f:38}]"),
])

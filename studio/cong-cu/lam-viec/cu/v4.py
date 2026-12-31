exec(open('/home/user/zico/studio/cong-cu/lam-viec/cu/sua.py').read())
f=S+'cn8-2.js'; s=open(f).read()
i=s.index("const san_=X0.map("); j=s.index("const nl=M.nangTheo(sc);"); s=s[:i]+s[j:]; open(f,'w').write(s)
sua(f,[("const X0=[-30,0,30,60]","const X0=[0,0,0,0]"),
("nl(x,0);","nl(x,0); [h0,h1,h2,h3].forEach((e,j)=>{ e.visible=j===i; }); [n0,gN,u0,th].forEach((e,j)=>{ e.visible=j===i; }); A.forEach(([,,,L_],j)=>L_.forEach(([e])=>{ e.visible=j===i; })); L3.forEach(([e])=>{ e.visible=i===3; }); gb.forEach(([e],j)=>{ e.visible=j===i; });"),
("f.visible=u<1;","f.visible=u<1&&u>0;"),
("[V(-.46,.98,.70),V(.46,.98,.70)]","[V(-.62,.94,.70),V(.62,.94,.70)]"),
("[V(-.50,1.02,.62),V(.50,1.02,.62)]","[V(-.56,.98,.66),V(.56,.98,.66)]"),
("[[0,[.05,2.95,2.55],[.02,.0,.12],{f:41,r:.04}],[1.75,[.05,2.75,2.75],[.02,.05,.10],{f:41}]","[[0,[.08,3.05,3.35],[.02,.42,-.20],{f:43,r:.04}],[1.75,[.05,2.85,3.45],[.02,.46,-.22],{f:43}]"),
])

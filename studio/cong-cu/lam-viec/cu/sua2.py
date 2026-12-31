f='scenes/khoanh-do.js'; s=open(f).read(); L=s.split('\n')
a=next(i for i,l in enumerate(L) if l.startswith('export const film')); H=[i for i in range(a,len(L)) if L[i].startswith(' { dur:')]; assert len(H)==48
seg=[]; 
for n,i in enumerate(H):
    e=i+1
    while e<len(L) and not L[e].startswith((' { dur:',' // ====',']};')): e+=1
    seg.append((i,e))
def E(n,*ps):
    i,e=seg[n-1]; t='\n'.join(L[i:e])
    for p,q in ps: assert p in t,(n,p); t=t.replace(p,q)
    k=t.split('\n'); assert len(k)==e-i; L[i:e]=k

E(5,("const z=4.7-","const z=5.2-"),("-.34,2.02,.10","-.30,2.02,.10"),("'CỐC!',.36,","'CỐC!',.32,"))
E(17,("[[.40,Yl+.85,zl+.42],[.35,Yl,zl-.02]]","[[.36,Yl+1.30,zl+.60],[.20,Yl,zl+.02]]"))
E(19,(".add(V(-.035,.40,.10))",".add(V(-.045,.42,.24))"))
E(21,("h.position.y=-.52-.8*(1-q)","h.position.y=-.70-.8*(1-q)"))
E(22,("const g=tayMa(); ","const g=tayMa(); { const A=g.children[0],f=x=>x.traverse(q=>{ if(q.isMesh&&q.material.isMeshStandardMaterial)q.material.color.set(x===A?'#6f95bd':'#e0a078'); }); g.children.forEach((x,i)=>{ if(i){ x.traverse(q=>{ if(q.isMesh&&q.material.color&&q.material.isMeshStandardMaterial)q.material=q.material.clone(); }); } }); g.children.forEach(f); } "))
E(30,("[[-.25,1.35,5.8],[.0,1.25,0]],[[.05,1.50,4.7],[-.02,1.38,0]]","[[-.25,1.40,6.8],[-.04,1.35,0]],[[.05,1.50,5.8],[-.06,1.42,0]]"))
E(32,("[[-.55,.70,z+4.0],[0,1.15,z]]","[[-.55,.95,z+4.9],[0,1.48,z]]"))
E(38,("sang:.9","sang:.42"),("bloom:.1","bloom:.03"))
E(37,("bloom:.15","bloom:.06"))
E(39,("const u=ti(t,m[1]-.05,.3);","const u=ti(t,m[1]-.05,.3),YL=.72+.30*u;"),("L.position.set(0,.92+.72*u,.62)","L.position.set(0,YL,.62)"),("[V(-.26,.92+.72*u-.55,.62),V(.26,.92+.72*u-.55,.62)]","[V(-.27,YL-.45+(q?K[0].position.y:0),.60),V(.27,YL-.45+(q?K[0].position.y:0),.60)]"))
E(40,("bloom:.25","bloom:.10"))
i,e=seg[40]; x=seg[4]; t='\n'.join(L[x[0]:x[1]]); q=[("cap:['Cốc! Cốc! Cốc!']","cap:['Cốc!','Cốc!','Cốc!']"),("cua:0,sang:1.1","dem:false,cua:0,sang:.95"),("[[-.10,.11],[.07,.11],[.27,.045]]","[[-.38,.075],[-.27,.075],[-.14,.09],[-.02,.09],[.10,.07],[.19,.07],[.30,.085],[.40,.085]]"),("G=[m[0]+.04,m[0]+.56,m[0]+.95]","G=m.map(q=>q+.04)"),("dur:2,","dur:3,")]
for a_,b_ in q:
    assert a_ in t,a_; t=t.replace(a_,b_)
L[i:e]=[t]+['']*(e-i-1)
E(44,("[[0,1.85,7.0],[0,1.62,-.4]]","[[0,1.80,6.5],[0,1.72,-.4]]"))
E(46,("[[0,1.55,6.0],[0,1.50,0]]","[[0,1.60,5.8],[0,1.62,0]]"))
E(47,("nen(c,0,t,mix2([[-.10,1.55,2.6],[.25,1.10,-1.42]],[[.05,1.45,4.5],[0,1.32,0]],ti(t,m[1]-.65,.9)),null,{mo:.5});","if(t<m[1]-.40)nen(c,k*2,t,[[.40,1.22,.45],[G.x-.12,G.y+.18,-1.42]],[[.46,1.18,.15],[G.x-.08,G.y+.12,-1.42]],{mo:.3}); else nen(c,k,t,[[-.15,1.45,4.9],[0,1.32,0]],[[.05,1.45,4.2],[0,1.36,0]],{mo:.5});"),("bloom:.15","bloom:.06"))
s='\n'.join(l for l in L if l!='')
assert s.count("PlaneGeometry(.052,.034)")==1; s=s.replace("PlaneGeometry(.052,.034)","PlaneGeometry(.074,.048)")
open(f,'w').write(s)

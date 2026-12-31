s=open('scenes/soi-cai-nut.js').read()
a=s.index(" { build(sc,c){ const S=Q.long(sc,m,{lo:[0,1.2]});"); b=s.index("\n",a)
mk=lambda ex:" { build(sc,c){ const S=Q.long(sc,m,{lo:[0,1.2]"+ex[0]+"}); "+ex[1]+" const K=may(c,[0,2.0,5.2],[0,.0,.6],40); return t=>K(t); } },\n"
h=s[:s.index("export const film=")]
open('scenes/thu.js','w').write(h+"export const film={ v3:1,v4:1, shots:[\n"+mk(("",""))+mk((",vung:0",""))+mk((",vung:0","sc.traverse(q=>{ if(q.userData.laDat){ q.castShadow=false; } });"))+mk((",vung:0","sc.traverse(q=>{ if(q.userData.laDat){ q.visible=false; } });"))+"].map(s=>({dur:1,net:0,bloom:.12,...s})) };")

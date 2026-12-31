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
E(1,("const l=pl(sc,'#ffc890',0,16,0,5,-3);","const l=pl(sc,'#ffc890',0,16,0,5,-3); pl(sc,'#ffdcb0',9,9,.4,2.8,4.6);"))
E(2,("4.9-.55*q],[x,1.72,0]","6.3-.7*q],[x,1.92,0]"),("[.25,-.25,0][i]*(1-q),1.55","[.25,-.25,0][i]*(1-q),1.75"))
E(3,("[[.05,-3.6,17,-36,PH[0],6],[.22,3.8,18.5,-36,PH[1],6.4],[.55,0,22,-38,PH[3],7.5],[.95,-5.4,20,-36,PH[2],5.6],[1.15,5.0,14.5,-34,PH[4],5.4],[1.5,-1.4,15.5,-36,PH[5],6],[1.9,2.6,21,-36,PH[2],6],[2.2,-3.4,18,-36,PH[1],6]]","[[.02,-3.2,13,-36,PH[0],6.4],[.16,3.4,14.5,-36,PH[1],6.8],[.45,0,18.5,-38,PH[3],7.5],[.75,-4.4,17.5,-36,PH[2],6],[.95,4.6,12,-34,PH[4],6],[1.2,-1.2,14,-36,PH[5],6.6],[1.5,3.0,18.5,-36,PH[2],6.4],[1.75,-3.6,14.5,-36,PH[1],6.6],[2.0,1.6,16,-36,PH[3],7]]"))
E(5,("return (t,k,m)=>{","const N_=[['CỐC!',-.34,2.02,.10,'#d62f2a'],['CỐC!',.36,1.86,-.10,'#e07a10'],['CỐC!',0,2.32,.04,'#1f7a4a']].map(([s,x,y,r,mau])=>[no(sc,s,mau),x,y,r]); return (t,k,m)=>{"),("const z=2.8-.55*(t>G[1]-.05?1:0)-.55*(t>G[2]-.05?1:0);","const z=4.7-.35*(t>G[1]-.05?1:0)-.35*(t>G[2]-.05?1:0); N_.forEach(([f,x,y,r],i)=>{ const g=f(ti(t,G[i]-.02,.12)*(1+.12*dam(t,G[i]))); g.position.set(x,y,-1.05+.06*i); g.rotation.z=r; });"),("[[.12,1.30,z],[0,1.32-.10*(2.8-z),-1.5]]","[[.10,1.35,z],[0,1.48,-1.5]]"))
E(6,("l.intensity=4*q","l.intensity=1.2*q"),("bloom:.2","bloom:.08"))
E(7,("[[1.0,1.75,2.9],[p.x-.36,p.y-.42,p.z]]","[[.85,1.70,3.5],[p.x-.40,p.y-.40,p.z]]"))
E(9,("[[-2.7,-3.0,.45,4],[2.8,-5.4,-.4,7],[-2.8,-8.6,.4,9]]","[[-4.3,-4.0,.5,4],[4.4,-6.4,-.5,7],[-4.4,-9.6,.45,9]]"))
E(11,("pl(sc,'#ffd6a0',9,6,0,2.6,1.2)","pl(sc,'#ffd6a0',7,9,.3,3.6,3.6)"),("[[.35,3.7,5.6],[0,.95,-.3]],[[-.10,2.9,5.6],[0,1.15,-.3]]","[[.35,3.6,5.9],[0,1.25,-.3]],[[-.10,2.7,5.7],[0,1.45,-.3]]"))
E(12,("[.42,y(0,0)+2.72+","[.30,y(0,0)+2.74+") if False else ("b.position.set(.42,y(0,0)+2.72","b.position.set(.30,y(0,0)+2.74"),("[[.10,1.45,5.2],[.02,1.80,0]],[[0,1.55,4.7],[.06,1.88,0]]","[[.10,1.60,6.3],[.0,2.02,0]],[[0,1.70,5.8],[.02,2.06,0]]"))
E(13,("b.position.set(.52,y(0,0)+2.86","b.position.set(.30,y(0,0)+2.90"),("[[-.25,1.45,4.9],[-.02,1.85,0]],[[.05,1.60,5.0],[.08,1.95,0]]","[[-.20,1.55,5.8],[-.05,1.95,0]],[[.05,1.75,6.0],[.02,2.14,0]]"))
E(14,("b.position.set(.50,y(0,0)+2.80","b.position.set(.30,y(0,0)+2.78"),("[[.35,1.45,5.0],[0,1.85,0]],[[.05,1.55,4.7],[.06,1.90,0]]","[[.35,1.55,6.0],[0,2.00,0]],[[.05,1.70,5.8],[.02,2.08,0]]"))
E(15,("-1.05,2.62,0]","-.74,2.52,0]"),("-.12,3.02,2]","-.02,2.92,2]"),(".95,2.66,3]",".74,2.55,3]"),("pl(sc,'#ffd6a0',8,6,0,2.6,1.2)","pl(sc,'#ffd6a0',7,9,.3,3.6,3.6)"),("[[.25,2.1,6.0],[0,1.62,-.4]],[[-.15,2.0,5.4],[0,1.66,-.4]]","[[.25,2.1,7.0],[0,1.85,-.2]],[[-.15,2.0,6.5],[0,1.88,-.2]]"))
E(17,("'#ffc888',10,4","'#ffd8a8',2.6,4"),("'#9fc0ff',6,9","'#9fc0ff',2.5,9"),("bloom:.12","bloom:.04"))
E(19,("loc(h,.13,1.52,.58)]:i===2","loc(h,.20,1.36,.66)]:i===2"),("const p=loc(h,.13,1.52,.58); KL.position.copy(p).add(V(-.03,.33,.02)); KL.rotation.set(-.05,0,.10);","const p=loc(h,.20,1.36,.66); KL.position.copy(p).add(V(-.035,.40,.10)); KL.rotation.set(-.05,0,.10);"))
E(20,("return (t,k,m)=>{","const lt=pl(sc,'#ffd8b0',7,7,0,3.0,4); return (t,k,m)=>{ lt.position.z=3.6-t*.85;"))
E(21,("for(const x of[-.27,.27])B(sc,.05,2.2,.05,'#1c1210',x,1.4,2.2);","pl(sc,'#9fbcff',5,4,.3,2.1,4.0);"),("'#1c1210'","'#5a3a26'"))
E(22,("pl(sc,'#ffb060',7,4,.6,1.6,.9)","pl(sc,'#ffd0a0',1.2,4,.6,1.8,.9)"),("sang:.95","sang:.80"),("bloom:.12","bloom:.03"))
E(23,("l.intensity=9+1.5*Math.sin(t*12)+5*e","l.intensity=2.4+.4*Math.sin(t*12)+1.2*e"),("bloom:.12","bloom:.04"))
E(27,("loc:KE, ",""))
E(28,("pl(sc,'#ffc890',4,5,-.3,1.8,1.6)","pl(sc,'#ffc890',2.6,3,-.7,1.8,1.4)"))
s='\n'.join(L)
i=s.index('// ---- KÍNH LÚP'); s=s[:i]+"""// ---- CHỮ NỔ kiểu truyện tranh
const no=(sc,s,mau)=>{ const cv=document.createElement('canvas'); cv.width=640; cv.height=448; const X=cv.getContext('2d'); for(const [k,c] of[[1,'#20140f'],[.93,'#ffd94a'],[.78,'#fff8e2']]){ X.fillStyle=c; X.beginPath(); for(let i=0;i<28;i++){ const a=i/28*TAU,r=(i%2?.72:1)*k*(1+.06*Math.sin(i*2.7)); X.lineTo(320+Math.cos(a)*300*r,224+Math.sin(a)*205*r); } X.closePath(); X.fill(); } X.textAlign='center'; X.textBaseline='middle'; X.lineJoin='round'; X.font='800 150px Ttl'; X.strokeStyle='#20140f'; X.lineWidth=26; X.strokeText(s,320,232); X.fillStyle=mau; X.fillText(s,320,232); const t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.SRGBColorSpace; const m=new THREE.Mesh(new THREE.PlaneGeometry(.92,.644),new THREE.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,fog:false,color:'#eeeeee'})); m.renderOrder=9; m.visible=false; sc.add(m); return k=>{ m.visible=k>.02; m.scale.setScalar(Math.max(.01,k*(1+.25*Math.sin(Math.min(1,k)*Math.PI)))); return m; }; };
"""+s[i:]
def r(p,q):
    global s
    assert s.count(p)==1,p; s=s.replace(p,q)
r("size:.95,map:tx","size:1.5,map:tx"); r("const mayNghi=(sc,ve,w=1.3,h=.95,duoi=1)","const mayNghi=(sc,ve,w=1.12,h=.82,duoi=1)")
r("m('#2a2620',4),vien=m('#5d5a36',2)","m('#453a2a',4),vien=m('#77734a',2)"); r("d(.078,.120,0,-.055); d(.062,.066,0,.105);","d(.066,.104,0,-.045); d(.054,.056,0,.088);")
open(f,'w').write(s)

const m5=(sc,t,x=0,z=0,ry=0)=>{ const h=moi5(t); h.scale.setScalar(KHO5[t].s*.84); h.position.set(x,0,z); h.rotation.y=ry; sc.add(h); return K0(chan(sc,h,.38*KHO5[t].s)); };
A_.length=0; const T4=Object.keys(KHO5);
A_.push({fov:30,build(sc,c){ NEN(sc); return G5_(sc,c,T4.slice(0,4).map((k,i)=>[m5(sc,k,-1.38+i*.95,0,.2-.13*i),{mood:['happy','calm','happy','joy'][i],mouth:'smile',pose:['idle','hip','idle','wave'][i],seed:i}]),[0,1.35,7.4],[0,1.08,0]); }});
A_.push({fov:30,build(sc,c){ NEN(sc); return G5_(sc,c,T4.slice(4).map((k,i)=>[m5(sc,k,-1.38+i*.92,0,.2-.13*i),{mood:['happy','shock','ranh','ranh'][i],mouth:['smile','open','flat','smile'][i],level:i==1?.6:0,pose:['idle','up','idle','hip'][i],seed:i+4}]),[0,1.35,7.4],[0,1.08,0]); }});

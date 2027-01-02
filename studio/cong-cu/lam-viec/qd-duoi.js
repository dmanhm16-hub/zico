const TRONG={net:0,build(sc,c){ sc.background=new THREE.Color('#345'); return t=>datMay(c,t,[0,1,5],[0,1,0],{fov:40,tay:0,mo:0}); }};
const SHOTS=net2(45).map(i=>Z[i+1]||{...TRONG});
export const film={ v3:1, v4:1, v5:1, vignette:.12, ten(r,sh,o){ const D_={ten:'ÔNG ĐỢI',mau:'#9fe0c4'},S_={ten:'BÀ SEN',mau:'#d8b4ff'}; return {T:{ten:'TÈO',mau:'#ffd42e'},AH:{ten:'ANH HAI',mau:'#8fc2ff'},OD:D_,OD2:D_,BS:S_,BS2:S_,F:{ten:'VỊT',mau:'#ffb84a'}}[r.v]||null; }, shots:SHOTS };
film.shots.forEach((s,i)=>{ const g=GIONG[i]; s.net??=1; s.bloom??=.09; s.dur=g.dur; s.at=g.loi.length?g.loi.map(r=>[r.a,r.b]):undefined; s.loi=g.loi; });
film.shots.forEach((s,i)=>{ const B=s.build,W=s.ve; s.build=(...a)=>{ CUR37=i+1; const f=B(...a); return t=>{ CUR37=i+1; return f(t); }; }; if(W)s.ve=(...a)=>{ CUR37=i+1; return W(...a); }; });

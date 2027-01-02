/** đèn mặt (PointLight decay 1) nhân thêm bao nhiêu theo cảnh */
const SANG38={20:1.0,30:1.0};
const TRONG={net:0,build(sc,c){ sc.background=new THREE.Color('#345'); return t=>datMay(c,t,[0,1,5],[0,1,0],{fov:40,tay:0,mo:0}); }};
const SHOTS=net2(45).map(i=>Z[i+1]||{...TRONG});
export const film={ v3:1, v4:1, v5:1, vignette:.12, ten(r,sh,o){ const U_={ten:'ÔNG THỨC',mau:'#9fc4ff'},S_={ten:'ÔNG SÁNG',mau:'#ffe0a8'},C_={ten:'CHỚP',mau:'#8fe4ff'}; return {T:{ten:'TÈO',mau:'#ffd42e'},S:{ten:'ÔNG SÁU',mau:'#ffb27a'},UT:U_,UT2:U_,SG:S_,SG2:S_,CH:C_,CH2:C_,F:{ten:'VỊT',mau:'#ffb84a'}}[r.v]||null; }, shots:SHOTS };
film.shots.forEach((s,i)=>{ const g=GIONG[i]; s.net??=1; s.bloom??=.12; s.dur=g.dur; s.at=g.loi.length?g.loi.map(r=>[r.a,r.b]):undefined; s.loi=g.loi; });
film.shots.forEach((s,i)=>{ const B=s.build,W=s.ve; s.build=(...a)=>{ CUR38=i+1; const f=B(...a),k=SANG38[i+1]??1.5; a[0].traverse(q=>{ if(q.isPointLight&&q.decay===1)q.color.multiplyScalar(k); }); return t=>{ CUR38=i+1; return f(t); }; }; if(W)s.ve=(...a)=>{ CUR38=i+1; return W(...a); }; });

/** đèn mặt (PointLight decay 1) nhân thêm bao nhiêu theo cảnh */
const SANG39={};
const TRONG={net:0,build(sc,c){ sc.background=new THREE.Color('#345'); return t=>datMay(c,t,[0,1,5],[0,1,0],{fov:40,tay:0,mo:0}); }};
const SHOTS=net2(45).map(i=>Z[i+1]||{...TRONG});
export const film={ v3:1, v4:1, v5:1, vignette:.12, ten(r,sh,o){ const M_={ten:'CÔ MÂY',mau:'#ffd76a'},S_={ten:'SÍN',mau:'#8fe0ff'}; return {T:{ten:'TÈO',mau:'#ffd42e'},S:{ten:'ANH HAI',mau:'#9fd0ff'},CN2:{ten:'CHÚ NĂM',mau:'#a8e0ff'},MY:M_,MY2:M_,SI:S_,SI2:S_,PA:{ten:'PÁO',mau:'#ffb27a'},NM:{ten:CUR39===26?'MÂY LÚC NHỎ':'MẨY',mau:'#ffa8cc'},TU:{ten:'TỦA',mau:'#9fe8a0'},LE:{ten:'LỀNH',mau:'#d0b8ff'},F:{ten:'VỊT',mau:'#ffb84a'}}[r.v]||null; }, shots:SHOTS };
film.shots.forEach((s,i)=>{ const g=GIONG[i]; s.net??=1; s.bloom??=.12; s.dur=g.dur; s.at=g.loi.length?g.loi.map(r=>[r.a,r.b]):undefined; s.loi=g.loi; });
film.shots.forEach((s,i)=>{ const B=s.build,W=s.ve; s.build=(...a)=>{ CUR39=i+1; const f=B(...a),k=SANG39[i+1]??1.5; a[0].traverse(q=>{ if(q.isPointLight&&q.decay===1)q.color.multiplyScalar(k); }); return t=>{ CUR39=i+1; return f(t); }; }; if(W)s.ve=(...a)=>{ CUR39=i+1; return W(...a); }; });

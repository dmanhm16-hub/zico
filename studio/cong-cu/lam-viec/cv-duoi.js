const TRONG={net:0,build(sc,c){ sc.background=new THREE.Color('#345'); return t=>datMay(c,t,[0,1,5],[0,1,0],{fov:40,tay:0,mo:0}); }};
const SHOTS=net2(45).map(i=>Z[i+1]||TRONG);
export const film={ v3:1, v4:1, v5:1, vignette:.12, ten(r){ return {T:{ten:'TÈO',mau:'#ffd42e'},B:{ten:'BÀ TƯ',mau:'#ff9ecb'},S:{ten:'ÔNG SÁU',mau:'#8fe0a0'},I:{ten:r.s.includes('BÁNH')?'NA':'BI',mau:r.s.includes('BÁNH')?'#ffb0d8':'#9fe8ff'},AH:{ten:'ANH HAI',mau:'#8fc2ff'},TM:{ten:'TÍ MẬP',mau:'#8fd8ff'},CL:{ten:'CHỊ LÀNH',mau:'#ffb3c4'},A8:{ten:'ANH TÁM',mau:'#ffc27a'},F:{ten:'VỊT',mau:'#ffb84a'}}[r.v]||null; }, shots:SHOTS };
film.shots.forEach((s,i)=>{ const g=GIONG[i]; s.net??=1; s.bloom??=.09; s.dur=g.dur; s.at=g.loi.length?g.loi.map(r=>[r.a,r.b]):undefined; s.loi=g.loi; });

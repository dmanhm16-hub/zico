const TRONG={fov:40,net:0,build(sc,c){ sc.background=new THREE.Color('#345'); return t=>datMay(c,t,[0,1,5],[0,1,0],{fov:40,tay:0,mo:0}); }};
const SHOTS=net2(44).map(i=>Z[i+1]||TRONG);
export const film={ v3:1, v4:1, vignette:.14, ten(r){ return {T:{ten:'TÈO',mau:'#ffd42e'},B:{ten:'BÀ TƯ',mau:'#ff9ecb'},P:{ten:'MÁ',mau:'#ff9ecb'},P2:{ten:'MÁ TÈO',mau:'#ffc1e0'},X:{ten:'VỊT',mau:'#ffb84a'},S:{ten:'ÔNG SÁU',mau:'#8fe0a0'},I:{ten:'BI',mau:'#8fd8ff'},DT:{ten:'ĐẠI TƯỚNG',mau:'#ff9a5a'},TP:{ten:'TÉP',mau:'#ffe08a'},F:{ten:'VỊT',mau:'#ffb84a'}}[r.v]||null; }, shots:SHOTS };
film.shots.forEach((s,i)=>{ const g=GIONG[i]; s.net??=1; s.bloom??=.13; s.dur=g.dur; s.at=g.loi.length?g.loi.map(r=>[r.a,r.b]):undefined; s.loi=i===27?g.loi.slice(0,2):g.loi; if(i===27&&s.at)s.at=s.at.slice(0,2); });

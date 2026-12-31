export const film={ v3:1, v4:1, vignette:.14, ten(r){ return {T:{ten:'TÈO',mau:'#ffd42e'},B:{ten:'BÀ TƯ',mau:'#ff9ecb'},S:{ten:'ÔNG SÁU',mau:'#8fe0a0'},I:{ten:'BI',mau:'#8fd8ff'},D:{ten:'CUỘI',mau:'#cdbcff'},F:{ten:'VỊT',mau:'#ffb84a'}}[r.v]||null; }, shots:SHOTS };
const NANG_={};
film.shots.forEach((s,i)=>{ const q=NANG_[i+1]; if(q){ const cu=s.ve; s.ve=(x,o)=>{ cu?.(x,o); Q.thanhNang(x,o,q[0]+(q[1]-q[0])*o.t/GIONG[i].dur,1); }; } });
film.shots.forEach((s,i)=>{ const g=GIONG[i]; s.net??=1; s.bloom??=.13; s.dur=g.dur; s.at=g.loi.length?g.loi.map(r=>[r.a,r.b]):undefined; s.loi=g.loi; });
export { SG, TR, teo, batu, ong, bi, vt, cuoi, chu, sfx, vui, KG, MT, DEMX };

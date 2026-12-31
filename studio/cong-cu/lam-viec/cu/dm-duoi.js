export const film={ v3:1, vignette:.14, ten(r){ return {T:{ten:'TÈO',mau:'#ffd42e'},B:{ten:'BÀ TƯ',mau:'#ff9ecb'},S:{ten:'ÔNG SÁU',mau:'#8fe0a0'},I:{ten:'BI',mau:'#8fd8ff'},R:{ten:'CON GÀ',mau:'#ffb27a'},L:{ten:'NGÀY MAI',mau:'#ff9a8a'}}[r.v]||null; }, shots:SHOTS };
film.shots.forEach((s,i)=>{ const g=GIONG[i]; s.net??=1; s.bloom??=.16; s.dur=g.dur; s.at=g.loi.length?g.loi.map(r=>[r.a,r.b]):undefined; s.loi=g.loi; });
export { XOM, teo, ong, bi, batu, vt, gaRom, cotLich, te, TE };   // cho ảnh bìa

export const film={ v3:1, v4:1, vignette:.14, ten(r){ return {T:{ten:'TÈO',mau:'#ffd42e'},B:{ten:'BÀ TƯ',mau:'#ff9ecb'},S:{ten:'ÔNG SÁU',mau:'#8fe0a0'},I:{ten:'BI',mau:'#8fd8ff'},Y:{ten:'CÔ BẢY',mau:'#d9b0ff'}}[r.v]||null; }, shots:SHOTS };
film.shots.forEach((s,i)=>{ const g=GIONG[i]; s.net??=1; s.bloom??=.13; s.dur=g.dur; s.at=g.loi.length?g.loi.map(r=>[r.a,r.b]):undefined; s.loi=g.loi; });
export { CHO, GS, HUT, TREO, SA, NHE, SEVEN, teo, ong, batu, cobay, nguOng, vit, VIT, cam, wp, len, COBAY };   // cho ảnh bìa

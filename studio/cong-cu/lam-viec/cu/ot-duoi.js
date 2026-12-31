const TRONG={fov:40,net:0,build(sc,c){ sc.background=new THREE.Color('#345'); return t=>datMay(c,t,[0,1,5],[0,1,0],{fov:40,tay:0,mo:0}); }};
const SHOTS=[...S1,...S2,...S3,S4[0],Z_[14],S4[1],S4[2],S4[3],Z_[18],S5[0],Z_[20],S5[1],S5[2],S5[3],...net2(11).map(i=>Z_[24+i]),S5[4],...net2(14).map(i=>Z_[36+i])].map(s=>s||TRONG);
export const film={ v3:1, v4:1, vignette:.14, ten(r){ return {T:{ten:'TÈO',mau:'#ffd42e'},B:{ten:'BÀ TƯ',mau:'#ff9ecb'},S:{ten:'ÔNG SÁU',mau:'#8fe0a0'},I:{ten:'BI',mau:'#8fd8ff'},D:{ten:'CUỘI',mau:'#cdbcff'},F:{ten:'VỊT',mau:'#ffb84a'}}[r.v]||null; }, shots:SHOTS };
const NANG_={};
film.shots.forEach((s,i)=>{ const q=NANG_[i+1]; if(q){ const cu=s.ve; s.ve=(x,o)=>{ cu?.(x,o); Q.thanhNang(x,o,q[0]+(q[1]-q[0])*o.t/GIONG[i].dur,1); }; } });
film.shots.forEach((s,i)=>{ const g=GIONG[i]; s.net??=1; s.bloom??=.13; s.dur=g.dur; s.at=g.loi.length?g.loi.map(r=>[r.a,r.b]):undefined; s.loi=g.loi; });


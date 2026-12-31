import numpy as np
n=np.nan
# tên, t, headW, headH, bodyW, bodyH(cằm->đáy thân), arm, hand, leg, legVis, eye, eyeGap, pupil, kiểu mắt
D=[("Ông lão",0.2,253,289,198,253,31,37,36,n,47,67,21,'n'),("Bà cụ",6.6,287,310,200,257,35,38,n,129,47,68,20,'n'),
("Bình",9.4,264,253,199,254,32,38,30,120,53,67,22,'n'),("Bình",18.6,288,342,218,271,39,n,37,135,n,n,n,'n'),
("Ông lão",18.6,267,295,193,248,32,37,36,142,49,66,20,'n'),("Bình",25.3,241,250,177,223,28,38,33,154,47,60,21,'n'),
("Trai làng",28.9,175,199,138,174,22,26,27,86,34,45,15,'n'),("Phu nón lá",28.9,168,n,130,175,22,27,27,94,n,45,n,'n'),
("Bình",54.4,218,244,163,205,28,38,26,91,52,55,13,'s'),("Bình",56.3,275,299,200,248,32,34,38,164,65,70,16,'s'),
("Bộ đội",77.3,211,n,160,205,30,32,30,n,40,56,17,'n'),("Cô nón lá",77.3,122,n,82,119,18,19,22,43,n,32,n,'n'),
("Bà cụ",85.2,405,416,272,359,38,54,51,n,66,97,29,'n'),("Bà cụ",86.3,278,300,183,228,29,37,n,n,47,64,23,'n'),
("Bà cụ",89.5,235,250,157,203,27,32,33,82,39,55,17,'n'),("Bình",96.4,364,400,261,332,45,55,45,172,81,92,29,'n'),
("Bà cụ",98.3,160,170,97,132,n,20,19,80,25,36.5,12,'n'),("Trai làng",7.6,142,163,114,139,20,22,24,n,29,37,13,'n'),
("Bà cụ",7.6,176,185,121,160,n,25,n,n,32,41,14,'n'),("Trai làng",14.2,310,366,239,301,n,47,44,n,58,80,24,'n'),
("Trai làng",16.5,180,n,139,176,25,n,n,n,36.5,49,13.5,'n'),("Cô tóc tết",16.5,122,134,89,107,16,19,n,n,22,30,10,'n')]
H=np.array([d[2] for d in D],float); g=lambda i:np.array([d[i] for d in D],float)
def r(name,v,sel=None):
    v=v[~np.isnan(v)] if sel is None else v[sel&~np.isnan(v)]
    print(f'{name:28s} n={len(v):2d} tb={v.mean():.3f} sd={v.std():.3f} min={v.min():.2f} max={v.max():.2f}')
shock=np.array([d[13]=='s' for d in D])
print(len(D)); 
r('headH/headW',g(3)/H);r('bodyW/headW',g(4)/H);r('bodyH/headW',g(5)/H);r('arm/headW',g(6)/H);r('arm/bodyW',g(6)/g(4));r('hand/headW',g(7)/H);r('hand/arm',g(7)/g(6));r('leg/headW',g(8)/H);r('leg/bodyW',g(8)/g(4));r('leg/arm',g(8)/g(6))
full=np.array([d[1] in(18.6,25.3,56.3,96.4,9.4,28.9,6.6,98.3) for d in D]); r('legVis/headW (đứng thẳng)',g(9)/H,full)
r('eye/headW thường',g(10)/H,~shock);r('eye/headW sốc',g(10)/H,shock);r('gap/headW',g(11)/H);r('pupil/eye thường',g(12)/g(10),~shock);r('pupil/eye sốc',g(12)/g(10),shock)
for who in ['Bình','Ông lão','Bà cụ','Trai làng']:
    s=np.array([d[0]==who for d in D]); print(who,'bodyW %.2f bodyH %.2f arm %.3f leg %.3f hand %.3f headH %.2f'%tuple(np.nanmean((g(i)/H)[s]) for i in(4,5,6,8,7,3)))
hw,hh=.92,.90; print('v2: headH %.2f bodyW %.2f bodyH %.2f arm %.3f hand %.3f leg %.3f legVis %.2f eye %.3f gap %.3f pupil/eye %.2f'%(hh/hw,.656/hw,.81/hw,.158/hw,.174/hw,.154/hw,.36/hw,.2/hw,.23/hw,.07/.2))

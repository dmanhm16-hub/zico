# tiếng động + nhạc tập 34 "Tầng mười ba": python3 cong-cu/lam-viec/nen34.py (chạy từ studio/)
import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,iirpeak,lfilter
SR=44100; R=np.random.default_rng(34)
D=[round(x['dur'],4) for x in json.load(open('scenes/tang-muoi-ba.giong.json'))]; n=len(D); assert n==45
p=lambda s,t:round(s+t/10,4)
E=lambda s:p(s,D[s-1]-.02)
def lap(s,a,b,st,*r):
    o=[];t=a
    while t<b: o.append([p(s,t),*r]); t+=st
    return o
RMS={}
def ghi(ten,y):   # đệm im .13 giây hai đầu vì nen.py vuốt .12 giây hai đầu mỗi lớp
    z=int(.13*SR); y=np.concatenate([np.zeros(z),y/np.abs(y).max()*.9,np.zeros(z)]); wavfile.write(f'out/giong/{ten}.wav',SR,y.astype('f4')); RMS[ten]=np.sqrt((y**2).mean())/.9
LOP=[]
def lop(ten,s,t,dinh): LOP.append([ten,p(s,round(t-.13,4)) if t>=.13 else p(s-1,round(D[s-2]-.13+t,4)) if s>1 else p(1,0),round(20*np.log10(RMS[ten]*dinh),2)])
def loc(x,k,f): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
U=lambda d:np.arange(int(d*SR))/SR
N_=lambda u:R.normal(size=len(u))
# --- CỘC gõ vách: vách rỗng nên có bụng "ộc" trầm, khô, gần
def vach(f0,xa=0):
    u=U(.30); x=N_(u); y=1.0*np.sin(2*np.pi*(f0*u+.45*(1-np.exp(-u*80))))*np.exp(-u*27)+.50*np.sin(2*np.pi*f0*2.32*u)*np.exp(-u*42)+.24*np.sin(2*np.pi*f0*4.1*u)*np.exp(-u*70)+.55*loc(x,'band',[500,2600])*np.exp(-u*150)
    return loc(y,'low',900) if xa else y
for k,f in dict(C1=196.,C2=246.9,C3=293.7,C4=392.).items(): ghi('VACH'+k,vach(f)); ghi('XA'+k,vach(f*.84,1))
# mõ nhỏ cao độ cho cửa sổ chớp và đoạn cuối
def mo(f0): u=U(.34); return np.sin(2*np.pi*(f0*u+.35*(1-np.exp(-u*90))))*np.exp(-u*24)+.55*np.sin(2*np.pi*f0*1.52*u)*np.exp(-u*34)+.5*np.sin(2*np.pi*f0*.5*u)*np.exp(-u*20)+.45*loc(N_(u),'band',[700,3600])*np.exp(-u*140)
for k,v in {'D':587.3,'E':659.3,'G':784.,'A':880.,'B':987.8}.items(): ghi('MQ'+k,mo(v))
# TING thang máy, cao dần theo tầng
def ting(f): u=U(1.5); return (np.sin(2*np.pi*f*u)+.42*np.sin(2*np.pi*f*2.0*u+.4)*np.exp(-u*3)+.22*np.sin(2*np.pi*f*2.76*u)*np.exp(-u*7)+.10*np.sin(2*np.pi*f*5.4*u)*np.exp(-u*16))*np.exp(-u*3.6)*np.minimum(1,u/.002)
for i,f in enumerate((880.,987.8,1174.7,1318.5)): ghi(f'TG{i}',ting(f))
ghi('TIT',(lambda u:np.sin(2*np.pi*1568*u)*np.minimum(1,u/.004)*np.clip((.085-u)/.02,0,1))(U(.085)))
# cửa thang trượt: gió + ray, mở .8 giây rồi khựng
def cua(d):
    u=U(d); k=u/d; x=N_(u); y=(loc(x,'band',[220,900])+.35*loc(x,'band',[1500,4200]))*np.sin(np.pi*k)**.7+.25*np.sin(2*np.pi*(118*u+14*u*k))*np.sin(np.pi*k); i=int((d-.10)*SR); z=U(.10)[:len(u)-i]; y[i:i+len(z)]+=1.3*np.sin(2*np.pi*72*z)*np.exp(-z*34); return y
ghi('CT',cua(.95)); ghi('CTn',cua(.60))
# cửa căn hộ: tay nắm lách cách rồi bản lề
def cuanha(d=.42):
    u=U(d); y=np.zeros(len(u))
    for a,g,f in((0,1,1900),(.05,.7,1300),(d*.7,.5,240)): z=u[:len(u)-int(a*SR)]; y[int(a*SR):]+=g*(np.sin(2*np.pi*f*z)*np.exp(-z*70)+.8*loc(N_(z),'band',[900,4200])*np.exp(-z*95)+.7*np.sin(2*np.pi*150*z)*np.exp(-z*40))
    return y+.10*loc(N_(u),'band',[300,1400])*np.sin(np.pi*u/d)
ghi('CN',cuanha()); ghi('CNn',cuanha(.26))
# KHỤ: ho bằng hơi, hai khoang họng, không the thé
def ho(d,f0):
    u=U(d); k=u/d; x=N_(u); src=x*np.exp(-u*17)+.55*x*np.exp(-((u-.10)/.05)**2)+.45*(2*((np.cumsum(f0*(1.25-.6*k))/SR)%1)-1)*np.exp(-u*13); y=.12*src
    for c,Q,g in((480,2.6,1.),(1050,3.5,.7),(2350,5,.35)): B,A=iirpeak(c,Q,fs=SR); y+=g*lfilter(B,A,src)
    return y*np.minimum(1,u/.006)
ghi('HO1',ho(.24,150)); ghi('HO2',ho(.28,138))
# nền phòng: thang máy ù, hành lang đèn tuýp, thành phố xa có xe lướt qua
def um(d,loai):
    u=U(d); x=N_(u)
    if loai=='thang': return 1.0*np.sin(2*np.pi*58*u)+.45*np.sin(2*np.pi*116*u+1)+.16*np.sin(2*np.pi*232*u)+.55*loc(x,'band',[90,480])*(1+.25*np.sin(2*np.pi*1.3*u))
    if loai=='hl': return .35*np.sin(2*np.pi*100*u)+.20*np.sin(2*np.pi*200*u)+.05*np.sin(2*np.pi*2400*u)+.5*loc(x,'band',[180,900])
    y=1.1*loc(x,'low',170)+.35*loc(N_(u),'band',[170,700])
    for a in np.arange(R.uniform(0,.9),d,2.3): y+=.55*loc(N_(u),'band',[240,1000])*np.exp(-((u-a)/.55)**2)
    if R.random()<.9 and d>3: a=d*.62; y+=.10*np.sin(2*np.pi*415*u)*(np.abs(u-a)<.10)+.07*np.sin(2*np.pi*415*u)*(np.abs(u-a-.28)<.07)
    return y
NEN={'thang':([1,2,5,6,17,18,44,45,42],-43.5),'hl':([8,11,16,27,28,41],-46),'tp':([4,7,9,10,12,13,14,15,33,37,43],-43)}
for loai,(S_,db) in NEN.items():
    for s in S_:
        ten=f'UM{s}'; d=D[s-1]+.10; y=um(d,loai); wavfile.write(f'out/giong/{ten}.wav',SR,(y/np.abs(y).max()*.8).astype('f4')); LOP.append([ten,float(s),db])
# --- mốc "CỘC": (cảnh, giây, to, cao độ); X = nghe bên kia vách
COC=[(12,.98,.95,'C2'),(12,1.24,.85,'C3'),(12,1.40,.95,'C2'),(14,.85,.50,'C1'),(14,1.10,.50,'C1'),(14,1.85,.85,'C2'),(14,2.04,.75,'C3'),(14,2.20,.85,'C2'),(14,2.33,.75,'C3'),(14,2.45,.85,'C4'),(14,2.57,.95,'C3'),
 (34,1.52,1.0,'C2'),(34,1.90,.85,'C3'),(34,2.05,1.0,'C2')]+[(37,round(i*2.1+a,3),g,k) for i in range(3) for a,g,k in((.82,.80,'C2'),(1.16,.68,'C3'),(1.30,.80,'C2'))]+[(43,.40,.85,'C2'),(43,.66,.75,'C3')]
for s,t,g,k in COC: lop('VACH'+k,s,t,g*(.70 if s!=37 else .62 if t<2.5 else .34))
for t,g,k in((1.50,.95,'C2'),(1.86,.80,'C3'),(2.01,.95,'C2')): lop('XA'+k,43,t,g*.60)
for s,a,g in((12,.20,.55),(12,.46,.60),(34,.52,.50),(34,.78,.55))+tuple((37,round(i*2.1+a,2),g) for i in range(3) for a,g in((.18,.42),(.44,.46))): lop('HO1' if a<.3 or a==.52 else 'HO2',s,a,g)
for s,t,i,g in((3,.48,1,.42),(30,.06,0,.40),(30,.74,1,.40),(30,1.42,2,.42),(18,.44,0,.14),(29,.10,0,.10)): lop(f'TG{i}',s,t,g)
for s in(1,45):
    for t in(.45,.95): lop('TIT',s,t,.16)
lop('CT',3,.92,.34); lop('CTn',19,.55,.24)
for t in(.14,.82,1.50): lop('CTn',30,t,.20)
lop('CN',8,.04,.42); lop('CN',16,.02,.42)
for i,t in enumerate((.10,.90)): lop('CNn',28,t,.42); lop('CNn',28,t+.60,.30)
for t,g in((1.66,.34),(1.80,.22),(1.94,.28),(2.08,.22)): lop('CNn',28,t,g)
for t in(.25,.95,1.7,2.4): lop('CNn',41,t,.12)
K={'giong':0.9,'muc':{'nhac':-21.5,'nuoc':-52,'gio':-46,'de':-38,'lui':4.2}}
K['nuoc']=[.0]*n; K['nuoc'][38]=.02; K['nuoc'][24]=.3
K['gio']=[.15]*n
for i,v in{3:.5,4:.9,15:.6,19:.8,20:.7,21:.7,22:.7,23:.5,24:.5,25:.8,26:.5,29:.8,31:.5,32:.4,33:.9,35:.4,36:.4,38:.4,39:.5,40:.4,43:.6}.items(): K['gio'][i-1]=v
K['de']=[0]*n
for i,v in{3:.5,19:.7,20:.7,21:1.0,22:.9,23:.6,24:.6,25:.8,26:.7,29:1.0,30:.3,31:.5,32:.5,33:.5,34:.2,35:.5,36:.5,38:.5,39:.6,40:.5}.items(): K['de'][i-1]=v
K['capto']=.86; K['cap']=[]
T25=[.10,1.86,3.62]
K['go']=[]
K['cop']=[[p(17,1.0),1.0],[p(17,1.5),1.0],[p(44,.50),1.0],[p(44,1.05),1.0],[p(21,1.62),1.2],[p(20,.48),.8],[p(20,.74),.9],[p(6,.02),.3],[p(6,.34),.3],[p(6,.72),.35],[p(6,1.10),.35],[p(43,2.74),.9],[p(39,.5),.35],[p(9,.05),.3],[p(13,2.6),.2]]+[[p(25,round(.25*i,2)),.28 if i%2 else .38] for i in range(21)]+[[p(29,round(.5*i,2)),.40 if i%2 else .55] for i in range(8)]
K['bop']=[[p(20,.48),.55],[p(20,.74),.65],[p(4,1.03),.8],[p(42,1.42),1.3],[p(23,2.35),.25],[p(25,T25[1]+.55),.5],[p(26,1.0),.35],[p(32,.9),.3]]
K['bum']=[[p(2,.16),.55,.8],[p(7,1.10),.6,.7],[p(1,1.87),.30,.6],[p(45,1.87),.30,.6],[p(18,1.90),.45,.7],[p(42,1.42),.35,.5]]
K['vut']=[[p(4,1.24),.9,.8],[p(5,.9),.3,.3],[p(6,1.20),.3,.5],[p(7,.05),1.0,1.0],[p(7,1.15),.5,.5],[p(8,.80),.3,.4],[p(9,.15),.7,.5],[p(10,.10),.28,.7],[p(10,.74),.28,.7],[p(10,1.25),.28,.7],[p(10,2.05),.30,.7],[p(11,1.06),.25,.5],[p(11,1.92),.25,.5],[p(11,2.76),.3,.5],[p(12,.72),.25,.5],[p(12,1.50),.3,.6],[p(15,.35),1.2,.7],[p(16,.84),.3,.6],[p(17,1.60),.4,.6],[p(18,.45),.7,.7],[p(18,1.0),.8,.5],[p(19,.35),2.2,.5],[p(21,1.16),.25,.5],[p(21,2.26),.25,.5],[p(24,.50),.2,.6],[p(24,1.06),.2,.6],[p(24,1.62),.2,.6],[p(33,1.05),2.4,.8],[p(34,1.22),.25,.4],[p(40,.62),.7,.5],[p(42,.9),.4,.5],[p(43,2.9),2.0,.4],[p(45,.15),1.4,.4],[p(1,.15),1.4,.4]]+[[p(28,round(a+.24,2)),.32,1.1] for a in(.10,.90)]+[[p(28,round(a+.24,2)),.28,.8] for a in(1.66,1.80,1.94,2.08)]
K['thoi']=[[p(3,1.0),1.4,.5],[p(33,2.0),2.2,.5]]
K['soat']=[[p(3,1.9),.5],[p(20,1.7),.6],[p(20,2.3),.4],[p(21,.2),.5],[p(27,.44),.8],[p(40,.25),.9],[p(40,.55),.5],[p(35,.15),.4],[p(35,.45),.4],[p(23,.3),.3],[p(8,.9),.3]]+[[p(37,round(t,2)),1.0] for t in(1.85,3.95,5.85)]+[[p(25,round(T25[0]+.56+.15*i,2)),.35] for i in range(5)]+lap(37,.3,6.3,1.05,.15)
K['tong']=[[p(25,round(T25[0]+.60+.13*i,2)),.28] for i in range(4)]+[[p(39,3.0),.35]]
K['ket']=[[p(2,.18),.5,240,170,.6],[p(7,1.10),.25,620,380,.6],[p(26,.14),.55,300,420,.9],[p(23,.7),.4,300,260,.35],[p(35,.9),.3,340,300,.25]]
K['buoc']=[[p(16,.34),p(16,.90),.10,.5],[p(16,.95),E(16),.115,1.1],[p(19,.0),p(19,2.1),.34,.5],[p(27,1.28),E(27),.30,.55],[p(33,.0),p(33,1.9),.15,.45],[p(41,.0),E(41),.28,.6]]+[[p(25,t),p(25,round(t+.44,2)),.16,.7] for t in T25]+[[p(25,round(t+1.18,2)),p(25,round(t+1.60,2)),.16,.6] for t in T25]
K['trongto']=[[p(22,.18),.7],[p(22,.72),.9]]
K['hut']=[[p(15,.36),.42,.35],[p(15,2.18),.42,.25],[p(23,1.2),.3,.15]]
K['keng']=[[p(11,a),.55,1318] for a in(.28,1.43,2.28)]+[[p(11,round(a+.17,2)),.5,1047] for a in(.28,1.43,2.28)]+[[p(18,1.92),.5,392],[p(3,2.4),.3,1175],[p(29,.05),.5,330],[p(22,1.9),.25,2300],[p(39,.45),.2,2200],[p(40,2.3),.25,1175]]
K['chuong']=[[p(3,2.35),.7],[p(7,1.95),.4],[p(19,2.2),.6],[p(25,3.0),.35],[p(27,.95),.4],[p(30,2.2),1.0],[p(31,3.1),.5],[p(33,2.0),.9],[p(40,2.9),.7],[p(41,.3),.6],[p(43,2.5),.4],[p(43,7.3),.8]]
K['po']=[[p(3,round(2.36+.055*i,3)),.7] for i in range(11)]+[[p(7,1.96),1.0],[p(25,T25[1]+.57),.9],[p(18,.76),.6],[p(18,.84),.6],[p(13,2.5),.3],[p(26,.9),.2]]
K['phin']=[[p(5,2.6),.25],[p(10,3.9),.3],[p(13,2.95),.3],[p(44,1.30),.6],[p(42,2.0),.6],[p(45,2.2),.3]]
K['nap']=[[p(22,1.2),.5],[p(29,1.9),.5],[p(29,3.0),.5],[p(34,2.60),.9],[p(34,3.10),.9],[p(36,.3),.7],[p(39,2.0),.4]]
K['vanh']=[[p(3,1.45),.5],[p(30,2.12),.6],[p(33,1.1),.5]]
K['cruop']=[[p(31,4.45),.3]]
# tiếng cười cả xóm sau QUẠC, cười trong thang máy lúc Tèo té
_,c=wavfile.read('out/giong/CUOI.wav'); c=c.astype('f8'); c=c if c.ndim==1 else c.mean(1); RMS['CUOI']=np.sqrt((c**2).mean())/np.abs(c).max()
LOP+=[['CUOI',p(32,1.72),round(20*np.log10(RMS['CUOI']*.34),2)],['CUOI',p(42,1.55),round(20*np.log10(RMS['CUOI']*.16),2)],['CUOI',p(33,.1),round(20*np.log10(RMS['CUOI']*.12),2)]]
# cửa sổ chớp đối đáp: cùng nhịp cộc, cộc cộc ... cộc, hoà vô bài đàn
for i in range(3):
    for a,k in zip((0,.26,.95,1.28,1.43),'GBGAB'):
        t=3.05+a+2.05*i
        if t<D[42]-.4: lop('MQ'+k,43,round(t,3),.20)
# gõ nhịp cộc theo nhạc cảnh vui cuối
for a,k in((.40,'G'),(.80,'B'),(.98,'G'),(2.0,'A'),(2.4,'B'),(2.58,'A')): lop('MQ'+k,41,a,.22)
K['lop']=[q for q in LOP if int(q[1])>=1]
for k in('phao','dan','giot','ot','mua','gam','te_nuoc','bot','xeo'): K[k]=[]
K['dango']={'v':3,'bpm':154,'swing':.57,'doan':[
 [p(1,.02),p(1,1.82),0,'ngat','ren',.55],[p(1,2.0),E(1),4,'lo','ren',.6],[p(2,.45),E(2),8,'ngat','ren',.8],[p(3,1.05),E(3),0,'lo','day',1.0],
 [4.0,E(4),0,'lo','day',.95],[5.0,E(5),8,'lo','ren',.7],[6.0,p(6,1.24),4,'ngat','ren',.8],[p(6,1.7),E(6),0,'lo','ren',.6],[7.0,p(7,1.05),8,'ngat','day',.9],[p(7,1.9),E(7),0,'ngat','ren',.8],
 [p(8,.85),E(8),0,'lo','day',.95],[9.0,E(9),4,'lo','day',.8],[10.0,p(10,2.35),8,'ngat','ren',.75],[p(10,2.5),E(10),0,'lo','am',.5],[11.0,p(11,2.95),4,'ngat','ren',.8],[p(11,3.1),E(11),0,'lo','am',.45],
 [p(12,1.85),E(12),8,'ngat','ren',.7],[13.0,p(13,2.9),0,'ngat','ren',.55],[p(14,2.62),E(14),0,'ngat','day',.95],[15.0,E(15),0,'lo','am',.6],[p(16,.02),E(16),8,'ngat','duoi',.95],[17.0,p(17,1.55),4,'ngat','ren',.8],
 [p(18,.5),p(18,1.88),0,'ngat','ren',.7],[p(18,2.0),E(18),0,'ngat','duoi',.8],[19.0,E(19),0,'lo','day',1.1],[20.0,E(20),0,'lo','day',.8],[21.0,E(21),8,'ngat','ren',.75],[p(22,1.34),E(22),0,'ngat','ren',.8],[23.0,E(23),0,'lo','am',.65],
 [24.0,p(24,4.6),4,'lo','ren',.7],[25.0,E(25),0,'lo','ren',.75],[26.0,E(26),8,'lo','am',.5],[27.0,E(27),0,'lo','day',1.0],[28.0,p(28,2.35),4,'ngat','duoi',1.05],
 [p(29,1.5),E(29),0,'lo','am',.35],[p(30,.10),p(30,2.05),8,'ngat','ren',.85],[p(30,2.12),E(30),0,'lo','day',1.1],[31.0,E(31),0,'lo','day',.85],[32.0,p(32,1.34),4,'ngat','ren',.85],[p(32,2.0),E(32),0,'lo','day',.95],[33.0,E(33),0,'lo','day',1.25],
 [34.0,p(34,1.44),8,'ngat','am',.5],[p(35,.3),E(35),0,'lo','am',.5],[36.0,E(36),8,'lo','am',.42],[37.0,E(37),0,'lo','am',.42],[38.0,E(38),0,'lo','am',.60],[39.0,E(39),8,'lo','am',.50],[40.0,E(40),0,'lo','am',.75],
 [41.0,E(41),0,'lo','day',1.25],[42.0,p(42,1.36),4,'ngat','day',.95],[p(42,2.2),E(42),0,'ngat','ren',.8],[p(43,2.35),E(43),0,'lo','am',.85],[44.0,p(44,1.42),4,'ngat','ren',.8],[p(44,1.6),E(44),0,'ngat','duoi',.9],[45.0,p(45,1.82),0,'ngat','ren',.55],[p(45,2.0),E(45),4,'lo','ren',.6]],
 'le':[[p(17,1.75),'E4 C#4',.14,.6],[p(29,1.0),'E4 C#4',.22,.45],[p(44,3.3),'E4 ^C4',.14,.7]],
 'vuot':[[p(3,2.2),'G3 B3 D4 G4 B4 D5',.07,.8],[p(19,1.9),'G3 B3 D4 G4 B4 D5',.08,.7],[p(30,2.05),'G4 B4 D5 G5',.06,.7],[p(33,1.5),'G3 B3 D4 G4 B4 D5 G5',.09,.6],[p(43,7.4),'G3 D4 G4 B4 D5 G5',.12,.5]]}
json.dump(K,open('scenes/tang-muoi-ba.nen.json','w'),ensure_ascii=False,indent=0)

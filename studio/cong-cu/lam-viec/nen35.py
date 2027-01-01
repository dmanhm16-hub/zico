# tiếng động + nhạc tập 35 "Chuyến xe buýt cuối": python3 cong-cu/lam-viec/nen35.py (chạy từ studio/)
import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,iirpeak,lfilter
SR=44100; R=np.random.default_rng(35)
D=[round(x['dur'],4) for x in json.load(open('scenes/chuyen-xe-cuoi.giong.json'))]; n=len(D); assert n==45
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
def cong(y,a,z):
    i=int(a*SR); z=z[:max(0,len(y)-i)]; y[i:i+len(z)]+=z
hz=lambda m:440*2**((m-69)/12)
# --- CỬA XE: hơi nén xì ra, cánh xếp trượt, chạm "cụp" ở cuối
def xi(d,dong=0,ng=1.):
    u=U(d); k=u/d; x=N_(u); y=loc(x,'band',[1900,7200])*(np.exp(-u*9)*1.0+.22*np.exp(-u*3))*np.minimum(1,u/.006)+.55*loc(N_(u),'band',[260,900])*np.sin(np.pi*np.clip(k*1.15,0,1))**1.2+.10*np.sin(2*np.pi*np.cumsum(330*ng+60*k)/SR)*np.sin(np.pi*k)
    a=d*(.80 if dong else .70); z=U(.16); cong(y,a,(.95 if dong else .5)*(np.sin(2*np.pi*(92*z+.8*(1-np.exp(-z*50))))*np.exp(-z*30)+.45*loc(N_(z),'band',[400,1700])*np.exp(-z*60)))
    return y
ghi('XIM',xi(.72)); ghi('XID',xi(.66,1)); ghi('XIn',xi(.36,1))
# PHANH: bánh rít rất khẽ rồi xả hơi
def phanh(d):
    u=U(d); k=u/d; f=np.cumsum(1180-240*k+14*np.sin(2*np.pi*27*u))/SR; y=.12*(np.sin(2*np.pi*f)+.5*np.sin(4*np.pi*f))*np.sin(np.pi*np.clip(k/.55,0,1))**1.2; z=U(d*.45); cong(y,d*.52,loc(N_(z),'band',[1700,6500])*np.exp(-z*8)*np.minimum(1,z/.01)*.9); return y+.5*loc(N_(u),'low',260)*(1-k)
ghi('PH',phanh(1.1))
# MÁY XE: dầu, nổ đều; dung = nổ không tải, chay = đang chạy
def may(d,f0,f1,nho_=1.):
    u=U(d); k=u/d; q=np.cumsum(f0+(f1-f0)*k+1.2*np.sin(2*np.pi*.8*u))/SR; no=np.maximum(0,np.sin(2*np.pi*q))**6; y=1.1*np.sin(2*np.pi*q*2)+.7*np.sin(2*np.pi*q*3+.5)+.35*np.sin(2*np.pi*q*6)+1.3*loc(N_(u),'band',[70,420])*(.45+.9*no)+.22*loc(N_(u),'band',[420,1500])*(.5+.5*no)
    return y*nho_
# mưa nghe từ trong xe: lộp độp trên nóc, trầm và êm
def nocmua(d,day=150):
    u=U(d); y=.16*loc(N_(u),'band',[300,2400])
    for a in R.uniform(0,d-.04,int(d*day)): z=U(.035); f=R.uniform(420,1500); cong(y,a,R.uniform(.08,.5)**1.5*(np.sin(2*np.pi*f*z)*np.exp(-z*130)+.5*N_(z)*np.exp(-z*260)))
    return y
# bánh xe rẽ nước lướt qua
def te(d): u=U(d); k=u/d; return (loc(N_(u),'band',[500,2600])+.5*loc(N_(u),'band',[2600,7000])+.8*loc(N_(u),'low',200))*np.exp(-((k-.5)/.20)**2)
ghi('TE',te(2.0))
# cửa kiếng trượt khẽ
def kinh(d): u=U(d); k=u/d; y=(loc(N_(u),'band',[700,2600])*.5+.14*np.sin(2*np.pi*np.cumsum(480+160*k)/SR)*(1+.6*np.sin(2*np.pi*34*u)))*np.sin(np.pi*k)**.6; z=U(.08); cong(y,d-.09,.5*np.sin(2*np.pi*310*z)*np.exp(-z*55)); return y
ghi('KI',kinh(.52))
# cổ vịt kéo căng: cao su miết, cao dần rồi BỰT
def cang(d): u=U(d); k=u/d; q=np.cumsum(230+520*k**1.8+30*np.sin(2*np.pi*13*u))/SR; w=2*(q%1)-1; return loc(w,'band',[350,2600])*(.25+.75*k)*(1+.5*np.sin(2*np.pi*(17+20*k)*u))*np.minimum(1,u/.05)*np.clip((d-u)/.01,0,1)
ghi('CANG',cang(.92))
def but(): u=U(.34); return np.sin(2*np.pi*(150*u+3.2*(1-np.exp(-u*40))))*np.exp(-u*17)+.8*loc(N_(u),'band',[900,5200])*np.exp(-u*70)+.5*np.sin(2*np.pi*np.cumsum(640*np.exp(-u*5))/SR)*np.exp(-u*11)
ghi('BUT',but())
# mèo Ợ: hơi trào lên họng, trầm, rung chậm
def o_(d):
    u=U(d); k=u/d; f=74+30*np.sin(np.pi*k)-18*k+5*np.sin(2*np.pi*7*u); q=np.cumsum(f*(1+.06*R.normal(size=len(u)).cumsum()/np.sqrt(np.arange(len(u))+1)*0))/SR; src=(2*(q%1)-1)*(1+.45*np.sign(np.sin(2*np.pi*q*.5)))+.35*N_(u); y=.1*src
    for c,Q,g in((430,3.2,1.),(780,4,.75),(2100,6,.22)): B,A=iirpeak(c,Q,fs=SR); y+=g*lfilter(B,A,src)
    return y*np.sin(np.pi*np.clip(k,0,1))**.45*(.55+.45*np.maximum(0,np.sin(2*np.pi*(15-5*k)*u)))
ghi('OO',o_(1.15))
# bà Tư / anh Khoa ngáy: hít vô rồi phì
def ngay(d=1.25):
    u=U(d); y=np.zeros(len(u)); z=U(d*.52); k=z/z[-1]; q=np.cumsum(62+22*k)/SR; w=(2*(q%1)-1)+.6*N_(z); cong(y,0,loc(w,'band',[170,1250])*(.25+.75*np.maximum(0,np.sin(2*np.pi*27*z))**2)*np.sin(np.pi*k)**.7)
    z=U(d*.38); k=z/z[-1]; cong(y,d*.60,.34*loc(N_(z),'band',[900,3600])*np.sin(np.pi*k)**.8); return y
ghi('NG',ngay()); ghi('NGn',ngay(.62))
# ực: nuốt nước miếng
def uc(): u=U(.30); return np.sin(2*np.pi*np.cumsum(190+360*np.sin(np.pi*np.clip(u/.16,0,1))**2)/SR)*np.exp(-((u-.09)/.055)**2)+.5*np.sin(2*np.pi*np.cumsum(420-900*u)/SR)*np.exp(-((u-.19)/.03)**2)
ghi('UC',uc())
# than nổ lách tách + thịt nướng xèo
def than(d):
    u=U(d); y=.10*loc(N_(u),'band',[2600,7800])*(.7+.3*np.sin(2*np.pi*1.1*u))+.10*loc(N_(u),'low',300)
    for a in np.sort(R.uniform(0,d-.05,int(d*9))): z=U(.03); cong(y,a,R.uniform(.15,1)**2*loc(N_(z),'band',[1200,6500])*np.exp(-z*R.uniform(160,360)))
    return y
ghi('THAN',than(3.1))
# huýt sáo: chú Năm no bụng
def huyt():
    nt=[(0,.22,79),(.24,.16,83),(.42,.34,86),(.84,.16,83),(1.02,.16,86),(1.20,.60,91)]; y=np.zeros(int(1.95*SR)); tr=None
    for a,d,m in nt:
        u=U(d); f=np.full(len(u),hz(m)); g=np.minimum(1,u/.05); f=f*(1-.045*(1-g))+(9*np.sin(2*np.pi*5.6*u)*np.clip((u-.15)/.15,0,1)); q=np.cumsum(f)/SR; cong(y,a,(np.sin(2*np.pi*q)+.05*np.sin(4*np.pi*q)+.10*loc(N_(u),'band',[1500,4200]))*np.minimum(1,u/.03)*np.clip((d-u)/.06,0,1))
    return y
ghi('HUYT',huyt())
# nốt chuông trầm dần, mỗi trạm một nốt (vibraphone êm)
def vib(f): u=U(.95); return (np.sin(2*np.pi*f*u)+.30*np.sin(2*np.pi*f*4*u)*np.exp(-u*14))*np.exp(-u*4.2)*np.minimum(1,u/.003)*(1+.12*np.sin(2*np.pi*5.5*u))
for k,m in dict(V1=78,V2=76,V3=74,V4=71,V5=69,V6=66,V7=64).items(): ghi(k,vib(hz(m)))
# đèn bật: tạch
ghi('TACH',(lambda u:(np.sin(2*np.pi*1900*u)*np.exp(-u*170)+.8*loc(N_(u),'band',[1500,6000])*np.exp(-u*260)+.5*np.sin(2*np.pi*240*u)*np.exp(-u*80)))(U(.10)))
# xe lớn quay đầu từ xa lại gần
def quay(d): u=U(d); k=u/d; return may(d,30,46)*(.16+.84*k**1.7)+.25*loc(N_(u),'band',[500,2600])*(.1+.9*k**2)
ghi('QUAY',quay(5.9)*np.clip((5.9-U(5.9))/.5,0,1))
# ---- nền từng cảnh
def um(d,loai):
    u=U(d)
    if loai=='chay': return may(d,27,28)+.55*loc(N_(u),'band',[200,1100])*(1+.3*np.sin(2*np.pi*.55*u))+.55*nocmua(d)*3
    if loai=='kho': return may(d,27,28)+.55*loc(N_(u),'band',[200,1100])*(1+.3*np.sin(2*np.pi*.55*u))
    if loai=='dung': return .8*may(d,13.5,13.5)+.9*nocmua(d)*3
    if loai=='dungkho': return .9*may(d,13.5,13.5)
    y=1.0*loc(N_(u),'low',150)+.30*loc(N_(u),'band',[150,650])+.10*np.sin(2*np.pi*100*u)           # bến khuya: thành phố ù rất xa
    return y
NEN={'chay':([5,6,8,9,10,18,29,31],-39),'ngoai':([4,38],-38.5),'dung':([1,2,3,7,19,20,24,30,43,45],-40),'dungkho':([33,34,35,36,37],-41),'ben':([11,12,13,14,15,16,17,39,40,41,42],-41)}
for loai,(S_,db) in NEN.items():
    for s in S_:
        ten=f'UX{s}'; d=D[s-1]+.10; y=um(d,{'ngoai':'kho'}.get(loai,loai)); wavfile.write(f'out/giong/{ten}.wav',SR,(y/np.abs(y).max()*.8).astype('f4')); LOP.append([ten,float(s),db])
# ---- mốc
for s,t,k,g in((1,.02,'XIM',.55),(2,.04,'XID',.62),(2,.90,'XIn',0),(19,.10,'XIM',.34),(28,.04,'XIM',.52),(33,.06,'XIM',.52),(35,.08,'XIM',.42),(12,.02,'XIM',.18)):
    if g: lop(k,s,t,g)
for i,t in enumerate((.50,1.20,1.90,2.60,3.30,4.00)): lop('XIn',7,t-.02,(.42,.30,.24,.24,.32,.36)[i]); lop(f'V{i+1}',7,t+.05,.26)
for i,t in enumerate((1.02,1.32,1.62)): lop('XIn',31,t-.02,.30); lop(f'V{i+2}',31,t+.04,.22)
for i,t in enumerate((0,.72,1.44,2.16,2.88,3.60)): lop('XIn',32,t+.02,(.38,.34,.24,.22,.22,.24)[i])
for t in(0,1.22,2.46): lop('XIn',34,t+.02,.42)
lop('PH',1,.0,.20); lop('PH',11,.40,.34); lop('PH',27,4.9,.20); lop('PH',33,.0,.0001)
lop('TE',4,.15,.34); lop('TE',4,1.5,.26); lop('TE',38,.2,.34); lop('TE',38,1.7,.24); lop('TE',26,.0,.34); lop('TE',18,.1,.10)
lop('KI',19,.72,.24); lop('KI',21,.10,.26); lop('KI',19,2.85,.16)
lop('CANG',20,.22,.26); lop('BUT',20,1.15,.62)
lop('OO',23,.94,.72); lop('UC',24,.90,.50); lop('UC',14,2.95,.10)
lop('NG',4,1.9,.10); lop('NG',8,.02,.34); lop('NG',8,2.0,.16); lop('NGn',34,1.30,.42); lop('NGn',34,1.92,.36)
lop('THAN',21,.15,.20); lop('THAN',22,.05,.18); lop('HUYT',43,.16,.24); lop('QUAY',27,.25,.30)
for s,t,g in((7,.56,.20),(7,1.26,.20),(7,1.96,.18),(7,2.66,.18),(7,3.36,.18)): lop('TACH',s,t,g)
lop('TACH',33,.30,.22); lop('TACH',39,.05,.25)
K={'giong':0.9,'muc':{'nhac':-21.5,'nuoc':-54,'gio':-47,'de':-38,'lui':4.2}}
K['nuoc']=[.0]*n; K['nuoc'][38]=.02
K['gio']=[.10]*n
for i,v in{4:.4,11:.5,12:.8,15:.8,17:.9,19:.5,25:.7,26:1.0,27:.8,28:.4,35:.5,36:.4,38:.6,42:.9,44:.5}.items(): K['gio'][i-1]=v
K['de']=[0]*n
for i,v in{11:.8,12:1.0,13:.8,14:.7,15:1.0,16:.6,17:1.0,23:.9,33:.4,35:.9,36:.7,37:.5,39:.7,40:.5,41:.8,42:1.0}.items(): K['de'][i-1]=v
K['mua']=[[1.0,E(1),.45],[2.0,E(2),.30],[3.0,E(3),.18],[4.0,E(4),.75],[7.0,E(7),.18],[19.0,E(19),.55],[20.0,E(20),.55],[21.0,E(21),.50],[22.0,E(22),.45],[24.0,E(24),.45],
 [25.0,E(25),1.5],[26.0,E(26),1.5],[27.0,E(27),1.35],[28.0,E(28),1.2],[29.0,E(29),.28],[32.0,p(32,.70),1.0],[p(32,2.9),p(32,3.58),.6],[p(32,3.62),E(32),1.0],[43.0,E(43),.28],[44.0,E(44),.75],[45.0,E(45),.45]]
# bụng réo: có khoang vang 300-1300 để loa điện thoại cũng nghe ra, không chỉ ù trầm
def bung(d,f0):
    u=U(d); k=u/d; q=np.cumsum(f0*(1+.55*np.sin(2*np.pi*(1.3*k+.08))+.28*np.sin(2*np.pi*6.5*u)))/SR; w=(2*(q%1)-1)+.15*N_(u); gl=np.maximum(0,np.sin(2*np.pi*(9+7*k)*u))**1.4; y=.5*loc(w,'band',[110,600])
    m=np.cumsum(330+260*np.sin(2*np.pi*(1.1*k+.05))+120*np.sin(2*np.pi*11*u))/SR; y+=.30*np.sin(2*np.pi*m)*gl
    for c,Q,g in((380,3,1.),(820,4,.8),(1300,5,.35)): B,A=iirpeak(c,Q,fs=SR); y+=g*lfilter(B,A,w)
    return y*(.25+.75*gl)*np.sin(np.pi*k)**.5
for i,(s_,t,d,f,g) in enumerate([(3,2.28,.30,96,.42),(3,2.60,.32,90,.46),(3,2.94,.62,80,.62),(10,.16,.32,94,.56),(10,.48,.34,88,.62),(10,.84,.95,72,.88),(13,.14,.38,92,.52),(13,.52,.50,80,.66),(29,3.22,.70,90,.20),(40,1.45,.50,104,.16),(5,.30,.26,150,.10),(5,2.62,.24,178,.12),(5,4.0,.34,128,.16),(17,4.95,.5,92,.10),(14,2.9,.45,90,.20)]): ghi(f'OT{i}',bung(d,f)); lop(f'OT{i}',s_,t,g)
K['ot']=[]
K['capto']=.86; K['cap']=[[p(8,3.0),.25,1.15],[p(24,3.45),.2,1.2]]; K['go']=[[p(9,1.4),.0,0]][:0]
K['cruop']=[[p(13,1.60),1.0]]
K['cop']=[[p(2,1.12),.35],[p(12,.20),.8],[p(14,.32),.35],[p(16,.3),.5],[p(22,3.5),.5],[p(39,.62),.8],[p(39,1.1),.9],[p(40,.92),.6],[p(40,1.62),.5],[p(40,3.95),.4],[p(41,2.0),.5],[p(43,1.55),.7],[p(36,1.0),.3],
 [p(42,.6),.35],[p(42,1.1),.3],[p(42,1.9),.35],[p(42,5.0),.35],[p(42,5.5),.3],[p(42,6.1),.3]]+[[p(22,round(.22+i*.24,2)),.45+.05*i] for i in range(5)]
K['keng']=[[p(22,round(.24+i*.24,2)),.20,(1568,1760,1976,2093,2349)[i]] for i in range(5)]+[[p(29,1.9),.22,2093],[p(40,1.10),.25,2349],[p(40,1.66),.18,2637],[p(42,1.12),.14,2349],[p(42,5.5),.14,2093],[p(36,.35),.3,1175],[p(2,1.15),.30,1175],[p(45,.9),.25,1175]]
K['bop']=[[p(9,.84),.5],[p(10,1.24),.6],[p(15,2.50),1.3],[p(7,.98),.22],[p(7,1.68),.22],[p(7,2.38),.22],[p(13,2.02),.25],[p(20,1.55),.4],[p(11,1.5),.25]]
K['bum']=[[p(15,2.50),.45,.6],[p(10,.86),.45,.8],[p(3,2.95),.28,.7],[p(11,1.3),.25,.5]]
K['vut']=[[p(2,.82),.38,.8],[p(3,.05),.4,.4],[p(8,3.05),.25,.5],[p(9,.0),.3,.8],[p(10,1.02),.28,.9],[p(13,.90),.25,.6],[p(13,1.98),.25,.5],[p(15,1.66),.7,.4],[p(18,.95),.5,.6],[p(20,1.16),.35,.8],[p(21,.10),.65,.9],[p(23,.0),.2,.5],[p(31,1.88),1.0,.8],[p(34,1.14),.28,.9],[p(35,2.64),.5,.5],[p(34,2.38),.28,.9],[p(41,.30),.25,.5],[p(41,1.2),.3,.35],[p(45,.45),.28,.5],[p(45,.72),.28,.5]]
K['thoi']=[[p(1,.3),1.4,.35],[p(19,.3),1.8,.3],[p(26,.2),3.2,.45],[p(28,.1),1.4,.3]]
K['soat']=[[p(6,.3),.5],[p(6,1.1),.4],[p(6,2.1),.4],[p(12,.25),.3],[p(14,.18),.6],[p(14,1.0),.55],[p(14,1.62),.55],[p(14,2.10),.55],[p(16,.15),.8],[p(16,.6),.8],[p(16,1.05),.7],[p(18,.25),.8],[p(18,.75),.4],[p(20,.4),.5],[p(20,.75),.5],[p(30,2.3),.6],[p(30,2.9),.4],[p(43,2.4),.7],[p(43,2.75),.5],[p(40,.3),.2]]
K['ket']=[[p(39,.15),.42,260,200,.8],[p(10,.86),.55,420,300,.35],[p(33,1.1),.3,300,240,.2]]
K['buoc']=[[p(5,0),p(5,2.3),.36,.5],[p(15,1.72),p(15,2.45),.15,.6],[p(17,.0),p(17,.55),.24,.7],[p(25,.0),E(25),.19,1.0],[p(26,.0),p(26,.75),.24,.6],[p(44,.0),p(44,1.75),.19,.9],[p(44,1.8),p(44,2.55),.30,.6],[p(21,.45),p(21,.8),.2,.3],[p(41,1.0),p(41,1.5),.2,.4]]
K['te_nuoc']=[[p(25,round(.1+.38*i,2)),.20] for i in range(10)]+[[p(44,round(.1+.38*i,2)),.18] for i in range(6)]
K['tong']=[[p(35,.9),.18],[p(35,3.6),.14],[p(37,.4),.16],[p(16,.2),.25],[p(16,.75),.2],[p(38,3.3),.08]]
K['hut']=[[p(16,.05),.5,.12]]
K['hut']=[]
K['nap']=[[p(27,4.6),.5],[p(36,3.7),.5],[p(37,.6),.55],[p(37,1.35),.45],[p(35,2.1),.4]]
K['chuong']=[[p(3,3.05),.5],[p(8,1.55),.6],[p(21,.7),.35],[p(30,2.14),.6],[p(32,3.6),.3],[p(37,4.05),.6],[p(38,.1),.5],[p(39,.1),.5],[p(42,4.9),.6],[p(45,2.95),.45]]
K['po']=[[p(8,1.50),.6],[p(13,2.72),.4],[p(24,.5),.25]]
K['phin']=[[p(9,1.5),.45],[p(10,3.5),.35],[p(20,1.62),.6],[p(23,2.05),.35],[p(41,1.1),.45],[p(34,3.2),.4]]
K['cap']+= [[p(45,1.05),.22,1.1]]
K['xeo']=[[p(21,.35),1.4,.30],[p(22,.0),1.2,.18]]
K['nhai']=[[p(30,.05),p(30,1.0),.55,12],[p(40,1.75),p(40,2.3),.7,12]]
# mèo kêu
_,c=wavfile.read('out/giong/MEO.wav'); c=c.astype('f8'); c=c if c.ndim==1 else c.mean(1); RMS['MEO']=np.sqrt((c**2).mean())/np.abs(c).max(); DM=len(c)/SR
LOP+=[['MEO',p(41,.34),round(20*np.log10(RMS['MEO']*.50),2)],['MEO',p(15,2.95),round(20*np.log10(RMS['MEO']*.22),2)]]
_,c=wavfile.read('out/giong/CUOI.wav'); c=c.astype('f8'); c=c if c.ndim==1 else c.mean(1); RMS['CUOI']=np.sqrt((c**2).mean())/np.abs(c).max()
LOP+=[['CUOI',p(s,t),round(20*np.log10(RMS['CUOI']*g),2)] for s,t,g in((38,.15,.16),(42,.30,.13),(42,4.9,.15),(34,2.95,.16))]
K['lop']=[q for q in LOP if int(q[1])>=1]
for k in('phao','dan','giot','gam','bot'): K[k]=[]
# ---- NHẠC THEO CẢNH: cảnh vui mới có ban guitar; cảnh buồn, chờ, xúc động có bản riêng (nhac_canh.py); cảnh cần nín thì im hẳn
C=lambda a,z,hop,mel=None,**q:dict(a=a,z=z,hop=hop,mel=mel,**q)
K['dango']={'v':4,'bpm':150,'swing':.57,'canhto':1.12,'doan':[
 # bí mật, tò mò, buồn cười
 [p(1,.05),p(1,2.95),0,'ngat','ren',.5],[p(2,.06),p(2,.84),4,'ngat','ren',.6],[p(2,1.15),E(2),8,'lo','ren',.75],[3.0,p(3,2.22),0,'ngat','ren',.65],[p(3,3.05),E(3),0,'ngat','day',.85],
 [5.0,E(5),8,'lo','ren',.62],[6.0,E(6),0,'lo','ren',.52],[p(8,1.45),p(8,3.0),0,'ngat','day',.82],[p(9,0),p(9,.80),4,'ngat','day',1.0],[p(10,1.55),E(10),0,'lo','ren',.7],
 [p(11,1.5),E(11),8,'lo','ren',.50],[p(13,1.0),p(13,1.52),4,'ngat','ren',.6],[p(13,2.05),E(13),0,'ngat','ren',.75],[p(15,1.74),p(15,2.45),0,'ngat','duoi',.8],[p(15,2.8),E(15),0,'lo','ren',.55],
 [18.0,E(18),0,'lo','ren',.95],[20.0,p(20,1.12),0,'ngat','duoi',1.0],[21.0,p(21,.95),0,'ngat','day',.8],[p(21,1.4),E(21),4,'lo','ren',.55],[22.0,p(22,3.7),0,'ngat','day',.80],
 [33.0,p(33,2.5),8,'ngat','ren',.55],[34.0,p(34,2.6),0,'ngat','day',.84],[p(34,3.0),E(34),8,'lo','day',.8],[38.0,E(38),0,'lo','day',.98],[p(41,0),p(41,.30),4,'ngat','ren',.6],[p(41,1.15),p(41,2.55),0,'ngat','ren',.8],
 [43.0,E(43),8,'lo','am',.50],[44.0,p(44,1.25),0,'ngat','duoi',.85],[45.0,p(45,1.1),0,'ngat','ren',.5],[p(45,1.2),E(45),4,'lo','ren',.6]],
 'canh':[
 C(4.0,E(4),'Em:2 C:2','c B3:1 E4:1 G4:1.5 E4:.5',lop={'g':1,'s':.35},muc=.72,vang=.5),                                                  # cả xe mệt
 C(7.0,E(7),'G:2 D/F#:2 Em:2 C:2',None,lop={'g':.9,'s':.5},muc=.66,len=[1,.62],vang=1.1),                                                # xe vơi dần, nhạc cũng vơi
 C(11.0,p(11,1.34),'Am:2',None,lop={'s':.6,'g':.8},muc=.6,vang=.3),                                                                      # bến khuya
 C(12.0,E(12),'G:2 D/F#:2 Em:2','p B4:1 D5:1 G5:1 F#5:1 E5:2',lop={'g':.8,'s':.35},muc=.68,vang=.25),                                    # ngồi chờ
 C(14.0,p(15,1.62),'C:2 G/B:2 Am:2 Em:2','c E4:1 G4:1 D4:2 C4:1 E4:1 B3:2',lop={'g':.8,'s':.4},muc=.74,len=[.85,1],vang=.25),              # đồ của khách, chờ tới nguội
 C(16.0,p(17,2.85),'Em:2 C:2 G:2 D/F#:2','c B3:1 E4:1 G4:2 D4:1 B3:1 A3:2',lop={'g':.9,'s':.5},muc=.84,len=[.8,1],vang=.9),            # chín chục đêm
 C(p(17,4.70),E(17),'Em:3','p E5:1 D5:1 B4:1',lop={'s':.30},muc=.66,vang=.5),                                                         # nụ cười chậm lại
 C(19.0,E(19),'Am:2 C:2 D:2','o E5:1 C5:1 G5:1 E5:1 F#5:2',lop={'h':.6,'s':.45},muc=.70,vang=.15),                                       # cửa trước chờ, cửa sau trao
 C(25.0,E(25),'Em:2 Em:2 C:2 D:2','v B4:1 E5:1 G5:1.5 F#5:.5 G5:1 E5:1 F#5:2',lop={'n':1,'s':.5,'b':.8},doi='c',muc=1.05,len=[.8,1],vang=.3), # bé Út chạy theo xe
 C(26.0,p(26,1.55),'Am:1 Em:2','c C4:1 B3:2',lop={'s':.7},muc=.85,len=[1,.35],vang=1.3),                                              # xe mất, nhạc tắt, còn mưa
 C(p(26,3.35),E(26),'Em:2','p B4:.9 E4:1.1',lop={},muc=.42,vang=1.0),                                                                # một mình
 C(p(27,2.40),E(27),'C:2 C:2 D:2','c G3:1 C4:1 E4:1 G4:1 A4:2',lop={'s':.9,'n':.45,'t':.8},muc=1.15,len=[.22,1.15],vao=.5,vang=.25),     # đèn pha quay đầu, dâng lên
 C(28.0,E(30),'G:2 D/F#:2 Em:2 C:2 G/B:2 Am:2 C:2 D:2','p B4:1 D5:1 A5:1.5 G5:.5 B5:1 G5:1 E5:2 D5:1 G5:1 C5:1 E5:1 G5:2 F#5:2',mel2='c G3:2 A3:2 G3:2 E3:2 D3:2 C4:2 E4:2 D4:2',lop={'g':.9,'s':.62,'b':.5},muc=.90,len=[1,.85],vang=1.2),  # lên đi con, nửa hộp cơm, lời hứa
 C(p(31,1.95),E(32),'Em:2 C:2 G:2 D/F#:2 C:2 D:2','v B4:1 E5:1 G5:2 B5:1 A5:1 F#5:2 E5:1 G5:1 A5:2',lop={'s':.75,'h':.45,'g':.6,'b':.5},muc=.96,len=[.65,1.1],vang=.8),  # là chú đó; mười hai năm mở cửa chờ
 C(35.0,p(35,1.60),'C:1 D:1',None,lop={'g':.9,'s':.4},muc=.55,len=[1,.6],vang=.35),                                                      # ngóng theo thói quen, rồi nín
 C(p(36,.35),E(36),'G:2 D/F#:2 Em:2','p B4:1 D5:1 F#5:1 A5:1 B5:2',lop={'p':.55},muc=.62,vang=1.1),                                       # con trễ mười hai năm
 C(p(37,1.60),p(37,3.90),'C:3','c E4:1 G4:2',lop={'s':.55},muc=.55,len=[.35,.9],vao=.5,vang=.25),                                       # nhận ra
 C(p(37,3.90),E(37),'D:2','v A5:1 D6:1',lop={'s':.9,'h':.9,'t':.5},muc=1.0,len=[.75,1.15],vang=.15),                                    # bật cười
 C(39.0,p(39,1.90),'C:1 D:1','p G4:.5 C5:.5 D5:1',lop={'g':.8,'s':.35},muc=.62,vang=.5),                                                 # rồi im cho câu hỏi của bà
 C(p(40,.90),E(40),'G:2 Em:2 C:2','v B4:1 D5:1 G5:1 F#5:.5 E5:.5 E5:2',lop={'s':.8,'g':.7,'p':.35},doi='c',muc=.95,len=[.7,1.05],vang=.35), # cơm còn nóng nè
 C(42.0,E(42),'C:2 G/B:2 Am:2 D:2 G:2','v E5:1 G5:1 D5:1 G5:1 C6:1 A5:1 B5:.5 A5:.5 F#5:1 G5:2',mel2='c C4:2 B3:2 A3:2 D4:2 G3:2',lop={'s':.8,'g':.8,'h':.45,'b':.6,'p':.4},muc=1.05,len=[.85,1.05],vang=.8),  # bàn cơm giữa bến xe
 C(p(44,1.40),E(44),'C:1.5 D:1 G:1.5','p G4:.5 C5:1 F#5:1 G5:1.5',lop={'g':.9,'s':.6},muc=.80,vang=.4)],                                  # từ từ con, chú chờ mà
 'le':[[p(9,1.5),'E4 C#4',.16,.5],[p(23,.35),'E4 C#4',.25,.5],[p(24,3.1),'E4 C#4',.18,.5]],
 'vuot':[[p(3,3.0),'G3 B3 D4 G4 B4 D5',.07,.7],[p(8,1.3),'G4 B4 D5 G5',.06,.6]]}
json.dump(K,open('scenes/chuyen-xe-cuoi.nen.json','w'),ensure_ascii=False,indent=0)

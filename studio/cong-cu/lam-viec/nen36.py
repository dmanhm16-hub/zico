# tiếng động + nhạc tập 36 "Tiệm sửa đồ chơi": python3 cong-cu/lam-viec/nen36.py (chạy từ studio/)
import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,iirpeak,lfilter
SR=44100; R=np.random.default_rng(36)
J=json.load(open('scenes/tiem-sua-do-choi.giong.json')); D=[round(x['dur'],4) for x in J]; A=lambda s,i=0:J[s-1]['loi'][i]['a']; B=lambda s,i=0:J[s-1]['loi'][i]['b']; n=len(D); assert n==45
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
# --- DÂY CÓT: lên cót "rẹt rẹt" (răng cưa thép bập), chạy cót "tạch tạch" nhỏ xíu, hết cót chậm dần
def rang(y,a,to,f=1.):
    z=U(.030); cong(y,a,to*(np.sin(2*np.pi*3100*f*z)*np.exp(-z*210)+.7*np.sin(2*np.pi*1450*f*z)*np.exp(-z*150)+.6*loc(N_(z),'band',[1500,7000])*np.exp(-z*240)))
def cot(vong=3,d=.30,ho=.10):                       # mỗi vòng vặn: một tràng răng cưa, cao dần vì dây căng
    y=np.zeros(int((vong*(d+ho)+.1)*SR))
    for i in range(vong):
        for a in np.arange(0,d,.019): rang(y,i*(d+ho)+a,(.55+.45*np.sin(np.pi*a/d))*R.uniform(.8,1.1),1+.06*i+.10*a/d)
    return y
ghi('CO1',cot(1)); ghi('CO3',cot(3)); ghi('CO5',cot(5,.16,.05))
def chay(d,f0,f1=None):                             # máy dây cót chạy: tíc tắc đều, hai bánh răng
    f1=f1 or f0; y=np.zeros(int((d+.1)*SR)); a=0; i=0
    while a<d: rang(y,a,(.55,.32,.42,.30)[i%4]*R.uniform(.85,1.1),(.86,1.02,.90,1.06)[i%4]); a+=1/(f0+(f1-f0)*a/d); i+=1
    u=U(d+.1)[:len(y)]; return y+.05*loc(N_(u),'band',[500,2400])*np.sin(np.pi*np.clip(u/d,0,1))**.3
ghi('CH2',chay(2.2,15)); ghi('CH4',chay(4.2,15)); ghi('CHA',chay(3.6,13,1.6)); ghi('CHn',chay(.6,15,4))
# xe thiếc phóng: bánh răng hú lên rồi vù qua mặt
def xe(d,q0=.72):
    u=U(d); k=u/d; f=np.cumsum(np.where(k<q0,140+560*(k/q0)**1.3,470-170*(k-q0)/(1-q0)))/SR; w=2*(f%1)-1; g=np.exp(-((k-q0)/.17)**2)+.35*np.clip(k/q0,0,1)*(k<q0)
    return (loc(w,'band',[300,4200])*.5+.9*loc(N_(u),'band',[500,5200])*g+.5*loc(N_(u),'low',260)*g)*(.25+.75*g)*np.clip((d-u)/.08,0,1)
ghi('XE',xe(.95)); ghi('XEn',xe(.62))
# trống thỏ: trống thiếc con, mặt căng, có dây sên rè nhẹ
def tr(f=215,d=.24): u=U(d); return np.sin(2*np.pi*(f*u+1.6*(1-np.exp(-u*55))))*np.exp(-u*19)+.5*np.sin(2*np.pi*f*1.59*u)*np.exp(-u*30)+.45*loc(N_(u),'band',[1400,6000])*np.exp(-u*42)+.5*loc(N_(u),'band',[600,2200])*np.exp(-u*170)
ghi('TR',tr()); ghi('TR2',tr(262)); 
def xa(y): z=loc(y,'band',[170,1500]); e=np.zeros(len(z)+int(.5*SR)); cong(e,0,z); cong(e,.11,.45*z); cong(e,.23,.25*z); return e      # nghe từ đầu kia chợ
ghi('TRX',xa(tr(200,.34)))
# xe nước đá: bánh sắt lộc cộc + đồ chơi rung lách cách
def xeda(d,lac=1):
    u=U(d); k=u/d; g=np.exp(-((k-.42)/.24)**2); y=(1.3*loc(N_(u),'low',190)+.4*loc(N_(u),'band',[190,900]))*g*(.7+.3*np.sin(2*np.pi*9*u))
    for a in np.arange(.05,d-.1,.115): z=U(.07); cong(y,a,1.5*np.exp(-((a/d-.42)/.22)**2)*R.uniform(.5,1)*(np.sin(2*np.pi*120*z)*np.exp(-z*60)+.5*loc(N_(z),'band',[400,1800])*np.exp(-z*90)))
    if lac:
        for a in R.uniform(.05,d-.15,46): z=U(.06); f=R.uniform(1300,4200); cong(y,a,.55*np.exp(-((a/d-.42)/.20)**2)*R.uniform(.2,1)*(np.sin(2*np.pi*f*z)+.5*np.sin(2*np.pi*f*1.47*z))*np.exp(-z*80))
    return y
ghi('DA',xeda(1.5))
# vặn ốc: rít kim loại nhỏ từng nhịp cổ tay
def oc(n_=3,d=.16,ng=1):
    y=np.zeros(int((n_*.24+.1)*SR))
    for i in range(n_):
        z=U(d); k=z/d; f=np.cumsum((1750+500*k*ng)*(1+.03*np.sin(2*np.pi*60*z)))/SR; cong(y,i*.24,(np.sin(2*np.pi*f)*.45+.3*np.sin(4*np.pi*f)+.5*loc(N_(z),'band',[1800,6000]))*np.sin(np.pi*k)**.8)
    return y
ghi('OC',oc()); ghi('OC1',oc(1)); ghi('OC5',oc(5,.15,-1))
# tàu lửa đồ chơi: "tu tu" và xình xịch
def tu(d=.62):
    u=U(d); y=np.zeros(len(u))
    for a,l in((0,.20),(.27,.34)):
        z=U(l); e=np.minimum(1,z/.018)*np.clip((l-z)/.05,0,1); cong(y,a,e*(np.sin(2*np.pi*698*z)+.8*np.sin(2*np.pi*880*z)+.5*np.sin(2*np.pi*1046*z)+.25*loc(N_(z),'band',[1500,5000])))
    return y
ghi('TU',tu())
def xinh(d,n_=4.4):
    y=np.zeros(int(d*SR))
    for i,a in enumerate(np.arange(0,d-.14,1/n_/2)): z=U(.13); cong(y,a,(1,.55)[i%2]*loc(N_(z),'band',[500,(3600,2400)[i%2]])*np.exp(-z*(26,34)[i%2])*np.minimum(1,z/.008))
    return y
ghi('XINH',xinh(3.6))
# ho lấn tiếng: hơi bật qua cổ họng
def khu():
    u=U(.24); q=np.cumsum(150-180*u)/SR; w=(2*(q%1)-1)*.6+N_(u); y=np.zeros(len(u))
    for c,Q,g in((520,3,1.),(1150,4,.9),(2500,5,.5)): B_,A_=iirpeak(c,Q,fs=SR); y+=g*lfilter(B_,A_,w)
    return y*np.exp(-u*17)*np.minimum(1,u/.004)
ghi('KHU',khu())
# ọp ẹp đồ thiếc rơi/khựng
def cach(): u=U(.16); return (np.sin(2*np.pi*1240*u)+.7*np.sin(2*np.pi*2310*u)+.4*np.sin(2*np.pi*3670*u))*np.exp(-u*46)+.8*loc(N_(u),'band',[900,6000])*np.exp(-u*120)
ghi('CACH',cach())
ghi('TACH',(lambda u:(np.sin(2*np.pi*1900*u)*np.exp(-u*170)+.8*loc(N_(u),'band',[1500,6000])*np.exp(-u*260)+.5*np.sin(2*np.pi*240*u)*np.exp(-u*80)))(U(.10)))
def uc(): u=U(.30); return np.sin(2*np.pi*np.cumsum(190+360*np.sin(np.pi*np.clip(u/.16,0,1))**2)/SR)*np.exp(-((u-.09)/.055)**2)+.5*np.sin(2*np.pi*np.cumsum(420-900*u)/SR)*np.exp(-((u-.19)/.03)**2)
ghi('UC',uc())
# ---- nền chợ đêm: tiếng người lao xao không rõ lời, chén dĩa, chảo xèo xa
def cho(d,dong):
    u=U(d); y=.55*loc(N_(u),'low',170)+.10*loc(N_(u),'band',[2500,7000])
    for _ in range(int(d*dong*7)):                    # từng mẩu tiếng nói mờ, mỗi người một cao độ
        l=R.uniform(.12,.34); z=U(l); f0=R.choice([125,150,190,230,260])*R.uniform(.9,1.1); q=np.cumsum(f0*(1+.12*np.sin(2*np.pi*R.uniform(2,5)*z+R.uniform(0,6))))/SR; w=(2*(q%1)-1)+.3*N_(z); c=R.uniform(420,900); cong(y,R.uniform(0,max(.01,d-l)),R.uniform(.2,1)*(loc(w,'band',[c*.75,c*1.3])+.5*loc(w,'band',[c*2.1,c*2.9]))*np.sin(np.pi*z/l)**.8*.8)
    for a in R.uniform(0,max(.01,d-.3),int(d*dong*1.1)): z=U(.25); f=R.uniform(1800,3600); cong(y,a,.16*R.uniform(.3,1)*(np.sin(2*np.pi*f*z)+.5*np.sin(2*np.pi*f*2.3*z))*np.exp(-z*22))
    return y
def khuya(d): u=U(d); return 1.0*loc(N_(u),'low',150)+.28*loc(N_(u),'band',[150,650])+.06*np.sin(2*np.pi*100*u)
NEN={'dong':([4,5,39,40],-35.5,2.2),'hem':([30,31,32],-36.5,1.9),'tiem':([1,2,3,6,7,8,9,10,11,12,13,14,15,24,25,27,29,45],-43,1.2),'xa':([16,17,18,20,21,26,33,34,36,37,38,41,43,44],-45,.7),'xua':([22,23],-42,1.5),'khuya':([19,28,35,42],-44,0)}
for loai,(S_,db,k) in NEN.items():
    for s in S_:
        ten=f'UX{s}'; d=D[s-1]+.10; y=cho(d,k) if k else khuya(d); wavfile.write(f'out/giong/{ten}.wav',SR,(y/np.abs(y).max()*.8).astype('f4')); LOP.append([ten,float(s),db])
# ---- mốc từng cảnh
lop('OC',1,.02,.20); lop('CO1',1,.50,.26); lop('XE',1,.84,.62)
lop('CO1',2,.20,.0001); lop('DA',3,.0,.62); lop('TACH',5,1.3,.0001)
lop('CACH',5,A(5)-.10+.60,.55); lop('CHn',5,A(5)-.05,.22)
lop('CO1',6,.55,.10); lop('CH2',7,.05,.34); lop('OC1',10,1.45,.10)
lop('DA',11,.0,.58); lop('KHU',11,B(11,0)-.02,.52); lop('KHU',11,B(11,0)+.48,.001)
lop('OC',14,.05,.26); lop('CO1',14,.58,.22)
for i in range(int((D[13]-.92)*5)): lop('TR' if i%2==0 else 'TR2',14,.92+i*.2,.42 if i%4==0 else .30)
for i in range(6): lop('TR' if i%2==0 else 'TR2',15,.05+i*.2,.20-.018*i)
def cham(t,T=4.6,f0=2.2): u=min(1,t/T); return f0*T*(u-u*u*.5+(u**3-u*u)*.10)
q=[round(t,3) for t in np.arange(.02,4.9,.004) if int(cham(t)*2)!=int(cham(t-.004)*2)]
for i,t in enumerate(q): lop('TR' if i%2==0 else 'TR2',16,t,max(.10,.36-.026*i))
lop('CHA',16,.9,.12)
lop('DA',21,.0,.42); lop('TACH',21,2.30,.18)
lop('OC',22,A(22,2)+.0,.10); lop('XEn',22,.4,.10)
lop('OC5',26,.45,.16); lop('OC5',26,2.0,.13); lop('OC5',26,3.6,.10)
lop('CACH',27,.46,.24)
for t,g in((.12,.20),(.74,.24),(1.30,.32),(2.0,.12),(2.6,.11),(3.2,.09),(3.8,.08),(4.4,.07)): lop('TRX',28,t,g)
lop('CO3',29,.80,.36); lop('CO5',29,2.0,.40); lop('CO5',29,2.05,.20); lop('CH2',29,2.1,.20); lop('TU',29,2.96,.48); lop('XINH',29,3.0,.16)
lop('CH4',30,.05,.30); lop('CH2',30,3.0,.20); lop('XINH',30,.9,.16); lop('TU',30,.55,.20); lop('CH2',31,.05,.30); lop('CHn',31,1.5,.12)
lop('CHn',32,.0,.34); lop('CACH',32,.50,.34)
lop('OC1',33,.25,.13); lop('OC1',33,.98,.13)
for i in range(10): lop('CHn',34,round(.62+i*.245,3),.17-.006*i); lop('CACH',34,round(1.27+i*.245,3),.07)
lop('XINH',34,2.9,.0001); lop('CHA',34,1.65,.30); lop('CACH',34,5.0,.16)
lop('TACH',35,A(35)-.16,.30)
t2=B(38)+.12
for i in range(max(1,int((D[37]-t2)*4))): lop('TR' if i%2==0 else 'TR2',38,t2+i*.25,.30)
lop('CO1',38,t2-.28,.16)
lop('XINH',39,.0,.30); lop('TU',39,.22,.36); lop('CH4',39,.0,.12)
lop('CACH',40,.10,.20); lop('CACH',40,.42,.16)
lop('TACH',41,.58,.20)
lop('CO3',44,2.05,.34); lop('CHn',44,3.0,.0001)
lop('XE',45,.18,.62); lop('CH2',45,.9,.22)
LOP[:]=[q for q in LOP if q[2]>-75]
K={'giong':0.9,'muc':{'nhac':-21.5,'nuoc':-54,'gio':-47,'de':-41,'lui':4.2}}
K['nuoc']=[.0]*n; K['nuoc'][41]=.02; K['gio']=[.06]*n
for i,v in{17:.35,18:.4,19:.8,20:.3,21:.35,28:.8,33:.4,34:.5,35:.6,36:.5,37:.5,42:.7}.items(): K['gio'][i-1]=v
K['de']=[0]*n
for i,v in{17:.4,18:.6,19:1.0,20:.6,21:.5,26:.5,28:.6,33:.3,34:.4,35:.6,36:.4,37:.5,42:1.0,43:.5}.items(): K['de'][i-1]=v
K['capto']=.86; K['cap']=[[p(7,A(7)),.5,1.1],[p(32,A(32)),.55,1.0]]
K['cop']=[[p(2,.18),.45],[p(8,1.30),.45],[p(9,.2),.2],[p(12,.5),.4],[p(15,.7),.3],[p(18,1.05),.55],[p(19,1.0),.4],[p(19,1.9),.35],[p(19,2.8),.35],[p(21,2.18),.75],[p(27,.44),1.3],[p(33,1.9),.3],[p(40,.1),.3],[p(43,2.2),.3],[p(38,1.4),.4]]
K['keng']=[[p(6,1.12),.16,2093],[p(13,.36),.10,1976],[p(13,.81),.10,2093],[p(21,2.62),.34,2349],[p(21,2.80),.20,3136],[p(25,A(25,1)),.16,2349],[p(36,.95),.12,1976],[p(41,A(41)+1.2),.14,2349],[p(45,1.1),.14,2093]]
K['bop']=[[p(5,A(5)+.50),.7],[p(27,.44),1.2],[p(38,2.9),.0]][:2]+[[p(38,t2+.55),.5],[p(38,1.30),.45],[p(42,.2),.2]]
K['bum']=[[p(27,.44),.45,.7],[p(5,A(5)+.50),.3,.5],[p(21,2.18),.25,.5],[p(40,A(40)),.3,.5]]
K['vut']=[[p(1,1.30),.35,.7],[p(2,.0),.25,.7],[p(2,A(2,1)-.05),.55,.5],[p(3,1.0),.3,.4],[p(5,.85),.3,.6],[p(5,1.0),.35,.7],[p(6,1.02),.3,.5],[p(9,.60),.2,.3],[p(9,1.33),.2,.3],[p(9,2.43),.2,.3],[p(10,.95),.25,.6],[p(13,.35),.16,.45],[p(13,.80),.16,.45],[p(13,1.30),.16,.45],[p(14,.88),.3,.7],[p(25,.48),.25,.5],[p(27,.06),.28,.6],[p(28,.30),.14,.6],[p(29,1.98),.2,.5],[p(31,1.02),.25,.6],[p(32,1.0),.3,.6],[p(38,1.1),.35,.4],[p(40,.70),.34,.9],[p(41,1.0),.3,.4],[p(41,A(41,1)+.5),.25,.4],[p(45,.60),.35,.8],[p(45,1.42),.25,.5]]
K['thoi']=[[p(17,1.6),2.6,.22],[p(19,.3),3.0,.35],[p(28,.9),2.4,.30],[p(23,4.3),1.6,.30],[p(37,1.0),2.0,.15],[p(42,.6),5.0,.25]]
K['soat']=[[p(4,.5),.35],[p(8,.3),.4],[p(8,1.6),.3],[p(8,A(8,2)-.2),.4],[p(9,.15),.35],[p(12,.3),.35],[p(15,.4),.35],[p(16,.3),.3],[p(20,1.2),.4],[p(20,A(20,1)+.3),.5],[p(20,A(20,1)+1.0),.4],[p(20,A(20,1)+1.7),.35],[p(21,3.0),.5],[p(22,.7),.35],[p(24,.4),.35],[p(26,1.0),.3],[p(26,2.4),.3],[p(32,A(32)-.9),.5],[p(35,.35),.4],[p(36,A(36)+.5),.6],[p(36,A(36,1)+.6),.5],[p(38,.5),.6],[p(38,t2+.3),.6],[p(41,.5),.4],[p(41,1.2),.45],[p(43,.5),.35],[p(19,.2),.35],[p(19,.7),.3]]
K['ket']=[[p(11,A(11,2)+1.0),.38,210,150,.7],[p(18,.55),.30,260,210,.35],[p(21,2.40),.42,330,480,.45],[p(43,1.6),.36,300,240,.5],[p(13,3.4),.2,420,500,.12]]
K['buoc']=[[p(4,.0),p(4,1.4),.33,.5],[p(4,A(4,2)),E(4),.30,.4],[p(7,.0),p(7,2.4),.24,.35],[p(9,.0),p(9,.6),.30,.4],[p(12,.1),p(12,.8),.34,.5],[p(15,.0),p(15,.5),.28,.5],[p(17,.0),p(17,.95),.40,.55],[p(23,.0),p(23,4.2),.12,.35],[p(23,4.45),p(23,4.9),.14,.0],[p(29,.12),p(29,.62),.25,.55],[p(30,.0),E(30),.20,.55],[p(31,.0),p(31,1.0),.20,.4],[p(32,1.75),E(32),.19,.8],[p(36,.0),p(36,.5),.28,.4],[p(39,.0),E(39),.23,.7],[p(43,.0),p(43,.7),.30,.35]]
K['buoc']=[q for q in K['buoc'] if q[3]>0]
K['tong']=[[p(17,2.6),.20],[p(18,1.3),.18],[p(33,2.6),.20],[p(39,1.6),.18],[p(43,2.25),.20],[p(12,.9),.0001]][:5]
K['nap']=[[p(21,2.42),.55]]; K['phin']=[[p(4,3.3),.35],[p(13,.36),.3],[p(13,.82),.3],[p(25,A(25,1)-.15),.4],[p(41,A(41)+1.25),.35],[p(45,2.1),.4]]
K['po']=[[p(13,1.34),.45],[p(28,.34),.35],[p(45,1.62),.5]]; K['chuong']=[[p(25,A(25,1)+.5),.4],[p(34,5.2),.30],[p(45,B(45,1)-.35),.6]]
K['xeo']=[[p(4,.2),2.6,.14],[p(39,.2),2.5,.10],[p(30,1.0),2.5,.08]]; K['hut']=[]; K['go']=[]; K['ot']=[]; K['cruop']=[]; K['te_nuoc']=[]; K['nhai']=[]; K['mua']=[]
_,c=wavfile.read('out/giong/CUOI.wav'); c=c.astype('f8'); c=c if c.ndim==1 else c.mean(1); RMS['CUOI']=np.sqrt((c**2).mean())/np.abs(c).max()
LOP+=[['CUOI',p(s,round(t,2)),round(20*np.log10(RMS['CUOI']*g),2)] for s,t,g in((22,.0,.14),(30,.3,.14),(30,4.1,.15),(38,t2+.35,.16),(39,.3,.20),(39,2.9,.20),(42,6.3,.13),(7,.3,.08))]
K['lop']=[q for q in LOP if int(q[1])>=1]
for k in('phao','dan','giot','gam','bot'): K[k]=[]
# ---- NHẠC THEO CẢNH (bản 4)
C=lambda a,z,hop,mel=None,**q:dict(a=a,z=z,hop=hop,mel=mel,**q)
K['dango']={'v':4,'bpm':150,'swing':.57,'canhto':1.12,'doan':[
 [p(1,.05),p(1,2.50),0,'ngat','ren',.55],[p(2,.0),p(2,.22),4,'ngat','ren',.6],[p(2,.75),E(2),8,'lo','ren',.55],[4.0,p(4,round(B(4,1)-.02,2)),0,'lo','am',.75],[p(4,round(B(4,1)+.05,2)),E(4),8,'ngat','ren',.55],
 [p(5,.0),p(5,round(A(5)+.46,2)),4,'ngat','day',.85],[p(5,round(A(5,1)+.1,2)),E(5),0,'lo','ren',.5],[6.0,E(6),8,'ngat','ren',.70],[7.0,E(7),0,'lo','day',1.0],[8.0,p(8,1.25),8,'lo','ren',.50],
 [10.0,E(10),0,'ngat','ren',.60],[p(11,1.25),E(11),8,'ngat','ren',.60],[12.0,E(12),0,'lo','ren',.60],[p(13,.05),p(13,.34),0,'ngat','ren',.55],[p(13,.48),p(13,.79),4,'ngat','ren',.55],[p(13,.95),p(13,1.28),0,'ngat','ren',.6],[p(13,1.60),E(13),8,'ngat','ren',.72],
 [p(14,.05),p(14,.60),4,'ngat','ren',.45],[p(14,.92),E(14),0,'lo','day',1.05],[15.0,E(15),8,'lo','ren',.72],
 [p(27,.48),E(27),0,'ngat','day',.95],[p(29,.05),p(29,.70),4,'ngat','ren',.55],[p(29,.76),E(29),0,'ngat','duoi',.95],[30.0,E(30),0,'lo','duoi',1.12],[31.0,p(31,1.06),8,'lo','duoi',.95],[p(31,1.9),E(31),0,'ngat','day',.70],
 [32.0,p(32,.50),4,'ngat','ren',.55],[p(32,1.06),E(32),0,'ngat','duoi',.95],[39.0,E(39),0,'lo','duoi',1.12],[40.0,p(40,.72),8,'ngat','ren',.55],[p(40,round(B(40)-.02,2)),E(40),0,'ngat','day',.8],
 [44.0,E(44),8,'lo','ren',.62],[p(45,.05),p(45,round(A(45,1)+.55,2)),0,'ngat','ren',.55]],
 'canh':[
 C(p(3,1.05),E(3),'Em:3','c E3:3',lop={'s':.35},muc=.60,len=[.5,1],vang=.3),
 C(p(8,1.35),E(8),'G:2 D/F#:2 Em:1',None,lop={'g':.8},muc=.55,len=[1,.7],vang=.4),
 C(9.0,E(9),'C:2 D:2','p E5:1 -:1 F#5:1 -:1',lop={'g':.6,'s':.25},muc=.62,vang=.6),
 C(p(16,.25),E(16),'Em:2 C:2 Am:2','c B3:1 G3:1 E4:2 C4:1 A3:1',lop={'s':.35},muc=.80,len=[.5,1],vao=.4,vang=.6),                  # mừng mà không mừng
 C(18.0,E(18),'Em:2 C:2 G:2','c B3:1 E4:1 G4:1.5 E4:.5 D4:2',lop={'g':.95,'s':.35},muc=.78,vang=.5),                                # hai người buồn
 C(19.0,E(19),'Em:2 D/F#:2 C:2 Am:2','p B4:2 A4:2 G4:2 E4:2',mel2='c E3:2 D3:2 C3:2 A2:2',lop={'s':.40},muc=.76,len=[1,.75],vang=1.0),   # mỗi đêm một nốt thấp hơn
 C(20.0,E(20),'G:2 D/F#:2 Em:2 C:2','p D5:1 B4:1 A4:2 G4:1 B4:1 G4:2',lop={'g':.7,'s':.35},muc=.66,vang=.9),                          # xoa đầu
 C(22.0,E(22),'G:2 C:2 G/B:2 D:2','o D5:1 G5:1 E5:1 G5:1 D5:1 B4:1 A4:2',mel2='p B3:2 E4:2 D4:2 F#4:2',lop={'h':.55,'g':.5,'s':.35},muc=.82,vang=.3),  # hồi xưa, ấm mà tiếc
 C(23.0,p(23,4.42),'C:2 D:2 Em:2 D:1','v G4:1 A4:1 B4:1 D5:1 E5:1 G5:1 A5:1',lop={'n':.8,'s':.7,'h':.35,'b':.6,'t':.45},muc=1.05,len=[.45,1.15],vang=.12), # lớn lên từng nấc, rồi tắt
 C(p(24,.35),E(24),'Em:2 C:2 G:2 D/F#:2','p B4:1 G4:1 E4:2 D4:1 G4:1 F#4:2',lop={},muc=.60,vang=1.0),                                     # một cây đàn
 C(25.0,E(25),'Em:2 C:1 D:1','v B4:1 E5:1 G5:1 A5:1',lop={'s':.65,'h':.5,'t':.35},muc=.86,len=[.4,1.15],vang=.35),                       # bí mật mở ra
 C(26.0,E(26),'G:2 Em:2 C:2 D:2 G:2','g D5:1 -:1 B4:1 -:1 E5:1 -:1 F#5:1 -:1 G5:2',mel2='p -:1 B4:1 -:1 G4:1 -:1 C5:1 -:1 A4:1 B4:2',lop={'s':.45},muc=.82,vang=.8), # hai cây đàn hỏi và trả lời
 C(33.0,E(33),'Em:2 C:2 G:1','c B3:1 E4:1 D4:1 C4:1 B3:1',lop={'g':.55},muc=.56,vang=.9),
 C(p(34,.3),p(34,5.05),'C:2 D/F#:2 G:2 C:2','o E5:1 G5:1 F#5:1 A5:1 B5:1 G5:1 E5:2',lop={'h':.35,'s':.35},muc=.62,len=[1,.30],vang=.5),      # dây cót chậm dần rồi im
 C(p(36,round(B(36,0)-.1,2)),E(36),'C:1 D:1 G:2','c E4:1 F#4:1 G4:2',lop={'s':.55},muc=.80,len=[.5,1],vao=.3,vang=1.1),                    # gập tấm thẻ
 C(37.0,E(37),'C:2 C:2','p E5:1.5 D5:.5 G5:2',lop={'s':.30},muc=.56,len=[1,.7],vang=.4),                                                # mỏng, treo lơ lửng
 C(p(38,round(A(38)-.30,2)),E(38),'C:1.5 D:1.5 G:2','v E5:.75 G5:.75 A5:.75 B5:.75 D6:2',mel2='c C4:1.5 D4:1.5 G4:2',lop={'s':.95,'h':.6,'b':.6,'t':.5},muc=1.08,len=[.35,1.15],vao=.3,vang=.3),  # dàn dây dâng lên
 C(41.0,E(41),'G:2 D/F#:2 C:2','p B4:1 D5:1 A4:2 G4:1 B4:1',lop={'g':.7,'s':.35},muc=.72,vang=.7),                                       # anh Hai cất máy
 C(42.0,E(42),'C:2 G/B:2 Am:2 D:2 G:2','v E5:1 G5:1 D5:1 G5:1 C6:1 A5:1 B5:.5 A5:.5 F#5:1 G5:2',mel2='c C4:2 B3:2 A3:2 D4:2 G3:2',lop={'s':.8,'p':.5,'h':.4,'b':.6},muc=1.02,len=[.8,1.08],vang=1.0), # một vòng sáng
 C(43.0,E(43),'G:2 C:2 G/B:2 D:2','p D5:1 B4:1 E5:1 G5:1 D5:1 B4:1 A4:2',lop={'g':.8,'s':.35},muc=.70,vang=.6)],
 'le':[[p(8,round(A(8,2)+.1,2)),'E4 C#4',.18,.5],[p(36,round(A(36)-.9,2)),'B3',.3,.5]],
 'vuot':[[p(6,.95),'G3 B3 D4 G4 B4',.06,.6],[p(29,2.2),'G3 B3 D4 G4 B4 D5',.06,.7]]}
json.dump(K,open('scenes/tiem-sua-do-choi.nen.json','w'),ensure_ascii=False,indent=0)

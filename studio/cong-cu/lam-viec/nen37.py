# tiếng động + nhạc tập 37 "Quầy đồ thất lạc": python3 cong-cu/lam-viec/nen37.py (chạy từ studio/)
import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,iirpeak,lfilter
SR=44100; R=np.random.default_rng(37)
J=json.load(open('scenes/quay-do-that-lac.giong.json')); D=[round(x['dur'],4) for x in J]; A=lambda s,i=0:J[s-1]['loi'][i]['a']; B=lambda s,i=0:J[s-1]['loi'][i]['b']; n=len(D); assert n==45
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

def vang(y,ds=((.13,.5),(.27,.35),(.46,.22),(.71,.12)),f=None):      # tiếng dội trong nhà ga
    z=loc(y,'band',f) if f else y; e=np.zeros(len(z)+int(.9*SR)); cong(e,0,z)
    for a,g in ds: cong(e,a,g*loc(z,'low',2600))
    return e
# --- CHUÔNG QUẦY: gõ bằng sắt, ngân hai giây, hai cao độ gần nhau nên rung
def keng(nhe=0,d=2.3):
    u=U(d); y=sum(g*np.sin(2*np.pi*f*u+p_)*np.exp(-u*k) for f,g,k,p_ in((2093,1.,1.9,0),(2101,.7,2.1,1),(4180,.45,3.2,2),(5610,.55,4.4,.5),(5638,.35,4.8,0),(8420,.30,8,1),(1046,.20,2.4,0)))
    if nhe: return loc(y*np.minimum(1,u/.004),'low',4200)
    return y*np.minimum(1,u/.0006)+1.1*loc(N_(u),'band',[2500,9000])*np.exp(-u*130)+.5*np.sin(2*np.pi*300*u)*np.exp(-u*60)
ghi('KENG',vang(keng())); ghi('KENGn',vang(keng(1)))
# --- ĐIỆU BẢY NỐT (tự soạn): sol si rê mi rê si la. Huýt sáo, ngân nga, và huýt sáo qua loa nhà ga
NOT=[67,71,74,76,74,71,69]; PH=[.5,.5,1,.5,.5,1,2]
def sao(nh=.5,cao=12,run=0,hoi=.10,not_=NOT,ph=PH):    # huýt sáo: gần sin, có hơi, luyến nhẹ giữa nốt; run = giọng già run
    L=sum(ph)*nh+.35; u=U(L); f=np.zeros(len(u)); a=np.zeros(len(u)); t0=0
    for i,(m,p_) in enumerate(zip(not_,ph)):
        l=p_*nh; z=(u>=t0)&(u<t0+l); q=u[z]-t0; f0=hz(m+cao); tr=hz((not_[i-1] if i else m-2)+cao); f[z]=f0+(tr-f0)*np.exp(-q/.028)
        b=np.minimum(1,q/.035)*np.clip((l-q)/.06,.0,1)**.6*(.80+.20*np.sin(np.pi*q/l)); a[z]=b*(1 if not run else R.uniform(.72,1)); t0+=l
    z=u>=t0; f[z]=hz(not_[-1]+cao); v=5.2+.6*np.sin(2*np.pi*.3*u); f*=1+(.006+.012*run)*np.sin(2*np.pi*np.cumsum(v)/SR)*np.clip(u/.3,0,1)+run*.006*loc(N_(u),'low',9)*6
    if run: a*=1-.30*run*(.5+.5*np.sin(2*np.pi*7.3*u+1.5*np.sin(2*np.pi*.7*u)))
    a=np.convolve(a,np.hanning(441)/np.hanning(441).sum(),'same'); q=np.cumsum(f)/SR; h=N_(u); hb=loc(h,'band',[1100,4600])
    return a*(np.sin(2*np.pi*q)+.07*np.sin(4*np.pi*q)+.03*np.sin(6*np.pi*q))+hoi*a**.5*hb*1.4
def ngan(nh=.42,cao=0,not_=NOT,ph=PH):                # bà ngân nga, miệng khép
    L=sum(ph)*nh+.3; u=U(L); f=np.zeros(len(u)); a=np.zeros(len(u)); t0=0
    for i,(m,p_) in enumerate(zip(not_,ph)):
        l=p_*nh; z=(u>=t0)&(u<t0+l); q=u[z]-t0; f0=hz(m+cao); tr=hz((not_[i-1] if i else m-2)+cao); f[z]=f0+(tr-f0)*np.exp(-q/.045); a[z]=np.minimum(1,q/.05+.35)*np.clip((l-q)/.07,.25,1); t0+=l
    z=u>=t0; f[z]=hz(not_[-1]+cao); a[z]=.3*np.exp(-(u[z]-t0)/.07); f*=1+.011*np.sin(2*np.pi*5.1*u)+.004*loc(N_(u),'low',7)*6; a=np.convolve(a,np.hanning(1323)/np.hanning(1323).sum(),'same')
    q=np.cumsum(f)/SR; w=sum(np.sin(2*np.pi*k*q)/k**1.25 for k in range(1,11)); y=.9*loc(w,'low',520)+.20*loc(w,'band',[900,1300])+.10*loc(w,'band',[2100,2700])+.05*loc(N_(u),'band',[700,2600])
    return y*a
ghi('NG9',ngan(.235)); ghi('NG22',loc(ngan(.56),'low',1500)); ghi('SAO8',loc(sao(.19,12,.2,.05,NOT[:4],[1,1,1.5,2.2]),'band',[500,3000]))
def loaga(y):                                       # qua hàng trăm cái loa: bóp dải, mỗi loa tới tai một lúc, rồi cả nhà ga dội lại
    z=loc(y,'band',[520,3300]); z=np.tanh(z/np.abs(z).max()*1.5); e=np.zeros(len(z)+int(1.8*SR)); cong(e,0,z)
    for a in(.041,.073,.118,.167): cong(e,a,R.uniform(.28,.42)*z)
    for a in np.arange(.24,1.5,.083): cong(e,a*R.uniform(.96,1.04),.42*np.exp(-a*2.3)*loc(z,'low',2100-700*a))
    return e
def hoi(d=.34): u=U(d); k=u/d; return loc(N_(u),'band',[900,3600])*np.sin(np.pi*k)**.7*(1-.5*k)*(.7+.3*np.sin(2*np.pi*38*u))+.10*np.sin(2*np.pi*np.cumsum(1500+500*k)/SR)*np.sin(np.pi*k)**3
def hit(d=.42): u=U(d); k=u/d; return loc(N_(u),'band',[500,2400])*k**1.3*np.clip((1-k)/.12,0,1)
ghi('HOI',hoi()); ghi('HIT',hit()); ghi('HITn',hit(.30))
RUN=sao(.60,12,1.,.16); ghi('S36',loaga(RUN)); ghi('S37',loaga(sao(.56,12,.45,.10)))
# --- BẢNG GIỜ TÀU lật chữ: từng lá nhựa đập, rào rào rồi thưa
def bang(d,n_=42,thua=1):
    y=np.zeros(int((d+.1)*SR))
    for k in R.uniform(0,1,int(n_*d)): a=d*(k**(1.35 if thua else 1)); z=U(.020); cong(y,a,R.uniform(.3,1)*(loc(N_(z),'band',[1300,6000])*np.exp(-z*260)+.5*np.sin(2*np.pi*R.uniform(700,1200)*z)*np.exp(-z*210)))
    return y
ghi('BG',bang(1.1)); ghi('BGd',bang(4.5,46,0)); ghi('BGn',bang(.6))
# --- TÀU: bánh qua khớp ray cộc cộc, phanh rít, còi xa, cửa xịt
def taulan(d,den,nh=2.2,rit=0,ngoai=1):
    u=U(d); k=u/d; g=np.exp(-((k-den)/.33)**2); y=(1.5*loc(N_(u),'low',120)+.5*loc(N_(u),'band',[120,620])*(.7+.3*np.sin(2*np.pi*17*u)))*g
    a=.04
    while a<d-.2:
        for b in(0,.13): z=U(.10); cong(y,a+b,1.5*np.exp(-((a/d-den)/.33)**2)*(np.sin(2*np.pi*88*z)*np.exp(-z*34)+.35*loc(N_(z),'band',[300,1400])*np.exp(-z*70)))
        a+=1/nh*(1+(1.2*a/d if rit else 0))
    if rit: y+=.22*(np.sin(2*np.pi*(2450*u-120*u*u)+1.5*np.sin(2*np.pi*13*u))+.6*np.sin(2*np.pi*3190*u))*np.sin(np.pi*np.clip((k-.25)/.75,0,1))**1.4
    return y
ghi('TAUv',taulan(1.3,.25,4.5,1)); ghi('TAUd',taulan(6.9,.45,1.75)); 
def cuatau(): u=U(.55); return loc(N_(u),'band',[1400,7000])*np.exp(-u*7)*np.minimum(1,u/.01)+.9*np.sin(2*np.pi*120*u)*np.exp(-((u-.34)/.03)**2)
ghi('CUA',cuatau())
def coi(d=1.5): u=U(d); e=np.minimum(1,u/.09)*np.clip((d-u)/.5,0,1); return loc(sum(np.sin(2*np.pi*f*u+.6*np.sin(2*np.pi*5*u)) for f in(311,370,466)),'low',1500)*e+.06*loc(N_(u),'band',[500,2000])*e
ghi('COIX',vang(coi(),((.25,.5),(.55,.35),(.9,.2))))
def dinhdong(ns=(79,76,72)):
    y=np.zeros(int(1.9*SR))
    for i,m in enumerate(ns): z=U(1.1); f=hz(m); cong(y,i*.30,(np.sin(2*np.pi*f*z)+.35*np.sin(2*np.pi*2*f*z)*np.exp(-z*5)+.15*np.sin(2*np.pi*3.01*f*z)*np.exp(-z*9))*np.exp(-z*3.4))
    return vang(loc(y,'band',[400,3400]))
ghi('DING',dinhdong())
# --- RÓT TRÀ: dòng nước nhỏ vô ly, cao dần khi ly đầy, lách tách bọt
def rot(d=4.1):
    u=U(d); k=u/d; e=np.minimum(1,u/.10)*np.clip((d-u)/.25,0,1); y=.45*loc(N_(u),'band',[700,2800])*e*(.7+.3*loc(N_(u),'low',14)*5)
    for a in R.uniform(.02,d-.1,int(150*d)): z=U(.030); f=(620+900*(a/d))*R.uniform(.8,1.5); cong(y,a,.5*R.uniform(.2,1)*np.sin(2*np.pi*f*(z+6*z*z))*np.exp(-z*120))
    return y*np.maximum(e,.05)
ghi('ROT',rot())
# --- mưa phố: rơi trên mái tôn, trên dù, ống xối
def muapho(d):
    u=U(d); y=.50*loc(N_(u),'band',[900,7000])+.55*loc(N_(u),'band',[180,800])
    for a in R.uniform(0,d-.05,int(d*130)): z=U(.018); cong(y,a,R.uniform(.3,1.6)*(loc(N_(z),'band',[1200,6500])*np.exp(-z*280)+.4*np.sin(2*np.pi*R.uniform(500,1100)*z)*np.exp(-z*200)))
    return y
def dudon(d):                                       # mưa gõ trên vải dù, gần tai
    y=np.zeros(int((d+.1)*SR))
    for a in R.uniform(0,d,int(d*60)): z=U(.03); cong(y,a,R.uniform(.3,1)*(np.sin(2*np.pi*R.uniform(150,260)*z)*np.exp(-z*130)+.5*loc(N_(z),'band',[400,1900])*np.exp(-z*170)))
    return y
ghi('DU',dudon(2.0))
def goc(f=230,d=.16): u=U(d); return np.sin(2*np.pi*f*u)*np.exp(-u*42)+.5*np.sin(2*np.pi*f*2.7*u)*np.exp(-u*70)+.6*loc(N_(u),'band',[400,2600])*np.exp(-u*140)
ghi('GO',goc()); ghi('GOb',goc(330,.12)); ghi('CUAg',goc(105,.34))
def xi(n_=5,d=.11):                                 # bàn chải quẹt tóc
    y=np.zeros(int((n_*.139+.1)*SR))
    for i in range(n_): z=U(d); cong(y,i*.139,loc(N_(z),'band',[(1700,2500)[i%2],8000])*np.sin(np.pi*z/d)**.8)
    return y
ghi('XI',xi(6))
def rup(): 
    y=np.zeros(int(.42*SR))
    for a in np.sort(R.exponential(.055,46)): z=U(.022); cong(y,min(a,.36),R.uniform(.3,1)*loc(N_(z),'band',[900,8000])*np.exp(-z*230))
    return y
ghi('RUP',rup())
def rut(d=.7): u=U(d); k=u/d; return loc(N_(u),'band',[1100,5200])*np.sin(np.pi*k)*(.6+.4*np.sin(2*np.pi*(9+5*k)*u))
ghi('VIET',rut(.95)); ghi('VIETn',rut(.55)); ghi('LAU',loc(rut(1.7),'band',[500,2600]))
def canhb(d=1.0,n_=7):
    y=np.zeros(int((d+.2)*SR))
    for j in range(n_):
        t0=R.uniform(0,.25); f=R.uniform(8,11)
        for i in range(int((d-t0)*f)): z=U(.07); cong(y,t0+i/f,R.uniform(.4,1)*(1-.6*i/f/d)*loc(N_(z),'band',[260,2100])*np.sin(np.pi*z/.07)**1.3)
    return y
ghi('CANH',canhb()); 
def votay(d):
    y=np.zeros(int((d+.1)*SR)); u=U(d+.1)[:len(y)]
    for _ in range(int(d*190)): a=d*R.uniform(0,1)**.85; z=U(.035); c=R.uniform(800,1900); cong(y,a,R.uniform(.2,1)*loc(N_(z),'band',[c*.7,c*1.7])*np.exp(-z*130))
    return vang(y*np.minimum(1,u/.5),((.06,.4),(.15,.25),(.3,.15)))
ghi('VOT',votay(3.0))
ghi('POC',(lambda u:np.sin(2*np.pi*np.cumsum(700-1500*u)/SR)*np.exp(-u*40)+.6*loc(N_(u),'band',[1500,6000])*np.exp(-u*190))(U(.16)))
def tho(d=.36): u=U(d); k=u/d; return loc(N_(u),'band',[600,2600])*np.sin(np.pi*k)**1.2
ghi('THO',tho()); ghi('THOd',tho(.9))
def nac(d=.20): u=U(d); k=u/d; q=np.cumsum(210+90*np.sin(np.pi*k))/SR; w=2*(q%1)-1; return loc(w+.5*N_(u),'band',[350,1500])*np.sin(np.pi*k)**.8
ghi('NAC',nac())
# ---- NỀN: nhà ga đông, ga vắng, hẻm tối, phòng bụi
def nga(d,dong,mo=3400):                            # tiếng người không rõ lời dội dưới vòm kính
    u=U(d+1.0); y=.5*loc(N_(u),'low',160)+.07*loc(N_(u),'band',[1500,5000])
    for _ in range(int((d+1)*dong*8)):
        l=R.uniform(.12,.34); z=U(l); f0=R.choice([125,150,190,230,260])*R.uniform(.9,1.1); q=np.cumsum(f0*(1+.12*np.sin(2*np.pi*R.uniform(2,5)*z+R.uniform(0,6))))/SR; w=(2*(q%1)-1)+.3*N_(z); c=R.uniform(420,900); cong(y,R.uniform(0,d+1-l),R.uniform(.2,1)*(loc(w,'band',[c*.75,c*1.3])+.5*loc(w,'band',[c*2.1,c*2.9]))*np.sin(np.pi*z/l)**.8*.8)
    for a in R.uniform(0,d+.8,int((d+1)*dong*3)): z=U(.07); cong(y,a,.5*R.uniform(.2,1)*(loc(N_(z),'band',[500,2200])*np.exp(-z*80)+.6*np.sin(2*np.pi*170*z)*np.exp(-z*60)))
    e=np.zeros(len(y)); cong(e,0,y)
    for a,g in((.19,.5),(.37,.38),(.61,.25),(.83,.16)): cong(e,a,g*loc(y,'low',1800))
    return loc(e[int(.9*SR):int((.9+d)*SR)],'low',mo)
def phong(d): u=U(d); return loc(N_(u),'low',150)+.22*loc(N_(u),'band',[150,600])
NEN={'dong':([1,2,3,8,9,10,11,15,17,29,30,31,32,38,39,44,45],-41,1.2),'hoi':([4,5,6,7,12,13,14,16],-38,2.0),'chen':([33],-33,3.0),'mo':([34],-35,2.2),'vang':([18,40,41,37],-47,.5),'im':([19,20,21,22,24,25,26,27,28,35,43],-46,0)}
for loai,(S_,db,k) in NEN.items():
    for s in S_:
        ten=f'UX{s}'; d=D[s-1]+.10; y=nga(d,k,1500 if loai=='mo' else 3400) if k else phong(d); wavfile.write(f'out/giong/{ten}.wav',SR,(y/np.abs(y).max()*.8).astype('f4')); LOP.append([ten,float(s),db])
y=nga(D[35]+.1,2.0); u=np.arange(len(y))/SR; y=y*np.interp(u,[0,2.45,2.55,5.0,5.75,9],[.05,.05,.75,.75,.02,.015]); wavfile.write('out/giong/UX36.wav',SR,(y/np.abs(y).max()*.8).astype('f4')); LOP.append(['UX36',36.0,-37])       # cả nhà ga đang ồn rồi nín
y=muapho(D[22]+.1); wavfile.write('out/giong/UX23.wav',SR,(y/np.abs(y).max()*.8).astype('f4')); LOP.append(['UX23',23.0,-29.5])
y=nga(D[41]+.1,1.2); wavfile.write('out/giong/UX42.wav',SR,(y/np.abs(y).max()*.8).astype('f4')); LOP.append(['UX42',42.0,-46])
# ---- mốc từng cảnh
lop('KENG',1,.30,.50); lop('BG',3,.10,.22); lop('DING',4,.10,.20); lop('BGn',4,.9,.12); lop('COIX',6,.3,.05)
lop('GO',5,.41,.55); lop('GOb',5,.55,.35)
lop('KENG',8,.14,.34); lop('SAO8',8,2.9,.0001); lop('NG9',9,A(9,2)+1.0-.02,.26)
lop('VIETn',9,1.3,.10); lop('VIETn',9,2.6,.10); lop('VIETn',9,4.0,.08)
lop('GOb',10,B(10,0)+.9,.16); lop('CANH',14,.55,.26)
for a in(.95,1.20,1.45): lop('GOb',15,a,.42)
lop('CUAg',15,1.97,.75); lop('GO',15,1.99,.45)
lop('BG',16,.0,.14); lop('VIET',17,B(17,0)-.05,.13); lop('LAU',17,.0,.07)
lop('ROT',21,.92,.20); lop('NG22',22,.08,.20)
for t0 in(.02,.33): lop('GO',23,t0,.50)
for t0 in(4.10,4.42): lop('GO',23,t0,.50)
lop('CUAg',23,1.46,.42); lop('CUAg',23,5.70,.36); lop('DU',23,4.75,.16); lop('THOd',23,5.1,.05)
lop('LAU',24,.0,.20); lop('CUAg',24,2.40,.45); lop('GO',24,2.42,.26); lop('GO',24,4.20,.20); lop('KENGn',24,4.37,.16)
for a in(.95,1.5,A(25)-.05,B(25,2)-.9): lop('VIETn',25,a,.07)
lop('NAC',28,.18,.10); lop('XI',29,.57,.34)
lop('POC',30,2.86,.50); lop('GOb',30,3.06,.45)
lop('TAUv',33,.0,.55); lop('CUA',33,.68,.42); lop('COIX',33,.05,.10)
lop('HIT',34,2.62,.08); lop('HOI',35,A(35)+.6,.08); lop('HITn',35,A(35)+1.5,.09)
lop('HIT',36,.02,.13); lop('HOI',36,.17,.30); lop('HOI',36,.52,.18); lop('HIT',36,.84,.16); lop('S36',36,1.28,.34); lop('BGd',36,.02,.0001); lop('BGn',36,4.02,.20)
lop('CANH',36,5.6,.14); lop('CANH',36,6.1,.08)
lop('S37',37,.35,.26); lop('NG9',37,.0,.0001)
lop('THO',38,.72,.16); lop('THO',38,1.18,.14); lop('KENGn',38,1.98,.30)
lop('HITn',39,.1,.10); lop('BGn',39,.5,.0001)
for i,a in enumerate((.18,.9)): lop('VIETn',40,A(40)+a,.05)
lop('VIETn',40,A(40,1)+.05,.05); lop('VIETn',40,A(40,2),.05)
for a in(3.45,3.72,4.05,4.4): lop('NAC',41,a,.05)
lop('VIET',42,.28,.16); lop('VOT',42,1.45,.30)
lop('NAC',42,2.4,.06); lop('NAC',42,3.3,.06)
lop('TAUd',43,.0,.26); lop('COIX',43,4.9,.07)
lop('KENG',44,.22,.50); lop('RUP',45,.38,.42)
LOP[:]=[q for q in LOP if q[2]>-75]
K={'giong':0.9,'muc':{'nhac':-21.5,'nuoc':-54,'gio':-47,'de':-41,'lui':4.2}}
K['nuoc']=[.0]*n; K['nuoc'][22]=.02; K['gio']=[.06]*n
for i,v in{20:.2,22:.2,24:.3,26:.3,43:.5}.items(): K['gio'][i-1]=v
K['de']=[0]*n
for i,v in{19:.2,20:.5,21:.35,22:.7,25:.7,27:.6,28:.5,43:.7}.items(): K['de'][i-1]=v
K['capto']=.86; K['cap']=[]
K['cop']=[[p(5,.42),.5],[p(7,A(7,2)),.4],[p(7,A(7,3)),.4],[p(7,A(7,4)),.4],[p(11,.98),.4],[p(18,.72),.25],[p(27,4.35),.3],[p(39,1.27),.0],[p(45,1.06),.3]]
K['cop']=[q for q in K['cop'] if q[1]>0]
K['keng']=[[p(6,1.0),.10,2093],[p(11,.9),.10,1976],[p(26,.35),.07,1568],[p(26,.8),.07,1760],[p(26,1.25),.07,1976],[p(26,1.7),.07,2093],[p(26,2.15),.07,2349]]
K['bop']=[[p(5,.43),.7],[p(15,1.99),.8],[p(28,1.06),.5]]
K['bum']=[[p(15,1.98),.30,.5],[p(23,1.46),.12,.5],[p(33,1.25),.25,.6]]
K['vut']=[[p(1,.66),.25,.5],[p(2,.0),.28,.7],[p(3,1.55),.3,.4],[p(6,.05),.4,.5],[p(7,A(7,2)-.15),.16,.5],[p(7,A(7,5)-.12),.16,.5],[p(12,.0),.5,.35],[p(12,.55),.45,.35],[p(13,.95),.35,.4],[p(15,1.62),.36,.6],[p(20,A(20)-.1),.2,.6],[p(28,.60),.3,.8],[p(29,.52),.16,.5],[p(29,1.50),.16,.5],[p(29,A(29,2)-.14),.18,.6],[p(30,2.86),.2,.5],[p(34,1.40),1.05,.55],[p(38,1.48),.16,.3],[p(44,.70),.2,.5]]
K['thoi']=[[p(34,1.3),1.3,.25],[p(37,1.5),2.5,.16],[p(42,1.5),1.4,.15]]
K['soat']=[[p(3,.7),.5],[p(3,1.3),.4],[p(8,.55),.4],[p(8,.9),.4],[p(10,.4),.5],[p(10,.9),.35],[p(17,.5),.35],[p(19,.5),.3],[p(22,3.0),.3],[p(25,.25),.35],[p(27,3.5),.35],[p(32,1.2),.35],[p(32,1.9),.35],[p(32,2.3),.3],[p(32,2.7),.3],[p(32,4.3),.3],[p(39,.25),.45],[p(39,.75),.35],[p(41,.5),.45],[p(44,5.3),.45],[p(29,1.75),.4]]
K['ket']=[[p(8,1.0),.3,240,300,.35],[p(20,.15),.5,300,420,.35],[p(23,.52),.38,210,300,.55],[p(23,4.62),.38,220,310,.5],[p(24,1.95),.5,260,330,.35],[p(24,2.7),.4,330,260,.3],[p(35,.15),.3,320,260,.35],[p(22,2.7),.25,230,200,.25]]
K['buoc']=[[p(4,.0),E(4),.42,.35],[p(6,.0),E(6),.5,.25],[p(11,.0),p(11,.9),.44,.45],[p(12,.0),p(12,1.0),.18,.30],[p(18,.72),p(18,1.5),.40,.55],[p(18,1.6),E(18),.45,.25],[p(19,.0),E(19),.46,.45],[p(20,.0),p(20,1.2),.42,.45],[p(23,1.9),p(23,4.0),.40,.45],[p(33,1.25),E(33),.11,.75],[p(34,.0),E(34),.10,.95],[p(37,.55),p(37,3.4),.16,.30],[p(37,1.75),E(37),.52,.50],[p(38,.0),p(38,.70),.17,.75]]
K['tong']=[[p(31,2.3),.22],[p(31,3.5),.24],[p(31,4.5),.24],[p(23,2.6),.2],[p(23,6.0),.2]]
K['nap']=[[p(35,1.5),.45],[p(35,2.35),.45],[p(39,1.0),.35],[p(40,.9),.35],[p(40,1.7),.35],[p(34,3.1),.35]]
K['phin']=[[p(5,.9),.35],[p(6,1.85),.35],[p(7,5.25),.25],[p(16,2.9),.3],[p(20,A(20)+.1),.4],[p(30,3.10),.45],[p(44,2.35),.35]]
K['po']=[[p(13,.2),.25],[p(45,1.50),.45]]; K['chuong']=[[p(29,A(29,3)),.5],[p(30,1.4),.4],[p(31,.3),.3],[p(13,3.9),.25],[p(40,5.9),.25],[p(45,B(45,2)-.1),.5]]
K['coi']=[[p(14,.44),1.05,.75]]
K['xeo']=[]; K['hut']=[]; K['go']=[]; K['ot']=[]; K['cruop']=[]; K['te_nuoc']=[]; K['nhai']=[]; K['mua']=[]
K['lop']=LOP
for k in('phao','dan','giot','gam','bot'): K[k]=[]
# ---- NHẠC THEO CẢNH (bản 4). Nét chính của mọi khúc là bảy nốt: sol si rê mi rê si la
C=lambda a,z,hop,mel=None,**q:dict(a=a,z=z,hop=hop,mel=mel,**q)
K['dango']={'v':4,'bpm':152,'swing':.57,'canhto':1.12,'doan':[
 [p(1,.62),E(1),0,'ngat','ren',.60],[p(3,.05),E(3),8,'lo','ren',.60],
 [4.0,E(4),0,'lo','day',1.0],[5.0,p(5,.40),4,'ngat','day',.95],[p(5,1.0),E(5),8,'ngat','ren',.50],[6.0,p(6,1.75),0,'ngat','ren',.60],
 [7.0,p(7,round(A(7,5)-.05,2)),8,'ngat','ren',.62],[10.5,10.5001,0,'ngat','ren',.0],
 [p(11,.95),E(11),0,'ngat','day',.85],[12.0,E(12),8,'ngat','ren',.80],[13.0,p(13,1.5),0,'lo','am',.80],[p(13,1.55),E(13),4,'ngat','ren',.55],[14.0,p(14,.42),4,'ngat','ren',.60],[p(14,1.60),E(14),8,'ngat','ren',.75],
 [15.0,p(15,.90),0,'ngat','ren',.60],[p(15,2.75),E(15),8,'ngat','ren',.62],[16.0,E(16),0,'lo','day',1.12],
 [18.0,E(18),0,'lo','ren',.70],[19.0,E(19),8,'lo','ren',.60],[20.0,p(20,round(A(20)-.14,2)),4,'ngat','ren',.45],
 [p(28,.60),E(28),0,'ngat','day',1.05],[29.0,E(29),0,'lo','duoi',1.05],[30.0,p(30,2.84),0,'ngat','day',1.12],[31.0,p(31,1.35),8,'ngat','ren',.60],[p(31,round(A(31)-.1,2)),E(31),4,'ngat','ren',.45],
 [p(44,.58),p(44,3.9),0,'ngat','ren',.60],[p(44,round(A(44,2),2)),E(44),8,'lo','ren',.50],[p(45,.05),p(45,1.48),0,'ngat','ren',.55],[p(45,2.0),p(45,round(A(45,2)+.3,2)),8,'ngat','ren',.55]],
 'canh':[
 C(p(8,.6),E(8),'G:2 C:2','p G4:.5 B4:.5 D5:1 E5:2',lop={'g':.6},muc=.55,len=[.8,1],vang=.4),                                             # bà tới: thấp thoáng bốn nốt đầu
 C(9.0,p(9,4.75),'G:2 D/F#:2 C:2 D:2','o D5:1 G5:1 F#5:1 A5:1 G5:1 E5:1 F#5:2',lop={'h':.5,'s':.35},muc=.66,vang=.5),                       # nét phấn, mơ
 C(10.0,E(10),'G:2 Em:2 C:2 D:2','p B4:1 D5:1 B4:2 G4:1 E4:1 F#4:2',lop={'g':.7,'s':.25},muc=.62,vang=.5),                                # ly trà dịu
 C(17.0,E(17),'Em:2 C:2 G:2 D/F#:2','g B4:1 G4:1 E4:2 D4:1 G4:1 F#4:2',lop={},muc=.74,vang=.7),                                         # một cây đàn: ông lượm khăn
 C(22.0,E(22),'Em:3 C:3 G:3 D/F#:3','c -:1 B3:1 D4:1 E4:3 D4:1.5 B3:1.5 A3:3',lop={'g':.8,'s':.3},muc=.80,vang=.9),                         # bà quên mặt ông
 C(23.0,E(23),'Em:2 C:2 Am:2 D/F#:2','c E3:.5 G3:.5 B3:1 C4:.5 B3:.5 G3:1 A3:1 E4:1 D4:2',mel2='s B4:2 C5:2 C5:2 A4:2',lop={'s':.65,'p':.35},muc=1.2,len=[.7,1.12],vang=1.0), # KHUNG ĐINH người đi phía sau
 C(24.0,E(24),'C:2 G/B:2 Am:2 D:2','p G4:.5 B4:.5 D5:1 E5:.5 D5:.5 B4:1 C5:1 A4:1 F#4:2',mel2='c C3:2 B2:2 A2:2 D3:2',lop={'s':.45},muc=.84,len=[.6,1.05],vang=.8),          # dựng cái quầy
 C(25.0,E(25),'Em:2 C:2 G:2 D/F#:2','p B4:2 G4:2 D4:2 F#4:2',lop={},muc=.66,len=[1,.7],vang=1.0),                                         # mỗi dòng một nốt
 C(26.0,E(26),'C:2 D:2 Em:2 G:2','o E5:1 G5:1 F#5:1 A5:1 G5:1 B5:1 D6:2',mel2='v G4:2 A4:2 B4:2 D5:2',lop={'s':.7,'h':.35},muc=1.05,len=[.5,1.1],vang=.7), # từng ngăn sáng lên
 C(27.0,p(27,round(A(27,3)-.15,2)),'Am:2 Em:2 C:2 D:2','c A3:1 C4:1 B3:2 G3:1 E3:1 F#3:2',lop={'g':.6,'s':.35},muc=.78,len=[1,.5],vang=.9),           # ngưng ở "bà sợ"
 C(p(27,round(B(27,3)-.05,2)),E(27),'Em:2','p B3:2',lop={},muc=.5,vang=.5),
 C(p(32,.0),p(32,round(A(32)-.05,2)),'G:2 C:2 G/B:2 D:2','p G4:.5 B4:.5 D5:1 E5:.5 D5:.5 B4:1 A4:1 D5:1 F#5:2',lop={'g':.75,'s':.35},muc=.80,vang=.3),       # bà cười lần đầu
 C(p(32,round(A(32),2)),E(32),'Em:2 C:2','c B3:1 G3:1 E3:2',lop={'s':.4},muc=.72,len=[1,.6],vang=.6),                                               # rồi chùng xuống
 C(33.0,E(33),'Em:2 Em:2 C:2 D:1 Am:1','c E3:2 F#3:1 G3:1 A3:1 B3:1 C4:1 D#4:1',lop={'n':.85,'s':.6,'b':.6,'t':.6},muc=1.05,len=[.4,1.2],vang=.10),           # biển người: dồn rồi cụp
 C(p(35,.1),E(35),'Em:4','v B4:4',lop={'t':.35},muc=.52,len=[.5,1.1],vang=.08),                                                                     # một nốt kéo dài
 C(37.0,E(37),'G:2 C:2 G/B:2 D:2','v G4:.5 B4:.5 D5:1 E5:.5 D5:.5 B4:1 A4:1 B4:1 D5:2',mel2='c G3:2 C4:2 B3:2 D4:2',lop={'s':.95,'h':.6,'b':.55},muc=1.45,len=[.35,1.15],vang=.5), # đường mở ra
 C(p(39,.1),E(39),'Am:2 D:2','p E5:1 C5:1 A4:2',lop={'s':.22},muc=.42,len=[1,.5],vang=.6),                                                            # treo
 C(p(41,.35),E(41),'G:2 D/F#:2 Em:2 C:2','v G4:.5 B4:.5 D5:1 E5:.5 D5:.5 B4:1 G5:1 F#5:1 E5:2',mel2='c G3:2 F#3:2 E3:2 C3:2',lop={'s':1.0,'h':.5,'p':.5,'b':.55},muc=1.35,len=[.35,1.12],vang=.5), # tay trên tay
 C(42.0,E(42),'C:1.5 D:1.5 G:2 C:1 D:1','v E5:.75 G5:.75 F#5:.75 A5:.75 B5:1 G5:1 E5:1 F#5:1',mel2='c C4:1.5 D4:1.5 G3:2 C4:1 D4:1',lop={'s':.95,'h':.6,'g':.5,'b':.6,'t':.4},muc=1.32,len=[.6,1.1],vang=.5), # TÌM THẤY
 C(43.0,E(43),'G:2 C:2 G/B:2 D:2 G:2','p G4:.5 B4:.5 D5:1 E5:.5 D5:.5 B4:1 A4:2 F#4:1 A4:1 G4:2',mel2='s B3:2 C4:2 D4:2 D4:2 D4:2',lop={'s':.35,'g':.4},muc=1.0,len=[1,.8],vang=1.2)],  # sân ga đêm
 'le':[[p(2,.10),'B2 B3',.10,.5],[p(20,round(A(20)-.08,2)),'E3 A#3',.25,.5],[p(45,5.15),'G3 B3 D4',.10,.5],[p(30,3.3),'E4 C#4',.18,.4]],
 'vuot':[[p(26,2.7),'G3 B3 D4 G4 B4 D5',.07,.5],[p(36,7.95),'G3 D4 G4',.16,.35]]}
K['dango']['doan']=[q for q in K['dango']['doan'] if q[5]>0]
json.dump(K,open('scenes/quay-do-that-lac.nen.json','w'),ensure_ascii=False,indent=0)

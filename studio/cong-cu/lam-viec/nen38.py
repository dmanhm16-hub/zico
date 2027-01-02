# tiếng động + nhạc tập 38 "Ngọn đèn nháy ba cái": python3 cong-cu/lam-viec/nen38.py (chạy từ studio/)
# Nét chính: BA NỐT LÊN (mi sol si) là ông Thức, BA NỐT XUỐNG (rê si sol) là bên kia trả lời. Mỗi cái nháy đèn là một nốt.
import json,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100; R=np.random.default_rng(38)
J=json.load(open('scenes/ngon-den-nhay-ba-cai.giong.json')); D=[round(x['dur'],4) for x in J]; A=lambda s,i=0:J[s-1]['loi'][i]['a']; B=lambda s,i=0:J[s-1]['loi'][i]['b']; n=len(D); assert n==45
p=lambda s,t:round(s+t/10,4)
E=lambda s:p(s,D[s-1]-.02)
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
hz=lambda m:440*2**((m+2-69)/12)          # +2: cùng thế kẹp phím với nhạc nền
def vang(y,ds=((.11,.45),(.23,.32),(.41,.20),(.66,.11))):
    e=np.zeros(len(y)+int(.9*SR)); cong(e,0,y)
    for a,g in ds: cong(e,a,g*loc(y,'low',2600))
    return e
# --- NỐT ĐÈN: thuỷ tinh ngân, có hơi sáng mở ra đầu nốt. xa=1: bên kia biển, mờ và dội
def den(m,xa=0,lech=0,d=1.5):
    u=U(d); f=hz(m)*2**(lech/12); y=sum(g*np.sin(2*np.pi*f*r_*u+i)*np.exp(-u*k) for i,(r_,g,k) in enumerate(((1,1,2.6),(1.004,.5,2.9),(2,.42,3.6),(3.01,.20,5),(4.2,.14,7),(.5,.22,3))))
    y=y*np.minimum(1,u/.006)+.22*loc(N_(u),'band',[2500,8000])*np.exp(-u*26)*np.minimum(1,u/.02)
    return vang(loc(y,'low',3000),((.16,.5),(.34,.38),(.58,.26),(.85,.16))) if xa else vang(y)
LEN=[64,67,71]; XUONG=[74,71,67]
for i,m in enumerate(LEN): ghi(f'L{i}',den(m)); 
for i,m in enumerate(XUONG): ghi(f'X{i}',den(m,1))
ghi('L3',den(74)); ghi('X3',den(66,1,.45))      # cái thứ tư bên kia: lạc tông
ghi('LOE',(lambda u:np.sin(2*np.pi*(46*u+1.5*(1-np.exp(-u*14))))*np.exp(-u*6)+.25*loc(N_(u),'band',[300,2200])*np.exp(-u*9)*np.minimum(1,u/.02))(U(.7)))
def nhay(s,ts,loai,g,ca=1,loe=0):
    for i,t in enumerate(ts): lop(f'{loai}{i}',s,t,g); (loe and lop('LOE',s,t,loe))
# --- CÁI NÚT "cạch": nhấn xuống, lò xo, bật lên
def cach():
    u=U(.34); y=np.zeros(len(u))
    for a,g,f in((0,1,1),(.085,.55,1.22)): z=U(.16); cong(y,a,g*(.9*np.sin(2*np.pi*310*f*z)*np.exp(-z*60)+.6*np.sin(2*np.pi*1240*f*z)*np.exp(-z*85)+.35*np.sin(2*np.pi*2870*f*z)*np.exp(-z*120)+.8*loc(N_(z),'band',[900,6000])*np.exp(-z*210)))
    return y
ghi('CACH',cach())
def bam(s,ts,g=.55):
    for t in ts: lop('CACH',s,t-.01,g)
# --- GÕ LÊN MU BÀN TAY: mềm, trầm, da chạm da
def goda(f=150): u=U(.22); return np.sin(2*np.pi*(f*u+.5*(1-np.exp(-u*60))))*np.exp(-u*30)+.45*loc(N_(u),'band',[300,1700])*np.exp(-u*95)+.12*loc(N_(u),'band',[2000,5000])*np.exp(-u*200)
ghi('GOT',vang(goda(),((.05,.20),(.11,.10)))); ghi('GOS',vang(goda(168),((.05,.20),(.11,.10))))
# --- thang sắt, sàn gỗ, cửa sắt
def bac(f=430,d=.5):
    u=U(d); return sum(g*np.sin(2*np.pi*f*r_*u+i)*np.exp(-u*k) for i,(r_,g,k) in enumerate(((1,1,13),(1.52,.6,16),(2.71,.45,22),(4.3,.25,30))))+1.2*np.sin(2*np.pi*92*u)*np.exp(-u*30)+.8*loc(N_(u),'band',[500,3800])*np.exp(-u*90)
for i,f in enumerate((430,392,468)): ghi(f'BAC{i}',vang(bac(f)))
ghi('BACn',vang(loc(bac(300,.4),'low',1400)))
def cuasat(d=1.5): u=U(d); return 1.5*np.sin(2*np.pi*(58*u+2.4*(1-np.exp(-u*26))))*np.exp(-u*6)+.8*sum(g*np.sin(2*np.pi*f*u)*np.exp(-u*k) for f,g,k in((196,1,6),(311,.7,7),(523,.4,9),(877,.25,12)))+1.2*loc(N_(u),'band',[200,3200])*np.exp(-u*28)
ghi('CUAS',vang(cuasat())); ghi('CUAm',(lambda u:(lambda k:loc(np.diff(np.floor(np.cumsum(55+70*k+14*np.sin(2*np.pi*2.3*u))/SR),prepend=0)*(1+.5*N_(u)),'band',[420,1700])*np.sin(np.pi*k)**.5)(u/.9))(U(.9)))
def taynam():
    y=np.zeros(int(.36*SR))
    for a in(0,.11,.20): z=U(.14); cong(y,a,np.sin(2*np.pi*720*z)*np.exp(-z*60)+.8*loc(N_(z),'band',[900,4200])*np.exp(-z*110))
    return y
ghi('TAY',taynam())
# --- KẺNG: vành sắt treo
def keng(d=1.7): u=U(d); return sum(g*np.sin(2*np.pi*f*u+i)*np.exp(-u*k) for i,(f,g,k) in enumerate(((612,1,2.4),(618,.7,2.6),(1490,.7,3.2),(2610,.5,4.5),(4020,.35,6.5),(305,.35,3))))*np.minimum(1,u/.0008)+1.0*loc(N_(u),'band',[1800,8000])*np.exp(-u*120)
ghi('BENG',vang(keng()))
# --- CÒI GHE "TU… TU…"
def tu(): 
    y=np.zeros(int(1.5*SR))
    for a,d in((0,.46),(.62,.72)): u=U(d); e=np.minimum(1,u/.05)*np.clip((d-u)/.14,0,1); w=sum(np.sin(2*np.pi*f*h*u+h)/h**.9 for f in(146,184.5) for h in range(1,9)); cong(y,a,(loc(w,'band',[160,1500])+.15*loc(N_(u),'band',[300,1500]))*e)
    return vang(y,((.22,.45),(.48,.30),(.8,.18)))
ghi('TU',tu()); ghi('TUx',loc(tu(),'low',700))
# --- máy ghe phành phạch
def mayghe(d,nh=11,f=70):
    y=np.zeros(int((d+.2)*SR)); a=.0
    while a<d: z=U(.085); g=R.uniform(.75,1); cong(y,a,g*(np.sin(2*np.pi*f*z*(1+.3*np.exp(-z*40)))*np.exp(-z*36)+.5*loc(N_(z),'band',[200,1100])*np.exp(-z*60))); a+=1/nh*R.uniform(.96,1.04)
    return y[:int(d*SR)]
# --- hải âu
def haiau():
    y=np.zeros(int(1.5*SR))
    for a,d in((0,.34),(.40,.24),(.66,.20),(.90,.20)): u=U(d); k=u/d; q=np.cumsum(1250+620*np.sin(np.pi*k**.7)-260*k)/SR; cong(y,a,loc(sum(np.sin(2*np.pi*h*q)/h for h in range(1,6)),'band',[1000,5200])*np.sin(np.pi*k)**.7)
    return vang(y,((.2,.3),(.45,.18)))
ghi('HAI',haiau())
# --- SÓNG: vỗ chậm vô đá. lon: bão; xa: nghe từ trên tháp
def song(d,lon=0,xa=0):
    u=U(d+.6); y=np.zeros(len(u)); q=-R.uniform(.3,1.6)
    while q<d+.5:
        l=R.uniform(2.2,3.6)*(1-.35*lon); z=U(l); k=z/l; w=(1.0*loc(N_(z),'band',[140,900])+.55*loc(N_(z),'band',[900,4200])*np.clip(k*1.6-.2,0,1))*(k**1.3*np.exp(-((k-.42)/.30)**2)*3); i=int(q*SR)
        if i<0: w=w[-i:]; i=0
        w=w[:len(y)-i]; y[i:i+len(w)]+=w*R.uniform(.6,1); q+=R.uniform(1.1,2.1)*(1-.3*lon)
    y+=(.10+.25*lon)*loc(N_(u),'band',[150,1500]); y=y[:int(d*SR)]
    return loc(y,'low',900 if xa else 5200)
def mua(d):
    u=U(d); y=.55*loc(N_(u),'band',[900,7000])+.5*loc(N_(u),'band',[180,800])
    for a in R.uniform(0,d-.05,int(d*120)): z=U(.018); cong(y,a,R.uniform(.3,1.5)*loc(N_(z),'band',[1200,6500])*np.exp(-z*280))
    return y
def sam(d=3.0): u=U(d); return loc(N_(u),'low',180)*(np.exp(-u*1.5)+.6*np.exp(-((u-.55)/.25)**2)+.4*np.exp(-((u-1.2)/.3)**2))*2.2+.9*loc(N_(u),'band',[180,3000])*np.exp(-u*9)
ghi('SAM',sam())
def toe(d=.9): u=U(d); k=u/d; return loc(N_(u),'band',[350,3600])*np.minimum(1,u/.03)*np.exp(-u*5)+.4*loc(N_(u),'band',[2500,7000])*np.exp(-u*7)
ghi('TOE',toe()); ghi('RESONG',(lambda u:loc(N_(u),'band',[250,2600])*np.sin(np.pi*u/1.4)**1.2)(U(1.4)))
# --- giấy, vải, phấn
def giay(d=.24): u=U(d); k=u/d; return loc(N_(u),'band',[1600,8000])*np.sin(np.pi*k)**.8*(.5+.5*np.abs(np.sin(2*np.pi*21*u+3*k)))
ghi('GIAY',giay()); ghi('GIAYd',giay(.6)); ghi('VAI',loc(giay(.42),'low',3200))
def phan(d=.7): u=U(d); k=u/d; return loc(N_(u),'band',[1100,5200])*np.sin(np.pi*k)*(.6+.4*np.sin(2*np.pi*(9+5*k)*u))
ghi('PHAN',phan())
# --- đồng hồ, khớp thấu kính quay, tia lửa công tắc, bóng đèn câu mực bật
ghi('TICH',(lambda u:np.sin(2*np.pi*2300*u)*np.exp(-u*190)+.6*np.sin(2*np.pi*830*u)*np.exp(-u*120))(U(.06)))
ghi('BAT',(lambda u:1.2*np.sin(2*np.pi*120*u)*np.exp(-u*12)+.9*loc(N_(u),'band',[1200,6000])*np.exp(-u*130)+.25*np.sin(2*np.pi*240*u)*np.exp(-u*3.5))(U(.7)))
ghi('BONG',(lambda u:np.sin(2*np.pi*1420*u)*np.exp(-u*30)+.5*np.sin(2*np.pi*2130*u)*np.exp(-u*36)+.5*loc(N_(u),'band',[2000,7000])*np.exp(-u*160))(U(.18)))
# --- người: hắt xì, suỵt, hít, thở, ngáy, nức nở
def hatxi():
    y=np.zeros(int(.95*SR)); z=U(.30); k=z/.30; cong(y,0,.35*loc(N_(z),'band',[600,2600])*k**1.5)
    z=U(.10); q=np.cumsum(190+60*z/.10)/SR; w=2*(q%1)-1; cong(y,.30,1.2*loc(w,'band',[500,1200])*np.sin(np.pi*z/.10)**.6)
    z=U(.42); q=np.cumsum(250-170*z/.42)/SR; w=2*(q%1)-1; cong(y,.42,1.5*loc(N_(z),'band',[1700,7000])*np.exp(-z*8)*np.minimum(1,z/.006)+.8*(loc(w,'band',[260,420])+.6*loc(w,'band',[2000,2900]))*np.exp(-z*9))
    return vang(y,((.06,.25),(.14,.15)))
ghi('HATXI',hatxi())
def suyt(d=.55): u=U(d); k=u/d; return loc(N_(u),'band',[2300,7500])*np.minimum(1,u/.03)*np.clip((1-k)/.35,0,1)
ghi('SUYT',sum(np.pad(suyt(R.uniform(.42,.6)),(int(a*SR),int(.7*SR)))[:int(.8*SR)]*R.uniform(.5,1) for a in(0,.03,.07,.10)))
def hit(d=.46): u=U(d); k=u/d; return loc(N_(u),'band',[600,2600])*k**1.2*np.clip((1-k)/.12,0,1)
def tho(d=.55): u=U(d); k=u/d; return loc(N_(u),'band',[450,2100])*np.sin(np.pi*k)**1.2*(1-.4*k)
ghi('HIT',hit()); ghi('HITd',hit(.34)); ghi('THO',tho()); ghi('THOd',tho(.9))
def ngay(d=1.15): u=U(d); k=u/d; q=np.cumsum(62+14*np.sin(np.pi*k))/SR; w=np.maximum(0,np.sin(2*np.pi*q))**5; return loc(w*N_(u)+.5*w,'band',[160,1500])*np.sin(np.pi*k)**.8
ghi('NGAY',ngay()); ghi('HUYT',(lambda u:(lambda k:np.sin(2*np.pi*np.cumsum(900-260*k)/SR)*np.sin(np.pi*k)*.5+.5*loc(N_(u),'band',[700,2200])*np.sin(np.pi*k))(u/.8))(U(.8)))
def nac(d=.20): u=U(d); k=u/d; q=np.cumsum(210+90*np.sin(np.pi*k))/SR; w=2*(q%1)-1; return loc(w+.5*N_(u),'band',[350,1500])*np.sin(np.pi*k)**.8
ghi('NAC',nac()); ghi('PHICH',(lambda u:1.3*np.sin(2*np.pi*(74*u+2.6*(1-np.exp(-u*34))))*np.exp(-u*13)+.8*loc(N_(u),'band',[200,1500])*np.exp(-u*30)+.3*loc(N_(u),'band',[1500,6000])*np.exp(-u*12))(U(.5)))
ghi('LACH',(lambda u:np.sin(2*np.pi*np.cumsum(420+900*u)/SR)*np.exp(-u*14))(U(.30)))
def truot(d=1.52): u=U(d); k=u/d; f=520+900*k; q=np.cumsum(f)/SR; return loc(N_(u),'band',[500,3800])*(.25+.75*k)*(.75+.25*np.sin(2*np.pi*(11+10*k)*u))+.28*np.sin(2*np.pi*q+1.2*np.sin(2*np.pi*23*u))*k
ghi('TRUOT',vang(truot()))
ghi('CHAN',(lambda u:np.sin(2*np.pi*(140*u+.6*(1-np.exp(-u*50))))*np.exp(-u*48)+.4*loc(N_(u),'band',[500,2600])*np.exp(-u*110))(U(.14)))
def chan(s,a,z,b,g):
    t=a
    while t<z: lop('CHAN',s,t,g*R.uniform(.7,1)); t+=b
# ---- NỀN từng cảnh: sóng, mưa, máy ghe, phòng đèn (mô tơ quay đều)
def ux(s,y,db): ten=f'UX{s}'; wavfile.write(f'out/giong/{ten}.wav',SR,(y/np.abs(y).max()*.8).astype('f4')); LOP.append([ten,float(s),db])
def phongden(d): u=U(d); return .8*song(d,0,1)/1.2+.18*np.sin(2*np.pi*58*u)*(1+.2*np.sin(2*np.pi*.7*u))+.10*loc(N_(u),'band',[200,700])*(.6+.4*np.sin(2*np.pi*1.45*u)**8)
d_=lambda s:D[s-1]+.10
for s,db in((1,-33),(3,-36),(9,-37),(27,-33),(44,-32)): ux(s,song(d_(s)),db)
for s,db in((6,-37),(7,-39),(8,-38),(21,-31),(22,-35),(26,-35)): ux(s,song(d_(s),0,s>8),db)
for s in(2,12,13,14,16,18,20,28,29,30,33,34,38,39,40,41,42,43): ux(s,phongden(d_(s)),{42:-38,28:-37,29:-38}.get(s,-41))
for s in(17,45): ux(s,song(d_(s),0,1),-37)
for s,db,nh in((4,-32,11),(5,-34,9),(35,-38,8.5),(36,-37,11)): y=mayghe(d_(s),nh); y=y/np.abs(y).max()*(.6 if s>30 else .8)+song(len(y)/SR)/3*.5; ux(s,y,db)
ux(23,mua(d_(23))*.8+song(d_(23),1)*.5,-29); ux(24,loc(mua(d_(24))*.8+song(d_(24),1)*.5,'low',1600),-35)
y=song(d_(25),.3); i=int(1.32*SR); y[:i]+=.9*mua(1.32)[:i]; ux(25,y,-36); ux(19,song(d_(19),.5),-33); ux(31,phongden(d_(31)),-42); ux(32,song(d_(32),0,1),-42); ux(37,loc(phongden(d_(37)),'low',500),-46)
# ---- mốc từng cảnh
nhay(1,(.22,.66,1.10),'L',.34,loe=.45); nhay(3,(1.42,1.84,2.26),'X',.26)
lop('CACH',2,.0,.0001)
lop('HAI',4,.25,.13); lop('HAI',6,.5,.08); lop('TOE',4,1.9,.10); lop('TOE',5,.9,.10)
lop('VAI',7,.30,.20); lop('VAI',7,1.0,.18); lop('CUAS',7,3.31,.95)
for a in(.2,.9,1.5,2.0): lop('BONG',8,a,.0001)
nhay(9,(.28,.66,1.04),'L',.30,loe=.30); nhay(9,(1.62,2.00,2.38),'X',.27); chan(9,2.50,3.25,.085,.22)
lop('VAI',10,.05,.22); lop('BONG',10,.35,.28); lop('VAI',10,2.4,.18)
for i,a in enumerate((.10,.62,1.14,1.66,2.18)): lop(f'BAC{i%3}',11,a,.26)
for a in(2.46,2.86,3.18): lop('CHAN',11,a,.26)
lop('PHICH',11,3.44,.60); lop('THOd',11,3.75,.12); lop('BAC1',11,4.15,.24)
for a in(.34,.58,.80,1.00,1.88): lop('GIAY',12,a-.04,.34)
lop('GIAYd',12,.0,.16)
for i in range(6): lop('TICH',13,.10+.5*i,.20)
lop('VAI',13,1.25,.10); bam(13,(2.84,3.20,3.56)); nhay(13,(2.90,3.26,3.62),'L',.24,loe=.22)
nhay(14,(.34,.72,1.10),'X',.30); lop('LACH',14,2.92,.14)
lop('PHAN',15,.05,.20); lop('PHAN',15,.60,.20); lop('PHAN',15,1.15,.16); lop('PHICH',15,1.45,.18)
bam(16,(2.40,2.70,3.00,4.10)); nhay(16,(2.46,2.76,3.06,4.16),'L',.18,loe=.15); lop('CHAN',16,.3,.10); lop('CHAN',16,.95,.10)
nhay(17,(.42,.78,1.14,1.72),'X',.30); lop('LACH',17,2.10,.20)
bam(18,[.14+.30*i for i in range(4)],.34)
for a in(1.7,2.5,3.3): lop('TOE',18,a,.16)
lop('TU',19,.05,.42); lop('RESONG',19,.75,.26); bam(19,(2.06,),.62); lop('RESONG',19,2.55,.34); lop('TOE',19,3.0,.24)
lop('TUx',20,.9,.07); lop('VAI',20,.6,.12); lop('CHAN',20,1.05,.16)
lop('VAI',21,.10,.14); lop('BONG',21,1.50,.14)
lop('SAM',23,.30,.55); lop('SAM',23,3.12,.50); lop('TOE',23,1.0,.18); nhay(23,(4.42,4.86,5.30),'X',.34)
nhay(24,(.16,.56,.96),'X',.34); lop('BAT',24,1.44,.40); bam(24,(2.62,3.16,3.70),.50); nhay(24,(2.68,3.22,3.76),'L',.28,loe=.20)
for i in range(4):
    a=1.32*i; bam(25,[a+.12,a+.32,a+.52],.22); nhay(25,[a+.15,a+.35,a+.55],'L',.16); nhay(25,[a+.76,a+.96,a+1.16],'X',.17)
lop('TUx',25,2.70,.12)
bam(28,(.92,1.28,1.64),.60); nhay(28,(.98,1.34,1.70),'L',.26,loe=.20)
bam(29,(.16,.42,.68,1.72,1.98,2.24),.46); nhay(29,(.20,.46,.72),'L',.20); nhay(29,(1.76,2.02,2.28),'L',.15)
for a in(1.05,1.35,2.65,2.95,3.25): lop('TICH',29,a,.26)
lop('VAI',30,.0,.26); chan(30,.10,.72,.16,.30); lop('TAY',30,.78,.42); lop('TAY',30,1.36,.18); lop('THOd',30,1.75,.12)
lop('TRUOT',31,.0,.34)
for a in(1.72,2.34,2.96,3.50): lop('BENG',31,a,.50)
for i,a in enumerate((.15,.30,.46,.58,.74,.86,1.02,1.16,1.30,1.44,1.60)): lop('BONG',32,a,.20)
for i in range(22): lop(f'BAC{i%3}',32,2.02+i*.127+R.uniform(-.02,.02),.13+.006*i)
lop('VAI',33,.25,.20)
lop('HATXI',34,2.46,.62); lop('SUYT',34,3.20,.40)
for i in range(16): lop('BONG',36,.35+i*.155,.14+.004*i)
for a in(1.26,1.80,2.35,2.89): lop('BACn',37,a,.42)
for a in(.30,1.50,2.60): lop('HITd',37,a,.16); lop('THO',37,a+.42,.20)
lop('CUAm',38,.05,.22)
for a in(.35,2.30): lop('NGAY',38,a,.24); lop('HUYT',38,a+1.15,.12)
lop('PHICH',38,4.06,.62)
lop('HIT',39,.08,.26); lop('PHICH',39,.50,.20); lop('GIAY',39,.20,.24); chan(39,1.10,1.42,.10,.26)
lop('CUAm',40,1.0,.05); lop('HITd',40,8.6,.10)
for i in range(4): a=1.27*i; bam(41,[a+.06,a+.22,a+.38],.16); chan(41,a+.42,a+.66,.085,.14); lop('BONG',41,a+.5,.0001)
for a in(2.02,2.56,3.10): lop('GOT',42,a,.62)
for a in(6.20,6.74,7.28): lop('GOS',42,a,.66)
lop('HITd',42,.50,.12); lop('THO',42,.95,.10); lop('HIT',42,4.45,.16); lop('THOd',42,4.95,.10)
lop('HIT',43,.45,.30)
for a in(2.9,3.3,3.75,4.3,4.75): lop('NAC',43,a,.07)
lop('HAI',44,.5,.08); lop('HAI',44,4.9,.07)
bam(45,(.34,.70,1.06)); nhay(45,(.40,.76,1.12),'L',.30,loe=.22); nhay(45,(1.86,2.22,2.58,3.08),'X',.32)
LOP[:]=[q for q in LOP if q[2]>-75]
K={'giong':0.9,'muc':{'nhac':-21.5,'nuoc':-60,'gio':-45,'de':-41,'lui':4.2}}
K['nuoc']=[.0]*n; K['nuoc'][0]=.02; K['gio']=[.10]*n
for s,v in{1:.35,3:.4,6:.6,9:.4,19:.5,21:.5,22:.3,23:1.0,24:.5,25:.35,26:.3,27:.6,35:.4,36:.5,44:.5,45:.3}.items(): K['gio'][s-1]=v
K['de']=[0]*n
for s,v in{7:.05,8:.7,31:.4}.items(): K['de'][s-1]=v
K['capto']=.86; K['cap']=[[p(5,.55),.42,.82],[p(7,3.52),.5,1.25],[p(38,4.16),.6,1.1],[p(45,6.22),1.0,1.0]]
K['cop']=[[p(39,.46),.3]]; K['keng']=[[p(2,1.9),.10,1568]]
K['bop']=[[p(11,3.45),.4],[p(38,4.07),.5]]
K['bum']=[[p(7,3.32),.32,.5],[p(15,1.46),.20,.6],[p(36,.35),.18,.9]]
K['vut']=[[p(1,.0),.30,.4],[p(2,.35),.28,.7],[p(3,2.55),.25,.5],[p(6,.20),1.3,.5],[p(9,1.30),.25,.5],[p(9,2.42),.30,.7],[p(13,2.25),.3,.3],[p(16,1.42),.2,.35],[p(17,1.95),.22,.6],[p(19,.62),.5,.8],[p(19,1.55),.25,.8],[p(21,1.40),.25,.5],[p(23,.0),.35,.6],[p(34,1.3),.3,.25],[p(36,.6),2.4,.30],[p(38,1.0),.5,.35],[p(38,3.30),.35,.5],[p(39,1.06),.22,.7],[p(39,3.24),.22,.6],[p(45,1.45),.25,.4],[p(45,5.66),.25,.5]]
K['thoi']=[[p(32,1.5),1.4,.15]]; K['soat']=[[p(12,.0),.4],[p(16,1.0),.3],[p(28,.3),.3],[p(39,.35),.35],[p(43,3.1),.25]]
K['ket']=[[p(5,.2),.5,210,280,.35],[p(5,1.5),.5,280,200,.3],[p(7,2.95),.36,180,320,.5],[p(35,.4),.5,220,280,.2],[p(38,.05),.7,190,330,.45],[p(40,.6),.4,320,280,.22],[p(42,4.5),.3,300,260,.15],[p(36,1.5),.5,210,270,.15]]
K['buoc']=[[p(30,.0),p(30,.70),.15,.5]]; K['tong']=[]
K['nap']=[[p(16,1.75),.45],[p(16,2.12),.45],[p(28,2.9),.35],[p(28,3.7),.35],[p(28,4.6),.3],[p(30,1.9),.35],[p(30,2.5),.35],[p(37,.45),.4],[p(37,1.35),.4],[p(37,2.25),.4],[p(37,3.05),.45],[p(38,.75),.4]]
K['phin']=[[p(2,1.55),.22],[p(14,2.90),.3],[p(17,2.06),.5],[p(20,.0001),.0],[p(38,3.72),.35],[p(39,4.75),.3]]; K['phin']=[q for q in K['phin'] if q[1]>0]
K['po']=[[p(15,.04),.35],[p(26,1.0),.2]]; K['chuong']=[[p(14,2.05),.35],[p(36,2.9),.4],[p(44,5.2),.25]]
K['coi']=[]; K['te_nuoc']=[[p(18,2.35),.16],[p(18,3.55),.16]]
K['trong']=[[p(31,.0),p(31,1.6),.38,.25,.45],[p(32,2.0),E(32),.48,.25,.6]]
K['lop']=LOP
for k in('phao','dan','giot','gam','bot','xeo','hut','go','ot','cruop','nhai','mua'): K[k]=[]
# ---- NHẠC THEO CẢNH (bản 4). Cảnh vui: ban guitar bản 3. Cảnh còn lại viết riêng, đều mọc ra từ sáu nốt: mi sol si · rê si sol
C=lambda a,z,hop,mel=None,**q:dict(a=a,z=z,hop=hop,mel=mel,**q)
a_=lambda s,i,lui=.05:p(s,round(A(s,i)-lui,2)); b_=lambda s,i,lui=.0:p(s,round(B(s,i)+lui,2))
K['dango']={'v':4,'bpm':152,'swing':.57,'canhto':1.12,'doan':[
 [4.0,E(4),0,'lo','day',1.0],[5.0,E(5),8,'ngat','day',.85],[7.0,p(7,2.78),0,'ngat','ren',.62],
 [10.0,a_(10,1),0,'ngat','ren',.60],[p(11,.0),p(11,3.40),0,'ngat','day',.80],[12.0,E(12),8,'ngat','ren',.75],
 [14.0,p(14,.0001),0,'ngat','ren',.0],[p(14,2.74),E(14),4,'ngat','ren',.50],[18.0,E(18),0,'ngat','day',1.22],
 [34.0,p(34,2.44),4,'ngat','ren',.50],[p(38,2.24),p(38,3.70),8,'ngat','ren',.50],[p(38,4.45),E(38),0,'lo','ren',.40],[39.0,p(39,3.28),0,'ngat','ren',.62]],
 'canh':[
 C(1.0,E(1),'Em:4','c E3:4',lop={'s':.5,'b':.4},muc=.80,len=[.5,1.1],vang=.25),                                                            # mở: đêm, ba nốt đèn nổi trên nền trầm
 C(p(3,.0),E(3),'C:2 Em:2','c G3:2 E3:2',lop={'s':.5,'h':.22},muc=.80,len=[.7,1.2],vang=.6),                                                # ngoài khơi trả lời
 C(6.0,p(6,1.66),'G:1 D:1 C:1 D:1','v B4:1 D5:1 E5:1 F#5:1',lop={'s':.8,'b':.7,'t':.45},muc=1.10,len=[.5,1.2],vang=.25),                     # oai rồi khựng
 C(8.0,E(8),'Em:2 Am:2 Em:2 D:2','p E4:.5 G4:.5 B4:1 -:2 D5:.5 B4:.5 G4:1 -:2',lop={'n':.38,'b':.25},muc=.66,vang=.5),                       # chuyện con mắt, rón rén
 C(p(9,2.48),E(9),'Em:2 Am:1 D:1',None,lop={'n':.7,'b':.5},muc=.80,len=[1.1,.5],vang=.4),                                                    # tụi nhỏ chạy tứ tán
 C(p(14,1.5),p(14,2.72),'G:1 C:1','o B4:.5 D5:.5 G5:1',lop={'s':.6,'g':.5},muc=.85,vang=.25),                                               # ổng cười: ấm một giây
 C(15.0,E(15),'Em:1 C:1 Am:1 D:1','c E3:.5 G3:.5 C4:.5 G3:.5 A3:.5 C4:.5 D4:1',lop={'n':.9,'s':.5,'b':.7,'t':.5},muc=1.05,len=[.7,1.2],vang=.15), # ma biển: kịch tính kiểu hài
 C(16.0,p(16,2.30),'Em:2 Am:2','c E3:.5 -:.5 G3:.5 -:.5 A3:.5 -:.5 C4:1',lop={'n':.30},muc=.62,len=[1,.7],vang=.15),                        # mon men
 C(p(17,2.0),E(17),'Em:1 Am:1 D:2',None,lop={'n':.6,'b':.5},muc=.72,len=[1.1,.6],vang=.3),
 C(p(19,.10),p(19,1.58),'Em:2','c E3:2',lop={'s':.45,'b':.6,'t':.55},muc=.85,len=[.5,1.2],vang=.1),                                          # một nốt trầm, chiếc ghe lao tới
 C(p(19,2.60),E(19),'Em:2 C:2','c B3:1 G3:1 E3:2',lop={'s':.5},muc=.66,len=[1.1,.5],vang=.9),                                               # ghe lướt qua
 C(p(20,.3),E(20),'Em:2 C:2 G:2 D/F#:2 Em:2','g E4:1 G4:1 B4:2 D5:1 B4:1 G4:2 F#4:1 E4:1',lop={},muc=.74,len=[.9,1],vang=1.1),                 # một cây đàn
 C(22.0,E(22),'G:2 Em:2 C:2 D:2','g -:1 E4:.5 G4:.5 B4:2 D5:.5 B4:.5 G4:1 A4:2',lop={'g':.75,'s':.28},muc=.78,vang=.9),                      # bạn ông đó
 C(23.0,p(23,4.30),'Em:2 C:2 Am:2 D/F#:1','c E3:.5 G3:.5 B3:1 C4:.5 B3:.5 G3:1 A3:1 E4:1 D4:1',lop={'s':.75,'b':.6,'t':.4},muc=1.15,len=[.8,1.1],vang=.5), # bão
 C(p(24,1.45),E(24),'C:2 G/B:2 Am:2 G:2','p -:1 E4:.5 G4:.5 B4:2 D5:.5 B4:.5 G4:3',mel2='s C4:2 D4:2 C4:2 B3:2',lop={'s':.5,'p':.25},muc=.95,len=[.6,1.1],vang=.9), # lần đầu chào nhau
 C(25.0,E(25),'Em:2 C:2 G:2 D:2','v B4:2 C5:2 D5:2 A4:2',lop={'s':.55},muc=.72,len=[.8,1],vang=.9),                                         # năm tháng như nhịp thở
 C(26.0,b_(26,1,-.1),'C:2 G/B:2 Am:2','p E5:.5 D5:.5 B4:1 D5:.5 B4:.5 G4:1 A4:2',lop={'g':.45},muc=.66,len=[1,.6],vang=1.0),                 # ngưng trước câu trả lời
 C(b_(26,2,-.55),E(26),'G:2','o G5:1 B5:1',lop={'s':.5},muc=.55,len=[.7,1],vang=.9),
 C(27.0,E(27),'Em:2 C:2 G:2 D:2 G:2','c E3:.66 G3:.66 B3:.68 -:2 E3:.66 G3:.66 B3:.68 -:2 G3:2',mel2='v -:2 D5:.66 B4:.66 G4:.68 -:2 D5:.66 B4:.66 A4:.68 G4:2',lop={'s':.55,'h':.18},muc=1.0,len=[.7,1.1],vang=1.0), # hai câu nhạc gọi nhau qua khoảng tối
 C(p(30,.0),E(30),'Em:4','c E3:4',lop={'s':.35,'t':.18},muc=.72,len=[.45,1.15],vang=.15),                                                    # một nốt kéo dài
 C(31.0,p(31,1.60),'Em:1 C:1 D:1 Em:1','v E4:.25 G4:.25 B4:.5 E4:.25 G4:.25 B4:.5 F#4:.25 A4:.25 D5:.5 E5:1',lop={'n':.95,'b':.7,'s':.35},muc=1.12,len=[.8,1.2],vang=.1), # trượt thang
 C(p(31,1.62),E(31),'Em:2 D:2',None,lop={'n':.75,'b':.7,'t':.4},muc=.95,len=[.9,1.1],vang=.1),
 C(32.0,E(32),'Em:2 C:2 G:2 D:2','c E3:.66 G3:.66 B3:.68 C4:2 B3:.66 D4:.66 G4:.68 F#4:2',mel2='v -:4 D5:2 F#5:2',lop={'s':.8,'n':.55,'b':.7,'t':.45,'h':.3},muc=1.22,len=[.45,1.3],vang=.35), # cả đảo leo lên
 C(33.0,E(33),'G:2 Em:2 C:2 D:2 G:2','g B4:1 D5:1 B4:1 G4:1 E4:1 G4:1 A4:2 G4:2',lop={},muc=.80,vang=.9),                                   # một cây đàn: giữ cho ông đi
 C(35.0,E(35),'C:2 G/B:2 Am:1 D:1 G:2','v E4:.5 G4:.5 B4:1 D5:1 B4:1 C5:1 F#5:1 G5:2',mel2='c C3:2 B2:2 A2:1 D3:1 G3:2',lop={'s':.85,'h':.4,'b':.4},muc=1.15,len=[.55,1.25],vang=.5), # ngó lại đèn mình
 C(36.0,E(36),'G:2 D/F#:2 C:2 D:2','v E5:.5 G5:.5 B5:1 A5:1 F#5:1 D5:.5 E5:.5 G5:1 A5:1 D6:1',mel2='c G3:2 F#3:2 E3:2 D3:2',lop={'s':1.0,'h':.55,'b':.75,'t':.6,'n':.35,'g':.5},muc=1.55,len=[.5,1.25],vang=.12), # CAO TRÀO: con đường trên biển
 C(p(38,.0),p(38,1.95),'Em:2','c E3:2',lop={'s':.4,'t':.35},muc=.66,len=[.6,1.1],vang=.05),                                                  # căng…
 C(p(39,3.9),E(39),'C:2 G:2','p E4:.66 G4:.66 B4:2.68',lop={'s':.3},muc=.62,len=[.7,1],vang=.9),                                             # ở đây nè
 C(40.0,E(40),'Em:4 C:4 G:4 D:4','p B4:4 G4:4 D5:4 A4:4',lop={'s':.12},muc=.52,len=[1,.9],vang=1.0),                                         # mỏng: mỗi hơi thở một nốt dương cầm
 C(41.0,E(41),'Em:1 G:1 C:1 G:1','g E4:.33 G4:.33 B4:.34 D5:.33 B4:.33 G4:.34 E4:.33 G4:.33 B4:.34 D5:.33 B4:.33 G4:.34',lop={'g':.22},muc=.80,vang=.5), # một cây đàn lo cả hai câu
 C(p(43,.9),E(43),'C:1 G/B:1 Am:1 D:1 G:2','v E4:.66 G4:.66 B4:.68 D5:.66 B4:.66 G4:2.68',mel2='c C3:1 B2:1 A2:1 D3:1 G3:2',lop={'s':1.0,'h':.35,'b':.5},muc=1.28,len=[.5,1.2],vang=.8), # cả dàn dây
 C(44.0,E(44),'G:2 C:2 Em:2 D:2 G:2','v B4:.66 D5:.66 G5:.68 E5:2 D5:.66 B4:.66 G4:.68 A4:2 G4:2',mel2='c G3:2 E3:2 B3:2 F#3:2 G3:2',lop={'s':.85,'h':.4,'p':.35,'b':.45},muc=1.10,len=[.8,1.1],vang=1.0), # bình minh
 C(45.0,p(45,3.3),'Em:2 C:2','c E3:2 G3:2',lop={'s':.5,'b':.4},muc=.74,len=[.8,1],vang=.3),
 C(p(45,3.9),p(45,6.05),'Em:2 D:1','p G4:.5 -:.5 B4:.5 -:.5 D5:1',lop={'n':.35},muc=.58,vang=.1)],
 'le':[[p(2,.45),'E3',.10,.55],[p(2,1.62),'B3 A#3',.28,.5],[p(7,3.0),'G3 E3',.16,.45],[p(17,1.85),'A#4',.1,.45],[p(38,3.74),'E4 C#4',.14,.45]],
 'vuot':[[p(36,3.2),'G3 B3 D4 G4 B4 D5',.07,.4]]}
K['dango']['doan']=[q for q in K['dango']['doan'] if q[5]>0]
json.dump(K,open('scenes/ngon-den-nhay-ba-cai.nen.json','w'),ensure_ascii=False,indent=0); print('lop',len(LOP))

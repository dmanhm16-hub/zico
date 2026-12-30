# NHẠC CHỦ ĐỀ XÓM LÁ: điện tử phiêu lưu, bí ẩn, lí lắc. Tự sáng tác và tổng hợp từng nốt, không dùng mẫu thu sẵn.
# python3 nhac_chu_de.py dai|ngan [khong-giai-dieu] ra.wav     (dai: 40 ô nhịp = 75 s; ngan: 16 ô nhịp = 30 s). Lặp liền tuyệt đối vì mọi đuôi tiếng vòng về đầu.
import sys,numpy as np,subprocess
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=48000; BPM=128; B=60/BPM; S16=B/4; BAR=4*B
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def note(s):
    m=NO[s[0]]; i=1
    if s[1] in'#b': m+=1 if s[1]=='#' else -1; i=2
    return m+12*(int(s[i:])+1)
hz=lambda m:440*2**((m-69)/12)
R=np.random.default_rng(2027); TAU=2*np.pi
F=lambda x,k,f,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
# ===== BẢN PHỔ: 16 bước mỗi ô nhịp, '.' ngân, '-' nghỉ, '>' trượt tới nốt sau
A=["A4 . C5 - E5 . - G#5 A5 . - - E5 F5 D5 .","C5 . - B4 C5 D5 - - Eb5 . E5 - - - A4 -","F5 . A5 - C6 . - B5 A5 . - - F5 G5 E5 .","D5 . - C5 D5 E5 - - G#5 . B5 - - - - -",
   "A4 . C5 - E5 . - G#5 A5 . - - E5 F5 D5 .","B4 . - A4 B4 D5 - - G5 . B5 - - - D5 -","Bb5 . - A5 F5 - D5 - Bb4 - D5 - F5 . A5 .","G#5 - - E5 - - D5 - B4 . G#4 . - - - -"]
CA=['Am','Am','F','E7','Am','G','Bb','E7']
Bm=["C6 - A5 C6 - A5 F5 - C6 - A5 - D6 . C6 -","B5 - G5 B5 - G5 D5 - B5 - G5 - C6 . B5 -","A5 - E5 A5 - E5 C5 - A5 B5 C6 - E6 . . -","D6 - C6 - G5 - - E5 G5 . - - - - - -",
   "C6 - A5 C6 - A5 F5 - C6 - A5 - D6 . C6 -","B5 - G5 B5 - G5 D5 - B5 - G5 - F6 . D6 -","G#5 A5 B5 - G#5 A5 B5 - D6 - B5 - G#5 - E5 -","E5 F5 G#5 A5 B5 C6 D6 E6 - - - - - - - -"]
CB=['F','G','Am','C','F','G','E7','E7']
HA={'Am':'A C E','F':'F A C','E7':'E G# B D','G':'G B D','Bb':'Bb D F','C':'C E G','Dm':'D F A'}
def hop(c,lo): return sorted(lo+((note(x+'4')-lo)%12) for x in HA[c].split())
# trầm nhún: (bước, nốt so với gốc, dài) ; hai mẫu thay nhau cho khỏi đều đều
TR1=[(0,0,2),(3,0,1),(4,12,1),(7,0,1),(8,7,1),(10,12,2),(13,10,1),(14,7,1)]; TR2=[(0,0,2),(3,12,1),(6,0,1),(7,1,1),(8,0,1),(11,12,1),(12,7,1),(14,0,2)]
# bố cục: (kiểu, số ô nhịp)
BC={'dai':[('mo',4),('A',8),('B',8),('ngo',4),('don',4),('A2',8),('ket',4)],'ngan':[('A',8),('ngo',2),('don',2),('A2',4)]}
class Bo:
    """đường tiếng vòng tròn: đuôi vượt cuối quay về đầu"""
    def __init__(s,N): s.N=N; s.x=np.zeros((2,N))
    def add(s,t,y,g=1.,p=0.):
        i=int(round(t*SR)); n=len(y)
        if n>s.N: y=y[:s.N]; n=s.N
        k=(i+np.arange(n))%s.N; s.x[0,k]+=y*g*np.cos((p+1)*np.pi/4); s.x[1,k]+=y*g*np.sin((p+1)*np.pi/4)
def ep(n,a,d,r=.01): q=np.arange(n)/SR; return np.minimum(1,q/a)*np.exp(-q*d)*np.clip((n/SR-q)/r,0,1)
def song(f,n,kieu='saw',top=9000,pw=.5,ph=0.):    # f: số hoặc mảng tần số ; cộng hoạ âm nên không răng cưa
    f=np.broadcast_to(np.asarray(f,float),(n,)); p=TAU*np.cumsum(f)/SR+ph; y=np.zeros(n); K=int(min(60,top/f.max()))
    for h in range(1,max(1,K)+1):
        a=1/h if kieu=='saw' else (np.sin(np.pi*h*pw)*2/h); y+=a*np.sin(h*p)*(np.clip((top*1.1-h*f)/(top*.35),0,1))
    return y*.55
def tru(x,f0,f1,d,q=.0):                          # lọc thấp mở/đóng theo phong bì: trộn 3 dải
    n=len(x); t=np.arange(n)/SR; e=f1+(f0-f1)*np.exp(-t*d); K=[260,700,1700,4200,9500]; L=[F(x,'low',k) for k in K]; pos=np.interp(np.log(e),np.log(K),np.arange(5)); return sum(L[i]*np.clip(1-np.abs(pos-i),0,1) for i in range(5))
KHO={}
def C(k,f):
    if k not in KHO: KHO[k]=f()
    return KHO[k]
def lead(m,d,m0=None):
    n=int((d+.10)*SR); q=np.arange(n)/SR; g=(m0-m)*np.exp(-q*38) if m0 else -.6*np.exp(-q*60); v=.13*np.sin(TAU*5.8*q)*np.clip((q-.16)/.2,0,1); f=hz(m+g+v)
    x=.8*song(f,n,'pulse',9500,.30)+.45*song(f*1.006,n,'saw',8000,ph=1.)+.30*np.sin(TAU*np.cumsum(f*2)/SR)*np.exp(-q*9); return tru(x,7500,2300,9)*np.minimum(1,q/.004)*(.55+.45*np.exp(-q*6))*np.clip((d+.06-q)/.06,0,1)
def tram(m,d,tr=0):
    n=int((d+.04)*SR); q=np.arange(n)/SR; f=hz(m+tr*np.exp(-q*30)); w=np.sin(TAU*np.cumsum(f)/SR); x=.75*song(f,n,'pulse',3200,.42)+.35*np.sin(TAU*np.cumsum(f)/SR+2.6*np.exp(-q*16)*np.sin(TAU*np.cumsum(f*2)/SR)); return np.tanh(1.5*(tru(x,2600,380,13)+.62*w))*np.minimum(1,q/.004)*np.clip((d+.03-q)/.03,0,1)*(.5+.5*np.exp(-q*4))
def gay(m,d=.22,sg=1.):                           # tiếng gảy số cho rải nốt
    n=int(d*SR); q=np.arange(n)/SR; f=hz(m); return (np.sin(TAU*f*q+1.8*sg*np.exp(-q*30)*np.sin(TAU*f*3*q))+.3*song(f,n,'pulse',7000,.25))*ep(n,.002,13)
def pad(ms,d):
    n=int((d+.7)*SR); q=np.arange(n)/SR; o=np.zeros(n)
    for m in ms:
        for det in(-.09,.0,.10): o+=song(hz(m+det),n,'saw',2600,ph=R.uniform(0,6))
    return F(o,'low',1500)*np.minimum(1,q/.35)*np.clip((d+.7-q)/.7,0,1)/len(ms)
# ===== trống, tiếng số
q_=np.arange(int(.5*SR))/SR; NZ=R.normal(size=len(q_))
KICK=(np.sin(TAU*(47*q_+4.6*(1-np.exp(-q_*36))))*np.exp(-q_*9)+.18*F(NZ,'low',3200)*np.exp(-q_*220))*np.minimum(1,q_/.0015); 
CLAP=F(NZ,'band',[900,5200])*sum(np.exp(-np.clip(q_-o,0,9)*(170 if j<2 else 22))*(q_>=o) for j,o in enumerate((0,.011,.023)))*.55+.4*np.sin(TAU*195*q_)*np.exp(-q_*30)
SNR=.6*F(NZ,'band',[1100,7000])*np.exp(-q_*26)+.55*np.sin(TAU*(178*q_+1.1*(1-np.exp(-q_*40))))*np.exp(-q_*22)
HAT=F(NZ,'high',7600)*np.exp(-q_*75)*np.minimum(1,q_/.001); HATM=F(NZ,'high',6800)*np.exp(-q_*15)*np.minimum(1,q_/.001); LAC=F(NZ,'band',[4800,9800])*np.exp(-q_*50)*np.minimum(1,q_/.012)
MO1=(np.sin(TAU*920*q_)+.6*np.sin(TAU*1510*q_))*np.exp(-q_*42); CHUONG=(song(563,len(q_),'pulse',7000)+song(845,len(q_),'pulse',7000))*np.exp(-q_*15)
def tom(f): return np.sin(TAU*(f*q_+f*.05*(1-np.exp(-q_*30))))*np.exp(-q_*9)+.08*F(NZ,'low',2000)*np.exp(-q_*60)
def bip(f0,f1,d,k=6): n=int(d*SR); u=np.arange(n)/n; y=np.sin(TAU*np.cumsum(f0*(f1/f0)**u)/SR); y=np.round(y*k)/k; return F(y,'low',9000)*np.sin(np.pi*np.clip(u*1.02,0,1))**.4
def du_lieu(n=7): y=np.zeros(int(n*S16/2*SR)+10); [np.add.at(y,np.arange(int(.026*SR))+int(i*S16/2*SR),bip(*(lambda f:(f,f*R.uniform(.7,1.5)))(float(R.choice([880,1320,1760,2217,2637,3520]))),.026)) for i in range(n) if R.random()<.8]; return y
def dang(d,len_=1):  # lên dần: ồn + cao độ
    n=int(d*SR); u=np.arange(n)/n; x=R.normal(size=n); K=[500,1200,2800,6000,12000]; L=[F(x,'band',[k*.6,min(k*1.4,22000)]) for k in K]; p=u*4 if len_>0 else (1-u)*4; return (sum(L[i]*np.clip(1-np.abs(p-i),0,1) for i in range(5))*.7+.22*np.sin(TAU*np.cumsum(220*2**(2*(u if len_>0 else 1-u)))/SR)*(1+.6*np.sign(np.sin(TAU*np.cumsum(4+20*u**2)/SR))))*(u**1.7 if len_>0 else (1-u)**2.2)
def va(): n=int(1.7*SR); q=np.arange(n)/SR; x=R.normal(size=n); return np.sin(TAU*(38*q+5*(1-np.exp(-q*14))))*np.exp(-q*3.0)+.35*F(x,'low',1400)*np.exp(-q*5)+.10*F(x,'high',5000)*np.exp(-q*3.2)
def boing(d=.55): n=int(d*SR); q=np.arange(n)/SR; f=hz(52+7*np.exp(-q*4)+3.2*np.sin(TAU*(9*q+6*q*q))*np.exp(-q*3)); return song(f,n,'pulse',5000,.35)*ep(n,.003,4,.05)
def truot(m0,m1,d): n=int(d*SR); u=np.arange(n)/n; f=hz(m0+(m1-m0)*u**1.3+.25*np.sin(TAU*7*u*d)); return (np.sin(TAU*np.cumsum(f)/SR)+.25*np.sin(TAU*2*np.cumsum(f)/SR))*np.minimum(1,u*30)*np.clip((1-u)*12,0,1)
def nguoc(y): return y[::-1]
def lam(kieu='dai',gd=1):
    bc=BC[kieu]; NB=sum(n for _,n in bc); N=int(round(NB*BAR*SR)); D,BA,LE,AR,PA,FX=[Bo(N) for _ in range(6)]; KT=[]
    sw=lambda i:i*S16+(S16*.10 if i%2 else 0)     # nhún nhẹ ở móc kép lẻ
    def cho_lead(t0,dong,g,o=0,chong=0):
        x=dong.split(); i=0; m0=None
        while i<16:
            if x[i] in'-.': i+=1; m0=None if x[i-1]=='-' else m0; continue
            d=1
            while i+d<16 and x[i+d]=='.': d+=1
            m=note(x[i])+o; LE.add(t0+sw(i),C(('l',m,d,m0),lambda:lead(m,d*S16*.92,m0)),g*R.uniform(.92,1),-.06)
            if chong: LE.add(t0+sw(i),C(('l',m+12,d),lambda:lead(m+12,d*S16*.8)),g*.22,.35)
            m0=m if d==1 else None; i+=d
    def cho_tram(t0,c,mau,g=1,ngan=1.):
        go=hop(c,33)[0]; go=33+((note(HA[c].split()[0]+'1')-33)%12); go=go-12 if go>40 else go
        for s,m,d in mau: BA.add(t0+sw(s),C(('b',go+m,d,m==12),lambda:tram(go+m,d*S16*.86*ngan,-5 if m==12 else 0)),g*R.uniform(.92,1))
    def cho_rai(t0,c,g,sg,buoc=1,lo=69):
        h=hop(c,lo); h=h+[h[0]+12,h[1]+12]; th=[0,2,1,3,2,4,1,3,0,2,4,1,3,2,1,2]
        for i in range(0,16,buoc): m=h[th[i]%len(h)]; AR.add(t0+sw(i),C(('g',m,round(sg,1)),lambda:gay(m,.22,sg)),g*R.uniform(.7,1)*(1.15 if i%4==0 else .8),(-.55,.55)[i//buoc%2])
    def trong(t0,b,muc,cuoi=0):
        for s in ((0,4,8,12) if muc>1 else (0,8)): D.add(t0+s*S16,KICK,.92); KT.append(t0+s*S16)
        if muc>1 and b%2: D.add(t0+sw(7),KICK,.45)
        for s in(4,12): D.add(t0+s*S16,CLAP,.42,.05)
        for s in range(16):
            if s%4==2: D.add(t0+sw(s),HATM if muc>2 and s==14 else HAT,.17,.3)
            elif muc>1: D.add(t0+sw(s),HAT,.055+.03*(s%2),.3)
            if muc>1: D.add(t0+sw(s),LAC,.05 if s%2 else .09,-.35)
        for s in((3,6,11) if b%2==0 else (3,9,14)): D.add(t0+sw(s),MO1,.10,-.5)
        if muc>1: D.add(t0+sw(15),SNR,.13,.1); b%4==1 and D.add(t0+sw(10),SNR,.10,.1)
        if cuoi:
            for j,s in enumerate((10,11,12,13,14,15)): D.add(t0+sw(s),tom([210,210,165,165,120,95][j]),.30,(-.5,.5)[j%2]*(1-j/6))
    b0=0
    for ki,(k,n) in enumerate(bc):
        t=b0*BAR
        if k=='mo':                                     # bí ẩn: đồng hồ tích tắc, rải nốt mở dần, trầm hỏi
            CH=['Am','Bb','Am','E7']
            PA.add(t,pad(hop('Am',57),BAR*2),.26); PA.add(t+2*BAR,pad(hop('Bb',57)[:2]+[64],BAR*2),.24)
            for b in range(4):
                cho_rai(t+b*BAR,CH[b],.10+.035*b,.3+.35*b,2 if b<2 else 1)
                for s in(0,4,8,12): D.add(t+b*BAR+s*S16,MO1,.13 if s%8 else .18,(-.4,.4)[s//4%2])
                cho_tram(t+b*BAR,CH[b],[(0,0,2),(3,0,1),(10,1 if b%2 else 7,1),(11,0,2)],.75)
                FX.add(t+b*BAR+13*S16,du_lieu(6),.09,(-.7,.7)[b%2])
                if b>1: D.add(t+b*BAR,KICK,.8); D.add(t+b*BAR+8*S16,KICK,.8); KT.extend([t+b*BAR,t+(b+.5)*BAR])
            for s,x in((0,'A5'),(6,'E5'),(8,'F5'),(11,'D#5'),(12,'E5')): LE.add(t+BAR+sw(s),gay(note(x),.4,.6),.34,.2)      # nhá trước một mẩu, chưa lộ
            FX.add(t+2*BAR,dang(2*BAR-S16*2),.30); FX.add(t+4*BAR-2*S16,bip(300,2600,2*S16*.9),.12)
        if k in('A','A2'):
            to=k=='A2'; FX.add(t,va(),.42); n8=n
            for b in range(n8):
                q=b if n8==8 else (b if b<2 else b+4); cho_lead(t+b*BAR,A[q],.50,0,to); cho_tram(t+b*BAR,CA[q],TR1 if b%2==0 else TR2)
                trong(t+b*BAR,b,3 if to else (2 if b>1 or kieu=='ngan' else 1),b==n8-1 and k=='A'); PA.add(t+b*BAR,C(('p',CA[q]),lambda:pad(hop(CA[q],57),BAR*.96)),.20 if to else .13)
                if to or b>3: cho_rai(t+b*BAR,CA[q],.085 if to else .06,.8,1)
                if b%4==1: FX.add(t+b*BAR+12*S16,du_lieu(8),.085,.6)
                if b%4==3 and b<n8-1: FX.add(t+b*BAR+12*S16,bip(1900,240,3*S16),.12,-.4)
            FX.add(t+(n8-1)*BAR+12*S16,truot(76,52,3.4*S16),.20)      # tuột dốc: câu đùa cuối đoạn
            if n8==8: FX.add(t+4*BAR-nguoc(va()).size/SR,nguoc(va()),.16)
        if k=='B':
            FX.add(t,va(),.38)
            for b in range(8):
                cho_lead(t+b*BAR,Bm[b],.44,0,b>3); cho_tram(t+b*BAR,CB[b],TR2 if b%2==0 else TR1) if b<7 else cho_tram(t+b*BAR,'E7',[(0,0,1),(2,4,1),(4,7,1),(6,10,1)])
                if b<7: trong(t+b*BAR,b,3); cho_rai(t+b*BAR,CB[b],.085,1.,1)
                else: [D.add(t+b*BAR+s*S16,SNR,.20+.03*s,.0) for s in range(8)]; D.add(t+b*BAR+8*S16,KICK,.9); KT.append(t+b*BAR+8*S16)
                PA.add(t+b*BAR,C(('p',CB[b]),lambda:pad(hop(CB[b],57),BAR*(.96 if b<7 else .45))),.18)
                if b in(1,5): D.add(t+b*BAR+sw(14),CHUONG,.10,.4)
                if b in(3,): FX.add(t+b*BAR+10*S16,du_lieu(12),.11,-.5); cho_tram(t+b*BAR,'C',[(10,12,1),(11,16,1),(12,19,1),(14,24,2)],.5)
            FX.add(t+7*BAR+10*S16,boing(),.24,.1)                      # đứng hình rồi "boing"
        if k=='ngo':                                     # ngớ ngẩn, hồi hộp: rón rén, sai nốt, hụt chân
            CH=['Am','Bb','Am','E7'] if n==4 else ['Am','E7']
            for b in range(n):
                tt=t+b*BAR; cho_tram(tt,CH[b],[(0,0,1),(4,3 if CH[b]=='Am' else 4,1),(8,7,1),(12,6 if b%2==0 else 1,1)],.9,.7)
                for s in(4,12): D.add(tt+s*S16,CLAP,.20,-.1)
                for s in(2,6,10,14): D.add(tt+s*S16,MO1,.15,(-.5,.5)[s//4%2])
                for s,x in(((2,'C6'),(3,'B5'),(6,'Eb6'),(10,'A5')),((2,'D6'),(3,'C#6'),(6,'F6'),(11,'G#5')))[b%2]: LE.add(tt+sw(s),gay(note(x),.35,1.3),.32,(-.4,.4)[s%2])
                FX.add(tt+12*S16,[truot(64,71,2*S16),truot(72,60,3*S16),du_lieu(8),boing(.45)][b if n==4 else b*3],[.15,.17,.11,.22][b if n==4 else b*3],(.5,-.5)[b%2])
            PA.add(t,pad([45,52,57],n*BAR*.9),.18)
        if k=='don':                                     # dồn lên rồi NÍN nửa ô trước khi nổ
            for b in range(n):
                tt=t+b*BAR; w=(b+1)/n; cho_rai(tt,['F','G','Bb','E7'][b+(4-n)],.07+.09*w,.3+1.1*w,1 if w>.4 else 2)
                for s in range(0,16,4 if w<=.5 else 2):
                    if b<n-1 or s<8: D.add(tt+s*S16,SNR,.12+.22*w,(-.2,.2)[s//2%2])
                for s in(0,4,8,12):
                    if b<n-1 or s<8: D.add(tt+s*S16,KICK,.75); KT.append(tt+s*S16)
                if b<n-1 or 1: cho_tram(tt,['F','G','Bb','E7'][b+(4-n)],[(s,0 if s%4==0 else 12,1) for s in range(0,16 if b<n-1 else 8,2)],.7)
                PA.add(tt,pad(hop(['F','G','Bb','E7'][b+(4-n)],57),BAR*(.96 if b<n-1 else .45)),.14+.10*w)
            for j in range(4): D.add(t+(n-1)*BAR+(4+j)*S16+S16/2,SNR,.2+.04*j)
            FX.add(t,dang(n*BAR-8*S16),.42); FX.add(t+n*BAR-7*S16,truot(57,57,.12),.18); FX.add(t+n*BAR-4*S16,truot(57,69,.16),.20)   # "tít… tít?" trong khoảng nín
        if k=='ket':                                     # hạ dần, trao về đầu
            CH=['F','E7','Am','Am']
            for b in range(4):
                tt=t+b*BAR; cho_lead(tt,["F5 . A5 - C6 . - B5 A5 . - - F5 - - -","E5 . G#5 - B5 . - D6 B5 . - - G#5 - - -","A5 . - E5 - - C5 - A4 . - - - - - -","- - - - - - - - - - - - - - - -"][b],.40-.05*b); cho_tram(tt,CH[b],TR1 if b<2 else [(0,0,2),(3,0,1),(10,7,1),(11,0,2)],1-.08*b)
                trong(tt,b,2 if b<2 else 1) if b<3 else [D.add(tt+s*S16,MO1,.16,(-.4,.4)[s//4%2]) for s in(0,4,8,12)]
                PA.add(tt,pad(hop(CH[b],57),BAR*.96),.16); cho_rai(tt,CH[b],.07,.9-.2*b,1 if b<2 else 2)
            FX.add(t+3*BAR,dang(BAR*.8,-1),.16); FX.add(t+3*BAR+8*S16,boing(.5),.14,-.3)
        b0+=n
    # nhún theo trống lớn (sidechain), vòng tròn
    t_=np.arange(N)/SR; sc=np.ones(N)
    for k in KT: i=int(k*SR); m=int(.26*SR); ix=(i+np.arange(m))%N; sc[ix]=np.minimum(sc[ix],1-.62*np.exp(-np.arange(m)/SR*13))
    def tron(x,h): f=np.fft.rfft(x,axis=1); return np.fft.irfft(f*np.fft.rfft(h,N,axis=1),N,axis=1)
    def vang(d,lo,hi): n=min(N,int(d*1.2*SR)); q=np.arange(n)/SR; h=np.stack([F(R.normal(size=n),'band',[lo,hi])*np.exp(-6.9*q/d)*np.minimum(1,q/.012) for _ in'LR']); return h/np.sqrt((h**2).sum(1,keepdims=True))
    def nhai(st,fb,g):                              # tiếng nhại nảy trái phải, theo nhịp
        h=np.zeros((2,int(st*S16*SR*7)+10)); [h.__setitem__((j%2,int((j+1)*st*S16*SR)),g*fb**j) for j in range(6)]; return h
    HV,HN=vang(1.5,300,7000),vang(.45,250,9000)
    le=LE.x*1.0; le=le+tron(np.stack([le.mean(0)]*2),nhai(3,.42,.30))*.8+.16*tron(le,HV); ar=AR.x*sc; ar=ar+tron(ar,nhai(3,.4,.25))+.25*tron(ar,HV); pa=PA.x*sc; pa=pa+.35*tron(pa,HV); fx=FX.x+.30*tron(FX.x,HV)+tron(FX.x,nhai(2,.35,.2))*.5; d=D.x+.07*tron(D.x,HN); ba=BA.x*(.35+.65*sc)
    ba=np.stack([ba.mean(0)]*2)
    M=d*.80+ba*.20+le*.80*gd+ar*2.6+pa*.9+fx*1.5
    # hoàn thiện: chạy 3 vòng, lấy vòng giữa để chỗ lặp liền tuyệt đối
    X=np.concatenate([M]*3,1); X=np.stack([F(c,'high',32) for c in X]); X=X-.22*np.stack([F(c,'band',[130,420],1) for c in X])+.45*np.stack([F(c,'high',2600,1) for c in X])
    X/=np.percentile(np.abs(X),99.7); X=np.tanh(1.05*X)/np.tanh(1.05); return X[:,N:2*N],dict(trong=d*.80,tram=ba*.20,lead=le*.80*gd,rai=ar*2.6,pad=pa*.9,fx=fx*1.5),bc
if __name__=='__main__':
    k=sys.argv[1]; gd=0 if 'khong-giai-dieu' in sys.argv else 1; ra=sys.argv[-1]; X,St,bc=lam(k,gd)
    print({n:round(float(20*np.log10(np.sqrt((v**2).mean())+1e-9)),1) for n,v in St.items()}); t=ra+'.tam.wav'; wavfile.write(t,SR,(np.concatenate([X]*3,1).T*.6).astype('f4'))
    i=float([l for l in subprocess.run(['ffmpeg','-hide_banner','-i',t,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('\n') if 'I:' in l][-1].split()[1]); L=X.shape[1]/SR
    subprocess.run(['ffmpeg','-v','error','-y','-i',t,'-af',f'volume={-14-i}dB,aresample=192000,alimiter=limit=-1.6dB:level=0:attack=2:release=60,aresample=48000,atrim=start_sample={X.shape[1]}:end_sample={2*X.shape[1]}','-c:a','pcm_s24le',ra],check=True); import os; os.remove(t); print(ra,round(L,3),'giay',i)

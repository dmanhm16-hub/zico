# Nhạc nền VUI: ban nhạc nhỏ chạy trên MỘT nhịp duy nhất suốt phim (trầm bật, ukulele, mộc cầm, huýt sáo, búng tay, lắc, trống nhẹ).
# nen.json: "vui":{"bpm":126,"doan":[[từ,đến,"kiểu","hợp âm từng ô nhịp",giai điệu]]}
#   kiểu: len = rón rén, tinh nghịch | nhe = nhún nhẹ | vui = đủ ban nhạc | duoi = rượt đuổi gấp đôi | am = ấm áp mà vẫn có nhịp
import numpy as np
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
SR=44100; NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def note(s): return NO[s[0]]+(s[1]=='#')-(s[1]=='b')+12*(int(s[-1])+1)
hz=lambda m:440*2**((m-69)/12)
F=lambda x,k,f,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
HA={'C':(0,4,7),'Am':(9,0,4),'F':(5,9,0),'G':(7,11,2),'Dm':(2,5,9),'Em':(4,7,11),'E7':(4,8,11),'G7':(7,11,5),'C6':(0,4,9)}
# giai điệu: 4 ô nhịp, mỗi ô 8 móc đơn. '.' ngân, '-' nghỉ
GD={'1':"E5 G5 - G5 A5 G5 E5 - | C5 E5 - E5 G5 E5 D5 C5 | A4 C5 - C5 D5 C5 A4 - | D5 . E5 D5 B4 - G4 -",
    '2':"C6 - A5 G5 E5 - G5 - | A5 - G5 E5 C5 - E5 - | F5 A5 - C6 A5 - F5 - | G5 - - G5 D5 E5 G5 -",
    '3':"G5 G5 - E5 G5 - C6 . | A5 A5 - E5 A5 - C6 . | A5 - F5 A5 C6 - A5 - | B5 - D6 - G5 - - -",
    'r':"A4 - C5 - E5 - D#5 E5 | - - C5 - A4 - - - | D5 - F5 - A5 - G#5 A5 | - - G#4 - B4 - E5 -",
    'd':"A5 A5 E5 A5 C6 A5 E5 C5 | D5 D5 A4 D5 F5 D5 A5 F5 | E5 E5 B4 E5 G#5 E5 B5 G#5 | A5 - E5 - C5 - A4 -",
    'a':"E5 . . G5 . . E5 . | C5 . . E5 . . D5 C5 | A4 . . C5 . . F5 . | E5 . D5 . . . - -"}
def moc_cam(m,d=.9): q=np.arange(int(d*SR))/SR; f=hz(m); k=(f/520)**.35; return (np.sin(2*np.pi*f*q)*np.exp(-q*5.5*k)+.34*np.sin(2*np.pi*f*3.93*q)*np.exp(-q*17*k)+.10*np.sin(2*np.pi*f*9.5*q)*np.exp(-q*55))*np.minimum(1,q/.0015)
def day(m,d,sang=.5,g=.994,R=None):               # dây gảy: ukulele, trầm
    n=int(d*SR); L=SR/hz(m); k=int(L-.5); fr=L-.5-k; x=np.zeros(n); u=F(R.uniform(-1,1,k),'low',min(9000,1500+9000*sang)); x[:k]=u-u.mean()
    a=np.zeros(k+3); a[0]=1; a[k]=-g*.5*(1-fr); a[k+1]=-g*.5; a[k+2]=-g*.5*fr; y=lfilter([1],a,x); return y/np.abs(y).max()*np.minimum(1,(n-np.arange(n))/(.05*SR))
def tram(m,d): q=np.arange(int(d*SR))/SR; f=hz(m); y=np.sin(2*np.pi*f*q)+.55*np.sin(4*np.pi*f*q)*np.exp(-q*7)+.28*np.sin(6*np.pi*f*q)*np.exp(-q*12)+.12*np.sin(10*np.pi*f*q)*np.exp(-q*25); return np.tanh(1.3*y*np.exp(-q*3.6)*np.minimum(1,q/.004))*np.clip((d-q)/.04,0,1)
def huyt(m,d,R): q=np.arange(int(d*SR))/SR; f=hz(m-.9*np.exp(-q*26)+.16*np.sin(2*np.pi*5.8*q)*np.clip((q-.14)/.2,0,1)); p=2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.06*np.sin(2*p)+.035*F(R.normal(size=len(q)),'band',[1500,5000]))*np.minimum(1,q/.025)*np.clip((d-q)/.06,0,1)
def lam(SR_,N,at,T,K,du,rng=11):
    R=np.random.default_rng(rng); V=K['vui']; B=60/V.get('bpm',126); SW=V.get('swing',.57); M=np.zeros((2,N)); L=np.zeros((2,N)); U=np.zeros((2,N)); Y0=np.zeros((2,N)); kho={}   # M trầm+trống lớn, U ukulele, Y0 bộ gõ sáng, L giai điệu
    def add(X,s,x,g,p=0):
        i=int(s*SR); 
        if i<0 or i>=N: return
        x=x[:N-i]; X[0,i:i+len(x)]+=x*g*np.cos((p+1)*np.pi/4); X[1,i:i+len(x)]+=x*g*np.sin((p+1)*np.pi/4)
    def C(k,f):
        if k not in kho: kho[k]=f()
        return kho[k]
    q=np.arange(int(.35*SR))/SR; NZ=R.normal(size=len(q))
    kick=np.sin(2*np.pi*(58*q+3.2*(1-np.exp(-q*42))))*np.exp(-q*13)+.25*F(NZ,'low',2500)*np.exp(-q*160)
    bung=F(NZ,'band',[1500,3600])*(np.exp(-q*70)+.7*np.exp(-np.abs(q-.012)*420))+.5*np.sin(2*np.pi*2250*q)*np.exp(-q*95)
    vo=F(NZ,'band',[800,4200])*sum(np.exp(-np.clip(q-o,0,9)*(150 if j<2 else 34))*(q>=o) for j,o in enumerate((0,.010,.021)))*.75
    lac=F(NZ,'high',6200)*np.exp(-q*52)*np.minimum(1,q/.006); lacn=F(NZ,'high',7000)*np.exp(-q*95)*np.minimum(1,q/.003)
    mo_=(np.sin(2*np.pi*820*q)+.5*np.sin(2*np.pi*1340*q))*np.exp(-q*46); mo2=(np.sin(2*np.pi*610*q)+.5*np.sin(2*np.pi*990*q))*np.exp(-q*42)
    s8=lambda i:(i//2)*B+(SW*B if i%2 else 0)                 # móc đơn đung đưa
    for S,E,kieu,ds,gd in V['doan']:
        a=at(S); b=T[-1] if E>len(T)-1 else at(E); i0=int(np.ceil(a/B-.35)); i1=int(np.floor(b/B-.15)); D=ds.split(); G=[x.split() for x in GD[gd].split('|')] if gd else None
        i0b=i0
        for k in range(i0*2,i1*2+2):
            s=s8(k)
            if s<a-.12 or s>b-.06: continue
            j=k-i0b*2; o=(j//8)%len(D); p=j%8; r=HA[D[o]]; go=36+r[0]-(12 if r[0]>7 else 0); h=lambda x:R.uniform(.86,1)*x; tt=s+R.uniform(0,.006)
            f_=kieu
            # trầm
            if f_ in('vui','nhe') and p in((0,3,4,6) if f_=='vui' else (0,4)): add(M,tt,C(('b',go+(7 if p in(4,) else 12 if p==6 else 0)),lambda:tram(go+(7 if p==4 else 12 if p==6 else 0),B*.9)),h(.42))
            if f_=='len' and p in(0,2,4,6): m=go+(0,7,12,7)[p//2]; add(M,tt,C(('bs',m),lambda:tram(m,B*.42)),h(.40))
            if f_=='duoi': m=go+(12 if p%2 else 0); add(M,tt,C(('bs',m),lambda:tram(m,B*.42)),h(.42))
            if f_=='am' and p in(0,4): m=go+(7 if p==4 else 0); add(M,tt,C(('bl',m),lambda:tram(m,B*1.6)),h(.34))
            # ukulele
            uk=[57+((x-57)%12) for x in r]+[69+((r[0]-69)%12)]
            quat={'vui':(2,3,6,7),'nhe':(2,6),'duoi':(1,3,5,7),'len':(),'am':()}[f_]
            if p in quat:
                xuong=p%2==0
                for n_,m in enumerate(sorted(uk) if xuong else sorted(uk)[::-1]): add(U,tt+n_*.009,C(('u',m,p%2),lambda:day(m,.30 if p%2 else .24,.65,.988,R)),h(.15 if xuong else .10),(-.45,-.15,.2,.45)[n_])
            if f_=='am': m=sorted(uk)[(0,2,1,3,2,1,3,2)[p]]; add(U,tt,C(('ua',m),lambda:day(m,1.1,.55,.9965,R)),h(.21),(-.35,.35)[p%2])
            if f_=='len' and p in(2,6): [add(U,tt,C(('up',57+((x-57)%12)),lambda:day(57+((x-57)%12),.13,.5,.97,R)),h(.14),.3) for x in r]
            # bộ gõ
            if f_=='vui': p in(0,4) and add(M,tt,kick,.50); p in(2,6) and add(Y0,tt,vo,.30,.08); p in(2,6) and add(Y0,tt,bung,.10,-.2); add(Y0,tt,lac if p%2 else lacn,(.10,.16)[p%2],.35); p in(3,7) and add(Y0,tt,mo_ if p==3 else mo2,.09,-.5)
            if f_=='nhe': p==0 and add(M,tt,kick,.38); p in(2,6) and add(Y0,tt,bung,.22,-.1); p%2 and add(Y0,tt,lac,.11,.35)
            if f_=='len': p in(2,6) and add(Y0,tt,bung,.30,-.1); p in(3,) and add(Y0,tt,mo_,.10,.45); p==7 and add(Y0,tt,mo2,.10,.45)
            if f_=='duoi':
                p%2==0 and add(M,tt,kick,.50); p%2 and add(Y0,tt,vo,.24,.1); add(Y0,tt,lac,.15,.35); add(Y0,tt+B*.25,lacn,.12,.35); p in(0,3,6) and add(Y0,tt,mo_,.13,-.45)
                m=sorted(uk)[j%4]+12; add(L,tt,C(('m',m),lambda:moc_cam(m)),h(.13),-.3); add(L,tt+B*.25,C(('m',sorted(uk)[(j+2)%4]+12),lambda:moc_cam(sorted(uk)[(j+2)%4]+12)),h(.10),.3)
            if f_=='am': p%2 and add(Y0,tt,lac,.055,.35); p==4 and add(Y0,tt,bung,.10,-.1)
            # mộc cầm đệm chạy
            if f_=='vui' and p in(1,4,7): m=69+((r[(j//2)%3]-69)%12); add(M,tt,C(('m',m),lambda:moc_cam(m)),h(.09),.5)
            # giai điệu
            if G:
                o4=(j//8)%4; n_=G[o4][p]
                if n_ not in'-.':
                    d=1
                    while p+d<8 and G[o4][p+d]=='.': d+=1
                    m=note(n_); nhac=(j//32)%2
                    if f_ in('vui','nhe'):
                        add(L,tt,C(('m',m),lambda:moc_cam(m)),h(.26),-.12)
                        if nhac or f_=='vui' and gd=='3': dd=B*.5*d*.92; add(L,tt,huyt(m+12 if m<76 else m,dd,R),h(.075),.18)
                    elif f_=='am': add(L,tt,huyt(m+12,B*.5*d*.98,R),h(.085),.1); add(L,tt,C(('m',m),lambda:moc_cam(m)),h(.12),-.15)
                    elif f_=='len': add(L,tt,C(('pz',m),lambda:day(m,.20,.7,.985,R)),h(.26),-.1); add(L,tt,C(('m',m-12),lambda:moc_cam(m-12,.4)),h(.16),.1)
                    else: add(L,tt,C(('m',m+12),lambda:moc_cam(m+12)),h(.22),.05)
        # câu trống nối ở cuối đoạn
        if kieu in('vui','duoi') and b-a>4:
            e=np.floor(b/B)*B
            for z in range(4): add(Y0,e-B+z*B/4,vo,.10+.06*z,(-.3,.3)[z%2])
    X=np.stack([F(c,'high',62) for c in M])*.60+U*1.75+Y0*1.5+L*1.45*10**(-3*du/20)
    for s,d in K.get('lang',[]):
        i=int(at(s)*SR); n=int(d*SR); f=int(.03*SR); m=np.ones(N); m[i:i+n]=0; m=np.clip(fftconvolve(np.pad(m,f,mode='edge'),np.ones(f)/f,'same')[f:-f],0,1); X*=m
    n=int(.7*SR); e=np.exp(-6.9*np.arange(n)/SR/.55); Y=np.stack([X[c]+.16*fftconvolve(X[c],(lambda h:h/np.sqrt((h**2).sum()))(F(R.normal(size=n)*e,'band',[250,6000])))[:N] for c in(0,1)])
    t=np.arange(N)/SR; return Y*np.clip((T[-1]-t)/.8,0,1)

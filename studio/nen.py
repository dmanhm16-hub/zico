# Nhạc nền + tiếng nước + tiếng gió tự tổng hợp (không dùng mẫu có bản quyền), trộn dưới giọng đọc.
# python3 nen.py con-do  → đọc scenes/<phim>.giong.json, scenes/<phim>.nen.json, out/audio.wav (giọng) ; ra out/am-thanh.wav + 3 đường riêng để đo
import sys,json,re,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,sosfiltfilt,lfilter,fftconvolve
P=sys.argv[1]; SR=44100; J=json.load(open(f'scenes/{P}.giong.json')); K=json.load(open(f'scenes/{P}.nen.json')); T=np.cumsum([0]+[j['dur'] for j in J]); N=int(round(T[-1]*SR)); t=np.arange(N)/SR; R=np.random.default_rng(7)
F=lambda x,k,f,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
def note(s): return {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[s[0]]+(s[1]=='b')*-1+(s[1]=='#')+12*(int(s[-1])+1)
TD=float(__import__('os').environ.get('TD','1'))   # TD=1.4: phim tăng tốc 1,4 lần, mốc trong cảnh co lại theo
at=lambda c:T[int(c)-1]+(c%1)*10/TD                      # 12.05 = cảnh 12, giây thứ 0.5
def env(v,x=.3):                                       # mức theo cảnh, chuyển mượt quanh chỗ cắt
    y=np.zeros(N); 
    for i,g in enumerate(v): y[int(T[i]*SR):int(T[i+1]*SR)]=g
    n=int(x*SR)|1; w=np.hanning(n); return fftconvolve(np.pad(y,n,mode='edge'),w/w.sum(),'same')[n:-n]
def add(B,s,x,g=1,pan=0):
    i=int(s*SR); x=x[:max(0,N-i)]; B[0,i:i+len(x)]+=x*g*np.cos((pan+1)*np.pi/4); B[1,i:i+len(x)]+=x*g*np.sin((pan+1)*np.pi/4)
def rev(B,d=2.2,w=.35,f=4500):
    n=int(d*1.3*SR); e=np.exp(-6.9*np.arange(n)/SR/d); return B+w*np.stack([fftconvolve(c,(lambda h:h/np.sqrt((h**2).sum()))(F(R.normal(size=n)*e,'low',f)))[:N] for c in B])
# ---- nhạc cụ 
def pad(ms,d,a=.7,r=1.2,br=900):
    n=int((d+r)*SR); q=np.arange(n)/SR; o=np.zeros((2,n))
    for m in ms:
        for c,det in((0,-.05),(1,.05),(0,.02),(1,-.02)):
            f=hz(m+det); ph=R.uniform(0,6.28); o[c]+=sum(np.sin(2*np.pi*f*h*q+ph*h)/h**1.3 for h in range(1,7) if f*h<6000)
    e=np.minimum(1,q/a)*np.clip((d+r-q)/r,0,1); return np.stack([F(c,'low',br) for c in o])*e*(1+.12*np.sin(2*np.pi*.23*q))/len(ms)
def tranh(m,d=2.6,b=0):                                # dây gảy kiểu đàn tranh (Karplus-Strong), b = nhấn nhá cuối nốt
    n=int(d*SR); L=SR/hz(m); k=int(L-.5); fr=L-.5-k; x=np.zeros(n); x[:k]=F(R.uniform(-1,1,k),'low',5200); g=.9965
    a=np.zeros(k+3); a[0]=1; a[k]=-g*.5*(1-fr); a[k+1]=-g*.5; a[k+2]=-g*.5*fr; y=lfilter([1],a,x)
    if b: q=np.arange(n)/SR; w=np.cumsum(2**((b*np.clip((q-.12)/.18,0,1)+.16*np.sin(2*np.pi*5.5*q)*np.clip((q-.35)/.3,0,1))/12)); y=np.interp(w,np.arange(n),y,right=0)
    return y/np.abs(y).max()*np.minimum(1,(n-np.arange(n))/(.3*SR))
def sao(m,d,gl=-.7):                                   # sáo trúc: sin + hơi + rung
    n=int(d*SR); q=np.arange(n)/SR; f=hz(m+gl*np.exp(-q*14)+.22*np.sin(2*np.pi*5.1*q)*np.clip((q-.35)/.5,0,1)); p=2*np.pi*np.cumsum(f)/SR; e=np.minimum(1,q/.12)*np.clip((d-q)/.3,0,1)
    return (np.sin(p)+.28*np.sin(2*p)+.1*np.sin(3*p)+.05*F(R.normal(size=n),'band',[1800,5200]))*e
def trong(f=52,d=.55): q=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(f*q+f*.9*(1-np.exp(-q*28))/28))*np.exp(-q*8)+.5*np.sin(4*np.pi*f*q)*np.exp(-q*14)
M=np.zeros((2,N)); G={'pad':.32,'tranh':.30,'sao':.17,'trong':.55}
for s,e,ch,g,br in K.get('pad',[]):
    a,b=at(s),(T[-1] if e>=len(J)+1 else at(e)); p=pad([note(x) for x in ch.split()],b-a,br=br); add(M,a,p[0]*1.4,G['pad']*g,-1); add(M,a,p[1]*1.4,G['pad']*g,1)
for s,seq,step,g in K.get('tranh',[]):
    for i,x in enumerate(seq.split()):
        if x!='-': add(M,at(s)+i*step+R.uniform(0,.012),tranh(note(x.strip('~')),b=.9 if '~' in x else 0),G['tranh']*g*R.uniform(.82,1),(-.35,.35)[i%2])
for s,x,d,g in K.get('sao',[]): add(M,at(s),sao(note(x),d),G['sao']*g,.15)
def ken(m,d,gl=-.35):                                  # kèn harmonica: hai lưỡi gà lệch nhẹ, rung hơi, sáng dần
    n=int(d*SR); q=np.arange(n)/SR; e=np.minimum(1,q/.07)*np.clip((d-q)/.12,0,1); tr=1+.20*np.sin(2*np.pi*5.4*q)*np.clip((q-.25)/.35,0,1); y=np.zeros(n)
    for det,a_ in((0,1),(.07,.75)): ph_=2*np.pi*np.cumsum(hz(m+det+gl*np.exp(-q*22)))/SR; y+=a_*sum(np.sin(h*ph_)*w for h,w in((1,.75),(2,1),(3,.62),(4,.55),(5,.30),(6,.24),(7,.12),(8,.08)))
    return (y*.45+.10*F(R.normal(size=n),'band',[1500,4200]))*e*tr
for s,seq,step,g in K.get('ken',[]):                   # "G4 A4:2 -": nốt:số phách
    c_=at(s)
    for x in seq.split(): nt,_,b_=x.partition(':'); d=float(b_ or 1)*step; (nt!='-') and add(M,c_,ken(note(nt),d*1.06),.105*g,.05); c_+=d
for s,e,step,g0,g1 in K.get('trong',[]):
    a,b=at(s),at(e); q=a
    while q<b-.05: g=g0+(g1-g0)*(q-a)/(b-a); add(M,q,trong(),G['trong']*g); add(M,q+.19,trong(47),G['trong']*g*.6); q+=step
for s,e,ds,nhip,g in K.get('nhun',[]):   # đệm nhún nhảy: trầm - chùm - trầm - chùm, kèm lắc maracas. ds = hợp âm mỗi 4 phách "F2,A3,C4,F4"
    a,b=at(s),at(e); D=[[note(x) for x in c.split(',')] for c in ds.split()]; q,i=a,0
    while q<b-.05:
        c=D[(i//4)%len(D)]
        if i%2==0: add(M,q,tranh(c[0]+(7 if i%4==2 else 0),1.1),G['tranh']*g*1.15,-.1)
        else:
            for j,m in enumerate(c[1:]): add(M,q+j*.012,tranh(m,.55),G['tranh']*g*.62,(-.4,.1,.45)[j%3])
        for h,w in((0,.5),(.5,1)): z=np.arange(int(.07*SR))/SR; add(M,q+h*nhip,F(R.normal(size=len(z)),'high',5200)*np.exp(-z*60)*np.minimum(1,z/.008),.050*g*w,.3)
        q+=nhip; i+=1
for s,d in K.get('lang',[]): i=int(at(s)*SR); n=int(d*SR); f=int(.06*SR); m=np.ones(N); m[i:i+n]=.0; m=np.clip(fftconvolve(m,np.ones(f)/f,'same'),0,1); m[N-f:]=1; M*=m   # khoảng lặng trước cú lật
M=rev(M); M*=np.minimum(1,t/.4)*np.clip((T[-1]-t)/1.3,0,1)
if K.get('vui'):                                        # ban nhạc vui, một nhịp suốt phim (nhac_vui.py); các lớp cũ (tranh, sao…) chỉ là điểm xuyết
    import nhac_vui; _v=wavfile.read('out/audio.wav')[1].astype('f8')/32768; _v=np.pad(_v,(0,max(0,N-len(_v))))[:N]; _d=np.clip(sosfiltfilt(butter(1,3.2,fs=SR,output='sos'),(np.abs(_v)>.02).astype(float))*1.5,0,1)
    _n=nhac_vui.lam(SR,N,at,T,K,_d); M=M*.5*bool(K.get('tranh') or K.get('sao') or K.get('pad'))+_n
if K.get('dango'):                                      # một cây guitar thùng gảy ngón (nhac_dan.py), ngừng đúng câu chốt
    nd=__import__({2:'nhac_dan2',3:'nhac_dan3',4:'nhac_canh'}.get(K['dango'].get('v'),'nhac_dan')); M=M*.5*bool(K.get('tranh') or K.get('sao') or K.get('pad'))+nd.cho_phim(SR,N,at,T,K)
# ---- nước: sóng vỗ + giọt + cú té nước
A=np.stack([F(F(R.normal(size=N),'band',[260,1500]),'low',1900) for _ in 'LR']); sw=np.zeros((2,N)); q=.0
while q<T[-1]:
    d=R.uniform(.7,1.5); n=int(d*SR); z=np.arange(n)/n; add(sw,q,(z**.6)*(1-z)**1.5*3.4,R.uniform(.45,1),R.uniform(-.7,.7)); q+=R.uniform(.45,1.05)
W=A*(.22+sw)*.5; q=.3
while q<T[-1]-.2:
    d=R.uniform(.05,.12); z=np.arange(int(d*SR))/SR; f=R.uniform(480,1300); add(W,q,np.sin(2*np.pi*(f*z+f*3.2*z*z))*np.exp(-z*38)*np.minimum(1,z/.004),R.uniform(.08,.3),R.uniform(-.8,.8)); q+=R.exponential(.42)
W=rev(W,1.1,.22)*env(K['nuoc'])
for s,g in K.get('te_nuoc',[]):
    z=np.arange(int(1.9*SR))/SR; S=np.zeros((2,N))
    for p in(-.6,.6): x=R.normal(size=len(z)); add(S,at(s),(F(x,'band',[350,2600])*np.exp(-z*3.2)+.6*F(x,'high',2500)*np.exp(-z*5.5))*np.minimum(1,z/.05),g,p)
    for _ in range(26): d=R.uniform(.04,.1); u=np.arange(int(d*SR))/SR; f=R.uniform(600,2000); add(S,at(s)+.15+R.exponential(.45),np.sin(2*np.pi*(f*u+f*3*u*u))*np.exp(-u*45),R.uniform(.1,.3)*g,R.uniform(-1,1))
    W+=S
# ---- gió: ồn lọc thông dải, tần số và độ mạnh trôi chậm, thêm tiếng rít mảnh
def lfo(lo,hi,f): n=int(T[-1]*f)+4; return np.interp(t,np.arange(n)/f,R.uniform(lo,hi,n))
V=[]
for c in range(2):
    x=R.normal(size=N); b=[F(x,'band',[f*.72,f*1.38]) for f in(190,330,560)]; k=lfo(0,2,.45); V.append(sum(b[i]*np.clip(1-abs(k-i),0,1)*(1,1.1,1.25)[i] for i in range(3))*lfo(.35,1,.6)+F(F(R.normal(size=N),'band',[840,905],2),'band',[840,905],2)*lfo(-.6,.75,.5).clip(0)*1.6)
V=np.stack(V)*env(K['gio'],.5)
# ---- tuỳ chọn: de = tiếng dế theo cảnh, sap = [[mốc, độ to]] cửa đập, lop = [[file, mốc, dB]] tiếng nền thu sẵn (rì rầm, đọc đồng thanh)
DE=np.zeros((2,N))
if 'de' in K:
    for f,pan,nhip in((4150,-.6,.62),(4480,.5,.83),(3890,.1,1.27)):
        q=R.uniform(0,.5)
        while q<T[-1]-.4: n=int(.30*SR); u=np.arange(n)/SR; add(DE,q,np.sin(2*np.pi*f*u)*(np.sin(np.pi*((u*21)%1))**2)*np.sin(np.pi*u/.30)**.6,R.uniform(.5,1),pan); q+=nhip*R.uniform(.92,1.12)
    DE=rev(DE,1.2,.25,7000)*env(K['de'],.25)
SF=np.zeros((2,N))
for s,g in K.get('sap',[]):
    u=np.arange(int(.9*SR))/SR; x=R.normal(size=len(u)); add(SF,at(s),np.sin(2*np.pi*(62*u+2.2*(1-np.exp(-u*30))))*np.exp(-u*11)+.8*F(x,'low',900)*np.exp(-u*26)+.35*F(x,'band',[900,3200])*np.exp(-u*60),g*.32)
for s,g in K.get('trongto',[]):   # trống trường: thân vang + tiếng dùi
    u=np.arange(int(1.1*SR))/SR; x=R.normal(size=len(u)); add(SF,at(s),np.sin(2*np.pi*(88*u+1.5*(1-np.exp(-u*24))))*np.exp(-u*5.5)+.45*np.sin(2*np.pi*143*u)*np.exp(-u*9)+.5*F(x,'low',1400)*np.exp(-u*45),g*.24)
for s,g in K.get('soat',[]):      # lá tre xào xạc
    u=np.arange(int(.55*SR))/SR; x=R.normal(size=len(u)); add(SF,at(s),F(x,'band',[2200,7000])*(.4+.6*np.abs(np.sin(2*np.pi*17*u)))*np.minimum(1,u/.03)*np.exp(-u*6),g*.22,.2)
for s,g in K.get('cop',[]):       # chén sành gõ mặt bàn gỗ
    u=np.arange(int(.35*SR))/SR; x=R.normal(size=len(u)); add(SF,at(s),np.sin(2*np.pi*210*u)*np.exp(-u*38)+.5*np.sin(2*np.pi*1870*u)*np.exp(-u*30)+.3*np.sin(2*np.pi*3120*u)*np.exp(-u*42)+.5*F(x,'low',2200)*np.exp(-u*90),g*.20,.1)
for s,d,f0,f1,g in K.get('ket',[]): # cửa kẽo kẹt, chân ghế kéo lê: dính rồi trượt
    u=np.arange(int(d*SR))/SR; k=u/d; f=f0+(f1-f0)*k+9*np.sin(2*np.pi*3.1*u); p=np.cumsum(f)/SR; x=np.diff(np.floor(p),prepend=0)*(1+.5*R.normal(size=len(u))); y=F(F(x,'band',[620,1500]),'low',2600)+.4*F(x,'band',[1900,2600]); y=y/np.abs(y).max()*np.sin(np.pi*k)**.5; add(SF,at(s),y,g*.12,.2)
# ---- lễ hội: phao = pháo hoa nổ xa rồi lách tách, go = gõ cửa gỗ, po = bong bóng nghĩ bật ra, chuong = tiếng chuông nhỏ lấp lánh
for s,g in K.get('phao',[]):
    u=np.arange(int(1.9*SR))/SR; x=R.normal(size=len(u)); y=np.sin(2*np.pi*(54*u+2.6*(1-np.exp(-u*18))))*np.exp(-u*5)+.9*F(x,'low',520)*np.exp(-u*7); pn=R.uniform(-.7,.7); add(SF,at(s)+.10,y,g*.26,pn)
    for _ in range(46): q=.28+abs(R.normal())*.45; z=np.arange(int(.03*SR))/SR; add(SF,at(s)+q,F(R.normal(size=len(z)),'band',[1800,6500])*np.exp(-z*190),g*R.uniform(.03,.11)*np.exp(-q*.9),R.uniform(-.9,.9))
for s,g in K.get('go',[]):
    u=np.arange(int(.30*SR))/SR; x=R.normal(size=len(u)); add(SF,at(s),np.sin(2*np.pi*(168*u+.7*(1-np.exp(-u*60))))*np.exp(-u*30)+.45*np.sin(2*np.pi*412*u)*np.exp(-u*48)+.6*F(x,'low',1500)*np.exp(-u*95),g*.34)
for s,g in K.get('po',[]):
    u=np.arange(int(.14*SR))/SR; add(SF,at(s),np.sin(2*np.pi*(420*u+3400*u*u))*np.sin(np.pi*np.minimum(1,u/.12))**1.5*np.exp(-u*10),g*.20,R.uniform(-.3,.3))
for s,g in K.get('chuong',[]):
    for i,m in enumerate((84,88,91,96)): u=np.arange(int(1.2*SR))/SR; f=hz(m); add(SF,at(s)+i*.07,(np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*f*2.76*u)*np.exp(-u*6))*np.exp(-u*4.2)*np.minimum(1,u/.002),g*.055,(-.4,.4)[i%2])
# ---- trận đấu: coi = còi trọng tài [mốc, dài, to], cap = vịt kêu [mốc, to, cao độ], bop = va mềm / bẹp, reng = thắng két, vut = vật bay vụt, vanh = trống chũm choẹ, phin = tiếng lò xo hụt
for s,d,g in K.get('coi',[]):
    u=np.arange(int(d*SR))/SR; m=1+.55*np.sin(2*np.pi*31*u); a=np.minimum(1,u/.012)*np.minimum(1,(d-u)/.03); add(SF,at(s),(np.sin(2*np.pi*(2350*u)+2.2*np.sin(2*np.pi*31*u))+.55*np.sin(2*np.pi*2920*u))*m*a+.25*F(R.normal(size=len(u)),'band',[1800,4200])*a,g*.075)
import os
CAP=wavfile.read('out/giong/CAP.wav')[1].astype('f8') if K.get('capto') and os.path.exists('out/giong/CAP.wav') else None   # vit.py
for s,g,p in K.get('cap',[]):
    if CAP is not None: n_=int(len(CAP)/p); add(SF,at(s),np.interp(np.arange(n_)*p,np.arange(len(CAP)),CAP),g*K['capto'],R.uniform(-.2,.2)); continue
    d=.19/p**.5; u=np.arange(int(d*SR))/SR; k=u/d; f0=(215+70*np.sin(np.pi*k)-60*k)*p; q=np.cumsum(f0)/SR; w=2*(q%1)-1+.18*R.normal(size=len(u)); y=F(w,'band',[850*p**.6,1500*p**.6])*1.3+.8*F(w,'band',[2300*p**.4,3300*p**.4])+.25*F(w,'band',[350*p,700*p]); add(SF,at(s),y/np.abs(y).max()*np.minimum(1,u/.012)*(1-k)**.55,g*.20,R.uniform(-.35,.35))
for s,g in K.get('bop',[]):
    u=np.arange(int(.45*SR))/SR; x=R.normal(size=len(u)); add(SF,at(s),np.sin(2*np.pi*(95*u+3.4*(1-np.exp(-u*32))))*np.exp(-u*14)+.7*F(x,'band',[300,1500])*np.exp(-u*24)*(1+.6*np.sin(2*np.pi*26*u)),g*.34)
for s,d,g in K.get('reng',[]):
    u=np.arange(int(d*SR))/SR; k=u/d; q=np.cumsum(1250+260*np.sin(np.pi*k)+45*np.sin(2*np.pi*23*u)+R.normal(size=len(u)).cumsum()*.02)/SR; add(SF,at(s),(np.sin(2*np.pi*q)+.5*np.sin(4*np.pi*q)+.3*np.sin(6*np.pi*q))*np.sin(np.pi*k)**.6*(1+.4*F(R.normal(size=len(u)),'low',60)),g*.06)
for s,d,g in K.get('vut',[]):
    u=np.arange(int(d*SR))/SR; k=u/d; x=R.normal(size=len(u)); a=F(x,'band',[500,1300]); b=F(x,'band',[1500,4200]); add(SF,at(s),(a*(1-k)+b*np.sin(np.pi*k))*np.sin(np.pi*k)**1.6,g*.20,-.2)
for s,g in K.get('vanh',[]):
    u=np.arange(int(1.6*SR))/SR; x=R.normal(size=len(u)); add(SF,at(s),F(x,'high',4200)*np.exp(-u*3.6)+.4*F(x,'band',[2500,5200])*np.exp(-u*7),g*.09,.15)
for s,g in K.get('phin',[]):
    u=np.arange(int(.62*SR))/SR; q=np.cumsum(190+150*np.exp(-u*3)+55*np.sin(2*np.pi*13*u)*np.exp(-u*4))/SR; add(SF,at(s),(np.sin(2*np.pi*q)+.5*np.sin(4*np.pi*q)+.25*np.sin(8*np.pi*q))*np.exp(-u*5.5)*np.minimum(1,u/.004),g*.17)
# ---- tiếng hét: bum = nổ / dội trầm [mốc, to, dài], thoi = luồng gió thốc theo tiếng hét [mốc, dài, to], utai = ù tai sau tiếng quá to [mốc, dài, to]
for s,g,d in K.get('bum',[]):
    u=np.arange(int(d*2.2*SR))/SR; x=R.normal(size=len(u)); add(SF,at(s),1.1*np.sin(2*np.pi*(38*u+3.6*(1-np.exp(-u*16))))*np.exp(-u*3.4/d)+.8*F(x,'low',420)*np.exp(-u*5/d)+.30*F(x,'band',[420,2600])*np.exp(-u*13/d),g*.36)
for s,d,g in K.get('thoi',[]):
    u=np.arange(int(d*SR))/SR; k=u/d
    for pn in(-.8,.8): x=R.normal(size=len(u)); add(SF,at(s),(F(x,'band',[180,900])+.5*F(x,'band',[900,2400])*(.6+.4*np.sin(2*np.pi*5.3*u+pn)))*np.minimum(1,u/.08)*(1-k)**1.2,g*.15,pn)
for s,d,g in K.get('utai',[]):
    u=np.arange(int(d*SR))/SR; add(SF,at(s),np.sin(2*np.pi*3180*u)*np.minimum(1,u/.05)*(1-u/d)**1.6,g*.030)
# ---- nước rút / nước gầm / xích / bọt (tập 18): hut = ống cống rút cạn [mốc, dài, to], gam = tường nước gầm [từ, đến, to đầu, to cuối], keng = xích hay khoen sắt [mốc, to, cao độ], tong = giọt rơi [mốc, to], bot = bọt khí ùng ục [từ, đến, to]
for s,d,g in K.get('hut',[]):
    u=np.arange(int(d*SR))/SR; k=u/d; x=R.normal(size=len(u)); w=np.cumsum(5+22*k**2)/SR; gl=np.maximum(0,np.sin(2*np.pi*w))**2; q=np.cumsum(190+520*k**2+120*np.sin(2*np.pi*w))/SR; add(SF,at(s),(F(x,'band',[250,1400])*(.35+.9*gl)+.55*np.sin(2*np.pi*q)*gl)*np.minimum(1,u/.12)*np.clip((d-u)/.10,0,1),g*.20)
for s,e,g0,g1 in K.get('gam',[]):
    d=at(e)-at(s); u=np.arange(int(d*SR))/SR; k=u/d; ev=(g0+(g1-g0)*k**1.6)*np.minimum(1,u/.25)*np.clip((d-u)/.12,0,1)
    for pn in(-.7,.7): x=R.normal(size=len(u)); add(SF,at(s),(1.5*F(x,'low',130)+.8*F(x,'band',[130,700])+.22*F(x,'band',[700,4500])*(.7+.3*np.sin(2*np.pi*1.7*u+pn)))*ev,.20,pn)
for s,g,p in K.get('keng',[]):
    u=np.arange(int(1.9*SR))/SR; y=sum(a_*np.sin(2*np.pi*p*r_*u+i)*np.exp(-u*(2.2+1.5*i)) for i,(r_,a_) in enumerate(((1,1),(2.76,.6),(5.40,.35),(8.93,.18)))); add(SF,at(s),y*np.minimum(1,u/.002),g*.070,.1)
for s,g in K.get('tong',[]):
    u=np.arange(int(.5*SR))/SR; add(SF,at(s),np.sin(2*np.pi*np.cumsum(700+900*(1-np.exp(-u*22)))/SR)*np.exp(-u*15)*np.minimum(1,u/.003),g*.22); add(SF,at(s)+.19,np.sin(2*np.pi*np.cumsum(900+900*(1-np.exp(-u*22)))/SR)*np.exp(-u*18)*np.minimum(1,u/.003),g*.08,.4)
for s,e,g in K.get('bot',[]):
    c_=at(s)
    while c_<at(e): f_=R.uniform(260,760); u=np.arange(int(.10*SR))/SR; add(SF,c_,np.sin(2*np.pi*np.cumsum(f_*(1+1.1*u/.10))/SR)*np.sin(np.pi*u/.10)**1.3,g*.10*R.uniform(.4,1),R.uniform(-.6,.6)); c_+=R.uniform(.035,.15)
# ---- ăn trăng (tập 19): cruop = cắn bánh giòn RỘP [mốc, to], ot = bụng réo [mốc, dài, to], nut = nứt gãy [mốc, to], xeo = chảo xèo / lửa gặp nước [mốc, dài, to]
for s,g in K.get('cruop',[]):
    u=np.arange(int(.55*SR))/SR; x=R.normal(size=len(u)); add(SF,at(s),.9*F(x,'band',[500,2600])*np.exp(-u*34)+.8*np.sin(2*np.pi*(120*u+1.8*(1-np.exp(-u*50))))*np.exp(-u*24),g*.30)
    for _ in range(34): q=abs(R.normal())*.085; z=np.arange(int(R.uniform(.006,.022)*SR))/SR; add(SF,at(s)+q,F(R.normal(size=len(z)+64),'band',[1400,7800])[64:]*np.exp(-z*R.uniform(150,420)),g*R.uniform(.12,.42)*np.exp(-q*7),R.uniform(-.5,.5))
for s,d,g in K.get('ot',[]):
    u=np.arange(int(d*SR))/SR; k=u/d; q=np.cumsum(88+46*np.sin(2*np.pi*(1.4*k+.1))+26*np.sin(2*np.pi*6.5*u))/SR; w=2*(q%1)-1; y=F(w,'band',[110,620])*(.35+.65*np.maximum(0,np.sin(2*np.pi*(9+7*k)*u))**1.4); add(SF,at(s),y/np.abs(y).max()*np.sin(np.pi*k)**.6,g*.34)
for s,g in K.get('nut',[]):
    q=0.
    for i in range(11): z=np.arange(int(.09*SR))/SR; x=R.normal(size=len(z)); add(SF,at(s)+q,(F(x,'band',[700,5200])*np.exp(-z*85)+.8*np.sin(2*np.pi*R.uniform(130,260)*z)*np.exp(-z*48)),g*.30*(1 if i==0 else R.uniform(.15,.55)),R.uniform(-.5,.5)); q+=R.exponential(.045)+.012
for s,d,g in K.get('xeo',[]):
    u=np.arange(int(d*SR))/SR; k=u/d
    for pn in(-.6,.6): x=R.normal(size=len(u)); add(SF,at(s),(F(x,'high',3600)+.5*F(x,'band',[1500,3600]))*(.7+.3*F(R.normal(size=len(u)),'low',30)*9).clip(.2,1.4)*np.minimum(1,u/.015)*(1-k)**1.5,g*.13,pn)
# ---- tằm (tập 21): mua = mưa rào [từ, đến, to], nhai = ngàn miệng nhai lá [từ, đến, to, số miếng mỗi giây], nap = tim đập [mốc, to]
for s,e,g in K.get('mua',[]):
    d=at(e)-at(s); u=np.arange(int(d*SR))/SR; ev=np.minimum(1,u/.35)*np.clip((d-u)/.10,0,1)
    for pn in(-.8,.8): x=R.normal(size=len(u)); add(SF,at(s),(.55*F(x,'band',[500,2200])+F(x,'band',[2200,8500])*(.8+.2*np.sin(2*np.pi*.7*u+pn)))*ev,g*.075,pn)
    for q in R.uniform(0,max(.01,d-.05),int(d*70)): z=np.arange(int(.03*SR))/SR; add(SF,at(s)+q,np.sin(2*np.pi*R.uniform(1100,3600)*z)*np.exp(-z*170),g*R.uniform(.01,.05),R.uniform(-1,1))
for s,e,g,r_ in K.get('nhai',[]):
    d=at(e)-at(s)
    for q in R.uniform(0,max(.01,d-.08),int(d*r_)): z=np.arange(int(R.uniform(.018,.05)*SR))/SR; f_=R.uniform(1300,3600); add(SF,at(s)+q,F(R.normal(size=len(z)+64),'band',[f_*.6,f_*1.7])[64:]*np.exp(-z*R.uniform(70,170)),g*R.uniform(.03,.13)*min(1,(q+.05)/.2),R.uniform(-1,1))
for s,g in K.get('nap',[]):
    for q,h in((0,1),(.19,.62)): u=np.arange(int(.30*SR))/SR; add(SF,at(s)+q,np.sin(2*np.pi*np.cumsum(46+44*np.exp(-u*40))/SR)*np.exp(-u*15)*np.minimum(1,u/.004),g*h*.42)
# ---- đàn gảy tai trâu (tập 22): câu nhạc năm nốt "tưng tưng tửng tòeng tưng", nhịp RIF. dan = đàn lon sữa bò [mốc, nhịp, to, nốt thứ tư đúng?], hat = trâu hát [mốc, nhịp, to, nốt gốc midi, cái?, lệch loa], phach = đuôi quất nhịp [mốc, nhịp, to]
RIF=[0,.36,.72,1.08,1.50]
def dayLon(m,d=1.7):                                    # dây cước trên lon thiếc: dây gảy + thùng lon kêu "tưng"
    y=tranh(m,d); q=np.arange(len(y))/SR; th=F(y,'band',[520,760])*1.5+F(y,'band',[1250,1700])*.9; z=.75*y+.55*th+.10*np.sin(2*np.pi*610*q)*np.exp(-q*26)+.05*np.sin(2*np.pi*1480*q)*np.exp(-q*34); return z/np.abs(z).max()*np.exp(-q*.9)
for s,kk,g,dung in K.get('dan',[]):
    for i,(r_,iv) in enumerate(zip(RIF,(0,0,4,7 if dung else 6,0))): y=dayLon(60+iv,1.7 if i<4 else 2.4); (i==3 and not dung) and (y:=np.interp(np.cumsum(2**((-.55*np.exp(-np.arange(len(y))/SR*9)+.30*np.sin(2*np.pi*7*np.arange(len(y))/SR)*np.exp(-np.arange(len(y))/SR*3))/12)),np.arange(len(y)),y,right=0)); add(SF,at(s)+r_*kk,y,g*(.30 if i!=3 else .38),(-.15,.1,-.05,.2,0)[i]); add(SF,at(s)+r_*kk,dayLon(72+iv,.8),g*.07,.1)
def giongTrau(m,d,oe=0,cai=0):                          # dây thanh + khoang mũi to: "ò", nốt sai mở ra thành "òe"
    n=int(d*SR); q=np.arange(n)/SR; k=q/d; f=hz(m-1.6*np.exp(-q*16)-(1.1*np.clip((k-.72)/.28,0,1)**2)+(.9*np.sin(np.pi*np.clip(k*1.4,0,1)) if oe else 0)+.24*np.sin(2*np.pi*5.2*q)*np.clip((q-.16)/.2,0,1)); p=np.cumsum(f)/SR; w=sum(np.sin(2*np.pi*h*p)/h**1.05 for h in range(1,34) if hz(m)*h<7000)+.05*R.normal(size=n)
    c=1.18 if cai else .84; mo=np.clip((k-.22)/.30,0,1) if oe else np.zeros(n); Fr=lambda f1,f2,f3:F(w,'band',[f1*c*.82,f1*c*1.2],1)*1.0+F(w,'band',[f2*c*.88,f2*c*1.13],1)*.75+F(w,'band',[f3*c*.93,f3*c*1.08],1)*.20
    y=(1-mo)*Fr(430,820,2350)+mo*Fr(560,1720,2500)*1.05+.22*F(w,'low',260); m0=np.clip(q/.09,0,1); y=y*m0+(1-m0)*F(w,'low',300)*.5; y/=np.sqrt((y**2).mean()); return y*np.minimum(1,q/.05)*np.clip((d-q)/.11,0,1)*(.75+.25*np.sin(np.pi*k))
for s,kk,g,m0,cai,pn in K.get('hat',[]):
    for i,(r_,iv,d) in enumerate(zip(RIF,(0,0,4,6,0),(.33,.33,.34,.41,.62))): add(SF,at(s)+r_*kk,giongTrau(m0+iv,d*kk*1.05,i==3,cai),g*(.105 if i!=3 else .135),pn)
def phach_(g): u=np.arange(int(.16*SR))/SR; x=R.normal(size=len(u)); return g*(F(x,'band',[900,5200])*np.exp(-u*52)*np.minimum(1,u/.003)+.8*np.sin(2*np.pi*(150*u+1.0*(1-np.exp(-u*70))))*np.exp(-u*40))
for s,kk,g in K.get('phach',[]):
    for i,r_ in enumerate((0,.36,.72,.92,1.50)): add(SF,at(s)+r_*kk,phach_(1+.25*(i==3)),g*.30,(-.3,.3)[i%2]); add(SF,at(s)+r_*kk-.07,F(R.normal(size=int(.09*SR)),'band',[700,2400])*np.sin(np.pi*np.arange(int(.09*SR))/(.09*SR)),g*.05)
# ---- vo = muỗi vo ve [bắt đầu, kết thúc, to, cao độ, [[tỉ lệ, to 0..1, lệch loa]]], ech = ếch ộp, buoc = cả đám chạy rầm rập [từ, đến, bước, to]
VO=np.zeros((2,N))
for s,e,g,f0,ks in K.get('vo',[]):
    n=int((at(e)-at(s))*SR); u=np.arange(n)/SR; k=np.arange(n)/n; X_=[q[0] for q in ks]; v_=np.interp(k,X_,[q[1] for q in ks]); pn=np.interp(k,X_,[q[2] for q in ks]); dv=np.gradient(v_)*SR
    q=np.cumsum(f0*(1+.05*np.sin(2*np.pi*3.3*u)+.03*np.sin(2*np.pi*7.9*u)+.10*np.clip(dv,-1,1)))/SR; w=2*(q%1)-1+.5*np.sin(2*np.pi*2*q); y=F(w,'band',[380,4200])*(1+.25*np.sin(2*np.pi*27*u))*v_*np.minimum(1,u/.04)*np.minimum(1,(u[-1]-u)/.05+1e-4); i=int(at(s)*SR); n=min(n,N-i); VO[0,i:i+n]+=(y*np.cos((pn+1)*np.pi/4))[:n]*g*.060; VO[1,i:i+n]+=(y*np.sin((pn+1)*np.pi/4))[:n]*g*.060
SF+=VO
for s,g,p in K.get('ech',[]):
    u=np.arange(int(.34*SR))/SR; k=u/.34; q=np.cumsum((92+46*k)*p)/SR; w=F(2*(q%1)-1,'band',[260*p,1500*p]); add(SF,at(s),w/np.abs(w).max()*np.sin(np.pi*k)**.5*(1+.5*np.sin(2*np.pi*41*u)),g*.22,R.uniform(-.4,.4))
for s,e,b_,g in K.get('buoc',[]):
    q=at(s)
    while q<at(e)-.05: u=np.arange(int(.12*SR))/SR; x=R.normal(size=len(u)); add(SF,q+R.uniform(0,.035),np.sin(2*np.pi*(78*u+1.2*(1-np.exp(-u*60))))*np.exp(-u*42)+.5*F(x,'band',[500,2400])*np.exp(-u*60),g*.15*R.uniform(.6,1),R.uniform(-.7,.7)); q+=b_*R.uniform(.55,1.2)
SF=rev(SF,1.4,.25)
CH=np.zeros((2,N))
if 'chim' in K:                   # chim sớm: vài loài, hót từng tràng ngắn
    for lo,hi,pan,nghi in((2900,4300,-.6,1.5),(3600,5200,.55,2.1),(2200,3000,.1,3.1)):
        q=R.uniform(.1,1)
        while q<T[-1]-1.2:
            f0,f1=R.uniform(lo,hi,2); n=int(R.integers(2,6)); d=R.uniform(.06,.13)
            for i in range(n): u=np.arange(int(d*SR))/SR; k=u/d; f=f0+(f1-f0)*k+140*np.sin(2*np.pi*38*u); add(CH,q+i*d*1.45,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*k)**1.3,R.uniform(.4,1),pan)
            q+=n*d*1.45+R.exponential(nghi)+.3
    CH=rev(CH,1.6,.35,7000)*env(K['chim'],.25)
# ---- trộn: nền tự lùi khi có giọng
sr,v=wavfile.read('out/audio.wav'); v=v.astype('f8')/32768; v=np.pad(v,(0,max(0,N-len(v))))[:N]
def lufs(x): wavfile.write('out/_d.wav',SR,(np.clip(x,-1,1).T).astype('f4')); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','out/_d.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
ph=sosfiltfilt(butter(1,3.2,fs=SR,output='sos'),(np.abs(v)>.02).astype(float)); du=np.clip(ph*1.5,0,1); vv=np.stack([v,v]); L=K['muc']
vv*=10**((K['giong'] if 'giong' in K else -14.4-lufs(vv))/20); X=vv.copy()   # đo ở dạng 2 kênh: giọng mono trải ra 2 loa to thêm 3 dB
for n,s,dd in(('nhac',M,L['lui']),('nuoc',W,L['lui']*.75),('gio',V,L['lui']*.75)):
    s=s*10**((L[n]-lufs(s*.2/np.abs(s).max()))/20)*.2/np.abs(s).max(); s=s*10**(-dd*du/20); wavfile.write(f'out/nen-{n}.wav',SR,s.T.astype('f4')); X+=s
if 'de' in K: X+=DE*10**((L['de']-lufs(DE*.2/np.abs(DE).max()))/20)*.2/np.abs(DE).max()*10**(-L['lui']*.6*du/20)
if 'chim' in K: X+=CH*10**((L['chim']-lufs(CH*.2/np.abs(CH).max()))/20)*.2/np.abs(CH).max()*10**(-L['lui']*.6*du/20)
X+=SF
for n,s,db in K.get('lop',[]):
    x=wavfile.read(f'out/giong/{n}.wav')[1].astype('f8'); x=x[:N-int(at(s)*SR)]; x=x/np.sqrt((x**2).mean())*10**(db/20); f=int(.12*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); B=np.zeros((2,N)); add(B,at(s),x); X+=rev(B,1.3,.35)
wavfile.write('out/_d.wav',SR,X.T.astype('f4'))
subprocess.run(['ffmpeg','-v','error','-y','-i','out/_d.wav','-af','alimiter=limit=-1.8dB:level=0:attack=3:release=80','-ar',str(SR),'-c:a','pcm_s16le','out/am-thanh.wav'],check=True)
b=X-vv; on=du>.8; r=lambda x,m:10*np.log10((F(x[0],'band',[300,3400])[m]**2).mean()); print('dai %.2f LUFS %.1f | trong dai tieng noi: giong hon nen %.1f dB (khi noi)'%(T[-1],lufs(X),r(vv,on)-r(b,on)))

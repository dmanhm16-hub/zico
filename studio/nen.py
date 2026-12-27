# Nhạc nền + tiếng nước + tiếng gió tự tổng hợp (không dùng mẫu có bản quyền), trộn dưới giọng đọc.
# python3 nen.py con-do  → đọc scenes/<phim>.giong.json, scenes/<phim>.nen.json, out/audio.wav (giọng) ; ra out/am-thanh.wav + 3 đường riêng để đo
import sys,json,re,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,sosfiltfilt,lfilter,fftconvolve
P=sys.argv[1]; SR=44100; J=json.load(open(f'scenes/{P}.giong.json')); K=json.load(open(f'scenes/{P}.nen.json')); T=np.cumsum([0]+[j['dur'] for j in J]); N=int(round(T[-1]*SR)); t=np.arange(N)/SR; R=np.random.default_rng(7)
F=lambda x,k,f,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
def note(s): return {'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[s[0]]+(s[1]=='b')*-1+(s[1]=='#')+12*(int(s[-1])+1)
at=lambda c:T[int(c)-1]+(c%1)*10                      # 12.05 = cảnh 12, giây thứ 0.5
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
for s,e,ch,g,br in K['pad']:
    a,b=at(s),(T[-1] if e>=len(J)+1 else at(e)); p=pad([note(x) for x in ch.split()],b-a,br=br); add(M,a,p[0]*1.4,G['pad']*g,-1); add(M,a,p[1]*1.4,G['pad']*g,1)
for s,seq,step,g in K['tranh']:
    for i,x in enumerate(seq.split()):
        if x!='-': add(M,at(s)+i*step+R.uniform(0,.012),tranh(note(x.strip('~')),b=.9 if '~' in x else 0),G['tranh']*g*R.uniform(.82,1),(-.35,.35)[i%2])
for s,x,d,g in K['sao']: add(M,at(s),sao(note(x),d),G['sao']*g,.15)
for s,e,step,g0,g1 in K['trong']:
    a,b=at(s),at(e); q=a
    while q<b-.05: g=g0+(g1-g0)*(q-a)/(b-a); add(M,q,trong(),G['trong']*g); add(M,q+.19,trong(47),G['trong']*g*.6); q+=step
for s,d in K['lang']: i=int(at(s)*SR); n=int(d*SR); f=int(.06*SR); m=np.ones(N); m[i:i+n]=.0; m=np.clip(fftconvolve(m,np.ones(f)/f,'same'),0,1); m[N-f:]=1; M*=m   # khoảng lặng trước cú lật
M=rev(M); M*=np.minimum(1,t/.4)*np.clip((T[-1]-t)/1.3,0,1)
# ---- nước: sóng vỗ + giọt + cú té nước
A=np.stack([F(F(R.normal(size=N),'band',[260,1500]),'low',1900) for _ in 'LR']); sw=np.zeros((2,N)); q=.0
while q<T[-1]:
    d=R.uniform(.7,1.5); n=int(d*SR); z=np.arange(n)/n; add(sw,q,(z**.6)*(1-z)**1.5*3.4,R.uniform(.45,1),R.uniform(-.7,.7)); q+=R.uniform(.45,1.05)
W=A*(.22+sw)*.5; q=.3
while q<T[-1]-.2:
    d=R.uniform(.05,.12); z=np.arange(int(d*SR))/SR; f=R.uniform(480,1300); add(W,q,np.sin(2*np.pi*(f*z+f*3.2*z*z))*np.exp(-z*38)*np.minimum(1,z/.004),R.uniform(.08,.3),R.uniform(-.8,.8)); q+=R.exponential(.42)
W=rev(W,1.1,.22)*env(K['nuoc'])
for s,g in K['te_nuoc']:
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
# ---- trộn: nền tự lùi khi có giọng
sr,v=wavfile.read('out/audio.wav'); v=v.astype('f8')/32768; v=np.pad(v,(0,max(0,N-len(v))))[:N]
def lufs(x): wavfile.write('out/_d.wav',SR,(np.clip(x,-1,1).T).astype('f4')); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','out/_d.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
ph=sosfiltfilt(butter(1,3.2,fs=SR,output='sos'),(np.abs(v)>.02).astype(float)); du=np.clip(ph*1.5,0,1); vv=np.stack([v,v]); L=K['muc']
vv*=10**((-14.4-lufs(vv))/20); X=vv.copy()   # đo ở dạng 2 kênh: giọng mono trải ra 2 loa to thêm 3 dB
for n,s,dd in(('nhac',M,L['lui']),('nuoc',W,L['lui']*.75),('gio',V,L['lui']*.75)):
    s=s*10**((L[n]-lufs(s*.2/np.abs(s).max()))/20)*.2/np.abs(s).max(); s=s*10**(-dd*du/20); wavfile.write(f'out/nen-{n}.wav',SR,s.T.astype('f4')); X+=s
wavfile.write('out/_d.wav',SR,X.T.astype('f4'))
subprocess.run(['ffmpeg','-v','error','-y','-i','out/_d.wav','-af','alimiter=limit=-1.8dB:level=0:attack=3:release=80','-ar',str(SR),'-c:a','pcm_s16le','out/am-thanh.wav'],check=True)
b=X-vv; on=du>.8; r=lambda x,m:10*np.log10((F(x[0],'band',[300,3400])[m]**2).mean()); print('dai %.2f LUFS %.1f | trong dai tieng noi: giong hon nen %.1f dB (khi noi)'%(T[-1],lufs(X),r(vv,on)-r(b,on)))

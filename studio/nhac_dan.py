# ĐÀN GUITAR THÙNG GẢY NGÓN, chơi một mình: vui, mộc, nhí nhảnh. Giai điệu tự viết, tiếng đàn tính bằng mô hình dây rung (không mẫu thu sẵn).
# Dùng trong nen.py: "dango":{"bpm":145,"doan":[[từ, tới, ô nhịp bắt đầu, "het"|"ngat"|"lo"]], "le":[[mốc,"E4 C#4",giây giữa 2 nốt,mức]], "vuot":[[mốc,"G3 … G5",giây/nốt,mức]]}
# Bản lặp liền không lời: python3 nhac_dan.py ra.wav [số ô nhịp 16|32]
import sys,numpy as np,subprocess
from scipy.signal import lfilter,butter,sosfilt,fftconvolve
NO={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def note(s): return NO[s[0]]+(s[1]=='#')-(s[1]=='b')+12*(int(s[-1])+1)
hz=lambda m:440*2**((m-69)/12)
# thế bấm: dây 6..1 (trầm -> cao), None = không gảy
TB={'G':[43,47,50,55,59,67],'C':[None,48,52,55,62,67],'D':[None,45,50,57,62,66],'Em':[40,47,52,55,62,67],'A':[None,45,52,57,61,64],'Am':[None,45,52,55,60,64],'D/F#':[42,None,50,57,62,66],'G/B':[None,47,50,55,62,67]}
# bè trầm luân phiên 4 phách: chỉ số dây
TR={'G':(0,2,1,2),'C':(1,2,1,3),'D':(2,3,1,3),'Em':(0,2,1,2),'A':(1,2,1,3),'Am':(1,2,1,3),'D/F#':(0,2,3,2),'G/B':(1,2,3,2)}
# giai điệu 16 ô, 8 móc đơn mỗi ô; '^' = luyến từ dưới lên một cung, '*' = quạt cả hợp âm
MEL=["*B4 - D5 ^E5 - G5 - E5","G5 - - E5 D5 - E5 -","B4 - D5 ^E5 - G5 A5 -","^A5 - F#5 - D5 E5 - -","*G5 - E5 G5 - B5 - G5","A5 - - G5 ^E5 - D5 -","B4 D5 - E5 - D5 B4 A4","*G4 - - D4 E4 - G4 -",
     "*E5 - G5 - - E5 G5 -","D5 - B4 - D5 - ^E5 -","*C#5 - E5 - A5 - G5 E5","^F#5 - D5 - A4 - - D5","*E5 - G5 - C6 - B5 G5","D5 - G5 - B5 - - A5","A5 G5 E5 - F#5 - D5 -","*G5 - - - D5 - B4 A4"]
HA=[('G','G'),('C','C'),('G','G/B'),('D','D'),('Em','Em'),('C','C'),('G','D'),('G','G'),('C','C'),('G','G/B'),('A','A'),('D','D/F#'),('C','C'),('G','Em'),('Am','D'),('G','D')]
class Dan:
    def __init__(s,SR): s.SR=SR; s.R=np.random.default_rng(145); s.K={}; s.H=s.than()
    def F(s,x,k,f,o=2): return sosfilt(butter(o,f,k,fs=s.SR,output='sos'),x)
    def than(s):                                   # thùng đàn: hốc khí ~100 Hz, mặt đàn ~200 Hz và chùm cộng hưởng gỗ
        n=int(.22*s.SR); q=np.arange(n)/s.SR; h=np.zeros((2,n)); R=np.random.default_rng(5)
        for f,b,g in((101,26,.30),(196,34,.30),(236,42,.24),(312,50,.30),(398,60,.32),(520,72,.34),(655,88,.36),(830,105,.36),(1080,130,.36),(1420,170,.32),(1900,220,.26),(2600,310,.24),(3500,430,.22),(4700,600,.18)):
            for c in(0,1): h[c]+=g*np.sin(2*np.pi*f*(1+R.uniform(-.004,.004))*q+R.uniform(-.5,.5))*np.exp(-np.pi*b*q)
        h/=np.sqrt((h**2).sum(1,keepdims=True)); return h
    def day(s,m,v,d,kieu=''):                      # một dây: gảy -> chạy vòng trên dây, hai phương rung lệch nhau chút xíu
        kk=(m,round(v,1),kieu,int(s.R.integers(3))); 
        if kk not in s.K:
            SR=s.SR; n=int(2.6*SR); f0=hz(m); o=np.zeros(n); r=np.random.default_rng(hash(kk[:2])%9999+kk[3])
            T60=np.interp(m,[40,55,67,84],[4.6,3.6,2.5,1.3])*(.28 if kieu=='bit' else 1)
            for dc,g,tt in((0,.72,1.),(.9,.38,1.7)):
                f=f0*2**(dc/1200); L=SR/f; S=np.interp(m,[40,64,84],[.42,.30,.20])+(.15 if kieu=='bit' else 0)   # S: độ mòn tiếng cao
                D=L-S; k=int(D-.15); a=(1-(D-k))/(1+(D-k)); rho=10**(-3*L/SR/(T60/tt)); 
                # dạng gảy: tam giác tại 1/6 dây + tiếng da ngón tay
                P=int(round(L)); p=.15+.03*r.uniform(-1,1); u=np.arange(P)/P; e=np.where(u<p,u/p,(1-u)/(1-p)); e=np.diff(np.r_[e,e[0]]); e=e/np.abs(e).max()+.16*r.normal(size=P); e=s.F(np.r_[e,np.zeros(400)],'low',min(2200+8500*v,SR*.45),1)
                x=np.zeros(n); x[:len(e)]=e
                # y = x + rho * [(1-S)+S z^-1] * allpass(a) * z^-k * y   (nhân mẫu số allpass vào hai vế)
                num=np.convolve([1,a],[1]); den=np.zeros(k+4); den[0]=1; den[1]=a; b=rho*np.convolve([1-S,S],[a,1]); den[k:k+3]-=b
                o+=g*lfilter(num,den,x)
            o=o/np.abs(o[:int(.4*SR)]).max(); s.K[kk]=o
        y=s.K[kk]; n=min(len(y),int((d+.06)*s.SR)); q=np.arange(n)/s.SR; return y[:n]*np.clip((d+.06-q)/.055,0,1)*np.minimum(1,q/.0008)
    def nap(s,ev,N,vong=0):                        # ev: (giây, dây, nốt, mức, kiểu, chặn lúc) -> 2 đường tiếng
        o=np.zeros((2,N)); SR=s.SR; cho={}
        ev=sorted(ev,key=lambda e:e[0]); kt={}
        for i in range(len(ev)-1,-1,-1): t,c,m,v,k,d=ev[i]; kt[i]=min(cho.get(c,1e9),d if d else 1e9); cho[c]=t
        for i,(t,c,m,v,k,d) in enumerate(ev):
            if k=='lv':                             # luyến: gảy nốt dưới rồi miết lên
                x0=s.day(m-2,v,2.); L=min(2.5,max(.1,kt[i]-t)); n=int((L)*SR); q=np.arange(n)/SR; w=np.cumsum(2**(2*np.clip((q-.045)/.05,0,1)/12)); y=np.interp(w,np.arange(len(x0)),x0,right=0)*np.clip((L-q)/.05,0,1)
            else: y=s.day(m,v,min(2.5,max(.06,kt[i]-t)),k)
            g=v*np.interp(m,[40,52,67,84],[.62,.60,.95,1.1]); a=int(round(t*SR)); ix=a+np.arange(len(y)); pan=np.interp(c,[0,5],[-.16,.18])
            if vong: ix%=N; 
            else: z=ix<N; ix=ix[z]; y=y[z]
            np.add.at(o[0],ix,y*g*np.cos((pan+1)*np.pi/4)); np.add.at(o[1],ix,y*g*np.sin((pan+1)*np.pi/4))
        if vong: h=[np.fft.irfft(np.fft.rfft(o[c])*np.fft.rfft(s.H[c],N),N) for c in(0,1)]
        else: h=[fftconvolve(o[c],s.H[c])[:N] for c in(0,1)]
        X=o*.55+np.stack(h)*.62; 
        # phòng nhỏ, ấm
        n=int(.55*SR); r=np.random.default_rng(3); e=np.exp(-6.9*np.arange(n)/SR/.42); W=np.stack([s.F(r.normal(size=n)*e,'band',[220,5200]) for _ in'LR']); W/=np.sqrt((W**2).sum(1,keepdims=True))
        X=X+.13*np.stack([np.fft.irfft(np.fft.rfft(X[c])*np.fft.rfft(W[c],N),N) if vong else fftconvolve(X[c],W[c])[:N] for c in(0,1)]); return s.mau(X,vong)
    MAU=[-4.3, -5.6, -7.0, -7.8, -8.2, -6.8, -4.0, -2.4, 0.7, 5.6, 7.7, 8.1, 9.7, 11, 11, 11, 11]
    def mau(s,X,vong):                               # chỉnh màu tiếng cho mộc và sáng như đàn thu thật
        from scipy.signal import firwin2
        c=[80,110,150,200,270,360,480,640,850,1130,1500,2000,2700,3600,4800,6400,8500]; h=firwin2(2049,[0,40]+c+[11000,s.SR/2],10**(np.array([-14,-10]+list(s.MAU)+[s.MAU[-1]-3,-30])/20),fs=s.SR); N=X.shape[1]
        if vong: return np.stack([np.roll(np.fft.irfft(np.fft.rfft(x)*np.fft.rfft(h,N),N),-1024) for x in X])
        return np.stack([fftconvolve(x,h)[1024:1024+N] for x in X])
    def o_nhip(s,t,b,B,tt=1,nhe=1.):               # một ô nhịp
        ev=[]; R=s.R; r=lambda a:R.normal()*a; b%=16; h=HA[b]; x=MEL[b].split(); E=B/2; tho=(1.,.86,.94,.78)[b%4]
        for ph in range(4):
            c=h[ph//2]; i=TR[c][ph if h[0]==h[1] else (ph%2)*2 if False else (0,1)[ph%2]]; ev.append((t+ph*B+r(.004),i,TB[c][i],(.88 if ph==0 else .56 if ph==2 else .40)*nhe*tho*(1+r(.08)),'',0))
        for i,z in enumerate(x):
            tm=t+i*E+(.010 if i%2 else 0)+r(.005); c=h[i//4]
            if z=='-':
                if i%2 and tt and (b*7+i*3)%5<3: j=(3,4)[(i//2+b)%2]; ev.append((tm,j,TB[c][j],.22*nhe*(1+r(.15)),'',0))     # nốt lấp giữa, thật nhẹ
                continue
            q=z.strip('*^'); m=note(q); 
            if z[0]=='*': [ev.append((tm+.011*j,j,TB[c][j],(.46+.03*j)*nhe,'',0)) for j in range(1,5) if TB[c][j]]; tm+=.05
            ev.append((tm,5 if m>=62 else 4,m,(1.0 if i%4==0 or z[0]=='*' else .80 if i%2 else .60)*nhe*tho*(1+r(.09)),'lv' if z[0]=='^' else '',0))
        return ev
def cho_phim(SR,N,at,T,K):
    D=Dan(SR); k=K['dango']; B=60/k.get('bpm',145); ev=[]; bar=4*B
    for a,z,b0,ket in k['doan']:
        t0=at(a); t1=min(at(z) if z<=len(T)-1+.999 and int(z)<=len(T)-1 else T[-1],T[-1]); L=t1-t0; nb=max(1,round(L/bar*2)/2); bb=L/nb/4 if abs(L/(nb*bar)-1)<.07 else B; q=[]; b=0; t=t0      # co giãn nhịp chút xíu (<7%) để câu nhạc hết đúng chỗ
        while t<t1-.05: q+=D.o_nhip(t,b0+b,bb); t+=4*bb; b+=1
        q=[e for e in q if e[0]<t1-(.12 if ket!='lo' else 0)]
        if ket=='het': q+=[(t1-.02+.014*j,j,m,.62+.03*j,'',0) for j,m in enumerate(TB['G']) if m]          # quạt một hợp âm dứt câu, để ngân
        if ket=='ngat': q=[(a_,c,m,v,kk,t1) for a_,c,m,v,kk,_ in q]+[(t1-.10,3,55,.75,'bit',0),(t1-.10,2,50,.7,'bit',0)]   # bịt dây cái "cộp"
        ev+=q
    for a,s_,d,g in k.get('le',[]): [ev.append((at(a)+i*d,4,note(x.strip('^')),g,'lv' if x[0]=='^' else '',0)) for i,x in enumerate(s_.split()) if x!='-']
    for a,s_,d,g in k.get('vuot',[]): [ev.append((at(a)+i*d,(3,4,5)[i%3],note(x),g*(.7+.3*i/len(s_.split())),'',0)) for i,x in enumerate(s_.split())]
    return D.nap(ev,N)
if __name__=='__main__':
    from scipy.io import wavfile
    SR=48000; ra=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 32; B=60/145; D=Dan(SR); N=int(round(n*4*B*SR)); ev=[]
    for b in range(n): ev+=D.o_nhip(b*4*B,b,B)
    X=D.nap(ev,N,1); X/=np.percentile(np.abs(X),99.95); X=np.tanh(X*.9); t=ra+'.tam.wav'; wavfile.write(t,SR,(np.concatenate([X]*3,1).T*.6).astype('f4'))
    i=float([l for l in subprocess.run(['ffmpeg','-hide_banner','-i',t,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('\n') if 'I:' in l][-1].split()[1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',t,'-af',f'volume={-15-i}dB,aresample=192000,alimiter=limit=-1.6dB:level=0:attack=3:release=90,aresample=48000,atrim=start_sample={N}:end_sample={2*N}','-c:a','pcm_s24le',ra],check=True); import os; os.remove(t); print(ra,round(N/SR,2),'giay')

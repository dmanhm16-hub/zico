# GUITAR THÙNG GẢY NGÓN, bản 2: tiếng đàn THU THẬT (kho MuseScore_General / FluidR3, giấy phép MIT), giai điệu tự viết, 32 ô nhịp: A - A' - B - cao trào.
# Cần: apt-get install fluidsynth musescore-general-soundfont ; pip install mido
# nen.py dùng khi có "dango" với "v":2. Bản lặp liền: python3 nhac_dan2.py ra.wav [mot]     (mot = chỉ một cây đàn, không đệm)
import sys,os,subprocess,tempfile,numpy as np,mido
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve,firwin2
from nhac_dan import note,TB,TR
SF='/usr/share/sounds/sf3/MuseScore_General_Full.sf3'; DAN=25
# móc đơn; '^' luyến lên, '*' quạt hợp âm, '+' chồng hai nốt, '.' nốt ma (bịt)
MEL=["^B4 - - D5 - - G5 -","E5 - D5 - B4 - - -","^E5 - - G5 - - E5 -","D5 - B4 - D5 - - -","B4 - D5 G5 - B5 - A5","G5 - E5 - G5 - - -","A5 - G5 E5 - D5 - A4","*G4 - - D5 *G5 - - -",
     "^B4+G4 - - D5+B4 - - G5+D5 -","E5 D5 B4 D5 E5 - - -","^E5+C5 - - G5+E5 - - E5+C5 -","D5 - B4 A4 B4 - D5 -","B4 - D5 G5 - B5 - D6","B5 - A5 G5 E5 - - -","C5 E5 A5 - F#5 - D5 F#5","*G5 - - B4 *G4 - - -",
     "E5 - - - G5 - B5 -","A5 - - F#5 - - D5 -","G5 - - - E5 - C5 -","D5 - - B4 - - D5 -","C5 - E5 - A5 - - G5","B5+G5 - - G5 - - E5 -","C6 - B5 - A5 - G5 -","^A5 - F#5 - D5 E5 F#5 A5",
     "*^B4 - - D5 - - G5 -","E5 - D5 - B4 - G5 B5","*^E5 - - G5 - - C6 -","B5 - G5 - D5 - - -","*B5+G5 - A5 G5 - E5 - D5","G5 - E5 - B4 - E5 -","A4 C5 E5 - F#5 - A5 -","*G5 - D5 - B4 - A4 -"]
_g=('G','G'); _c=('C','C'); _a=('Am','D')
HA=[_g,('G','G/B'),_c,_g,_g,('Em','Em'),_a,_g]+[_g,('G','G/B'),_c,_g,_g,('Em','Em'),_a,_g]+[('Em','Em'),('D/F#','D'),_c,('G','G/B'),('Am','Am'),('Em','Em'),_c,('D','D/F#')]+[_g,('G','G/B'),_c,_g,_g,('Em','Em'),_a,('G','D')]
TO=[.80]*4+[.86]*4+[.88]*4+[.92]*4+[.74,.76,.80,.82,.86,.90,.95,1.]+[1.]*7+[.88]       # đường to nhỏ của cả bài
class Ban:
    def __init__(s,seed=7): s.R=np.random.default_rng(seed); s.e=[]            # e: (giây, kênh, nốt, lực 0..1, hết lúc, luyến)
    def r(s,a): return float(s.R.normal())*a
    def o(s,t,b,B,dem=1,nhe=1.,loi=None):
        b%=32; h=HA[b]; x=MEL[b].split(); E=B/2; S=s.e; g=TO[b]*nhe; dp=E*.10            # móc lẻ trễ một chút: nhún
        ban=[]
        for ph in range(4):                         # ngón cái: trầm - giữa - trầm - giữa
            c=h[ph//2]; i=TR[c][ph%2 if h[0]!=h[1] else ph]; ban.append((t+ph*B+s.r(.005),i,TB[c][i],(.60,.40,.52,.38)[ph]*g*(1+s.r(.06)),0,0))
        for i,z in enumerate(x):
            tm=t+i*E+(dp if i%2 else 0)+s.r(.006); c=h[i//4]
            if z=='-':
                k=(b*5+i*3)%7
                if i%2 and k<4: j=(3,2,4,3)[k]; ban.append((tm,j,TB[c][j] or 55,.24*g*(1+s.r(.15)),0,0))
                elif i%2 and k==5 and b%8>3: ban.append((tm,2,(TB[c][2] or 50),.30*g,tm+.035,0))            # nốt ma "cục"
                continue
            q=z.strip('*^').split('+'); m=note(q[0]); v=(.90 if '*' in z else .80 if i in(0,3,6) else .70)*g*(1+s.r(.07))
            if '*' in z: [ban.append((tm+.013*j+s.r(.002),j,TB[c][j],(.42+.04*j)*g,0,0)) for j in range(0,5) if TB[c][j]]; tm+=.062
            ban.append((tm,5,m,v,0,2 if '^' in z else 0))
            for n in q[1:]: ban.append((tm-.012,4,note(n),v*.70,0,0))
        if b%8==7 and b!=31:                        # cuối câu: rải nhanh một nhát cho lí lắc
            pass
        S+=ban
        if dem and b>=8:                            # đệm khẽ: đàn thứ hai chặt phách yếu, trầm mềm, lắc nhẹ
            for ph in range(4):
                c=h[ph//2]; tt=t+ph*B+E+dp*.6+s.r(.004)
                if ph%2==1 or b>=24: [S.append((tt+.007*j,6,n+12 if n<55 else n,(.20+.02*j)*g,tt+.11,0)) for j,n in enumerate([n for n in TB[c][2:5] if n])]
            for ph in(0,2): c=h[ph//2]; n=next(n for n in TB[c] if n); S.append((t+ph*B+s.r(.004),7,n-12 if n>=40 else n,.46*g,t+ph*B+B*.9,0))
            if b>=16: [S.append((t+i*E+(dp if i%2 else 0)+s.r(.004),9,82,(.16,.30)[i%2]*g,0,0)) for i in range(8)]
            if b>=24: [S.append((t+ph*B+s.r(.004),9,37,.17*g,0,0)) for ph in(1,3)]
    def nap(s,L,SR,them=1.5):                       # -> (2, L giây)
        ev=sorted(s.e,key=lambda e:e[0]); hd={}; M=[]
        for i in range(len(ev)-1,-1,-1):            # mỗi dây chỉ một nốt: nốt sau chặn nốt trước
            t,k,n,v,z,lv=ev[i]; e=min(z or 1e9,hd.get(k,1e9) if k<6 else 1e9,t+(2.4 if k<6 else .5)); 
            if k<6: hd[k]=t-.004
            V=int(np.clip(round(127*max(v,.02)**.82),6,124)); t=max(0,t); e=max(t+.03,e); M.append((t,1,mido.Message('note_on',channel=k,note=int(n),velocity=V))); M.append((e,0,mido.Message('note_off',channel=k,note=int(n),velocity=0)))
            if lv: [M.append((t+.035+.012*j if j else max(0,t-.002),0 if j==0 else 2,mido.Message('pitchwheel',channel=k,pitch=int(-8192*(1-j/5))))) for j in range(6)]
        mf=mido.MidiFile(ticks_per_beat=9600); tr=mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo',tempo=500000,time=0))
        for k in range(6): tr.append(mido.Message('program_change',channel=k,program=DAN,time=0)); tr.append(mido.Message('control_change',channel=k,control=10,value=int(58+2.4*k),time=0)); tr.append(mido.Message('control_change',channel=k,control=7,value=112,time=0))
        for k,p,pan,vol in((6,24,30,92),(7,32,64,100)): tr.append(mido.Message('program_change',channel=k,program=p,time=0)); tr.append(mido.Message('control_change',channel=k,control=10,value=pan,time=0)); tr.append(mido.Message('control_change',channel=k,control=7,value=vol,time=0))
        tr.append(mido.Message('control_change',channel=9,control=10,value=92,time=0)); tr.append(mido.Message('control_change',channel=9,control=7,value=84,time=0))
        la=0
        for t,_,m in sorted(M,key=lambda q:(q[0],q[1])): k=int(round(t*19200)); tr.append(m.copy(time=max(0,k-la))); la=max(la,k)
        tr.append(mido.MetaMessage('end_of_track',time=int(them*19200)))
        with tempfile.TemporaryDirectory() as d:
            mf.save(d+'/a.mid'); subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.5','-r',str(SR),'-O','float','-F',d+'/a.wav',SF,d+'/a.mid'],check=True,capture_output=True); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',d+'/a.wav','-f','f32le','-ac','2','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).T.astype('f8')
        N=int(round(L*SR)); return np.pad(x,((0,0),(0,max(0,N-x.shape[1]))))[:,:N]
MAU=[6,5,-1,-1.5,-2,-1.5,-1,-1,0,1.5,2.5,3,2,1,.5,0,0]; TAN=[80,110,150,200,270,360,480,640,850,1130,1500,2000,2700,3600,4800,6400,8500]
def hoan(X,SR,mau=1):                               # màu tiếng + phòng gỗ nhỏ
    if mau: h=firwin2(2049,[0,40]+TAN+[11000,SR/2],10**(np.array([-14,-8]+[a+0. for a in MAU]+[MAU[-1]-2,-24])/20),fs=SR); X=np.stack([fftconvolve(x,h)[1024:1024+X.shape[1]] for x in X])
    r=np.random.default_rng(3); n=int(.9*SR); q=np.arange(n)/SR; F=lambda x,k,f:sosfilt(butter(2,f,k,fs=SR,output='sos'),x); W=np.stack([F(r.normal(size=n)*np.exp(-6.9*q/.7)*np.minimum(1,q/.006),'band',[250,6500]) for _ in'LR'])
    for c,ds in enumerate(((.011,.019,.031),(.013,.023,.035))): [W[c].__setitem__(int(d*SR),W[c][int(d*SR)]+g*30) for d,g in zip(ds,(.5,.35,.25))]
    W/=np.sqrt((W**2).sum(1,keepdims=True)); return X+.20*np.stack([fftconvolve(X[c],W[c])[:X.shape[1]] for c in(0,1)])
def cho_phim(SR,N,at,T,K):
    k=K['dango']; B=60/k.get('bpm',145); bar=4*B; P=Ban(); L=N/SR
    for a,z,b0,ket in k['doan']:
        t0=at(a); t1=min(at(z),T[-1]) if int(z)<len(T) else T[-1]; D=t1-t0; nb=max(1,round(D/bar*2)/2); bb=D/nb/4 if abs(D/(nb*bar)-1)<.07 else B; n0=len(P.e); t=t0; b=0
        while t<t1-.05: P.o(t,b0+b,bb,k.get('dem',1)); t+=4*bb; b+=1
        q=[e for e in P.e[n0:] if e[0]<t1-(.12 if ket!='lo' else 0)]
        if ket=='ngat': q=[(a_,c,m,v,min(z_ or 1e9,t1),lv) for a_,c,m,v,z_,lv in q]+[(t1-.10,c,m,.5,t1-.065,0) for c,m in((2,50),(3,55))]
        if ket=='het': q+=[(t1-.02+.014*j,j,m,.55+.03*j,0,0) for j,m in enumerate(TB['G']) if m]
        P.e[n0:]=q
    for a,s_,d,g in k.get('le',[]): P.e+=[(at(a)+i*d,4,note(x.strip('^')),g,at(a)+i*d+.9,2 if x[0]=='^' else 0) for i,x in enumerate(s_.split()) if x!='-']
    for a,s_,d,g in k.get('vuot',[]): P.e+=[(at(a)+i*d,3+i%3,note(x),g*(.7+.3*i/len(s_.split())),0,0) for i,x in enumerate(s_.split())]
    return hoan(P.nap(L,SR),SR)
if __name__=='__main__':
    SR=48000; ra=sys.argv[1]; dem='mot' not in sys.argv; B=60/145; L=32*4*B; P=Ban()
    for v in range(3):
        P.R=np.random.default_rng(7)                # ba vòng y hệt nhau, lấy vòng giữa -> lặp liền
        for b in range(32): P.o(v*L+b*4*B,b,B,dem)
    X=hoan(P.nap(3*L,SR),SR); X*=.5/np.percentile(np.abs(X),99.9); n=int(round(L*SR)); t=ra+'.tam.wav'; wavfile.write(t,SR,X.T.astype('f4'))
    i=float([l for l in subprocess.run(['ffmpeg','-hide_banner','-i',t,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('\n') if 'I:' in l][-1].split()[1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',t,'-af',f'volume={-16-i}dB,aresample=192000,alimiter=limit=-1.6dB:level=0:attack=4:release=90,aresample=48000,atrim=start_sample={n}:end_sample={2*n}','-c:a','pcm_s24le',ra],check=True); os.remove(t); print(ra,round(n/SR,2),'giay')

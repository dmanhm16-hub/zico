"""Soạn nhạc bằng code -> FluidSynth (nhạc cụ thật, FluidR3 GM) + hiệu ứng, trộn với giọng -> build/mix.wav"""
import json,os,random,subprocess,wave,numpy as np,mido
from concurrent.futures import ThreadPoolExecutor
SR=48000;SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';os.makedirs('build/mid',exist_ok=True)
TL=json.load(open('build/timeline.json'));DUR=TL['dur'];N=int(DUR*SR)
class Song:
    def __init__(s,bpm):s.bpm=bpm;s.ev=[];s.ch={}
    def inst(s,ch,prog,vol,pan=64,rev=60):s.ch[ch]=(prog,vol,pan,rev)
    def n(s,ch,p,b,d,v):
        h=random.uniform(-.008,.012);s.ev+=[(max(0,b+h),1,ch,p,int(max(1,min(127,v+random.uniform(-5,5))))),(b+d,0,ch,p,0)]
    def save(s,name):
        m=mido.MidiFile(ticks_per_beat=480);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=mido.bpm2tempo(s.bpm)))
        for c,(p,v,pan,r) in s.ch.items():
            if c!=9:t.append(mido.Message('program_change',channel=c,program=p))
            for cc,x in((7,v),(10,pan),(91,r)):t.append(mido.Message('control_change',channel=c,control=cc,value=x))
        last=0
        for b,on,c,p,v in sorted(s.ev,key=lambda e:(e[0],e[1])):
            k=int(b*480);t.append(mido.Message('note_on'if on else'note_off',channel=c,note=p,velocity=v,time=k-last));last=k
        m.save(f'build/mid/{name}.mid')
        subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-F',f'build/mid/{name}.wav',SF,f'build/mid/{name}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
MAJ=[0,2,4,5,7,9,11]
def chord(root,q):return[root+i for i in{'M':(0,4,7),'m':(0,3,7),'M7':(0,4,7,11),'m7':(0,3,7,10),'7':(0,4,7,10),'9':(0,4,10,14),'m9':(0,3,10,14),'d':(0,3,6,9),'s':(0,5,7)}[q]]
def motif(s,ch,prog,bars,oct,v,dens,seed,bpb=4,dur=.9):
    """giai điệu: lặp mô-típ 2 ô nhịp, bám nốt hợp âm ở phách mạnh"""
    r=random.Random(seed);rh=[[x*.5 for x in range(bpb*2)if r.random()<(dens if x%2 else dens+.35)]for _ in range(2)];last=oct+4
    for b in range(bars):
        if b%8==7:continue
        c=chord(*prog[b%len(prog)]);pool=sorted({oct+(x-oct)%12+k for x in c for k in(0,12)})
        for i,x in enumerate(rh[b%2]):
            last=min(pool,key=lambda p:abs(p-last-r.choice([-3,-2,0,2,3]))+(p==last)*2);nx=rh[b%2][i+1]if i+1<len(rh[b%2])else bpb;s.n(ch,last,b*bpb+x,(nx-x)*dur,v)
def dark():
    s=Song(66);s.inst(0,48,86,50,90);s.inst(1,0,92,74,90);s.inst(2,43,84,64,70);s.inst(3,91,58,64,90);P=[(50,'m'),(46,'M'),(43,'m'),(45,'7')]
    for b in range(24):
        c=chord(*P[b//2%4]);
        if b%2==0:
            for p in c:s.n(0,p+12,b*4,7.8,46);s.n(3,p+12,b*4,7.9,40)
            s.n(2,c[0]-12,b*4,7.5,62)
        for i,k in enumerate((0,2,1,2)):s.n(1,c[k%len(c)]+24,b*4+i,1.6,44 if i else 56)
    return s
def title():
    s=Song(80);s.inst(0,48,110);s.inst(1,60,96);s.inst(2,47,110);s.inst(3,46,90,80,90);s.inst(4,52,80);s.inst(5,14,80)
    for b,(r,q) in enumerate([(53,'M'),(55,'M'),(57,'m'),(57,'m')]):
        c=chord(r,q)
        for p in c:s.n(0,p+12,b*2,2.1 if b<3 else 3,70+b*10);s.n(4,p+12,b*2,2.1,60+b*8);s.n(1,p,b*2,2,60+b*10)
        for i in range(8):s.n(3,(c*3)[i%9]+12*(i//3)+12,b*2+i*.25,.6,66)
        s.n(2,c[0]-12,b*2,1,90)
    for i in range(8):s.n(2,45,5+i*.125,.12,50+i*8)
    s.n(5,81,6,3,80);return s
def comedy():
    s=Song(116);s.inst(0,45,112,50);s.inst(1,12,92,84);s.inst(2,70,88,64);s.inst(3,32,96);s.inst(4,71,76,40);s.inst(9,0,72,64,40);P=[(48,'M'),(45,'m'),(50,'m'),(43,'7'),(48,'M'),(53,'M'),(50,'m7'),(43,'7')]
    for b in range(40):
        c=chord(*P[b%8]);t=b*4
        s.n(3,c[0]-12,t,.8,84);s.n(3,c[2]-12,t+2,.8,78)
        for o in(1,3):
            for p in c[:3]:s.n(0,p+12,t+o,.3,66)
        for o in(.5,1.5,2.5,3.5):s.n(9,42,t+o,.1,38)
        s.n(9,37,t+1,.1,46);s.n(9,37,t+3,.1,50)
        if b%8 in(6,7):s.n(2,c[0],t,.4,72);s.n(2,c[1],t+.5,.4,70);s.n(2,c[2],t+1,.8,74)
    motif(s,1,P,40,72,72,.4,5,dur=.5);motif(s,4,P[4:]+P[:4],40,67,52,.12,9);return s
def jazz():
    s=Song(104);s.inst(0,32,112,60);s.inst(1,11,92,84,80);s.inst(2,0,80,44,60);s.inst(3,59,76,70,80);s.inst(9,0,74,64,50);P=[(50,'m9'),(43,'9'),(48,'M7'),(45,'7'),(50,'m9'),(43,'9'),(52,'m7'),(45,'7')]
    for b in range(48):
        c=chord(*P[b%8]);t=b*4;w=[c[0]-12,c[1]-12,c[2]-12 if c[2]-c[0]<9 else c[0]-5,c[0]-12+(1 if b%2 else -1)*1]
        for i,p in enumerate(w):s.n(0,p,t+i,.9,86 if i%2==0 else 78)
        for i in range(4):
            s.n(9,51,t+i,.1,50)
            if i%2:s.n(9,51,t+i+.66,.1,40);s.n(9,44,t+i,.1,50)
        for o in((.66,2.5)if b%2 else(1.66,)):
            for p in c[1:]:s.n(2,p+12,t+o,.5,54)
    motif(s,1,P,48,72,70,.32,11,dur=1.);motif(s,3,P,48,60,46,.06,4);return s
def tension():
    s=Song(92);s.inst(0,48,80,64,80);s.inst(1,43,104,50,50);s.inst(2,115,70,90,60);s.inst(3,8,64,30,90);s.inst(4,95,60,64,90);s.inst(9,0,70);P=[(45,'m'),(45,'m'),(41,'M'),(40,'7')]
    for b in range(36):
        c=chord(*P[b//2%4]);t=b*4
        for i in range(8):s.n(1,c[0]-12 if i%4 else c[0],t+i*.5,.35,72 if i%4==0 else 52)
        for i in range(4):s.n(2,76 if i%2 else 71,t+i,.1,44)
        if b%2==0:
            for p in c:s.n(0,p+12,t,7.8,46);s.n(4,p+12,t,7.8,40)
        if b%4==3:s.n(3,88,t+1,2,50);s.n(3,87,t+2.5,2,46)
        s.n(9,35,t,.2,64)
    return s
def dream():
    s=Song(72);s.inst(0,46,104,76,100);s.inst(1,89,76,64,100);s.inst(2,8,76,40,100);s.inst(3,52,60,64,100);s.inst(4,73,70,54,100);P=[(53,'M7'),(55,'M'),(52,'m7'),(57,'m7'),(53,'M7'),(55,'M'),(48,'M7'),(48,'M7')]
    for b in range(28):
        c=chord(*P[b%8]);t=b*4;a=(c+[c[0]+12,c[1]+12,c[2]+12])
        for i in range(8):s.n(0,a[(i if i<5 else 8-i)%len(a)]+12,t+i*.5,1.4,58)
        for p in c:s.n(1,p+12,t,4,50);s.n(3,p+12,t,4,36)
        s.n(1,c[0]-12,t,4,56)
    motif(s,2,P,28,84,50,.12,3);motif(s,4,P,28,72,54,.03,21);return s
def city():
    s=Song(82);s.inst(0,4,100,54,60);s.inst(1,33,104);s.inst(2,89,56,64,90);s.inst(3,26,70,84,70);s.inst(9,0,88,64,40);P=[(53,'M7'),(52,'7'),(57,'m9'),(55,'9')]
    for b in range(24):
        c=chord(*P[b%4]);t=b*4
        for o,d in((0,1.4),(1.5,1),(2.75,1)):
            for p in c:s.n(0,p+(12 if p<60 else 0),t+o,d,58)
        s.n(1,c[0]-12,t,1.2,84);s.n(1,c[0]-12,t+1.5,.5,72);s.n(1,c[2]-12 if c[2]-c[0]<9 else c[0]-5,t+2.5,1,76)
        for o in(0,2.5):s.n(9,36,t+o,.1,88)
        for o in(1,3):s.n(9,38,t+o,.1,66)
        for i in range(8):s.n(9,42,t+i*.5+(.08 if i%2 else 0),.1,46 if i%2==0 else 34)
        for p in c:s.n(2,p+12,t,4,38)
    motif(s,3,P,24,69,52,.18,8);return s
def bright():
    s=Song(108);s.inst(0,24,104,46,50);s.inst(1,32,92);s.inst(2,9,72,86,80);s.inst(3,12,76,74,60);s.inst(4,73,66,50,80);s.inst(9,0,76,64,40);P=[(48,'M'),(55,'M'),(57,'m'),(53,'M'),(48,'M'),(52,'m'),(53,'M'),(55,'7')]
    for b in range(52):
        c=chord(*P[b%8]);t=b*4
        for i,o in enumerate((0,1,1.5,2.5,3,3.5)):
            for j,p in enumerate(c):s.n(0,p+(12 if p<55 else 0),t+o+j*.02,.45,64 if i in(0,3)else 50)
        s.n(1,c[0]-12,t,1.4,82);s.n(1,c[2]-12,t+2,1.4,76)
        for i in range(8):s.n(9,70,t+i*.5,.1,50 if i%2 else 34)
        s.n(9,36,t,.1,70);s.n(9,36,t+2,.1,60);s.n(9,39,t+1,.1,40);s.n(9,39,t+3,.1,40)
    motif(s,3,P,52,72,64,.3,14,dur=.6);motif(s,2,P,52,84,42,.05,31);motif(s,4,P,52,72,48,.08,17);return s
def ending():
    s=Song(68);s.inst(0,0,104,60,80);s.inst(1,48,80,64,90);s.inst(2,42,76,50,90);s.inst(3,8,56,84,100);P=[(53,'M'),(55,'M'),(52,'m'),(57,'m'),(50,'m7'),(55,'7'),(48,'M'),(48,'M')]
    for b in range(24):
        c=chord(*P[b%8]);t=b*4;a=[c[0]-12,c[2]-12,c[0],c[1],c[2],c[1],c[0],c[2]-12]
        for i,p in enumerate(a):s.n(0,p+12 if p<48 else p,t+i*.5,1.4,50)
        if b>=2:
            for p in c:s.n(1,p+12,t,4,min(66,38+b*3))
            s.n(2,c[0],t,4,54)
    motif(s,0,P,24,72,66,.1,6);motif(s,3,P,24,84,40,.03,2);return s
G=dict(dark=dark,title=title,comedy=comedy,jazz=jazz,tension=tension,dream=dream,city=city,bright=bright,ending=ending)
GAIN=dict(dark=.8,title=1.5,comedy=.8,jazz=.85,tension=.85,dream=.95,city=.8,bright=.8,ending=1.05)
def load(k):
    random.seed(k);G[k]().save(k);w=wave.open(f'build/mid/{k}.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
    return a/np.sqrt((a**2).mean())*.07
M={k:load(k)for k in G}
bgm=np.zeros((N,2),np.float32)
cues=[]
for e in TL['ev']:
    if e['c']=='music':cues.append((e['t'],e['a']))
    if e['c']=='chapter':cues.append((e['t']-.3,''))
cues.append((DUR,''))
for (t0,k),(t1,_) in zip(cues,cues[1:]):
    if not k:continue
    a=M[k];n=int((t1-t0+(.9 if k!='title'else 2))*SR);x=np.tile(a,(n//len(a)+1,1))[:n]*GAIN[k];f=int(.9*SR);x=x.copy();x[-f:]*=np.linspace(1,0,min(f,n))[:,None]
    if k not in('title',):x[:SR//4]*=np.linspace(0,1,SR//4)[:,None]
    i=max(0,int(t0*SR));j=min(N,i+n);bgm[i:j]+=x[:j-i]
# ---- hiệu ứng
rng=np.random.default_rng(3);sfx=np.zeros((N,2),np.float32)
tt=lambda d:np.arange(int(d*SR))/SR
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
def verb(x,d=.9,g=.25):
    ir=rng.standard_normal(int(d*SR))*np.exp(-tt(d)/(d/5));ir/=np.sqrt((ir**2).sum());n=len(x)+len(ir);return np.pad(x,(0,len(ir)))[:n]+g*np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(ir,n),n)
def tone(f,d,dec):t=tt(d);return(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-t/dec)*np.minimum(1,t/.003)
def cat(*p):
    n=max(int(o*SR)+len(x)for o,x in p);r=np.zeros(n)
    for o,x in p:r[int(o*SR):int(o*SR)+len(x)]+=x
    return r
def whoosh(d=.5):n=len(tt(d));x=rng.standard_normal(n);k=np.linspace(0,1,n);return(lp(x,6)*k+lp(x,30)*2*(1-k)-lp(x,90))*np.sin(np.pi*k)**2
def boom():t=tt(1.6);return np.sin(2*np.pi*(42*t+16*(1-np.exp(-t/.05))))*np.exp(-t/.45)+.4*lp(rng.standard_normal(len(t)),10)*np.exp(-t/.08)
SF_={'pop':(lambda:tone(880,.12,.03)+np.sin(2*np.pi*(500*tt(.12)+3000*tt(.12)**2))*np.exp(-tt(.12)/.03),.10),'whoosh':(whoosh,.35),
'don':(lambda:verb(boom(),1.4,.35),.5),'reveal':(lambda:verb(cat(*[(i*.07,tone(f,.9,.3))for i,f in enumerate((784,988,1175,1568))]),1.2,.4),.085),
'ding':(lambda:verb(cat((0,tone(1319,.8,.25)),(.09,tone(1760,1.,.3))),.8,.3),.09),'flash':(lambda:cat(*[(i*.23+rng.random()*.1,rng.standard_normal(1600)*np.exp(-np.arange(1600)/260))for i in range(6)]),.16),
'huh':(lambda:cat((0,tone(311,.22,.09)),(.14,tone(622,.35,.1))),.13),'sad':(lambda:cat(*[(i*.17,tone(f,.3,.12))for i,f in enumerate((392,370,349,330))]),.08),
'type':(lambda:cat(*[(i*.055,rng.standard_normal(500)*np.exp(-np.arange(500)/70))for i in range(22)]),.05),'tick':(lambda:cat((0,tone(2200,.05,.01)),(.5,tone(1700,.05,.01))),.10),
'chapter':(lambda:verb(cat((0,boom()*.8),(.05,tone(196,2.,.8)*.5),(.05,tone(294,2.,.8)*.4),(.05,tone(392,2.,.8)*.35)),1.6,.45),.4)}
def S(k,t,pan=0,g=1):
    f,a=SF_[k];x=f()*a*g;i=max(0,int(t*SR));j=min(N,i+len(x))
    if j>i:sfx[i:j,0]+=x[:j-i]*(1-max(0,pan));sfx[i:j,1]+=x[:j-i]*(1+min(0,pan))
fxs={'count':'type','award':'reveal','years':'ding','gene':'ding','bars':'pop','p99':'don','groups':'pop','brain':'pop','aware':'don','alcohol':'ding','cycle':'ding','clean':'pop','wave':'whoosh','cold':'ding','rank':'pop','gdp':'ding','tip':'reveal','check':'ding','day':'tick'}
for e in TL['ev']:
    k=e['a'].split(' ')[0]
    if e['c']=='bg':S('whoosh',e['t']-.2,g=.45)
    if e['c']=='fx'and k:S(fxs[k],e['t']+.1)
    if e['c']=='sfx':S(k,e['t']-(.0 if k!='reveal'else 0))
    if e['c']=='chapter':S('chapter',e['t']+.05);S('type',e['t']+.75)
    if e['c']=='title':S('don',e['t']+1.35,g=1.1);S('whoosh',e['t']+.8)
for l in TL['lines']:
    if l['mood']=='shock':S('huh',l['t0']-.1,-.4)
    if l['mood']=='sad'and l['w']=='Z':S('sad',l['t1']+.02,-.4,.6)
ck=[l for l in TL['lines']if l['cap'].startswith(('休みの日','{昼間に眠','寝ても、'))]
for l in ck:S('pop',l['t0'],g=1.6)
v=np.load('build/voice.npy')[:N];v=np.pad(v,(0,N-len(v)))
sp=np.sqrt(np.maximum(0,np.convolve(np.pad(v[::24]**2,(0,0)),np.ones(700)/700,'same')));sp=np.interp(np.arange(N),np.arange(len(sp))*24,sp);duck=(1-.52*np.clip(sp/.06,0,1))[:,None]
m=v[:,None]*1.05+bgm*duck*.62+sfx;m=np.tanh(m*1.1);fo=int(1.5*SR);m[-fo:]*=np.linspace(1,0,fo)[:,None];m*=.92/abs(m).max()
with wave.open('build/mix.wav','wb') as o:o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes())
for k in M:print(k,round(len(M[k])/SR,1),end=' ')
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('\nvoice %.1f bgm(ducked) %.1f sfx %.1f dB'%(r(v),r(bgm*duck*.62),r(sfx)))

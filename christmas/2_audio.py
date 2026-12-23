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
# ---- các bài đã hết bản quyền (thế kỷ 16–19, và Leontovych †1921); hòa âm & phối khí tự viết. Nốt: (cao độ so với Đô, số phách)
def tune(t):
    N=dict(zip('CDEFGAB',(0,2,4,5,7,9,11)));o=[]
    for w in t.split():
        if w=='|':continue
        n,_,d=w.partition(':');p=N[n[0]]if n[0]!='R'else None
        if p is not None:p+=(1 if'#'in n else 0)+12*n.count("'")-12*n.count(',')
        o.append((p,float(d or 1)))
    return o
JB="E E E:2 | E E E:2 | E G C:1.5 D:.5 | E:4 | F F F:1.5 F:.5 | F E E E:.5 E:.5 | E D D E | D:2 G:2 | E E E:2 | E E E:2 | E G C:1.5 D:.5 | E:4 | F F F:1.5 F:.5 | F E E E:.5 E:.5 | G G F D | C:4"
JV="G, E D C | G,:3 G,:.5 G,:.5 | G, E D C | A,:4 | A, F E D | B,:4 | G G F D | E:4 | G, E D C | G,:4 | G, E D C | A,:3 A, | A, F E D | G G G G | A G F D | C:2 G:2"
SN="G:1.5 A:.5 G | E:3 | G:1.5 A:.5 G | E:3 | D':2 D' | B:3 | C':2 C' | G:3 | A:2 A | C':1.5 B:.5 A | G:1.5 A:.5 G | E:3 | A:2 A | C':1.5 B:.5 A | G:1.5 A:.5 G | E:3 | D':2 D' | F':1.5 D':.5 B | C':3 | E':3 | C':1.5 G:.5 E | G:1.5 F:.5 D | C:3 | C:3"
SC='C C C C G G C C F F C C F F C C G G C C C G C C'.split()
D1="G:1.5 F:.5 E D | C D E C | D:.5 E:.5 F:.5 D:.5 E:1.5 D:.5 | C B, C:2 | "
DH=D1+D1+"D:1.5 E:.5 F D | E:1.5 F:.5 G D | E:.5 F#:.5 G A:.5 B:.5 C' | B A G:2 | G:1.5 F:.5 E D | C D E C | A:.5 A:.5 A:.5 A:.5 G:1.5 F:.5 | E D C:2"
DC='C C G C C C G C G C D G C C F C'.split()
WW="C' C':.5 D':.5 C':.5 B:.5 | A A A | D' D':.5 E':.5 D':.5 C':.5 | B G G | E' E':.5 F':.5 E':.5 D':.5 | C' A G:.5 G:.5 | A D' B | C':2 G | C' C' C' | B:2 B | C' B A | G:2 D' | E' D' C' | G' G G:.5 G:.5 | A D' B | C':2 G"
WC='C F D G E a F C C G D G C C G C'.split()
FN1="C:1.5 D:.5 E:.5 F:.5 | G:2 A:.5 B:.5 | C' B A | G:2 A:.5 B:.5 | C' B A | G A B | C' G F | E:2 E:.5 D:.5 | "
FN=FN1+FN1+"C:1.5 D:.5 E:.5 F:.5 | G:2 C':.5 B:.5 | A:2 A | G:3 | C' B A | G A B | C' G F | E:2 E:.5 D:.5"
FC='C C F C F G C C C C F C F G C C C C F C F G C C'.split()
CB="C' B:.5 C':.5 A | "*32
CH_={'C':(48,'M'),'F':(53,'M'),'G':(55,'M'),'D':(50,'7'),'E':(52,'7'),'a':(57,'m'),'d':(50,'m')}
def sing(s,ch,t,base,v,off=0,ac=3,leg=.95):
    b=off
    for p,d in tune(t):
        if p is not None:s.n(ch,base+p,b,d*leg,v+(8 if abs((b-off)%ac)<.01 else 0))
        b+=d
    return b-off
def bells(s,ch,bars,bpb,off=0,v=40,div=1):
    for i in range(int(bars*bpb*div)):s.n(ch,83,off+i/div,.2,v+(12 if i%(2*div)==0 else 0))
def box():
    s=Song(84);s.inst(0,10,108,64,110);s.inst(1,8,70,40,110);s.inst(2,89,54,64,110)
    for r in range(2):
        o=r*72;sing(s,0,SN,72,62,o,3,1.6)
        for b,c in enumerate(SC):
            c=chord(*CH_[c]);[s.n(1,c[i]+12,o+b*3+i,1.5,42)for i in range(3)];[s.n(2,p+12,o+b*3,3,36)for p in c]
    return s
def title():
    s=Song(96);s.inst(0,48,112);s.inst(1,61,100);s.inst(2,47,110);s.inst(3,14,110,64,100);s.inst(4,52,86);s.inst(9,0,112);s.inst(5,9,90,80,90)
    sing(s,1,"C' B A G:.5 F:.5 | E:2 D",60,78,0,4);sing(s,3,"C' B A G:.5 F:.5 | E:2 D",72,80,0,4)   # mở đầu kiểu 'Joy to the World' (1839)
    for b,c in((0,'C'),(1,'G'),(2,'F'),(3,'C'),(4,'C'),(6,'G')):
        for p in chord(*CH_[c]):s.n(0,p+12,b,1 if b<4 else 2,74+b*3);s.n(4,p+12,b,1 if b<4 else 2,60+b*4)
    for p in(48,52,55,60,64,67,72):s.n(0,p,8,3.4,100);s.n(4,p+(12 if p<60 else 0),8,3.4,84);s.n(1,p,8,3,90)
    for i in range(16):s.n(2,43,6+i*.125,.12,50+i*4)
    s.n(2,36,8,3,110);s.n(3,84,8,3,96);s.n(3,79,8.5,3,90);s.n(3,72,9,3,96)
    for i in range(12):s.n(5,(72,76,79,84)[i%4]+12*(i//8),8+i*.125,.5,60)
    bells(s,9,2.5,4,0,54,2);return s
def jingle():
    s=Song(112);s.inst(0,45,108,50);s.inst(1,9,92,80,80);s.inst(2,71,84,46,60);s.inst(3,32,100);s.inst(4,70,78,64);s.inst(9,0,96,64,60)
    V='C C C F F G G C C C C F F C G C'.split();Q='C C C C F C D G C C C C F C G C'.split()
    for r in range(3):
        o=r*128;sing(s,2,JV,72,70,o,4,.6);sing(s,1,JB,72,72,o+64,4,.8);sing(s,2,JB,60,50,o+64,4,.5)
        for b,c in enumerate(V+Q):
            c=chord(*CH_[c]);t=o+b*4;s.n(3,c[0]-12,t,.8,84);s.n(3,c[2]-12 if c[0]<53 else c[0]-17,t+2,.8,76)
            for x in(1,3):
                for p in c[:3]:s.n(0,p+12,t+x,.3,62)
            if b%8==7:s.n(4,c[0],t+2,.4,70);s.n(4,c[2],t+3,.6,74)
    bells(s,9,96,4,0,40,2);return s
def deck():
    s=Song(132);s.inst(0,32,112,60);s.inst(1,11,100,84,80);s.inst(2,0,84,44,60);s.inst(3,59,84,70,80);s.inst(9,0,84,64,50)
    sw=lambda x:int(x)+(.64 if abs(x%1-.5)<.1 else x%1)
    for r in range(6):
        b=r*64
        for p,d in tune(DH):
            s.n(3 if r%3==2 else 1,(60 if r%3==2 else 72)+p,int(b)+(sw(b%1)),d*.75,68);b+=d
        for i,c in enumerate(DC):
            c=chord(*CH_[c]);t=r*64+i*4;w=[c[0]-12,c[1]-12,c[2]-12,c[1]-12+(1 if i%2 else -1)]
            for j,p in enumerate(w):s.n(0,p,t+j,.9,84 if j%2==0 else 76)
            for j in range(4):
                s.n(9,51,t+j,.1,46)
                if j%2:s.n(9,51,t+j+.66,.1,36);s.n(9,44,t+j,.1,46)
            for x in((.66,2.5)if i%2 else(1.66,)):
                for p in c:s.n(2,p+12,t+x,.5,52)
    return s
def wish():
    s=Song(126);s.inst(0,24,100,46,60);s.inst(1,32,96);s.inst(2,73,92,60,80);s.inst(3,12,88,80,70);s.inst(4,48,56,64,90);s.inst(9,0,88,64,50)
    for r in range(7):
        o=r*48;sing(s,2 if r%2==0 else 3,WW,60 if r%2 else 72 if r%4==0 else 60,66,o,3,.8)
        for b,c in enumerate(WC):
            c=chord(*CH_[c]);t=o+b*3;s.n(1,c[0]-12,t,1.2,82)
            for x in(1,2):
                for p in c:s.n(0,p+(12 if p<55 else 0),t+x,.5,56)
            for p in c:s.n(4,p+12,t,3,34)
    bells(s,9,112,3,0,34,1);return s
def bells4():
    s=Song(150);s.inst(0,45,104,44,60);s.inst(1,48,84,64,80);s.inst(2,43,104,50,50);s.inst(3,14,72,84,100);s.inst(4,8,84,80,90);s.inst(9,0,72)
    B=[45,43,41,40,38,40,41,43]
    for r in range(3):
        o=r*96;sing(s,0,CB,60,58,o,3,.6);
        if r:sing(s,4,CB,72,48,o,3,.6)
        for b in range(32):
            t=o+b*3
            if b>=4 or r:s.n(2,B[b//2%8],t,2.6,70);s.n(1,B[b//2%8]+12,t,2.9,46);s.n(1,57,t,2.9,42);s.n(1,60,t,2.9,42)
            if b%8==0:s.n(3,69,t,4,58)
    return s
def night():
    s=Song(60);s.inst(0,48,84,50,100);s.inst(1,43,96,64,80);s.inst(2,52,60,64,110);s.inst(3,14,74,80,110);P=[(45,'m'),(41,'M'),(38,'m'),(40,'s')]
    for b in range(16):
        c=chord(*P[b%4]);t=b*4
        for p in c:s.n(0,p+12,t,4.1,46);s.n(2,p+24,t,4.1,34)
        s.n(1,c[0]-(12 if c[0]>43 else 0),t,4,62)
        if b%4==0:s.n(3,57,t,4,46)
    return s
def silent():
    s=Song(78);s.inst(0,52,104,60,110);s.inst(1,48,84,64,100);s.inst(2,46,92,80,100);s.inst(3,42,88,46,90);s.inst(4,60,84,50,100);s.inst(5,14,66,84,110)
    def acc(o,C,full):
        for b,c in enumerate(C):
            c=chord(*CH_[c]);t=o+b*3
            for i,p in enumerate((c[0],c[1],c[2],c[0]+12,c[2],c[1])):s.n(2,p+12,t+i*.5,1.4,46)
            if full:
                for p in c:s.n(1,p+12,t,3.1,40+full*8)
                s.n(3,c[0]-(12 if c[0]>50 else 0),t,3,56)
    sing(s,0,SN,60,66,0,3,1.02);acc(0,SC,0)                       # hợp xướng nam: Silent Night
    sing(s,4,FN,60,62,72,3,.98);sing(s,0,FN,60,52,72,3,1.02);acc(72,FC,1)  # đáp lại: The First Nowell
    sing(s,0,SN,60,72,144,3,1.02);sing(s,0,SN,72,54,144,3,1.02);acc(144,SC,2)
    sing(s,4,FN,60,60,216,3,.98);acc(216,FC,2);return s
def dream():
    s=Song(72);s.inst(0,46,104,76,100);s.inst(1,89,76,64,100);s.inst(2,8,84,40,100);s.inst(3,52,56,64,100)
    for r in range(2):
        o=r*72;sing(s,2,FN,72,46,o,3,1.3)
        for b,c in enumerate(FC):
            c=chord(*CH_[c]);t=o+b*3
            for i,p in enumerate((c[0],c[1],c[2],c[0]+12,c[2],c[1])):s.n(0,p+12,t+i*.5,1.4,50)
            for p in c:s.n(1,p+12,t,3.1,42);s.n(3,p+12,t,3.1,32)
    return s
def noel():
    s=Song(80);s.inst(0,0,108,60,90);s.inst(1,48,88,64,100);s.inst(2,42,84,50,90);s.inst(3,52,72,64,110);s.inst(4,73,80,76,100);s.inst(5,14,70,84,110);s.inst(6,60,78,44,100)
    for r in range(3):
        o=r*72;sing(s,0,FN,72,62+r*3,o,3,1.05)
        if r:sing(s,1,FN,72 if r==2 else 60,56+r*6,o,3,1.02)
        if r==1:sing(s,4,FN,72,48,o,3,1)
        if r==2:sing(s,6,FN,60,60,o,3,1);sing(s,3,FN,72,60,o,3,1.02)
        for b,c in enumerate(FC):
            c=chord(*CH_[c]);t=o+b*3
            for i,p in enumerate((c[0]-12,c[2]-12,c[0],c[1],c[2],c[1])):s.n(0,p+12 if p<40 else p,t+i*.5,1.2,46)
            for p in c:s.n(1,p+(0 if r else 12),t,3.1,32+r*9)
            if r:s.n(2,c[0]-(12 if c[0]>50 else 0),t,3,58);s.n(3,c[1]+12,t,3.1,36+r*8)
            if b%8==0:s.n(5,72,t,4,46)
    return s
G=dict(box=box,title=title,jingle=jingle,deck=deck,wish=wish,bells=bells4,night=night,silent=silent,dream=dream,noel=noel)
GAIN=dict(box=.85,title=1.5,jingle=.75,deck=.8,wish=.78,bells=.8,night=.9,silent=1.15,dream=.9,noel=1.05)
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
'type':(lambda:cat(*[(i*.055,rng.standard_normal(500)*np.exp(-np.arange(500)/70))for i in range(22)]),.05),'pen':(lambda:cat(*[(i*.19+rng.random()*.05,lp(rng.standard_normal(4200),3)*np.sin(np.linspace(0,3.14,4200))**2)for i in range(16)]),.045),
'ring':(lambda:cat(*[(o+i*.05,tone(f,.07,.05))for o in(0,2.2)for i in range(22)for f in(1050+260*(i%2),)]),.05),'tick':(lambda:cat((0,tone(2200,.05,.01)),(.5,tone(1700,.05,.01))),.10),
'chapter':(lambda:verb(cat((0,boom()*.8),(.05,tone(196,2.,.8)*.5),(.05,tone(294,2.,.8)*.4),(.05,tone(392,2.,.8)*.35)),1.6,.45),.4)}
def S(k,t,pan=0,g=1):
    f,a=SF_[k];x=f()*a*g;i=max(0,int(t*SR));j=min(N,i+len(x))
    if j>i:sfx[i:j,0]+=x[:j-i]*(1-max(0,pan));sfx[i:j,1]+=x[:j-i]*(1+min(0,pan))
fxs={'pct':'type','route':'pop','red':'pop','quiz':'reveal','antler':'pop','nose':'ding','year':'ding','kfc':'type','norad':'ding','speed':'whoosh','truce':'ding','letter':'pen'}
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
for e in TL['ev']:   # chuông điện thoại, radar
    if e['c']=='bg'and e['a']=='c03':S('ring',e['t']+.1,g=.8)
    if e['c']=='bg'and e['a']=='e1':
        x=[l for l in TL['lines']if'1本の電話'in l['cap']][-1];S('ring',x['t0']+1.2)
v=np.load('build/voice.npy')[:N];v=np.pad(v,(0,N-len(v)))
sp=np.sqrt(np.maximum(0,np.convolve(np.pad(v[::24]**2,(0,0)),np.ones(700)/700,'same')));sp=np.interp(np.arange(N),np.arange(len(sp))*24,sp);duck=(1-.52*np.clip(sp/.06,0,1))[:,None]
m=v[:,None]*1.05+bgm*duck*.62+sfx;m=np.tanh(m*1.1);fo=int(1.5*SR);m[-fo:]*=np.linspace(1,0,fo)[:,None];m*=.92/abs(m).max()
with wave.open('build/mix.wav','wb') as o:o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes())
for k in M:print(k,round(len(M[k])/SR,1),end=' ')
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('\nvoice %.1f bgm(ducked) %.1f sfx %.1f dB'%(r(v),r(bgm*duck*.62),r(sfx)))

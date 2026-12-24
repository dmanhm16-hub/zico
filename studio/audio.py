"""[chạy trong thư mục tập] Soạn nhạc bằng code -> FluidSynth (nhạc cụ thật, FluidR3 GM) + hiệu ứng, trộn với giọng -> build/mix.wav"""
import json,os,random,subprocess,wave,numpy as np,mido
from concurrent.futures import ThreadPoolExecutor
EPN=os.path.basename(os.getcwd());NO=int(EPN.split('-')[0]);SHIFT={1:0,2:0,3:-3,4:2,5:0}.get(NO,[0,-2,2,-1,1][NO%5]);SEED=0 if NO<6 else NO*100;SR=48000;SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';os.makedirs('build/mid',exist_ok=True)    # mỗi tập một giai điệu riêng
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
            p=p if c==9 else min(108,p+SHIFT);k=int(b*480);t.append(mido.Message('note_on'if on else'note_off',channel=c,note=p,velocity=v,time=k-last));last=k
        m.save(f'build/mid/{name}.mid')
        subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-F',f'build/mid/{name}.wav',SF,f'build/mid/{name}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
MAJ=[0,2,4,5,7,9,11]
def chord(root,q):return[root+i for i in{'M':(0,4,7),'m':(0,3,7),'M7':(0,4,7,11),'m7':(0,3,7,10),'7':(0,4,7,10),'9':(0,4,10,14),'m9':(0,3,10,14),'d':(0,3,6,9),'s':(0,5,7)}[q]]
def motif(s,ch,prog,bars,oct,v,dens,seed,bpb=4,dur=.9):
    """giai điệu: lặp mô-típ 2 ô nhịp, bám nốt hợp âm ở phách mạnh"""
    r=random.Random(seed+SEED);rh=[[x*.5 for x in range(bpb*2)if r.random()<(dens if x%2 else dens+.35)]for _ in range(2)];last=oct+4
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
def mystery():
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
def wonder():
    s=Song(72);s.inst(0,46,104,76,100);s.inst(1,89,76,64,100);s.inst(2,8,76,40,100);s.inst(3,52,60,64,100);s.inst(4,73,70,54,100);P=[(53,'M7'),(55,'M'),(52,'m7'),(57,'m7'),(53,'M7'),(55,'M'),(48,'M7'),(48,'M7')]
    for b in range(28):
        c=chord(*P[b%8]);t=b*4;a=(c+[c[0]+12,c[1]+12,c[2]+12])
        for i in range(8):s.n(0,a[(i if i<5 else 8-i)%len(a)]+12,t+i*.5,1.4,58)
        for p in c:s.n(1,p+12,t,4,50);s.n(3,p+12,t,4,36)
        s.n(1,c[0]-12,t,4,56)
    motif(s,2,P,28,84,50,.12,3);motif(s,4,P,28,72,54,.03,21);return s
def tender():
    s=Song(68);s.inst(0,0,104,60,80);s.inst(1,48,80,64,90);s.inst(2,42,76,50,90);s.inst(3,8,56,84,100);P=[(53,'M'),(55,'M'),(52,'m'),(57,'m'),(50,'m7'),(55,'7'),(48,'M'),(48,'M')]
    for b in range(24):
        c=chord(*P[b%8]);t=b*4;a=[c[0]-12,c[2]-12,c[0],c[1],c[2],c[1],c[0],c[2]-12]
        for i,p in enumerate(a):s.n(0,p+12 if p<48 else p,t+i*.5,1.4,50)
        if b>=2:
            for p in c:s.n(1,p+12,t,4,min(66,38+b*3))
            s.n(2,c[0],t,4,54)
    motif(s,0,P,24,72,66,.1,6);motif(s,3,P,24,84,40,.03,2);return s
CH_={'C':(48,'M'),'F':(53,'M'),'G':(55,'7'),'a':(57,'m'),'d':(50,'m'),'E':(52,'M'),'e':(52,'m'),'B':(47,'7')}
CK1="G, | C B,:.5 C:.5 | D C:.5 D:.5 | E F:.5 E:.5 | A, D:.5 D:.5 | C C:.5 C:.5 | B, A,:.5 B,:.5 | C:3 | "        # 'My Grandfather's Clock' (H. C. Work, 1876)
CK2="C:.5 E:.5 | G E:.5 D:.5 | C B,:.5 C:.5 | D:.5 C:.5 B,:.5 A,:.5 | G, C:.5 E:.5 | G E:.5 D:.5 | C B,:.5 C:.5 | D:3 | "
CKC1='C G C F C G C C'.split();CKC2='C C G G C C G G'.split()
BR="E:.5 E:.5 | G:2 E:.5 E:.5 | G:2 E:.5 G:.5 | C' B A | A G D:.5 E:.5 | F D D:.5 E:.5 | F:2 D:.5 F:.5 | B:.5 A:.5 G B | C':2 C:.5 C:.5 | C':2 A:.5 F:.5 | G:2 E:.5 C:.5 | F G A | G:2 C:.5 C:.5 | C':2 A:.5 F:.5 | G:2 E:.5 C:.5 | F E D | C:2"  # Brahms, op. 49-4 (1868)
BRC='C C C G G G G C F C G C F C G C'.split()
MM="G E D C D E | G E D C D:.5 E:.5 D:.5 E:.5 | G E G A E A | G E D C:3 | "   # Grieg, Peer Gynt 'Morgenstemning' (1875)
def sing(s,ch,t,base,v,off=0,ac=3,leg=.95):
    b=off
    for p,d in tune(t):
        if p is not None:s.n(ch,base+p,b,d*leg,v+(8 if abs((b-off)%ac)<.01 else 0))
        b+=d
    return b-off
def scale(s,ch,sc,bars,oct,v,dens,seed,bpb=4,dur=.9,step=.5):
    """giai điệu ngũ cung: đi bước ngắn trong thang âm sc, câu 4 ô nhịp, ô cuối nghỉ"""
    r=random.Random(seed+SEED);N=[oct+12*o+x for o in(0,1)for x in sc];n=int(bpb/step);rh=[[i for i in range(n)if r.random()<dens+(.4 if i%2==0 else 0)]for _ in range(3)];i=len(sc)
    ph=[]
    for b in range(bars):
        R=rh[[0,1,0,2][b%4]]
        if b%4==3:R=R[:max(1,len(R)//2)]
        if b%8<4 or not ph[b%8-4:b%8-3]:
            L=[]
            for x in R:i=max(0,min(len(N)-1,i+r.choice([-2,-1,-1,1,1,2])));L.append((x,N[i]))
            if b%8<4:ph=(ph if b%8 else[])+[L]
        else:L=ph[b%8-4]
        for j,(x,p)in enumerate(L):nx=L[j+1][0]if j+1<len(L)else n;s.n(ch,p,b*bpb+x*step,(nx-x)*step*dur,v)
IN_=[2,3,7,9,10];YO=[0,2,4,7,9]
def wa_open():
    s=Song(66);s.inst(0,107,112,50,100);s.inst(1,77,84,76,110);s.inst(2,48,64,64,110);s.inst(3,116,70,64,100)
    for b in range(20):
        t=b*4;run=[50,57,62,63,67,69,74,70] if b%2==0 else[55,62,67,70,74,75,79,74]
        for i,p in enumerate(run):s.n(0,p,t+i*(.25 if b%4==0 else .5),1.6,62 if i else 76)
        for p in((50,57,62)if b%4<2 else(55,58,62)):s.n(2,p,t,4,40)
        if b%4==0:s.n(3,45,t,2,60)
    scale(s,1,IN_,20,60,66,.05,12,dur=1.1);return s
def wa_play():
    s=Song(118);s.inst(0,107,108,50,60);s.inst(1,106,96,80,50);s.inst(2,72,64,64,80);s.inst(3,32,92);s.inst(9,0,84,64,50);s.inst(4,116,80,64,60);P=[(48,'M'),(57,'m'),(53,'M'),(55,'M')]
    for b in range(48):
        c=chord(*P[b%4]);t=b*4;s.n(3,c[0]-12,t,.8,82);s.n(3,c[2]-12 if c[2]>55 else c[2],t+2,.8,74)
        for o in(.5,1,1.5,2.5,3,3.5):
            s.n(1,c[int(o*2)%3]+12,t+o,.3,54)
        s.n(9,76,t+1,.1,46);s.n(9,77,t+3,.1,46);s.n(9,75,t+2.5,.1,30)
        if b%2==0:s.n(4,48,t,.5,60)
        if b%8==7:
            for i in range(4):s.n(4,50,t+2+i*.5,.3,50+i*8)
    scale(s,0,YO,48,72,74,.28,5,dur=.8);scale(s,2,YO,48,72,42,.02,8,dur=.6);return s
def koto():
    s=Song(84);s.inst(0,107,112,54,90);s.inst(1,73,76,76,100);s.inst(2,48,60,64,110);s.inst(3,46,80,40,100);P=[(48,'M'),(53,'M'),(50,'m7'),(55,'s')]
    for b in range(32):
        c=chord(*P[b%4]);t=b*4
        for i,k in enumerate((0,1,2,1)):s.n(3,c[k]+12,t+i,1.5,46)
        for p in c[:3]:s.n(2,p+12,t,4,36)
        s.n(2,c[0],t,4,42)
    scale(s,0,YO,32,72,70,.12,21,dur=1.4);scale(s,1,YO,32,72,44,-.12,33,dur=1.1);return s
def train():
    s=Song(132);s.inst(0,24,96,46,50);s.inst(1,32,100);s.inst(2,71,92,60,70);s.inst(3,21,72,84,60);s.inst(9,0,80,64,40);P=[(48,'M'),(48,'M'),(53,'M'),(48,'M'),(55,'7'),(53,'M'),(48,'M'),(55,'7')]
    for b in range(52):
        c=chord(*P[b%8]);t=b*4;s.n(1,c[0]-12,t,.9,84);s.n(1,c[2]-12 if c[0]>50 else c[2],t+2,.9,78)
        for i in range(8):s.n(9,38,t+i*.5,.1,40 if i%4==2 else 24);s.n(9,38,t+i*.5+.25,.1,16)
        for o in(1,3):
            for p in c[:3]:s.n(0,p+12,t+o,.35,60)
        for p in c[:3]:s.n(3,p+12,t,3.8,34)
        if b%8==7:s.n(2,84,t+2,.3,40)
    motif(s,2,P,52,72,68,.32,19,dur=.7);return s
def clock():
    s=Song(104);s.inst(0,45,106,50,60);s.inst(1,71,90,62,70);s.inst(2,10,84,80,90);s.inst(3,32,92);s.inst(9,0,80,64,50);o=0;K=0
    for r in range(8):
        for part,cc,ch,v in((CK1,CKC1,1,68),(CK1,CKC1,2,70),(CK2,CKC2,1,66),(CK1,CKC1,2,70)):
            ln=16;sing(s,ch,part,60 if ch==1 else 72,v,o-1 if o else 0,4,.85) if o else sing(s,ch,part.split('| ',1)[1],60,v,0,4,.85)
            if part is CK2:pass
            for i,c in enumerate(cc):
                c=chord(*CH_[c]);t=o+i*2;s.n(3,c[0]-12,t,.8,80)
                for p in c[:3]:s.n(0,p+12,t+1,.3,58)
            for i in range(ln):s.n(9,76 if i%2==0 else 77,o+i,.1,44)
            o+=ln
    return s
def bossa():
    s=Song(124);s.inst(0,24,104,46,60);s.inst(1,32,96);s.inst(2,73,88,66,80);s.inst(3,11,72,86,80);s.inst(9,0,72,64,50);P=[(48,'M7'),(57,'m7'),(50,'m7'),(43,'9'),(52,'m7'),(57,'m7'),(50,'m7'),(43,'9')]
    for b in range(52):
        c=chord(*P[b%8]);t=b*4
        for o,p in((0,c[0]-12),(1.5,c[2]-12 if c[2]>52 else c[2]),(2,c[2]-12 if c[2]>52 else c[2]),(3.5,c[0]-12)):s.n(1,p,t+o,.6,78)
        for o in((0,1,2.5,3.5)if b%2==0 else(.5,1.5,3)):
            for j,p in enumerate(c[1:]):s.n(0,p+(12 if p<58 else 0),t+o+j*.015,.4,58)
        for i in range(8):s.n(9,70,t+i*.5,.1,40 if i%2 else 28)
        for o in((0,1.5,3)if b%2==0 else(1,2)):s.n(9,37,t+o,.1,38)
    motif(s,2,P,52,72,62,.2,41,dur=.9);motif(s,3,P,52,72,42,.05,9);return s
def lullaby():
    s=Song(82);s.inst(0,10,106,60,100);s.inst(1,46,92,80,100);s.inst(2,89,64,64,110);s.inst(3,73,78,50,100)
    for r in range(4):
        o=1+r*48;sing(s,0 if r%2==0 else 3,BR,72,60,o-1,3,1.3)
        if r%2:sing(s,0,BR,84,34,o-1,3,1.2)
        for b,c in enumerate(BRC):
            c=chord(*CH_[c]);t=o+b*3
            for i,p in enumerate((c[0],c[1],c[2],c[0]+12,c[2],c[1])):s.n(1,p+12 if p<60 else p,t+i*.5,1.4,46)
            for p in c[:3]:s.n(2,p+12,t,3.1,38)
    return s
def march():
    s=Song(116);s.inst(0,24,96,46,50);s.inst(1,58,88);s.inst(2,78,84,60,80);s.inst(3,9,78,84,80);s.inst(4,61,64,50,70);s.inst(9,0,84,64,50);P=[(48,'M'),(53,'M'),(48,'M'),(55,'7'),(57,'m'),(53,'M'),(55,'7'),(48,'M')]
    for b in range(48):
        c=chord(*P[b%8]);t=b*4;s.n(1,c[0]-12,t,.6,82);s.n(1,c[2]-12 if c[0]>50 else c[2]-12,t+2,.6,76)
        for o in(1,3):
            for p in c[:3]:s.n(0,p+12,t+o,.3,64)
        for o,v in((0,40),(1,54),(1.5,30),(2,40),(3,54),(3.25,28),(3.5,34)):s.n(9,38,t+o,.1,v-8)
        s.n(9,36,t,.1,66);s.n(9,36,t+2,.1,58)
        if b%8 in(6,7):
            for p in c[:3]:s.n(4,p,t,1.5,54)
    motif(s,2,P,48,72,66,.3,27,dur=.7);motif(s,3,P,48,84,44,.1,6);return s
def morning():
    s=Song(176);s.inst(0,73,104,56,100);s.inst(1,68,96,72,100);s.inst(2,48,76,64,110);s.inst(3,60,64,46,110);o=0
    for r in range(3):
        for ch,k in((0,0),(1,0),(0,4),(1,-5)):
            sing(s,ch,MM,(72 if ch==0 else 60)+k,68,o,6,1.02)
            for b,c in enumerate(('C','C','a','C')):
                for p in chord(*CH_[c])[:3]:s.n(2,p+12+k,o+b*6,6.2,42);s.n(3,p+k,o+b*6,6.2,28)
                s.n(2,chord(*CH_[c])[0]-12+k if k>-5 else chord(*CH_[c])[0]+k,o+b*6,6,46)
            o+=24
    return s
def neko():
    s=Song(112);s.inst(0,0,108,56,50);s.inst(1,45,100,76,60);s.inst(2,32,88);s.inst(3,11,84,86,80);s.inst(9,0,72,64,50);X=(54,58);Y=(53,59)   # 'Der Flohwalzer / ねこふんじゃった' (dân gian, khuyết danh)
    def u(o,seq,ch,top,up=0):
        s.n(ch,75+up,o,.22,72);s.n(ch,73+up,o+.25,.22,70);b=o+.5
        for w in seq:
            if isinstance(w,int):s.n(2,w-12,b,.45,78);s.n(ch,w,b,.4,66)
            else:
                for p in w:s.n(ch,p+top,b,.3,60)
            b+=.5
        return b
    o=0
    for r in range(6):
        ch=[0,1,0][r%3];up=12 if r%3==2 else 0
        for rep in range(2):
            t=o;t=u(t,(42,X,X),ch,12,up);t=u(t,(42,X,X),ch,12,up);t=u(t,(42,X,39,X,37,Y,Y),ch,12,up);t=u(t,(37,Y,Y),ch,12,up);t=u(t,(37,Y,Y),ch,12,up);t=u(t,(37,Y,39,Y,42,X,X),ch,12,up);o+=16
        for i in range(32):s.n(9,42,o-32+i+.5,.1,30);s.n(9,37 if i%2 else 36,o-32+i,.1,40)
        P=[(54,'M'),(51,'m7'),(56,'m7'),(49,'7')]          # đoạn chen tự viết
        for b in range(8):
            c=chord(*P[b%4]);t=o+b*4
            for j,p in enumerate((c[0]-12,c[1]-12,c[2]-12,c[0]-12+(1 if b%2 else -1))):s.n(2,p,t+j,.8,76)
            for x in(1.5,3):
                for p in c:s.n(0,p+12 if p<60 else p,t+x,.4,48)
            for j in range(4):s.n(9,42,t+j+.5,.1,30);s.n(9,37 if j%2 else 36,t+j,.1,38)
        r1=random.Random(60+r)
        for b in range(8):
            c=[p+12 for p in chord(*P[b%4])]
            for x in(0,1,1.5,2.5,3):
                if b%4!=3 and r1.random()<.75:s.n(3,r1.choice(c)+12*(c[0]<62),o+b*4+x,.5,58)
        o+=32
    return s
# ---- giai điệu hết bản quyền dùng làm nhạc chủ đề: (bpm, số phách/ô, giai điệu, hợp âm mỗi ô, nhạc cụ)
THEMES={
 'daiku':(112,4,"E E F G | G F E D | C C D E | E:1.5 D:.5 D:2 | E E F G | G F E D | C C D E | D:1.5 C:.5 C:2 | D D E C | D E:.5 F:.5 E C | D E:.5 F:.5 E D | C D G,:2 | E E F G | G F E D | C C D E | D:1.5 C:.5 C:2",'C G a G C G a C G C G G C G a C',(48,71,46)),   # Beethoven, op. 125 (1824)
 'hotaru':(84,4,"R:3 G, | C:1.5 C:.5 C E | D:1.5 C:.5 D E | C:1.5 C:.5 E G | A:3 A | G:1.5 E:.5 E C | D:1.5 C:.5 D E | C:1.5 A,:.5 A, G, | C:3 A | G:1.5 E:.5 E C | D:1.5 C:.5 D A | G:1.5 E:.5 E G | A:3 C' | G:1.5 E:.5 E C | D:1.5 C:.5 D E | C:1.5 A,:.5 A, G, | C:4",'C C G C F C G F C C G C F C G F C',(73,68,46)),  # dân ca Scotland
 'sakura':(76,4,"A A B:2 | A A B:2 | A B C' B | A B:.5 A:.5 F:2 | E C E F | E E:.5 C:.5 B,:2 | A B C' B | A B:.5 A:.5 F:2 | E C E F | E E:.5 C:.5 B,:2 | A A B:2 | A A B:2 | E F B:.5 A:.5 F | E:4",'a a a d a e a d a e a a d e',(107,77,46)),   # dân ca Nhật, thời Edo
 'spring':(108,4,"R:3 C | E E E D:.5 C:.5 | G:3 G:.5 F:.5 | E E E D:.5 C:.5 | G:3 G:.5 F:.5 | E F:.5 G:.5 F E | D:3 C | E E E D:.5 C:.5 | G:3 G:.5 F:.5 | E E E D:.5 C:.5 | G:3 G:.5 F:.5 | E F:.5 G:.5 F E | D:4",'C C C C C C G C C C C C G',(40,73,6)),   # Vivaldi, op. 8-1 (1725)
 'furusato':(80,3,"C C C | D:1.5 E:.5 D | E E F | G:3 | F G A | E:1.5 F:.5 E | D D B, | C:3",'C G C G F C G C',(73,71,46)),   # 岡野貞一 (1914, †1941)
 'kojo':(66,4,"E E A B | C' B A:2 | F F E D | E:4 | E E A B | C' B A:2 | F D E E | A,:4",'a a d a a a d a',(77,42,107)),   # 滝廉太郎 (1901)
 'cave':(126,4,"A,:.5 B,:.5 C:.5 D:.5 E:.5 C:.5 E | D#:.5 B,:.5 D# D:.5 A#,:.5 D | A,:.5 B,:.5 C:.5 D:.5 E:.5 C:.5 E:.5 A:.5 | G:.5 E:.5 C:.5 E:.5 G:2",'a e a C',(45,70,11)),   # Grieg, op. 23 (1875)
 'galop':(144,4,"C:2 D:.5 F:.5 E:.5 D:.5 | G G G:.5 A:.5 E:.5 F:.5 | D D D:.5 F:.5 E:.5 D:.5 | C:.5 C':.5 B:.5 A:.5 G:.5 F:.5 E:.5 D:.5 | C:2 D:.5 F:.5 E:.5 D:.5 | G G G:.5 A:.5 E:.5 F:.5 | D D D:.5 F:.5 E:.5 D:.5 | C:.5 G:.5 D:.5 E:.5 C:2",'C C G C C C G C',(56,72,24)),   # Offenbach (1858)
}
def themed(k):
    def f():
        bpm,bpb,T,ch,(i1,i2,arp)=THEMES[k];s=Song(bpm);s.inst(0,i1,100,56,90);s.inst(1,i2,88,74,90);s.inst(2,48,70,64,100);s.inst(3,arp,88,84,90);s.inst(4,42,76,50,90);o=0;ch=ch.split()
        for r in range(4):
            sing(s,0 if r%2==0 else 1,T,72 if r%2==0 else 60,66,o,bpb,1.02)
            if r==3:sing(s,0,T,72,48,o,bpb,1.02)
            for b,c in enumerate(ch):
                c=chord(*CH_[c]);t=o+b*bpb
                for p in c[:3]:s.n(2,p+12,t,bpb,34+r*5)
                s.n(4,c[0]-(12 if c[0]>50 else 0),t,bpb*.95,50)
                a=[c[0],c[1],c[2],c[0]+12,c[2],c[1]]
                for i in range(bpb*2):s.n(3,a[i%6]+12,t+i*.5,1.2,38 if r else 46)
            o+=len(ch)*bpb
        return s
    return f
G=dict(mystery=mystery,title=title,tension=tension,wonder=wonder,tender=tender,wa_open=wa_open,wa_play=wa_play,koto=koto,train=train,clock=clock,bossa=bossa,lullaby=lullaby,march=march,morning=morning,neko=neko)
GAIN=dict(mystery=.85,title=1.5,tension=.85,wonder=.95,tender=1.05,wa_open=1.,wa_play=.8,koto=.9,train=.72,clock=.78,bossa=.78,lullaby=.9,march=.74,morning=1.,neko=.76)
for k in THEMES:G[k]=themed(k);GAIN[k]=.9
def load(k):
    random.seed(k);G[k]().save(k);w=wave.open(f'build/mid/{k}.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
    return a/np.sqrt((a**2).mean())*.07
used=dict.fromkeys(e['a']for e in TL['ev']if e['c']=='music'and e['a'])
with ThreadPoolExecutor(4)as ex:M=dict(zip(used,ex.map(load,used)))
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
fxs={'num':'type','bars':'pop','cards':'pop','rank':'ding','quiz':'reveal','tag':'ding','say':'reveal','timer':None,'pie':'pop','dots':'pop','night':'ding','wave':'ding','curve':'pop','cal':'pop','sound':'pop','room':'pop','stamps':'pop','illusion':'pop'}
for e in TL['ev']:
    k=e['a'].split(' ')[0]
    if e['c']=='bg':S('whoosh',e['t']-.2,g=.45)
    if e['c']=='fx'and k=='timer':S('ding',next(l for l in TL['lines']if l['t0']>=e['t']-.1)['t1'])
    if e['c']=='fx'and k and fxs[k]:S(fxs[k],e['t']+.1)
    if e['c']=='sfx':S(k,e['t']-(.0 if k!='reveal'else 0))
    if e['c']=='chapter':S('chapter',e['t']+.05);S('type',e['t']+.75)
    if e['c']=='title':S('don',e['t']+1.35,g=1.1);S('whoosh',e['t']+.8)
for l in TL['lines']:
    if l['mood']=='shock':S('huh',l['t0']-.1,-.4)
    if l['mood']=='sad'and l['w']=='Z':S('sad',l['t1']+.02,-.4,.6)
v=np.load('build/voice.npy')[:N];v=np.pad(v,(0,N-len(v)))
sp=np.sqrt(np.maximum(0,np.convolve(np.pad(v[::24]**2,(0,0)),np.ones(700)/700,'same')));sp=np.interp(np.arange(N),np.arange(len(sp))*24,sp);duck=(1-.52*np.clip(sp/.06,0,1))[:,None]
m=v[:,None]*1.05+bgm*duck*.62+sfx;m=np.tanh(m*1.1);fo=int(1.5*SR);m[-fo:]*=np.linspace(1,0,fo)[:,None];m*=.92/abs(m).max()
with wave.open('build/mix.wav','wb') as o:o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes())
for k in M:print(k,round(len(M[k])/SR,1),end=' ')
r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('\nvoice %.1f bgm(ducked) %.1f sfx %.1f dB'%(r(v),r(bgm*duck*.62),r(sfx)))

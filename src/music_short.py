"""Scores for the five shorts. python3 src/music_short.py <name> <out.wav>. Times are scene units (0-36 at 100 BPM), scaled to each tempo."""
import sys, synth
name,out=sys.argv[1:3]
from scores import SCORES
if name in SCORES: C=SCORES[name]
else: import json,subprocess,os; C=json.loads(subprocess.check_output(['node',os.path.join(os.path.dirname(os.path.abspath(__file__)),'films/load.js'),name]))
K=100/C['bpm']; B=.6*K; DUR=36*K; synth.setup(DUR,sum(map(ord,name)))
from synth import *
from synth import rng
NA=C.get('bars',5); TA=2.4*NA; TD=TA+4.8; ND=10-NA
k=C['key']; S=lambda t:t*K; root=[r+k for r in C['prog']]; tri=lambda r:[r+24,r+27 if (r-k)%12 in(2,9,7) else r+28,r+31]
ch=[tri(r) for r in root]; style=C['drum']; kicks=[]
def kk(t,g=.95,h=1): kicks.append(t); put('drum',t,kick(h),g)
def lead(t,m,g=1):
    L=C['lead']
    if L=='marimba': x=T(.4); return put('lead',t,(np.sin(2*np.pi*hz(m)*x)*np.exp(-x*11)+.35*np.sin(2*np.pi*hz(m)*3.93*x)*np.exp(-x*30)),.42*g,-.15,.25)
    if L=='guitar':
        n=int(SR/hz(m)); L2=int(SR*.7); y=np.zeros(L2); y[:n]=filt(noise(n/SR+.001)[:n],5000); 
        for a in range(n,L2,n): e=min(a+n,L2); q=y[a-n:a]; y[a:e]=(.5*(q+np.roll(q,1))*.985)[:e-a]
        return put('lead',t,y*env(len(y)/SR,.001,.1)[:len(y)],.55*g,.15,.3)
    if L=='flute': x=T(.55); return put('lead',t,(np.sin(2*np.pi*hz(m)*x+.35*np.sin(2*np.pi*5.4*x)*np.minimum(1,x*4))+.18*np.sin(4*np.pi*hz(m)*x)+.05*noise(.55))*env(.55,.04,.2),.24*g,.1,.6)
    if L=='square': x=T(.2); return put('lead',t,filt(np.sign(np.sin(2*np.pi*hz(m)*x))+.5*np.sign(np.sin(2*np.pi*hz(m+12)*x)),4800)*env(.2,.002,.04,6),.15*g,.2,.25)
    if L=='saw': return wide('lead',t,lambda:supersaw([m,m-12],.3,3800),.26*g,.25)
    if L=='piano': x=T(1.1); return put('lead',t,sum(np.sin(2*np.pi*hz(m)*h*(1+.0004*h*h)*x)*np.exp(-x*(2.4+1.3*h))/h**1.2 for h in range(1,8)),.32*g,-.1,.35)
    if L=='bell': put('lead',t,bell(m,1.1),.22*g,-.2,.5); put('lead',t,pluck(m,.3,4200),.16*g,.25,.2)
    elif L=='pluck': put('lead',t,pluck(m,.28,5200),.26*g,.25,.35); put('lead',t,pluck(m+12,.22,6500),.13*g,-.35,.4)
    elif L=='cow': put('lead',t,cow(m),.20*g,-.1,.2)
    else: wide('lead',t,lambda:choir([m],.55),.5*g,.5); put('lead',t,bell(m+12,.8),.10*g,.3,.5)
def drums(t,b,lv): # one beat
    q=b%4
    if style=='trap':
        (q in(0,) or (q==2 and lv>1)) and kk(t); q==1 and lv>1 and kk(t+B*.75,.7); q==2 and put('drum',t,snare(),.75*min(1,lv/2+.4),wet=.2)
        for i in range(4 if q<3 else 6): put('drum',t+i*B/(4 if q<3 else 6),hat(.03),.13+.05*(i==0),pan=.25)
    elif style=='four':
        kk(t,.85); q%2==1 and put('drum',t,snare(),.6*min(1,lv/2+.3),wet=.12); put('drum',t+B/2,hat(.10),.2); [put('drum',t+i*B/4,hat(.02),.08,pan=-.3) for i in(1,3)]
    elif style=='half':
        q==0 and kk(t,1.05,1.2); q==2 and put('drum',t,snare(),.95*min(1,lv/2+.4),wet=.35); q==3 and lv>1 and kk(t+B/2,.75); [put('drum',t+i*B/2,hat(.05),.12) for i in(0,1)]
    elif style=='industrial':
        kk(t,.95,1.3); put('drum',t+B/2,filt(noise(.12),[1800,5200],'band')*np.exp(-T(.12)*34),.38,pan=.3); q%2==1 and put('drum',t,snare(),.62*min(1,lv/2+.3)); [put('drum',t+i*B/4,hat(.02),.13,pan=-.3+.2*i) for i in range(4)]
    elif style=='house':
        kk(t,.9); put('drum',t+B/2,hat(.12),.26,pan=.1); q%2==1 and put('drum',t,filt(noise(.22),[1100,5200],'band')*np.exp(-T(.22)*20),.7*min(1,lv/2+.3),wet=.25); [put('drum',t+i*B/4,hat(.02),.09,pan=.35) for i in(1,3)]
    elif style=='boombap':
        q==0 and kk(t,.95); q==2 and kk(t+B/2,.8); q%2==1 and put('drum',t,snare(),.75*min(1,lv/2+.4),wet=.12); put('drum',t,hat(.04),.16); put('drum',t+B*.62,hat(.04),.12,pan=.2)
    elif style=='dnb':
        q==0 and kk(t,1); q==2 and kk(t+B/2,.9); q%2==1 and put('drum',t,snare(),.85*min(1,lv/2+.3),wet=.15); q==3 and put('drum',t+B*.75,snare(),.3); [put('drum',t+i*B/4,hat(.03),.15 if i%2==0 else .09,pan=-.25) for i in range(4)]
    elif style=='march':
        q%2==0 and kk(t,.85); [put('drum',t+o*B,snare(),v*min(1,lv/2+.35),pan=.1,wet=.2) for o,v in((0,.5 if q%2 else .22),(.5,.2),(.75,.26))]
    else:
        q in(0,3) and kk(t+(B/2 if q==3 else 0),.95); [put('drum',t+o*B,tom(m),.42,pan=p,wet=.15) for o,m,p in((0,43,-.4),(.5,50,.4),(.75,47,.1))]; q==2 and put('drum',t,snare(),.7*min(1,lv/2+.3),wet=.3); put('drum',t+B/2,hat(.04),.14)
# A: routine, one layer more per bar
for b in range(4*NA):
    t=b*B; bar=b//4; r=root[bar%4]; lv=bar/2.2; g=.62 if bar<1 else .85
    drums(t,b,lv) if bar else (b%2==0 and kk(t,.7))
    for i,o in enumerate([0,12,0,7]): put('bass',t+i*B/4,pluck(r+o,.17,600+260*bar),.40*g)
    if b%4==0: wide('mus',t,lambda:pad(ch[bar%4],4*B+.3,450+260*bar),.24+.04*bar,.35)
    if bar>=2: 
        for i in range(2): m=C['riff'][((b%8)*2+i)%16]; m and lead(t+i*B/2,m+k,.35+.12*bar)
# B: the doubt
t0=S(TA); wide('mus',t0,lambda:pad([r+12 for r in ch[0]],4*B+.4,600),.34,.6); wide('mus',t0+4*B,lambda:pad(ch[1],4*B+.2,900),.36,.6)
for i,m in enumerate([81,77,74,72,77,76]): put('lead',t0+i*B*1.2,bell(m+k,1.8),.17,(-1)**i*.4,.9)
for i in range(8): put('drum',t0+i*B,filt(kick(.6),160),.45+.05*i); put('drum',t0+i*B+.17,filt(kick(.5),130),.25+.03*i)
d=4*B; x=T(d); put('lead',t0+4*B,filt(np.sin(2*np.pi*np.cumsum(hz(62+k)*2**(x/d))/SR)+.4*saw(hz(50+k),d,(-12,12))*(x/d),2600)*(x/d)**1.5*env(d,.01,.04),.28,wet=.5); put('fx',t0+4*B,filt(noise(d),2400,'high')*(x/d)**2.4,.17)
for i in range(4): put('drum',t0+7*B+i*B/4,snare(),.25+.1*i)
# D: break-out
t0=S(TD); put('drum',t0,boom(2.2,36),.95,wet=.5); put('fx',t0,filt(noise(2.6),4500,'high')*np.exp(-T(2.6)*1.9),.2,wet=.5)
for b in range(4*ND):
    t=t0+b*B; bar=b//4; r=root[bar%4]; c=ch[bar%4]; hi=bar>=2; drums(t,b,2.5)
    if b%4==0: put('bass',t,bass808(r,min(1.6,3*B)),.62); wide('mus',t,lambda:pad(c,4*B+.2,1500+500*bar),.26,.3); hi and wide('mus',t,lambda:choir([n+12 for n in c],4*B),.42,.6)
    if b%4==2: put('bass',t+B/2,bass808(r+(12 if bar%2 else 0),.8),.52)
    for i in range(2): m=C['riff'][((b%8)*2+i)%16]; m and lead(t+i*B/2,m+k+(12 if bar==4 and b%2 else 0),1)
    for i in range(4): put('mus',t+i*B/4,pluck([c[0],c[1],c[2],c[1]][i]+12,.13,1200+700*bar),.12,.7*(-1)**i,.15)
    if hi and b%4 in(0,3): wide('mus',t,lambda:supersaw(c+[c[0]+12],.42),.32,.25)
for i in range(4): put('drum',S(28.2)+i*B/4,tom([57,53,50,45][i]),.5,pan=-.6+.4*i,wet=.2)
# E: freedom, relative major
t0=S(28.8); F=41+k; put('drum',t0,boom(2.4,43),.55,wet=.8); put('fx',t0,filt(noise(3),4500,'high')*np.exp(-T(3)*1.6),.18,wet=.6)
CH={'I':(0,[0,4,7,12]),'IV':(-7,[0,4,5,9]),'V':(-5,[-1,2,7,11]),'vi':(-3,[0,4,9,12]),'iii':(4,[-1,4,7,11])}
FIN=C.get('fin',['I','V','IV']); MEL=[((0,28),(2,31),(3,33),(4,35),(6,31),(8,28),(9,33),(10,36)),((0,31),(1.5,33),(3,36),(4,35),(5.5,31),(8,33),(9,31),(10,28)),((0,24),(1,28),(2,31),(3,36),(4,35),(6,31),(7,33),(8,31),(10,36))][C.get('mel',0)]
for j,(r,q) in enumerate([(F+CH[c][0],CH[c][1]) for c in FIN]):
    t=t0+j*4*B; q=[F+24+n for n in q]; wide('mus',t,lambda:pad(q,4*B+.4,2600),.42,.5); wide('mus',t,lambda:choir([n+12 for n in q],4*B),.36,.8); put('bass',t,bass808(r,2.2)*.8,.42)
    for i in range(8 if j<2 else 4): put('lead',t+i*B/2,pluck(q[[0,1,2,3,2,1,2,3][i]]+12,.5,3800),.17,.4*(-1)**i,.6)
    for i in range(4): (j or i>1) and j<2 and put('drum',t+i*B,filt(kick(.8),900),.5); i%2 and j<2 and put('drum',t+i*B,filt(snare(),5000),.22,wet=.4)
for i,m in MEL: put('lead',t0+i*B,bell(F+12+m,2.0),.22,wet=.8)
# sound design
R=rng
def fx(n,t,*a):
    t=S(t)
    if n=='coin': put('fx',t,coinfx(0),a[0],wet=.6)
    elif n=='whoosh': put('fx',t,whoosh(a[0]*K),a[1]*.9,wet=.2)
    elif n=='thud': put('drum',t,filt(kick(1),500),a[0],wet=.3)
    elif n=='boom': put('drum',t,boom(1.8,38),a[0]*.75,wet=.45)
    elif n=='bell': put('fx',t,bell(a[0]+k,2.2),.2,wet=.9)
    elif n=='rocks': put('fx',t,rocks(a[0]),a[1],wet=.2)
    elif n=='thunder': wide('fx',t,lambda:thunder(3,a[0]),.5*(.5+a[0]),.25)
    elif n=='whisper': [put('fx',t+i*.2,whisper(a[0]),.2-.05*i,(-.8,.8,0)[i],.8) for i in range(3)]
    elif n=='steps': 
        x=t
        while x<S(a[0]): put('fx',x,step(),.27,pan=R.uniform(-.15,.15)); x+=a[1]*K
    elif n=='march':
        x=t
        while x<S(a[0]): put('fx',x,filt(noise(.12),[120,900],'band')*np.exp(-T(.12)*40),.42,wet=.25); put('fx',x+.03,step(),.2,pan=R.uniform(-.7,.7)); x+=B
    elif n in('wind','rain','drag','hum','fire'):
        d=S(a[0])-t; x=T(d); f={'wind':[250,1100],'rain':[2500,9000],'drag':[90,420],'hum':[50,220],'fire':[900,4000]}[n]; y=filt(noise(d),f,'band')*env(d,.4,.4)
        if n=='wind': y*=.6+.4*np.sin(2*np.pi*x/3.1)
        if n=='drag': y*=.55+.45*np.abs(np.sin(np.pi*x/(2*B)))
        if n=='hum': y=y*.6+.12*np.sign(np.sin(2*np.pi*55*x))*env(d,.4,.2)
        if n=='fire': y*=(R.random(len(y))>.9985).astype(float).cumsum()%2*.6+.3
        put('fx',t,y,(a[1] if len(a)>1 else .25)*{'wind':.5,'rain':.3,'drag':.9,'hum':.6,'fire':.35}[n])
    elif n=='creak': x=T(1.1*K); put('fx',t,filt(np.sin(2*np.pi*(180*x+14*np.sin(2*np.pi*3.1*x)))*(.5+.5*np.sign(np.sin(2*np.pi*31*x)))*env(1.1*K,.1,.3),[200,2600],'band'),.22,wet=.6)
    elif n=='clank': x=T(.7); put('fx',t,sum(np.sin(2*np.pi*f*x)*np.exp(-x*q) for f,q in((523,9),(1187,12),(1893,15),(2741,20)))+filt(noise(.7),3000,'high')*np.exp(-x*60),.22*a[0],wet=.6)
    elif n=='press': x=T(.35); put('fx',t,filt(kick(1.2),700)[:len(x)]*.9+sum(np.sin(2*np.pi*f*x)*np.exp(-x*22) for f in(311,733,1471))*.25,.6*a[0],wet=.3); put('fx',t+.09,filt(noise(.4),3500,'high')*np.exp(-T(.4)*9),.12*a[0],pan=.4,wet=.3)
    elif n=='snap': put('fx',t,filt(noise(.25),1500,'high')*np.exp(-T(.25)*32),.8,wet=.5)
    elif n=='shine': [put('fx',t+i*.06,bell([74,77,81,84,86,89,93][i%7]+k+(12 if i>6 else 0),.9),.08,-.6+i*.09,.8) for i in range(14)]
    elif n=='riser': d=S(a[0])-t; x=T(d); put('fx',t,filt(noise(d),1800,'high')*(x/d)**2.4,.35,wet=.4)
    elif n=='buzz': d=S(a[0])-t; put('fx',t,filt(np.sign(np.sin(2*np.pi*100*T(d))),[90,900],'band')*env(d,.02,.3),.03)
    elif n=='alarm': d=S(a[0])-t; x=T(d); put('fx',t,filt(np.sign(np.sin(2*np.pi*np.cumsum(np.where((x/K)%1.2<.6,440,370))/SR)),[300,1800],'band')*env(d,.6,.2),.13,wet=.7)
    elif n=='powerdown': x=T(1.6); put('fx',t,filt(saw(1,1.6)*0+np.sign(np.sin(2*np.pi*np.cumsum(220*2**(-x*2.4))/SR)),900)*env(1.6,.01,.4),.35,wet=.5)
    elif n=='fall': x=T(.9); put('fx',t,np.sin(2*np.pi*np.cumsum(900*2**(-x*1.8))/SR)*env(.9,.05,.5),.07,pan=R.uniform(-.6,.6),wet=.8); put('fx',t+.1,whoosh(.7),.22)
    elif n=='zip': d=S(a[0])-t; x=T(d); f=700+900*(x/d); put('fx',t,(filt(noise(d),[1500,5000],'band')*.6+.25*np.sin(2*np.pi*np.cumsum(f)/SR)*(1+.5*np.sin(2*np.pi*37*x)))*env(d,.2,.15)*(.4+.6*x/d),.16,wet=.2)
    elif n=='glass': x=T(1.2); put('fx',t,filt(noise(1.2),3500,'high')*np.exp(-x*14)*.7,.6*a[0],wet=.4); [put('fx',t+R.random()*.5,bell(98+R.integers(0,22),.35),.10*a[0]*R.random(),R.uniform(-.8,.8),.4) for _ in range(26)]
    elif n=='hit': x=T(.3); put('fx',t,sum(np.sin(2*np.pi*f*x)*np.exp(-x*q) for f,q in((840,26),(2100,34),(3650,44)))*.5+filt(noise(.3),[600,5000],'band')*np.exp(-x*45),.5*a[0],wet=.35); put('drum',t,filt(kick(1),400),.35*a[0])
    elif n=='splash': d=T(1.1); put('fx',t,filt(noise(1.1),[500,6500],'band')*np.minimum(1,d*40)*np.exp(-d*5),.5*a[0],wet=.4); put('drum',t,filt(kick(1),300),.4*a[0])
    elif n in('waves','under','engine'):
        d=S(a[0])-t; x=T(d); f={'waves':[200,2600],'under':[40,260],'engine':[30,900]}[n]; y=filt(noise(d),f,'band')*env(d,.5,.6); y*=(.45+.55*np.sin(2*np.pi*x/4.1)**2) if n=='waves' else 1; y=np.tanh(y*3) if n=='engine' else y; put('fx',t,y,a[1]*{'waves':.45,'under':1.4,'engine':.3}[n],wet=.15)
    elif n=='bubbles':
        x=t
        while x<S(a[0]): d=T(.09); f=500+900*R.random(); put('fx',x,np.sin(2*np.pi*np.cumsum(f*(1+6*d))/SR)*np.exp(-d*30),.12,pan=R.uniform(-.6,.6),wet=.5); x+=.06+R.random()*.35
    elif n=='tick':
        x=t; i=0
        while x<S(a[0]): put('fx',x,filt(noise(.03),[1800+900*(i%2),6500],'band')*np.exp(-T(.03)*200),.5,wet=.3); x+=B; i+=1
    elif n=='heart':
        x=t
        while x<S(a[0]): put('drum',x,filt(kick(.8),130),.6); put('drum',x+.18,filt(kick(.7),110),.4); x+=.8
    elif n=='pop': x=T(.12); put('fx',t,np.sin(2*np.pi*np.cumsum(300+1400*x/.12)/SR)*np.exp(-x*25),.4*(a[0] if a else 1),wet=.3)
    elif n=='birds':
        x=t
        while x<S(a[0]): d=T(.11); put('fx',x,np.sin(2*np.pi*np.cumsum(3300+900*np.sin(2*np.pi*13*d+x))/SR)*np.sin(np.pi*d/.11),.035,pan=R.uniform(-.7,.7),wet=.7); x+=.5+R.random()*.6
for c in C['cues']: fx(*c)
master(out,DUR,sorted(kicks))

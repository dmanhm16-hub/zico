"""Original score + sound design for KORO, fully synthesised. Output: score.wav (48k stereo)."""
import numpy as np, sys
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=48000; D=133.0; N=int(SR*(D+4)); R=np.random.default_rng(5)
dry=np.zeros((N,2)); wet=np.zeros((N,2)); mus=np.zeros((N,2)); musw=np.zeros((N,2))
hz=lambda m:440*2**((m-69)/12)
T=lambda d:np.arange(int(d*SR))/SR
def filt(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif hi: s=butter(o,hi,'low',fs=SR,output='sos')
    else: s=butter(o,lo,'high',fs=SR,output='sos')
    return sosfilt(s,x)
def put(x,t,g=1,pan=0,rv=.3,m=False):
    i=int(t*SR); 
    if i>=N or i<0: return
    x=x[:N-i]; p=(np.asarray(pan)+1)*np.pi/4
    if np.ndim(p): p=p[:len(x)]
    s=np.stack([x*np.cos(p),x*np.sin(p)],1)*g
    a,b=(mus,musw) if m else (dry,wet)
    a[i:i+len(x)]+=s*(1-rv*.5); b[i:i+len(x)]+=s*rv
def adsr(n,a,r):
    e=np.ones(n);A=min(int(a*SR),n);Q=min(int(r*SR),n);e[:A]=np.sin(np.linspace(0,np.pi/2,A))**2;e[n-Q:]*=np.cos(np.linspace(0,np.pi/2,Q))**2;return e
noise=lambda d:R.standard_normal(int(d*SR))
# ---- instruments
def bell(m,d=2.2):
    t=T(d);f=hz(m);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*q) for k,a,q in[(1,1,2.2),(2.01,.35,3.5),(3.0,.22,5),(5.43,.12,9)])*np.minimum(1,t*600)
def harm(f,d,bright,det=.0):
    t=T(d);x=np.zeros(len(t));K=int(min(24,9000/f))
    for dt in(-det,0,det):
        ph=R.random()*6.28
        for k in range(1,K+1): x+=np.sin(2*np.pi*f*(1+dt)*k*t+ph*k)*k**-bright
    return x/3
def pad(ms,t,d,g=.05,b=1.7):
    for i,m in enumerate(ms): put(harm(hz(m),d+1.6,b,.0035)*adsr(int((d+1.6)*SR),1.0,1.6)[:len(T(d+1.6))],t,g,(-1)**i*.45,.55,True)
def stab(m,t,d=.16,g=.06,pan=0):
    x=harm(hz(m),d+.12,1.15,.003);put(filt(x,hi=2600)*adsr(len(x),.008,.12),t,g,pan,.3,True)
def brass(ms,t,d,g=.06):
    for i,m in enumerate(ms):
        x=harm(hz(m),d+.4,1.05,.002);n=len(x);e=adsr(n,.09,.4);lo=filt(x,hi=700);put((lo+(x-lo)*np.linspace(0,1,n)**.4*.45)*e,t,g,(-1)**i*.3,.45,True)
def lead(m,t,d,g=.05,pan=.1):
    tt=T(d+.4);f=hz(m)*(1+.005*np.sin(2*np.pi*5.2*tt)*np.minimum(1,tt*2));ph=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(ph*k)*k**-1.5 for k in range(1,9));put(x*adsr(len(x),.07,.35),t,g,pan,.5,True)
def choir(ms,t,d,g=.04):
    for i,m in enumerate(ms):
        x=harm(hz(m),d+1.5,.8,.006);y=filt(x,600,900)+.6*filt(x,1050,1350)+.3*filt(x,2600,3100);put(y*adsr(len(y),.9,1.5),t,g*2,(-1)**i*.6,.7,True)
def bass(m,t,d,g=.13):
    x=harm(hz(m),d+.2,1.9);put(filt(x,hi=400)*adsr(len(x),.02,.2),t,g,0,.1,True)
def drum(t,g=.6,f=52,d=1.1,m=True):
    tt=T(d);x=np.sin(2*np.pi*(f*tt+f*1.3*.06*(1-np.exp(-tt/.06))))*np.exp(-tt*4.6)+filt(noise(d),hi=900)*np.exp(-tt*28)*.5;put(np.tanh(x*1.4),t,g,0,.35,m)
def tick(t,g=.05,pan=.3):
    put(filt(noise(.05),lo=6500)*np.exp(-T(.05)*90),t,g,pan,.15,True)
# ---- fx
def whoosh(t,d,g=.3,lo=200,hi=2500,peak=.6,pan=(-.6,.6)):
    n=int(d*SR);x=noise(d);u=np.linspace(0,1,n);e=np.where(u<peak,(u/peak)**2,((1-u)/(1-peak))**1.5);a=filt(x,lo,lo*2.5);b=filt(x,hi*.5,hi);put((a*(1-e*.5)+b*e*.7)*e,t,g,np.linspace(*pan,n),.35)
def boom(t,g=.9,d=3.5):
    tt=T(d);x=np.sin(2*np.pi*(34*tt+3.2*(1-np.exp(-tt/.12))))*np.exp(-tt*1.4)+filt(noise(d),hi=420)*np.exp(-tt*2.6)*1.6+filt(noise(d),lo=1500)*np.exp(-tt*9)*.25;put(np.tanh(x*1.5),t,g,0,.5)
def twinkle(t,n=8,sp=.06,base=86,up=True,g=.05):
    sc=[0,2,4,7,9]
    for i in range(n):
        k=i if up else n-1-i;put(bell(base+12*(k//5)+sc[k%5]-(12 if base+12*(k//5)>100 else 0),1.2),t+i*sp,g,R.uniform(-.7,.7),.55)
def chirp(t,fs,d=.13,g=.07,pan=.2):
    n=int(d*SR);f=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(fs)),fs);ph=2*np.pi*np.cumsum(f)/SR;put((np.sin(ph)+.25*np.sin(2*ph))*adsr(n,.015,.05),t,g,pan,.45)
def step(t,g=.12,wood=False,pan=0):
    tt=T(.14)
    if wood: x=sum(np.sin(2*np.pi*f*R.uniform(.94,1.06)*tt)*np.exp(-tt*q) for f,q in[(210,38),(470,55),(860,80)])+filt(noise(.14),hi=1800)*np.exp(-tt*70)*.4
    else: x=filt(noise(.14),250,1700)*np.exp(-tt*42)*1.7+np.sin(2*np.pi*95*tt)*np.exp(-tt*45)*.7
    put(x,t,g*R.uniform(.8,1.1),pan,.15)
def call(t,pts,d,g=.3,dark=0,pan=0):
    n=int(d*SR);u=np.linspace(0,1,n);f=np.interp(u,np.linspace(0,1,len(pts)),pts);f=np.convolve(np.pad(f,2400,'edge'),np.ones(4801)/4801,'valid')[:n];f=f*(1+.012*np.sin(2*np.pi*4.5*u*d));ph=2*np.pi*np.cumsum(f)/SR
    x=np.sin(ph)+.4*np.sin(2*ph)+.18*np.sin(3*ph)
    if dark: x=np.tanh((x+.7*np.sin(ph*.5)+.5*np.sin(ph*.2503)*dark+.25*filt(noise(d),hi=700))*(1+2*dark))
    put(x*adsr(n,d*.18,d*.35),t,g,pan,.75)
def voice(t,p,d,vow,g=.09):  # tiny wordless vocalisation
    n=int(d*SR);u=np.linspace(0,1,n);f=np.interp(u,np.linspace(0,1,len(p)),p);ph=2*np.pi*np.cumsum(f)/SR;x=sum(np.sin(ph*k)/k**.9 for k in range(1,14));y=sum(a*filt(x,c*.88,c*1.12) for c,a in vow);put((y+filt(noise(d),2000,6000)*.03)*adsr(n,.04,d*.45),t,g,0,.3)
OO=[(480,1),(1000,.45),(3000,.08)];AH=[(950,1),(1500,.6),(3300,.15)]
def bed(t0,t1,lo,hi,g,fade=1.2,rate=.13):
    d=t1-t0;n=int(d*SR);x=filt(R.standard_normal((n)),lo,hi);y=filt(R.standard_normal((n)),lo,hi);tt=T(d)[:n];m=.65+.35*np.sin(2*np.pi*rate*tt+R.random()*6);e=adsr(n,fade,fade)*m;i=int(t0*SR);dry[i:i+n]+=np.stack([x,y],1)*(e*g)[:,None]
# ==== SOUND DESIGN (times follow src/timeline.json)
bed(0,37,180,700,.09);bed(26,41,400,1300,.07);bed(41,59,180,600,.05);bed(59,84,300,1600,.16,.6,.4);bed(84,96,40,160,.5);bed(96,122,200,700,.07);bed(120,133,180,600,.07)
for i in range(6): step(9.05+i*.314,.11,pan=-.3+.08*i)
whoosh(11.5,.7,.1,300,1800);put(filt(noise(.5),300,2400)*np.exp(-T(.5)*9),12.58,.3,.2,.4);twinkle(12.65,7,.055,84);voice(12.95,[420,560,500],.34,OO,.05);voice(14.8,[430,640,590],.42,AH,.06)
for t in(12.8,13.55,13.87,15.3,15.85): step(t,.12)
whoosh(12.2,.5,.08,300,1600);whoosh(14.7,.5,.08,300,1600)
call(17.2,[62,74,58,49],5.2,.3,1,-.4);call(22.3,[70,58,44],3.4,.24,1,.5);whoosh(18,6.5,.32,60,500,.5,(-.9,.9))
for i in range(16): t=19.6+i*.2+R.uniform(0,.08);put(bell(88-i*1.3,.5),t,.05,-.8+i*.1,.4);put(filt(noise(.12),900,4000)*np.exp(-T(.12)*40),t,.05,-.8+i*.1,.3)
voice(26.5,[520,470],.22,OO,.05)
def heart(t,g=.4):
    for o,k in((0,1),(.2,.7)): x=np.sin(2*np.pi*46*T(.2))*np.exp(-T(.2)*20);put(x,t+o,g*k,0,.1)
for i in range(6): heart(26.2+i*.8,.35)
tt=T(2.6);put(np.sin(2*np.pi*np.cumsum(np.linspace(2300,420,len(tt)))/SR)*(tt/2.6)**2*.5+filt(noise(2.6),1200,5000)*(tt/2.6)**2.5*.8,31.65,.17,np.linspace(-.7,.1,len(tt)),.5)
boom(34.2,.8)
for i in range(2): step(34.35+i*.31,.1)
for i in range(4): step(36.1+i*.235,.11,pan=.1*i)
whoosh(34.3,1.3,.35,150,1800,.2)
twinkle(34.4,14,.07,82,False,.04)
for i in range(19): step(37.04+i*.2094,.13,True,R.uniform(-.15,.15))
for i in range(6): step(41.05+i*.273,.1)
for i in range(4): chirp(43.2+i*.75,[900,820],.18,.02)
chirp(43.86,[700,520],.16,.05);chirp(44.7,[900,1500,1300],.2);chirp(44.95,[1300,1900],.16);voice(45.45,[400,540,500],.4,OO,.06);chirp(46.25,[1200,1800,1500],.18);chirp(46.65,[1300,2000,1600],.18);[voice(46.45+i*.17,[520,470],.13,AH,.045) for i in range(5)]
for i in range(9): chirp(47.95+i*.28,[1300+80*i,1800+90*i,1500+80*i],.14,.045,np.sin(i))
whoosh(47.8,2.6,.09,500,3500,.6);chirp(51.6,[1500,2600],.3,.07)
tt=T(2.9);put(filt(noise(2.9),700,5000)*(tt/2.9)**3*.5+sum(np.sin(2*np.pi*np.cumsum(hz(50+q)*2**(tt/2.9))/SR) for q in(0,7,12))*(tt/2.9)**2*.22,51.6,.32,0,.5)
boom(54.5,.75);twinkle(54.55,15,.05,81,True,.05);whoosh(54.45,1.2,.35,250,3500,.15)
whoosh(57.5,.7,.16,120,900,.8);boom(58.22,.35,1.6);whoosh(58.15,2,.5,200,3400,.2);voice(58.2,[430,680,640],.5,AH,.05);whoosh(62.4,1.6,.4,300,3500,.5,(.8,-.8));whoosh(65.5,2.2,.3,250,2600,.5);voice(63,[430,640,600],.55,AH,.06)
call(68.4,[34,42,40],3.6,.4,1);whoosh(68.2,3.4,.35,50,350,.8);call(72.1,[90,150,118,70,46],3.7,.55,1.6);boom(72.3,.6)
for i in range(3): whoosh(76.4+i*1.95,1.2,.3,250,2800,.5,((-1)**i*.8,-(-1)**i*.8))
call(77.3,[60,88,62],2,.3,1.4,.3);call(80,[74,100,60],2,.34,1.5,-.2);[(boom(t,.42,1.2),put(filt(noise(.2),200,1400)*np.exp(-T(.2)*22),t,.5,0,.5)) for t in(78.5,80.5)];whoosh(82,1.8,.55,120,1800,.85,(0,0))
boom(83.55,.55,2.2);step(86.75,.26)
for i in range(3): step(87.85+i*.333,.09)
for t in(94.25,94.85): step(t,.12)
voice(92.7,[520,640,560],.3,OO,.05);voice(93.75,[430,660,600],.5,AH,.06)
for i in range(9): heart(84.8+i*.87*2/1.0 if False else 84.6+i*.95,.3)
whoosh(88.5,2,.16,90,700,.6)
for i in range(5): chirp(90.35+i*.4,[1300+120*i,1900+130*i],.16,.05,-.2)
twinkle(92.5,12,.05,79);boom(92.62,.5,3);whoosh(93.4,2.6,.35,300,4500,.95,(0,0))
call(96.1,[70,96],1.5,.22,.4);boom(97.6,.95,4.5);whoosh(97.5,2.5,.45,200,4500,.12);twinkle(97.8,20,.06,79,False,.05)
call(99.3,[180,330,440,350],3,.2,0,.1);call(102.4,[260,390,300],2.2,.13,0,.4);call(107.3,[196,294,392,330],3,.15,0,.2);call(116.2,[220,330,294],2.6,.07,0,.4)
for i in range(26): u=i/25;put(bell([74,78,81,86,90,93][i%6],1.4),106+6.2*u**.8,.035,np.sin(i*1.7)*.8,.55)
voice(115.5,[420,540,480],.45,AH,.05);chirp(118.6,[1300,1900,1700],.25,.05,-.3);put(bell(86,.8),119.35,.07,0,.4);step(119.36,.08);[voice(119.95+i*.17,[530,480],.13,AH,.045) for i in range(6)];chirp(120.4,[1500,2000,1700],.25,.04,.1)
for i in range(22):
    f=R.uniform(2600,4200);t=114.6+R.uniform(0,6.6);[chirp(t+j*.11,[f,f*1.18,f*.95],.07,.012,R.uniform(-.8,.8)) for j in range(R.integers(2,4))]
for i in range(3):
    whoosh(122.5+i*.75,2,.16,500,3800,.92,(-.6+i*.6,-.6+i*.6));boom(124.5+i*.75,.38+.06*i,2.6);put(bell([62,66,69][i],3),124.5+i*.75,.16,-.6+i*.6,.7)
# ==== MUSIC (D major / B minor; original "lamplighter" theme)
TH=[(0,69,1),(1,74,1),(2,76,.5),(2.5,78,1.5),(4,76,1),(5,71,1),(6,73,2),(8,67,1),(9,74,1),(10,73,.5),(10.5,71,1.5),(12,69,2.5)]
def theme(t,b,fn,tr=0,upto=99,**k):
    for o,m,d in TH:
        if o<upto: fn(m+tr,t+o*b,d*b,**k)
mb=lambda m,t,d,g=.1:put(bell(m,2.4),t,g,.1*np.sin(t*3),.5,True)
theme(.8,.54,mb,12,g=.085);theme(9.3,.52,mb,12,g=.085)
for i,c in enumerate([[50,57,62,66],[47,54,62,66],[43,50,59,62],[45,52,57,61]]): pad(c,i*2.25,2.25,.03);pad(c,9+i*2,2,.03)
for i in range(32): c=[[50,57,62,66],[47,54,62,66],[43,50,59,62],[45,52,57,61]][(i//4)%4] ;mb([c[0],c[1],c[2],c[3]][i%4]+12,.8+i*.51,0,.035)
pad([35,42,47],17,4.5,.07);pad([34,41,46],21.5,4.5,.07);choir([59,62,66],18,3.5,.03);choir([58,61,65],21.6,3.6,.035)
for i in range(8): drum(17.6+i*1.1,.32+.03*i)
pad([47,54,61],26,5,.022);mb(81,28.2,0,.05);mb(78,29.3,0,.04)
choir([62,69,74],31.6,2.4,.03);pad([43,50,59,66],34.6,6,.04)
for i in range(16): stab([62,66,69,74][i%4],37+i*.25,.12,.035,(-1)**i*.4)
for o,m in((.4,81),(1.3,86),(2.1,85),(3.2,78),(4.2,81),(5.2,88),(5.7,90),(6.8,86),(7.8,85),(8.6,81)): mb(m,41+o,0,.075)
for i,c in enumerate([[43,50,59,66],[50,57,64,66],[40,47,55,62],[45,52,57,64]]): pad(c,41+i*2.5,2.5,.03)
pad([43,50,59,62],51,1.8,.045);pad([45,52,61,64],52.7,1.8,.055);choir([57,61,64,69],52,2.4,.045)
for i in range(14): drum(52.8+1.65*(1-(1-i/14)**1.6),.08+.028*i,70,.4)
CH=[[50,57,62,66],[47,54,59,66],[43,50,59,62],[45,52,61,64]]
def heroic(t0,b,n,g=1,mel=True):  # n bars of 4 beats
    for k in range(n):
        c=CH[k%4];t=t0+k*4*b;brass(c,t,3.7*b,.034*g);bass(c[0]-12,t,3.6*b,.13*g);drum(t,.42*g);drum(t+2.5*b,.25*g);drum(t+3*b,.32*g)
        for i in range(8): stab(c[1+i%3]+12,t+i*b/2,.1,.026*g,(-1)**i*.5);tick(t+i*b/2,.035*g)
    if mel: theme(t0,b,lead,0,n*4,g=.075*g);theme(t0,b,lead,12,n*4,g=.03*g)
brass([50,57,62,66,74],54.5,3.9,.045);choir([62,66,69,74],54.5,3.6,.05);theme(55.3,.45,lead,0,7.9,g=.05)
heroic(59,.5625,4)
pad([35,42,47,50],68,4.2,.07);pad([34,40,46,49],72.2,3.8,.075);choir([47,50,54],70,2.4,.04)
for i in range(8): drum(68.3+i*.95,.4+.03*i)
b=.25;seq=[47,47,50,47,53,52,50,49]
for i in range(30):
    t=76+i*b;tr=(0,3,5,6)[min(3,i//8)];stab(seq[i%8]+tr,t,.12,.075,-.2);stab(seq[i%8]+12+tr,t,.1,.045,.3);tick(t,.045)
    if i%4==0: drum(t,.5);bass(35+tr,t,.9,.12)
    if i%8==6: drum(t,.4,64)
for k,(c,o) in enumerate([([59,62,66],0),([62,65,69],2),([64,67,71],4),([65,68,72],6)]): brass(c,76+o,.8,.035);brass([m+1 for m in c],77+o,.6,.03)
pad([35,42,49],84.3,4.5,.045)
for o,m in((3.2,78),(4.4,81),(5.6,86),(7.0,85),(7.8,90)): mb(m,84+o,0,.07)
pad([43,50,59,62],88.6,2.2,.035);pad([45,52,61,64],90.7,2,.04);choir([62,66,69,74],92.6,3,.055);pad([50,57,62,66,69],92.6,3.6,.06)
heroic(97.6,.5,4,1.05);choir([62,66,69,74],97.6,3.5,.05);choir([59,62,67,74],101.6,3.4,.05)
for i,c in enumerate(CH): pad(c,105.6+i*2.1,2.1,.045);bass(c[0]-12,105.6+i*2.1,2,.08)
theme(105.6,.525,lead,0,g=.05);theme(105.6,.525,mb,12,g=.05)
for i,c in enumerate([[43,50,59,66],[45,52,61,64],[50,57,62,66]]): pad(c,114.2+i*2.3,2.4 if i<2 else 3,.032)
for o,m in((0,69),(1,74),(2,76),(2.5,78),(4.4,76),(5.4,73),(6.4,74)): mb(m+12,114.6+o*.85,0,.08)
pad([47,54,61,66],122,2.6,.04);pad([43,50,59,66],124.5,2.7,.045)
for i in range(4): drum(127.2+i*.2,.35+.08*i)
brass([38,50,57,62,66,69],128,3.2,.045);choir([62,66,69,74],128,3,.05);twinkle(128.3,10,.06,86);theme(128.6,.4,mb,12,5,g=.07);drum(128,.7)
# ==== MIX
n=int(3.2*SR);tt=T(3.2);ir=np.stack([filt(R.standard_normal(n),180,6500)*np.exp(-tt*2.1) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rv=lambda x:np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
fx=dry+rv(wet)*.8;mu=mus+rv(musw)*.8
env=np.sqrt(np.convolve(np.abs(fx).max(1)[::480]**2,np.ones(20)/20,'same'));duck=1/(1+1.1*np.clip(env-.12,0,1));mu*=np.interp(np.arange(N),np.arange(len(env))*480,duck)[:,None]
x=(fx*.9+mu*1.25)[:int(D*SR)];x=np.stack([filt(x[:,c],lo=26) for c in(0,1)],1);x[-int(1.4*SR):]*=np.linspace(1,0,int(1.4*SR))[:,None]**1.5
x/=np.percentile(np.abs(x),99.8);x=np.tanh(x*.8);x*=.89/np.abs(x).max()
wavfile.write(sys.argv[1] if len(sys.argv)>1 else 'score.wav',SR,(x*32767).astype(np.int16))
for i in range(0,133,7): print(i,round(20*np.log10(np.sqrt((x[i*SR:(i+7)*SR]**2).mean())+1e-9),1),end=' | ')

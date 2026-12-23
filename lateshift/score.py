"""Original music and sound effects for LATE SHIFT HEROES, synthesised from scratch. usage: score.py out.wav"""
import sys,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;D=41;N=SR*D;mus=np.zeros((N+SR*2,2));fx=np.zeros_like(mus);rs=np.random.default_rng(5)
T=lambda d:np.arange(int(d*SR))/SR
def put(b,x,t,g=1,p=0):
    i=int(t*SR);x=x[:max(0,len(b)-i)];b[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.4;b[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.4
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def glide(f): return np.sin(2*np.pi*np.cumsum(f)/SR)
def env(n,a=.005,r=.05): t=np.arange(n)/SR;return np.minimum(1,t/a)*np.minimum(1,(n/SR-t)/r)
def noise(d): return rs.normal(0,1,int(d*SR))
mf=lambda m:440*2**((m-69)/12)
# --- instruments
def pizz(m,d=.35): t=T(d);f=mf(m);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(9+k*5))/k for k in(1,2,3,4))*env(len(t),.002)
def bass(m,d=.3): t=T(d);f=mf(m);return np.tanh(2*(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)))*np.exp(-t*6)*env(len(t),.004)
def brass(m,d=.4): t=T(d);f=mf(m)*(1+.004*np.sin(2*np.pi*5.5*t));p=2*np.pi*np.cumsum(f)/SR;return sum(np.sin(p*k)/k*np.exp(-k*.12/(t*9+.12)) for k in range(1,10))*env(len(t),.025,.08)*.6
def kick(): t=T(.25);return glide(50+110*np.exp(-t*30))*np.exp(-t*14)
def snare(): t=T(.16);return bp(noise(.16),900,7000)*np.exp(-t*26)*.5+np.sin(2*np.pi*190*t)*np.exp(-t*32)*.4
def hat(): t=T(.05);return bp(noise(.05),7000,15000)*np.exp(-t*80)*.5
B=60/132
def groove(a,b,prog,lead=None,drums=1,inst=pizz,g=1):
    n=0;t=a
    while t<b-.05:
        ch=prog[(n//8)%len(prog)];r=ch[0]
        if n%2==0: put(mus,bass(r-24 if n%4==0 else r-17),t,.26*g)
        if n%2==1:
            for m in ch: put(mus,pizz(m,.2),t,.07*g,.3)
        if lead and lead[n%len(lead)]: put(mus,inst(lead[n%len(lead)],B*.9),t,.17*g,-.25)
        if drums:
            if n%4==0: put(mus,kick(),t,.42*g)
            if n%4==2: put(mus,snare(),t,.27*g)
            put(mus,hat(),t,.11*g,.4)
        n+=1;t=a+n*B/2
Am,Dm,E7,F,G_,C_=(57,60,64),(62,65,69),(64,68,71),(65,69,72),(67,71,74),(60,64,67)
sneak=[69,0,72,71,0,69,68,0,69,0,0,64,0,0,0,0,74,0,77,76,0,74,73,0,71,0,68,0,64,0,0,0]
hero=[72,0,72,76,79,0,76,0,77,0,81,79,77,0,74,0,79,0,83,81,79,77,76,74,76,0,79,0,84,0,0,0]
chase=[69,72,71,69,68,69,71,72,74,77,76,74,73,74,76,77,80,79,77,76,74,72,71,68,69,0,76,0,81,0,0,0]
groove(1.55,3.55,[C_,G_],[72,0,76,0,79,0,84,0,83,0,79,0,84,0,0,0],1,brass,.8)
groove(3.6,4.9,[Am,Dm],sneak,0);groove(6.0,6.9,[Am],[69,0,0,0,68,0,0,0],0,g=.8)
groove(8.4,12.15,[Am,Dm,E7],sneak,0)
groove(13.0,17.75,[C_,F,G_,C_],hero,1,brass)
groove(19.9,27.95,[Am,Dm,E7,Am],chase,1)
groove(33.95,36.0,[C_,G_],hero,1,brass,.95)
for m in(45,51,57): put(mus,brass(m,1.7),18.2,.2)
for i,m in enumerate((67,66,65,64)): put(mus,brass(m,.32 if i<3 else .9),37.75+i*.36-.0,.0)
for i,(m,t) in enumerate(((72,40.0),(76,40.12),(79,40.24),(84,40.4))): put(mus,brass(m,.16 if i<3 else .55),t,.2)
put(mus,kick(),40.4,.5);put(mus,bass(36,.5),40.4,.4)
# --- effects
def whistle(t0,d,a,b,g=.16): t=T(d);f=a*(b/a)**(t/d);put(fx,glide(f*(1+.012*np.sin(t*50)))*env(len(t),.03,.02),t0,g)
def boing(t0,f=160,g=.4,d=.55): t=T(d);put(fx,glide(f*(1+.55*np.sin(2*np.pi*(17-9*t)*t)*np.exp(-t*4))*(1+t))*np.exp(-t*6)*env(len(t)),t0,g)
def crash(t0,g=1,d=1.4,lo=60): t=T(d);put(fx,np.tanh(bp(noise(d),lo,3500)*np.exp(-t*4.5)*2.2)*.55+glide(35+90*np.exp(-t*9))*np.exp(-t*3.5)*.9,t0,g)
def pop(t0,f=500,g=.3,p=0): t=T(.09);put(fx,glide(f*(1+2.2*t/.09))*np.exp(-t*34)*env(len(t),.001,.02),t0,g,p)
def whoosh(t0,d,a,b,g=.3,p=0): t=T(d);x=noise(d);y=np.zeros_like(x);k=np.linspace(0,1,len(x))
def sweep(t0,d,a,b,g=.3,p=0):
    n=int(d*SR);x=noise(d);m=12;w=n//m;o=np.zeros(n)
    for i in range(m):
        c=a*(b/a)**(i/(m-1));y=bp(x,c*.7,min(c*1.5,20000));k=np.arange(n)/w;o+=y*np.clip(1-np.abs(k-i-.5),0,1)
    put(fx,o*np.sin(np.linspace(0,np.pi,n))**.7,t0,g,p)
def bonk(t0,f=700,g=.45): t=T(.4);put(fx,(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.71*t)*np.exp(-t*20))*np.exp(-t*14),t0,g)
def clank(t0,f,g=.35,p=0): t=T(.5);put(fx,sum(np.sin(2*np.pi*f*r*t+i)*np.exp(-t*(9+i*4)) for i,r in enumerate((1,1.48,2.1,2.94)))*.5+kick()[:1]*0,t0,g,p);put(fx,kick(),t0,.45)
def coo(t0,g=.3): 
    for i,(d,f) in enumerate(((.12,430),(.3,520))): t=T(d);put(fx,(glide(f*(1+.06*np.sin(2*np.pi*24*t)))*(.75+.25*np.sin(2*np.pi*28*t)))*env(len(t),.03,.06),t0+i*.17,g)
def crunch(t0,g=.4): 
    for i in range(5): t=T(.03);put(fx,bp(noise(.03),1200,6500)*np.exp(-t*90),t0+i*.022+rs.random()*.01,g*(1-i*.12))
def suction(t0,d,g=.2): t=T(d);x=bp(noise(d),250,2600)*(1+.25*np.sin(2*np.pi*11*t));m=np.tanh(3*np.sin(2*np.pi*np.cumsum(92+5*np.sin(t*7))/SR))*.32;put(fx,(x*.8+m)*env(len(t),.15,.08),t0,g)
def bus(t0,p):
    d=1.5;t=T(d);dop=1.12-.24/(1+np.exp(-(t-p)*9));g=1/(1+((t-p)/.28)**2);e=np.tanh(3*np.sin(2*np.pi*np.cumsum(70*dop)/SR))*.4+bp(noise(d),150,2500)*.7
    hn=(glide(392*dop)+glide(494*dop))*.35*((t>p-.42)&(t<p+.3));put(fx,(e+hn)*g*env(len(t),.05,.1),t0,.75)
whistle(0,.93,2300,700);bonk(.95,820,.6)
for i in range(3): pop(1.15+i*.12,1500+i*250,.12,.4)
for i in range(10): pop(1.55+i*.05,420+i*35,.22,-.5+i*.1)
for i in range(6): pop(2.05+i*.05,560+i*45,.24,-.3+i*.1)
bus(4.45,.92);sweep(5.2,.8,2500,300,.35)
for t0 in(6.15,6.45): put(fx,pizz(52,.3),t0,.25)
whistle(7,.6,2600,500,.22);crash(7.6,.95);boing(7.66,210,.35)
for t0,f in((9.15,900),(9.45,1100)): t=T(.09);put(fx,glide(f*(1+3*t))*env(len(t),.01,.03),t0,.16)
for i,f in enumerate((1568,2093)): t=T(.7);put(fx,np.sin(2*np.pi*f*t)*np.exp(-t*6),9.76+i*.09,.16)
sweep(10.4,.22,600,4000,.4)
for t0 in np.arange(10.78,12.1,.19): crunch(t0,.32)
for i in range(3): t=T(.25);put(fx,glide(np.full(len(t),180*(1.5**i)))*np.sign(np.sin(2*np.pi*22*t))*env(len(t)),12.2+i*.267,.22);put(fx,kick(),12.2+i*.267,.7)
crash(13.2,.6,.7);boing(13.22,110,.6,.9);t=T(.5);put(fx,glide(150+500*t)*env(len(t)),13.15,.2);pop(13.42,700,.3)
sweep(14.75,.7,400,5000,.4,-.3);sweep(15.3,.7,5000,500,.3,.3);boing(14.72,300,.25)
for i in range(16): sweep(16.3+i*.085,.12,2500,7000,.22,np.sin(i*2.3)*.7)
t=T(2.2);put(fx,np.tanh(2*glide(60+20*np.sin(t*5)))*env(len(t),.4,.2),17.8,.16);whistle(18.3,.7,900,240,.16);crash(18.95,.45,.8)
suction(20,3.05,.42)
for t0 in(20.88,21.43,22.03,22.43): pop(t0,260,.5);bonk(t0+.03,300,.22)
for i in range(14): sweep(23.25+i*.045,.2,1500,6500,.2,-.4+i*.06)
suction(23,1.1,.22);t=T(.42);put(fx,np.tanh(4*glide(95-60*t+12*np.sin(2*np.pi*27*t)))*env(len(t),.02,.1),24.17,.38);bonk(24.5,520,.6)
sweep(25.2,.4,500,3000,.4);boing(25.6,240,.5)
for i in range(4): t=T(.13);put(fx,glide(300+i*50+900*t)*env(len(t),.02,.04),25.9+i*.12,.12)
t=T(.65);put(fx,bp(noise(.65),1700,3300)*env(len(t),.05,.1)+glide(1250+120*np.sin(t*60))*.35*env(len(t),.05,.1),26.35,.2)
suction(27,1.25,.45);whistle(27.45,.65,500,1700,.16);crash(28.25,.6,.6);pop(28.25,180,.8);boing(28.3,95,.6,1)
t=T(1.55);k=t/1.55;put(fx,np.tanh(2*glide(90*2**(k*2.6)*(1+.04*np.sin(2*np.pi*(8+14*k)*t))))*env(len(t),.05,.01)*(.4+.6*k),29.4,.3);put(fx,bp(noise(1.55),2000,8000)*k**2,29.4,.15)
for i in range(6): put(fx,kick(),29.45+i*.25-.012*i*i*.6,.6)
coo(31.02,.42)
crash(31.4,1.5,2.2,30);crash(31.44,.7,1.2,200)
for t0,f,p in((32.8,330,-.7),(33.05,210,-.1),(33.3,390,.4),(33.5,280,.7)): clank(t0,f,.4,p)
sweep(33.62,.24,3000,800,.2);pop(33.86,380,.4)
t=T(.12);put(fx,bp(noise(.12),700,6000)*np.exp(-t*40),34.27,1.0)
bus(35.75,1.1);sweep(36.8,.8,3000,250,.55)
for i in range(6): pop(37.0+i*.07,200+rs.random()*200,.2,rs.random()-.5)
coo(37.15,.26)
for t0 in(38.5,38.62): t=T(.03);put(fx,np.sin(2*np.pi*1300*t)*np.exp(-t*120),t0,.3)
whistle(38.7,.5,1500,500,.16);whistle(39.6,.24,500,1700,.16);pop(39.85,900,.4)
for i in range(8): pop(39.95+i*.05,480+i*40,.2)
# --- small room, duck the music under loud effects, master
ir=rs.normal(0,1,(int(.5*SR),2))*np.exp(-np.arange(int(.5*SR))/SR*9)[:,None]*.012
wet=np.stack([fftconvolve((mus+fx)[:,c],ir[:,c])[:len(mus)] for c in(0,1)],1)
e=np.abs(fx).max(1);w=int(.08*SR);e=np.convolve(e,np.ones(w)/w,'same');duck=1/(1+1.6*e)
o=(mus*duck[:,None]*1.15+fx+wet)[:N];o=np.tanh(o*1.1);o[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None];o*=.9/np.abs(o).max()
wavfile.write(sys.argv[1],SR,(o*32767).astype(np.int16))
db=lambda a,b:20*np.log10(np.sqrt((o[int(a*SR):int(b*SR)]**2).mean())+1e-9);print({k:round(db(*k),1) for k in((0,1.5),(3.6,4.4),(8.4,12),(13,17.8),(20,27),(29.4,30.9),(30.97,31.35),(31.4,32),(34,35.6),(37.9,38.45),(39.9,41))})

"""Synth instruments, buses and mastering shared by every score."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=44100; N=0; bus={}
rng=np.random.default_rng(7)
def setup(dur,seed=7):
    global N; N=int(SR*dur)+SR*2; rng.bit_generator.state=np.random.default_rng(seed).bit_generator.state
    for k in('drum','bass','mus','lead','fx','wet'): bus[k]=np.zeros((N,2))
T=lambda d:np.arange(int(SR*d))/SR
def put(b,t,x,g=1,pan=0,wet=0):
    i=int(t*SR); x=np.asarray(x)
    if i>=N or i<0: return
    x=x[:N-i]; s=np.stack([x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)],1)*1.414*g
    bus[b][i:i+len(x)]+=s
    if wet: bus['wet'][i:i+len(x)]+=s*wet
def filt(x,f,kind='low',o=2): return sosfilt(butter(o,np.asarray(f)/(SR/2),kind,output='sos'),x)
def env(d,a=.005,r=.05,c=0):
    t=T(d); e=np.minimum(1,t/a)*np.minimum(1,(d-t)/r); return e*np.exp(-c*t)
hz=lambda m:440*2**((m-69)/12)
def saw(f,d,det=(0,),ph=0):
    t=T(d); return sum(2*((f*2**(c/1200)*t+ph+i*.37)%1)-1 for i,c in enumerate(det))/len(det)
def wide(b,t,f,g=1,wet=0): # true-stereo layer: independently detuned left / right
    put(b,t,f(),g*.8,-.85,wet); put(b,t,f(),g*.8,.85,wet)
noise=lambda d:rng.standard_normal(int(SR*d))
# --- instruments
def kick(hard=1): t=T(.42); return np.tanh((np.sin(2*np.pi*(46*t+ (150/28)*(1-np.exp(-28*t))))*np.exp(-6.5*t))*1.9*hard)+filt(noise(.42),3000,'high')*np.exp(-t*250)*.25
def snare(): t=T(.3); return np.tanh(filt(noise(.3),[900,8500],'band')*np.exp(-t*17)*1.5+np.sin(2*np.pi*185*t)*np.exp(-t*26)*.8)
def hat(d=.05): t=T(.12); return filt(noise(.12),7500,'high')*np.exp(-t/d*2.2)
def bass808(m,d): t=T(d); f=hz(m); return np.tanh(2.2*np.sin(2*np.pi*(f*t+1.1*(1-np.exp(-30*t))))*env(d,.004,.06,.9))*.8
def cow(m,d=.32):
    t=T(d); f=hz(m); x=np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.48*t))*.7; return np.tanh(filt(x,[f*.8,min(6500,f*7)],'band')*np.exp(-t*8.5)*1.4)
def pluck(m,d=.3,cut=1800): return filt(saw(hz(m),d,(-6,6)),cut)*env(d,.003,.05,9)
def pad(ms,d,cut=900): return filt(sum(saw(hz(m),d,(-9+rng.uniform(-5,5),0,8+rng.uniform(-5,5)),rng.random()) for m in ms)/len(ms),cut)*env(d,.35,.5)
def choir(ms,d):
    t=T(d); x=sum(saw(hz(m)*1.0,d,(-11,-3,4,12),rng.random()) for m in ms)/len(ms)*(1+.12*np.sin(2*np.pi*5.2*t+rng.random()*6))
    return (filt(x,[620,900],'band')*1.6+filt(x,[1050,1350],'band')*1.0+filt(x,[2500,3100],'band')*.45)*env(d,.4,.6)
def supersaw(ms,d,cut=5200): return filt(sum(saw(hz(m),d,(-18,-10,-4,3,9,17),rng.random()) for m in ms)/len(ms),cut)*env(d,.01,.12)
def thunder(d,hard=1):
    n=noise(d); t=T(d); rum=filt(n,130,o=3)*np.exp(-t*1.1)*(1+.7*np.sin(2*np.pi*2.7*t+np.sin(t*7)))*5; return np.tanh(rum*1.6)+hard*filt(noise(d),[700,7000],'band')*np.exp(-t*13)*.9
def whisper(syl):
    out=[]
    for k in range(syl):
        d=.13+.07*rng.random(); f=700+1500*rng.random(); out+=[(filt(noise(d),[f,f*1.5],'band')*1.4+filt(noise(d),[3800,7500],'band')*.5*rng.random())*env(d,.02,.05),np.zeros(int(.02*SR))]
    return np.concatenate(out)
def tom(m): t=T(.35); return np.tanh(1.8*np.sin(2*np.pi*(hz(m)*t+1.4*(1-np.exp(-20*t))))*np.exp(-t*9))
def bell(m,d=1.6): t=T(d); f=hz(m); return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*12))*np.exp(-t*3.2)
def coinfx(p=0): t=T(.5); return (np.sin(2*np.pi*(2350+p)*t)*np.exp(-t*12)+.7*np.sin(2*np.pi*(3520+p*1.3)*t)*np.exp(-t*9)+.3*np.sin(2*np.pi*5900*t)*np.exp(-t*20))
def whoosh(d,lo=300,hi=4500,peak=.5):
    n=noise(d); t=np.linspace(0,1,len(n)); out=np.zeros(len(n)); K=12
    for k in range(K):
        c=lo*(hi/lo)**(k/(K-1)); pos=k/(K-1); u=np.where(t<peak,t/peak,1-(t-peak)/(1-peak)); out+=filt(n,[c*.75,min(c*1.35,20000)],'band')*np.exp(-((u-pos)/.16)**2)
    return out*np.sin(np.pi*t)**.7
def boom(d=1.6,f=38): t=T(d); return np.tanh(2.4*np.sin(2*np.pi*(f*t+3.2*(1-np.exp(-16*t))))*np.exp(-t*2.6))+filt(noise(d),700)*np.exp(-t*9)*.6
def rocks(d):
    x=np.zeros(int(d*SR))
    for i in range(int(d*55)):
        a=int(rng.random()**1.5*(len(x)-3000)); L=2600; t=np.arange(L)/SR; x[a:a+L]+=filt(rng.standard_normal(L),[180+600*rng.random(),1500+2500*rng.random()],'band')*np.exp(-t*70)*rng.random()
    return x*np.linspace(1,.2,len(x))
def step(): t=T(.09); return filt(noise(.09),[200,1700],'band')*np.exp(-t*60)
def master(path,dur,kicks):
    duck=np.ones(N); L=int(.28*SR)
    for k in kicks: i=int(k*SR); n=len(duck[i:i+L]); duck[i:i+L]=np.minimum(duck[i:i+L],(.35+.65*(np.arange(L)/L)**.8)[:n])
    L=int(2.4*SR); ir=np.stack([filt(rng.standard_normal(L),6000)*np.exp(-np.arange(L)/SR*2.6) for _ in(0,1)],1); ir/=np.sqrt((ir**2).sum(0))
    wet=np.stack([fftconvolve(bus['wet'][:,c],ir[:,c])[:N] for c in(0,1)],1)
    mix=bus['drum']+(bus['bass']+bus['mus']*1.15+wet*.55)*duck[:,None]+bus['lead']*(.4+.6*duck[:,None])+bus['fx']
    mix=mix[:int(SR*dur)]; mix=np.stack([filt(mix[:,c],28,'high') for c in(0,1)],1)
    mix=np.tanh(mix*1.05/np.percentile(np.abs(mix),99.7)*.95); f=int(.5*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]
    wavfile.write(path,SR,(mix*.89*32767).astype(np.int16))

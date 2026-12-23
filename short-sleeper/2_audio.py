"""Nhạc nền + hiệu ứng tự tổng hợp (không dính bản quyền), trộn với giọng -> build/mix.wav"""
import json,wave,numpy as np
SR=48000;TL=json.load(open('build/timeline.json'));v=np.load('build/voice.npy');N=int(TL['dur']*SR);v=np.pad(v,(0,max(0,N-len(v))))[:N]
rng=np.random.default_rng(1);L=TL['lines']
f=lambda m:440*2**((m-69)/12)
def env(n,a,d):
    t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)
def pluck(m,d=.35,dur=1.):
    n=int(dur*SR);t=np.arange(n)/SR;w=2*np.pi*f(m)*t
    return (np.sin(w)+.35*np.sin(2*w)*np.exp(-t/.12)+.12*np.sin(4*w)*np.exp(-t/.05))*env(n,.004,d)
def lp(x,k):
    c=np.ones(k)/k;return np.convolve(x,c,'same')
def add(b,x,t,g=1.):
    i=int(t*SR);j=min(len(b),i+len(x))
    if 0<=i<j:b[i:j]+=x[:j-i]*g
# --- BGM: 104bpm, tiến trình IV-V-iii-vi quen thuộc của J-pop
bgm=np.zeros(N);bt=60/104
CH=[(53,[65,69,72,76]),(55,[67,71,74,77]),(52,[64,67,71,74]),(57,[64,69,72,76])]
kick=lambda:(lambda t:np.sin(2*np.pi*(48*t+9*(1-np.exp(-t/.03))))*np.exp(-t/.13))(np.arange(int(.3*SR))/SR)
hat=lambda:np.diff(rng.standard_normal(int(.05*SR)),prepend=0)*env(int(.05*SR),.001,.012)
snare=lambda:lp(rng.standard_normal(int(.16*SR)),4)*env(int(.16*SR),.001,.05)
sc=lambda s:min(l['t0']for l in L if l['s']==s)
quiet=lambda t:sc(6)-.2<=t<sc(7)-.1 or t>L[-1]['t0']-.1   # đoạn đáng sợ + đoạn ngủ: bỏ trống
b=0
while b*bt<TL['dur']:
    t=b*bt;root,ch=CH[(b//4)%4];k=b%4;q=quiet(t)
    if not q:
        if k in(0,2):add(bgm,kick(),t,.5)
        if k in(1,3):add(bgm,snare(),t,.22)
        for h in(0,.5):add(bgm,hat(),t+h*bt,.05)
        add(bgm,pluck(root-12,.3),t,.4)
        for h,n in((0,ch[k]),(.5,ch[(k+2)%4]+12*(k==3))):add(bgm,pluck(n+12,.22),t+h*bt,.15)
        if k in(1,3):
            for n in ch:add(bgm,pluck(n,.12,.4),t,.08)
    elif t<sc(7):
        if k==0:add(bgm,pluck(38,1.2,2.4),t,.5);add(bgm,pluck(44,1.2,2.4),t+bt,.13)
    elif k%2==0:add(bgm,pluck([84,79,76,72][(b//2)%4],.8,1.6),t,.16)
    b+=1
# --- SFX
sfx=np.zeros(N)
def pop(p=1.):
    n=int(.09*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(420*p*t+2600*p*t*t))*env(n,.002,.03)
def whoosh():
    n=int(.35*SR);x=rng.standard_normal(n);return (lp(x,8)-lp(x,40))*np.sin(np.pi*np.arange(n)/n)**2
def don():
    n=int(.7*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(52*t+14*(1-np.exp(-t/.04))))*np.exp(-t/.2)+.35*lp(rng.standard_normal(n),6)*np.exp(-t/.05)
def ding():return pluck(88,.4,1.2)+.7*pluck(93,.5,1.2)
def bad():
    n=int(.45*SR);t=np.arange(n)/SR;return np.sign(np.sin(2*np.pi*(150*t)))*.5*((t<.16)|(t>.21))*np.exp(-t/.6)
def fall():
    n=int(1.3*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(900*t-300*t*t))*env(n,.01,1.)
F={'pop':(pop,.35),'whoosh':(whoosh,.9),'don':(don,.8),'ding':(ding,.22),'bad':(bad,.2),'fall':(fall,.12)}
def S(n,t):g,a=F[n];add(sfx,g(),t,a)
T=[l['t0']for l in L];E=[l['t1']for l in L]
for s in range(2,10):S('whoosh',sc(s)-.18)
for i in range(14):S('pop',T[0]+.25+i*.09)
for n,t in[('don',T[0]+1.75),('don',T[1]+.05),('ding',T[2]+1.6),('bad',T[3]+.05),('ding',T[4]+1.6),('pop',T[6]),('bad',T[7]+1.6),
  ('pop',T[8]),('ding',T[9]+1.3),('don',T[10]),('ding',T[12]),('fall',T[13]+.6),('don',T[13]+2.2),('don',T[14]),('don',T[15]+.1),
  ('fall',T[16]+.6),('don',T[18]+2.),('ding',T[19]+1.),('ding',T[20]+1.2),('ding',T[21]+.1),('ding',T[22]+.1),('bad',T[23]),('pop',T[24])]:S(n,t)
w=np.sqrt(np.maximum(0,lp(v**2,4800)));duck=1-.45*np.clip(w/.08,0,1)
m=v+bgm/abs(bgm).max()*.24*duck+sfx*.55
m=np.tanh(m*1.15);m*=.93/abs(m).max();fo=int(.25*SR);m[-fo:]*=np.linspace(1,0,fo)
with wave.open('build/mix.wav','wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((m*32767).astype(np.int16).tobytes())
print('ok',N/SR)

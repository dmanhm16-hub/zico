"""Original music and sound for the stand-alone films, one style per film. python3 src/solo/score.py <film> <out.wav> <seconds>"""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import numpy as np, synth
name,out,DUR=sys.argv[1],sys.argv[2],float(sys.argv[3]); synth.setup(DUR,sum(map(ord,name)))
from synth import *
from synth import rng as R
sin,pi=np.sin,np.pi; kicks=[]
def K(t,g=.9,h=1): kicks.append(t); put('drum',t,kick(h),g)
def piano(t,m,g=.3,d=2.2,wet=.4,pan=None):
    x=T(d); f=hz(m); y=sum(sin(2*pi*f*h*(1+.0003*h*h)*x+h)*np.exp(-x*(1.1+.55*h+m*.012))/h**1.35 for h in range(1,9) if f*h<15000)+filt(noise(d),[300,2500],'band')*np.exp(-x*90)*.12
    put('lead',t,y*env(d,.003,.15),g,(m-66)/45 if pan is None else pan,wet)
def ep(t,m,g=.25,d=1.8,wet=.4): x=T(d); f=hz(m); put('lead',t,sin(2*pi*f*x+1.3*np.exp(-x*5)*sin(2*pi*f*2*x)+.35*np.exp(-x*18)*sin(2*pi*f*7*x))*np.exp(-x*1.8)*env(d,.004,.2),g,(m-66)/50,wet)
def sq(t,m,d,g=.12,duty=.5,b='lead',vib=0,pan=0): x=T(d); ph=(hz(m)*x+vib*sin(2*pi*6*x)*.02*hz(m)/50)%1; put(b,t,filt(np.where(ph<duty,1.,-1.),9000)*env(d,.002,.02),g,pan)
def tri(t,m,d,g=.3): x=T(d); put('bass',t,(4*np.abs((hz(m)*x)%1-.5)-1)*env(d,.002,.02),g)
def nz(t,d,g=.2,lo=1000,hi=9000,dec=30): put('drum',t,filt(noise(d),[lo,hi],'band')*np.exp(-T(d)*dec),g)
def slide(t,a,b,d,g=.2,shape='sq'): x=T(d); f=hz(a)*(hz(b)/hz(a))**(x/d); p=np.cumsum(f)/SR; put('fx',t,(np.sign(sin(2*pi*p)) if shape=='sq' else sin(2*pi*p))*env(d,.003,.04),g)
def tick(t,g=.3,f=3000,pan=0): put('fx',t,filt(noise(.03),[f*.7,min(f*2,20000)],'band')*np.exp(-T(.03)*220),g,pan,.12)
def strs(t,ms,d,g=.4,cut=1400): wide('mus',t,lambda:pad(ms,d,cut),g,.5)
def chip(t,seq,st,g=.1,duty=.25,b='lead',ln=.9): 
    for i,m in enumerate(seq):
        if m: sq(t+i*st,m,st*ln,g,duty,b)
def pop(t,f0=500,f1=900,g=.4): x=T(.11); put('fx',t,sin(2*pi*np.cumsum(f0+(f1-f0)*x/.11)/SR)*np.exp(-x*28),g,0,.25)
def wind(t,d,g=.2,lo=250,hi=1200): x=T(d); put('fx',t,filt(noise(d),[lo,hi],'band')*env(d,d*.3,d*.3)*(.7+.3*sin(2*pi*x/2.7)),g,0,.3)

def oneline():
    st=.3 # flat section: one stubborn note, with the smallest harmony shifts under it
    for i in range(int(10.6/st)): piano(.4+i*st,64,.15+.05*(i%4==0),1.0,.35,0)
    for t,ms in((.4,[40,47]),(2.8,[40,47]),(5.2,[36,48]),(7.6,[36,48]),(9.4,[40,47])): [piano(t,m,.2,3,.4) for m in ms]
    for t in(4.6,6.0,7.9,8.8): piano(t,76,.10,1.4)
    for i in range(3): piano(10.9+i*.7+.15*i*i,64,.13-.03*i,1.6)
    x=T(1.5); put('fx',12.9,sin(2*pi*987*x)*env(1.5,.01,.1),.05,0,.4) # the flat tone
    wind(11.5,3,.22); put('fx',14.4,whoosh(1.5,3000,200,.75),.5,0,.3); slide(14.4,76,33,1.25,.10,'sin'); put('drum',15.68,boom(2.2,41),.55,0,.6)
    prog=[[45,57,61,64],[42,54,57,61],[38,50,57,62],[40,52,56,59]]; b=.24; t=16.6; n=0
    while t<33.4:
        bar=n//8; c=prog[bar%4]; lv=min(1,bar/5); a=[0,2,3,1,2,3,1,2][n%8]; piano(t,c[a]+12*(1+(n%8 in(2,5))),.15+.08*lv,1.8,.45)
        if n%8==0: piano(t,c[0]-12*(c[0]>41),.32,3,.4); strs(t,[c[0],c[1]+12,c[2],c[3]],8*b+.5,.14+.24*lv,900+1500*lv)
        if n%8==4: piano(t,c[2]-12,.2,2,.3)
        if bar>2 and n%4==0: put('drum',t,filt(kick(.7),260),.35*lv)
        t+=b; n+=1
    for i,(d,m) in enumerate(((17.5,73),(18.5,76),(19.4,81),(20.4,80),(21.4,78),(22.3,85),(23.3,83),(24.3,81),(25.2,76),(26.2,78),(27.1,81),(28.1,85),(29,88),(30,86),(31,85),(32,81))): piano(d,m,.34,2.6,.5); piano(d,m-12,.13,2.2,.5)
    for i in range(22): piano(28.6+i*.11,[81,85,88,93][i%4]+12*(i//12%2),.05+.004*i,.9,.6)
    put('fx',31,whoosh(2.4,300,5000,.6),.22,0,.4)
    for t,c in((33.5,[45,52,57,61,64,69]),(35.4,[42,54,57,61,66])): [piano(t+i*.05,m,.26,4,.6) for i,m in enumerate(c)]; strs(t,c[:4],2.8,.3,1600)
    piano(34.8,76,.25,2.6); piano(36.6,81,.3,2.4,.7)

def game():
    chip(.35,[60,64,67,72,76,79,84],.09,.10,.5); chip(1.3,[72,0,72,76],.12,.07); b=.15 # title jingle
    loop=[64,0,64,67,0,64,62,0,60,0,62,64,0,62,60,0]
    for r in range(int(7.2/(16*b))+1):
        for i,m in enumerate(loop):
            t=2.75+r*16*b+i*b
            if t<9.9: 
                if m: sq(t,m-5*0,b*.8,.055,.5)
                if i%4==0: tri(t,[36,36,41,43][i//4],b*2.6,.22)
                if i%2==0: nz(t,.04,.05,5000,12000,60)
    for k in range(7): t=2.7+(k+.5)*1.05; sq(t,83,.07,.10,.5); sq(t+.07,88,.28,.10,.5); slide(t-.2,58,70,.16,.045)
    for t in(10.0,11.1,11.6,12.1): sq(t,76,.05,.09)
    for i in range(12): tick(9.95+i*.05,.12,2500)
    chip(13,[72,76,79,84,88],.06,.12)
    def die(t): slide(t,72,40,.42,.09); nz(t,.3,.3,200,3000,12); chip(t+.5,[84,91],.07,.07)
    def jump(t): slide(t,55,74,.2,.07)
    for t0,x,js,d in((14.2,104,[164],190),(17.1,206,[],288),(19.1,300,[340],372),(21,392,[434],478)):
        for j in js: jump(t0+(j-6-x)/78)
        n=int((d-x)/78/b)+1
        for i in range(n): tri(t0+i*b,[40,40,43,45][i%4],b*.8,.24); nz(t0+i*b,.05,.09,4000,12000,50); i%4==0 and nz(t0+i*b,.12,.25,60,900,30)
        die(t0+(d-x)/78)
    for i,t in enumerate((22.9,23.35,23.75,24.1,24.45,24.75,25,25.35)): slide(t,74+i,48+i,.2,.08); nz(t,.16,.28,200,4000,22); sq(t+.1,79+i,.08,.07)
    for i in range(6): sq(25.72+i*.13,60+i*2,.1,.10,.5); nz(25.72+i*.13,.08,.2,900,6000,30)
    R0=26.6; mel=[76,0,79,81,0,79,76,79,84,0,83,79,0,81,79,76,77,0,81,84,0,81,77,81,86,0,84,83,0,79,83,86]; bass=[48,48,45,45,41,41,43,43]; end=34.45
    for i in range(int((end-R0)/b)+1):
        t=R0+i*b; m=mel[i%32]; lv=min(1,i/22)
        if m: sq(t,m,b*.9,.10,.25,'lead',.4); lv>.5 and sq(t,m-12,b*.9,.045,.5,'lead',0,.4)
        r=bass[(i//4)%8]; tri(t,r+(12 if i%2 else 0),b*.85,.34); [sq(t+q*b/3,r+24+[0,4,7][q],b/3,.028,.125,'mus',0,-.4) for q in range(3)]
        if i%4==0: K(t,.55)
        if i%4==2: nz(t,.14,.34,900,9000,24)
        nz(t,.04,.07,6000,14000,70)
    for j in(160,274,366,434,482,556,614): jump(R0+(j-6-104)/78)
    tb=R0+(602-104)/78; nz(tb,.7,.6,80,2500,7); slide(tb,60,24,.6,.12); chip(tb+.1,[79,84,88,91,96],.05,.09)
    for x in(214,330,412): chip(R0+(x-104)/78,[84,88,91],.05,.08)
    f=end+.05; chip(f,[72,76,79,84,79,84,88,0,86,0,83,0,84],.11,.13,.5); chip(f,[60,67,64,67,60,67,72,0,71,0,67,0,72],.11,.07); [tri(f+i*.22,m,.2,.3) for i,m in enumerate([48,43,48,43,48,41,43,48])]
    for r in range(2):
        for i in range(16): t=36.4+r*2.4+i*b; m=[72,0,76,79,0,76,72,76,77,0,81,79,0,76,74,72][i]; m and sq(t,m,b*.9,.07,.25); tri(t,[48,55,48,55,53,60,55,59][i//2],b*.9,.24); i%4==0 and K(t,.4); i%4==2 and nz(t,.1,.18,900,9000,30)
    chip(41.2,[79,84,88],.1,.09)

def chat():
    strs(0,[33,40,45],10,.26,320); strs(9,[33,41,45],9,.34,380); strs(17.6,[29,41,48],7,.3,500); wind(0,18,.10,80,400)
    for t in np.arange(4.2,18,1.05): put('drum',t,filt(kick(.8),110),.35+.02*(t-4)); put('drum',t+.2,filt(kick(.7),95),.22+.015*(t-4))
    for t,w in((1,0),(2.3,1),(4,0),(5.9,0),(7.1,0),(8.2,0),(19.2,1),(21.7,0),(23.5,1),(25.9,0),(28.4,1),(35.2,2),(36.4,2),(38,2)):
        if w==1: pop(t,520,1150,.38)
        elif w==0: pop(t,420,260,.42); put('fx',t,filt(noise(.35),150)*env(.35,.01,.2)*np.sign(sin(2*pi*31*T(.35))),.5)
        else: put('fx',t,bell(81,1.2),.10,0,.6); pop(t,600,1000,.25)
    for a,b,n in((9.6,11.4,17),(18.1,19.1,17),(22.7,23.4,16),(27.1,28.3,15)): [tick(a+(b-a)*i/n+R.random()*.02,.34,[1900,2300,2700][i%3],R.uniform(-.3,.3)) for i in range(n)]
    for i in range(16): tick(17.2+i*.047,.22,1500)
    for t,d in((12.05,1),(13.4,.9),(14.4,1.0)): put('fx',t,whoosh(d,400,2600,.3),.2); 
    for i in range(24): tick(12.2+3.2*(i/24)**1.1,.10,4200)
    for t,m in((1.4,57),(4.6,60),(8.4,56),(12.4,57),(14.4,55),(15.6,53)): ep(t,m,.16,3.5,.8); ep(t+.02,m+12,.07,3,.8)
    for t,m in((19.3,60),(20.2,64),(21.9,57),(23.6,65),(24.4,64),(26.1,56),(28.5,72)): ep(t,m,.2,3,.7)
    for t in(29.4,31): [put('fx',t+i*.22,filt(noise(.05),700)*env(.05,.005,.02),.3) for i in range(4)]
    put('fx',29.3,whoosh(3,200,3500,.85),.22,0,.5); put('fx',31.95,bell(76,1.6),.2,-.2,.6); put('fx',32.1,bell(83,1.8),.2,.2,.6); put('drum',32.4,boom(2.4,44),.4,0,.7)
    for t,c,d in((31.9,[41,48,53,57,60],3.4),(35,[43,50,55,59,62],2.6),(37.4,[45,52,57,60,64],2.2),(39.4,[41,48,57,60,65],2),(41,[48,55,60,64,67],2.2)): strs(t,c,d+.5,.5,1900); [ep(t+i*.09,m+12,.15,2.6,.6) for i,m in enumerate(c)]; put('bass',t,bass808(c[0]-12,1.8),.25)
    for i,m in enumerate([72,76,79,81,79,76,84,81,79,76,79,84]): ep(33.3+i*.62,m,.16,1.8,.7)
    for t in(39.4,40.5): put('drum',t,boom(1.4,46),.35,0,.4)

def weeks():
    b=.5 # 120 bpm clock
    t=0
    while t<26: tick(t,.30 if round(t/b)%2==0 else .2,2600 if round(t/b)%2==0 else 1900); t+=b
    put('drum',.12,boom(1.6,44),.6,0,.4); put('fx',.95,whoosh(2.4,300,5200,.8),.3,0,.4)
    for i in range(40): tick(1+2.4*(i/40)**.7,.12,5200,R.uniform(-.8,.8))
    put('drum',3.4,boom(2,40),.7,0,.5)
    for i,(t0,m) in enumerate(((5.2,45),(8,43),(10.1,41),(12,40),(13.9,38))):
        put('drum',t0,boom(1.5,40),.6,0,.4); wide('mus',t0,lambda:pad([m,m+12,m+19],2.6,380+30*i),.45,.4); [tick(t0+1.1*(k/34),.15,3600-60*k,R.uniform(-.7,.7)) for k in range(34)]; put('fx',t0+1.05,filt(noise(1),[1500,7000],'band')*env(1,.2,.6),.07,0,.5)
        for k in range(4): put('bass',t0+k*b/2,pluck(m-12+12*(k%2),.2,700),.35)
    for t0,m in((16,69),(16.5,72),(17,76),(18.5,74)): put('lead',t0,bell(m,2.2),.12,0,.8)
    wide('mus',16,lambda:pad([45,57,60,64],4,900),.42,.5); wide('mus',20,lambda:pad([41,53,57,60],4,520),.36,.5)
    for i in range(12): t=23+i*.25; put('fx',t,filt(noise(.05),[2500,6000],'band')*np.exp(-T(.05)*90),.12+.012*i,.3*(-1)**i); i%2==0 and put('drum',t,filt(kick(.7),180),.2+.03*i)
    x=T(2.2); put('fx',26.3,filt(noise(2.2),2000,'high')*(x/2.2)**2.2,.28,0,.3); slide(26,69,93,1.2,.05,'sin')
    A=28.5; prog=[[45,57,60,64],[41,53,57,60],[48,55,60,64],[43,55,59,62]]; n=0; t=A
    while t<43.6:
        bar=n//8; c=prog[bar%4]; lv=min(1,.45+bar*.2)
        if n%2==0: K(t,.85*lv)
        else: put('drum',t,hat(.09),.26,.1)
        if n%4==2: put('drum',t,filt(noise(.2),[1100,6000],'band')*np.exp(-T(.2)*20),.6*lv,0,.25)
        [put('drum',t+q*b/4,hat(.02),.07,.4) for q in(1,)]; put('bass',t,pluck(c[0]-12,.22,900),.55); put('bass',t+b/4,pluck(c[0],.16,900),.35)
        for q in range(2): put('mus',t+q*b/4,pluck(c[1+(n*2+q)%3]+12,.2,1500+500*bar),.22,.5*(-1)**q,.3)
        if n%8==0: strs(t,c,4*b/2+.3,.32,1300+500*bar); 
        t+=b/2; n+=1
    for d,m in((29,76),(29.75,79),(30.5,81),(31.5,79),(32.5,76),(33.5,84),(34.5,83),(35.5,79),(36.5,81),(37.5,76),(38.5,79),(39.5,84),(40.5,88),(41.5,86),(42.5,84)): put('lead',d,bell(m,1.6),.17,.2,.5); put('lead',d,pluck(m,.4,4000),.16,-.2,.4)
    put('drum',33.6,boom(2.2,40),.8,0,.5); put('drum',43.6,boom(1.4,44),.6,0,.6); put('lead',43.6,bell(81,1.4),.2,0,.8)

def comic():
    def bs(t,m,d=.26,g=.6): x=T(d); f=hz(m); put('bass',t,(sin(2*pi*f*x)+.5*sin(4*pi*f*x)*np.exp(-x*8)+.25*sin(6*pi*f*x)*np.exp(-x*14))*env(d,.004,.05,3)+filt(noise(d),900)*np.exp(-T(d)*90)*.4,g)
    def brass(t,ms,d=.2,g=.4): x=T(d); y=sum(saw(hz(m)*(1-.03*np.exp(-x*40)),d,(-7,5)) for m in ms)/len(ms); put('mus',t,filt(y,2600)*env(d,.015,.05),g,.1,.25)
    def gtr(t,m,d=.35,g=.25): 
        n=int(SR/hz(m)); L=int(SR*d); y=np.zeros(L); y[:n]=noise(n/SR+.001)[:n]
        for a in range(n,L,n): e=min(a+n,L); q=y[a-n:a]; y[a:e]=(.5*(q+np.roll(q,1))*.992)[:e-a]
        x=np.arange(L)/SR; put('lead',t,np.tanh(y*1.5)*(1+.35*sin(2*pi*7*x))*env(L/SR,.001,.06)[:L],g,-.3,.45)
    brass(.05,[52,59,64,68],.5,.7); K(.05,.9); put('drum',.05,snare(),.6); brass(.75,[51,57,63,66],.18,.5); brass(1,[52,59,64,68],.6,.6); put('fx',1.65,whoosh(.4),.4)
    b=.42; walk=[40,43,44,45,47,45,44,43]; t=2; n=0
    while t<9: # office loop, sleepier and sleepier
        m=walk[n%8]; bs(t,m,.36,.55); put('drum',t,filt(noise(.12),[2500,9000],'band')*np.exp(-T(.12)*22),.13); n%2 and put('drum',t,filt(snare(),4500),.22); n%2 and put('drum',t+b*.66,hat(.03),.10); n%8==6 and brass(t,[52,56,62],.12,.18); t+=b; n+=1
    for t in np.arange(2,9,.15): tick(t+R.random()*.04,.10,2300,.2)
    for t in(3.72,5.5,7.75,11.1): put('fx',t,whoosh(.35,500,3500),.28)
    gtr(9.05,64,.9,.3); gtr(9.2,70,1.2,.3); bs(9.05,40,1.2,.5); [bs(9.9+i*.42,40+(i%2)*6,.3,.32) for i in range(10)]
    for t in(11.95,12.55): x=T(.12); put('fx',t,(sin(2*pi*720*x)+.6*sin(2*pi*1190*x))*np.exp(-x*45),.7,.4,.3)
    for i in range(8): put('drum',13.5+i*.13,tom(43+i),.25+.04*i)
    put('fx',14.0,whoosh(.55,200,3000,.85),.5); K(14.6,1.1,1.4); put('drum',14.6,boom(1.4,45),.8,0,.3); put('fx',14.6,rocks(.7),.6,.3); nz(14.6,.4,.7,600,9000,11); brass(14.62,[52,58,64,70],.8,.7)
    t=15.4; b=.2; n=0; riff=[64,64,67,69,0,67,64,62,64,0,70,69,67,64,62,59]
    while t<23.05: # surf chase
        r=[40,40,45,47][(n//8)%4]; bs(t,r+(7 if n%4==2 else 12 if n%4==3 else 0),.17,.55); n%4==0 and K(t,.8); n%4==2 and put('drum',t,snare(),.6,0,.12); n%8==5 and K(t,.6); put('drum',t,hat(.04),.17,.3); m=riff[n%16]; m and gtr(t,m+(5 if (n//8)%4==2 else 0),.3,.30); n%8==7 and brass(t,[r+12,r+16,r+22],.12,.38); 15.4<t<22.2 and put('fx',t+.05,step(),.30); t+=b; n+=1
    for t in(16.75,18.95,20.25,21.65): pop(t,300,700,.35)
    for t in(18.3,21.3): slide(t,55,72,.28,.07,'sin')
    put('fx',22.95,whoosh(1.3,400,7000,.6),.7); put('fx',23.2,filt(noise(.9),[1800,9000],'band')*env(.9,.1,.4)*(.6+.4*sin(2*pi*23*T(.9))),.22)
    b=.24; t=24.15; n=0; ch=[[52,59,64,68],[57,61,64,69],[59,63,66,71],[52,59,64,68]]; mel=[76,0,80,83,0,81,80,76,81,0,85,88,0,85,83,81,83,0,87,90,0,87,83,87,88,0,0,83,80,83,88,0]
    K(24.15,1.1); put('drum',24.15,boom(2,41),.7,0,.4)
    while t<36.6:
        c=ch[(n//8)%4]; r=c[0]-12; bs(t,r+[0,0,12,7][n%4],.2,.55); n%4==0 and K(t,.9); n%4==2 and put('drum',t,snare(),.7,0,.15); put('drum',t,hat(.05),.2,.3); n%8 in(0,3,6) and brass(t,c,.2,.5); m=mel[n%32]; m and gtr(t,m-12,.4,.3); m and brass(t,[m],.2,.22); t+=b; n+=1
    for t in(25.2,27.1,31.6): pop(t,280,620,.4)
    put('fx',30.2,whoosh(.4),.4); K(30.4,1); brass(36.7,[52,59,64,68,76],1,.7); K(36.7,1); put('drum',36.7,snare(),.6,0,.3)

def split():
    b=.4; t=.3; n=0 # waltz: one key, two moods
    prog=[[45,57,60,64],[43,55,59,62],[41,53,57,60],[43,55,59,62]]; prog2=[[48,55,60,64],[43,55,59,62],[45,57,60,64],[41,53,57,60]]
    mel=[(0,76),(2,79),(3,84),(5,83),(6,79),(8,76),(9,74),(12,72),(14,76),(15,81),(17,79),(18,76),(20,74),(21,71)]
    mb=lambda t,m,g=.16:(put('lead',t,bell(m,1.6),g,.25,.55))
    while t<44.5:
        k=n//3; P=prog2 if t<9 or t>27.5 else prog; c=P[k%4]; q=n%3; soft=.7 if 36.5<t<39 else 1
        if q==0: piano(t,c[0]-(12 if c[0]>45 else 0),.26*soft,1.8,.35); strs(t,c,3*b+.35,.17+.10*(t>27.5)+.05*(t>39),900 if t<27 else 1500)
        else: [piano(t,m,.10*soft,.8,.3) for m in c[1:]]
        t+=b; n+=1
    for s in(.3,.3+24*b,.3+48*b,.3+72*b,.3+96*b):
        for o,m in mel:
            t=s+o*b
            if t<44: (mb(t,m) if t<27 or o%3==0 else None); t>4.2 and piano(t,m-(12 if 9.4<t<18.6 else 0),.2+.06*(t>18.6),1.6,.45)
    for t in(4.2,9.4,14,18.6,23.2,27.8,32.4): put('fx',t-.1,whoosh(.6,400,3000),.22); [tick(t+i*.05,.16,2800) for i in range(10)]; put('fx',t+.5,bell(88,.8),.05,0,.6)
    put('fx',7.2,filt(sin(2*pi*(170*T(.7)+10*sin(2*pi*3*T(.7))))*(.5+.5*np.sign(sin(2*pi*29*T(.7)))),[200,2200],'band')*env(.7,.1,.3),.10,-.2,.4)
    x=T(4.6); put('fx',9.4,filt(noise(4.6),[1800,9000],'band')*env(4.6,.4,.5),.10,0,.2); put('drum',11,thunder(2.4,.3),.2,0,.4)
    put('fx',18.9,bell(91,.6),.10,.4,.4); put('fx',19.05,bell(95,.7),.10,.4,.4); put('fx',23.2,filt(noise(4.6),[200,1800],'band')*env(4.6,.8,.8)*(.5+.5*sin(2*pi*x/3.2)**2),.14,0,.3)
    for i in range(14): put('drum',27.9+i*.33,filt(noise(.09),[900,4500],'band')*np.exp(-T(.09)*45),.13,R.uniform(-.5,.5),.3) # clapping along
    for t in(33.6,36.8,39): pop(t,380,560,.22)
    put('drum',42.1,boom(2,42),.35,0,.6); [piano(43.5+i*.06,m,.24,3.2,.6) for i,m in enumerate([36,48,55,64,72,76])]; mb(44.3,84,.2); mb(44.8,88,.16)
def type():
    def stab(t,ms,d=.16,g=.5): wide('mus',t,lambda:supersaw(ms,d,3800),g,.2)
    def clap(t,g=.6): [put('drum',t+o,filt(noise(.14),[1000,6500],'band')*np.exp(-T(.14)*32),g*(1 if o>.02 else .5),0,.2) for o in(0,.012,.026)]
    def tomhit(t,m,g=.6): put('drum',t,tom(m),g)
    # 1 fall
    for t in(.05,.3,.5): K(t,.9); tick(t,.4,2000)
    put('drum',.75,boom(1.2,44),.8,0,.3); stab(.75,[40,52,55],.3)
    for i,t in enumerate((1.55,1.75,2.0,2.25,2.6)): slide(t,64-i*2,36,.5,.10,'sin'); nz(t+.55,.2,.5,80,1600,16); tomhit(t+.55,40-i,.8)
    pop(3.2,400,240,.3)
    # 2 laugh: accelerating HA chatter
    for t in(4.02,4.25,4.5): K(t); clap(t,.5); stab(t,[43,55,58],.12)
    t=5; st=.25
    while t<6.9: f=R.uniform(250,700); x=T(.09); put('fx',t,filt(np.sign(sin(2*pi*f*x*(1-x*2))),[500,2600],'band')*np.exp(-x*22),.35,R.uniform(-.8,.8),.2); t+=st; st=max(.035,st*.93)
    put('fx',5,filt(noise(1.9),1500,'high')*(T(1.9)/1.9)**2.5,.25); K(6.92,1.2,1.4)
    # 3 too late: ticking
    for i in range(12): tick(7.62+i*.23*(1-.018*i),.5,[2600,1800][i%2])
    for t in(7.62,7.85,8.1,8.35): K(t,.8); stab(t,[41,53,56],.1,.4)
    bp=T(2); put('bass',8.4,np.tanh(3*sin(2*pi*34*bp))*env(2,.2,.2),.3)
    # 4 spiral
    for i in range(26): t=10.4+3.05*(1-(1-i/26)**1.6)*1.0; K(t,.5+.018*i); tick(t+.03,.3,3000+80*i)
    x=T(3.05); put('fx',10.4,filt(saw(1,3.05)*0+np.sign(sin(2*pi*np.cumsum(70*2**(x*1.15))/SR)),1800)*(x/3.05)**1.2*env(3.05,.02,.02),.35,0,.3); put('fx',10.4,filt(noise(3.05),1200,'high')*(x/3.05)**2,.3)
    # 5 scared -> sacred: silence, then a chord
    for t in(13.75,14.35,14.95): put('drum',t,filt(kick(.8),110),.6); put('drum',t+.18,filt(kick(.7),95),.4)
    put('fx',15.0,whoosh(1,300,4000,.8),.4); put('drum',15.95,boom(1.8,46),.7,0,.5); wide('mus',15.95,lambda:choir([57,61,64,69],1.7),.7,.6); wide('mus',15.95,lambda:pad([45,57,64],1.7,2200),.4,.4)
    # 6 nowhere
    K(17.42); stab(17.42,[40,52,59],.2); put('fx',18.4,whoosh(1,200,5000,.75),.5); K(19.35,1.1); wide('mus',19.3,lambda:pad([52,59,64,68],1.6,2600),.5,.4); put('lead',19.4,bell(88,1.4),.2,0,.6)
    # 7 don't -> do
    K(20.83,1.1); clap(20.83); 
    for i,t in enumerate((21.8,21.96,22.12)): slide(t,60,30,.5,.1,'sin'); 
    K(22.7,.9); K(23.15,1.2,1.4); put('drum',23.15,boom(1,48),.8); stab(23.15,[45,57,61,64],.7,.8); clap(23.15)
    # 8 fly: full groove
    for t in(24.22,24.45,24.7): K(t,.8); tick(t,.4,2000)
    slide(25.5,64,30,.5,.1,'sin'); [pop(25.75+i*.08,300+i*60,600+i*110,.25) for i in range(8)]
    b=.25; prog=[[45,57,61,64],[52,59,64,68],[42,57,61,66],[50,57,62,66]]; mel=[81,0,85,88,0,85,81,0,80,0,83,88,0,83,80,0,78,0,81,85,0,81,85,0,86,0,85,81,0,85,88,93]
    for n in range(28):
        t=26.4+n*b; c=prog[(n//8)%4]; 
        if t>32.9: break
        if n%4==0: K(t,1)
        if n%4==2: clap(t,.7)
        put('drum',t+b/2,hat(.06),.2,.2); put('bass',t,pluck(c[0]-12+(12 if n%2 else 0),.24,1000),.6); n%8==0 and wide('mus',t,lambda:supersaw(c,8*b,2600),.42,.3); m=mel[n%32]; m and put('lead',t,pluck(m,.3,5200),.32,.1,.4); m and put('lead',t,bell(m,1),.12,-.2,.5)
    put('fx',27.4,whoosh(1.8,400,7000,.8),.5,0,.3); [K(t,1.1) for t in(29.22,29.72,30.22,31.12)]; put('drum',32.4,boom(1,44),.6,0,.5)

def manual():
    def mar(t,m,g=.3): x=T(.45); put('lead',t,sin(2*pi*hz(m)*x)*np.exp(-x*10)+.35*sin(2*pi*hz(m)*3.95*x)*np.exp(-x*28),g,(m-72)/40,.25)
    def piz(t,m,g=.4): put('bass',t,pluck(m,.35,1100),g)
    def whis(t,m,d,g=.12): x=T(d); put('lead',t,sin(2*pi*np.cumsum(hz(m)*(1+.006*sin(2*pi*5.6*x))*(1-.04*np.exp(-x*30)))/SR)*env(d,.04,.08)+filt(noise(d),[2500,6000],'band')*env(d,.04,.08)*.03,g,.1,.5)
    b=.26; prog=[[48,64,67],[45,64,69],[53,65,69],[55,65,71]]; tune=[72,0,76,79,0,76,72,0,74,76,74,0,69,0,72,0,77,0,81,77,0,72,77,0,79,77,76,0,74,0,71,0]; wt=[(0,84,3),(3,83,1),(4,81,2),(6,79,2),(8,81,4),(12,76,3),(16,81,3),(19,84,1),(20,83,4),(24,79,3),(28,83,4)]
    brk=[(21.9,1.0),(23.1,1.0),(24.3,1.0)]; t=.3; n=0
    while t<43:
        c=prog[(n//8)%4]; quiet=12.6<t<16.4; hush=any(a<=t<a+d for a,d in brk)
        if not hush:
            n%4==0 and piz(t,c[0]-(12 if c[0]>50 else 0)); n%4==2 and piz(t,c[0]+(7 if c[0]<50 else -5),.3)
            n%2==1 and not quiet and [mar(t,m,.12) for m in c[1:]]
            m=tune[n%32]; m and mar(t,m,.32 if not quiet else .14); t>16.6 and m and mar(t,m+12,.10)
            t>17 and (n%4==0 and K(t,.45),n%4==2 and put('drum',t,filt(noise(.09),[1800,8000],'band')*np.exp(-T(.09)*45),.35),put('drum',t,hat(.02),.08))
            if t>25.9 and n%32==0: [whis(t+o*b,m,d*b) for o,m,d in wt if t+(o+d)*b<43]
        t+=b; n+=1
    for i in range(4): pop(3.75+i*.75,300+80*i,620+80*i,.4)
    for t in(5.4,14.9,): [put('fx',t+o,filt(noise(.16),[900,5000],'band')*env(.16,.02,.05),.35) for o in(0,.19)]
    pop(9.3,300,700,.4); [tick(12.9+i*.25,.25,4000) for i in range(9)]
    for t in(17.2,27): [put('fx',t+o,filt(noise(d),[900,5000],'band')*env(d,.02,.05),.3) for o,d in((0,.1),(.14,.22))]
    for i in range(6): t=17.05+i*.45; nz(t,.12,.4,200,2600,26); tick(t,.5,1300)
    for i in range(14): put('fx',18.7+i*.13,filt(noise(.06),[1500,3500],'band')*env(.06,.01,.02)*np.sign(sin(2*pi*90*T(.06))),.25,.3)
    for a,_ in brk: nz(a,.35,.7,150,5000,10); [nz(a+.05+i*.07,.1,.3,300,3500,30) or tick(a+i*.08,.4,1200+300*i,R.uniform(-.6,.6)) for i in range(7)]; slide(a+.4,64,52,.35,.08,'sin')
    for i in range(3): put('fx',21.55+i*1.2-.22,whoosh(.4,400,2500),.2)
    for t in(31.6,32.3,33): put('drum',t,filt(kick(.7),140),.5); put('drum',t+.16,filt(kick(.6),120),.35)
    x=T(3.8); f=np.interp(x,[0,2,3.8],[30,62,95]); put('fx',34.8,filt(np.sign(sin(2*pi*np.cumsum(f)/SR)),900)*env(3.8,.3,1.2)*np.interp(x,[0,2,2.6,3.8],[.4,.8,1,.1]),.16,.2,.2)
    nz(36.7,.35,.8,200,7000,12); put('drum',36.7,boom(1,50),.5); put('fx',36.6,whoosh(1.4,300,5000,.4),.45)
    for i in range(5): put('fx',37+i*.12,bell(88+i*3,.4),.08,R.uniform(-.5,.5),.4)
    x=T(3.2); put('fx',40.4,filt(np.sign(sin(2*pi*np.cumsum(70+8*sin(2*pi*.6*x))/SR)),700)*env(3.2,.6,.6),.05); [mar(43.05+i*.09,m,.35) for i,m in enumerate((72,76,79,84,88))]

def silent():
    def hp(t,m,g=.3,d=.7): x=T(d); f=hz(m); put('lead',t,filt(sum((sin(2*pi*f*h*(1+c)*x)*np.exp(-x*(3+.9*h)))/h**1.1 for h in range(1,7) for c in(-.0035,.0035)),[180,5200],'band')*env(d,.002,.08),g,(m-66)/60,.18)
    def rag(a,z,b,g=1,key=0,mel=None,mi=0):
        P=[(48,[60,64,67]),(48,[60,64,67]),(43,[59,62,65]),(48,[60,64,67]),(45,[60,64,69]),(50,[60,62,66]),(43,[59,62,65]),(48,[60,64,67])]
        M=mel or [76,0,79,76,84,0,79,0,76,0,79,76,84,0,79,0,77,0,81,77,83,0,81,0,79,76,72,76,79,0,0,0,81,0,84,81,88,0,84,0,86,0,84,81,78,0,81,0,79,0,83,86,83,0,79,77,76,79,84,0,72,0,0,0]
        n=0; t=a
        while t<z-.02:
            r,c=P[(n//8)%8]; q=n%4; 
            if mi: c=[x-(1 if x%12==4 else 0) for x in c]
            if q==0: hp(t,r+key-12,.3*g); hp(t,r+key,.2*g)
            if q==2: [hp(t,x+key,.13*g,.3) for x in c]
            m=M[n%64]; m and (hp(t+R.random()*.006,m+key,.28*g),hp(t,m+key-12,.12*g)); t+=b/2; n+=1
    rag(.25,11.2,.31)
    for i,m in enumerate((60,63,66,69)): hp(6.1+i*.18,m,.25); hp(6.1+i*.18,m+12,.2)
    # the dance she offers, and the sour ending
    W=[(48,[60,64,67]),(43,[59,62,65]),(45,[60,64,69]),(43,[59,62,65])]; mel=[(0,84,2),(2,83,1),(3,86,2),(5,83,1),(6,81,2),(8,84,1)]
    for n in range(9): t=11.7+n*.29; r,c=W[n//3]; n%3==0 and hp(t,r-12,.25); n%3 and [hp(t,x,.1,.3) for x in c]
    for o,m,_ in mel: hp(11.7+o*.29,m,.3,1.1)
    for i,m in enumerate((68,67,66,65)): hp(14.45+i*.42,m,.3,.6); hp(14.45+i*.42,m-3,.2,.6)
    [hp(16.9+i*.24,m,.22) for i,m in enumerate((60,64,67,72,67,64,60))]
    # suspense tremolo, whistle, crash
    for i in range(34): t=19+i*.095; hp(t,(45 if i%2 else 51)+i//12,.12+.004*i,.25)
    slide(21.55,91,55,.72,.13,'sin')
    put('drum',22.3,boom(1.4,45),1,0,.3); nz(22.3,.8,.9,120,7000,6); put('fx',22.3,rocks(.9),.7); [hp(22.3+R.random()*.35,int(R.integers(30,96)),.22,1.8) for _ in range(38)]
    for i in range(6): tick(22.9+i*.16,.4,1500+300*i,R.uniform(-.6,.6))
    [hp(23.6+i*.13,m,.22) for i,m in enumerate((72,74,76,77,79,81,83,84))]; hp(24.95,48,.3); hp(24.95,55,.2)
    for i,m in enumerate((67,66,65,60)): hp(25.75+i*.38,m,.28,.9); hp(25.75+i*.38,m-12,.2,.9)
    [hp(28+i*.3,m,.25) for i,m in enumerate((60,64,62,67,71))]; [hp(29.55,m,.22,.5) for m in(55,59,62,65,71)]
    rag(30,40.7,.27,1.15,0); x=T(10.4); put('fx',30.1,filt(np.sign(sin(2*pi*np.cumsum(58+10*np.exp(-((x-7)/1)**2))/SR)),700)*env(10.4,.8,.4),.05); put('fx',36.2,whoosh(2.1,300,3800),.35)
    for n in range(40): t=30+n*.27; n%2==0 and put('drum',t,filt(kick(.8),220),.4); n%2 and put('drum',t,filt(snare(),5000),.22)
    for t in(30.9,38.4): [hp(t+i*.05,72+[0,4,7,12,16,19,24][i],.16) for i in range(7)]
    [hp(40.95+i*.25,m,.27) for i,m in enumerate((67,69,71,72))]; [(hp(42.8,m,.2,1.6)) for m in(48,60,64,67,72)]; [hp(43.35,m,.2,.4) for m in(43,59,65)]; [hp(43.75,m,.24,1.2) for m in(36,48,60,64,67,72,84)]
    x=T(DUR); put('fx',0,filt(noise(DUR),[900,5000],'band')*.012+(R.random(len(x))>.9996).astype(float)*.35,1) # needle crackle

def shadow():
    def kal(t,m,g=.3,d=1.7): x=T(d); f=hz(m); put('lead',t,sin(2*pi*f*x)*np.exp(-x*3.4)+.22*sin(2*pi*f*5.4*x)*np.exp(-x*16)+filt(noise(d),[800,3000],'band')*np.exp(-x*160)*.2,g,(m-70)/35,.5)
    def flu(t,m,d,g=.2): x=T(d); put('lead',t,(sin(2*pi*hz(m)*x+.3*sin(2*pi*5.2*x)*np.minimum(1,x*3))+.2*sin(4*pi*hz(m)*x)+filt(noise(d),[1200,5000],'band')*.05)*env(d,.07,.14),g,.1,.7)
    def frame(t,g=.4): put('drum',t,filt(kick(.8),190),g,0,.3)
    b=.3; pat=[57,64,69,72,71,69,64,67]; pat2=[53,60,65,69,72,69,65,60]; t=.6; n=0
    while t<31.5:
        cold=13.8<t<16.6; spr=16.6<t<19.4; P=pat2 if (n//8)%4==2 else [x-2 for x in pat] if (n//8)%4==3 else pat
        if cold: n%2==0 and kal(t,P[n%8]+24,.13,2.2)
        else: kal(t,P[n%8]+(12 if spr else 0),.22+.05*(n%8==0)); n%8==0 and kal(t,P[0]-12,.25,2.4)
        if n%8 in(0,5) and not cold: frame(t,.35)
        t+=b; n+=1
    strs(.3,[45,52,57],10,.16,500); strs(10,[41,48,57],4.2,.22,480); strs(13.8,[45,52,60,64],3,.2,900); strs(16.7,[48,55,60,64],5,.22,900); strs(21.8,[45,52,57,60],9.6,.2,600)
    for t0,m,d in((2.8,76,.9),(3.8,74,.5),(4.4,72,1.1),(10,69,.7),(10.8,68,.7),(11.6,69,1.5),(17,79,.5),(17.5,81,.5),(18,84,1.2),(26.8,76,.6),(27.5,72,1.1),(29.2,74,.5),(29.8,81,1.5)): flu(t0,m,d,.15)
    for i in range(6): frame(5.1+i*.28,.35)
    for i in range(3): put('fx',6.9+i*.2,bell(96+i,.3),.06,.2,.4)
    put('fx',7.5,filt(sin(2*pi*(260*T(.9)+12*sin(2*pi*3*T(.9))))*(.5+.5*np.sign(sin(2*pi*33*T(.9)))),[250,2600],'band')*env(.9,.1,.3),.13,.2,.6)
    wind(13.5,3.4,.4,500,2600); wind(9.8,4,.14,300,1400)
    for i in range(9): put('fx',22.1+i*.07,filt(noise(.05),[500,2500],'band')*env(.05,.01,.02),.2,.5-.03*i)
    for t in(23,26.6,29): [put('fx',t+i*.09,sin(2*pi*np.cumsum(3200+900*sin(2*pi*14*T(.08)+i))/SR)*env(.08,.01,.03),.05,.5,.6) for i in range(3)]
    # the fall
    for i in range(7): frame(31.8+i*.24,.3+.05*i)
    put('fx',33.3,whoosh(5.6,200,3800,.9),.5,0,.3); x=T(5.5); put('bass',33.4,sin(2*pi*np.cumsum(110*2**(-x/2.6))/SR)*env(5.5,.05,.3),.3)
    for i in range(34): t=33.45+i*.155; kal(t,[88,84,81,79,76,72,69,67,64,60][i%10]-(i//10)*2,.20,.8)
    for i in range(18): frame(33.4+i*.3,.3+.02*i); 
    # flight
    put('drum',38.9,boom(2.6,42),.8,0,.6); b=.25; prog=[[48,60,64,67],[43,59,62,67],[45,60,64,69],[41,60,65,69]]; t=38.95; n=0
    while t<50.4:
        c=prog[(n//8)%4]; kal(t,[c[1],c[2],c[3],c[1]+12,c[3],c[2],c[1]+12,c[2]+12][n%8]+12,.2); n%8==0 and (strs(t,c,8*b+.5,.34,1800),kal(t,c[0],.35,2.4),wide('mus',t,lambda:choir([x+12 for x in c[1:]],8*b+.3),.22,.6)); n%8 in(0,3,6) and frame(t,.6); n%4==2 and put('drum',t,filt(noise(.1),[2500,8000],'band')*np.exp(-T(.1)*40),.16,.3)
        t+=b; n+=1
    for t0,m,d in((39.2,84,1.3),(40.6,83,.5),(41.2,79,1.4),(42.9,81,.9),(43.9,84,.5),(44.5,88,1.4),(46.2,86,.6),(46.9,84,.6),(47.6,79,1.6),(49.4,84,2)): flu(t0,m,d,.2)
    kal(50.6,72,.3,2); kal(50.7,76,.25,2); kal(50.8,79,.25,2)
hash_=lambda n:float(np.sin(n*127.1)*43758.5%1)
def pov():
    def drip(t,g=.12): slide(t,84,96,.05,g,'sin')
    def heart(t,g): put('drum',t,filt(kick(.8),110),g); put('drum',t+.2,filt(kick(.7),90),g*.65)
    def seagull(t,g=.05): x=T(.5); put('fx',t,sin(2*pi*np.cumsum(1500+500*sin(2*pi*3*x+1)*np.exp(-x*3))/SR+1.4*sin(2*pi*620*x))*env(.5,.05,.25),g,R.uniform(-.8,.8),.7)
    def steps(a,b,p0,p1,g=.35): # one metallic hand per two rungs
        for i in range(int(p0),int(p1)): t=a+(b-a)*(i-p0)/(p1-p0); x=T(.35); put('fx',t,sum(sin(2*pi*f*x)*np.exp(-x*k) for f,k in((410+30*(i%2),16),(1130,28),(2350,45)))*.5+filt(noise(.35),[800,4000],'band')*np.exp(-x*60)*.6,g*.5,.4*(-1)**i,.25)
    def pool(a,d,g): x=T(d); y=filt(noise(d),[500,2400],'band')*(.6+.4*sin(2*pi*.31*x))*env(d,.4,.4); put('fx',a,y,g,0,.3)
    pool(0,33.7,.05); [seagull(t) for t in(2.2,2.8,9.9,13.2,13.7,25.6,30.4)]
    steps(.1,9.2,2.6,19.6); steps(9.3,10.4,20,23)
    prog=[[57,64,69],[53,60,69],[50,57,65],[52,59,64]] # small nervous plucks that climb with the ladder
    for i in range(36): t=.2+i*.29; m=prog[(i//8)%4][[0,1,2,1][i%4]]+12*(i//18); put('lead',t,pluck(m,.35,2600),.22,.2*(-1)**i,.4)
    for i in range(5): put('drum',11.1+i*.98,filt(kick(.5),160),.35)
    x=T(1); put('fx',12.4,filt(sin(2*pi*np.cumsum(90+16*sin(2*pi*6*x))/SR)*np.exp(-x*3),600),.2)
    strs(10.6,[57,58],5.6,.10,700); strs(16,[45,57,58,64],6.6,.14,800); strs(27.2,[45,52,57,64],4.4,.16,900)
    t=11
    while t<33.2: g=np.interp(t,[11,17,22.5,23,26.8,30,33],[.25,.8,.7,.15,.2,.75,.95]); heart(t,g); t+=float(np.interp(t,[11,22,27,33],[.9,.7,.8,1.0]))
    for i,t in enumerate((23.5,23.72,23.94,24.16,24.6,24.82,25.04,25.26)): tick(t,.25,900) # the kid's foot
    put('fx',22.7,whoosh(.5,400,2500),.25); pop(23.4,300,700,.4)
    for a in(28,30): put('fx',a,filt(noise(1.5),[400,1900],'band')*env(1.5,.7,.5),.22,0,.1)
    put('fx',33.0,filt(noise(.5),[500,2400],'band')*env(.5,.3,.1),.25); slide(33.55,40,52,.25,.3,'sin'); x=T(1.1); put('fx',33.62,filt(sin(2*pi*(70+30*np.exp(-x*3))*x+2*sin(2*pi*13*x))*np.exp(-x*4),500),.4)
    put('fx',33.7,whoosh(1.6,200,6500,.97),.65)
    nz(35.25,1.4,.6,90,9000,4); put('drum',35.25,boom(2,40),.55); x=T(4.8); put('fx',35.4,filt(noise(4.8),260)*env(4.8,.02,.6)*1.6,.35)
    for i in range(70): t=35.4+4.6*(i/70)**1.7; f=R.uniform(180,700); x=T(.09); put('fx',t,sin(2*pi*np.cumsum(f*(1+2.2*x/.09))/SR)*env(.09,.01,.04),.13*(1-i/110),R.uniform(-.8,.8),.4)
    wide('mus',35.9,lambda:pad([45,57,64,68,71],4.6,1100),.4,.6); wide('mus',36.6,lambda:choir([64,68,71,76],3.8),.28,.7); [put('lead',36.8+i*.55,filt(bell(m,2.6),1800),.22,0,.8) for i,m in enumerate((76,80,83,88,92))]
    nz(40.2,.9,.8,300,11000,6); put('fx',40.25,filt(noise(.45),[700,4200],'band')*env(.45,.05,.2),.4); pool(40.2,8.3,.07); [drip(40.9+i*.21*(1+.2*hash_(i)),.1) for i in range(9)]
    b=.25; P=[[57,64,69,73],[50,62,66,69],[52,64,68,71],[54,61,66,69]] # bright payoff
    for i in range(int(8/b)):
        t=40.35+i*b; c=P[(i//8)%4]; put('lead',t,pluck(c[[0,2,1,3,2,1,3,2][i%8]]+12,.45,5200),.34,.3*(-1)**i,.4); i%8==0 and (strs(t,c,2.1,.4,2200),put('bass',t,pluck(c[0]-12,1.4,900),.8)); 
        if t>41.4: i%4==0 and K(t,.9); i%4==2 and put('drum',t,snare(),.4,0,.2); put('drum',t+b/2,hat(.04),.18)
    seagull(42); steps(44.4,48.4,2.6,19,.4)

def wild():
    def marim(t,m,g=.25,p=0): x=T(.6); put('lead',t,(sin(2*pi*hz(m)*x)*np.exp(-x*8)+.3*sin(2*pi*hz(m)*4*x)*np.exp(-x*26)),g,p,.35)
    def flute(t,m,d,g=.14): x=T(d); put('lead',t,(sin(2*pi*hz(m)*x+.35*sin(2*pi*5*x)*np.minimum(1,x*2.5))+.25*sin(4*pi*hz(m)*x)+filt(noise(d),[1500,5000],'band')*.08)*env(d,.08,.18),g,-.15,.7)
    def djem(t,m,g=.5): x=T(.4); put('drum',t,sin(2*pi*np.cumsum(hz(m)*(1+.6*np.exp(-x*50)))/SR)*np.exp(-x*12)+filt(noise(.4),[600,3500],'band')*np.exp(-x*70)*.4,g,R.uniform(-.4,.4),.3)
    def shak(t,g=.12): put('drum',t,filt(noise(.07),[4000,11000],'band')*env(.07,.02,.04),g,.4)
    x=T(DUR); put('fx',0,(filt(noise(DUR),[4200,5200],'band')*(.5+.5*np.sign(sin(2*pi*11*x)))*(.6+.4*sin(2*pi*.13*x))),.035); wind(0,DUR,.10,200,900) # crickets, warm wind
    for t in(1.2,3.6,8.2,14.1,19.4): [put('fx',t+i*.13,sin(2*pi*np.cumsum(2400-500*T(.1)/.1)/SR)*env(.1,.01,.05),.05,.6,.6) for i in range(3)]
    strs(.2,[43,50,55,59],4.6,.3,900); flute(.8,79,.9); flute(1.8,74,.6); flute(2.5,76,1.6)
    for a,z,g in((0,4.6,.05),(20.9,23,.07)): # typing
        t=a+.3
        while t<z: tick(t,g*2.4,2600,R.uniform(-.8,.8)); t+=R.uniform(.04,.13)
    prog=[[55,59,62],[52,55,59],[48,55,60],[50,57,62]]; b=.29; t=4.6; n=0
    while t<20.7:
        if not 15.2<t<16.6: 
            c=prog[(n//8)%4]; n%8 in(0,3,6) and marim(t,c[0],.3,-.2); n%8 in(1,4,7) and marim(t,c[n%3]+12,.17,.3); n%2 and shak(t); n%4==0 and t<10 and djem(t,43,.4)
        if t<10: [tick(t+j*.11,.10,400,R.uniform(-.7,.7)) for j in range(2)]
        t+=b; n+=1
    for o,m,d in((5.2,74,.5),(5.8,71,.9),(7.8,69,.5),(8.4,67,1)): flute(o,m,d,.12)
    for i in range(7): t=10.4+i*.7; [slide(t+j*.07,48+j*3,56+j*3,.06,.10,'sin') for j in range(3)] # water cooler
    x=T(.8); put('fx',18.9,filt(sin(2*pi*(180*x+6*sin(2*pi*2*x)))*(.5+.5*np.sign(sin(2*pi*27*x))),[200,1800],'band')*env(.8,.1,.2),.10,0,.5)
    strs(20.9,[43,50],8.2,.2,600); strs(23,[55,62,67],6,.18,900); flute(23.1,74,1.8,.12); put('fx',26.55,filt(noise(.35),[250,1200],'band')*env(.35,.03,.1),.35)
    for i in range(8): djem(26.4+i*.36,43 if i%2==0 else 50,.2+.03*i)
    for i,m in enumerate((67,71,74,79)): marim(27+i*.14,m,.22)
    for i in range(16): djem(29.3+i*.2,[43,50,55,50][i%4],.25+.02*i); 
    x=T(.8); put('fx',30.6,filt(sin(2*pi*(150*x+9*sin(2*pi*2.4*x)))*(.5+.5*np.sign(sin(2*pi*31*x))),[200,2200],'band')*env(.8,.1,.2),.16,0,.5); strs(29.3,[43,50,57,62],4.4,.3,1100); put('fx',32.2,whoosh(1.4,300,6000,.95),.5)
    put('drum',33.6,boom(1.8,44),.8,0,.4); b=.25; t=33.6; n=0; R4=[[43,59,62,67],[48,60,64,67],[52,59,64,67],[50,57,62,66]]
    while t<50:
        far=t>42.2; g=.55 if far else 1; c=R4[(n//8)%4]; n%8==0 and (strs(t,[x for x in c],2.1,.42*g+.08,2000),wide('mus',t,lambda:choir([x+12 for x in c[1:]],2.1),.30*g+.05,.6),put('bass',t,pluck(c[0]-12,1.3,800),.8*g)); marim(t,c[[1,3,2,3,1,2,3,2][n%8]]+12,.20*g,.3*(-1)**n)
        n%8 in(0,3,6) and djem(t,38,.8*g); n%8 in(2,5,7) and djem(t,50,.5*g); shak(t+b/2,.16*g); not far and (djem(t+b/2,57,.22),n%4==2 and put('drum',t,snare(),.2,0,.3))
        t+=b; n+=1
    for o,m,d in((34.1,79,.9),(35.1,83,.4),(35.6,86,1.4),(37.4,84,.6),(38.1,83,.6),(38.8,79,1.2),(40.2,81,.6),(40.9,83,1.2),(43.2,79,1.2),(45.7,83,.5),(46.3,86,1.6),(48.4,91,1.8)): flute(o,m,d,.17)
    pop(45.5,300,800,.35); put('fx',46.3,whoosh(1.2,300,3500,.4),.3)

def zoom():
    from bisect import bisect
    Z=[(0,-.98),(2.4,-.93),(4.6,.22),(6.4,.42),(8.4,1.5),(10,1.72),(12.4,3.9),(14,4.2),(16.2,7.02),(18.6,7.3),(20.2,9),(21.8,9.25),(24,12.85),(26,13.3),(29,20.9),(31.4,21.25),(33.2,21.9),(34,21.9),(37.6,.5),(47,3)]
    for i in range(3): put('fx',.05+i*1.6,filt(np.sign(sin(2*pi*152*T(.32))),500)*env(.32,.01,.03),.28,0,.05) # the phone buzzes on the desk
    x=T(DUR); z=np.interp(x,[a for a,_ in Z],[b for _,b in Z]); v=np.abs(np.gradient(z)*SR); v=np.convolve(v[::480],np.ones(40)/40,'same'); v=np.interp(x,np.arange(len(v))*480/SR,v) # speed of the camera
    for j,m in enumerate((33,40,45,52,57,64)): # drones enter as the view widens
        lvl=np.clip((z-j*2.6+1)/3,0,1)*(x<37); put('mus',0,filt(sin(2*pi*hz(m)*x)+sin(2*pi*hz(m)*1.004*x)+.3*np.sign(sin(2*pi*hz(m)*.998*x)),900)*lvl,.055,(-1)**j*.4,.5)
    put('fx',0,filt(noise(DUR),[300,3500],'band')*np.clip(v/5,0,1),.38,0,.4)
    ladder=[57,60,64,67,69,72,76,79,81,84,88,91,93,96]
    p=None
    for t in np.arange(2.4,34,.01): # one bell for each power of ten passed
        q=int(np.floor(np.interp(t,[a for a,_ in Z],[b for _,b in Z])))
        if p is not None and q!=p: put('lead',t,bell(ladder[min(13,max(0,(q+1)*13//23))],2.2),.20,R.uniform(-.6,.6),.7); K(t,.35)
        p=q
    for a,c in((4.2,[57,64,69]),(8,[53,60,69]),(12,[50,57,65]),(15.9,[48,55,64,67]),(20,[52,59,67]),(23.9,[45,52,60])): wide('mus',a,lambda:pad(c,3.4,1500),.32,.5)
    wide('mus',28.8,lambda:choir([57,64,69,76],5),.5,.8); wide('mus',28.8,lambda:pad([33,45,52,59],5.2,900),.4,.5)
    put('fx',34,whoosh(3.6,6000,250,.9),.8,0,.3); y=T(3.6); put('fx',34,filt(sin(2*pi*np.cumsum(hz(96)*2**(-y*1.4))/SR)*env(3.6,.3,.05),4000),.16,0,.5); put('drum',37.6,boom(1.5,46),.8,0,.3)
    b=.25; P=[[57,64,69,72],[53,60,65,69],[48,60,64,67],[55,62,67,71]] # a light walking groove for the way out
    for i in range(int(8.6/b)):
        t=38.1+i*b; c=P[(i//8)%4]; put('lead',t,pluck(c[[0,2,3,1,2,3,1,2][i%8]]+12,.4,4500),.34,.3*(-1)**i,.4); i%8==0 and (strs(t,c,2.1,.4,1900),); i%8 in(0,3,4,6) and put('bass',t,pluck(c[0]-12,.4,900),.7); i%4==0 and K(t,.85); i%4==2 and put('drum',t,snare(),.32,0,.2); i%2 and put('drum',t,hat(.04),.2); i%2==0 and tick(t,.35,700)
    for i,(t,m) in enumerate(((40.1,76),(40.6,81),(41.1,84),(42.1,83),(42.6,81),(43.1,76),(44.1,79),(44.6,83),(45.1,86),(46.1,88))): put('lead',t,bell(m,1.6),.22,0,.6)

def collage():
    def paper(t,g=.8): put('fx',t,filt(noise(.22),[700,7000],'band')*np.exp(-T(.22)*26),g,R.uniform(-.3,.3),.1); put('drum',t+.02,filt(kick(.5),240),.55)
    def teletype(a,z,g=.16):
        t=a
        while t<z: tick(t,g*(.6+.6*R.random()),1900,.5); t+=.083 if R.random()<.8 else .166
    def wood(t,m,g=.4): x=T(.14); put('drum',t,sin(2*pi*hz(m)*x)*np.exp(-x*42),g,.2,.15)
    def clar(t,m,d,g=.12): x=T(d); f=hz(m); put('lead',t,filt(sin(2*pi*f*x)+.55*sin(6*pi*f*x)+.3*sin(10*pi*f*x)+.12*sin(14*pi*f*x),4200)*env(d,.03,.06)*(1+.06*sin(2*pi*5.5*x)),g,-.1,.35)
    def ubass(t,m,g=.7): put('bass',t,pluck(m,.5,700),g)
    for t in(0.02,4.2,8,11.4,15.3,15.9,16.6,17.5,18.4,20,31,34.6,43): paper(t)
    teletype(.5,15); b=.3; W=[45,48,50,52,53,52,50,48]; t=.4; n=0 # sneaking bass and clarinet
    while t<19.9:
        ubass(t,W[n%8]-(0 if (n//8)%2==0 else 5)); n%2 and put('drum',t,hat(.03),.16); n%4==3 and wood(t,76 if n%8==3 else 72); n%2 and put('drum',t+.2,hat(.02),.08); t+=b*(1.0); n+=1
    for o,m,d in((1,69,.25),(1.3,72,.25),(1.6,75,.5),(2.2,74,.25),(2.5,72,.25),(2.8,69,.8),(5.2,69,.25),(5.5,72,.25),(5.8,76,.5),(6.4,75,.25),(6.7,72,.7),(8.6,65,.4),(9.1,64,.4),(9.6,63,.4),(10.1,62,1),(12.2,69,.25),(12.5,72,.25),(12.8,75,.5),(13.4,74,.25),(13.7,72,.25),(14,68,.9)): clar(o,m,d)
    strs(20.2,[45,52,57,60],4.8,.32,700); [put('lead',20.6+i*1.1,filt(bell(57,3),1500),.35,0,.7) for i in range(4)]; pop(22.3,500,300,.2); pop(22.95,300,900,.4)
    for i in range(21): tick(25.4+i*.083,.45 if i%2 else .25,5200 if i%2 else 3800); 
    for i in range(12): wood(25+i*.28,60+i,.25)
    put('fx',27.2,filt(noise(.5),[1200,8000],'band')*env(.5,.1,.2)*np.sign(sin(2*pi*34*T(.5))),.35); pop(28.45,250,800,.5); slide(28.4,55,79,.45,.14,'sin'); [wood(29.1+i*.16,[67,71,74,79,83,86][i],.5) for i in range(6)]; put('drum',30.2,boom(1,50),.6)
    prog=[[50,57,62,66],[47,54,62,66],[43,55,59,62],[45,57,61,64]]; b=.2; t=31.05; n=0 # brass band breaks out
    while t<48.6:
        c=prog[(n//8)%4]; n%4==0 and (ubass(t,c[0]-12*(c[0]>46),1),K(t,.8)); n%4==2 and (ubass(t,c[1]-12,.8),put('drum',t,snare(),.42,0,.2)); n%2 and [put('lead',t,pluck(x+12,.2,3800),.15,.3) for x in c[1:]]; put('drum',t,hat(.03),.16); n%2 and wood(t,79,.18)
        n%8==0 and strs(t,c,1.7,.25 if t<36.6 else .42,1700); t+=b; n+=1
    M=[(0,74,.4),(.4,78,.4),(.8,81,.7),(1.6,83,.3),(2,81,.3),(2.4,78,.7),(3.2,79,.4),(3.6,83,.4),(4,86,.7),(4.8,85,.3),(5.2,83,.3),(5.6,81,.7)]
    for a in(31.05,37.45,43.85):
        for o,m,d in M:
            if a+o+d<48.7: x=T(d); f=hz(m); clar(a+o,m,d,.13); put('lead',a+o,filt(sum(sin(2*pi*f*h*x)/h for h in range(1,8)),500+3800*np.exp(-.5))*env(d,.03,.08),.12,.25,.4)
    put('fx',36.4,whoosh(1.3,300,5000,.5),.5); put('fx',45.9,whoosh(2,400,4000,.5),.35); [pop(t,300,800,.35) for t in(44.6,45.05,45.5)]; [ (wood(48.45,74,.5)) ]
globals()[name](); master(out,DUR,sorted(kicks))

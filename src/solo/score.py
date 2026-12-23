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
globals()[name](); master(out,DUR,sorted(kicks))

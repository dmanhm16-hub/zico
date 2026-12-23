"""Score for The Leap: synthesised from scratch and locked to the picture (100 BPM)."""
import sys, synth
DUR=52.8; B=.6; synth.setup(DUR)
from synth import *
# ---- A. The machine (0 - 16.8): D minor, grows floor by floor
roots=[38,38,34,36]  # D D Bb C
i=0
for b in range(28):
    t=b*B; bar=b//4; r=roots[bar%4]; lv=0 if t<4.2 else 1 if t<7.8 else 2 if t<12.6 else 1 if t<14.4 else 0
    put('drum',t,kick(.8),.75)
    if b%4 in(1,3): put('drum',t,filt(snare(),2600),.35+.12*lv)
    for k in range(4):                       # clockwork: the wheels
        tt=t+k*B/4; put('drum',tt,filt(hat(.02),9000,'high'),.10+.08*(k==2)); 
        if k%2==0: put('drum',tt+.01,filt(noise(.05),[1500,2600],'band')*np.exp(-T(.05)*110),.16,pan=.5 if b%2 else -.5)
    for k,off in enumerate([0,12,0,7]): put('bass',t+k*B/4,pluck(r+off,.17,700+350*lv),.42)
    if b%4==0:
        q=[[62,65,69],[62,65,69],[58,62,65],[60,64,67]][bar%4]; wide('mus',t,lambda:pad(q,2.7,500+600*lv),.20+.08*lv,wet=.4); lv==2 and wide('mus',t,lambda:choir([n+12 for n in q],2.6),.3,wet=.6)
mel=[74,None,77,74,None,81,79,77, 74,None,77,74,None,72,69,None, 70,None,74,77,None,82,81,77, 72,None,76,79,None,77,76,72]
for j,m in enumerate(mel*2):
    t=j*B/2
    if t<16.6 and m and t>=2.4: put('lead',t,bell(m,.9),.10+.07*(4.8<t<13),pan=.35*(-1)**j,wet=.5)
for t,u in((4.05,.75),(7.7,.8),(11.95,.75),(13.85,.8)): put('fx',t,whoosh(u),.55,wet=.2)
for k in range(150): # coins raining, richest at the CEO
    t=rng.random()*11.2; a=.03+.05*(4.8<t<7.9)+.09*(t>8.2); put('fx',t,coinfx(rng.random()*900),a*rng.random(),pan=rng.uniform(-.8,.8),wet=.15)
for k in range(9): put('fx',11.98+k*.04,coinfx(100*k),.13,pan=-.1,wet=.2)
for k in range(12): put('fx',12.5+k*.05,coinfx(rng.random()*500),.11,wet=.2)
for k in range(12): put('fx',13.15+k*.045,coinfx(-400+rng.random()*300),.07,pan=.6*(-1)**k)
# ---- B. One coin (16.8 - 24)
put('fx',16.8,coinfx(0),.55,wet=.9); put('fx',16.8,bell(86,2.5),.22,wet=.9)
put('mus',16.8,pad([50,57,62],4.0,420),.30,wet=.5); put('mus',20.4,pad([46,53,58,62],4.0,650),.34,wet=.5)
for j,m in enumerate([74,77,81,79,77,72]): put('lead',17.4+j*B,bell(m,1.8),.17,wet=.9)
for b in range(10): # heartbeat, accelerating toward the door
    t=17.4+b*.6; g=.45+.04*b; put('drum',t,filt(kick(.6),160),g); put('drum',t+.17,filt(kick(.5),130),g*.6)
for k in range(5): put('fx',19.75+k*.42,step(),.35,wet=.2)
for k in range(4): put('fx',21.7+k*.4,step(),.35,wet=.35)
d=2.4; t=T(d); put('lead',21.6,filt(np.sin(2*np.pi*np.cumsum(294*2**(t/d))/SR)+.4*saw(147,d,(-12,12))*np.linspace(0,1,len(t)),2600)*(t/d)**1.4*env(d,.01,.03),.30,wet=.5)
put('fx',21.6,filt(noise(2.4),2500,'high')*(t/d)**2.2,.16); 
buzz=T(2.0); put('fx',21.65,filt(np.sign(np.sin(2*np.pi*100*buzz)),[90,900],'band')*env(2.0,.02,.3),.035)
t=T(.75); put('fx',22.7,filt(np.sin(2*np.pi*(95*t+5*np.sin(2*np.pi*7*t)))*noise(.75),[150,1200],'band')*env(.75,.05,.2),.5,wet=.6); put('fx',22.7,filt(kick(),400),.6,wet=.5)
put('drum',24.0,boom(2.2,34),.75,wet=.5)
# ---- C. The leap (24 - 27.6): wind, falling tone, silence
w=T(3.5); put('fx',24.05,filt(noise(3.5),[250,1100],'band')*env(3.5,.5,.12)*(.35+.65*np.clip((w-1.6)/1.4,0,1)),.55,wet=.2)
t=T(1.75); put('lead',25.62,filt(np.sin(2*np.pi*np.cumsum(620*2**(-t*1.7))/SR)+.3*np.sin(2*np.pi*np.cumsum(1240*2**(-t*1.7))/SR),3000)*env(1.75,.02,.35),.17,wet=.9)
put('fx',25.5,whoosh(.5),.4)
# ---- D. Drop (27.6 - 44.4)
put('drum',27.6,boom(2.4,36),1.05,wet=.5); put('fx',27.6,rocks(.7),.25)
prog=[38,34,41,36]; chords=[[62,65,69],[58,62,65],[60,65,69],[60,64,67]]
riff=[74,None,74,77,None,74,None,81, None,79,77,None,74,None,72,None]
riff2=[74,None,74,77,None,74,None,82, None,81,79,None,77,76,72,None]
def section(t0,beats,full):
    for b in range(beats):
        t=t0+b*B; bar=b//4; r=prog[bar%4]
        put('drum',t,kick(1.1),.95) if b%4!=3 or full else None
        if b%4==2: put('drum',t+B*.75,kick(1),.7)
        if b%2==1: put('drum',t,snare(),.72,wet=.12)
        for k in range(4): put('drum',t+k*B/4,hat(.03 if k!=2 else .09),.17 if k%2==0 else .10,pan=.2)
        if b%4==0: put('bass',t,bass808(r-2+2,1.1),.62); wide('mus',t,lambda:pad(chords[bar%4],2.7,1300 if not full else 2800),.22 if not full else .34,wet=.3)
        if b%4==2: put('bass',t+B/2,bass808(r+12 if bar%2 else r,.8),.55)
        for k in range(2):
            m=(riff2 if bar%2 else riff)[(b%8)*2+k]
            if m: tr=0; put('lead',t+k*B/2,cow(m+tr),.17,pan=-.15,wet=.22); full and put('lead',t+k*B/2,bell(m+12,.7),.10,pan=.3,wet=.5)
section(27.6,14,False)      # -> 36.0
for tl in(30.6,32.1): put('drum',tl,boom(.7,50),.45,wet=.3); put('fx',tl,bell(81,1.0),.13,wet=.8)
for tj in(29.75,31.2,32.7): put('fx',tj,whoosh(.55,400,3500),.25)
put('fx',32.35,rocks(1.3),.6,wet=.3); put('fx',33.6,filt(kick(.7),500),.7,wet=.4); put('fx',33.62,rocks(.5),.25)
for ts in(29.15,29.4,29.65,30.7,30.95,31.15,32.2,32.4,32.6): put('fx',ts,step(),.35)
# storm, doubts, extra drive
for tt,h in((24.9,.35),(27.6,.9),(29.9,.35),(32.35,.7),(33.9,.8),(35.9,.3)): wide('fx',tt,lambda:thunder(3.2,h),.42*(.5+h),wet=.25)
for tt,sy in((28.6,2),(30.4,4),(32.2,2),(33.8,2)):
    for r in range(3): put('fx',tt+r*.21,whisper(sy),.20-.05*r,pan=(-.8,.8,0)[r],wet=.8)
for j in range(112):                         # 16th-note arp, opens up through the climb
    tt=27.6+j*B/8*1.0*2/2
    if tt<36: c=chords[int((tt-27.6)/2.4)%4]; put('mus',tt,pluck([c[0],c[1],c[2],c[0]+12][j%4]+12,.12,900+2600*(tt-27.6)/8.4),.13,pan=.7*(-1)**j,wet=.15)
for tb in(32.1,35.7):
    for k in range(4): put('drum',tb+k*B/8,tom([57,53,50,45][k]),.45,pan=-.6+.4*k,wet=.2)
put('fx',33.9,rocks(.6),.5); put('fx',34.35,filt(kick(.6),600),.6,wet=.3)
# breath before planting the coin
put('mus',36.0,pad([50,57,62,65],2.7,700),.34,wet=.6)
for j,m in enumerate([81,77,74,72]): put('lead',36.0+j*B,bell(m,1.8),.20,wet=.9)
put('fx',36.8,coinfx(0),.28,wet=.8); put('fx',37.95,coinfx(-900),.35,wet=.9); put('fx',37.9,filt(kick(.6),200),.7,wet=.4)
d=.95; t=T(d); put('fx',37.45,filt(noise(d),1800,'high')*(t/d)**3,.35); 
put('drum',38.4,boom(2.0,37),.95,wet=.5); 
for j in range(25): put('fx',38.5+j*.055,bell([74,77,81,84,86,89][j%6]+12*(j>12),.7),.075,pan=-.6+j*.05,wet=.7)
section(38.4,10,True)       # -> 44.4
for j in range(3):
    q=chords[j%4]; d=2.4 if j<2 else 1.3; wide('mus',38.4+j*2.4,lambda:choir([n+12 for n in q],d),.62,wet=.6)
    for k in range(int(d/B*2)): 
        if (k%8) in(0,3,6): wide('mus',38.4+j*2.4+k*B/2,lambda:supersaw([q[0],q[1],q[2],q[0]+12],.42),.34,wet=.25)
for j in range(80): put('lead',38.4+j*B/8,bell([74,77,81,86,89,86,81,77][j%8],.35),.045,pan=.8*np.sin(j*.5),wet=.5)
for k in range(22): put('fx',39.3+k*.2,step(),.22); 
for k in range(5): put('fx',40.2+k*.8,rocks(.8),.16,pan=-.4)
d=1.4; t=T(d); put('fx',43.0,filt(noise(d),1500,'high')*(t/d)**2.4,.38,wet=.4)
# ---- E. Freedom (44.4 - 52.8): F major
put('drum',44.4,boom(2.6,43.6),.6,wet=.8); cym=T(3.2); put('fx',44.4,filt(noise(3.2),4500,'high')*np.exp(-cym*1.6),.20,wet=.6)
for j,(r,q) in enumerate([(41,[65,69,72,77]),(36,[64,67,72,76]),(38,[62,65,69,77]),(34,[62,65,70,74])]):
    d=2.4 if j<3 else 1.5; tt=44.4+j*2.4
    if tt<51.7: wide('mus',tt,lambda:pad(q,2.9 if j<3 else 1.6,2600),.40,wet=.5); wide('mus',tt,lambda:choir([n+12 for n in q],2.7 if j<3 else 1.5),.34,wet=.8); put('bass',tt,bass808(r,2.2)*.8,.42)
    for k in range(8 if j<3 else 2): put('lead',tt+k*B/2,pluck(q[[0,1,2,3,2,1,2,3][k]]+12,.5,3800),.17,pan=.4*(-1)**k,wet=.6)
for tt,m,d in[(45.0,81,1.2),(46.2,84,.6),(46.8,82,.6),(47.4,79,1.8),(49.2,81,.6),(49.8,77,1.2),(51.0,77,2)]: put('lead',tt,bell(m,d+1.2),.24,wet=.8)
for b in range(4,12): put('drum',44.4+b*B,filt(kick(.8),900),.5); b%2 and put('drum',44.4+b*B,filt(snare(),5000),.25,wet=.4)
wide('mus',51.6,lambda:pad([53,60,65,69,72],2.6,2600),.5,wet=.8); put('fx',49.3,bell(89,2),.14,wet=.9); put('drum',51.6,boom(1.6,43.6),.4,wet=.5)
s=T(8.6); put('fx',44.4,filt(noise(8.6),[250,1500],'band')*(.5+.5*np.sin(2*np.pi*s/3.6-1))*env(8.6,1,1),.10)
for k in range(9): t=T(.11); put('fx',45.5+k*.75+rng.random()*.3,np.sin(2*np.pi*np.cumsum(3300+900*np.sin(2*np.pi*13*t+k))/SR)*np.sin(np.pi*t/.11),.035,pan=rng.uniform(-.7,.7),wet=.7)
put('fx',47.0,whoosh(1.2,300,2500),.18)
# ---- mix
kt=[27.6+b*B for b in range(14) if b%4!=3]+[38.4+b*B for b in range(10)]+[b*B for b in range(28)]
master(sys.argv[1],DUR,kt)

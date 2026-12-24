"""Soundtrack: synthesises every sound effect and the public-domain carols, then mixes them with the voices."""
import json, sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
TL,VOICE,OUT=sys.argv[1:4]; SR=48000; tl=json.load(open(TL)); N=int(tl["total"]*SR)+SR; rng=np.random.default_rng(7)
tt=lambda d: np.arange(int(d*SR))/SR
noise=lambda d: rng.standard_normal(int(d*SR))
def flt(x,kind,f,o=2): return sosfilt(butter(o,f,kind,fs=SR,output="sos"),x)
def sweep(f): return np.sin(2*np.pi*np.cumsum(f)/SR)
def dec(t,k): return np.exp(-t*k)
def fade(x,a=.004,b=.02): a,b=int(a*SR),int(b*SR); x=x.copy(); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b); return x
def norm(x,p=.8): return x/(np.abs(x).max()+1e-9)*p
def add(b,x,at,g=1.0):
    i=int(at*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),len(b)-i); 
    if n>0: b[i:i+n]+=x[:n]*g
hz=lambda m: 440*2**((m-69)/12)
# ---- instruments
def bell(m,d=1.2): t=tt(d); f=hz(m); return fade(sum(a*np.sin(2*np.pi*f*r*t)*dec(t,k) for r,a,k in [(1,1,4),(2.76,.45,8),(5.4,.2,14)]))
def pizz(m,d=.5): t=tt(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*h*t)*dec(t,7+3*h)/h for h in range(1,8)))
def tuba(m,d=.3): t=tt(d); f=hz(m); x=sum(np.sin(2*np.pi*f*h*t)/h**1.3 for h in range(1,9)); return fade(x*np.minimum(1,t/.02)*dec(t,3),.01,.06)
def clar(m,d,vib=.006): t=tt(d); f=hz(m)*(1+vib*np.sin(2*np.pi*5.5*t)*np.minimum(1,t*3)); p=2*np.pi*np.cumsum(f)/SR; return fade(sum(np.sin(p*h)/h**1.25 for h in (1,2,3,5,7))*np.minimum(1,t/.03),.02,.06)
def pad(m,d): t=tt(d); f=hz(m); return fade(sum(np.sin(2*np.pi*f*(1+q)*h*t)/h**1.8 for q in (-.003,.003) for h in (1,2,3)),.25,.3)
sleigh=lambda: norm(flt(noise(.09),"highpass",6500)*dec(tt(.09),45))
shaker=sleigh()
# ---- sfx
def s_boing(): t=tt(.7); return sweep(170+260*np.abs(np.sin(2*np.pi*(9-5*t)*t))*dec(t,2)+120*t)*dec(t,4.5)
def s_pop(): t=tt(.14); return sweep(300+1700*np.minimum(1,t/.05))*dec(t,28)
def s_whoosh(): t=tt(.5); x=noise(.5); lo,hi=flt(x,"bandpass",[300,900]),flt(x,"bandpass",[1200,4200]); k=np.sin(np.pi*t/.5); return (lo*(1-t/.5)+hi*t/.5)*k**2
def s_crash():
    t=tt(1.4); x=flt(noise(1.4),"lowpass",5200)*dec(t,5)+.9*sweep(130*dec(t,7)+38)*dec(t,5)
    for i in range(9): add(x,pizz(rng.integers(50,90),.4)*.25,rng.random()*.6)
    return np.tanh(2*x)
def s_thud(): t=tt(.45); return np.tanh(2.2*(sweep(150*dec(t,16)+42)*dec(t,9)+.25*flt(noise(.45),"lowpass",800)*dec(t,20)))
def s_ding(): return bell(88,1.4)
def s_tada():
    x=np.zeros(int(1.6*SR))
    for m in (60,64,67,72): add(x,clar(m,.14),0); add(x,clar(m,1.1),.2)
    for m in (84,88,91): add(x,bell(m,1.2),.2,.6)
    return x
def s_zap(): d=1.55; t=tt(d); return np.tanh(3*(np.sign(np.sin(2*np.pi*58*t))*.5+flt(noise(d),"highpass",2500)*.5)*(rng.random(int(d*40)+1)[(t*40).astype(int)]*.8+.2))
def s_fizz(): t=tt(.9); return flt(noise(.9),"highpass",4000)*dec(t,4)
def s_slurp(): t=tt(.5); return flt(noise(.5),"bandpass",[900,2600])*(.55+.45*np.sin(2*np.pi*(26+30*t)*t))*np.sin(np.pi*t/.5)
def s_tinkle(): 
    x=np.zeros(int(1.2*SR))
    for i in range(10): add(x,bell(rng.integers(92,108),.5),i*.05+rng.random()*.06,.5)
    return x
def s_stretch(): t=tt(.9); return flt(np.sign(sweep(90+190*(t/.9)**2+14*np.sin(2*np.pi*22*t))),"bandpass",[250,1800])*np.minimum(1,t*8)
def s_sting():
    x=np.zeros(int(1.1*SR))
    for m in (48,54,57,63): add(x,clar(m,1.0,.012),0)
    return x
def s_rumble(): d=1.7; t=tt(d); return flt(noise(d),"lowpass",130,4)*np.minimum(1,t)*6*(.6+.4*np.sin(2*np.pi*(7+4*t)*t))+.5*sweep(55+22*np.sin(2*np.pi*3.1*t)+30*t)*np.minimum(1,t)
def s_fart(d=1.35):
    t=tt(d); f=np.interp(t,[0,.1*d,.45*d,.7*d,.85*d,d],[105,82,96,70,120,64])*(1+.10*np.sin(2*np.pi*17*t)+.05*np.interp(t,np.arange(0,d+.05,.05),rng.standard_normal(len(np.arange(0,d+.05,.05)))))
    ph=np.cumsum(f)/SR%1; x=np.where(ph<.32,np.sin(np.pi*ph/.32),-.25)+.18*noise(d)[:len(t)]*(ph<.32)
    x=flt(x,"bandpass",[90,1500],1)*(.75+.25*np.sin(2*np.pi*11*t)); return fade(np.tanh(3.2*x),.01,.07)
def s_rocket(): d=2.4; t=tt(d); return flt(noise(d),"bandpass",[200,1500])*dec(t,1.1)*.8+.35*sweep(300+900*t/d)*dec(t,1.0)
def s_cough(): 
    x=np.zeros(int(.6*SR))
    for a in (0,.24): add(x,flt(noise(.16),"bandpass",[400,1900])*dec(tt(.16),18),a)
    return x
def s_jingle():
    x=np.zeros(int(1.3*SR))
    for i in range(9): add(x,sleigh(),i*.12,.8); add(x,bell(96+(i%2)*3,.4),i*.12,.25)
    return x
def s_sad():
    x=np.zeros(int(2.4*SR))
    for i,m in enumerate((58,57,56)): add(x,clar(m,.36),i*.4)
    t=tt(1.05); f=hz(55)*(1+.045*np.sin(2*np.pi*5.5*t))*(1-.05*t); p=2*np.pi*np.cumsum(f)/SR; add(x,fade(sum(np.sin(p*h)/h for h in (1,2,3,4,5)),.02,.3),1.2); return x
def s_sparkle():
    x=np.zeros(int(1.5*SR))
    for i,m in enumerate((84,88,91,96,100,103,108)): add(x,bell(m,.8),i*.07,.6)
    return x
def s_scratch(): t=tt(.42); return flt(noise(.42),"bandpass",[700,3800])*np.abs(np.sin(2*np.pi*(5.5-4*t)*t))+.4*sweep(900+700*np.sin(2*np.pi*5*t))*dec(t,5)
def s_cricket():
    x=np.zeros(int(1.4*SR))
    for a in (.05,.55,1.05):
        for j in range(4): t=tt(.035); add(x,np.sin(2*np.pi*4300*t)*np.sin(np.pi*t/.035),a+j*.05)
    return x
def s_crunch():
    x=np.zeros(int(.9*SR))
    for a in (0,.24,.46,.66): add(x,flt(noise(.13),"bandpass",[900,5200])*dec(tt(.13),26)*(rng.random(int(.13*SR))>.55),a)
    return x
def s_lick(): t=tt(.7); return flt(noise(.7),"bandpass",[500,1700])*(.5+.5*np.sin(2*np.pi*34*t))*np.sin(np.pi*t/.7)*1.2+.5*sweep(240+520*t)*np.sin(np.pi*t/.7)
def s_camera():
    x=np.zeros(int(.3*SR)); [add(x,flt(noise(.04),"highpass",1800)*dec(tt(.04),90),a) for a in (0,.09)]; return x
def s_squish(): t=tt(.28); return flt(noise(.28),"bandpass",[250,1300])*np.sin(np.pi*t/.28)+.4*sweep(420-900*t)*dec(t,12)
def s_gallop():
    x=np.zeros(int(.7*SR))
    for a in (0,.08,.2,.28,.4,.48): t=tt(.07); add(x,sweep(520*dec(t,30)+180)*dec(t,50),a)
    return x
def s_splat(): t=tt(.4); return flt(noise(.4),"lowpass",2200)*dec(t,13)+.8*sweep(260*dec(t,10)+60)*dec(t,11)
def s_rimshot():
    x=np.zeros(int(1.5*SR)); sn=lambda: flt(noise(.16),"bandpass",[700,6000])*dec(tt(.16),24)+.6*sweep(np.full(int(.16*SR),190.))*dec(tt(.16),26)
    add(x,sn(),0); add(x,sn(),.15); add(x,s_thud(),.32); add(x,flt(noise(1.1),"highpass",5000)*dec(tt(1.1),4.5),.36,.7); return x
def s_fall(): t=tt(1.75); return sweep(2100*np.exp(-t*.95)+16*np.sin(2*np.pi*7*t))*np.minimum(1,t*3)*.8
def s_slide(): t=tt(1.3); return .5*sweep(420+900*t/1.3+20*np.sin(2*np.pi*8*t))+.5*flt(noise(1.3),"bandpass",[600,3000])*.6
def s_creak(): t=tt(.7); f=38+30*np.sin(np.pi*t/.7); ph=np.cumsum(f)/SR%1; return flt((ph<.12).astype(float),"bandpass",[500,2200])*np.sin(np.pi*t/.7)
def s_tick(): t=tt(.18); return .5*sweep(900-1500*t)*dec(t,30)+flt(noise(.18),"bandpass",[1500,5000])*np.sin(np.pi*t/.18)*.35
def s_roll(): t=tt(1.3); return flt(noise(1.3),"bandpass",[1200,6000])*(.55+.45*np.sin(2*np.pi*(9+13*t)*t))*np.minimum(1,t*6)*np.minimum(1,(1.3-t)*5)
def s_boom():
    t=tt(2.6); x=1.4*sweep(95*dec(t,2.2)+30)*dec(t,1.5)+flt(noise(2.6),"lowpass",900)*dec(t,1.7)*2+flt(noise(2.6),"lowpass",5000)*dec(t,8)
    for i in range(12): add(x,pizz(rng.integers(45,80),.4)*.2,.4+rng.random()*1.6)
    return np.tanh(1.8*x)
def s_crack(): 
    x=np.zeros(int(.5*SR))
    for a,g in ((0,1),(.03,.7),(.07,.5)): add(x,flt(noise(.07),"bandpass",[1200,7000])*dec(tt(.07),60),a,g)
    add(x,sweep(700*dec(tt(.3),9)+120)*dec(tt(.3),16),0,.6); return x
def s_chatter():
    x=np.zeros(int(1.6*SR))
    for i in range(19): add(x,flt(noise(.03),"bandpass",[1500,5200])*dec(tt(.03),110)+.5*sweep(np.full(int(.03*SR),1150.+(i%2)*260))*dec(tt(.03),120),i*.08)
    return x
def s_burp(): d=.75; t=tt(d); f=(92+34*np.sin(np.pi*t/d))*(1+.12*np.sin(2*np.pi*23*t)); ph=np.cumsum(f)/SR%1; x=(ph<.4)*np.sin(np.pi*ph/.4)-.2; return flt(x,"bandpass",[250,900],1)*np.minimum(1,t*14)*np.minimum(1,(d-t)*5)
# ---- music: (midi,beats); None = rest. bars of chords: root + quality
C,D,E_,F,G,A,B=60,62,64,65,67,69,71; c5,d5,e5=72,74,76
JB=[(E_,1),(E_,1),(E_,2),(E_,1),(E_,1),(E_,2),(E_,1),(G,1),(C,1.5),(D,.5),(E_,4),(F,1),(F,1),(F,1.5),(F,.5),(F,1),(E_,1),(E_,1),(E_,.5),(E_,.5)]
S={
 "jingle":dict(bpm=182,beat=4,mel=JB+[(E_,1),(D,1),(D,1),(E_,1),(D,2),(G,2)]+JB+[(G,1),(G,1),(F,1),(D,1),(C,4)],ch="C C C C F C D7 G C C C C F C G C",inst=("bell","pizz")),
 "sneaky":dict(bpm=126,beat=4,mel=[(None,3),(52,1)]+[(52,1),(59,1),(59,1),(57,1),(55,1),(54,1),(52,1),(50,1),(52,1),(54,1),(55,1),(57,1),(59,3),(52,1)]*2+[(60,1),(57,1),(59,1),(60,1),(62,1),(64,1),(59,1),(57,1),(55,1),(52,1),(54,1),(55,1),(57,2),(55,1),(57,1),(59,2),(60,1),(59,1),(59,1),(57,1),(55,1),(54,1),(52,4)],ch="Em Em Em Em B Em Em Em B Am G Em D G Am Em",inst=("pizz",),up=12),
 "deck":dict(bpm=168,beat=4,mel=([(G,1.5),(F,.5),(E_,1),(D,1),(C,1),(D,1),(E_,1),(C,1),(D,.5),(E_,.5),(F,.5),(D,.5),(E_,1.5),(D,.5),(C,1),(59,1),(C,2)]*2+[(D,1.5),(E_,.5),(F,1),(D,1),(E_,1.5),(F,.5),(G,1),(D,1),(E_,.5),(66,.5),(G,1),(A,.5),(B,.5),(c5,1),(B,1),(A,1),(G,2)]+[(G,1.5),(F,.5),(E_,1),(D,1),(C,1),(D,1),(E_,1),(C,1),(A,.5),(A,.5),(A,.5),(A,.5),(G,1.5),(F,.5),(E_,1),(D,1),(C,2)]),ch="C C G C C C G C G C D7 G C C F C",inst=("clar","pizz")),
 "housetop":dict(bpm=172,beat=4,mel=[(E_,1)]*4+[(D,1),(D,1),(D,2)]+[(C,1)]*4+[(E_,4)]+[(57,1)]*4+[(55,1),(55,1),(C,2),(D,1),(C,1),(D,1),(E_,1),(D,4)]+[(E_,1)]*4+[(D,1),(D,1),(D,2)]+[(C,1)]*4+[(E_,4)]+[(57,1)]*4+[(55,1),(55,1),(C,2),(D,1),(C,1),(D,1),(E_,1),(C,4)],ch="C G Am C F C D7 G C G Am C F C G C",inst=("clar","bell"),up=12),
 "romance":dict(bpm=104,beat=3,mel=[(G,2),(E_,1),(c5,3),(B,1),(A,1),(G,1),(A,3),(F,2),(A,1),(d5,3),(c5,1),(B,1),(A,1),(G,3),(e5,2),(c5,1),(A,3),(G,2),(F,1),(E_,3)],ch="C C Am Am Dm Dm G G C Am G C",inst=("clar",),pad=1),
 "open":dict(bpm=92,beat=3,mel=[(G,1.5),(A,.5),(G,1),(E_,3)]*2+[(d5,2),(d5,1),(B,3),(c5,2),(c5,1),(G,3)],ch="C C C C G G C C",inst=("bell",),up=12,pad=1,soft=1),
 "mountain":dict(bpm=150,beat=4,mel=[(47,.5),(49,.5),(50,.5),(52,.5),(54,.5),(50,.5),(54,1),(53,.5),(49,.5),(53,1),(52,.5),(48,.5),(52,1),(47,.5),(49,.5),(50,.5),(52,.5),(54,.5),(50,.5),(54,.5),(59,.5),(57,.5),(54,.5),(50,.5),(54,.5),(57,2)],ch="Bm Bm Bm D",inst=("pizz",),up=12),
 "tannen":dict(bpm=126,beat=3,mel=([(C,.75),(C,.25),(C,1),(D,1),(E_,.75),(E_,.25),(E_,1.5),(E_,.5),(D,.5),(E_,.5),(F,1),(59,1),(D,1),(C,1),(55,1)]*2+[(G,.5),(G,.5),(E_,1),(A,1.0),(G,1),(G,.5),(F,.5),(F,1),(F,.5),(F,.5),(D,1),(G,1),(F,1),(F,.5),(E_,.5),(E_,1)]+[(C,.75),(C,.25),(C,1),(D,1),(E_,.75),(E_,.25),(E_,1.5),(E_,.5),(D,.5),(E_,.5),(F,1),(59,1),(D,1),(C,2)]),ch="C C G C C C G C C G G C C C G C",inst=("pizz","clar"),up=12),
 "cancan":dict(bpm=196,beat=4,mel=[(C,4),(C,4)]+[(D,.5),(F,.5),(E_,.5),(D,.5),(G,1),(G,1),(G,.5),(A,.5),(E_,.5),(F,.5),(D,1),(D,1),(D,.5),(F,.5),(E_,.5),(D,.5),(C,.5),(c5,.5),(B,.5),(A,.5),(G,.5),(F,.5),(E_,.5),(D,.5),(C,2)]*2,ch="C C G C G C G C G C",inst=("bell","pizz")),
 "wish":dict(bpm=168,beat=3,mel=[],ch="G C A D B Em C G",inst=(),offset=.35+60/168),
 "finale":dict(bpm=200,beat=4,mel=JB+[(G,1),(G,1),(F,1),(D,1),(C,4)],ch="C C C C F C G C",inst=("bell","clar"),up=0)}
def chord(n): r=dict(C=48,D=50,E=52,F=53,G=43,A=45,B=47)[n[0]]; mi="m" in n; return r,[12+r,12+r+(3 if mi else 4),12+r+7]
def song(name,dur):
    s=S[name]; b=60/s["bpm"]; x=np.zeros(int((dur+3)*SR)); off=s.get("offset",0); up=s.get("up",0); bars=s["ch"].split(); L=len(bars)*s["beat"]*b
    mb=sum(d for _,d in s["mel"]); assert not s["mel"] or abs(mb-len(bars)*s["beat"])<.01,(name,mb,len(bars)*s["beat"])
    r=off
    while r<dur:
        t=r
        for m,d in s["mel"]:
            if m and t<dur:
                for i in s["inst"]: add(x,{"bell":lambda:bell(m+up+12,1.1)*.55,"pizz":lambda:pizz(m+up)*.9,"clar":lambda:clar(m+up,d*b*.88)*.34}[i](),t)
            t+=d*b
        for k,c in enumerate(bars):
            t=r+k*s["beat"]*b; 
            if t>=dur: break
            root,ch=chord(c)
            if s.get("pad"): [add(x,pad(n,s["beat"]*b*1.05)*.13,t) for n in ch]
            if s.get("soft"): continue
            for j in range(s["beat"]):
                low=(j%2==0) if s["beat"]==4 else j==0
                if low: add(x,tuba((root-5 if j==2 and root>46 else root)-(12 if root>=48 else 0),b*.8)*.6,t+j*b)
                else: [add(x,pizz(n,.25)*.32,t+j*b) for n in ch]
                if name!="sneaky": add(x,shaker*.14,t+j*b); add(x,shaker*.07,t+(j+.5)*b)
        r+=L
    return x[:int(dur*SR)]
# ---- mix
voice,fx,mus=np.zeros(N),np.zeros(N),np.zeros(N)
cache={}
for sc in tl["scenes"]:
    for e in sc["ev"]:
        at=sc["t0"]+e["at"]
        if e["type"]=="voice":
            v,sr=sf.read(f"{VOICE}/{e['name']}.wav"); v=resample_poly(v,2,1); rms=np.sqrt((v[np.abs(v)>.05]**2).mean()); g=.17/rms
            if e["name"].startswith("sing_"): g*={"bob":.75,"steve":.6,"grandma":.55,"jenny":.7}[e["name"][5:]]
            if e.get("len"): v=fade(v[:int(e["len"]*SR)],.002,.03)
            v=np.tanh(v*g*1.4)/1.4
            if e["name"] in("s2","s4","s7","s8"): v=flt(v,"lowpass",2600)*1.2+.25*v   # Santa is inside a chimney
            add(voice,v,at)
        else:
            n=e["name"]; x=s_fart(e["len"]) if n=="fart" and e.get("len") else cache.setdefault(n,globals()["s_"+n]()); add(fx,norm(fade(x),.5),at,e["vol"])
    if sc["music"]:
        d=(sc["musicEnd"] or sc["t1"]-sc["t0"]); m=norm(song(sc["music"],d),.5); m=fade(m,.02,.05 if sc["musicEnd"] else .35); add(mus,m,sc["t0"])
env=np.sqrt(fftconvolve(voice**2,np.ones(4800)/4800,"same").clip(0)); duck=1-.55*np.clip(env/.06,0,1); duck=sosfilt(butter(1,6,"lowpass",fs=SR,output="sos"),duck)
d=int(.012*SR); wide=np.concatenate([np.zeros(d),mus[:-d]])
out=np.stack([voice+fx*.75+(mus+.35*wide)*.42*duck,voice+fx*.75+(wide*.35+mus)*.42*duck],1)[:int(tl["total"]*SR)]
sf.write(OUT+".raw.wav",out,SR,subtype="FLOAT")
r=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",OUT+".raw.wav","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
I=float(r.rsplit("I:",1)[1].split("LUFS")[0]); g=-14.5-I
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",OUT+".raw.wav","-af",f"volume={g}dB,alimiter=limit=0.84:level=false:attack=2:release=60","-ar","48000",OUT],check=True); print("loudness in",I,"gain",round(g,1))
for n,b in(("voice",voice),("fx",fx),("music",mus*.42*duck[:N])): print(n,"rms dB",round(20*np.log10(np.sqrt((b[np.abs(b)>1e-3]**2).mean())),1))

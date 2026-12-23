"""python mix.py <voicedir> <out.wav>  -> timeline.json, subs.srt, mixed audio"""
import json,sys,wave,numpy as np
from scipy.signal import resample_poly,butter,sosfilt
SR=44100; L=json.load(open("script.json")); d,out=sys.argv[1:3]
rng=np.random.default_rng(1)
t=0.5; clips=[]
for i,l in enumerate(L):
    w=wave.open(f"{d}/{i:02d}.wav"); x=np.frombuffer(w.readframes(-1),np.int16)/32768
    nz=np.where(abs(x)>0.01)[0]; x=x[max(0,nz[0]-400):nz[-1]+1500]
    x=resample_poly(x,SR,w.getframerate()); x=x/np.sqrt(np.mean(x**2))*0.13
    l["start"]=round(t,3); l["dur"]=round(len(x)/SR,3); clips.append(x); t+=l["dur"]+l.get("gap",0.35)
total=round(t+0.3,2); N=int(total*SR); voice=np.zeros(N); fx=np.zeros(N); mus=np.zeros(N)
def add(b,x,at,g=1.):
    i=int(at*SR)
    if i<N: x=x[:N-i]; b[i:i+len(x)]+=x*g
for l,x in zip(L,clips): add(voice,x,l["start"])
scenes=[]
for i,l in enumerate(L):
    if not scenes or scenes[-1]["id"]!=l["s"]: scenes.append({"id":l["s"],"start":0 if not scenes else round(l["start"]-0.3,3),"lines":[]})
    scenes[-1]["lines"].append([l["start"],l["dur"]])
for a,b in zip(scenes,scenes[1:]+[{"start":total}]): a["end"]=b["start"]
json.dump({"total":total,"scenes":scenes},open("timeline.json","w"),indent=1)
f=lambda s:f"{int(s//3600):02d}:{int(s//60%60):02d}:{int(s%60):02d},{int(s%1*1000):03d}"
disp=lambda s:s.replace("a đê nô xin","adenosine").replace("Ghi nét","Guinness")
open("subs.srt","w").write("\n".join(f"{i+1}\n{f(l['start'])} --> {f(l['start']+l['dur'])}\n{disp(l['t'])}\n" for i,l in enumerate(L)))
# ---- sfx
T=lambda s:np.arange(int(s*SR))/SR
def sweep(a,b,s,dec=8): x=T(s); return np.sin(2*np.pi*np.cumsum(a+(b-a)*x/s)/SR)*np.exp(-dec*x)
def noise(s,lo,hi): return sosfilt(butter(2,[lo,hi],"band",fs=SR,output="sos"),rng.standard_normal(int(s*SR)))
def bell(fr,s=1.): x=T(s); return sum(np.sin(2*np.pi*fr*k*x)*np.exp(-(4+3*k)*x)/k for k in(1,2,3))
whoosh=noise(.45,400,2500)*np.sin(np.pi*T(.45)/.45)**2
pop=sweep(350,950,.12,18); boing=np.sin(2*np.pi*(180*T(.5)+4*np.sin(2*np.pi*9*T(.5))))*np.exp(-6*T(.5))
thud=sweep(130,45,.35,9)+.3*noise(.35,100,900)*np.exp(-20*T(.35)); click=noise(.03,1500,6000)*np.exp(-150*T(.03))*2
splash=noise(.6,600,5000)*np.exp(-7*T(.6)); horn=(np.sign(np.sin(2*np.pi*392*T(.7)))+np.sign(np.sin(2*np.pi*494*T(.7))))*.3*np.minimum(1,(.7-T(.7))*8)
tick=sweep(1400,1200,.05,60)
S={s["id"]:s for s in scenes}
def at(s,j,o=0,frac=0): a,b=S[s]["lines"][j]; return a+o+b*frac
for s in scenes[1:]: add(fx,whoosh,s["start"]-.1,.35)
for k in range(4): add(fx,click,at("phone",1,k*.5),.3)
for k in range(3): add(fx,pop,at("title",0,.3+k*.55),.3)
add(fx,bell(880),at("title",0,0,.9),.15)
add(fx,boing,at("meet",0),.3); add(fx,pop,at("meet",1,0,.1),.3); add(fx,thud,at("meet",1,0,.75),.6)
add(fx,bell(1046),at("day1",0),.15); add(fx,boing,at("day1",1,.2),.25)
for k in range(12): add(fx,pop,at("adeno",0,.3+k*.42),.13)
add(fx,pop,at("adeno",1,0,.7),.35); add(fx,pop,at("coffee",0),.25); add(fx,thud,at("coffee",1,0,.35),.5)
add(fx,sweep(700,90,.8,3),at("micro",0,0,.45),.25); add(fx,splash,at("micro",2,0,.75),.35)
add(fx,horn,at("car",0,0,.6),.25)
add(fx,sweep(300,600,1.2,1)*np.sin(2*np.pi*6*T(1.2)),at("halluc",0,.3),.12); add(fx,boing,at("halluc",1,0,.25),.35)
for k in range(11): add(fx,tick,at("record",0,0,.5+.04*k),.3)
for k in range(3): add(fx,pop,at("record",1,0,.05+.33*k),.3)
add(fx,thud,at("record",2,0,.6),.8)
for k in range(3): add(fx,bell(784*[1,1.26,1.5][k]),at("clean",1,0,.03+.3*k),.13)
add(fx,click,at("end",0,0,.42),.6); add(fx,click,at("end",0,0,.62),1.)
add(fx,boing,at("sub",0),.35); add(fx,click,at("sub",0,0,.85),1.); add(fx,bell(1318),at("sub",0,.03,.85),.2)
# ---- music: plucked I-vi-IV-V with bass and shaker
def pluck(fr,s=.7):
    x=T(s); return (np.sin(2*np.pi*fr*x)+.45*np.sin(4*np.pi*fr*x)*np.exp(-6*x)+.2*np.sin(6*np.pi*fr*x)*np.exp(-12*x))*np.exp(-6*x)*np.minimum(1,x*400)
h=lambda n:440*2**((n-69)/12); ch=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]]; e=60/104/2
pat=[0,2,1,3,2,1,3,2]; mel=[76,None,79,None,76,74,None,72, 72,None,76,None,74,None,69,None, 69,None,72,None,77,76,None,72, 74,None,71,None,74,None,None,None]
shk=noise(.05,5000,12000)*np.exp(-60*T(.05)); k=0
while k*e<total:
    c=ch[k//8%4]; add(mus,pluck(h(c[pat[k%8]]+12)),k*e,.10)
    if k%4==0: add(mus,pluck(h(c[0]-24+(7 if k%8==4 else 0)),.9),k*e,.25)
    m=mel[k%32]
    if m and k//32%2: add(mus,pluck(h(m+12),.5),k*e,.08)
    if k%2: add(mus,shk,k*e,.06)
    k+=1
# drop the music under the car gag and fade the ends; duck under the voice
tt=np.arange(N)/SR; g=np.ones(N); a,b=S["car"]["start"],S["car"]["end"]; g*=1-.9*((tt>at("car",0,0,.6))&(tt<b))
env=np.convolve(np.abs(voice)[::441],np.ones(30)/30,"same"); env=np.interp(tt,np.arange(len(env))/100,env)
g*=1-.5*np.minimum(1,env/.05); g*=np.clip(tt/.5,0,1)*np.clip((total-tt)/1.5,0,1)
m=voice+fx*.55+mus*g*.8; m=np.tanh(m*1.15)*.95
x=(np.clip(m,-1,1)*32767).astype(np.int16)
with wave.open(out,"wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(x.tobytes())
print("total",total,"peak",abs(m).max())

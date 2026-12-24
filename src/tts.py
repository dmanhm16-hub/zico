"""Voices: Kokoro TTS -> pitch-shifted wavs + mouth envelopes; the carol is sung through the WORLD vocoder."""
import json, os, sys, numpy as np, soundfile as sf, pyworld as pw
from scipy.signal import resample_poly
from fractions import Fraction
from kokoro_onnx import Kokoro
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL,VOICES,OUT,PART=sys.argv[1:5]  # PART: 0/3, 1/3, 2/3 (dialogue shards), sing, or merge
os.makedirs(OUT,exist_ok=True)
S=json.load(open(f"{ROOT}/src/script.json"));  SR=24000
if PART=="merge":
    m={}
    for f in sorted(os.listdir(OUT)):
        if f.startswith("part_"): m.update(json.load(open(f"{OUT}/{f}")))
    json.dump(m,open(f"{OUT}/voices.json","w")); sys.exit()
import onnxruntime as ort
o=ort.SessionOptions(); o.intra_op_num_threads=1
K=Kokoro.from_session(ort.InferenceSession(MODEL,o,providers=["CPUExecutionProvider"]),VOICES)
def trim(x,th=.012):
    i=np.where(np.abs(x)>th*max(1e-6,np.abs(x).max())*1.5)[0]
    return x[max(0,i[0]-240):i[-1]+1200]
def pitch(x,p):               # resample = shifts pitch and formants together (cartoony)
    f=Fraction(1/p).limit_denominator(60); return resample_poly(x,f.numerator,f.denominator)
def env(x):
    n=SR//30; m=int(np.ceil(len(x)/n)); x=np.pad(x,(0,m*n-len(x))).reshape(m,n)
    r=np.sqrt((x**2).mean(1)); r=r/(np.percentile(r,92)+1e-6)
    return [round(float(v),3) for v in np.clip(r,0,1.2)]
def say(who,text,speed=None):
    c=S["cast"][who]; v=c["voice"]
    x,_=K.create(text,voice=v,speed=(speed or c["speed"])/c["pitch"],lang="en-gb" if v[0]=="b" else "en-us")
    return trim(np.asarray(x,float))
meta={}
old=json.load(open(f"{OUT}/voices.json")) if os.path.exists(f"{OUT}/voices.json") else {}  # unchanged lines are reused
items=[x for x in S["lines"].items() if x[0]!="b0"]  # b0 (the scream) is made in the sing part
if PART!="sing": a,b=map(int,PART.split("/")); items=items[a::b]
else: items=[]
def done(): json.dump(meta,open(f"{OUT}/part_{PART.replace('/','_')}.json","w"))
for k,(who,text,*sp) in items:
    o=old.get(k)
    if o and (o["who"],o["text"])==(who,text) and o.get("cfg",[*sp])==[*sp]: meta[k]={**o,"cfg":[*sp]}; continue
    x=pitch(say(who,text,sp[0] if sp else None),S["cast"][who]["pitch"]); x=x/np.abs(x).max()*.9
    sf.write(f"{OUT}/{k}.wav",x,SR); meta[k]=dict(who=who,text=text,cfg=[*sp],dur=len(x)/SR,env=env(x)); print(k,round(len(x)/SR,2),flush=True)
if PART!="sing": done(); sys.exit()
# ---- carol
BEAT=60/168
D,E,Fs,G,A,B,C5=62,64,66,67,69,71,72
SONG=[("We",[(D,1)]),("wish",[(G,1)]),("you",[(G,.5)]),("a",[(A,.5)]),("merry",[(G,.5),(Fs,.5)]),("Christmas",[(E,1),(E,1)]),
("We",[(E,1)]),("wish",[(A,1)]),("you",[(A,.5)]),("a",[(B,.5)]),("merry",[(A,.5),(G,.5)]),("Christmas",[(Fs,1),(D,1)]),
("We",[(D,1)]),("wish",[(B,1)]),("you",[(B,.5)]),("a",[(C5,.5)]),("merry",[(B,.5),(A,.5)]),("Christmas",[(G,1),(E,1)]),
("and",[(D,.5)]),("a",[(D,.5)]),("happy",[(E,1),(A,1)]),("new",[(Fs,1.6)])]
tot=sum(d for _,n in SONG for _,d in n)*BEAT
fl=5.0
rng=np.random.default_rng(3)
for who,tr,style in [("bob",-12,"off"),("steve",-12,"mono"),("grandma",0,"warble"),("jenny",0,"ok")]:
    out=np.zeros(int((tot+1)*SR)); cache={}; t=0
    for w,notes in SONG:
        if w not in cache:
            x=say(who,w+".",.95).copy(); f0,tt=pw.harvest(x,SR,frame_period=fl); cache[w]=(f0,pw.cheaptrick(x,f0,tt,SR),pw.d4c(x,f0,tt,SR))
        f0,sp,ap=cache[w]; dur=sum(d for _,d in notes)*BEAT; n=int(dur*1000/fl)
        idx=np.linspace(0,len(f0)-1,n).astype(int); tgt=np.zeros(n); p=0
        for m,d in notes:
            q=int(round(p+d*BEAT*1000/fl)); 
            if style=="mono": m=61
            if style=="off": m=m+rng.choice([-.7,.6,0,1.1])
            tgt[p:q+2]=440*2**((m+tr-69)/12); p=q
        k=np.ones(7)/7; tgt=np.convolve(np.pad(tgt,3,mode="edge"),k,"valid")
        ti=t+np.arange(n)*fl/1000
        vib={"warble":.055,"ok":.012,"off":.015,"mono":0}[style]; tgt=tgt*(1+vib*np.sin(2*np.pi*(6.5 if style=="warble" else 5.5)*ti))
        g0=np.where(f0[idx]>0,tgt,0)
        y=pw.synthesize(g0.copy(),sp[idx].copy(order="C"),ap[idx].copy(order="C"),SR,fl)
        f=min(200,len(y)//4); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
        i=int(t*SR); out[i:i+len(y)]+=y; t+=dur
    p=S["cast"][who]["pitch"]; out=out[:int((tot+.1)*SR)]; out=out/np.abs(out).max()*.8
    sf.write(f"{OUT}/sing_{who}.wav",out,SR); meta["sing_"+who]=dict(who=who,text="",dur=tot,env=env(out)); print("sing",who,round(tot,2))
# ---- Bob's sledding scream: one stretched, wobbling "Aah!"
x=say("bob","Aah!",.6).copy(); f0,tt=pw.harvest(x,SR,frame_period=fl); sp=pw.cheaptrick(x,f0,tt,SR); ap=pw.d4c(x,f0,tt,SR)
v=np.where(f0>0)[0]; a,b=v[len(v)//5],v[len(v)*3//5]; n=int(1300/fl); idx=np.linspace(a,b,n).astype(int); u=np.arange(n)*fl/1000
y=pw.synthesize((330+90*np.sin(u*2.2)+28*np.sin(2*np.pi*9*u)).copy(),sp[idx].copy(order="C"),ap[idx].copy(order="C"),SR,fl); y[:480]*=np.linspace(0,1,480); y[-1200:]*=np.linspace(1,0,1200)
y=pitch(y,1.1); y=y/np.abs(y).max()*.9; sf.write(f"{OUT}/b0.wav",y,SR); meta["b0"]=dict(who="bob",text="AAAAAAAAH!",dur=len(y)/SR,env=env(y))
words=[];t=0
for w,n in SONG: d=sum(x for _,x in n)*BEAT; words.append([w,round(t,3),round(t+d,3)]); t+=d
meta["_song"]=dict(words=words,dur=tot)
done()

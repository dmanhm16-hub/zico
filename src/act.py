"""Expressive dialogue: Chatterbox TTS (emotion control). Several takes per line; the clearest, liveliest one wins.
act.py ref  <kokoro.onnx> <voices.bin> <voiceDir>          builds one excited reference per character (synthetic voices only)
act.py act  <chatterboxDir> <whisperDir> <voiceDir> [id..]  acts every changed line (or just the given ids)
The decoder takes over a minute to load, so one process loads it once and shares it between threads."""
import json, os, re, sys, zlib, numpy as np, soundfile as sf, pyworld as pw, onnxruntime as ort
from difflib import SequenceMatcher
from fractions import Fraction
from scipy.signal import resample_poly
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S=json.load(open(f"{ROOT}/src/script.json")); SR=24000; MODE=sys.argv[1]
def trim(x,th=.02):
    r=np.sqrt(np.convolve(x**2,np.ones(240)/240,"same")); i=np.where(r>th*r.max())[0]; return x[max(0,i[0]-240):i[-1]+900]
def shift(x,p):
    if p==1: return x
    f=Fraction(1/p).limit_denominator(50); return resample_poly(x,f.numerator,f.denominator)
def f0std(x):
    f,_=pw.harvest(x.astype(float),SR,f0_floor=60,f0_ceil=900); f=f[f>0]; return float(np.std(12*np.log2(f))) if len(f)>12 else 0.
def env(x):
    n=SR//30; m=int(np.ceil(len(x)/n)); x=np.pad(x,(0,m*n-len(x))).reshape(m,n); r=np.sqrt((x**2).mean(1)); r/=np.percentile(r,92)+1e-6
    return [round(float(v),3) for v in np.clip(r,0,1.2)]
if MODE=="ref":
    from kokoro_onnx import Kokoro
    _,_,m,v,OUT=sys.argv; K=Kokoro(m,v); os.makedirs(OUT,exist_ok=True)
    for who,c in S["cast"].items():
        a=c["act"]; x,_=K.create(a["ref"],voice=c["voice"],speed=a.get("refspeed",1.1),lang="en-gb" if c["voice"][0]=="b" else "en-us"); x=trim(np.asarray(x,float)).copy()
        f0,t=pw.harvest(x,SR); sp=pw.cheaptrick(x,f0,t,SR); ap=pw.d4c(x,f0,t,SR); vv=f0>0; mu=np.log(f0[vv]).mean()
        f0[vv]=np.exp(mu+np.clip((np.log(f0[vv])-mu)*a.get("wide",1.7),-.75,.75)+np.log(a.get("up",1.0))); y=pw.synthesize(f0,sp,ap,SR)[:SR*10]
        sf.write(f"{OUT}/ref_{who}.wav",y/np.abs(y).max()*.9,SR); print(who,round(len(y)/SR,1),"s")
    sys.exit()
CB,WH,OUT=sys.argv[2:5]; ONLY=sys.argv[5:]
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
from tokenizers import Tokenizer
from faster_whisper import WhisperModel
o=ort.SessionOptions(); o.intra_op_num_threads=int(os.environ.get("THREADS","1")); se=lambda f: ort.InferenceSession(f"{CB}/{f}.onnx",o,providers=["CPUExecutionProvider"])
EMB,LM,DEC,ENC=se("embed_tokens"),se("language_model_q4"),se("conditional_decoder"),se("speech_encoder"); TOK=Tokenizer.from_file(f"{CB}/tokenizer.json"); ASR=WhisperModel(WH,device="cpu",compute_type="int8",cpu_threads=1,num_workers=4)
START,STOP=6561,6562; COND={}; LOCK=Lock()
def cond(who):
  with LOCK:
    if who not in COND: COND[who]=ENC.run(None,{"audio_values":sf.read(f"{OUT}/ref_{who}.wav",dtype="float32")[0][:int(4.5*SR)][None]})
    return COND[who]
def speak(who,text,ex,temp,rng):
    ce,pt,xv,pf=cond(who); ids=np.array([TOK.encode(text).ids],np.int64); pos=np.where(ids>=START,0,np.arange(ids.shape[1])[None]-1); e=EMB.run(None,dict(input_ids=ids,position_ids=pos,exaggeration=np.array([ex],np.float32)))[0]; e=np.concatenate([ce,e],1)
    past={f"past_key_values.{l}.{k}":np.zeros((1,16,0,64),np.float32) for l in range(30) for k in ("key","value")}; n=e.shape[1]; toks=[START]
    for i in range(int(25*(1.6+len(text)*.13))):
        lo,*pr=LM.run(None,dict(inputs_embeds=e,attention_mask=np.ones((1,n),np.int64),**past)); lo=lo[0,-1].astype(np.float64); lo[START:STOP]=lo[STOP+1:]=-1e9; u=np.unique(toks[1:]).astype(int); lo[u]=np.where(lo[u]<0,lo[u]*1.2,lo[u]/1.2)
        p=np.exp((lo-lo.max())/temp); p[p<.05*p.max()]=0; t=int(rng.choice(len(p),p=p/p.sum())); 
        if t==STOP: break
        toks.append(t); past=dict(zip(past,pr)); n+=1; e=EMB.run(None,dict(input_ids=np.array([[t]]),position_ids=np.array([[i+1]]),exaggeration=np.array([ex],np.float32)))[0]
    return DEC.run(None,dict(speech_tokens=np.concatenate([pt,np.array([toks[1:]],np.int64)],1),speaker_embeddings=xv,speaker_features=pf))[0].squeeze().astype(float)
norm=lambda s: re.sub(r"(.)\1{2,}",r"\1",re.sub(r"[^a-z ]","",s.lower().replace("-"," "))).strip()
if __name__=="__main__":
    part=f"{OUT}/part_act.json"; meta=json.load(open(part)) if os.path.exists(part) else {}
    def act(item):
        k,(who,cap,*_)=item; a={**S["cast"][who]["act"],**S.get("act",{}).get(k,{})}; say=a.get("say",cap); key=[say,a["ex"],a.get("post",1),a.get("temp",.8),a["ref"],a.get("seed",0)]
        if meta.get(k,{}).get("cfg")==key: return
        rng=np.random.default_rng(zlib.crc32(k.encode())+a.get("seed",0)); best=None
        for take in range(5):
            try: x=speak(who,say,a["ex"],a.get("temp",.8),rng)
            except Exception as e: print(k,"bad take",str(e)[-90:],flush=True); continue
            if len(x)<SR*.2 or np.abs(x).max()<.01: continue
            x=trim(x); y=np.pad(resample_poly(x/np.abs(x).max()*.8,2,3),8000).astype("float32"); hyp="".join(s.text for s in ASR.transcribe(y,beam_size=1,temperature=0,condition_on_previous_text=False)[0])
            ok=SequenceMatcher(None,norm(hyp),norm(a.get("hear",cap))).ratio(); sd=f0std(x); sc=ok*10+min(sd,7)*.45-max(0,len(x)/SR-(1.1+len(cap)*.085))*1.5
            if best is None or sc>best[0]: best=(sc,x,ok,sd,hyp,take)
            if best[2]>.93 and (best[3]>a.get("lively",3.8) or take>=2): break
        if best is None: print(k,'FAILED',flush=True); return
        _,x,ok,sd,hyp,take=best; x=shift(x,a.get("post",1)); x=x/np.abs(x).max()*.9
        with LOCK: sf.write(f"{OUT}/{k}.wav",x,SR); meta[k]=dict(who=who,text=cap,cfg=key,dur=len(x)/SR,env=env(x)); json.dump(meta,open(part,"w")); print(f"{k:4s}{who:8s} match {ok:.2f} spread {sd:.1f} {len(x)/SR:.2f}s take{take} | {cap} | {hyp}",flush=True)
    print("loaded",flush=True)
    todo=[(k,v) for k,v in S["lines"].items() if k!="b0" and (not ONLY or k in ONLY)]
    with ThreadPoolExecutor(4) as ex: list(ex.map(act,todo))

"""Use recordings from any voice tool (TTSMaker, ...): one audio file per character, lines read in the order of youtube/ttsmaker/<who>.txt.
import_voice.py <whisperDir> <voiceDir> <who>=<audio file> ...   splits each file into lines; then run src/tts.py - - <voiceDir> merge"""
import json, os, re, subprocess, sys, numpy as np, soundfile as sf
from difflib import SequenceMatcher
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S=json.load(open(f"{ROOT}/src/script.json")); SR=24000
WH,OUT=sys.argv[1:3]; M=WhisperModel(WH,device="cpu",compute_type="int8",cpu_threads=4); W=lambda s: re.sub(r"[^a-z0-9 ]","",s.lower().replace("-"," ")).split()
def env(x):
    n=SR//30; m=int(np.ceil(len(x)/n)); x=np.pad(x,(0,m*n-len(x))).reshape(m,n); r=np.sqrt((x**2).mean(1)); r/=np.percentile(r,92)+1e-6
    return [round(float(v),3) for v in np.clip(r,0,1.2)]
part=f"{OUT}/part_import.json"; meta=json.load(open(part)) if os.path.exists(part) else {}
for arg in sys.argv[3:]:
    who,path=arg.split("=",1); x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",path,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).astype(float)
    lines=[(k,v[1],S["act"].get(k,{}).get("say",v[1])) for k,v in S["lines"].items() if v[0]==who and k!="b0"]
    heard=[(w,q.start,q.end) for s in M.transcribe(resample_poly(x,2,3).astype("float32"),word_timestamps=True,temperature=0,condition_on_previous_text=False)[0] for q in s.words for w in W(q.word)]
    want=[(w,i) for i,(_,_,say) in enumerate(lines) for w in W(say)]; span={}
    for a,b,n in SequenceMatcher(None,[w for w,_ in want],[h[0] for h in heard],autojunk=False).get_matching_blocks():
        for j in range(n): i=want[a+j][1]; _,s,e=heard[b+j]; p=span.get(i,(s,e)); span[i]=(min(p[0],s),max(p[1],e))
    h=SR//100; r=np.sqrt(np.convolve(x**2,np.ones(h)/h,"same"))[::h]; q=r<.02*r.max(); gaps=[]; i=0   # silences, in 10 ms steps
    while i<len(q):
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=8: gaps.append((i/100,j/100))
        i=max(j,i+1)
    cuts=[0.]; known=sorted(span); prev=-1
    for n in known+[len(lines)]:
        need=n-prev if prev>=0 else n
        if need:
            lo=span[prev][1]-.25 if prev>=0 else .05; hi=span[n][0]+.25 if n<len(lines) else len(x)/SR-.05
            c=sorted(((min(b,hi)-max(a,lo),(a+b)/2) for a,b in gaps if min(b,hi)>max(a,lo)),reverse=True)[:need if n<len(lines) else need-1]; cuts+=sorted(m for _,m in c)
        prev=n
    cuts.append(len(x)/SR)
    if len(cuts)!=len(lines)+1: print(f"{who}: found {len(cuts)-1} of {len(lines)} lines, leave a longer pause between lines and export again"); continue
    for (k,cap,say),a,b in zip(lines,cuts,cuts[1:]):
        y=x[int(a*SR):int(b*SR)]; e=np.sqrt(np.convolve(y**2,np.ones(240)/240,"same")); i=np.where(e>.02*e.max())[0]; y=y[max(0,i[0]-240):i[-1]+900]; y=y/np.abs(y).max()*.9
        sf.write(f"{OUT}/{k}.wav",y,SR); meta[k]=dict(who=who,text=cap,cfg=["import",os.path.basename(path)],dur=len(y)/SR,env=env(y))
    print(f"{who}: {len(lines)} lines ok")
json.dump(meta,open(part,"w"))

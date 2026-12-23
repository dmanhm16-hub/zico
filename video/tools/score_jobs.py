"""score_jobs.py jobs.json shard nshards out.json : similarity between transcript and script for each take (faster-whisper env)"""
import sys,json,re,difflib,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
m=WhisperModel("small",compute_type="int8",cpu_threads=2); D="không một hai ba bốn năm sáu bảy tám chín".split()
def c(s):
    s=re.sub(r"(\d)[.,](\d{3})",r"\1\2",s.lower()).replace("tý","tí").replace("%"," phần trăm").replace("24h","24 giờ")
    for i,w in enumerate(D): s=re.sub(rf"\b{w}\b",str(i),s)
    return re.sub(r"[^\w ]"," ",s.replace("mười","10")).split()
o={}
for x,p in json.load(open(sys.argv[1]))[int(sys.argv[2])::int(sys.argv[3])]:
    a,r=sf.read(p); h=" ".join(s.text for s in m.transcribe(resample_poly(a,1,3).astype(np.float32),language="vi",beam_size=1)[0])
    o[p]=[round(difflib.SequenceMatcher(None,c(x),c(h)).ratio(),2),h]
json.dump(o,open(sys.argv[4],"w"),ensure_ascii=False)

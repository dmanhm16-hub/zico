"""Đọc script.json -> build/voice.wav + build/timeline.json (cần VOICEVOX engine ở cổng 50021)."""
import json,io,os,wave,urllib.request as u,urllib.parse as p,numpy as np
from concurrent.futures import ThreadPoolExecutor
o=u.build_opener(u.ProxyHandler({}));B='http://127.0.0.1:50021/';SR=48000;FPS=30
def post(path,data=b''):
    return o.open(u.Request(B+path,data=data,headers={'Content-Type':'application/json'},method='POST')).read()
L=json.load(open('script.json'))
def syn(l):
    q=json.loads(post('audio_query?'+p.urlencode({'text':l['read'],'speaker':l['v']})))
    q.update(speedScale=1.2 if l['w']=='Z' else 1.18,intonationScale=1.25,prePhonemeLength=.03,postPhonemeLength=.05,
             outputSamplingRate=SR,outputStereo=False,pauseLengthScale=.7)
    if l['v']==75:q['speedScale']=1.0
    w=wave.open(io.BytesIO(post(f"synthesis?speaker={l['v']}",json.dumps(q).encode())))
    a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
    r=np.sqrt((a**2).mean());return a*min(.13/r,.97/abs(a).max()),q['kana']
with ThreadPoolExecutor(2) as ex: R=list(ex.map(syn,L))
t=.15;out=[]
for l,(a,k) in zip(L,R):
    l['t0']=round(t,3);l['t1']=round(t+len(a)/SR,3);out.append((int(t*SR),a));t=l['t1']+l.get('gap',.1)
    print(f"{l['t0']:6.2f} {l['t1']-l['t0']:5.2f} {k}")
T=t;v=np.zeros(int(T*SR)+SR)
for i,a in out:v[i:i+len(a)]+=a
v=v[:int(T*SR)]
n=int(T*FPS);h=SR//FPS;env=[float(np.sqrt((v[i*h:(i+1)*h]**2).mean()))for i in range(n)]
os.makedirs('build',exist_ok=True);np.save('build/voice.npy',v.astype(np.float32))
json.dump({'dur':n/FPS,'fps':FPS,'lines':L,'env':[round(min(1,e/.2),3)for e in env]},open('build/timeline.json','w'),ensure_ascii=False)
print('TOTAL',n/FPS)

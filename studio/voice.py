"""[chạy trong thư mục tập] script.txt -> build/voice.npy + build/timeline.json (cần VOICEVOX engine ở cổng 50021)"""
import json,io,os,re,wave,hashlib,urllib.request as u,urllib.parse as p,numpy as np
from concurrent.futures import ThreadPoolExecutor
o=u.build_opener(u.ProxyHandler({}));B='http://127.0.0.1:50021/';SR=48000;FPS=30
os.makedirs('build/tts',exist_ok=True)
V={'Z':{'':3,'sad':76,'sleep':75,'shock':7},'M':{'':2,'scary':36},'N':{'':11}};SP={'Z':1.2,'M':1.14,'N':1.06}
def post(path,data=b''):return o.open(u.Request(B+path,data=data,headers={'Content-Type':'application/json'},method='POST')).read()
def syn(l):
    v=V[l['w']].get(l['mood'],V[l['w']]['']);key=hashlib.md5(f"{v}|{l['read']}|{SP}".encode()).hexdigest();f=f'build/tts/{key}'
    if not os.path.exists(f+'.npy'):
        q=json.loads(post('audio_query?'+p.urlencode({'text':l['read'],'speaker':v})))
        q.update(speedScale=1.0 if v==75 else SP[l['w']],intonationScale=1.05 if l['w']=='N' else 1.22,prePhonemeLength=.03,postPhonemeLength=.06,outputSamplingRate=SR,outputStereo=False,pauseLengthScale=.8)
        w=wave.open(io.BytesIO(post(f"synthesis?speaker={v}",json.dumps(q).encode())));a=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
        r=np.sqrt((a**2).mean());a=a*min(.12/r,.97/abs(a).max());np.save(f,a.astype(np.float32));open(f+'.txt','w').write(q['kana'])
    return np.load(f+'.npy'),open(f+'.txt').read()
items=[]
for r in open('script.txt').read().splitlines():
    if not r or r[0]=='#':continue
    if r[0]=='@':
        c,_,a=r[1:].partition(' ');items.append(dict(cmd=c,arg=a));continue
    w,m,cap,read,vi=r.split('|');cap=cap.replace('\\n','\n')
    items.append(dict(w=w,mood=m,cap=cap,read=read or re.sub(r'[{}「」\n]','',cap).replace('……','。').replace('…','。'),vi=vi))
S=[i for i in items if 'w' in i]
with ThreadPoolExecutor(2) as ex:R=list(ex.map(syn,S))
def lay(X):
    t=.6;out=[];ev=[];L=[];prev=None;k=0
    for i in items:
        if 'cmd' in i:
            c,a=i['cmd'],i['arg']
            if c=='pause':t+=float(a);prev=None;continue
            if c in('chapter','title','end'):
                t+=.55;ev.append(dict(t=round(t,3),c=c,a=a));t+={'chapter':3.9,'title':6.2,'end':20}[c];prev=None
            else:ev.append(dict(t=round(t,3),c=c,a=a))
            if c=='bg' and L:t+=.12
            if c=='sfx' and a in('reveal','don'):t+=.45
            continue
        a,kana=R[k];k+=1
        if prev:t+=(.24 if prev==i['w'] else .38)+X
        if i['w']=='N':t+=.26
        l=dict(w=i['w'],mood=i['mood'],cap=i['cap'],vi=i['vi'],t0=round(t,3),t1=round(t+len(a)/SR,3));L.append(l);out.append((int(t*SR),a));t=l['t1'];prev=i['w'];l['kana']=kana
    return t,out,ev,L
t,out,ev,L=lay(0)
if int(os.path.basename(os.getcwd()).split('-')[0])>6:   # nhịp thở giữa các câu: giãn đều (tối đa 0,3 giây) để tập dài hơn 8 phút
    X=max(0,min(.3,(490-t)/len(L)))
    if X:t,out,ev,L=lay(X)
# @bg/@fx nằm ngay trước câu nói: kéo mốc về sát câu trước để cắt cảnh mượt
T=t;v=np.zeros(int(T*SR)+SR,np.float32)
for i,a in out:v[i:i+len(a)]+=a
v=v[:int(T*SR)];n=int(T*FPS);h=SR//FPS
env=[round(min(1.,float(np.sqrt((v[i*h:(i+1)*h]**2).mean()))/.19),2)for i in range(n)]
np.save('build/voice.npy',v);open('build/kana.txt','w').write('\n'.join(f"{l['cap'].replace(chr(10),'')}\n   {l['kana']}"for l in L))
for l in L:del l['kana']
json.dump(dict(dur=n/FPS,fps=FPS,lines=L,ev=ev,env=env),open('build/timeline.json','w'),ensure_ascii=False)
print('lines',len(L),'TOTAL %d:%02d'%(T//60,T%60))
for e in ev:
    if e['c'] in('chapter','title','end'):print('%d:%02d'%(e['t']//60,e['t']%60),e['c'],e['a'])

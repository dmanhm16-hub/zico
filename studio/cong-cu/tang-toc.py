# tang-toc.py <phim> <hệ số> <giọng.wav> : tạo dữ liệu phim nhanh (scenes/<phim>-nhanh.*) + out/audio.wav, cao độ giọng giữ nguyên
import json,sys,numpy as np,parselmouth
from parselmouth.praat import call
P,K,W=sys.argv[1],float(sys.argv[2]),sys.argv[3]
J=json.load(open(f'scenes/{P}.giong.json')); O=[]
for j in J:
    q=dict(j); q['dur']=j['dur']/K; q['at']=[[a/K,b/K] for a,b in j.get('at',[])]
    q['loi']=[{**l,'a':l['a']/K,'b':l['b']/K,'w':[w/K for w in l.get('w',[])],**({'het':l['het']/K} if 'het' in l else {})} for l in j.get('loi',[])]; O.append(q)
json.dump(O,open(f'scenes/{P}-nhanh.giong.json','w'),ensure_ascii=False)
N=json.load(open(f'scenes/{P}.nen.json'))
# cột nào là độ dài/nhịp (giây) thì co lại, để nhạc đổi hợp âm và ngân đúng cảnh
for k,c in {'nhun':3,'tranh':2,'sao':2,'trong':2,'lang':1,'ket':1,'vut':1,'thoi':1}.items():
    for r in N.get(k,[]):
        if len(r)>c and isinstance(r[c],(int,float)): r[c]=r[c]/K
for r in N.get('nhai',[]): r[3]=r[3]*K
json.dump(N,open(f'scenes/{P}-nhanh.nen.json','w'),ensure_ascii=False)
s=parselmouth.Sound(W); f=s.sampling_frequency; y=call(s,'Lengthen (overlap-add)',75,600,1/K); x=y.values[0]; n=round(sum(j['dur'] for j in J)/K*f); x=np.pad(x,(0,max(0,n-len(x))))[:n]
from scipy.io import wavfile
wavfile.write('out/audio.wav',int(f),(np.clip(x,-1,1)*32767).astype('i2'))
h=lambda z:call(call(z,'To Harmonicity (cc)',.01,75,.1,1),'Get mean',0,0)
sp=sum(l['b']-l['a'] for j in O for l in j['loi']); am=sum(len(l['s'].split()) for j in O for l in j['loi'])
r=sorted(((len(l['s'].split())/(l['b']-l['a']),i+1,l['s']) for i,j in enumerate(O) for l in j['loi']),reverse=True)
print('dài %.2f giây | HNR gốc %.1f, nhanh %.1f dB | nhịp trung bình %.1f âm/giây'%(n/f,h(s),h(y),am/sp)); print(*['%.1f cảnh %d %s'%q for q in r[:8]],sep='\n')

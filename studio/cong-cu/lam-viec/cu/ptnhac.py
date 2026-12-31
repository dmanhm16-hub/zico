import numpy as np,soundfile as sf
from scipy.signal import stft,find_peaks
D={n:sf.read(n+'.wav')[0].mean(1) for n in('trong','tram','khac','nhac')}; D['loi']=sf.read('loi.wav')[0]; sr=44100
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('muc chung',{n:round(db(v),1) for n,v in D.items()})
print('muc tung 3 giay  t | trong tram khac nhac loi')
for a in range(0,len(D['nhac']),3*sr): print(a//sr,[round(db(D[n][a:a+3*sr])) for n in('trong','tram','khac','nhac','loi')],end='  ')
print()
def on(x,hop=256,b=None):
    f,t,Z=stft(x,sr,nperseg=1024,noverlap=1024-hop); M=np.log1p(200*np.abs(Z)); 
    if b: M=M[(f>=b[0])&(f<b[1])]
    return np.maximum(0,np.diff(M,axis=1)).sum(0),sr/hop
def tempo(o,fr,lo=70,hi=190):
    o=o-o.mean(); A=np.correlate(o,o,'full')[len(o)-1:]; b=np.arange(lo,hi,.25); L=60/b*fr; v=np.interp(L,np.arange(len(A)),A)+.5*np.interp(2*L,np.arange(len(A)),A)+.5*np.interp(4*L,np.arange(len(A)),A); p,_=find_peaks(v); p=p[np.argsort(-v[p])][:5]; return [(float(b[i]),round(float(v[i]/A[0]),2)) for i in p]
for n in('trong','nhac','khac'): o,fr=on(D[n]); print('nhip',n,tempo(o,fr)); 
o,fr=on(D['trong'])
for a in range(0,107,12): print(a,tempo(o[int(a*fr):int((a+14)*fr)],fr)[:3])
# phổ từng phần
for n in('trong','tram','khac'):
    f,t,Z=stft(D[n],sr,nperseg=4096); P=(np.abs(Z)**2).mean(1); print('dai',n,{f'{a}-{b}':round(float(10*np.log10(P[(f>=a)&(f<b)].sum()/P.sum())),1) for a,b in((30,80),(80,160),(160,320),(320,640),(640,1280),(1280,2560),(2560,5000),(5000,16000))})
# giọng nhạc
f,t,Z=stft(D['khac']+D['tram'],sr,nperseg=16384,noverlap=12288); A=np.abs(Z); ch=np.zeros((12,A.shape[1])); m=(f>65)&(f<2100); pc=np.round(69+12*np.log2(f[m]/440)).astype(int)%12
for i in range(12): ch[i]=(A[m][pc==i]**1.0).sum(0)
N='C C# D Eb E F F# G Ab A Bb B'.split(); K=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]); k=np.array([6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
def giong(c): r=[(np.corrcoef(c,np.roll(q,i))[0,1],N[i]+z) for i in range(12) for q,z in((K,''),(k,'m'))]; return sorted(r)[::-1][:3]
print('giong',[(b,round(a,2)) for a,b in giong(ch.sum(1))],dict(zip(N,np.round(ch.sum(1)/ch.sum(1).max(),2))))
for a in range(0,107,12): i=(t>=a)&(t<a+12); print(a,[(b,round(x,2)) for x,b in giong(ch[:,i].sum(1))])
np.save('ch.npy',ch); np.save('t.npy',t)

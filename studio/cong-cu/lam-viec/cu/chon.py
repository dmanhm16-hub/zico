import sys; sys.path.insert(0,"/home/user/zico/studio/cong-cu/lam-viec/cu"); import safeload, numpy as np, librosa
from resemblyzer import VoiceEncoder,preprocess_wav
x,sr=librosa.load('mau48.wav',sr=16000); d,_=librosa.load('mau-sach.wav',sr=16000); n=min(len(x),len(d)); x,d=x[:n],d[:n]
R=lambda s:20*np.log10(librosa.feature.rms(y=s,frame_length=480,hop_length=160)[0]+1e-6); rx,rd=R(x),R(d); sp=rd>np.percentile(rd,90)-25
e=VoiceEncoder('cpu',verbose=False); v=e.embed_utterance(preprocess_wav(d,16000)); O=[]
S=np.where(np.diff((~sp).astype(int))==-1)[0]; E_=np.where(np.diff((~sp).astype(int))==1)[0]
for a in S:
    q=E_[(E_>a+1300)&(E_<a+1900)]
    if len(q)==0: continue
    b=q[-1]; s=slice(a,b); g=rx[s][~sp[s]]
    if len(g)<30: continue
    O.append((np.median(rx[s][sp[s]])-np.median(g),a/100,b/100,sp[s].mean(),float(v@e.embed_utterance(preprocess_wav(d[a*160:b*160],16000)))))
O.sort(reverse=True)
for o in O[:6]: print('hon nen %.1f dB  %.2f-%.2f noi %.2f giong %.2f'%o)
print('ca bai',np.median([o[0] for o in O]))

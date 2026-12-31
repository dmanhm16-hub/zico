import safeload
import numpy as np,librosa,torch
from resemblyzer import VoiceEncoder
from silero_vad import load_silero_vad,get_speech_timestamps
torch.set_num_threads(4); E=VoiceEncoder('cpu',verbose=False); V=load_silero_vad(onnx=True)
def norm(x): return x*(0.05/np.sqrt(np.mean(x**2)+1e-9))
ld=lambda f:librosa.load(f,sr=16000)[0]
raw,dn=ld('ref.wav'),ld('refdn.wav'); n=min(len(raw),len(dn)); raw,dn=raw[:n],dn[:n]
ts=get_speech_timestamps(torch.tensor(dn),V,sampling_rate=16000,min_silence_duration_ms=150); print('doan noi',len(ts),'tong %.0fs'%(sum(t['end']-t['start'] for t in ts)/16000))
W=int(3*16000); wins=[(s,s+W) for s in range(0,n-W,int(1.5*16000))]
def cov(a,b): return sum(max(0,min(b,t['end'])-max(a,t['start'])) for t in ts)/(b-a)
wins=[w for w in wins if cov(*w)>.7]; ED=np.array([E.embed_utterance(norm(dn[a:b])) for a,b in wins]); ER=np.array([E.embed_utterance(norm(raw[a:b])) for a,b in wins])
np.savez('refemb.npz',ED=ED,ER=ER,w=np.array(wins)/16000)
S=ED@ED.T; print('tuong dong giua cac cua so (loc): median %.2f p10 %.2f'%(np.median(S),np.percentile(S,10)))
from scipy.cluster.hierarchy import linkage,fcluster
c=fcluster(linkage(ED,'average',metric='cosine'),2,'maxclust'); print('2 cum:',np.bincount(c)[1:],'giua 2 cum %.2f'%((ED[c==1].mean(0)/np.linalg.norm(ED[c==1].mean(0)))@(ED[c==2].mean(0)/np.linalg.norm(ED[c==2].mean(0)))))
print(' '.join('%.0f:%d'%(w[0]/16000,k) for w,k in zip(wins,c)))
cen=ED.mean(0);cen/=np.linalg.norm(cen); cr=ER.mean(0);cr/=np.linalg.norm(cr)
print('tung cua so vs tam (loc) %.2f±%.2f'%((ED@cen).mean(),(ED@cen).std()))
for v in 'Daniel Puck Leo Atlas Charon Adrian Fenrir Minh'.split():
    e=E.embed_utterance(norm(ld(f'voi/{v}.wav'))); print('%-8s loc %.3f  tho %.3f'%(v,e@cen,e@cr))

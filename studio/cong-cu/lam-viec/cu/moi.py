import sys; sys.path.insert(0,"/home/user/zico/studio/cong-cu/lam-viec/cu"); import safeload
import numpy as np, torch, librosa, soundfile as sf
D='/home/user/zico/studio/out/giong-moi/'
D_=D+'mau-sach.wav'; d,_=librosa.load(D_,sr=16000)
from resemblyzer import VoiceEncoder,preprocess_wav
e=VoiceEncoder('cpu',verbose=False); G='/home/user/zico/studio/out/giong/'; q={'goc':'/home/user/zico/studio/out/sao-luu-giong/giong-goc.wav','ke21':G+'N21K.wav','ongSau':G+'N21S.wav','Teo':G+'N21T.wav','baTu':G+'N21B.wav','Bi':G+'N21I.wav'}
v=e.embed_utterance(preprocess_wav(d,16000))
for k,p in q.items(): print(k,round(float(v@e.embed_utterance(preprocess_wav(p))),3))
P=[e.embed_utterance(preprocess_wav(d[i:i+80000],16000)) for i in range(0,len(d)-80000,80000)]
print('tung 5s so voi ca bai',[round(float(p@v),2) for p in P]); print('5s vs 5s min',round(min(float(a@b) for a in P for b in P),2))
f,vo,_=librosa.pyin(d,fmin=70,fmax=420,sr=16000); f=f[vo]; print('f0 trung vi %.0f, 10%% %.0f, 90%% %.0f'%(np.median(f),*np.percentile(f,[10,90])))
o,_=librosa.load(q['goc'],sr=16000); f,vo,_=librosa.pyin(o,fmin=70,fmax=420,sr=16000); f=f[vo]; print('giong cu f0 %.0f, %.0f, %.0f'%(np.median(f),*np.percentile(f,[10,90])))

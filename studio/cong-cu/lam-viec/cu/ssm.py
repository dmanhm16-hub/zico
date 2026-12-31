import sys; sys.path.insert(0,"/home/user/zico/studio/cong-cu/lam-viec/cu"); import safeload, numpy as np, librosa
from resemblyzer import VoiceEncoder,preprocess_wav
e=VoiceEncoder('cpu',verbose=False); E=lambda p:e.embed_utterance(preprocess_wav(p)); r=E('loi.wav')
for p in sys.argv[1:]:
    x,_=librosa.load(p,sr=16000); f,v,_=librosa.pyin(x,fmin=70,fmax=420,sr=16000); f=f[v]; print(p,'giong mau %.3f'%float(r@E(p)),'f0 %.0f (%.0f-%.0f)'%(np.median(f),*np.percentile(f,[10,90])))

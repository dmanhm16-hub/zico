import sys; sys.path.insert(0,"/home/user/zico/studio/cong-cu/lam-viec/cu"); import safeload
import numpy as np
from resemblyzer import VoiceEncoder,preprocess_wav
e=VoiceEncoder('cpu',verbose=False); f=sys.argv[1:]; w=[preprocess_wav(p) for p in f]; v=[e.embed_utterance(x) for x in w]
h=len(w[0])//2; print('mau nua dau - nua sau',round(float(e.embed_utterance(w[0][:h])@e.embed_utterance(w[0][h:])),3))
for p,q in zip(f[1:],v[1:]): print(p,round(float(v[0]@q),3))

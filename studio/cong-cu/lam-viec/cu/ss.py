import sys; sys.path.insert(0,"/home/user/zico/studio/cong-cu/lam-viec/cu"); import safeload
import numpy as np
from resemblyzer import VoiceEncoder,preprocess_wav
e=VoiceEncoder('cpu',verbose=False); G='/home/user/zico/studio/out/giong/'
f={'goc':'/home/user/zico/studio/out/sao-luu-giong/giong-goc.wav','cu':G+'YK3.wav','cu2':G+'YK2.wav','moi':G+'moi-YK3.wav','minh':G+'YS1.wav' if 0 else G+'ZS1.wav'}
v={k:e.embed_utterance(preprocess_wav(p)) for k,p in f.items()}
for a,b in [('goc','cu'),('goc','moi'),('cu','cu2'),('cu','moi'),('cu','minh')]: print(a,b,round(float(v[a]@v[b]),3))

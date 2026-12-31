import sys; sys.path.insert(0,"/home/user/zico/studio/cong-cu/lam-viec/cu"); import safeload
import numpy as np
from resemblyzer import VoiceEncoder,preprocess_wav
e=VoiceEncoder('cpu',verbose=False); G='/home/user/zico/studio/out/giong/'
B='/home/user/zico/studio/out/sao-luu-giong/giong-goc.wav'
f={'goc':B,'tap11_cu':G+'YK3.wav','tap13_1':G+'XK1.wav','tap13_2':G+'XK2.wav','tap13_3':G+'XK3.wav','ongSau':G+'XS1.wav'}
v={k:e.embed_utterance(preprocess_wav(p)) for k,p in f.items()}
for k in list(f)[1:]: print('goc -',k,round(float(v['goc']@v[k]),3),'| tap11 -',k,round(float(v['tap11_cu']@v[k]),3))

import sys; sys.path.insert(0,"/home/user/zico/studio/cong-cu/lam-viec/cu"); import safeload
import torch; torch.set_num_threads(2)
from resemblyzer import VoiceEncoder,preprocess_wav
e=VoiceEncoder('cpu',verbose=False); g=e.embed_utterance(preprocess_wav('../sao-luu-giong/giong-goc.wav'))
for p in sys.argv[1:]: print(p,round(float(e.embed_utterance(preprocess_wav(p))@g),3))

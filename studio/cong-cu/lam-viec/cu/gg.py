import safeload,numpy as np,librosa,torch,sys
from resemblyzer import VoiceEncoder
torch.set_num_threads(3); E=VoiceEncoder('cpu',verbose=False)
def norm(x): return x*(0.05/np.sqrt(np.mean(x**2)+1e-9))
D=np.load('refemb.npz')['ED'];c=D.mean(0);c/=np.linalg.norm(c)
for f in sys.argv[1:]: print(f[-8:],'%.3f'%(E.embed_utterance(norm(librosa.load(f,sr=16000)[0]))@c))

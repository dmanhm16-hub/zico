import safeload,librosa,numpy as np,soundfile as sf
from resemblyzer import VoiceEncoder
x,sr=librosa.load('ref.mp3',sr=44100,mono=True); f=int(.012*sr); w=np.linspace(0,1,f); out=[]
for a,b in [(97.42,99.68),(100.80,101.28),(103.40,104.46),(105.48,107.68),(108.52,112.50),(113.05,114.95)]:
    s=x[int(a*sr):int(b*sr)].copy(); s[:f]*=w; s[-f:]*=w[::-1]; out+=[s,np.zeros(int(.32*sr),'float32')]
y=np.concatenate(out[:-1]); sf.write('clone_raw.wav',y,sr); print('dai %.1fs dinh %.2f'%(len(y)/sr,abs(y).max()))
E=VoiceEncoder('cpu',verbose=False); N=lambda v:v*(.05/np.sqrt(np.mean(v**2))); z=np.load('refemb.npz')
k=(z['w'][:,0]<94)|(z['w'][:,0]>116)
y16=librosa.resample(y,orig_sr=sr,target_sr=16000)
for n,M in(('tho',z['ER']),('loc',z['ED'])):
    c=M[k].mean(0); print('giong voi phan con lai cua mau (%s): %.3f'%(n,E.embed_utterance(N(y16))@(c/np.linalg.norm(c))))

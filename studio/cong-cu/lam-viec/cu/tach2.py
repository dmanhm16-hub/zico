import torch,numpy as np,soundfile as sf,time
from torchaudio.models import hdemucs_high
S='/home/user/zico/studio/cong-cu/lam-viec/cu/'; torch.set_num_threads(2)
m=hdemucs_high(sources=['drums','bass','other','vocals']); m.load_state_dict(torch.load(S+'hd/h.pt',weights_only=True)); m.eval()
x,sr=sf.read('goc.wav',dtype='float32'); x=torch.tensor(x.T); r=x.mean(0); mu,sd=r.mean(),r.std(); y=(x-mu)/sd
L,O=10*sr,sr; n=y.shape[1]; out=torch.zeros(4,2,n); w=torch.zeros(n); t=time.time()
with torch.no_grad():
    for a in range(0,n,L-O):
        c=y[:,a:a+L]; k=c.shape[1]; c=torch.nn.functional.pad(c,(0,L-k)); f=torch.ones(L); f[:O]=torch.linspace(.01,1,O) if a else 1; f[-O:]=torch.linspace(1,.01,O) if a+L<n else 1
        out[:,:,a:a+k]+=m(c[None])[0][:,:,:k]*f[:k]; w[a:a+k]+=f[:k]
v=(out[3]/w*sd+mu).mean(0).numpy(); b=(out[:3].sum(0)/w*sd).numpy().T; [sf.write(nn+'.wav',(out[q]/w*sd).numpy().T,sr) for q,nn in enumerate(['trong','tram','khac'])]; sf.write('loi.wav',v,sr); sf.write('nhac.wav',b,sr); print('giay',round(time.time()-t))

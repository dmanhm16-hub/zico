import sys,numpy as np,soundfile as sf
from pyrnnoise import RNNoise
x,sr=sf.read(sys.argv[1],dtype='int16'); assert sr==48000
d=RNNoise(sample_rate=48000); out=[];P=[]
for p,f in d.denoise_chunk(x[None,:]): out.append(np.asarray(f).reshape(-1)); P.append(float(np.ravel(p)[0]))
o=np.concatenate(out); sf.write(sys.argv[2],o if o.dtype==np.int16 else o.astype(np.float32),48000); print('ok',len(o)/48000,'speech>.5: %.2f'%np.mean(np.array(P)>.5))

import numpy as np
from scipy.io import wavfile
SR=44100; R=np.random.default_rng(3); a=wavfile.read('out/giong/_XH1.wav')[1]/32768; b=wavfile.read('out/giong/_XH2.wav')[1]/32768
P=[a[int(1.45*SR):int(2.75*SR)],b[int(1.69*SR):int(3.84*SR)],a[int(2.99*SR):int(3.45*SR)]]
o=np.zeros(int(2.1*SR))
for i in range(13):
    x=P[[0,1,1,0,2][i%5]]; f=[.78,.9,1.0,1.14,1.3,.84,1.07,1.22,.95,1.4,.72,1.18,1.02][i]; x=np.interp(np.arange(0,len(x)-1,f),np.arange(len(x)),x); x=x/np.sqrt((x**2).mean()); k=int(R.uniform(0,.16)*SR)
    while k<len(o)-2000:
        n=min(len(x),len(o)-k); e=np.minimum(1,np.arange(n)/900)*np.minimum(1,(n-np.arange(n))/3000); o[k:k+n]+=x[:n]*e*R.uniform(.6,1); k+=int(n*.93)
wavfile.write('out/giong/HET.wav',SR,(o/np.abs(o).max()*28000).astype('i2'))

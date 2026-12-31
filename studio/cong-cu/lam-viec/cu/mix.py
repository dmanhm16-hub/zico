import numpy as np, soundfile as sf, librosa
v,sr=sf.read('loi48.wav'); d,s2=sf.read('loi-dn.wav'); d=d if d.ndim==1 else d.mean(1); n=min(len(v),len(d)); v,d=v[:n],d[:n]
c=np.correlate(v[sr*20:sr*21],d[sr*20:sr*21],'full'); lag=int(np.argmax(c))-(sr-1); d=np.roll(d,lag); print('tre',lag)
h=480; e=librosa.feature.rms(y=d,frame_length=1440,hop_length=h)[0]; g=np.clip((20*np.log10(e+1e-6)+58)/14,0,1); g=np.convolve(np.pad(g,(4,4),'edge'),np.ones(9)/9,'valid'); G=np.interp(np.arange(n),np.arange(len(g))*h,g)
o=v*(.06+.94*G); sf.write('mau2.wav',o/np.abs(o).max()*.8,sr)
for k,x in dict(loi=v,dn=d,tron=o).items():
    r=20*np.log10(librosa.feature.rms(y=x,frame_length=1440,hop_length=h)[0]+1e-6); print(k,'p5 %.0f p20 %.0f p50 %.0f p90 %.0f'%tuple(np.percentile(r,[5,20,50,90])))

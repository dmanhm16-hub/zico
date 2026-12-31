import librosa,numpy as np,sys
for f in sys.argv[1:]:
    y,sr=librosa.load(f,sr=16000,duration=60); f0,v,p=librosa.pyin(y,fmin=65,fmax=420,sr=sr,frame_length=1024,hop_length=256)
    g=f0[v]; S=np.abs(librosa.stft(y,n_fft=1024,hop_length=256)); c=librosa.feature.spectral_centroid(S=S,sr=sr)[0]; r=librosa.feature.rms(S=S,frame_length=1024)[0]; n=min(len(c),len(v)); on=v[:n]
    print(f,'dur %.1f'%(len(y)/sr),'F0 median %.0f p10 %.0f p90 %.0f'%(np.median(g),*np.percentile(g,[10,90])),'bien do %.1f nua cung'%(12*np.log2(np.percentile(g,90)/np.percentile(g,10))),'voiced %.2f'%v.mean(),'centroid %.0f'%np.median(c[:n][on]),'rms p5/p50/p95 dB',np.round(20*np.log10(np.percentile(r,[5,50,95])+1e-9),1))

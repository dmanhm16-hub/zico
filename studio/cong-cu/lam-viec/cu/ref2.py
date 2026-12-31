import librosa,numpy as np
from concurrent.futures import ProcessPoolExecutor
y,sr=librosa.load('ref.mp3',sr=16000,mono=False); L,R=y; print('ti le side/mid dB %.1f'%(20*np.log10(np.std(L-R)/np.std(L+R))))
S1,S2=[librosa.stft(c,n_fft=1024,hop_length=256) for c in(L,R)]; sim=2*np.abs(S1*np.conj(S2))/(np.abs(S1)**2+np.abs(S2)**2+1e-9)
M=(S1+S2)/2*np.clip((sim-.9)/.09,0,1); f=librosa.fft_frequencies(sr=sr,n_fft=1024); M[f<75]=0
# bỏ nền ổn định (nhạc) bằng lọc trung vị theo thời gian
A=np.abs(M); 
try:
    H,P=librosa.decompose.nn_filter,None
except Exception: pass
bg=np.minimum(A,librosa.decompose.nn_filter(A[:, ::1],aggregate=np.median,metric='cosine',width=int(librosa.time_to_frames(2,sr=sr,hop_length=256)))) if A.shape[1]<12000 else 0
mask=librosa.util.softmask(A-bg,6*bg,power=2) if not np.isscalar(bg) else 1
v=librosa.istft(M*mask,hop_length=256,length=len(L)); np.save('refv.npy',v)
import soundfile as sf; sf.write('refv.wav',v/np.abs(v).max()*.9,sr)
def pit(k):
    x=v[k*16000*15:(k+1)*16000*15]; f0,vo,p=librosa.pyin(x,fmin=65,fmax=400,sr=16000,frame_length=1024,hop_length=256); r=librosa.feature.rms(y=x,frame_length=1024,hop_length=256)[0][:len(f0)]; ok=(p>.5)&(r>np.percentile(r,40)); g=f0[ok]; g=g[~np.isnan(g)]
    on=librosa.onset.onset_detect(y=x,sr=16000,hop_length=256,units='time'); return k*15,len(g),*(np.percentile(g,[10,50,90]).round() if len(g)>10 else (0,0,0)),len(on)/15
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:
        for r in e.map(pit,range(11)): print('t=%3d n=%4d F0 p10 %.0f median %.0f p90 %.0f | am dau/giay %.1f'%r)

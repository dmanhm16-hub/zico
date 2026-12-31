import sys; sys.path.insert(0,"/home/user/zico/studio/cong-cu/lam-viec"); import numpy as np, librosa
def nhip(x,sr):
    # nhịp nói: đếm đỉnh năng lượng dải 300-3000 Hz trên phần có tiếng
    from scipy.signal import find_peaks
    X=np.abs(librosa.stft(x,n_fft=512,hop_length=160)); f=librosa.fft_frequencies(sr=sr,n_fft=512); e=np.convolve(X[(f>300)&(f<3000)].sum(0),np.hanning(11)/np.hanning(11).sum(),'same'); p,_=find_peaks(e,prominence=.10*np.percentile(e,95),distance=9); on=e>.08*np.percentile(e,95); return len(p)/(on.sum()*.01),on.mean()
B=[(80,250),(250,500),(500,1000),(1000,2000),(2000,3500),(3500,5500),(5500,8000)]
def pho(x,sr):
    X=(np.abs(librosa.stft(x,n_fft=1024))**2); X=X[:,X.sum(0)>np.percentile(X.sum(0),40)]; f=librosa.fft_frequencies(sr=sr,n_fft=1024); r=np.array([10*np.log10(X[(f>=a)&(f<b)].sum()) for a,b in B]); return r-r[2]
for p in sys.argv[1:]:
    x,sr=librosa.load(p,sr=16000); a,b=nhip(x,sr); print(p,'nhip %.2f am/giay, noi %.0f%%'%(a,b*100),'pho',np.round(pho(x,sr),1))

# do-nhac.py nhac.wav... : đo độ "sôi động" của nhạc: số tiếng gảy/gõ mỗi giây, độ rõ của nhịp, phần im, độ sáng
import sys,numpy as np
from scipy.io import wavfile
from scipy.signal import stft,find_peaks
for f in sys.argv[1:]:
    sr,x=wavfile.read(f); x=x.astype('f8').mean(1); x/=np.abs(x).max(); fq,t,Z=stft(x,sr,nperseg=1024,noverlap=1024-441); A=np.log1p(200*np.abs(Z)); o=np.maximum(0,np.diff(A,axis=1)).sum(0); h=sr/441
    o=o-np.convolve(o,np.ones(40)/40,'same'); o=np.maximum(o,0); p,_=find_peaks(o,height=.18*np.percentile(o,99),distance=int(.06*h)); a=np.correlate(o,o,'full')[len(o)-1:]; lo,hi=int(.3*h),int(1.0*h); k=lo+a[lo:hi].argmax()
    e=np.sqrt(np.convolve(x**2,np.ones(sr//10)/(sr//10),'same'))[::sr//10]; P=(np.abs(Z)**2).sum(1)
    print(f'{f}: {len(p)/(len(x)/sr):.1f} tieng/giay | nhip {60*h/k:.0f}/phut, ro {a[k]/a[0]:.2f} | im {100*(e<.02*e.max()).mean():.0f}% | sang {(fq*P).sum()/P.sum():.0f} Hz')

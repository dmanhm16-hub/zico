import numpy as np,subprocess,sys
from scipy.signal import stft,find_peaks
for g in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',g,'-f','f32le','-ac','1','-ar','44100','-'],capture_output=True).stdout,'f4'); f,t,Z=stft(x,44100,nperseg=2048,noverlap=2048-220); A=np.abs(Z); A/=A.max(); M=np.log1p(3000*A); o=np.maximum(0,M[:,2:]-M[:,:-2])[(f>300)&(f<6000)].sum(0); o-=np.convolve(o,np.ones(81)/81,'same'); p,_=find_peaks(o,height=o.std()*1.2,distance=18); T=(p+1)/200.45
    e=(A[(f>300)&(f<6000)]**2).sum(0); d=[10*np.log10(e[q+40]/e[q+3:q+12].max()) for q in p if q+45<len(e)]; print(g.split('/')[-1],'gay/giay %.1f'%(len(T)/T[-1]),'tut sau 0.2s %.1f dB'%np.median(d),'chenh to nho giua cac tieng %.1f dB'%np.std([10*np.log10(e[q+3:q+12].max()) for q in p if q+13<len(e)]))

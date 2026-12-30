# khop-tieng.py mau.wav vao.wav ra.wav [gioi_han_dB] : chỉnh âm sắc (phổ dài hạn) của giọng tạo cho khớp giọng mẫu
import sys,numpy as np,subprocess,tempfile,os
from scipy.io import wavfile
from scipy.signal import firwin2,fftconvolve,stft
SR=48000; G=float(sys.argv[4]) if len(sys.argv)>4 else 7
def doc(p):
    t=tempfile.mktemp('.wav'); subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ar',str(SR),'-ac','1','-c:a','pcm_f32le',t],check=True); x=wavfile.read(t)[1].astype('f8'); os.remove(t); return x
def pho(x):
    f,_,X=stft(x,SR,nperseg=4096); P=np.abs(X)**2; e=P[(f>150)&(f<4000)].sum(0); P=P[:,e>np.percentile(e,45)].mean(1); r=[]; c=np.geomspace(80,16000,34)
    for q in c: m=(f>=q/1.19)&(f<=q*1.19); r.append(10*np.log10(P[m].mean()+1e-20))
    return c,np.array(r)
a,b=doc(sys.argv[1]),doc(sys.argv[2]); c,A=pho(a); _,B=pho(b); d=A-B; d-=np.median(d[(c>300)&(c<3000)]); d=np.convolve(np.pad(d,2,'edge'),[.1,.22,.36,.22,.1],'valid'); d=np.clip(d,-G,G); d[c>14000]=np.minimum(d[c>14000],0)
h=firwin2(2049,np.r_[0,c,SR/2]/(SR/2),10**(np.r_[d[0],d,d[-1]]/20)); y=fftconvolve(b,h,'same'); y*=.7/np.abs(y).max(); wavfile.write(sys.argv[3],SR,(y*32767).astype('i2')); print('bu dB',dict(zip(c.astype(int)[::4],d.round(1)[::4])))

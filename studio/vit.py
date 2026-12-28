# Tiếng vịt "QUẠC!" rõ chữ: lấy tiếng người nói "quạc" (python3 vit.py <file> <từ> <đến>), nâng cả cao độ lẫn khoang miệng cho ra giọng vịt, thêm dây thanh rè kiểu vịt trượt từ "qu" (tối) sang "a" (sáng). Ra out/giong/CAP.wav, nen.py dùng cho mục "cap"
import sys,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,iirpeak,lfilter
from giong_sach import SR,bell,got,rms,keo
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{f}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype('f8')[int((a-.02)*SR):int((b+.03)*SR)]
r=1.35; x=keo(x,.30*r/(len(x)/SR),0,.05); n=int(len(x)/r); x=np.interp(np.arange(n)*r,np.arange(len(x)),x); x/=rms(x)   # khoang miệng nhỏ như vịt
e=np.sqrt(np.convolve(x**2,np.ones(500)/500,'same')); u=np.arange(n)/n; f0=300+110*np.sin(np.pi*np.minimum(1,u*1.25))-50*u; q=np.cumsum(f0)/SR; p=(q%1<.18).astype(float)-.18
def mui(L):
    y=np.zeros(n)
    for c,Q,g in L: B,A=iirpeak(c,Q,SR); y+=g*lfilter(B,A,p)
    return y/rms(y)
k=np.clip((u-.12)/.22,0,1); k=k*k*(3-2*k); y=(1-k)*mui([(650,4,1),(1000,6,.6)])+k*mui([(1250,5,1),(2050,7,.9),(3100,8,.5)]); y=y/rms(y)*e   # "qu" -> "a"
z=.70*x+.62*y; z=sosfilt(butter(2,320,'high',fs=SR,output='sos'),z); z=bell(bell(z,1350,1.2,4),2600,1,4); z=got(z,8); m=int(.006*SR); z[:m]*=np.linspace(0,1,m); z[-3*m:]*=np.linspace(1,0,3*m); wavfile.write('out/giong/CAP.wav',SR,(z/np.abs(z).max()*.9).astype('f4')); print('dai %.2f'%(n/SR))
s=np.array([(np.abs(np.fft.rfft(z[i:i+1200]*np.hanning(1200)))**2) for i in range(0,n-1200,int(.03*SR))]); F=np.fft.rfftfreq(1200,1/SR); print('trong tam pho (Hz) moi 30ms',[int((q*F).sum()/q.sum()) for q in s])

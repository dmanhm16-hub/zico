# Tiếng vịt "CẠP!" rõ chữ: lấy tiếng người nói "cạp" (python3 vit.py <file> <từ> <đến>), nâng cả cao độ lẫn khoang miệng cho ra giọng vịt, thêm tiếng rung mũi. Ra out/giong/CAP.wav, nen.py dùng cho mục "cap"
import sys,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,iirpeak,lfilter
from giong_sach import SR,bell,got,chan,rms
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{f}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype('f8')[int((a-.02)*SR):int((b+.03)*SR)]
from giong_sach import keo
x=keo(x,1.4,0,.03); r=1.42; n=int(len(x)/r); x=np.interp(np.arange(n)*r,np.arange(len(x)),x); x/=rms(x)   # nhanh và cao hơn: khoang miệng nhỏ như vịt
e=np.sqrt(np.convolve(x**2,np.ones(500)/500,'same')); u=np.arange(n)/n; f0=330+90*np.sin(np.pi*np.minimum(1,u*1.3))-60*u; q=np.cumsum(f0)/SR; p=(q%1<.18).astype(float)-.18   # dây thanh vịt: xung hẹp, giàu hoạ âm
y=np.zeros(n)
for c,Q,g in((1150,5,1),(2050,7,.9),(3100,8,.5)): B,A=iirpeak(c,Q,SR); y+=g*lfilter(B,A,p)
y=y/rms(y)*e; z=.62*x+.70*y; z=sosfilt(butter(2,420,'high',fs=SR,output='sos'),z); z=bell(bell(z,1300,1.2,5),2600,1,4); z=got(z,8); m=int(.006*SR); z[:m]*=np.linspace(0,1,m); z[-3*m:]*=np.linspace(1,0,3*m); wavfile.write('out/giong/CAP.wav',SR,(z/np.abs(z).max()*.9).astype('f4')); print('CAP dai %.2f'%(n/SR))

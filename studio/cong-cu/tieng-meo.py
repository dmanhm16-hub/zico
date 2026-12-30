# tieng-meo.py : tổng hợp tiếng mèo rừ rừ (RU.wav) và "meo" nhỏ xíu (MEO.wav) vào out/giong/
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=48000; r=np.random.default_rng(3); bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def ru(dur):
    t=np.arange(int(dur*SR))/SR; tho=.5-.5*np.cos(2*np.pi*t/1.5); f=24+2.5*np.sin(2*np.pi*t/3.0); ph=2*np.pi*np.cumsum(f)/SR; xung=np.clip(np.cos(ph),0,1)**3
    n=r.standard_normal(len(t)); return (bp(n,70,260)*1.0+bp(n,260,900)*.45+bp(n,900,2400)*.10)*xung*(.35+.65*tho)
def meo(dur=.62):
    t=np.arange(int(dur*SR))/SR; u=t/dur; f0=np.interp(u,[0,.25,.6,1],[520,760,690,470]); ph=2*np.pi*np.cumsum(f0)/SR; x=sum(np.sin(k*ph)/k**1.1 for k in range(1,14)); F1=np.interp(u,[0,.35,1],[420,950,480]); F2=np.interp(u,[0,.35,1],[2300,1700,1000]); y=np.zeros_like(x); H=1024
    for i in range(0,len(x),H//2):
        s=x[i:i+H]; 
        if len(s)<H: break
        X=np.fft.rfft(s*np.hanning(H)); q=np.fft.rfftfreq(H,1/SR); g=np.exp(-((q-F1[i])/220)**2)+.55*np.exp(-((q-F2[i])/320)**2)+.05; y[i:i+H]+=np.fft.irfft(X*g)
    return y*np.sin(np.pi*np.clip(u*1.02,0,1))**.6
for n,x in(('RU',ru(6.0)),('MEO',meo())): x=x/np.abs(x).max()*.7; wavfile.write(f'out/giong/{n}.wav',SR,(x*32767).astype('i2'))

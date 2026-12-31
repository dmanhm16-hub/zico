# tiếng mưa: nền xì xào + giọt lộp độp. Ra out/giong/MUA.wav
import numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000; R=np.random.default_rng(5); n=sr*9
x=R.normal(size=n); f=lambda lo,hi:sosfilt(butter(2,[lo,hi],'band',fs=sr,output='sos'),x)
y=.55*f(900,3200)+.35*f(3200,8000)+.5*f(200,600)*.5; y*=1+.18*np.sin(np.arange(n)/sr*1.7)
for i in range(520):
    a=int(R.uniform(0,n-3000)); q=R.uniform(700,2600); t=np.arange(2400)/sr; y[a:a+2400]+=R.uniform(.2,.9)*np.sin(2*np.pi*q*t*(1+1.2*t))*np.exp(-t*R.uniform(90,220))
y/=np.abs(y).max(); sf.write('out/giong/MUA.wav',(y*.7).astype('f4'),sr)

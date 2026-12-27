# Nền + SFX tổng hợp (không dùng nhạc có bản quyền). Có file giọng đọc: python3 audio.py giong.wav
import json,sys,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
sr=44100; m=json.load(open('out/meta.json')) ; n=int(m['dur']*sr); t=np.arange(n)/sr; rng=np.random.default_rng(1)
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=sr,output='sos'),x); hp=lambda x,f:sosfilt(butter(2,f,'high',fs=sr,output='sos'),x)
cuts=m['cuts']; turn=cuts[-1]; k=1/(1+np.exp(-(t-turn)*6))
pad=lambda fs:sum(np.sin(2*np.pi*f*t+np.sin(2*np.pi*.2*t+i))+.3*np.sin(4*np.pi*f*t) for i,f in enumerate(fs))/len(fs)
x=.20*pad([69.3,103.8,138.6,164.8])*(1-k)+.20*pad([138.6,174.6,207.7,277.2])*k      # thứ -> trưởng ở cú lật
x+=.05*lp(rng.normal(size=n),500)*(1+.5*np.sin(2*np.pi*.3*t))                         # gió đêm
def add(at,s,g):
    i=max(0,int(at*sr)); s=s[:max(0,n-i)]; x[i:i+len(s)]+=g*s
e=lambda d:np.arange(int(d*sr))/sr
for c in cuts[1:]:
    q=e(.32); add(c-.2,hp(rng.normal(size=len(q)),900)*np.sin(np.pi*q/.32)**2,.07)    # whoosh đón trước cú cắt
q=e(.9); boom=np.sin(2*np.pi*(45*q+30*(1-np.exp(-q*14))/14*4))*np.exp(-q*5)
add(cuts[2],boom,.5); add(cuts[3],boom,.35)
q=e(1.4); add(cuts[3]+.3,sum(np.sin(2*np.pi*f*q)*np.exp(-q*4) for f in(1108,1661,2217))/3,.10)
for s in np.arange(.05,cuts[1],.238): q=e(.09); add(s,lp(rng.normal(size=len(q)),700)*np.exp(-q*45),.5)  # bước chân ướt
x*=np.minimum(1,t/.05)*np.minimum(1,(m['dur']-t)/.4)
wavfile.write('out/bed.wav',sr,(x/np.abs(x).max()*.8*32767).astype(np.int16))
v=sys.argv[1] if len(sys.argv)>1 else None
f='loudnorm=I=-14:TP=-1:LRA=3'
cmd=['ffmpeg','-v','error','-y','-i','out/bed.wav']
if v: cmd+=['-i',v,'-filter_complex',f'[1:a]asplit[a][b];[0:a]volume=-10dB[c];[c][a]sidechaincompress=threshold=.05:ratio=4[d];[d][b]amix=2:normalize=0,{f}']
else: cmd+=['-af',f]
subprocess.run(cmd+['-ar','44100','out/audio.wav'],check=True)

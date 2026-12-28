# Tiếng cả xóm la (tập 8), ghép từ 2 giọng rời CS1, CS2 → out/giong/CSD.wav: "Cá sấu!" giây 0, 1, 2 ; "Tèo ơi!" 3.2 ; "Tèo?!" 4.6 ; "Voi!" 5.7
import subprocess,numpy as np
from scipy.io import wavfile
SR=44100; R=np.random.default_rng(8)
M={'CS1':[(.12,.66),(1.58,2.07),(3.02,3.50),(4.71,5.31),(6.32,6.60),(7.62,8.13)],'CS2':[(.15,.70),(1.60,2.12),(3.07,3.63),(4.76,5.41),(6.38,6.80),(7.83,8.24)]}; T={}
for f,ms in M.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{f}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')
    for i,(a,b) in enumerate(ms): y=x[int((a-.03)*SR):int((b+.10)*SR)].copy(); n=int(.02*SR); y[:n]*=np.linspace(0,1,n); y[-3*n:]*=np.linspace(1,0,3*n); T[f,i]=y/np.sqrt((y**2).mean())*.1
doi=lambda y,st:np.interp(np.arange(0,len(y)-1,2**(st/12)),np.arange(len(y)),y)
o=np.zeros(int(6.6*SR))
for i,t in enumerate((0.1,1.1,2.1,3.3,4.7,5.8)):
    for f,s in [('CS1',0),('CS1',-2),('CS1',1.5),('CS2',0),('CS2',-2.6),('CS2',1.6),('CS2',-4)]: y=doi(T[f,i],s+R.uniform(-.25,.25)); k=int((t+R.uniform(0,.06))*SR); o[k:k+len(y)]+=y*R.uniform(.6,1)
wavfile.write('out/giong/CSD.wav',SR,(o/np.abs(o).max()*.8).astype('f4'))

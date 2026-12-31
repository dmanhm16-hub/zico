import sys; sys.path.insert(0,'/home/user/zico/studio'); import numpy as np,subprocess
from scipy.io import wavfile
from giong_sach import SR,keo
def lay(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype('f8')
def lam(f,ra,voc,cao,nhanh):
    x=lay(f); n=int(len(x)/voc); y=np.interp(np.arange(n)*voc,np.arange(len(x)),x); y=keo(y,voc/nhanh,cao-12*np.log2(voc)*0,.0)
    y=y/np.abs(y).max()*.8; wavfile.write('q0.wav',SR,y.astype('f4')); subprocess.run(['ffmpeg','-v','error','-y','-i','q0.wav','-af','equalizer=f=4300:t=q:w=1:g=3,equalizer=f=170:t=q:w=1:g=-2,loudnorm=I=-16:TP=-1.5','-ar','44100',ra])
for v,c in [(1.05,0),(1.05,1.2),(1.08,0),(1.03,1)]: lam('1-giong-moi-ke-chuyen.mp3',f'c{int(v*100)}_{int(c*10)}.wav',v,c,1.22)

# cả xóm hát theo: kéo tiếng "ò" thu sẵn của Tèo, ông Sáu, bà Tư về đúng năm nốt -> out/giong/HOP.wav (nhịp 1)
import numpy as np, parselmouth, subprocess
from parselmouth.praat import call
from scipy.io import wavfile
SR=44100; RIF=[0,.36,.72,1.08,1.50]; D=[.33,.33,.34,.40,.70]; IV=(0,0,4,6,0); o=np.zeros(int(2.6*SR))
for f,a,b,goc,g,tre in(('N22T',22.92,23.57,60,1,.010),('N22S',15.75,16.34,48,1.1,.035),('N22B',7.29,8.07,60,.9,.022)):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{f}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').astype(float)[int(a*SR):int(b*SR)]; s=parselmouth.Sound(x/np.abs(x).max()*.8,SR); d0=len(x)/SR; print(f,'f0',round(float(np.nanmedian(np.where((p:=s.to_pitch(pitch_floor=70,pitch_ceiling=450).selected_array['frequency'])>0,p,np.nan))),1))
    for i,(r,d,iv) in enumerate(zip(RIF,D,IV)):
        m=call(s,'To Manipulation',.01,70,500); pt=call('Create PitchTier','p',0,d0); hz=440*2**((goc+iv-69)/12)
        for u in np.linspace(0,1,14): call(pt,'Add point',u*d0,hz*2**((-1.0*np.exp(-u*9)+.22*np.sin(u*d*33)*(u>.35))/12))
        dt=call('Create DurationTier','d',0,d0); call(dt,'Add point',0,d/d0); call([pt,m],'Replace pitch tier'); call([dt,m],'Replace duration tier'); y=call(m,'Get resynthesis (overlap-add)').values[0]; n=len(y); q=np.arange(n)/SR; y=y/np.sqrt((y**2).mean())*np.minimum(1,q/.03)*np.clip((n/SR-q)/.07,0,1); k=int((r+tre)*SR); o[k:k+n]+=y*g*(1.15 if i==3 else 1)
wavfile.write('out/giong/HOP.wav',SR,(o/np.abs(o).max()*.8).astype('f4'))

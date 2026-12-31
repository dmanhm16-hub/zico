# độ to từng cảnh: cả bản, giọng, nhạc, phần còn lại (dB RMS) và đỉnh
import json,sys,numpy as np
from scipy.io import wavfile
J=json.load(open('scenes/an-com-dung.giong.json')); rd=lambda f:wavfile.read(f)
sr,x=rd('out/am-thanh-ac.wav'); x=x.astype('f8')/32768; s2,v=rd('out/audio.wav'); v=v.astype('f8')/32768
_,m=rd('out/nen-nhac.wav'); db=lambda a:20*np.log10(np.sqrt((a**2).mean())+1e-9); t=0; print('nan',np.isnan(x).any())
for i,j in enumerate(J):
    a,b=int(t*sr),int((t+j['dur'])*sr); t+=j['dur']; w=x[a:b]; h=int(.1*sr); y=(w**2).mean(1); k=[10*np.log10(y[q:q+h].mean()+1e-9) for q in range(0,len(y)-h,h)]
    print(i+1,'ca %.0f  giong %.0f  nhac %.0f  to nhat %.0f  nho nhat %.0f'%(db(w),db(v[a:b]),db(m[a:b]),max(k),min(k)),end=' | ' if i%2==0 else '\n')

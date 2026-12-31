import safeload,librosa,numpy as np,soundfile as sf
x,sr=librosa.load('ref.mp3',sr=44100,mono=True); d,_=librosa.load('refdn.wav',sr=16000)
r=20*np.log10(librosa.feature.rms(y=d,frame_length=480,hop_length=160)[0]+1e-6); sp=r>np.percentile(r,90)-28
# khoảng nghỉ >=0.12s trong 90-120s
P=[];s=None
for i in range(9000,12000):
    if not sp[i] and s is None: s=i
    if sp[i] and s is not None:
        if i-s>=12: P.append((s/100,i/100))
        s=None
rx=20*np.log10(librosa.feature.rms(y=librosa.resample(x,orig_sr=sr,target_sr=16000),frame_length=480,hop_length=160)[0]+1e-6)
for a,b in P: print('nghi %.2f-%.2f (%.2fs) nen %.0f dB'%(a,b,b-a,np.median(rx[int(a*100)+2:int(b*100)-1])))

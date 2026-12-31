# Tìm các đoạn 6-20s ít nhạc nền nhất: so mức giữa các tiếng (p8) với mức tiếng nói (p90), trên bản gốc
import librosa,numpy as np
x,sr=librosa.load('ref.mp3',sr=16000,mono=True); d,_=librosa.load('refdn.wav',sr=16000); n=min(len(x),len(d)); x,d=x[:n],d[:n]
h=160; R=lambda s:20*np.log10(librosa.feature.rms(y=s,frame_length=480,hop_length=h)[0]+1e-6)
rx,rd=R(x),R(d); sp=rd>np.percentile(rd,90)-30
out=[]
for a in range(0,len(rx)-1500,100):
    s=slice(a,a+1500); g=rx[s][(~sp[s])&(rx[s]>-75)]; v=rx[s][sp[s]]
    if len(g)>40 and sp[s].mean()>.55: out.append((np.median(v)-np.median(g),a/100,sp[s].mean(),np.median(v),np.median(g)))
out.sort(reverse=True)
for o in out[:12]: print('hieu so %.1f dB  t=%.0f-%.0f  noi %.2f  tieng %.0f  nen %.0f'%(o[0],o[1],o[1]+15,*o[2:]))
print('trung vi toan file %.1f'%np.median([o[0] for o in out]))

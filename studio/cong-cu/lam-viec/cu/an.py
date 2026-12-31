import cv2,numpy as np,librosa,sys
y,sr=librosa.load('a.wav',sr=22050)
r=librosa.feature.rms(y=y,frame_length=sr,hop_length=sr)[0]
print('rms dB/s',np.round(20*np.log10(r+1e-6)).astype(int).tolist())
H,P=librosa.effects.hpss(y)
print('tempo',librosa.feature.tempo(y=P,sr=sr))
for a,b in((0,45),(45,104)):
  c=librosa.feature.chroma_cqt(y=H[a*sr:b*sr],sr=sr).mean(1);print(a,b,dict(zip('C C# D D# E F F# G G# A A# B'.split(),c.round(2))))
f,v,_=librosa.pyin(y[:25*sr],fmin=70,fmax=400,sr=sr)
print('f0 pct',np.nanpercentile(f,[10,50,90]))
cap=cv2.VideoCapture('in.mp4')
for t in(1,24.5,31.9,55,75,98,102):
  cap.set(0,t*1000);_,im=cap.read();s=cv2.resize(im,(90,160)).reshape(-1,3).astype(np.float32)
  _,l,c=cv2.kmeans(s,5,None,(3,20,1),2,cv2.KMEANS_PP_CENTERS);n=np.bincount(l.ravel(),minlength=5)
  print(t,[('#%02x%02x%02x'%tuple(int(x) for x in c[i][::-1]),round(float(n[i]/len(s)),2)) for i in n.argsort()[::-1]])

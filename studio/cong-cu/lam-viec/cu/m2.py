import cv2,numpy as np,librosa
from multiprocessing import Pool
# 1) mọi khung ở điểm chuyển
def seg(k,a,b,sz=108,cols=18):
    s=np.load(f'st/{k}.npy')[a:b]; o=[]
    for i,f in enumerate(s):
        f=cv2.resize(f[25:185,20:180],(sz,sz),interpolation=3); f=np.clip(255*(f/255.)**.7,0,255).astype(np.uint8); cv2.putText(f,f'{k}{a+i}',(3,12),0,.4,(0,255,255),1); o.append(f)
    while len(o)<cols: o.append(np.zeros((sz,sz,3),np.uint8))
    return np.hstack(o[:cols])
cv2.imwrite('g/t1.jpg',np.vstack([seg('A',8,26),seg('A',42,60),seg('F',4,22),seg('P',8,26),seg('R',4,22),seg('R',22,40),seg('Q',52,70),seg('E',8,26)]))
# 2) độ mở miệng vs âm lượng (E,T,A,B1): đếm pixel đỏ/tối vùng miệng
y,sr=librosa.load('a.wav',sr=22050); hop=sr//30; S=np.abs(librosa.stft(y,hop_length=hop,n_fft=2048)); fq=librosa.fft_frequencies(sr=sr); e=np.sqrt((S[(fq>300)&(fq<3400)]**2).mean(0))
T0={'A':8.7,'B1':18.15,'E':89.15,'T':91.85,'R':57.7}; box={'A':(95,150,60,150),'B1':(95,160,60,150),'E':(105,160,60,140),'T':(100,165,60,140),'R':(110,165,70,150)}
for k in T0:
    s=np.load(f'st/{k}.npy'); a=round(T0[k]*30); y0,y1,x0,x1=box[k]; m=[]
    for f in s:
        h=cv2.cvtColor(f[y0:y1,x0:x1],cv2.COLOR_BGR2LAB).astype(int); r=(h[...,1]>158)|(h[...,0]<60); m.append(r.sum())
    m=np.array(m,float); best=max(((np.corrcoef(m,e[a+l:a+l+len(m)])[0,1],l) for l in range(-8,9)))
    ch=np.abs(np.diff(m))>m.std()*.25; print(k,'tương quan miệng~âm lượng r=%.2f lệch %d khung'%best,'| đổi hình %.1f lần/giây'%(ch.mean()*30))
# 3) chớp mắt: độ sáng vùng mắt từng khung
for k in ['0','A','B1','B2','C','E','F','H','J','P','Q','R','T']:
    s=np.load(f'st/{k}.npy'); v=np.array([np.percentile(cv2.cvtColor(f[60:115,50:150],6),93)-np.median(cv2.cvtColor(f[60:115,50:150],6)) for f in s]); th=np.median(v)*.45; c=v<th; runs=[];i=0
    while i<len(c):
        if c[i]:
            j=i
            while j<len(c) and c[j]: j+=1
            runs.append((i,j-i)); i=j
        else: i+=1
    print('chớp',k,len(s),runs)

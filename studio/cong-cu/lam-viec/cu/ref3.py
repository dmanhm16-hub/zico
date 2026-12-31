import librosa,numpy as np,sys
from concurrent.futures import ProcessPoolExecutor
def ana(a):
    f,o,d=a; x,sr=librosa.load(f,sr=16000,offset=o,duration=d); x=librosa.effects.preemphasis(x,coef=.5)
    f0,vo,p=librosa.pyin(x,fmin=70,fmax=420,sr=sr,frame_length=1024,hop_length=160); g=[]; seg=[]
    for i in range(len(f0)+1):
        if i<len(f0) and vo[i] and (not seg or abs(12*np.log2(f0[i]/seg[-1]))<1.2): seg.append(f0[i])
        else:
            if len(seg)>=8 and 12*np.log2(max(seg)/min(seg))>1.0: g+=seg   # >=80ms va co truot
            seg=[]
    return g
if __name__=='__main__':
    J=[('ref.wav',o,11) for o in range(0,165,11)]
    with ProcessPoolExecutor(4) as e: R=list(e.map(ana,J))
    for (f,o,d),g in zip(J,R): print(o,len(g),np.percentile(g,[10,50,90]).round() if len(g)>15 else '-')
    G=np.concatenate(R); print('CHUNG n=%d'%len(G),np.percentile(G,[5,10,25,50,75,90,95]).round()); h,b=np.histogram(12*np.log2(G/55),bins=np.arange(4,36,1)); 
    for a,n in zip(b,h): print('%4.0fHz %s'%(55*2**(a/12),'#'*int(60*n/h.max())))

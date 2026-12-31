import librosa,numpy as np
from concurrent.futures import ProcessPoolExecutor
def seg(x,sr=16000):
    xp=librosa.effects.preemphasis(x,coef=.5); f0,vo,_=librosa.pyin(xp,fmin=70,fmax=420,sr=sr,frame_length=1024,hop_length=160); keep=[];s=[]
    for i in range(len(f0)+1):
        if i<len(f0) and vo[i] and (not s or abs(12*np.log2(f0[i]/f0[s[-1]]))<1.2): s.append(i)
        else:
            if len(s)>=8 and 12*np.log2(max(f0[s])/min(f0[s]))>1: keep+=s
            s=[]
    M=librosa.feature.mfcc(S=librosa.power_to_db(librosa.feature.melspectrogram(y=x,sr=sr,n_fft=1024,hop_length=160,n_mels=40,fmin=150,fmax=6000)),n_mfcc=14)
    keep=[k for k in keep if k<M.shape[1]]; return f0[keep],M[1:,keep]
def run(a):
    n,o,d=a; x,_=librosa.load(n,sr=16000,offset=o,duration=d); return n,seg(x)
if __name__=='__main__':
    N='Charon Puck Fenrir Daniel Adrian Leo Atlas Minh'.split()
    J=[('ref.wav',o,10) for o in range(0,160,10)]+[(f'voi/{n}.wav',0,None) for n in N]
    with ProcessPoolExecutor(4) as e: R=list(e.map(run,J))
    rf=np.concatenate([r[1][0] for r in R[:16]]); RM=[r[1][1] for r in R[:16]]; rm=np.hstack(RM)
    st=lambda g:(np.median(g),12*np.log2(np.percentile(g,90)/np.percentile(g,10)))
    print('MAU F0 %.0f bien do %.1f'%st(rf)); mu=rm.mean(1); sd=rm.std(1)
    self=[np.sqrt((((m.mean(1)-mu)/sd)**2).mean()) for m in RM if m.shape[1]>80]; print('mau tu so voi chinh no (tung 10s) timbre %.2f±%.2f'%(np.mean(self),np.std(self)))
    for n,(_,(g,m)) in zip(N,R[16:]):
        a,b=st(g); print('%-8s F0 %.0f (%+.1f nua cung) bien do %.1f  lech am sac %.2f  n=%d'%(n,a,12*np.log2(a/np.median(rf)),b,np.sqrt((((m.mean(1)-mu)/sd)**2).mean()),len(g)))

import safeload,sys,glob,os,numpy as np,librosa,torch
from concurrent.futures import ProcessPoolExecutor
def f0rng(x,sr=16000):
    xp=librosa.effects.preemphasis(x,coef=.5); f0,vo,_=librosa.pyin(xp,fmin=70,fmax=420,sr=sr,frame_length=1024,hop_length=160); keep=[];s=[]
    for i in range(len(f0)+1):
        if i<len(f0) and vo[i] and (not s or abs(12*np.log2(f0[i]/f0[s[-1]]))<1.2): s.append(i)
        else:
            if len(s)>=8 and 12*np.log2(max(f0[s])/min(f0[s]))>1: keep+=s
            s=[]
    return f0[keep]
def rate(x,sr=16000): # so dinh am tiet / giay co tieng
    from scipy.signal import butter,sosfiltfilt,find_peaks
    e=sosfiltfilt(butter(4,[300,3000],'band',fs=sr,output='sos'),x)**2; e=np.sqrt(np.maximum(sosfiltfilt(butter(2,9,fs=sr,output='sos'),e),1e-12))[::160]; d=20*np.log10(e/np.percentile(e,97)+1e-6)
    p,_=find_peaks(d,height=-22,prominence=2,distance=7); return len(p)/max(.1,(d>-28).mean()*len(x)/sr)
def ltas(x):
    S=librosa.feature.melspectrogram(y=x,sr=16000,n_fft=1024,hop_length=256,n_mels=24,fmin=200,fmax=7000); r=S.sum(0); L=10*np.log10(S[:,r>np.percentile(r,55)].mean(1)+1e-12); return L-L.mean()
def one(a): f,o,d=a; x,_=librosa.load(f,sr=16000,offset=o,duration=d); return f0rng(x),rate(x),ltas(x)
if __name__=='__main__':
    from resemblyzer import VoiceEncoder
    E=VoiceEncoder('cpu',verbose=False); N=lambda x:x*(.05/np.sqrt(np.mean(x**2)+1e-9)); D=sys.argv[1]; fs=sorted(glob.glob(D+'/*.wav'))
    r,_=librosa.load('refdn.wav',sr=16000); z=np.load('refemb.npz'); ED=z['ED']; cen=ED.mean(0); cen/=np.linalg.norm(cen)
    J=[('refdn.wav',o,10) for o in range(0,160,10)]+[(f,0,None) for f in fs]
    with ProcessPoolExecutor(4) as e: R=list(e.map(one,J))
    RR=R[:16]; g=np.concatenate([a[0] for a in RR]); rt=[a[1] for a in RR]; LT=np.array([a[2] for a in RR]); lt=LT.mean(0); m=np.median(g); rg=lambda g:12*np.log2(np.percentile(g,90)/np.percentile(g,10))
    b=[]
    for o in range(0,160,8):
        x=r[o*16000:(o+7)*16000]; w=z['w'][:,0]; far=ED[(w<o-3)|(w>o+7)].mean(0); b.append(E.embed_utterance(N(x))@(far/np.linalg.norm(far)))
    print('MOC cung nguoi (7s): giong %.3f, thap nhat %.3f | F0 %.0f bien do %.1f | nhip %.2f±%.2f | pho %.1f±%.1f dB'%(np.median(b),min(b),m,rg(g),np.mean(rt),np.std(rt),np.mean([np.sqrt(((a-lt)**2).mean()) for a in LT]),np.std([np.sqrt(((a-lt)**2).mean()) for a in LT])))
    print('pho mau',lt.round().astype(int))
    out=[]
    for f,(a,rr,l) in zip(fs,R[16:]):
        x,_=librosa.load(f,sr=16000); out.append((E.embed_utterance(N(x))@cen,os.path.basename(f)[:-4],np.median(a),12*np.log2(np.median(a)/m),rg(a),rr,np.sqrt(((l-lt)**2).mean())))
    for o in sorted(out,reverse=True): print('%.3f %-14s F0 %3.0f (%+.1f) bd %4.1f nhip %.2f pho %.1f'%o)

import numpy as np,soundfile as sf
from scipy.signal import stft,find_peaks
sr=44100; x=(sf.read('khac.wav')[0]+sf.read('tram.wav')[0]).mean(1); hop=220
f,t,Z=stft(x,sr,nperseg=2048,noverlap=2048-hop); M=np.log1p(300*np.abs(Z)); o=np.maximum(0,M[:,2:]-M[:,:-2])[(f>80)&(f<6000)].sum(0); fr=sr/hop
o=o-np.convolve(o,np.ones(81)/81,'same'); p,_=find_peaks(o,height=np.percentile(o,88),distance=int(.09*fr)); T=(p+1)/fr
I=np.diff(T); print('so tieng gay',len(T),'khoang cach (ms) pho bien',np.histogram(I*1000,bins=[90,130,170,190,210,230,260,300,360,390,410,430,460,520,650,900,2000]))
# phách bám theo từng cửa sổ 8 giây
for a in range(0,104,8):
    s=o[int(a*fr):int((a+10)*fr)]; s=np.maximum(s,0); b=np.arange(120,170,.25); best=[]
    for B in b:
        P=60/B*fr; ph=np.arange(0,P,2); v=[s[(np.arange(q,len(s)-1,P)).astype(int)].mean() for q in ph]; best.append((max(v),B,ph[int(np.argmax(v))]/fr+a))
    print(a,'bpm %.1f pha %.2f'%max(best)[1:],end=' | ')
print()
N='C C# D Eb E F F# G Ab A Bb B'.split(); nm=lambda m:N[int(round(m))%12]+str(int(round(m))//12-1)
F,TT,Y=stft(x,sr,nperseg=8192,noverlap=8192-441); Y=np.abs(Y)
def not_(a,lo,hi,k):
    i=int((a+.10)*100); s=Y[:,max(0,i-3):i+6].mean(1); m=np.where((F>lo)&(F<hi))[0]; pk,_=find_peaks(s[m]); pk=pk[np.argsort(-s[m][pk])][:k]; return sorted((round(69+12*np.log2(F[m][q]/440)),round(float(20*np.log10(s[m][q]+1e-9)))) for q in pk)
print('ONSET: tram(60-200) | giua/cao(200-2200)')
for a in T[(T>0)&(T<9)]: print(f'{a:5.2f}',' '.join(nm(m)+f'({d})' for m,d in not_(a,60,205,2)),'|',' '.join(nm(m)+f'({d})' for m,d in not_(a,205,2200,6)))
print('---- 28-36s')
for a in T[(T>29)&(T<37)]: print(f'{a:5.2f}',' '.join(nm(m)+f'({d})' for m,d in not_(a,60,205,2)),'|',' '.join(nm(m)+f'({d})' for m,d in not_(a,205,2200,6)))
# độ ngân và độ sáng của tiếng gảy
c=[];d=[]
for a in T:
    i=int(a*100)+2
    if i+45<Y.shape[1]: e=(Y[:,i:i+45]**2).sum(0); d.append(10*np.log10(e[30]/e.max())); s=Y[:,i:i+4].mean(1); c.append((F*s).sum()/s.sum())
print('sau 0.3 giay con',round(np.median(d),1),'dB; do sang luc gay',round(np.median(c)),'Hz')
st=sf.read('khac.wav')[0]; print('do rong stereo (S/M dB)',round(20*np.log10((st[:,0]-st[:,1]).std()/(st[:,0]+st[:,1]).std()),1))

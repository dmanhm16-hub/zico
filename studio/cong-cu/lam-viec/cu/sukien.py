import numpy as np,soundfile as sf
from scipy.signal import stft,find_peaks
sr=44100; N='C C# D Eb E F F# G Ab A Bb B'.split(); nm=lambda f:N[int(round(69+12*np.log2(f/440)))%12]+str(int(round(69+12*np.log2(f/440)))//12-1)
x=sf.read('nhac.wav')[0].mean(1); v=sf.read('loi.wav')[0]
h=441; e=np.array([np.sqrt((x[i:i+882]**2).mean()) for i in range(0,len(x)-882,h)]); L=20*np.log10(e+1e-6); base=np.array([np.percentile(L[max(0,i-150):i+150],20) for i in range(len(L))])
# sự kiện: vượt nền 9 dB
on=L>base+9; E=[]; i=0
while i<len(on):
    if on[i]:
        j=i
        while j<len(on) and on[j:j+12].any(): j+=1
        E.append((i,j)); i=j
    i+=1
print('nen (tieng dong nen) dB tung 6s:',[round(float(np.percentile(L[a*600:(a+1)*600],20)),0) for a in range(14)])
f,t,Z=stft(x,sr,nperseg=4096,noverlap=4096-441); A=np.abs(Z)
for a,b in E:
    if b-a<4: continue
    s=A[:,a:b]; P=(s**2).mean(1); c=(f*P).sum()/P.sum(); fl=np.exp(np.log(P[20:900]+1e-14).mean())/P[20:900].mean(); q=(f>150)&(f<4500)
    pk=[]
    for k in range(a,b,max(1,(b-a)//7)): z=A[q,k]; pk.append(nm(f[q][z.argmax()]))
    print(f'{a/100:6.2f}s dai {(b-a)/100:4.2f} dinh {L[a:b].max():4.0f} dB  sang {c:5.0f}Hz  {"NOT NHAC" if fl<.02 else "TIENG DONG"}  tram {100*P[f<120].sum()/P.sum():3.0f}%  {" ".join(pk)}')

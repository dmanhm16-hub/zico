# Chỗ nào nhạc lấn lời: python3 cong-cu/lan.py <phim> out/am-thanh.wav (cần out/audio.wav của đúng phim đó)
import numpy as np,json,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
P=sys.argv[1]; J=json.load(open(f'scenes/{P}.giong.json')); T=np.cumsum([0]+[j['dur'] for j in J])
sr,x=wavfile.read(sys.argv[2]); x=x.mean(1)/32768; sv,v=wavfile.read('out/audio.wav'); v=v/32768; q=x[sr*5:sr*15]; C=[(q@v[sr*5-k:sr*15-k],k) for k in range(-400,800)]; k=max(C)[1]; x=x[k:] if k>=0 else x; v=v if k>=0 else v[-k:]; n=min(len(x),len(v)); x,v=x[:n],v[:n]; print("tre",k)
s=butter(4,[300,3400],'band',fs=sr,output='sos'); a=sosfiltfilt(s,x); b=sosfiltfilt(s,v)
g=(a@b)/(b@b); d=a-g*b; w=int(.12*sr); m=n//w; e=lambda y:10*np.log10((y[:m*w].reshape(m,w)**2).mean(1)+1e-9); V=e(g*b); D=e(d); on=V>V.max()-22
print('giong tb %.1f, nen tb %.1f'%(V[on].mean(),D[on].mean()))
O=[(i*w/sr,V[i]-D[i]) for i in np.where(on)[0] if V[i]-D[i]<2]
for q,k in O: s=np.searchsorted(T,q,'right'); print('canh %d +%.2fs: hon %.1f dB'%(s,q-T[s-1],k),end=' | ')
print(); pk=[(round(10*np.log10((x[int(a0*sr):int(b0*sr)]**2).mean()),1)) for a0,b0 in zip(T,T[1:])]; print('muc tung canh',pk)

# đo độ GỒNG: f0, H1-H2 (thấp/âm = ép thanh quản), độ dốc phổ (1-4k so 0-1k; cao = gắt), HNR
import sys; sys.path.insert(0,'/home/user/zico/studio/cong-cu/lam-viec/cu'); import trong,numpy as np,parselmouth as pm
def g(f,a=None,b=None):
    s=pm.Sound(f).convert_to_mono(); s=s.extract_part(a,b) if a is not None else s; sr=s.sampling_frequency; x=s.values[0]; p=s.to_pitch_ac(pitch_floor=75,pitch_ceiling=700); F=p.selected_array['frequency']; T=p.xs(); h=[]; t=[]; n=int(.05*sr); m=np.abs(x).max()
    for f0,q in zip(F,T):
        i=int(q*sr)-n//2
        if f0<=0 or i<0 or i+n>len(x) or np.abs(x[i:i+n]).max()<.2*m: continue
        X=20*np.log10(np.abs(np.fft.rfft(x[i:i+n]*np.hanning(n),1<<15))+1e-9); fr=np.fft.rfftfreq(1<<15,1/sr); A=lambda c:X[(fr>c*.88)&(fr<c*1.12)].max(); h.append(A(f0)-A(2*f0)); P=10**(X/10); t.append(10*np.log10(P[(fr>1000)&(fr<4000)].sum()/P[(fr>70)&(fr<1000)].sum()))
    r=trong.do(f,a,b); return dict(f0=int(r['f0']),h1h2=round(float(np.median(h)),1),gat=round(float(np.median(t)),1),hnr=float(r['hnr']),shim=float(r['shim']))
if __name__=='__main__':
    G='/home/user/zico/studio/out/giong/'
    for z in sys.argv[1:]: n,*r=z.split(':'); print(z,g(G+n+'.wav',*[float(q) for q in r]))

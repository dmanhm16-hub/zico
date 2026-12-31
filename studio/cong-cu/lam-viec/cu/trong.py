# đo độ trong của giọng: HNR (dB, cao = trong), CPPS (cao = rõ, thấp = khàn/hơi), jitter, shimmer, đoạn có thanh
import parselmouth as pm, numpy as np, sys, warnings; warnings.filterwarnings('ignore')
from parselmouth.praat import call
def do(f,a=None,b=None):
    s=pm.Sound(f); s=s.convert_to_mono(); s=s.extract_part(a,b) if a is not None else s
    if s.sampling_frequency>44000: s=s.resample(24000)
    h=s.to_harmonicity_cc(.01,75,.1,1.0).values; h=h[h>-100]; p=s.to_pitch_ac(pitch_floor=75,pitch_ceiling=700); f0=p.selected_array['frequency']; f0=f0[f0>0]
    pp=call(s,'To PointProcess (periodic, cc)',75,700); j=call(pp,'Get jitter (local)',0,0,.0001,.02,1.3)*100; sh=call([s,pp],'Get shimmer (local)',0,0,.0001,.02,1.3,1.6)*100
    pc=call(s,'To PowerCepstrogram',60,.002,5000,50); c=call(pc,'Get CPPS','yes',.02,.0005,75,700,.05,'Parabolic',.001,.05,'Straight','Robust')
    return dict(hnr=round(np.mean(h),1),cpps=round(c,1),jit=round(j,2),shim=round(sh,1),f0=round(np.median(f0)),thanh=round(len(f0)*p.dx,2))
if __name__=='__main__':
    import json
    G='/home/user/zico/studio/out/giong/'
    for x in sys.argv[1:]:
        n,*r=x.split(':'); r=[float(q) for q in r]; print(x,do(G+n+'.wav',*r))

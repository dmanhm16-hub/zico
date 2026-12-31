import json,numpy as np,parselmouth as P,subprocess
from parselmouth.praat import call
def do(fn,W=None):
    t='/home/user/zico/studio/cong-cu/lam-viec/cu/pt.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',fn,'-ac','1','-ar','44100',t]); s=P.Sound(t)
    p=s.to_pitch_ac(.01,75,3,False,.03,.45,.01,.35,.14,450); f=p.selected_array['frequency']; v=f[f>0]; st=12*np.log2(v/np.median(v))
    it=s.to_intensity(75,.01); I=it.values[0]; hi=I[I>np.percentile(I,95)-25]
    pp=call(s,'To PointProcess (periodic, cc)',75,450); ji=call(pp,'Get jitter (local)',0,0,.0001,.02,1.3)*100; sh=call([s,pp],'Get shimmer (local)',0,0,.0001,.02,1.3,1.6)*100; h=call(call(s,'To Harmonicity (cc)',.01,75,.1,1),'Get mean',0,0)
    fm=s.to_formant_burg(.01,5,5200,.025,50); F=[]
    for i,x in enumerate(f):
        if x>0: q=[fm.get_value_at_time(k,p.get_time_from_frame_number(i+1)) for k in(1,2,3,4)]; F.append(q)
    F=np.nanmedian(np.array(F),0)
    sp=call(s,'To Spectrum','yes'); cg=call(sp,'Get centre of gravity',2)
    d=np.diff(st); 
    print(f'{fn:34s} f0 {np.median(v):.0f} | bien do nua cung 10-90: {np.percentile(st,10):+.1f}..{np.percentile(st,90):+.1f} | to nho {np.std(hi):.1f} dB | jitter {ji:.2f}% shimmer {sh:.1f}% HNR {h:.1f} | F1-4 {np.round(F)} | trong tam pho {cg:.0f}')
    return p,it
import glob
for f in ['mau2.wav']+sorted(glob.glob('c1*_*.wav')): do(f)
raise SystemExit
W=json.load(open('loi-mau.json')); g=[(W[i+1][1]-W[i][2],W[i][0]) for i in range(len(W)-1)]; ph=[x for x in g if x[0]>=.09]
D=sum(b-a for _,a,b in W); print('tieng',len(W),'ca bai %.2f/giay, khong ke nghi %.2f/giay'%(len(W)/(W[-1][2]-W[0][1]),len(W)/D))
pu=[(W[i+1][1]-W[i][2]) for i in range(len(W)-1) if W[i][0][-1] in '.?!']; co=[(W[i+1][1]-W[i][2]) for i in range(len(W)-1) if W[i][0][-1]==',']; print('nghi sau cau: TB %.2f max %.2f; sau phay: %.2f'%(np.mean(pu),max(pu),np.mean(co)))
S=[];c=[]
for w in W:
    c.append(w)
    if w[0][-1] in '.?!': S.append(c); c=[]
print('so cau',len(S),'tieng/cau TB %.1f'%np.mean([len(s) for s in S]))
def F0(a,b): v=[p.get_value_at_time(t) for t in np.arange(a,b,.01)]; v=[x for x in v if x==x]; return np.median(v) if v else np.nan
def IN(a,b): return np.nanmax([it.get_value(t) or np.nan for t in np.arange(a,b,.01)])
last=[(s[-1][2]-s[-1][1]) for s in S]; mid=[b-a for s in S for _,a,b in s[:-1]]; print('chu cuoi cau keo %.2fs, chu giua %.2fs'%(np.mean(last),np.mean(mid)))
base=np.nanmedian([F0(a,b) for _,a,b in W]); 
R=[]
for s in S: m=[F0(a,b) for _,a,b in s]; e=[IN(a,b) for _,a,b in s]; R.append((12*np.log2(np.nanmax(m)/base),12*np.log2(np.nanmedian(m)/base),np.nanmax(e),len(s)/(s[-1][2]-s[0][1]),' '.join(w[0] for w in s)))
E0=np.median([r[2] for r in R])
for r in sorted(R,key=lambda r:-r[0])[:9]: print('cao %+.1f giua %+.1f to %+.1f nhip %.1f'%(r[0],r[1],r[2]-E0,r[3]),r[4][:60])
print('--thap'); 
for r in sorted(R,key=lambda r:r[1])[:7]: print('cao %+.1f giua %+.1f to %+.1f nhip %.1f'%(r[0],r[1],r[2]-E0,r[3]),r[4][:60])

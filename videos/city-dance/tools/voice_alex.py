"""One raw take + word times -> vo at 262.5 words a minute. Pauses are cut to a breath; the dramatic ones are kept on top.
usage: voice_alex.py raw48.wav raw.json out_dir"""
import sys,json,numpy as np,soundfile as sf,pyloudnorm as pl
from pedalboard import time_stretch,Pedalboard,HighpassFilter,HighShelfFilter,Compressor,Limiter
x,r=sf.read(sys.argv[1]); W=json.load(open(sys.argv[2])); O=sys.argv[3]; x=x.astype(np.float32); WPM=262.5
DRAMA={'My':1.15,'And2':1.15,'The2':1.6,'Nobody':1.15,'Two':.8,'One':.55,'The6':.95,'Zero.':.3,'Here':.45,'Ballet.':.1,'Of':1.7,'And5':.6,'But':.45}      # room to dance
e=np.convolve(np.abs(x),np.ones(int(.02*r))/int(.02*r),'same'); q=e<.011; c=np.flatnonzero(np.diff(np.r_[0,q.astype(int),0])); G=[(a/r,b/r) for a,b in zip(c[::2],c[1::2]) if b-a>.10*r]
if G[0][0]<.05: x0=G[0][1]-.02; G=G[1:]
else: x0=0.
if G[-1][1]>len(x)/r-.05: x1=G[-1][0]+.03; G=G[:-1]
else: x1=len(x)/r
seg=[];a=x0
for g0,g1 in G: seg.append((a,g0+.025)); a=g1-.025
seg.append((a,x1)); seen={}; drama=[]
for w,s,_ in W:
    seen[w]=seen.get(w,0)+1; k=w+(str(seen[w]) if seen[w]>1 else '')
    if k in DRAMA: drama.append((s,DRAMA[k],k))
BR=.05; ex=[0]*len(seg)
for s,d,k in drama:
    i=min(range(len(seg)),key=lambda i:abs(seg[i][0]-s)); ex[i]=d; print('drama',k,round(s,2),'segment at',round(seg[i][0],2))
LAUGH=[(9.72,10.2),(20.45,20.98),(39.30,39.95)]; seg2=[]      # chuckle, gasp, sigh: cut short, they do not count as words
for i,(a,b) in enumerate(seg):
    if any(a>=l-.06 and b<=h+.08 for l,h in LAUGH): ex[i+1]+=0; seg2.append(None)
    else: seg2.append((a,b))
ex=[e for e,g in zip(ex,seg2) if g]; seg=[g for g in seg2 if g]
sp=sum(b-a for a,b in seg); target=len(W)/WPM*60-BR*(len(seg)-1); k=sp/target
print('segments',len(seg),'speech %.1f'%sp,'stretch %.2f'%k)
out=[];M=[];t=0.
for i,(a,b) in enumerate(seg):
    g=0 if i==0 else BR+ex[i]; out.append(np.zeros(int(g*r),np.float32)); t+=int(g*r)/r
    y=np.asarray(time_stretch(x[int(a*r):int(b*r)],r,stretch_factor=k)).ravel().astype(np.float32); f=int(.006*r); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); M.append((a,b,t,len(y)/r)); out.append(y); t+=len(y)/r
y=np.concatenate(out); y=Pedalboard([HighpassFilter(85),HighShelfFilter(4500,2,.7),Compressor(-24,2.6,3,80)])(y,r); y=y*10**((-15.5-pl.Meter(r).integrated_loudness(y))/20); y=np.asarray(Limiter(-1.5,50)(y.astype(np.float32),r)).ravel(); y=y*10**((-15-pl.Meter(r).integrated_loudness(y))/20)
def m(s):
    i=max((i for i in range(len(M)) if M[i][0]<=s+.03),default=0); a,b,t0,l=M[i]; return round(t0+min(max(s-a,0),b-a)/(b-a)*l,3)
w2=[[w,m(s),m(e)] for w,s,e in W]; json.dump(w2,open(O+'/words_fast.json','w')); sf.write(O+'/vo.wav',y,r)
tot=len(y)/r; print('dur %.2f'%tot,'wpm without drama %.1f'%(len(W)/(tot-sum(ex))*60),'overall %.1f'%(len(W)/tot*60),'LUFS %.1f'%pl.Meter(r).integrated_loudness(y),'peak %.2f'%np.abs(y).max())

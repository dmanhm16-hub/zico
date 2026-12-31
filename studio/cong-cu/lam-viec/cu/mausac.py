import numpy as np,subprocess,sys
def rd(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','44100','-'],capture_output=True).stdout,'f4')
def pho(x):
    n=8192; w=np.hanning(n); P=sum(np.abs(np.fft.rfft(x[i:i+n]*w))**2 for i in range(0,len(x)-n,n//2)); f=np.fft.rfftfreq(n,1/44100); c=[80,110,150,200,270,360,480,640,850,1130,1500,2000,2700,3600,4800,6400,8500]; r=np.array([10*np.log10(P[(f>=a/1.155)&(f<a*1.155)].sum()+1e-12) for a in c]); return c,r
c,a=pho(rd(S0:=sys.argv[1])); a-=a[4:12].mean(); print('Hz    ',c); print('mau   ',a.round(1).tolist())
for g in sys.argv[2:]: _,b=pho(rd(g)); b-=b[4:12].mean(); print('ta    ',b.round(1).tolist()); print('mau-ta',(a-b).round(1).tolist())

# so hai cách kéo dài: PSOLA (Praat) và rubberband mượt
import parselmouth as pm,numpy as np,subprocess,sys
from parselmouth.praat import call
sys.path.insert(0,'/home/user/zico/studio/cong-cu/lam-viec/cu'); import trong
from scipy.io import wavfile
SR=44100; G='/home/user/zico/studio/out/giong/'
def wav(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',G+n+'.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype('f8')
def psola(x,k,cao,c=.09):
    s=pm.Sound(x,SR); m=call(s,'To Manipulation',.005,90,600); d=call('Create DurationTier','d',0,s.duration)
    for t,v in ((0,1),(c,1),(c+.02,k),(s.duration,k)): call(d,'Add point',t,v)
    call([d,m],'Replace duration tier')
    if cao: p=call(m,'Extract pitch tier'); call(p,'Multiply frequencies',0,s.duration,2**(cao/12)); call([p,m],'Replace pitch tier')
    return call(m,'Get resynthesis (overlap-add)').values[0]
def rb(x,k,cao): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'rubberband=tempo={1/k}:pitch={2**(cao/12)}:formant=preserved:transients=smooth:window=long:phase=laminar:pitchq=quality','-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True).stdout,'<f4').astype('f8')
for n,a,b,k,c in (('LTT',2.4,2.92,2.6,1),('LTT',1.9,2.4,1.9,1),('LTH',6.54,6.87,2.9,1),('LTT',18.6,19.93,1.35,0),('LTT',23.38,23.82,1.7,5),('LTH',9.96,10.45,2.1,1)):
    x=wav(n)[int((a-.03)*SR):int((b+.09)*SR)]
    for q,y in (('goc',x),('psola',psola(x,k,c)),('rb',rb(x,k,c))): f='/home/user/zico/studio/cong-cu/lam-viec/cu/_t.wav'; wavfile.write(f,SR,(y/np.abs(y).max()*.6).astype('f4')); print(n,a,q,round(len(y)/SR,2),{u:float(v) for u,v in trong.do(f).items()})

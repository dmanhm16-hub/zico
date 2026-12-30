# chinh-giong.py vao.wav ra.wav Hz len_xuong tieng_phut so_tieng : chỉnh giọng tới đúng ba con số (PSOLA, giữ chất giọng)
# Nhịp: rút quãng nghỉ trước, phần còn thiếu mới đọc nhanh lên, nên không bị ríu chữ.
import sys,os,numpy as np,parselmouth
from parselmouth.praat import call
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import importlib; do=importlib.import_module('do-giong').do
vao,ra=sys.argv[1:3]; HZ,LX,WPM,N=float(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),int(sys.argv[6]); NGHI=.62
s=parselmouth.Sound(vao); x=s.values.mean(0); sr=s.sampling_frequency; H=int(.01*sr); e=np.sqrt((x[:len(x)//H*H].reshape(-1,H)**2).mean(1)); im=e<.035*np.percentile(e,98)
P=[]; i=0
while i<len(im):
    if im[i]:
        j=i
        while j<len(im) and im[j]: j+=1
        if (j-i)*.01>=.16: P.append((i*.01+.04,j*.01-.04))
        i=j
    else: i+=1
f0,_,_,T,_=do(s); nghi=sum(b-a for a,b in P if a>.05 and b<s.duration-.05)
def lam(st,g,k):
    m=call(s,'To Manipulation',.01,75,500); p=call(m,'Extract pitch tier'); call(p,'Formula',f'min(330,{f0}*2^({st}/12)*(self/{f0})^{g})'); call([p,m],'Replace pitch tier')
    d=call('Create DurationTier','d',0,s.duration); call(d,'Add point',0,k)
    for a,b in P:
        for t,v in((a-.012,k),(a+.012,NGHI*k),(b-.012,NGHI*k),(b+.012,k)):
            if 0<t<s.duration: call(d,'Add point',t,v)
    call([d,m],'Replace duration tier'); return call(m,'Get resynthesis (overlap-add)')
st,g,k=12*np.log2(HZ/f0),1.0,(N/WPM*60)/(T-nghi*(1-NGHI))
for v in range(9):
    y=lam(st,g,k); q=do(y,N)
    if abs(q[0]-HZ)<1 and abs(q[1]-LX)<.06 and abs(q[4]-WPM)<.6: break
    st+=12*np.log2(HZ/q[0]); g*=1+.8*(LX/q[1]-1); k*=q[4]/WPM
y.scale_peak(.85); y.save(ra,'WAV'); print('truoc: %.0f Hz, %.1f, HNR %.1f, %.0f tieng/phut'%(*do(s,N)[:3],do(s,N)[4])); print('sau:   %.0f Hz, %.1f, HNR %.1f, %.1f tieng/phut'%(*q[:3],q[4]),'| nang %.1f nua cung, noi nhanh x%.2f'%(st,1/k))

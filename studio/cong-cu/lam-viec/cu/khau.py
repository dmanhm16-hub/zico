import sys,json,re; sys.path[:0]=['/home/user/zico/studio','/home/user/zico/studio/cong-cu/lam-viec/cu']; sys.argv=['x','la-to']
src=open('het.py').read(); exec(src[:src.index('for ten,h in H.items')])
import trong; from giong_sach import nen_em,sang
def m(x,l): f=f'/home/user/zico/studio/cong-cu/lam-viec/cu/_{ten}.wav'; wavfile.write(f,SR,(x/np.abs(x).max()*.6).astype('f4')); r=trong.do(f); i=np.abs(x).argmax(); print(ten,l,'hnr',float(r['hnr']),'shim',float(r['shim']),'dinh/rms %.1f dB luc %.2fs'%(20*np.log10(np.abs(x).max()/rms(x)),i/SR))
for ten in ('TEO','COM','DAY','SAU','TAM'):
    h=H[ten]; x=np.zeros(0)
    for f,a,b,k,ngh in h['tu']: y=doan(f,a,b,k,h.get('cao',0)); x=np.r_[x,y/rms(y)*.12,np.zeros(int(ngh*SR))]
    r=np.concatenate([wav(f)[int((a-.03)*SR):int((b+.09)*SR)] for f,a,b,k,_ in h['tu']]); m(r,'goc'); m(x,'keo'); y=nen_em(x,.42); m(y,'nen'); z=sang(y,1); m(z,'sang'); m(chan(z*db(-9)/rms(z)),'chan')

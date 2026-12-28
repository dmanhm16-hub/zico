# Làm giọng TO mà vẫn TRONG. Không méo tiếng (tanh), không chồng lớp lệch cao độ, không hạ quãng tám: mấy thứ đó làm giọng nghe khàn, mất giọng.
# Cần: pip install praat-parselmouth
import numpy as np, parselmouth as pm
from parselmouth.praat import call
from scipy.signal import butter,sosfiltfilt,sosfilt
from scipy.ndimage import minimum_filter1d,uniform_filter1d
SR=44100; db=lambda d:10**(d/20)
def on(x): return x[np.abs(x)>3e-3*max(1e-9,np.abs(x).max())/.5]
def rms(x): return np.sqrt((on(x)**2).mean()+1e-12)
def bell(x,f,q,g,kieu='peaking'):   # EQ nhẹ, tuyến tính
    A=10**(g/40); w=2*np.pi*f/SR; c,s=np.cos(w),np.sin(w); al=s/(2*q)
    if kieu=='peaking': b=[1+al*A,-2*c,1-al*A]; a=[1+al/A,-2*c,1-al/A]
    else: r=2*np.sqrt(A)*al; b=[A*((A+1)+(A-1)*c+r),-2*A*((A-1)+(A+1)*c),A*((A+1)+(A-1)*c-r)]; a=[(A+1)-(A-1)*c+r,2*((A-1)-(A+1)*c),(A+1)-(A-1)*c-r]
    return sosfilt(np.array([[*(np.array(b)/a[0]),1,a[1]/a[0],a[2]/a[0]]]),x)
def nen_em(x,manh=.4):   # nén chậm, êm: kéo chỗ nhỏ lên mà không làm rung biên độ trong từng nhịp thanh quản
    e=np.sqrt(np.maximum(0,uniform_filter1d(x**2,int(.07*SR))))+1e-5; r=rms(x); g=np.clip((r/e)**manh,.5,1.9); g=uniform_filter1d(g,int(.05*SR)); return x*g
def sang(x,q=1): # sáng và vang ra trước: bớt ù, thêm rõ chữ 3 kHz, thêm thoáng trên 7 kHz
    x=sosfiltfilt(butter(1,95,'high',fs=SR,output='sos'),x); return bell(bell(bell(x,330,.9,-1.5*q),2900,.8,2.6*q),7000,.7,2.2*q,'shelf')
def chan(x,tran=.89,hoi=.09): # chặn đỉnh nhìn trước, hồi chậm: chỉ hạ âm lượng, không cắt sóng
    n=int(.006*SR); g=np.minimum(1,tran/(np.abs(x)+1e-9)); g=minimum_filter1d(g,2*n+1); m=np.empty_like(g); y=1.; k=1-np.exp(-1/(hoi*SR))
    for i,v in enumerate(g): y=v if v<y else y+(v-y)*k; m[i]=y
    return x*uniform_filter1d(m,n)
def keo(x,k,cao=0,dau=.09): # kéo dài nguyên âm bằng PSOLA: giữ nguyên phụ âm đầu, ngân nhẹ ở đoạn dài cho khỏi đơ
    if abs(k-1)<.01 and not cao: return x
    s=pm.Sound(x,SR); L=len(x)/SR; m=call(s,'To Manipulation',.005,90,650); d=call('Create DurationTier','d',0,L); c=dau if k>1.15 else 0; kk=(L*k-c)/(L-c)
    for t,v in (((0,1),(c,1),(c+.012,kk),(L,kk)) if c else ((0,k),(L,k))): call(d,'Add point',t,v)
    call([d,m],'Replace duration tier'); p=call(m,'Extract pitch tier'); n=call(p,'Get number of points'); P=[(call(p,'Get time from index',i),call(p,'Get value at index',i)) for i in range(1,n+1)]; call(p,'Remove points between',0,L)
    for t,f in P:
        r=c+max(0,t-c)*kk if c else t*k; ngan=min(1,max(0,r-.4)/.4)*(.011 if k>1.5 else 0); call(p,'Add point',t,f*2**(cao/12)*(1+ngan*np.sin(2*np.pi*5.2*r)))
    if P: call([p,m],'Replace pitch tier')
    y=call(m,'Get resynthesis (overlap-add)').values[0]; n=int(len(x)*k); return np.pad(y,(0,max(0,n-len(y))))[:n]
def got(x,d=8.5): return chan(x,rms(x)*db(d),.03)   # gọt cú bật của phụ âm đầu (t, c, d) để cả câu to đều mà không phải ép
def to(x,q=1): return got(sang(nen_em(x,.28+.14*min(q,1.4)),min(1.25,.55+.45*q)))

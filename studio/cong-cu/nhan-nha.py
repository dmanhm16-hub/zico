# nhan-nha.py vao.wav ke-hoach.json ra.wav [Hz=150] [len_xuong=6] [tieng_phut=262.5]
# Nhấn nhá tinh nghịch: mỗi cụm đặt ở một cao độ riêng (nửa cung so với giọng chuẩn), nín trước chữ gây cười.
# ke-hoach.json: [["lời cụm", cao độ, nín trước (giây), dB, nhịp cụm], ...]; chỉ in các cụm tìm được nếu ra = "-"
import sys,os,json,importlib,numpy as np,parselmouth
from parselmouth.praat import call
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); do=importlib.import_module('do-giong').do
vao,kh,ra=sys.argv[1:4]; HZ,LX,WPM=[float(sys.argv[i]) if len(sys.argv)>i else d for i,d in((4,150),(5,6),(6,262.5))]
K=json.load(open(kh)); N=sum(len(k[0].split()) for k in K)
s=parselmouth.Sound(vao); x=s.values.mean(0); sr=int(s.sampling_frequency); H=int(.01*sr); e=np.sqrt((x[:len(x)//H*H].reshape(-1,H)**2).mean(1)); on=e>.03*np.percentile(e,98)
P=[]; i=0
while i<len(on):
    if on[i]:
        j=i; g=0
        while j<len(on) and g<6: g=0 if on[j] else g+1; j+=1
        if j-g-i>=6: P.append([i*.01,(j-g)*.01])
        i=j
    else: i+=1
while len(P)>len(K):                       # gộp hai mảnh có quãng nghỉ ngắn nhất
    q=min(range(len(P)-1),key=lambda i:P[i+1][0]-P[i][1]); P[q][1]=P[q+1][1]; del P[q+1]
if ra=='-' or len(P)!=len(K):
    print(len(P),'cum / can',len(K)); [print('%5.2f-%5.2f'%tuple(p),K[i][0] if i<len(K) else '?') for i,p in enumerate(P)]; sys.exit(len(P)!=len(K))
B=[]
for a,b in P: B.append(s.extract_part(max(0,a-.03),min(s.duration,b+.06)))
def f0(y): f=y.to_pitch(.01,75,500).selected_array['frequency']; return f[f>0]
M=[np.median(f0(y)) for y in B]
MOC=[]
def lam(st,g,k):
    O=[]; MOC.clear(); t=0
    for y,m,(_,cd,nin,db,nh) in zip(B,M,K):
        q=call(y,'To Manipulation',.01,75,500); p=call(q,'Extract pitch tier'); dich=HZ*2**((st+g*cd)/12)
        call(p,'Formula',f'max(75,min(360,{dich}*(self/{m})^{min(1.6,max(.7,g))}))'); call([p,q],'Replace pitch tier')
        d=call('Create DurationTier','d',0,y.duration); call(d,'Add point',0,k/nh); call([d,q],'Replace duration tier')
        v=call(q,'Get resynthesis (overlap-add)').values[0]; n=int(.012*sr); v=v*10**(db/20); v[:n]*=np.linspace(0,1,n); v[-n:]*=np.linspace(1,0,n); z=int(max(.02,nin)*sr); O+=[np.zeros(z),v]; MOC.append([_,round((t+z)/sr+.02,3),round((t+z+len(v))/sr-.04,3)]); t+=z+len(v)
    return parselmouth.Sound(np.concatenate(O+[np.zeros(int(.2*sr))]),sr)
st,g,k=0.,1.,1.
for _ in range(12):
    y=lam(st,g,k); q=do(y,N)
    if abs(q[0]-HZ)<1.5 and abs(q[1]-LX)<.08 and abs(q[4]-WPM)<1: break
    st+=.9*12*np.log2(HZ/q[0]); g*=1+.7*(LX/q[1]-1); k*=1+1.25*(q[4]/WPM-1)
y.scale_peak(.85); y.save(ra,'WAV'); json.dump(MOC,open(ra[:-4]+'.moc.json','w'),ensure_ascii=False); print('truoc: %.0f Hz, %.1f, HNR %.1f, %.0f tieng/phut'%(*do(s,N)[:3],do(s,N)[4])); print('sau:   %.0f Hz, %.1f, HNR %.1f, %.0f tieng/phut'%(*q[:3],q[4]),'| he so nhan %.2f, nhip %.2f'%(g,1/k),'| doi cao do tung cum:',[round(12*np.log2(HZ*2**((st+g*c[1])/12)/m),1) for c,m in zip(K,M)])

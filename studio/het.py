# Tiếng HÉT cho phim: lấy tiếng thu ở mức lớn nhất (<volume ratio="2"/> + angry/scared) rồi kéo dài nguyên âm, ép chặt, thêm độ gắt, chồng lớp và cho vang dội.
# python3 het.py <phim>  → đọc scenes/<phim>.het.json, ghi out/giong/<tên>.wav đã ở đúng độ to (cat.json dùng loại "g" để giữ nguyên)
# het.json: {"TÊN":{"tu":[[file,từ,đến,kéo dài,nghỉ sau],...],"muc":dB RMS,"cao":nửa cung,"lop":[[nửa cung,dB,trễ],...],"gai":độ gắt 0..3,"vang":[[trễ,dB],...],"dam":[[file,từ,đến,kéo dài,dB,trễ,nửa cung],...],"loa":1}}
import sys,json,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
SR=44100; P=sys.argv[1]; H=json.load(open(f'scenes/{P}.het.json')); W={}
def ff(x,af): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',af,'-f','f32le','-ac','1','-ar',str(SR),'-'],input=x.astype('<f4').tobytes(),capture_output=True,check=True).stdout,'<f4').astype('f8')
def wav(n):
    if n not in W: W[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{n}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype('f8')
    return W[n]
B=lambda x,k,f,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
db=lambda d:10**(d/20); rms=lambda x:np.sqrt((x[np.abs(x)>1e-4]**2).mean()+1e-12)
def doan(f,a,b,keo=1,cao=0):
    x=wav(f)[int((a-.03)*SR):int((b+.09)*SR)].copy(); n=int(.015*SR); m=int(.08*SR); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m)**1.3; x=x/rms(x)*.12
    if keo==1 and cao==0: return x
    # giữ phụ âm đầu, chỉ kéo phần sau
    c=int(.09*SR) if keo>1.15 else 0; r=lambda y,k: ff(np.pad(y,(0,int(.12*SR))),f'rubberband=tempo={1/k:.4f}:pitch={2**(cao/12):.5f}:formant=preserved:transients=crisp')
    if not c: y=r(x,keo); return y[:int(len(x)*keo)]
    k=(len(x)*keo-c)/(len(x)-c); L=len(x); whole=r(x,k); lead=r(x,1)[:c+int(.02*SR)]; s=int(c*k); q=int(.02*SR); y=whole[s:int(L*k)].copy(); o=np.zeros(c+len(y)); o[:c+q]+=lead[:c+q]*np.r_[np.ones(c),np.linspace(1,0,q)]; y[:q]*=np.linspace(0,1,q); o[c:]+=y; return o
def ep(x,gai):   # ép chặt cho lúc nào cũng căng, thêm gắt vùng 2-4 kHz, bớt ù
    e=np.sqrt(np.convolve(x**2,np.ones(int(.03*SR))/int(.03*SR),'same'))+1e-4; x=x*np.minimum((.12/e)**.65,4); x=x-.35*B(x,'low',190)+(.5+.35*gai)*B(x,'band',[1900,4300])+.25*gai*B(x,'band',[900,1900]); d=1+1.1*gai; return np.tanh(x*d*3.2)/np.tanh(d*1.1)*.3
for ten,h in H.items():
    o=np.zeros(1); mk=[]; base=h.get('cao',0)
    def chuoi(cao,keo=1):
        o=np.zeros(0); m=[]
        for f,a,b,k,ngh in h['tu']: y=doan(f,a,b,k*keo,cao); m.append(len(o)/SR); o=np.r_[o,y,np.zeros(int(ngh*SR))]; m[-1]=(round(m[-1]+.03,3),round((len(o)-int(ngh*SR))/SR-.06,3))
        return o,m
    x,mk=chuoi(base); x=ep(x,h.get('gai',1)); n=len(x)+int(2.6*SR); D=np.zeros(n); D[:len(x)]=x
    for st,g,tre in h.get('lop',[]): y,_=chuoi(base+st); y=ep(y,h.get('gai',1)); i=int(tre*SR); y=y[:n-i]; D[i:i+len(y)]+=y*db(g)
    for f,a,b,k,g,tre,st in h.get('dam',[]): y=ep(doan(f,a,b,k,st),.6); i=int(tre*SR); y=y[:n-i]; D[i:i+len(y)]+=y*db(g)
    if h.get('loa'): y=np.tanh(B(B(D,'high',520,3),'low',3600,3)*5)*.35; D=.62*y+.55*D
    q=D[:len(x)]; D*=.12/rms(q); V=D.copy()
    for tre,g in h.get('vang',[]): y=B(D,'low',max(1100,3600-2600*tre)); y=y-.7*B(y,'low',260); i=int(tre*SR); V[i:]+=y[:n-i]*db(g)
    V*=db(h['muc'])/rms(V[:len(x)]); pk=np.abs(V).max(); V=np.where(np.abs(V)>.7,np.sign(V)*(.7+.25*np.tanh((np.abs(V)-.7)/.25)),V); e=np.where(np.abs(V)>db(-46))[0][-1]; V=V[:min(n,e+int(.1*SR))]; V[-int(.08*SR):]*=np.linspace(1,0,int(.08*SR))
    wavfile.write(f'out/giong/{ten}.wav',SR,V.astype('f4')); print(ten,'dai %.2f'%(len(V)/SR),'tieng',mk,'RMS %.1f dinh truoc ep %.2f'%(20*np.log10(rms(V[:len(x)])),pk))

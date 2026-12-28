# Tiếng HÉT cho phim: lấy tiếng thu ở mức lớn nhất (<volume ratio="2"/> + angry/scared), kéo dài nguyên âm, làm to và cho vang nhẹ. Giữ giọng TRONG, xem giong_sach.py
# python3 het.py <phim>  → đọc scenes/<phim>.het.json, ghi out/giong/<tên>.wav đã ở đúng độ to (cat.json dùng loại "g" để giữ nguyên)
# het.json: {"TÊN":{"tu":[[file,từ,đến,kéo dài,nghỉ sau],...],"muc":dB RMS,"cao":nửa cung,"vang":[[trễ,dB],...],"dam":[[file,từ,đến,kéo dài,dB,trễ,nửa cung],...],"loa":1}}
import sys,json,subprocess,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
from scipy.ndimage import uniform_filter1d
from giong_sach import SR,db,rms,to,got,keo,chan
P=sys.argv[1]; H=json.load(open(f'scenes/{P}.het.json')); W={}
def wav(n):
    if n not in W: W[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{n}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype('f8')
    return W[n]
B=lambda x,k,f,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
def doan(f,a,b,k=1,cao=0):
    x=wav(f)[int((a-.03)*SR):int((b+.09)*SR)].copy(); n=int(.015*SR); m=int(.08*SR); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m)**1.3; return keo(x/rms(x)*.12,k,cao)
MOC={}
for ten,h in H.items():
    x=np.zeros(0); mk=[]
    for f,a,b,k,ngh in h['tu']: y=doan(f,a,b,k,h.get('cao',0)); y=y/rms(y)*.12; m=len(x)/SR; x=np.r_[x,y,np.zeros(int(ngh*SR))]; mk.append((round(m+.03,3),round((len(x)-int(ngh*SR))/SR-.06,3)))
    x=to(x); n=len(x)+int(2.6*SR); D=np.zeros(n); D[:len(x)]=x/rms(x)*.12
    for f,a,b,k,g,tre,st in h.get('dam',[]): y=doan(f,a,b,k,st); y=to(y,.5); y=y/rms(y)*.12; i=int(tre*SR); y=y[:n-i]; D[i:i+len(y)]+=y*db(g)
    if h.get('loa'): D=.55*D+.75*B(B(D,'high',480),'low',4200)   # loa tay: thu hẹp dải tiếng thôi, không làm rè
    D=got(D*.12/rms(D[:len(x)])); D*=.12/rms(D[:len(x)]); V=D.copy()
    E=np.zeros(n)
    for tre,g in h.get('vang',[]): y=B(D,'low',max(1300,4200-2600*tre)); y=y-.7*B(y,'low',260); i=int(tre*SR); E[i:]+=y[:n-i]*db(g)
    e=np.sqrt(np.maximum(0,uniform_filter1d(D**2,int(.05*SR)))); V+=E*(1-.88*uniform_filter1d(np.clip(e/.05,0,1),int(.08*SR)))   # tiếng dội chỉ nở ra khi miệng ngưng, không đè lên giọng cho đục
    V*=db(h['muc'])/rms(V[:len(x)]); pk=np.abs(V).max(); V=chan(V); e=np.where(np.abs(V)>db(-46))[0][-1]; V=V[:min(n,e+int(.1*SR))]; V[-int(.08*SR):]*=np.linspace(1,0,int(.08*SR))
    wavfile.write(f'out/giong/{ten}.wav',SR,V.astype('f4')); MOC[ten]=[m[0] for m in mk]+[round(len(V)/SR-.02,3)]; print(ten,'dai %.2f'%(len(V)/SR),'tieng',mk,'RMS %.1f dinh truoc chan %.2f'%(20*np.log10(rms(V[:len(x)])),pk))
json.dump(MOC,open('out/giong/het-moc.json','w'))   # mốc đầu từng tiếng trong file đã làm

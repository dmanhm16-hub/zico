# Tiếng gà gáy "Ò Ó O!" rõ chữ mà vẫn TRONG: lấy ba tiếng người đọc "ò", "ó", "ooo", vẽ lại đường cao độ bằng PSOLA (không gồng, không méo).
# python3 ga.py <file giọng> : ra out/giong/GA_*.wav (GA_1 Đại Tướng, GA_2 gáy đè dài, GA_0 gáy êm, GT_1 / GT_2 gà mới lớn bể tiếng, GT_E "ẹc", GA_K khọt khẹt)
import sys,subprocess,numpy as np,parselmouth as pm
from parselmouth.praat import call
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
from giong_sach import SR,to,chan,rms,bell
F=sys.argv[1]; X=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{F}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype('f8')
DOAN={'o1':(11.02,11.50),'o2':(11.76,12.07),'o3':(12.38,12.86),'ec':(15.70,16.00)}
def tieng(k,dai,cao,voc=1.,g=1.):   # cao = [(tỉ lệ thời gian, Hz),...] đường cao độ SAU khi đổi khoang miệng
    a,b=DOAN[k]; x=X[int(a*SR):int(b*SR)].copy(); x=x/rms(x)*.12; L=len(x)/SR; kk=dai*voc/L
    s=pm.Sound(x,SR); m=call(s,'To Manipulation',.004,120,700); d=call('Create DurationTier','d',0,L); call(d,'Add point',0,kk); call(d,'Add point',L,kk); call([d,m],'Replace duration tier')
    p=call(m,'Extract pitch tier'); call(p,'Remove points between',0,L)
    for t in np.linspace(0,1,80): f=np.interp(t,[c[0] for c in cao],[c[1] for c in cao])/voc; rung=1+(.012*np.sin(2*np.pi*6*t*dai) if dai>.6 and t>.35 else 0); call(p,'Add point',t*L,f*rung)
    call([p,m],'Replace pitch tier'); y=call(m,'Get resynthesis (overlap-add)').values[0]; n=int(len(y)/voc); y=np.interp(np.arange(n)*voc,np.arange(len(y)),y)
    e=np.sqrt(np.convolve(y**2,np.ones(1500)/1500,'same')); y=y*np.clip((.12/(e+.012))**.7,.3,2.2); i,j=int(.02*SR),int(min(.10,dai*.3)*SR); y[:i]*=np.linspace(0,1,i); y[-j:]*=np.linspace(1,0,j)**1.3; return y*g
def noi(L):    # [(tiếng, nghỉ trước)], nghỉ âm = nối liền
    out=np.zeros(0)
    for y,n in L:
        k=int(n*SR)
        if k>=0: out=np.concatenate([out,np.zeros(k),y])
        else: m=len(out)+k; z=np.zeros(m+len(y)); z[:len(out)]+=out; z[m:]+=y; out=z
    return out
def ghi(n,x):
    x=bell(to(x/rms(x)*.12,.9),2300,1.0,2.5); x=chan(x/np.abs(x).max()*.95,.9); x=np.concatenate([np.zeros(int(.05*SR)),x,np.zeros(int(.15*SR))]); wavfile.write(f'out/giong/{n}.wav',SR,x.astype('f4'))
    h=pm.Sound(x,SR).to_harmonicity(); v=h.values[h.values!=-200]; print(n,'dai %.2f HNR %.1f'%(len(x)/SR-.2,v.mean()))
o=lambda A,B,C,v,d,h:noi([(tieng('o1',d[0],[(0,A*.92),(1,A)],v,.75),0),(tieng('o2',d[1],[(0,B*.88),(.6,B),(1,B*1.04)],v,.9),h),(tieng('o3',d[2],[(0,C*.86),(.16,C),(.55,C*.97),(1,C*.70)],v,1.),h)])
if __name__=='__main__':
    ghi('GA_1',o(330,450,560,1.06,(.20,.20,.80),-.02)); ghi('GA_2',o(340,470,600,1.06,(.17,.18,1.15),-.02)); ghi('GA_0',o(300,390,455,1.04,(.28,.28,1.05),-.03))
    ec=lambda f,d=.22:tieng('ec',d,[(0,f*.8),(.4,f),(1,f*.72)],1.32,1.)
    T=lambda A,B,v=1.30:[(tieng('o1',.20,[(0,A*.92),(1,A)],v,.8),0),(tieng('o2',.24,[(0,B*.88),(.7,B),(1,B*1.05)],v,.95),-.02)]
    ghi('GT_1',noi(T(430,560)+[(ec(640),.10)])); ghi('GT_2',noi(T(430,560)+[(tieng('o3',.42,[(0,560),(.4,690),(1,740)],1.30),-.02),(ec(600,.24),.03)])); ghi('GT_E',ec(620,.26)); ghi('GT_0',noi([(ec(520,.26),0)]))
    r=np.random.default_rng(4); n=int(.62*SR); u=np.arange(n)/SR; z=sosfiltfilt(butter(2,[700,3800],'band',fs=SR,output='sos'),r.normal(size=n)); e=np.exp(-((u-.10)/.055)**2)+.8*np.exp(-((u-.40)/.05)**2); lac=.55+.45*np.sin(2*np.pi*34*u); z=z*e*lac; wavfile.write('out/giong/GA_K.wav',SR,(z/np.abs(z).max()*.7).astype('f4')); print('GA_K')

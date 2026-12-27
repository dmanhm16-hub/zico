# Ghép giọng đọc vào phim, khớp từng cảnh. python3 giong.py con-do
# Vào: scenes/<phim>.cat.json — mỗi cảnh ["file",[mốc bắt đầu từng dòng phụ đề],mốc hết lời] (giây trong out/giong/<file>.wav);
#      {"roi":[[file,từ,đến,đặt tại giây mấy của cảnh],...]} cho các tiếng rời cần khớp hành động.
# Ra: scenes/<phim>.giong.json (thời lượng cảnh + mốc phụ đề) và out/audio.wav (chỉ giọng, không nhạc).
import sys,re,json,subprocess,numpy as np
from scipy.io import wavfile
P=sys.argv[1]; C=json.load(open(f'scenes/{P}.cat.json')); D=[float(x) for x in re.findall(r"\{ dur:([\d.]+)",open(f'scenes/{P}.js').read())]; assert len(C)==len(D),(len(C),len(D))
SR=44100; W={}
def take(n):
    if n not in W:
        f=f'out/giong/{n}.wav'; I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
        W[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')*10**((-18-I)/20)   # mọi lượt đọc cùng độ to
    return W[n]
put=[]; J=[]; t0=0
for c,d in zip(C,D):
    if isinstance(c,dict): put+=[(n,a,b,t0+at) for n,a,b,at in c['roi']]; at=[x[3] for x in c['roi']]; J.append({'dur':d,'at':[[a,(at+[d-.06])[i+1]-.03] for i,a in enumerate(at)]}); t0+=d; continue
    n,s,e=c; L=e-s[0]; d=max(d,np.ceil((L+.17)*20)/20); slack=d-L; lead=.09+min(.3,.3*max(0,slack-.3)); put.append((n,s[0],e,t0+lead))
    q=[lead+x-s[0] for x in s]+[min(d-.06,lead+L+.35)]; J.append({'dur':round(d,3),'at':[[round(max(.03,a-.04),3),round(b-.07,3)] for a,b in zip(q,q[1:])]}); t0+=d
x=np.zeros(int(round(t0*SR)),'f4')
for n,a,b,at in put:
    w=take(n); i,j=max(0,int((a-.03)*SR)),min(len(w),int((b+.05)*SR)); p=w[i:j].copy(); f=int(.02*SR); p[:f]*=np.linspace(0,1,f); p[-f:]*=np.linspace(1,0,f); k=max(0,int(round((at-(a-i/SR))*SR))); p=p[:len(x)-k]; x[k:k+len(p)]+=p
wavfile.write('out/giong.wav',SR,x)
subprocess.run(['ffmpeg','-v','error','-y','-i','out/giong.wav','-af','highpass=f=60,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=1,volume=10dB,alimiter=limit=-1.5dB:level=0:attack=3:release=60',"-ar",str(SR),'-c:a','pcm_s16le','out/audio.wav'],check=True)
json.dump(J,open(f'scenes/{P}.giong.json','w')); print('dai %.2fs'%t0,'canh noi:',[(i+1,d,float(j['dur'])) for i,(d,j) in enumerate(zip(D,J)) if j['dur']!=d],'dong ngan nhat',min((round(float(b-a),2),i+1) for i,j in enumerate(J) for a,b in j['at']))

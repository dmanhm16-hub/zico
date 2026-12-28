# Ghép giọng đọc vào phim, khớp từng cảnh. python3 giong.py con-do
# Vào: scenes/<phim>.cat.json — mỗi cảnh ["file",[mốc bắt đầu từng dòng phụ đề],mốc hết lời,[dB nhấn từng dòng]] (giây trong out/giong/<file>.wav);
#      dB nhấn có thể là CHỮ = mức to đặt sẵn: t thầm, nhe, k kể, n nhấn, h la, H hét (cách nhau rất xa, xem MUC); "g" = giữ nguyên file đã xử lý bằng het.py
#      {"roi":[[file,từ,đến,đặt tại giây mấy của cảnh,dB nhấn],...]} cho các tiếng rời cần khớp hành động.
# Ra: scenes/<phim>.giong.json (thời lượng cảnh + mốc phụ đề) và out/audio.wav (chỉ giọng, không nhạc).
import sys,re,json,subprocess,numpy as np
from scipy.io import wavfile
P=sys.argv[1]; C=json.load(open(f'scenes/{P}.cat.json')); D=[float(x) for x in re.findall(r"\{ dur:([\d.]+)",open(f'scenes/{P}.js').read())]; assert len(C)==len(D),(len(C),len(D))
SR=44100; W={}
def take(n):
    if n not in W:
        f=f'out/giong/{n}.wav'; I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
        W[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4'); W['*'+n]=W[n]; W[n]=W[n]*10**((-18-I)/20)   # mọi lượt đọc cùng độ to
    return W[n]
MUC={'t':-21.3,'nhe':-19.6,'k':-17.8,'n':-15.0,'h':-12.4,'H':-10.6}; MOI='"k"' in json.dumps(C) or '"g"' in json.dumps(C)
def on(x): return x[np.abs(x)>3e-3]
from giong_sach import to,chan
def la(p,q): return to(p,q)   # câu la trong lời kể: nén êm + sáng tiếng, KHÔNG làm méo
def giong_moi(p,g):
    if g=='g': return p
    p=la(p,{'n':.4,'h':1,'H':2}[g]) if g in('n','h','H') else p; p=p*10**(MUC[g]/20)/np.sqrt((on(p)**2).mean()+1e-9); return chan(p) if g in('n','h','H') else p
put=[]; J=[]; t0=0; HOI=.46   # HOI: quãng lấy hơi tối thiểu giữa hai cảnh; dưới .3 nghe như hụt hơi
def rms(n,a,b): w=take(n)[int(a*SR):int(b*SR)]; return 20*np.log10(np.sqrt((w**2).mean())+1e-9)
def bu(n,a,b): return float(np.clip(-18.5-rms(n,a,b),0,3.5))   # cụm bị đọc nhỏ thì nâng lên cho không chìm
for c,d in zip(C,D):
    if isinstance(c,dict):
        R=[]
        for r in c['roi']:   # [file,từ,đến,đặt tại,mức,(kéo dài),(nửa cung)]
            if len(r)>5:
                from giong_sach import keo
                w=take(r[0]).astype('f8')[int((r[1]-.03)*SR):int((r[2]+.12)*SR)]; key=f'{r[0]}@{r[1]}'; W[key]=keo(w,r[5],r[6] if len(r)>6 else 0,.05 if r[5]>1 else 0); r=[key,.03,len(W[key])/SR-.12,r[3],r[4]]
            R.append(r)
        put+=[(n,[a],b,t0+at,[(g[0] if g else ('g' if MOI else 0))]) for n,a,b,at,*g in R]; at=[x[3] for x in R]; end=at[-1]+R[-1][2]-R[-1][1]; d=max(d,np.ceil((end+HOI-.12)*20)/20); J.append({'dur':round(d,3),'at':[[round(max(.03,a-.04),3),round((at+[min(d-.06,end+.35)])[i+1]-.07,3)] for i,a in enumerate(at)]}); t0+=d; continue
    n,s,e,*g=c; g=g[0] if g else [0]*len(s); L=e-s[0]; d=np.ceil((L+HOI)*20)/20 if L+HOI>d else d; slack=d-L; lead=.12+min(.3,.3*max(0,slack-HOI))
    g=(['k']*len(s) if MOI and not any(isinstance(x,str) for x in g) else g); G=g if MOI else [bu(n,a,b)+x for a,b,x in zip(s,s[1:]+[e],g)]; put.append((n,s,e,t0+lead,G))
    q=[lead+x-s[0] for x in s]+[min(d-.06,lead+L+.35)]; J.append({'dur':round(d,3),'at':[[round(max(.03,a-.04),3),round(b-.07,3)] for a,b in zip(q,q[1:])]}); t0+=d
x=np.zeros(int(round(t0*SR)),'f4')
for n,s,b,at,G in put:
    if MOI:   # mỗi cụm một mức to riêng, nối nhau ở chỗ nghỉ
        w=take(n); 
        for a,b2,g in zip(s,s[1:]+[b],G):
            i=max(0,int((a-.03)*SR)); p=w[i:min(len(w),int((b2-.03 if b2!=b else b+.12)*SR))].astype('f8'); 
            if g=='g': p=W['*'+n][i:i+len(p)] if '*'+n in W else p
            p=giong_moi(p,g).copy(); f,h=int(.02*SR),min(len(p)//3,int(.09*SR)); p[:f]*=np.linspace(0,1,f); p[-h:]*=np.linspace(1,0,h)**1.5; k=max(0,int(round((at+a-s[0]-.03)*SR))); p=p[:len(x)-k]; x[k:k+len(p)]+=p
        continue
    w=take(n); a=s[0]; i,j=max(0,int((a-.03)*SR)),min(len(w),int((b+.12)*SR)); p=w[i:j].copy(); f,h=int(.02*SR),int(.09*SR); p[:f]*=np.linspace(0,1,f); p[-h:]*=np.linspace(1,0,h)**1.5
    tt=i/SR+np.arange(len(p))/SR; kx=[]; ky=[]   # dB nhấn đổi mượt ngay trước mỗi cụm
    for m,(u,v) in enumerate(zip(s,G)): kx+=([u-.07,u-.01] if m else [u-.01]); ky+=([G[m-1],v] if m else [v])
    p*=(10**(np.interp(tt,kx,ky)/20)).astype('f4'); k=max(0,int(round((at-(a-i/SR))*SR))); p=p[:len(x)-k]; x[k:k+len(p)]+=p
wavfile.write('out/giong.wav',SR,x)
# nén nhẹ và chỉ chặn đỉnh: nén mạnh hay đẩy to rồi chặn trần sẽ san phẳng hết chỗ nhấn
subprocess.run(['ffmpeg','-v','error','-y','-i','out/giong.wav','-af','highpass=f=60,'+('' if MOI else 'acompressor=threshold=-14dB:ratio=1.7:attack=15:release=160:makeup=1,volume=3dB,')+'alimiter=limit=-1dB:level=0:attack=3:release=60',"-ar",str(SR),'-c:a','pcm_s16le','out/audio.wav'],check=True)
json.dump(J,open(f'scenes/{P}.giong.json','w')); print('dai %.2fs'%t0,'canh noi:',[(i+1,d,float(j['dur'])) for i,(d,j) in enumerate(zip(D,J)) if j['dur']!=d],'dong ngan nhat',min((round(float(b-a),2),i+1) for i,j in enumerate(J) for a,b in j['at']))

# độ to của giọng theo từng 1/60 giây (0..1) để miệng, máy đo và độ rung máy quay khớp đúng tiếng
v=x.astype('f8'); w=int(.030*SR); e=np.sqrt(np.convolve(v**2,np.ones(w)/w,'same'))[::SR//60][:int(t0*60)+1]; json.dump([round(float(q),2) for q in np.clip((20*np.log10(e+1e-6)+38)/32,0,1)],open(f'scenes/{P}.mieng.json','w'))

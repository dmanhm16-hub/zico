# GIỌNG v3: mỗi nhân vật một giọng. python3 giong_vai.py <phim>
# Vào: scenes/<phim>.loi.json = [{"truoc":giây im đầu cảnh,"sau":giây im cuối cảnh,"dur":ép thời lượng (nếu có),"loi":[[vai,"lời",file,từ,đến,mức,nghỉ trước cụm này,(kéo dài),(nửa cung)],...]},...]
#   "cung": đặt ở phần tử thứ 7 thay cho số giây = bắt đầu cùng lúc với cụm trước (hai người nói chung)
# Ra: scenes/<phim>.giong.json = [{dur, at:[[đầu,cuối]], loi:[{v,s,a,b,m,w:[mốc từng chữ]}]}], scenes/<phim>.mieng.json, out/audio.wav
import sys,json,subprocess,numpy as np
from scipy.io import wavfile
from giong_sach import SR,to,chan,keo,rms,sang
P=sys.argv[1]; C=json.load(open(f'scenes/{P}.loi.json')); W={}
# vóc = tỉ lệ khoang miệng (trên 1: trẻ con, dưới 1: người già to tiếng), cao = nửa cung cộng thêm sau đó
VAI={'MY':dict(voc=1.0,cao=0),'MY2':dict(voc=1.0,cao=0),'SI':dict(voc=1.22,cao=2.6),'SI2':dict(voc=1.10,cao=.6),'PA':dict(voc=.98,cao=-.5),'NM':dict(voc=1.06,cao=.5),'TU':dict(voc=.90,cao=-1.5),'LE':dict(voc=1.0,cao=-1),'UT':dict(voc=.97,cao=0),'UT2':dict(voc=.97,cao=0),'SG':dict(voc=1.0,cao=.3),'SG2':dict(voc=.98,cao=0),'CH':dict(voc=1.08,cao=.8),'CH2':dict(voc=1.18,cao=1.4),'OD':dict(voc=.97,cao=.2),'OD2':dict(voc=1.0,cao=.9),'BS':dict(voc=.97,cao=-.4),'BS2':dict(voc=1.0,cao=0),'OV':dict(voc=.90,cao=-.6),'OV2':dict(voc=.92,cao=-.4),'OT':dict(voc=1.02,cao=.8),'OT2':dict(voc=1.03,cao=.8),'NH':dict(voc=1.03,cao=.2),'NH2':dict(voc=1.02,cao=0),'BN':dict(voc=1.10,cao=.6),'CN':dict(voc=.80,cao=-1.6),'CN2':dict(voc=1,cao=0),'CU':dict(voc=1.07,cao=.6),'CU2':dict(voc=.97,cao=-.4),'BM':dict(voc=.90,cao=-.5),'BM2':dict(voc=1,cao=0),'CB':dict(voc=.84,cao=-1),'CB2':dict(voc=1,cao=0),'VY':dict(voc=1.02,cao=.5),'KO':dict(voc=1.07,cao=1.2),'TM':dict(voc=1.0,cao=0),'CL':dict(voc=.97,cao=-1.2),'A8':dict(voc=.94,cao=0),'GI':dict(voc=1,cao=0),'KH':dict(voc=.95,cao=0),'AH':dict(voc=1.03,cao=0),'NA':dict(voc=1.24,cao=1.6),'MU':dict(voc=1.16,cao=1.5),'DT':dict(voc=1,cao=0),'TP':dict(voc=1,cao=0),'A':dict(voc=1.33,cao=3),'P':dict(voc=.95,cao=-1),'P2':dict(voc=1.03,cao=.3),'D':dict(voc=1.25,cao=.9),'F':dict(voc=1.30,cao=2.5),'K':dict(voc=1,cao=0),'T':dict(voc=1.10,cao=0),'S':dict(voc=.89,cao=0),'B':dict(voc=.96,cao=-1),'I':dict(voc=1.12,cao=.5),'M':dict(voc=1.07,cao=1),'V':dict(voc=1.0,cao=0),'U':dict(voc=1.20,cao=0),'C':dict(voc=1,cao=0),'G':dict(voc=.70,cao=0),'X':dict(voc=.70,cao=0),'R':dict(voc=.95,cao=5),'L':dict(voc=1.28,cao=2),'Y':dict(voc=.98,cao=-.6),'O':dict(voc=1.02,cao=-2.2),'Z':dict(voc=.74,cao=0),'E':dict(voc=.98,cao=.8),'Q':dict(voc=.86,cao=-.8),'H':dict(voc=1.12,cao=1.2),'W':dict(voc=.66,cao=-2),'J':dict(voc=1.20,cao=.5),'G2':dict(voc=1.08,cao=2.2)}   # D thằng Cuội, F con vịt nói; R con gà trống, L tờ lịch Ngày Mai, Y cô Bảy chợ nổi, O cái bóng của Tèo, Z cái bóng khổng lồ, E / Q / H bản sao của bà Tư / ông Sáu / Tèo, W cái giếng, J đám mây con Bông, U kiến Út, C cả bầy, G / X người khổng lồ (bà Tư / Tèo)
MUC={'t':-21.0,'nhe':-19.3,'k':-17.6,'n':-15.2,'h':-12.8,'H':-11.0}
def take(n):
    if n not in W: W[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{n}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').astype('f8')
    return W[n]
def cum(v,f,a,b,g,k=1,cao=0):
    x=take(f)[max(0,int((a-.03)*SR)):int((b+.11)*SR)].copy(); q=VAI[v]; r=q['voc']; x=x/rms(x)*.12
    if r!=1: n=int(len(x)/r); x=np.interp(np.arange(n)*r,np.arange(len(x)),x)
    if r*k!=1 or cao+q['cao']: x=keo(x,r*k,cao+q['cao'],.0 if abs(r*k-1)<.2 else .04)
    x=to(x,{'t':.2,'nhe':.25,'k':.35,'n':.6,'h':1,'H':1.5}[g]); x=chan(x*10**(MUC[g]/20)/rms(x)); m,h=int(.015*SR),int(.08*SR); x[:m]*=np.linspace(0,1,m); x[-h:]*=np.linspace(1,0,h)**1.5; return x
def chu(x,s):   # mốc từng chữ: chia theo thời gian CÓ TIẾNG (bỏ quãng nín), chữ dài và chữ cuối câu được nhiều hơn
    T=s.split(); w=int(.02*SR); e=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same'))[::SR//200]; on=(e>.10*e.max()).astype(float); c=np.cumsum(on); c/=c[-1]; L=np.array([1+.10*len(t.strip('.,!?…'))+(.35 if t[-1] in '.,!?…' else 0) for t in T]); p=np.concatenate([[0],np.cumsum(L)[:-1]])/L.sum(); return [round(float(np.searchsorted(c,q+1e-6))/200,3) for q in p]
J=[]; put=[]; t0=0
for i,c in enumerate(C):
    q=c.get('truoc',.12); R=[]; ket=q
    for v,s,f,a,b,g,ng,*o in c['loi']:
        x=cum(v,f,a,b,g,*o); d=len(x)/SR-.10
        st=R[-1]['a0'] if ng=='cung' else (ket+float(ng) if R else q); R.append(dict(a0=st,v=v,s=s,a=round(max(.02,st-.03),3),b=0,m=g,w=[round(st+z,3) for z in chu(x,s)],het=st+d)); put.append((t0+st-.03,x)); ket=max(ket if ng=='cung' else 0,st+d)
    D=c.get('dur') or np.ceil((ket+c.get('sau',.38))*30)/30; D=round(D*30)/30
    for k,r in enumerate(R): n=[z for z in R[k+1:] if z['a0']>r['a0']+.05]; r['b']=round(min(D-.02,(n[0]['a0']-.04) if n else r['het']+.45),3); r.pop('a0'); r['het']=round(r['het'],3)
    J.append(dict(dur=round(D,4),at=[[r['a'],r['b']] for r in R],loi=R)); t0+=D
x=np.zeros(int(round(t0*SR)))
for s,y in put: i=max(0,int(s*SR)); y=y[:len(x)-i]; x[i:i+len(y)]+=y
wavfile.write('out/giong.wav',SR,x.astype('f4')); subprocess.run(['ffmpeg','-v','error','-y','-i','out/giong.wav','-af','highpass=f=60,alimiter=limit=-1dB:level=0:attack=3:release=60','-ar',str(SR),'-c:a','pcm_s16le','out/audio.wav'],check=True)
json.dump(J,open(f'scenes/{P}.giong.json','w'),ensure_ascii=False); w=int(.030*SR); e=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same'))[::SR//60]; json.dump([round(float(q),2) for q in np.clip((20*np.log10(e+1e-6)+38)/32,0,1)],open(f'scenes/{P}.mieng.json','w'))
print(f'{len(J)} canh, dai {t0:.2f}s'); print(' '.join(f'{i+1}:{j["dur"]:.1f}' for i,j in enumerate(J)))

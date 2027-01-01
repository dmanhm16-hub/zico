# NHẠC THEO CẢNH (bản 4): mỗi đoạn phim một bản nhạc viết riêng theo cảm xúc, cùng một nét giai điệu. Cảnh vui vẫn dùng ban guitar bản 3 (nhac_dan3.py),
# cảnh buồn, chờ đợi, xúc động dùng đàn chậm: guitar dây ni lông, dương cầm, hồ cầm, dàn dây, đàn hạc, chuông nhỏ. Cảnh cần nín thì KHÔNG có nhạc.
# nen.json: "dango":{"v":4, "doan":[…ban 3…], "canh":[{"a":mốc,"z":mốc,"hop":"Em:2 C:2","mel":"v B4:1 -:.5 E5:2.5","mel2":"c E3:4","lop":{"g":1,"s":.5},"muc":1,"len":[.3,1],"vang":1.2}]}
#   hop: hợp âm:số phách (tốc độ = tổng phách chia đều vào đoạn). mel: nhạc cụ rồi nốt:phách ('-' nghỉ). lop: lớp đệm và độ to.
#   nhạc cụ: g guitar, p dương cầm, c hồ cầm, v vĩ cầm, s dàn dây, h đàn hạc, o chuông nhỏ, f sáo, b trầm, t trống trầm cuộn, n dây nhấn móc đơn (chạy gấp). len: [to lúc đầu, to lúc cuối]
import subprocess,tempfile,numpy as np,mido
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import butter,sosfilt,fftconvolve
import nhac_dan3 as G3
from nhac_dan import note,TB
SF='/usr/share/sounds/sf3/MuseScore_General_Full.sf3'; CAO=G3.CAO
KENH={'g':(0,24,52),'p':(1,0,70),'c':(2,42,84),'s':(3,48,64),'h':(4,46,40),'o':(5,8,88),'f':(6,73,52),'b':(7,32,64),'v':(8,40,46),'t':(10,47,64),'n':(11,48,58)}
TN={'G':'GBD','C':'CEG','D':'DFA','Em':'EGB','Am':'ACE','A':'ACE','D/F#':'DFA','G/B':'GBD','Bm':'BDF','Cm':'CEG'}
GOC={**G3.GOC,'D/F#':42,'G/B':47,'Bm':47,'Cm':48}
def pc(c): return {'G':[7,11,2],'C':[0,4,7],'D':[2,6,9],'Em':[4,7,11],'Am':[9,0,4],'D/F#':[2,6,9],'G/B':[7,11,2],'Bm':[11,2,6],'Cm':[0,3,7]}[c]
def the(c,tr,lo=54,hi=72):                          # thế bấm dàn dây: đi gần nhất từ hợp âm trước
    U=[sorted(x) for x in {tuple(sorted((a,b,d))) for a in range(lo,hi+1) for b in range(lo,hi+1) for d in range(lo,hi+1) if a%12==pc(c)[0] and b%12==pc(c)[1] and d%12==pc(c)[2]} if 5<=max(x)-min(x)<=14]
    return min(U,key=lambda x:sum(abs(a-b) for a,b in zip(x,tr or [57,62,67])))
def mot(q,D,SR,seed):                               # -> (2, n) đã có đuôi ngân
    r=np.random.default_rng(seed); H=[(c,float(b or 2)) for c,_,b in(x.partition(':') for x in q['hop'].split())]; n=sum(b for _,b in H); B=D/n; E=[]; L=q.get('lop',{}); J=lambda a:float(r.normal())*a
    def no(k,t,m,v,d): E.append((max(0,t),KENH[k][0],m+CAO,min(1,v),d))
    t=0; tr=None
    for i,(c,b) in enumerate(H):
        d=b*B; go=GOC[c]; go=go if go<48 else go-12; P=sorted(x+12*o for o in range(3,8) for x in pc(c)); cuoi=i==len(H)-1
        if 's' in L: tr=the(c,tr); [no('s',t+J(.01),m,.62*L['s'],d*(1.02 if not cuoi else 1.15)) for m in tr]; no('s',t,go if go>=40 else go+12,.55*L['s'],d*1.02)
        if 'g' in L:                                # rải chậm, mỗi móc đơn một nốt, cho ngân chồng lên nhau
            S=[m for m in P if 50<=m<=69]; W=[go if go>=40 else go+12,S[0],S[2%len(S)],S[1],S[3%len(S)],S[1],S[2%len(S)],S[1]]
            for j in range(int(round(b*2))): no('g',t+j*B/2+J(.008),W[j%8],(.80 if j==0 else .50+.10*(j%2==0))*L['g'],min(d-j*B/2+.5,B*2.2))
        if 'p' in L: [no('p',t+J(.006)+.012*j,m,.46*L['p'],d*.96) for j,m in enumerate([go]+[m for m in P if 54<=m<=68][:3])]
        if 'h' in L:
            S=[m for m in P if 55<=m<=86]
            for j in range(int(round(b*4))): no('h',t+j*B/4+J(.004),S[(0,2,4,6,5,3,4,2)[j%8]%len(S)],(.62 if j%4==0 else .42)*L['h'],B*1.6)
        if 'o' in L:
            S=[m for m in P if 72<=m<=91]
            for j in range(int(round(b*2))): no('o',t+j*B/2+J(.004),S[(0,2,1,3,2,4,3,1)[j%8]%len(S)],(.55 if j%2==0 else .38)*L['o'],B*1.5)
        if 'n' in L:
            tr=the(c,tr,52,70)
            for j in range(int(round(b*4))): [no('n',t+j*B/4+J(.003),m,(.80 if j%4==0 else .46)*L['n'],B/4*.62) for m in(tr if j%4==0 else tr[:2])]
        if 'b' in L: no('b',t,go if go<48 else go-12,.70*L['b'],d*.9)
        if 't' in L:
            for j in range(int(d/.055)): k=(t+j*.055)/D; no('t',t+j*.055,38 if c[0]=='D' else 43 if c[0]=='G' else 36,(.12+.55*k**1.6)*L['t'],.3)
        t+=d
    for kh in('mel','mel2'):
        if q.get(kh):
            k,*X=q[kh].split(); t=0
            for x in X:
                m,_,b=x.partition(':'); b=float(b or 1)*B
                if m!='-':
                    no(k,t+J(.006),note(m),(.82 if k!='o' else .7)*q.get('toc',1)*(1+J(.04)),b*(1.03 if k in 'cvsf' else 1.25))
                    if kh=='mel' and q.get('doi'): no(q['doi'],t+J(.006),note(m)-12,.5,b*1.03)
                t+=b
    M=[]
    for t,k,m,v,d in E: V=int(np.clip(round(127*max(v,.03)**.85),8,122)); M+=[(t,1,mido.Message('note_on',channel=k,note=int(m),velocity=V)),(t+max(.04,d),0,mido.Message('note_off',channel=k,note=int(m),velocity=0))]
    mf=mido.MidiFile(ticks_per_beat=9600); T=mido.MidiTrack(); mf.tracks.append(T); T.append(mido.MetaMessage('set_tempo',tempo=500000,time=0))
    for k,p,pan in KENH.values(): T+=[mido.Message('program_change',channel=k,program=p,time=0),mido.Message('control_change',channel=k,control=10,value=pan,time=0),mido.Message('control_change',channel=k,control=7,value=104,time=0)]
    la=0
    for t,_,m in sorted(M,key=lambda z:(z[0],z[1])): x=int(round(t*19200)); T.append(m.copy(time=max(0,x-la))); la=max(la,x)
    va=q.get('vang',1.0); T.append(mido.MetaMessage('end_of_track',time=int(2*19200)))
    with tempfile.TemporaryDirectory() as h:
        mf.save(h+'/a.mid'); subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.5','-r',str(SR),'-O','float','-F',h+'/a.wav',SF,h+'/a.mid'],check=True,capture_output=True)
        y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',h+'/a.wav','-f','f32le','-ac','2','-'],capture_output=True,check=True).stdout,'f4').reshape(-1,2).T.astype('f8')
    N=int((D+va)*SR); y=np.pad(y,((0,0),(0,max(0,N-y.shape[1]))))[:,:N]; u=np.arange(N)/SR; F=lambda x,k,f:sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
    y=np.stack([F(c,'high',70) for c in y]); y=y+.45*np.stack([F(c,'band',[900,4200]) for c in y])                      # thêm sáng cho loa điện thoại
    w=np.random.default_rng(5); nn=int(1.7*SR); z=np.arange(nn)/SR; I=np.stack([F(w.normal(size=nn)*np.exp(-6.9*z/1.5)*np.minimum(1,z/.012),'band',[220,5200]) for _ in 'LR']); I/=np.sqrt((I**2).sum(1,keepdims=True)); y=y+.30*np.stack([fftconvolve(a,b)[:N] for a,b in zip(y,I)])
    m=int(D*SR); to=np.sqrt((np.stack([F(c,'band',[150,5000]) for c in y])[:,:m]**2).mean()); y/=to
    a,b=q.get('len',[1,1]); y=y*(a+(b-a)*np.clip(u/D,0,1)**1.5)*np.minimum(1,(u+.004)/q.get('vao',.03))*np.clip((D+va-u)/max(.05,va),0,1)**1.4
    return y*q.get('muc',1)
def cho_phim(SR,N,at,T,K):
    k=K['dango']; X=G3.cho_phim(SR,N,at,T,K) if k.get('doan') else np.zeros((2,N)); F=lambda x:sosfilt(butter(2,[150,5000],'band',fs=SR,output='sos'),x)
    on=np.abs(X).max(0)>1e-3*np.abs(X).max(); to=np.sqrt((np.stack([F(c) for c in X])[:,on]**2).mean()) if on.any() else 1.; C=k.get('canh',[])
    def lam(i): q=C[i]; a=at(q['a']); z=at(q['z']) if int(q['z'])<len(T) else T[-1]; return a,mot(q,z-a,SR,i+1)
    with ThreadPoolExecutor(3) as ex:
        for a,y in ex.map(lam,range(len(C))): i=int(a*SR); y=y[:,:N-i]; X[:,i:i+y.shape[1]]+=y*to*k.get('canhto',.9)
    return X

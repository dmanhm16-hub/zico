# GUITAR QUẬY, bản 3: vẫn guitar thùng tiếng thu thật nhưng cả ban đồng quê nhún nhảy: giậm chân, vỗ tay, banjo rải, trầm nhún, huýt sáo đáp. Vui ngay ô đầu, có chỗ khựng cho buồn cười.
# nen.py: "dango":{"v":3,"bpm":160,…}. Bản lặp liền: python3 nhac_dan3.py ra.wav
import sys,os,subprocess,numpy as np
import nhac_dan2 as G2
from nhac_dan import note,TB
from scipy.io import wavfile
BPM=160; CAO=2; MAU3=[-3,-4,-3,-1.5,0,1,0,-1,0,1.5,2,1,2,2.5,2.5,2,1]                                      # CAO: kẹp phím lên 2 -> La trưởng, sáng hơn
# 16 móc kép mỗi ô ('|' ngăn phách). Câu chủ đề ngắn, nảy, hỏi - đáp; cuối câu khựng
MEL=["B4 - - D5|- - G5 -|- - G5 A5|B5 - A5 -","G5 - - E5|- - D5 -|B4 - D5 -|- - - -","E5 - - G5|- - E5 -|- - E5 G5|A5 - G5 -","D5 - - B4|- - D5 -|D5 - - -|- - - -",
     "B4 - - D5|- - G5 -|- - G5 A5|B5 - D6 -","B5 - - G5|- - A5 B5|G5 - E5 -|- - - -","A5 - G5 E5|- G5 E5 -|D5 - F#5 -|A5 - F#5 -","G5 - - -|D5 - ^G5 -|- - - -|- - - -",
     "E5 - G5 -|B5 - G5 -|E5 - G5 -|B5 - A5 G5","F#5 - A5 -|D6 - A5 -|F#5 - A5 -|D6 - - -","E5 - G5 -|C6 - G5 -|E5 - G5 -|C6 - B5 A5","B5 - G5 -|D5 - G5 -|B5 - - -|- - - -",
     "C6 - - A5|- - E5 -|C6 - - A5|- - E5 -","B5 - - G5|- - E5 -|B5 - - G5|- - E5 -","A5 A5 - A5|- A5 B5 -|C6 C6 - C6|- C6 D6 -","D6 - - -|D6 - - -|F#5 - - -|- - - -"]
_g,_d=('G','G'),('D','D'); HA=[_g,('G','Em'),('C','C'),('G','D'),_g,('Em','Em'),('Am','D'),_g,('Em','Em'),_d,('C','C'),_g,('Am','Am'),('Em','Em'),('C','C'),_d]
GOC={'G':43,'C':48,'D':50,'Em':40,'A':45,'Am':45}; HB={k:sorted({n%12 for n in v if n}) for k,v in TB.items()}
# ba kiểu phụ, cùng nhịp với cả bài: "ren" rón rén tò mò, "am" ấm áp mà vẫn có nhịp chân, "duoi" rượt đuổi
REN=["E4 - - -|G4 - - -|A4 - Bb4 B4|- - - -","- - B4 -|A4 - - -|G4 - F#4 E4|- - - -","A4 - - -|C5 - - -|D5 - Eb5 E5|- - - -","- - E5 -|D5 - B4 -|G4 - F#4 -|D#4 - - -"]; HR=['Em','Em','Am','B7']
AM=["D5 - - -|B4 - D5 -|G5 - - -|- - A5 -","B5 - - -|A5 - G5 -|E5 - - -|- - - -","C5 - E5 -|G5 - - -|A5 - G5 -|E5 - - -","D5 - - -|- - E5 -|F#5 - A5 -|- - - -","B5 - - -|G5 - B5 -|D6 - - -|- - B5 -","E5 - G5 -|B5 - - -|A5 - G5 -|E5 - - -","C5 - E5 -|A5 - - -|F#5 - A5 -|D5 - - -","G5 - - -|- - D5 -|G5 - - -|- - - -"]; HM=['G','Em','C','D','G','Em','Am','G']
TB3={**TB,'B7':[None,47,51,57,59,66]}
class Ban(G2.Ban):
    kieu='day'
    def ren(s,t,b,B,g):
        X=B/4; c=HR[b%4]; ns=[n for n in TB3[c] if n]; go={'Em':40,'Am':45,'B7':47}[c]; r=s.r; k=lambda n:n+CAO; S=s.e
        for i,z in enumerate(REN[b%4].replace('|',' ').split()):
            if z!='-': S.append((t+i*X+r(.003),5,k(note(z)),.80*g,t+i*X+X*1.1,0)); S.append((t+i*X,10,k(note(z)+24),.26*g,t+i*X+X*.6,0))
        for i,n in((0,0),(6,7),(8,0),(10,12),(14,7)): S.append((t+i*X+r(.003),7,k(go-12+n if go>40 else go+n),(.80 if i%8==0 else .55)*g,t+i*X+X*1.1,0))
        for i in range(16):
            if i%4==0: S.append((t+i*X,9,(76,77)[i//4%2],(.42 if i%8==0 else .32)*g,0,0))
            if i%2==0: S.append((t+i*X,9,82,(.18 if i%4 else .28)*g,0,0))
        for i in(4,12): [S.append((t+i*X+.007*j,6,k(n),.30*g,t+i*X+X*.55,0)) for j,n in enumerate(ns[-3:])]
        if b%2: [S.append((t+(13+j)*X,8,k(n),.34*g,t+(13+j)*X+X,0)) for j,n in enumerate((64,67,71))]
    def am(s,t,b,B,g):
        X=B/4; c=HM[b%8]; T_=TB[c]; ns=[n for n in T_ if n]; r=s.r; k=lambda n:n+CAO; S=s.e; tt=lambda i:t+i*X+(X*.12 if i%2 else 0)+r(.004)
        for i,z in enumerate(AM[b%8].replace('|',' ').split()):
            if z!='-': q=note(z); S.append((tt(i),5,k(q),.86*g,tt(i)+X*4.5,0)); S.append((tt(i)+.004,10,k(q),.24*g,tt(i)+X*3,0)) if b%8>3 else None
        ro=[ns[0],ns[2],ns[-2],ns[1],ns[-1] if ns[-1]<66 else ns[-2],ns[2],ns[-2],ns[2]]
        for i in range(16):
            if i%2==0: S.append((tt(i),(1,2,3,2,3,2,3,2)[i//2],k(ro[i//2]),(.56 if i%8==0 else .34)*g,tt(i)+X*3.5,0))
            S.append((tt(i),9,82,(.34,.12,.24,.14)[i%4]*g,0,0))
        for i,n in((0,0),(6,0),(8,7),(12,12)): m=GOC[c]-12+n; m=m if m>=28 else m+12; S.append((tt(i),7,k(m),(.66 if i%8==0 else .44)*g,tt(i)+X*2.6,0))
        for i in(4,12): S.append((tt(i),9,37,.30*g,0,0)); [S.append((tt(i)+.009*j,6,k(n),.26*g,tt(i)+X*2,0)) for j,n in enumerate([n for n in T_[2:] if n])]
        for i in(0,8): S.append((tt(i),9,36,.50*g,0,0))
    def o(s,t,b,B,dem=1,nhe=1.,loi=None):
        if s.kieu=='ren': return s.ren(t,b,B,nhe)
        if s.kieu=='am': return s.am(t,b,B,nhe)
        if s.kieu=='duoi': b=24+(b%8 if b%8<7 else 5)      # đoạn thứ, đủ ban, thêm giậm từng phách
        if s.kieu=='duoi': [s.e.append((t+i*B/4,9,36 if i%4==0 else 45,(.66 if i%4==0 else .30)*nhe,0,0)) for i in(0,2,4,6,7,8,10,12,14,15)]
        b%=32; v2=b>=16; b_=b%16; h=HA[b_]; S=s.e; X=B/4; r=s.r; g=nhe*(.96 if b_<8 else .90 if b_<12 else 1.); khung=b_ in(7,15)      # ô khựng
        tt=lambda i:t+i*X+(X*.16 if i%2 else 0)+r(.0035)                                             # nhún móc kép
        k=lambda n:n+CAO
        x=MEL[b_].replace('|',' ').split()
        for i,z in enumerate(x):                    # guitar chính: gảy mạnh, ngắn, nảy
            if z=='-': continue
            q=note(z.strip('^')); d=1
            while i+d<16 and x[i+d]=='-' and d<4: d+=1
            v=(1.0 if i%4==0 else .88)*g*(1+r(.05)); S.append((tt(i),5,k(q),v,tt(i)+d*X*(.80 if d<3 else .62),2 if '^' in z else 0))
            c=TB[h[i//8]]; lo=max([n for n in c if n and n+12<q+0] or [55]); S.append((tt(i)-.006,4,k(lo+12 if lo+12<q-2 else lo),.50*v,tt(i)+d*X*.6,0))      # bè dưới
            if v2 and b_<8 or b_>=14: S.append((tt(i)+.004,10,k(q+12),.42*g,tt(i)+d*X*.8,0))              # huýt sáo / sáo thiếc chồng quãng tám
        if not v2 and b_ in(1,3,5):                # sáo đáp lại đuôi câu
            for i,n in zip((12,13,14),{1:('G5','A5','B5'),3:('D6','B5','G5'),5:('E6','D6','B5')}[b_]): S.append((tt(i),10,k(note(n)+(12 if note(n)<84 else 0)),.50*g,tt(i)+X*.8,0))
        dung=8 if khung else 16
        for i in range(dung):                       # nhịp
            c=h[i//8]; T_=TB[c]
            if i in(0,8) or (i==14 and b%2) or (i==6 and b_%4==2): S.append((tt(i),9,36,(.86 if i%8==0 else .55)*g,0,0))
            if i in(4,12): S+=[(tt(i),9,39,.62*g,0,0),(tt(i)+.006,9,40,.24*g,0,0)]
            S.append((tt(i),9,82,(.50,.20,.36,.24)[i%4]*g,0,0))
            if i%4==2: S.append((tt(i),9,54,.34*g,0,0))
            if (4,6,7,12,14,15).count(i) or i==10 and v2:             # quạt chặt phách yếu: "chát - chà chát"
                up=i%2 or i%4==2; ns=[n for n in T_[2:] if n]; ns=ns[::-1] if up else ns; [S.append((tt(i)+.006*j,6,k(n),(.52 if i%8==4 else .32)*g,tt(i)+X*(.9 if i%8==4 else .6),0)) for j,n in enumerate(ns)]
            if v2 or b_>=4:                         # banjo rải 16
                ch=[n for o_ in(60,72) for n in[o_+p for p in HB[c]]]; ch=[n for n in ch if 60<=n<=79]; S.append((tt(i)+r(.003),8,k(ch[(0,3,5,2,4,3,5,1)[i%8]%len(ch)]),(.46 if i%4==0 else .30)*g,tt(i)+X*1.1,0))
        for i,n in((0,0),(3,0),(4,12),(8,7),(11,7),(12,12),(14,None)):  # trầm nhún, dắt sang hợp âm sau
            if i>=dung: break
            c=GOC[h[i//8]]; nx=GOC[HA[(b_+1)%16][0]]; m=c-12+n if n is not None else (nx-12+(-1 if nx>=c else 2)); m=m if m>=28 else m+12; S.append((tt(i),7,k(m),(.86 if i%8==0 else .60)*g,tt(i)+X*(1.5 if i%8==0 else .8),0))
        if khung:                                   # khựng: hai cú "tóc… tóc" gỗ rồi nhạc ùa lại
            S+=[(tt(8)+0*X,9,76,.70*g,0,0),(tt(11),9,77,.70*g,0,0)]+[(tt(14)+j*X/2,9,40,(.30+.12*j)*g,0,0) for j in range(4)]
            if b_==7: S.append((tt(8),9,36,.8*g,0,0))
    def nap(s,L,SR,them=1.5):
        import mido; goc=mido.MidiFile.save
        def luu(mf,*a,**q):                         # thêm banjo, sáo vào hai kênh mới
            tr=mf.tracks[0]
            for kk,p,pan,vol in((8,105,100,94),(10,78,46,84),(6,25,24,112),(7,32,64,76)):
                tr[:]=[m for m in tr if not(m.type in('program_change','control_change') and m.channel==kk)]      # bỏ cài đặt cũ của bản 2
                for m in(mido.Message('control_change',channel=kk,control=7,value=vol,time=0),mido.Message('control_change',channel=kk,control=10,value=pan,time=0),mido.Message('program_change',channel=kk,program=p,time=0)): tr.insert(1,m)
            return goc(mf,*a,**q)
        mido.MidiFile.save=luu; L0=s.e; s.e=[(a,b,c,min(1.,v*{9:1.45,6:1.35,8:1.2,10:1.15}.get(b,1)),z,l) for a,b,c,v,z,l in s.e]
        try: return super().nap(L,SR,them)
        finally: mido.MidiFile.save=goc; s.e=L0
def hoan(X,SR):
    cu,G2.MAU=G2.MAU,MAU3
    try: return G2.hoan(X,SR)
    finally: G2.MAU=cu
def cho_phim(SR,N,at,T,K):                          # doan: [từ, tới, ô bắt đầu, "ngat|het|lo", kiểu, mức]
    k=K['dango']; B=60/k.get('bpm',BPM); bar=4*B; P=Ban()
    for q_ in k['doan']:
        a,z,b0,ket=q_[:4]; P.kieu=q_[4] if len(q_)>4 else 'day'; nhe=q_[5] if len(q_)>5 else 1.
        t0=at(a); t1=min(at(z),T[-1]) if int(z)<len(T) else T[-1]; D=t1-t0; nb=max(1,round(D/bar*2)/2); bb=D/nb/4 if abs(D/(nb*bar)-1)<.06 else B; n0=len(P.e); t=t0; b=0
        while t<t1-.05: P.o(t,b0+b,bb,1,nhe); t+=4*bb; b+=1
        q=[e for e in P.e[n0:] if e[0]<t1-(.12 if ket!='lo' else 0)]
        if ket=='ngat': q=[(a_,c,m,v,min(z_ or 1e9,t1),lv) for a_,c,m,v,z_,lv in q]+[(t1-.10,c,m,.5,t1-.065,0) for c,m in((2,52),(3,57))]
        if ket=='het': q+=[(t1-.02+.014*j,j,m+CAO,.55+.03*j,0,0) for j,m in enumerate(TB['G']) if m]
        sw=k.get('swing',.5)                                       # .5 = đều; .58 = nhún nhảy kiểu jazz
        if sw!=.5:
            def lac(x):
                u=(x-t0)/bb; i=np.floor(u); f=u-i; return t0+bb*(i+(f*sw/.5 if f<.5 else sw+(f-.5)*(1-sw)/.5))
            q=[(lac(e[0]) if e[0]<t1-.13 else e[0],)+tuple(e[1:]) for e in q]
        P.e[n0:]=q
    for a,s_,d,g in k.get('le',[]): P.e+=[(at(a)+i*d,4,note(x.strip('^'))+CAO,g,at(a)+i*d+.9,2 if x[0]=='^' else 0) for i,x in enumerate(s_.split()) if x!='-']
    for a,s_,d,g in k.get('vuot',[]): P.e+=[(at(a)+i*d,3+i%3,note(x)+CAO,g*(.7+.3*i/len(s_.split())),0,0) for i,x in enumerate(s_.split())]
    return hoan(P.nap(N/SR,SR),SR)
if __name__=='__main__':
    SR=48000; ra=sys.argv[1]; B=60/BPM; L=32*4*B; P=Ban()
    for v in range(3):
        P.R=np.random.default_rng(7)
        for b in range(32): P.o(v*L+b*4*B,b,B)
    X=hoan(P.nap(3*L,SR),SR); X*=.5/np.percentile(np.abs(X),99.9); X=np.tanh(1.5*X)/1.5; n=int(round(L*SR)); t=ra+'.tam.wav'; wavfile.write(t,SR,X.T.astype('f4'))
    i=float([l for l in subprocess.run(['ffmpeg','-hide_banner','-i',t,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('\n') if 'I:' in l][-1].split()[1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',t,'-af',f'volume={-14.5-i}dB,aresample=192000,alimiter=limit=-1.6dB:level=0:attack=3:release=70,aresample=48000,atrim=start_sample={n}:end_sample={2*n}','-c:a','pcm_s24le',ra],check=True); os.remove(t); print(ra,round(n/SR,2),'giay')

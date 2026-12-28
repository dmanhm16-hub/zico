# Soát bản cuối: python3 soat.py <phim> <video> → thời lượng, độ to, khung đen, khung lạc (khác hẳn cả khung trước lẫn sau), giật giữa cảnh; ra out/soat-<phim>-1..3.jpg (mỗi cảnh 3 khung)
import sys,json,re,subprocess,cv2,numpy as np
P,F=sys.argv[1:3]; J=json.load(open(f'scenes/{P}.giong.json')); T=np.cumsum([0]+[j['dur'] for j in J]); cat=[int(round(x*30)) for x in T]
e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',F,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr
C=cv2.VideoCapture(F); S=[]; hang={}; muon={int(cat[i]+(cat[i+1]-cat[i])*f):(i,k) for i in range(len(J)) for k,f in enumerate((.12,.5,.93))}; n=0
while True:
    ok,im=C.read()
    if not ok: break
    S.append(cv2.resize(im,(36,64),interpolation=cv2.INTER_AREA).astype('f4'))
    if n in muon: i,k=muon[n]; q=cv2.resize(im,(210,373),interpolation=cv2.INTER_AREA); cv2.putText(q,str(i+1),(6,24),0,.7,(255,255,255),3); cv2.putText(q,str(i+1),(6,24),0,.7,(0,0,255),1); hang[i,k]=q
    n+=1
S=np.stack(S); d=np.abs(np.diff(S,axis=0)).mean((1,2,3)); d2=np.abs(S[2:]-S[:-2]).mean((1,2,3)); L=S.mean((1,2,3)); cs={c+q for c in cat for q in(-1,0,1)}
print('khung',n,'can',cat[-1],'giay %.2f'%(n/30),re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1],'LUFS dinh',re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1]); print('khung den',int((L<4).sum()))
print('khung lac',[(i+1,round((i+1)/30,2)) for i in range(n-2) if min(d[i],d[i+1])>7 and d2[i]<.45*min(d[i],d[i+1])]); print('nhay giua canh',[(round((i+1)/30,2),int(np.searchsorted(cat,i+1,'right')),round(float(d[i]),1)) for i in range(n-1) if d[i]>16 and i+1 not in cs])
for a in range(max(3,-(-len(J)//14))): 
    K=[i for i in range(a*14,min(len(J),a*14+14))]
    if K: R=[np.hstack([hang[i,k] for i in K[u:u+3] for k in range(3)]+[np.zeros((373,210,3),'u1')]*(9-3*len(K[u:u+3]))) for u in range(0,len(K),3)]; cv2.imwrite(f'out/soat-{P}-{a+1}.jpg',np.vstack(R),[1,85])

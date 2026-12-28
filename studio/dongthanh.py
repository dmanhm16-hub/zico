# Tiếng cả xóm đọc đồng thanh, ghép từ 3 giọng rời X1..X3 (mỗi giọng nhân bản nhiều người bằng đổi cao độ + lệch nhịp). Ra out/giong/DM.wav (Ma ×3, mỗi giây một tiếng), DV.wav (Mờ a ma, sắc má, đúng nhịp người kể), RR.wav (rì rầm 6 giây)
import subprocess,numpy as np
from scipy.io import wavfile
SR=44100; R=np.random.default_rng(4)
M={'X1':[(.10,.65),(1.87,2.39),(3.35,3.87),(5.34,5.90),(6.50,6.81),(7.46,8.03),(9.40,9.60),(10.14,10.77)],'X2':[(.13,.45),(1.47,1.79),(2.78,3.08),(4.27,4.72),(5.35,5.65),(6.39,6.71),(8.0,8.28),(9.10,9.47)],'X3':[(.18,.57),(1.74,2.14),(3.36,3.71),(5.27,5.90),(6.81,7.09),(7.96,8.34),(10.02,10.24),(11.11,11.50)]}
T={}
for f,ms in M.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{f}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')
    for i,(a,b) in enumerate(ms): y=x[int((a-.03)*SR):int((b+.08)*SR)].copy(); n=int(.02*SR); y[:n]*=np.linspace(0,1,n); y[-3*n:]*=np.linspace(1,0,3*n); T[f,i]=y/np.sqrt((y**2).mean())*.1
def doi(y,st): r=2**(st/12); return np.interp(np.arange(0,len(y)-1,r),np.arange(len(y)),y)
DAN=[('X1',0),('X1',-2.2),('X1',1.4),('X2',-.6),('X2',-3),('X2',1),('X3',0),('X3',-2.4),('X3',1.8),('X3',-4)]
def hop(i,le=.05):
    o=np.zeros(int(1.3*SR))
    for f,s in DAN: y=doi(T[f,i],s+R.uniform(-.25,.25)); k=int(R.uniform(0,le)*SR); y=y[:len(o)-k]; o[k:k+len(y)]+=y*R.uniform(.6,1)
    return o
def ghi(n,d,L):
    o=np.zeros(int(d*SR))
    for t,y,g in L: k=int(t*SR); y=y[:len(o)-k]; o[k:k+len(y)]+=y*g
    wavfile.write(f'out/giong/{n}.wav',SR,(o/np.abs(o).max()*.8).astype('f4'))
ghi('DM',3.4,[(i,hop(i),1) for i in range(3)])
ghi('DV',4.4,[(t-12.75,hop(i+3),1) for i,t in enumerate((12.75,13.53,14.0,15.03,15.59))])
ghi('RR',6,[(R.uniform(0,5.2),doi(T[f,int(R.integers(0,8))],s-1),R.uniform(.3,1)) for f,s in DAN*7])
# "Dạ!" cả xóm (tập 4), từ 2 giọng rời Y1, Y2
M2={'Y1':[(.18,.62),(1.80,2.31),(3.57,4.08)],'Y2':[(.22,.72),(1.97,2.64),(4.0,4.52)]}
for f,ms in M2.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{f}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')
    for i,(a,b) in enumerate(ms): y=x[int((a-.03)*SR):int((b+.10)*SR)].copy(); n=int(.02*SR); y[:n]*=np.linspace(0,1,n); y[-3*n:]*=np.linspace(1,0,3*n); T[f,i]=y/np.sqrt((y**2).mean())*.1
o=[]
for f in M2:
    for i in range(3):
        for s in (-1.6,.2,1.7): o.append((R.uniform(0,.07),doi(T[f,i],s+R.uniform(-.3,.3)),R.uniform(.6,1)))
ghi('DA',.9,o)
# "Chúc mừng sinh nhật ông Năm!" cả xóm (tập 5), từ 2 giọng rời ZA, ZB
M3={'ZA':[(.17,1.36),(2.59,3.73)],'ZB':[(.15,1.35),(2.62,3.73)]}
for f,ms in M3.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{f}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')
    for i,(a,b) in enumerate(ms): y=x[int((a-.03)*SR):int((b+.12)*SR)].copy(); n=int(.02*SR); y[:n]*=np.linspace(0,1,n); y[-3*n:]*=np.linspace(1,0,3*n); T[f,i]=y/np.sqrt((y**2).mean())*.1
o=[]
for f in M3:
    for i in range(2):
        for s in (-1.5,.1,1.4): o.append((.02+R.uniform(0,.05),doi(T[f,i],s+R.uniform(-.2,.2)),R.uniform(.6,1)))
ghi('CM',1.7,o)
# "Ba! Hai! Một!" và "Chúc mừng năm mới!" cả xóm (tập 5), từ 2 giọng rời WA, WB
M4={'WA':[(.15,1.10),(2.41,3.37),(4.65,5.16),(6.33,6.83),(7.96,8.22)],'WB':[(.15,1.00),(2.19,3.12),(4.43,4.87),(6.02,6.45),(7.47,7.75)]}
for f,ms in M4.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{f}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')
    for i,(a,b) in enumerate(ms): y=x[int((a-.03)*SR):int((b+.12)*SR)].copy(); n=int(.02*SR); y[:n]*=np.linspace(0,1,n); y[-3*n:]*=np.linspace(1,0,3*n); T[f,i]=y/np.sqrt((y**2).mean())*.1
dam=lambda t,i:[(t+R.uniform(0,.05),doi(T[f,i],s+R.uniform(-.2,.2)),R.uniform(.6,1)) for f in M4 for s in (-1.6,-.4,.6,1.6)]
ghi('DN',2.7,dam(.02,2)+dam(.86,3)+dam(1.70,4))
ghi('CN',1.5,dam(.02,0)+dam(.02,1))
# câu hô kết phim 5 và tiếng reo: W6 (người kể), WC, WD
M5={'W6':[(2.46,3.98),(5.11,5.90)],'WC':[(2.95,4.00),(5.40,6.39)],'WD':[(2.90,4.03),(5.27,6.24)]}
for f,ms in M5.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'out/giong/{f}.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,'<f4')
    for i,(a,b) in enumerate(ms): y=x[int((a-.03)*SR):int((b+.12)*SR)].copy(); n=int(.02*SR); y[:n]*=np.linspace(0,1,n); y[-3*n:]*=np.linspace(1,0,3*n); T[f,i]=y/np.sqrt((y**2).mean())*.1
nhieu=lambda f,i,S,t=.02:[(t+R.uniform(0,.06),doi(T[f,i],s+R.uniform(-.2,.2)),R.uniform(.6,1)) for s in S]
ghi('C2',1.5,nhieu('W6',1,(0,-1.5,1.6))+nhieu('WC',0,(-1.2,0,1.2,2))+nhieu('WD',0,(-1.6,-.3,1,2)))
ghi('YE',1.8,nhieu('WC',1,(-1.5,0,1.6))+nhieu('WD',1,(-1,.8,2.2))+nhieu('WC',1,(-.6,1),.45)+nhieu('WD',1,(-2,1.4),.5))

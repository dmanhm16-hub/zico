import cv2,numpy as np,json,sys
from multiprocessing import Pool
S={'0 ong di':(0.2,0,2.4,258,775,253),'A binh di':(9.4,8.7,11.5,346,535,264),'B1 binh noi':(18.6,18.15,20.4,211,568,288),'B2 ong noi':(18.6,18.15,20.4,585,620,267),
'C ba cuoi':(85.2,84.15,85.9,262,530,405),'E ba noi':(89.5,89.15,91.7,357,609,235),'F binh dung':(96.45,96.45,98.1,209,355,364),'G ba dung':(98.3,98.25,100.4,109,430,160),
'H trai lang':(14.2,13.75,15.1,374,612,310),'I khieng':(28.9,28.7,30.0,76,620,175),'J binh soc':(54.4,53.75,55.6,210,462,218),'K binh soc2':(56.3,55.75,56.7,580,421,275),
'P ba cuoi':(31.9,31.85,33.3,340,585,551),'Q ghe tai':(34.0,33.5,36.1,164,667,330),'R binh nghi':(58.0,57.7,59.4,497,542,430),'T ba noi2':(92.5,91.85,94.0,185,563,400)}
def run(kv):
    name,(ta,t0,t1,cx,cy,W)=kv; c=cv2.VideoCapture('in.mp4'); a,b=round(t0*30),round(t1*30); c.set(1,a); F=[]
    for i in range(b-a): ok,f=c.read(); F.append(f)
    G=[cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(f,6)) for f in F]; ia=max(0,min(len(F)-1,round(ta*30)-a)); M={ia:np.eye(3)}
    for d in(1,-1):
        i=ia
        while 0<=i+d<len(F):
            m=np.zeros(G[0].shape,np.uint8); T=M[i]; p=(T@np.array([cx,cy,1]))[:2]; s=np.hypot(T[0,0],T[1,0]); cv2.ellipse(m,(int(p[0]),int(p[1])),(int(W*.5*s),int(W*.52*s)),0,0,360,255,-1)
            q=cv2.goodFeaturesToTrack(G[i],150,.01,4,mask=m); 
            if q is None: break
            r,st,_=cv2.calcOpticalFlowPyrLK(G[i],G[i+d],q,None,winSize=(21,21)); ok=st.ravel()==1
            A,_=cv2.estimateAffinePartial2D(q[ok],r[ok],ransacReprojThreshold=1.5)
            if A is None: break
            M[i+d]=np.vstack([A,[0,0,1]])@T; i+=d
    rows=[];st=[]
    for i in sorted(M):
        T=M[i]; p=(T@np.array([cx,cy,1]))[:2]; s=np.hypot(T[0,0],T[1,0]); an=np.degrees(np.arctan2(T[1,0],T[0,0])); rows.append(((a+i)/30,p[0],p[1],s,an))
        k=200/(W*1.15); C=np.array([[k,0,100-k*cx],[0,k,100-k*(cy+W*.06)],[0,0,1]]); st.append(cv2.warpAffine(F[i],(C@np.linalg.inv(T))[:2],(200,200)))
    np.save(f'st/{name[:2].strip()}.npy',np.array(st)); return name,rows,W
if __name__=='__main__':
    with Pool(4) as p: R=p.map(run,S.items())
    json.dump(R,open('track.json','w'))
    for name,r,W in R:
        r=np.array(r); t=r[:,0]; n=len(t)
        def osc(v,deg=3):
            x=np.linspace(-1,1,n); z=v-np.polyval(np.polyfit(x,v,deg),x); f=np.abs(np.fft.rfft(z*np.hanning(n),1024)); fr=np.fft.rfftfreq(1024,1/30); k=(fr>.4); j=np.argmax(f*k); return z.std()*2.83,fr[j]
        w=W*r[:,3].mean(); X,Y,A=osc(r[:,1]),osc(r[:,2]),osc(r[:,4])
        print(f'{name:12s} n={n:3d} ngang {100*X[0]/w:4.1f}%đầu @{X[1]:.1f}Hz | dọc {100*Y[0]/w:4.1f}% @{Y[1]:.1f}Hz | nghiêng ±{A[0]/2:4.1f}° @{A[1]:.1f}Hz | góc TB {r[:,4].min():.0f}..{r[:,4].max():.0f}')

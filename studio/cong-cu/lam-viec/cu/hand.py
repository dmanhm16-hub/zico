import cv2,numpy as np
from multiprocessing import Pool
# bám vật bằng template cập nhật dần; in biên độ + tần số
J=[('A tay trái',9.4,8.7,11.4,235,843,44,264),('A tay phải',9.4,8.7,11.4,512,745,44,264),('F tay trái',96.5,96.45,98.1,66,803,60,364),('F tay phải',96.5,96.45,98.1,353,800,60,364),
('E tay trái',89.5,89.15,91.7,291,788,40,235),('E tay phải',89.5,89.15,91.7,459,772,40,235),('E thân',89.5,89.15,91.7,362,800,60,235),('F thân',96.5,96.45,98.1,215,690,80,364),
('C tay trái',85.2,84.2,85.9,172,1012,60,405),('J tay trái',54.4,53.75,55.5,46,548,44,218),('J tay phải',54.4,53.75,55.5,362,548,44,218),('I thân',28.9,28.7,30.0,74,790,60,175),('I đầu',28.9,28.7,30.0,76,615,70,175),('I quan tài',28.9,28.7,30.0,360,580,60,175),('H thân',14.2,13.8,15.1,370,920,60,310),('B2 tay',18.6,18.15,20.4,485,948,42,267)]
def f(j):
    n,ta,t0,t1,x,y,s,W=j; c=cv2.VideoCapture('in.mp4'); a,b=round(t0*30),round(t1*30); c.set(1,a); F=[cv2.cvtColor(c.read()[1],6) for _ in range(b-a)]; ia=round(ta*30)-a; P={ia:(x,y)}
    for d in(1,-1):
        i=ia; h=s//2+4
        while 0<=i+d<len(F):
            X,Y=P[i]; X,Y=int(round(X)),int(round(Y))
            if min(X-h,Y-h)<0 or X+h>=720 or Y+h>=1280: break
            T=F[i][Y-h:Y+h,X-h:X+h]; r=45; x0,y0=max(0,X-h-r),max(0,Y-h-r); R=F[i+d][y0:Y+h+r,x0:X+h+r]
            if R.shape[0]<2*h or R.shape[1]<2*h: break
            q=cv2.matchTemplate(R,T,5); _,v,_,l=cv2.minMaxLoc(q)
            if v<.6: break
            P[i+d]=(x0+l[0]+h,y0+l[1]+h); i+=d
    k=sorted(P); p=np.array([P[i] for i in k],float); N=len(k); u=np.linspace(-1,1,N); o=[]
    for ax in(0,1):
        z=p[:,ax]-np.polyval(np.polyfit(u,p[:,ax],2),u); sp=np.abs(np.fft.rfft(z*np.hanning(N),1024)); fr=np.fft.rfftfreq(1024,1/30); g=fr>.5; o+=[100*(np.percentile(z,97)-np.percentile(z,3))/W,fr[np.argmax(sp*g)]]
    return f'{n:12s} n={N:3d} ngang {o[0]:5.1f}%đầu @{o[1]:.1f}Hz  dọc {o[2]:5.1f}% @{o[3]:.1f}Hz'
with Pool(4) as p: print('\n'.join(p.map(f,J)))

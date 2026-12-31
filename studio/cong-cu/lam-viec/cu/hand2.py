import cv2,numpy as np
from multiprocessing import Pool
# bám vật bằng template cập nhật dần; in biên độ + tần số
J=[('RUN tay T',37.5667,37.5,38.8,134,548,44,222),('RUN tay P',37.5667,37.5,38.8,412,671,44,222),('RUN than',37.5667,37.5,38.8,250,730,70,222),('DI than',9.4,8.7,11.4,360,740,60,264),('SL tay',38.95,38.9,40.5,0,0,44,220)][:4]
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

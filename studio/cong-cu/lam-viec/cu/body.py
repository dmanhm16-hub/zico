import cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
def row(a):
    t,n,step,x,y,w,h,lab=a; c=cv2.VideoCapture('in.mp4'); s=round(t*30); c.set(1,s); o=[]
    for i in range(n*step):
        ok,f=c.read()
        if i%step==0:
            f=cv2.resize(f[y:y+h,x:x+w],(110,int(110*h/w))); f=np.clip(255*(f/255.)**.65,0,255).astype(np.uint8); cv2.putText(f,str(i),(3,12),0,.4,(0,255,255),1); o.append(f)
    r=np.hstack(o); cv2.putText(r,lab,(40,14),0,.5,(80,255,80),2); return r
L=[(9.0,18,1,60,240,480,860,'DI'),(37.55,18,1,120,300,480,860,'CHAY'),(37.55+.6,18,1,120,300,480,860,'CHAY tiep'),(16.0,18,2,300,640,420,640,'DI VAC'),(28.7,18,2,0,440,400,620,'KHIENG'),(55.7,18,3,100,150,600,900,'BI GIAT'),(100.5,18,5,0,200,720,900,'VAY TAY')]
with ThreadPoolExecutor(4) as e: R=list(e.map(row,L))
cv2.imwrite('g/b1.jpg',np.vstack(R[:4])); cv2.imwrite('g/b2.jpg',np.vstack(R[4:]))
L=[(2.5,18,4,0,250,720,1000,'DO NHA'),(43.1,18,4,0,350,720,700,'TRUON'),(38.9,18,3,60,280,600,900,'SA LAY'),(77.3,18,2,40,600,360,660,'LINH DI'),(103.0,18,2,0,200,720,900,'VAY 2')]
with ThreadPoolExecutor(4) as e: R=list(e.map(row,L))
cv2.imwrite('g/b3.jpg',np.vstack(R))

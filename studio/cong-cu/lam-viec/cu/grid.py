import cv2,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
# mỗi mục: t,x0,y0,w,h  -> phóng to + lưới 20px (nhãn mỗi 40px theo toạ độ gốc)
def cell(a,H=1000):
    t,x0,y0,w,h=a; c=cv2.VideoCapture('in.mp4'); c.set(0,t*1000); _,f=c.read()
    f=f[y0:y0+h,x0:x0+w]; k=H/h; f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
    f=np.clip(255*(f/255.)**.6,0,255).astype(np.uint8)
    for v in range((x0+19)//20*20,x0+w,20):
        X=int((v-x0)*k); cv2.line(f,(X,0),(X,H),(0,255,255) if v%100==0 else (120,160,120),1)
        if v%40==0: cv2.putText(f,str(v),(X+1,12),0,.42,(0,255,255),1)
    for v in range((y0+19)//20*20,y0+h,20):
        Y=int((v-y0)*k); cv2.line(f,(0,Y),(f.shape[1],Y),(0,255,255) if v%100==0 else (120,160,120),1)
        if v%40==0: cv2.putText(f,str(v),(1,Y-2),0,.42,(0,255,255),1)
    cv2.putText(f,f't={t}',(f.shape[1]//2,H-8),0,.7,(255,255,255),2); return f
def sheet(name,items): cv2.imwrite(name,np.hstack([cell(i) for i in items]),[1,88])
S={'g/1.jpg':[(0.2,60,540,400,740),(6.6,120,340,480,940),(9.4,100,240,460,860)],
'g/2.jpg':[(7.6,0,480,720,680),(14.2,150,380,440,860)],
'g/3.jpg':[(18.6,0,320,360,860),(18.6,360,420,360,860),(25.3,20,440,340,760)],
'g/4.jpg':[(28.9,0,430,360,640),(28.9,400,430,320,640),(38.2,240,360,320,700)],
'g/5.jpg':[(54.4,0,260,420,640),(56.3,360,180,360,840),(77.3,60,620,320,640)],
'g/6.jpg':[(77.3,340,620,260,480),(85.2,60,300,520,900),(86.3,40,380,440,660)],
'g/7.jpg':[(89.5,200,460,320,640),(96.4,0,20,480,1080),(98.3,60,320,260,440)],
'g/8.jpg':[(16.5,300,840,300,420),(16.5,500,680,220,380),(100.2,0,560,260,520)]}
with ThreadPoolExecutor(4) as e: list(e.map(lambda kv:sheet(*kv),S.items()))

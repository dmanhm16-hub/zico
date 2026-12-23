"""Đổi bộ đồ xanh của Cừu thành đồ Noel: python santa.py ../long-sleep/assets/sheep.png assets/sheep.png"""
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1],-1);h=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2HSV).astype(np.float32)
m=((h[...,0]>85)&(h[...,0]<115)&(h[...,1]>70)).astype(np.float32);m=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3))),(0,0),1)[...,None]
v=h[...,2]/255;s=np.clip(h[...,1]/255*1.55,0,.86)
r=np.stack([np.full_like(v,177),s*255,np.clip(v*.93,0,1)*255],-1).astype(np.uint8);r=cv2.cvtColor(r,cv2.COLOR_HSV2BGR)
a[...,:3]=(a[...,:3]*(1-m)+r*m).astype(np.uint8)
def dot(c,rad,col):cv2.circle(a,c,rad,col,-1,cv2.LINE_AA)
x,y=512,52
pts=[(int(x+30*np.cos(t)),int(y+22*np.sin(t)))for t in np.linspace(0,6.28,9)[:-1]]
for p in pts:dot(p,24,(50,36,43,255))
for p in pts+[(x,y)]:dot(p,19,(252,250,250,255))
dot((x-3,y-3),30,(255,255,255,255));cv2.imwrite(sys.argv[2],a)

import cv2,numpy as np
S='/home/user/zico/studio/cong-cu/lam-viec/cu/'
c=cv2.VideoCapture(S+'in.mp4'); c.set(0,96400); r=c.read()[1]
def norm(im,x0,x1,top,foot,H=900):   # đưa bề ngang đầu về 340px, chân về cùng đường
    k=340/(x1-x0); q=cv2.resize(im,None,fx=k,fy=k,interpolation=2); cx=int((x0+x1)/2*k); y1=int(foot*k)+30; out=np.full((1040,520,3),200,np.uint8); a=cx-260; sx=max(0,a); ex=min(q.shape[1],a+520); sy=max(0,y1-1040); cr=q[sy:y1,sx:ex]; out[1040-cr.shape[0]-max(0,0):1040,sx-a:sx-a+cr.shape[1]]=cr; return out
g=np.clip(255*(r/255.)**.6,0,255).astype(np.uint8)
im=cv2.imread('out/still-1.5.jpg'); k=1200/900*24/26; C=lambda v:600+(v-450)*k
def bb(x0,x1):
    d=np.abs(im[:,x0:x1].astype(int)-im[2,2]).max(2); return
a=norm(g,27,391,155,1059); b=norm(im,round(C(257)),round(C(390)),0,round(C(631))); c3=norm(im,round(C(509)),round(C(643)),0,round(C(631)))
for f,t in((a,'GOC 96.4s'),(b,'V2 (cu)'),(c3,'V3 (moi)')): cv2.putText(f,t,(12,34),0,1,(0,0,0),5); cv2.putText(f,t,(12,34),0,1,(255,255,255),2)
cv2.imwrite('out/so-sanh.jpg',np.hstack([a,b,c3]))

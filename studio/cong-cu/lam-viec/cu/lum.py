import cv2,sys,numpy as np,subprocess
T=[float(x) for x in sys.argv[1].split(',')]
L=lambda im:cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
def vid(p,ts):
  c=cv2.VideoCapture(p);o=[]
  for t in ts: c.set(0,t*1000);_,f=c.read();o.append(L(f))
  return o
f=lambda a:[round(float(np.mean([g.mean() for g in a])),1)]+[round(float(np.mean([np.percentile(g,p) for g in a])),1) for p in(10,50,90)]
n=[t for t in T if not(63<t<66 or t>69)]
print('mau dem',f(vid('/home/user/zico/studio/cong-cu/lam-viec/cu/in.mp4',range(1,72,3))))
print('cu',f(vid('out/con-do-khong-nguoi-lai.mp4',n)))
print('moi',f([L(cv2.imread('out/still-%s.jpg'%(('%g'%t)))) for t in n]))
ims=[cv2.resize(cv2.imread('out/still-%g.jpg'%t),(255,453)) for t in T]+[np.zeros((453,255,3),np.uint8)]*2
cv2.imwrite('out/st.jpg',np.vstack([np.hstack(ims[i:i+8]) for i in range(0,32,8)]))

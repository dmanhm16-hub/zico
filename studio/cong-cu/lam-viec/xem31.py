# xem30.py 1,2,3 ra.jpg : tấm lớn 6 khung mỗi cảnh
import cv2,json,numpy as np,os,sys
J=json.load(open('scenes/hat-gao-be.giong.json')); st=[0]
for j in J: st.append(st[-1]+round(j['dur']*30))
R=[]
for s in map(int,sys.argv[1].split(',')):
    n=st[s]-st[s-1]; r=[]
    for f in(.05,.22,.42,.62,.8,.95):
        p=f'out/frames-hg/{st[s-1]+int(f*n):05d}.jpg'; i=cv2.imread(p) if os.path.exists(p) else np.zeros((1920,1080,3),np.uint8)
        i=cv2.resize(i,(330,587),interpolation=cv2.INTER_AREA); cv2.putText(i,f'{s} {f}',(6,24),0,.7,(0,0,255),2); r.append(i)
    R.append(np.hstack(r))
cv2.imwrite(sys.argv[2],np.vstack(R),[1,88])

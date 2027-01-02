# to1.py ra.jpg 39@.6 32@4.5 … [rộng=460]: phóng to đúng khung đã xuất (giây trong cảnh)
import sys,cv2,json,numpy as np
T=np.cumsum([0]+[j['dur'] for j in json.load(open('scenes/quay-do-that-lac.giong.json'))]); L=[]
for a in sys.argv[2:]:
    s,t=a.split('@'); i=int(round((T[int(s)-1]+float(t))*30)); m=cv2.imread(f'out/frames-qd/{i:05d}.jpg'); m=cv2.resize(m,(460,818),interpolation=cv2.INTER_AREA); cv2.putText(m,a,(6,24),0,.8,(0,0,255),2); L.append(m)
cv2.imwrite(sys.argv[1],np.hstack(L),[1,88])

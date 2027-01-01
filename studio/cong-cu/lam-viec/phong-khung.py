# phong-khung.py "27:0.9,30:4.5" ra.jpg cột rộng : phóng to khung đã xuất (out/frames-dc)
import json,cv2,sys,numpy as np
T=np.cumsum([0]+[j['dur'] for j in json.load(open('scenes/tiem-sua-do-choi.giong.json'))]); k,w=int(sys.argv[3]),int(sys.argv[4]); L=[]
for x in sys.argv[1].split(','):
    s,t=x.split(':'); m=cv2.imread('out/frames-dc/%05d.jpg'%(round(T[int(s)-1]*30)+round(float(t)*30))); m=cv2.resize(m,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(m,x,(6,24),0,.8,(0,0,255),2); L.append(m)
while len(L)%k: L.append(np.zeros_like(L[0]))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+k]) for i in range(0,len(L),k)]),[1,88])

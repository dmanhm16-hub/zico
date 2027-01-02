# phongto38.py "1:2.4,1:2.8,38:0.2" ra.jpg [rộng=480] : phóng to khung đã xuất
import sys,cv2,json,numpy as np
T=np.cumsum([0]+[j['dur'] for j in json.load(open('scenes/ngon-den-nhay-ba-cai.giong.json'))]); w=int(sys.argv[3]) if len(sys.argv)>3 else 480; L=[]
for q in sys.argv[1].split(','):
    s,t=q.split(':'); i=int(round((T[int(s)-1]+float(t))*30)); m=cv2.imread(f'out/frames-hd/{i:05d}.jpg'); m=np.zeros((w*16//9,w,3),np.uint8) if m is None else cv2.resize(m,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(m,q,(6,22),0,.7,(0,0,255),2); L.append(m)
cv2.imwrite(sys.argv[2],np.hstack(L),[1,88])

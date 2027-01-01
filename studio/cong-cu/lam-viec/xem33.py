# xem33.py 1,2,3 ra.jpg [khung mỗi cảnh=8] [rộng=236] : tấm soi, mỗi cảnh một hàng
import sys,cv2,json,numpy as np
T=np.cumsum([0]+[j['dur'] for j in json.load(open('scenes/con-cho-chon-loi-hua.giong.json'))]); H=[]
k=int(sys.argv[3]) if len(sys.argv)>3 else 8; w=int(sys.argv[4]) if len(sys.argv)>4 else 236
for s in map(int,sys.argv[1].split(',')):
    a,b=int(round(T[s-1]*30)),int(round(T[s]*30))-1; L=[]
    for i in np.linspace(a+1,b-1,k).astype(int):
        m=cv2.imread(f'out/frames-cv/{i:05d}.jpg'); m=np.zeros((w*16//9,w,3),np.uint8) if m is None else cv2.resize(m,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(m,f'{s}:{(i-a)/30:.1f}',(4,16),0,.5,(0,0,255),1); L.append(m)
    H.append(np.hstack(L))
cv2.imwrite(sys.argv[2],np.vstack(H),[1,86])

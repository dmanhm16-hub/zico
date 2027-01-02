# day38.py "36@2.5-4.3" ra.jpg [số khung=16] [rộng=250]: soi dày một đoạn, xếp nhiều hàng 8 khung
import sys,cv2,json,numpy as np
T=np.cumsum([0]+[j['dur'] for j in json.load(open('scenes/ngon-den-nhay-ba-cai.giong.json'))]); s,r=sys.argv[1].split('@'); x,y=map(float,r.split('-')); k=int(sys.argv[3]) if len(sys.argv)>3 else 16; w=int(sys.argv[4]) if len(sys.argv)>4 else 250; L=[]
for q in np.linspace(x,y,k):
    i=int(round((T[int(s)-1]+q)*30)); m=cv2.imread(f'out/frames-hd/{i:05d}.jpg'); m=np.zeros((w*16//9,w,3),np.uint8) if m is None else cv2.resize(m,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(m,f'{s}:{q:.2f}',(4,16),0,.5,(0,0,255),1); L.append(m)
while len(L)%8: L.append(L[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+8]) for i in range(0,len(L),8)]),[1,86])

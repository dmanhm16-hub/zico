# tam-khung.py <phim> <thư mục khung> <từ cảnh> <tới cảnh> ra.jpg : 6 khung mỗi cảnh từ khung đã render
import sys,json,cv2,numpy as np
P,D,a,b,o=sys.argv[1:]; J=json.load(open(f'scenes/{P}.giong.json')); T=np.cumsum([0]+[round(j['dur']*30) for j in J]); R=[]
for c in range(int(a),int(b)+1):
    r=[]
    for f in (.02,.2,.4,.6,.8,.98):
        i=int(T[c-1]+f*(T[c]-T[c-1]-1)); m=cv2.imread(f'{D}/{i:05d}.jpg'); m=cv2.resize(m,(300,533),interpolation=cv2.INTER_AREA); cv2.putText(m,f'{c} {i/30:.1f}s',(6,24),0,.6,(0,0,255),2); r.append(m)
    R.append(np.hstack(r))
cv2.imwrite(o,np.vstack(R),[1,88])

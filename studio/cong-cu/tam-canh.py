# tam-canh.py <phim> <thư mục khung> <cảnh,cảnh,...> <số khung> <rộng> ra.jpg : mỗi cảnh một hàng, trải đều từ khung đầu tới khung cuối
import sys,json,cv2,numpy as np
P,D,S,n,w,o=sys.argv[1:7]; n=int(n); w=int(w); J=json.load(open(f'scenes/{P}.giong.json')); t=0; R=[]; S={int(x) for x in S.split(',')}
for i,j in enumerate(J):
    a=int(np.ceil(t*30-1e-3)); t+=j['dur']; b=int(t*30+1e-3)-1
    if i+1 not in S: continue
    r=np.hstack([cv2.resize(cv2.imread(f'{D}/{a+round((b-a)*k/(n-1)):05d}.jpg'),(w,w*16//9)) for k in range(n)]); cv2.putText(r,str(i+1),(6,40),0,1.3,(0,0,255),4); R.append(r)
cv2.imwrite(o,np.vstack(R),[1,86])

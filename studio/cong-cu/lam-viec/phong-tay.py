# phong-tay.py out/tay36.txt ra.jpg : phóng to mọi chỗ soat-tay báo (từ khung đã xuất). xanh = bàn tay, đỏ = đích
import json,cv2,sys,re,numpy as np
T=np.cumsum([0]+[j['dur'] for j in json.load(open('scenes/tiem-sua-do-choi.giong.json'))]); L=[]
for d in open(sys.argv[1]):
    m=re.match(r'cảnh (\d+) \| (.*?) \| ([\d.]+) m lúc ([\d.]+)s.*ở ([-\d.,]+)',d)
    if not m or 'rời tay' in m[2]: continue
    s,t=int(m[1]),float(m[4]); x0,y0,x1,y1=map(float,m[5].split(',')); im=cv2.imread('out/frames-dc/%05d.jpg'%(round(T[s-1]*30)+round(t*30))); H,W=im.shape[:2]
    cv2.circle(im,(int(x0*W),int(y0*H)),10,(255,120,0),3); cv2.circle(im,(int(x1*W),int(y1*H)),10,(0,0,255),3)
    im=cv2.copyMakeBorder(im,400,400,400,400,cv2.BORDER_CONSTANT); cx,cy=int((x0+x1)/2*W)+400,int((y0+y1)/2*H)+400; cx=min(max(cx,300),W+500); cy=min(max(cy,300),H+500); q=cv2.resize(im[cy-280:cy+280,cx-280:cx+280],(310,310)); cv2.putText(q,f"{s} {m[4]}s {m[3]}",(4,20),0,.6,(0,255,255),2); L.append(q)
while len(L)%6: L.append(np.zeros((310,310,3),np.uint8))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+6]) for i in range(0,len(L),6)]),[1,88])

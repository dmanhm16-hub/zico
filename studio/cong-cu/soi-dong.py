# soi-dong.py <thư mục khung> <khung đầu> <bước> <số khung> <cột> <rộng> ra.jpg : dãy khung liền nhau cỡ lớn để soi động tác
import sys,cv2,numpy as np
D,a,b,n,c,w,o=sys.argv[1:]; a,b,n,c,w=map(int,(a,b,n,c,w)); I=[]
for i in range(a,a+b*n,b):
    m=cv2.imread(f'{D}/{i:05d}.jpg'); m=cv2.resize(m,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(m,f'{i/30:.2f}',(6,22),0,.6,(0,0,255),2); I.append(m)
while len(I)%c: I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[i:i+c]) for i in range(0,len(I),c)]),[1,88])

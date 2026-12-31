# tấm xem 3 khung mỗi cảnh từ khung đã render: python3 tam13.py từ đến ra.jpg
import json,cv2,numpy as np,os,sys
a,b,ra=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
J=json.load(open('scenes/cai-bong.giong.json')); T=np.cumsum([0]+[round(j['dur']*30) for j in J]); im=[]
for i in [int(x)-1 for x in sys.argv[4].split(',')]:
    for f in(.12,.5,.9):
        p='out/frames-cb/%05d.jpg'%int(T[i]+f*(T[i+1]-T[i]))
        x=cv2.resize(cv2.imread(p),(300,533),interpolation=cv2.INTER_AREA) if os.path.exists(p) else np.zeros((533,300,3),np.uint8)
        if f==.12: cv2.putText(x,str(i+1),(8,40),0,1.2,(0,0,255),3)
        im.append(x)
im+=[np.zeros((533,300,3),np.uint8)]*(-len(im)%6)
cv2.imwrite(ra,np.vstack([np.hstack(im[u:u+6]) for u in range(0,len(im),6)]),[1,88])

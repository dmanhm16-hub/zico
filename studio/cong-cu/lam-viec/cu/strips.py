import numpy as np,cv2
N={'0':0.0,'A':8.7,'B1':18.15,'B2':18.15,'C':84.15,'E':89.15,'F':96.45,'G':98.25,'H':13.75,'J':53.75,'P':31.85,'Q':33.5,'R':57.7,'T':91.85}
def strip(k,step,cols=20,sz=118,rows=2):
    a=np.load(f'st/{k}.npy'); out=[]
    for i in range(0,min(len(a),step*cols*rows),step):
        f=a[i][30:190,20:180]; f=cv2.resize(f,(sz,sz),interpolation=3); f=np.clip(255*(f/255.)**.7,0,255).astype(np.uint8); cv2.putText(f,str(i),(3,12),0,.4,(0,255,255),1); out.append(f)
    while len(out)%cols: out.append(np.zeros((sz,sz,3),np.uint8))
    R=[np.hstack(out[i:i+cols]) for i in range(0,len(out),cols)]; cv2.putText(R[0],k,(70,14),0,.5,(80,255,80),2); return np.vstack(R)
cv2.imwrite('g/s1.jpg',np.vstack([strip(k,2,18,110) for k in['A','B1','E']]))
cv2.imwrite('g/s2.jpg',np.vstack([strip(k,2,18,110) for k in['F','J','R','T']]))
cv2.imwrite('g/s3.jpg',np.vstack([strip(k,3,18,110) for k in['0','B2','C','G','H','P','Q']]))

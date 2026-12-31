import cv2,json,sys,os,numpy as np
J=json.load(open('scenes/trung-khon-hon-vit.giong.json')); st=[0]
for j in J: st.append(st[-1]+round(j['dur']*30))
D=sys.argv[4] if len(sys.argv)>4 else 'out/frames-tk'; C=[]; w=int(sys.argv[3]); du=[]
a,b=map(int,sys.argv[1].split('-'))
for i in range(a-1,b):
    K=[int(st[i]+(st[i+1]-st[i])*q) for q in(.12,.45,.8)]
    if all(os.path.exists(f'{D}/{k:05d}.jpg') for k in K): du.append(i+1); C+=[cv2.resize(cv2.imread(f'{D}/{k:05d}.jpg'),(w,w*16//9),interpolation=cv2.INTER_AREA) for k in K]
print(du); n=9
while len(C)%n: C.append(np.zeros_like(C[0]))
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(C[i:i+n]) for i in range(0,len(C),n)]))

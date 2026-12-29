# Cảnh cuối tập 16: tua ngược cả phim từ các khung đã render. python3 tua-nguoc.py <thư mục khung> <phim> <cảnh>
import json,cv2,numpy as np,sys
D,phim,ca=sys.argv[1],sys.argv[2],int(sys.argv[3]); J=json.load(open(f'scenes/{phim}.giong.json')); T=np.cumsum([0]+[round(j['dur']*30) for j in J]); d=D+'/%05d.jpg'
a,b=int(T[ca-1]),int(T[ca]); n=b-a
goc=[cv2.imread(d%i) for i in range(a,b)]                       # khung gốc của cảnh: lấy lớp chữ "TUA LẠI" ở góc trên trái
chon=[47,44,37,33,27,20,13,4]; m=n//(len(chon)+1); R=np.random.default_rng(7); L=[]
for s in chon:                                                  # mỗi cảnh cũ chạy lùi m khung, nhanh gấp 5
    e=int(T[s])-(26 if s==4 else 4); L+=[max(int(T[s-1])+1,e-5*k) for k in range(m)]
con=n-len(L); L+=[int(round(x)) for x in np.linspace(T[0]+32,T[0],con)]  # về đúng khung đầu phim
h,w=goc[0].shape[:2]; u=w/720; g0=goc[min(25,n-1)]; Y0,Y1=int(52*u),int(172*u); vang=np.abs(g0[int(80*u),:].astype(int)-np.array([40,201,255])).sum(1)<60; X1=int(np.where(vang[:int(w*.8)])[0].max()+10*u); X0=int(30*u)
MAT=np.zeros((h,w),np.float32); r=int(33*u); cv2.rectangle(MAT,(X0+r,Y0+int(3*u)),(X1-r,Y1-int(3*u)),1,-1); cv2.rectangle(MAT,(X0,Y0+int(3*u)+r),(X1,Y1-int(3*u)-r),1,-1)
for cx in(X0+r,X1-r):
    for cy in(Y0+int(3*u)+r,Y1-int(3*u)-r): cv2.circle(MAT,(cx,cy),r,1,-1,cv2.LINE_AA)
for i,src in enumerate(L):
    x=cv2.imread(d%src).astype(np.float32); k=1-max(0,(i-(n-8))/7)      # nhạt dần để nối liền vòng lặp
    if k>0:
        y0=int((i*.043%1)*h); yy=np.arange(h); lech=(14*k*np.exp(-((yy-y0)/60.)**2)*np.sin(yy*.35+i)+2*k*np.sin(yy*.02+i*1.7)).astype(np.float32)
        gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),yy.astype(np.float32)); x=cv2.remap(x,gx+lech[:,None],gy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        s=int(5*k); x[:,:,2]=np.roll(x[:,:,2],s,1); x[:,:,0]=np.roll(x[:,:,0],-s,1)
        x*=1-.07*k*((yy//4)%2)[:,None,None]; x+=R.normal(0,5*k,(h,w,1)).astype(np.float32)
        b1=np.exp(-((yy-y0)/26.)**2)[:,None,None]; x+=b1*46*k
    if 3<=i<n-5: x=x*(1-MAT[:,:,None])+g0.astype(np.float32)*MAT[:,:,None]
    cv2.imwrite(d%(a+i),np.clip(x,0,255).astype(np.uint8),[1,95])
print('tua nguoc',n,'khung',L[0],'->',L[-1])

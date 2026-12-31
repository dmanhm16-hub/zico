import cv2,numpy as np
def fr(t): c=cv2.VideoCapture('in.mp4'); c.set(0,t*1000); return c.read()[1]
P={'DA (tối | sáng)':[('Bình đêm',9.4,(250,610),(430,620)),('Trai làng đèn',14.2,(262,650),(465,735)),('Ông lão đèn',18.6,(490,650),(690,740)),('Phu khiêng xa đèn',28.9,(30,680),(110,690)),('Bình đèn xe',54.4,(130,520),(270,540)),('Bà cụ sát đèn',85.2,(225,650),(340,705)),('Bà cụ trong nhà',86.3,(110,610),(220,680)),('Bà cụ hiên',89.5,(290,680),(400,690)),('Bình bình minh',96.4,(90,440),(320,450)),('Bộ đội',77.3,(100,900),(200,925))],
'BỘ PHẬN':[('tròng trắng bm|đêm',96.4,(148,357),None),('tròng trắng đêm',54.4,(165,470),None),('tròng trắng đèn',85.2,(252,566),None),('con ngươi',96.4,(180,360),None),('con ngươi đèn',85.2,(268,562),None),('má hồng',54.4,(163,493),None),('miệng',54.4,(207,498),None),('lưỡi',54.4,(207,527),None),('tóc bm',96.4,(200,200),None),('tóc đêm',28.9,(80,540),None)],
'ÁO':[('Bình bm',96.4,(170,650),None),('Bình đêm',9.4,(330,740),None),('nâu làng',28.9,(60,800),None),('xanh cổ vịt',28.9,(635,800),None),('hồng tím',77.3,(480,900),None),('lá bộ đội',77.3,(190,1060),None),('nâu bà cụ',89.5,(355,800),None),('nón',28.9,(640,545),None),('quần Bình bm',96.4,(168,950),None),('khăn',89.5,(270,580),None)]}
for k,L in P.items():
    print('##',k)
    for n,t,a,b in L:
        f=fr(t); o=[]
        for p in(a,b):
            if p: c=np.median(f[p[1]-4:p[1]+5,p[0]-4:p[0]+5].reshape(-1,3),0)[::-1]; o.append('#%02x%02x%02x (Y%d)'%(*c.astype(int),c@[.299,.587,.114]))
        print(f'{n:20s}',' | '.join(o))
# khớp sin nhịp đi: đầu Bình cảnh A; chạy 37.55-38.8
import json
R={r[0]:np.array(r[1]) for r in json.load(open('track.json'))}
def fit(t,v,W,fs):
    x=(t-t.mean()); best=None
    for f in fs:
        B=np.stack([np.sin(2*np.pi*f*x),np.cos(2*np.pi*f*x)]+[x**i for i in range(5)],1); c,_,_,_=np.linalg.lstsq(B,v,rcond=None); e=(v-B@c).std(); best=min(best or (9e9,),(e,f,2*np.hypot(c[0],c[1])))
    return best[1],best[2]
a=R['A binh di']; W=264*a[:,3].mean()
for n,i,fs in[('ngang',1,np.arange(1.7,2.6,.05)),('dọc',2,np.arange(3.6,5,.05)),('nghiêng độ',4,np.arange(1.7,2.6,.05))]:
    f,p=fit(a[:,0],a[:,i],W,fs); print('ĐI đầu',n,'%.2fHz'%f,'đỉnh-đỉnh', '%.1f%%đầu'%(100*p/W) if i<4 else '%.1f°'%p)

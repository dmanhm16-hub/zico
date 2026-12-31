import cv2,numpy as np
O='/home/user/zico/studio/out/'
T='7.32 9.78 12.32 14.6 20.64 23.02 25.12 27.12 29.62 31.66 33.98 36.42 38.08 40.34 43.18 50.78 53.38 56.18 58.68 61.52 64.3 67.46 74.46'.split()
def im(t):
    a=cv2.resize(cv2.imread(O+f'still-{t}.jpg'),(300,533),interpolation=3); cv2.putText(a,t,(6,26),0,.8,(0,255,255),2); return a
for n,L in(('s1',T[:12]),('s2',T[12:])):
    A=[im(t) for t in L]; A+=[np.zeros_like(A[0])]*(12-len(A)); cv2.imwrite(O+n+'.jpg',np.vstack([np.hstack(A[:6]),np.hstack(A[6:])]))

"""Tách mỗi tranh thành 3 lớp theo độ sâu (Depth-Anything-V2) để tạo chuyển động 2.5D."""
import sys,os,glob,cv2,numpy as np,torch
from transformers import pipeline
from PIL import Image
src,dm=sys.argv[1:3];torch.set_num_threads(4);os.makedirs('build/bg',exist_ok=True)
pipe=pipeline('depth-estimation',model=dm);W,H=2208,1262
for f in sorted(glob.glob(src+'/[a-z][0-9][0-9].png')+glob.glob(src+'/[a-z][0-9].png')):
    k=os.path.basename(f)[:-4]
    if k[0]=='t'or os.path.exists(f'build/bg/{k}_2.webp'):continue
    im=Image.open(f).convert('RGB');d=np.array(pipe(im)['depth']).astype(np.float32);d=(d-d.min())/(d.max()-d.min()+1e-6)
    a=cv2.cvtColor(np.array(im),cv2.COLOR_RGB2BGR);b=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4);b=np.clip(b*1.35-cv2.GaussianBlur(b,(0,0),1.6)*.35,0,255).astype(np.uint8)
    d=cv2.resize(d,(W,H),interpolation=cv2.INTER_CUBIC);t1,t2=np.quantile(d,.45),np.quantile(d,.8)
    def mask(t):return cv2.GaussianBlur(np.clip((d-t)/.05+.5,0,1).astype(np.float32),(0,0),2.2)
    m1,m2=mask(t1),mask(t2)
    def fill(m): # vá phần bị lớp trước che (ở độ phân giải nhỏ, chỉ lộ vài pixel)
        s=cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA);mm=cv2.dilate((cv2.resize(m,(W//4,H//4))>.05).astype(np.uint8)*255,np.ones((5,5)))
        band=mm.copy();inner=cv2.erode(mm,np.ones((21,21)));band[inner>0]=0;x=cv2.inpaint(s,band,4,cv2.INPAINT_TELEA) if inner.any() else cv2.inpaint(s,mm,4,cv2.INPAINT_TELEA)
        x=cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC);q=cv2.GaussianBlur(cv2.dilate(m,np.ones((9,9))),(0,0),3)[...,None];return(b*(1-q)+x*q).astype(np.uint8)
    cv2.imwrite(f'build/bg/{k}_0.jpg',fill(m1),[1,93])
    cv2.imwrite(f'build/bg/{k}_1.webp',np.dstack([fill(m2),(m1*255).astype(np.uint8)]),[64,92]);cv2.imwrite(f'build/bg/{k}_2.webp',np.dstack([b,(m2*255).astype(np.uint8)]),[64,92]);print(k,flush=True)

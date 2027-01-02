# dan.py ra.jpg bề_rộng g1.jpg g2.jpg … : dán các bảng ảnh cạnh nhau (2 cột) để xem một lần
import sys; from PIL import Image
q=[Image.open(f) for f in sys.argv[3:]]; W=int(sys.argv[2]); w=W//2; q=[x.resize((w,x.height*w//x.width)) for x in q]
H=[0,0]; P=[]
for x in q: c=0 if H[0]<=H[1] else 1; P.append((x,c*w,H[c])); H[c]+=x.height
o=Image.new('RGB',(W,max(H)))
for x,a,b in P: o.paste(x,(a,b))
o.save(sys.argv[1],quality=90)

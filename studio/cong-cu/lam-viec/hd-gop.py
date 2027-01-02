# hd-gop.py ra a b c : chồng các tấm soi (bỏ tấm thiếu), xoá tấm nhỏ sau khi ghép
import sys,os
from PIL import Image
f=[f'out/{i}.jpg' for i in sys.argv[2:]];r=f'out/{sys.argv[1]}.jpg'
if os.path.exists(r):os.remove(r)
print('thiếu:',[i for i in f if not os.path.exists(i)]);L=[Image.open(i) for i in f if os.path.exists(i)]
W=max(a.width for a in L);H=sum(a.height for a in L);c=Image.new('RGB',(W,H));y=0
for a in L: c.paste(a,(0,y));y+=a.height
c.save(r)

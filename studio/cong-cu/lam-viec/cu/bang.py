import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
S='/home/user/zico/studio/cong-cu/lam-viec/cu/'; O='/home/user/zico/studio/out/'
import subprocess
F=subprocess.run(['fc-match','-f','%{file}','Inter:bold'],capture_output=True,text=True).stdout
ft=lambda s:ImageFont.truetype(F,s)
def fr(t): c=cv2.VideoCapture(S+'in.mp4'); c.set(0,t*1000); return cv2.cvtColor(c.read()[1],4)
def crop(t,x,y,w,h,W,H,g=.62):
    f=fr(t)[max(0,y):y+h,max(0,x):x+w]; k=min(W/f.shape[1],H/f.shape[0]); f=cv2.resize(f,(int(f.shape[1]*k),int(f.shape[0]*k)),interpolation=2); f=np.clip(255*(f/255.)**g,0,255).astype(np.uint8); im=Image.new('RGB',(W,H),'#1a2233'); im.paste(Image.fromarray(f),((W-f.shape[1])//2,(H-f.shape[0])//2)); return im
def grid(items,cols,W,H,out,title):
    rows=-(-len(items)//cols); L=58; im=Image.new('RGB',(cols*(W+10)+10,60+rows*(H+L+8)),'#f6f1ea'); d=ImageDraw.Draw(im); d.text((14,14),title,font=ft(28),fill='#222')
    for i,(a,l1,l2) in enumerate(items):
        x=10+(i%cols)*(W+10); y=60+(i//cols)*(H+L+8); im.paste(a if isinstance(a,Image.Image) else crop(*a,W,H),(x,y)); d.text((x+4,y+H+5),l1,font=ft(19),fill='#111'); d.text((x+4,y+H+30),l2,font=ft(15),fill='#555')
    im.save(O+out,quality=92)
N=[((96.4,0,20,440,1070),'Bình – 96,4s','tóc dựng · áo xanh nhạt 2 túi · quần chàm'),((18.6,400,440,320,740),'Ông lão – 18,6s','tóc mai, ria, râu dê, mày bạc · áo nâu'),((85.2,60,300,480,900),'Bà cụ – 85,2s','khăn mỏ quạ · dải tóc bạc · đèn chai'),((28.9,0,490,190,520),'Trai làng – 28,9s','tóc úp · áo nâu vàng · khiêng đòn tre'),
((28.9,470,460,250,560),'Phu nón lá – 28,9s','nón che nửa mắt · áo xanh cổ vịt'),((77.4,385,660,190,360),'Cô nón lá – 77,4s','nón · áo hồng tím · đèn'),((16.5,535,740,160,290),'Cô tóc tết – 16,5s','bím tóc vắt trước ngực · áo vàng đất'),((77.3,60,690,270,590),'Bộ đội mũ cối – 77,3s','mũ cối · quân phục lá · vác cột'),
((81.4,270,500,430,680),'Mũ tai bèo – 81,4s','vành lượn sóng · mắt cười híp'),((82.6,0,530,260,570),'Chị cầm đèn – 82,6s','tóc rẽ ngôi + tóc dài · áo nâu'),((76.3,90,670,250,310),'Bé trai – 76,3s','thấp ~3/4 · áo cam nâu · nghiến răng'),((64.3,380,980,200,280),'Chị áo xanh – 64,3s','tóc rẽ lệch · mắt cười · áo xanh lá'),
((73.2,85,565,120,260),'Lính lái xe – 73,2s','để đầu trần · quân phục · ôm đầu'),((77.6,600,640,120,220),'Phu áo chàm – 77,6s','nón · áo xanh chàm · hai tay đội vật'),((3.4,40,330,180,330),'Người dỡ mái – 3,4s','áo xám nâu · cau mày'),((54.4,0,280,400,640),'Bình lúc sốc – 54,4s','mắt to, con ngươi co nhỏ, giọt mồ hôi')]
grid(N,4,330,440,'1-nhan-vat-goc.jpg','16 mẫu nhân vật trích từ video gốc (đã tăng sáng để dễ nhìn)')
def st(k,i,s=230): f=np.load(S+f'st/{k}.npy')[i][22:188,17:183,::-1]; f=np.clip(255*(f/255.)**.7,0,255).astype(np.uint8); return Image.fromarray(cv2.resize(f,(s,s),interpolation=2))
def face(t,cx,cy,W,s=230): r=int(W*.56); return crop(t,int(cx-r),int(cy-r),2*r,2*r,s,s)
E=[(st('F',4),'Bình thản','miệng gạch ngang'),(st('F',30),'Vui','mày nhướng, miệng cong'),(st('R',2),'Lo','mày xếch, miệng lượn sóng'),(st('J',10),'Sốc','mắt to, ngươi co, miệng O'),(face(23.6,360,560,600),'Quát','mày chữ V, miệng há'),(face(76.3,545,745,220),'Gắng sức','mắt > <, nghiến răng'),
(face(86.3,214,560,285),'Buồn','miệng cong xuống'),(face(81.4,480,690,290),'Cười híp','mắt thành 2 vòng cung'),(face(40.5,360,600,360),'Hoảng','mắt > <, miệng hét'),(st('F',12),'Chớp mắt','2 gạch ngang dày'),(st('E',20),'Nói – khép','răng trên đứng yên'),(st('E',22),'Nói – há','hàm dưới hạ xuống')]
grid(E,6,230,230,'2-bieu-cam-goc.jpg','12 trạng thái mặt trong video gốc')
# dải thời gian
rows=[('CHỚP MẮT + ĐỔI SANG CƯỜI: nhắm đúng 5 khung, mở ra là đã cười (96,8–97,2s)','F',8,20),('BÌNH TĨNH → SỐC: đổi trong 1 khung, miệng há thêm ở khung sau (10,2–10,6s)','A',46,58),('LỜI NÓI: răng trên cố định, chỉ hàm dưới lên xuống (89,6–90,0s)','E',13,25),('ĐANG SỐC: đầu rung 6,4 lần/giây, ±1,7° (54,0–54,4s)','J',8,20)]
s=150; im=Image.new('RGB',(12*s+20,60+len(rows)*(s+44)),'#f6f1ea'); d=ImageDraw.Draw(im); d.text((12,14),'Từng khung hình liên tiếp (1 ô = 1/30 giây)',font=ft(26),fill='#222')
for r,(t,k,a,b) in enumerate(rows):
    y=60+r*(s+44); d.text((12,y),t,font=ft(19),fill='#333')
    for i in range(a,b): im.paste(st(k,i,s-4),(12+(i-a)*s,y+28)); d.text((16+(i-a)*s,y+30),str(i-a+1),font=ft(15),fill='#ff0')
im.save(O+'3-chuyen-dong-mat.jpg',quality=92)

def full(t,W,H,g=.75): return crop(t,0,0,720,1280,W,H,g)
L=[(full(9.4,300,533,1),'Đêm, không đèn – 9,4s','xanh lạnh phủ đều, mặt tối'),(full(14.2,300,533,1),'Đèn dầu gần – 14,2s','cam ấm phía đèn, nửa kia tối'),(full(18.6,300,533,1),'Đèn cầm tay – 18,6s','nửa mặt cam, nửa mặt lạnh'),(full(54.4,300,533,1),'Đêm trên nước – 54,4s','sáng từ một bên'),(full(85.2,300,533,1),'Đèn sát mặt – 85,2s','sáng từ dưới lên, tròng trắng ngả cam'),(full(96.4,300,533,1),'Bình minh – 96,4s','ngược sáng, mặt phẳng và nâu')]
grid(L,6,300,533,'4-anh-sang-goc.jpg','Cùng kiểu nhân vật, 6 kiểu ánh sáng (giữ nguyên độ sáng gốc)')
M=[('ĐI: tay trái/phải lên xuống ngược nhau, 1 chu kỳ khoảng 14 khung',9.0),('CHẠY: hai tay giơ cao, vung luân phiên, người ngả',37.6),('SA BÙN / HOẢNG: quơ tay, người gần như không xoay',40.0)]
w,h=225,400; im=Image.new('RGB',(8*w+20,60+3*(h+40)),'#f6f1ea'); d=ImageDraw.Draw(im); d.text((12,14),'Dáng chuyển động, mỗi ô cách nhau 2 khung (1/15 giây)',font=ft(26),fill='#222')
for r,(t,t0) in enumerate(M):
    y=60+r*(h+40); d.text((12,y),t,font=ft(20),fill='#333')
    for i in range(8): im.paste(full(t0+i/15,w-4,h-4),(12+i*w,y+30))
im.save(O+'5-dang-chuyen-dong-goc.jpg',quality=90)

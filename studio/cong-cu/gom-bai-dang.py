# Gom tiêu đề + mô tả + bình luận ghim của mọi tập (docs/dang-tiktok-*.md) thành một file chữ thuần để chép vào TikTok
import re,sys
D='/home/user/zico/docs/'; R={}
def doc(f): return open(D+f).read()
bo=lambda s:re.sub(r'\*\*|\(nên dùng\)','',s).strip()
def tach(ten,s):
    td=re.search(r'\*\*Tiêu đề\*\*\n(.*?)\n\n?\*\*Mô tả\*\*\n(.*?)\n\*\*Bình luận ghim\*\*\n(.*?)(?=\n## |\Z)',s,re.S); a=[bo(re.sub(r'^\d\. ','',l)) for l in td[1].strip().split('\n')]; return dict(ten=ten,td=a[0],mt=td[2].strip(),bl=td[3].strip())
s=doc('dang-tiktok-con-do.md'); m=re.search(r'## Tiêu đề\n(.*?)\n\n## Mô tả\n(.*?)\n## Bình luận ghim\n(.*)',s,re.S)
R[1]=dict(ten='Con đò không người lái',td=bo(m[1].split('\n')[0][3:]),mt='\n'.join(m[2].strip().split('\n')[1:]),bl=m[3].strip())
s=doc('dang-tiktok-tap-2-3.md'); i=s.index('## Tập 3'); q=s[:i]; m=re.search(r'Tiêu đề: \*\*(.*?)\*\*\n\nMô tả:\n(.*?)\n\nBình luận ghim: (.*)',q,re.S)
R[2]=dict(ten='Nhà hoang sáng đèn',td=m[1],mt=m[2],bl=m[3].split('\n')[0]); R[3]=tach('Sáng nào Tèo cũng đi trễ',s[i:])
for n in range(4,27): s=doc(f'dang-tiktok-tap-{n}.md'); R[n]=tach(re.search(rf'[Tt]ập {n}: (.*)',s)[1].strip(),s)
o=['XÓM LÁ: TIÊU ĐỀ VÀ MÔ TẢ 26 TẬP','Mỗi tập có 3 phần: tiêu đề, mô tả (kèm hashtag), bình luận ghim. Chép từng phần vào TikTok.','']
for n,r in sorted(R.items()):
    L=[l for l in r['mt'].split('\n') if l.strip() and not l.startswith('#') and 'hư cấu' not in l.lower()]; hc=[l for l in r['mt'].split('\n') if 'hư cấu' in l.lower()] or ['(Truyện hư cấu)']
    tg=re.findall(r'#\w+',r['mt']); tg=['#xomla']+[t for t in tg if t!='#xomla' and t not in('#hoathinhvietnam','#truyenngan' if n==1 else '')]; tg=tg[:5]
    o+=['='*36,f"TẬP {n}: {r['ten'].upper()}",'='*36,'','TIÊU ĐỀ',r['td'],'','MÔ TẢ',*L,*hc,'',' '.join(tg),'','BÌNH LUẬN GHIM',r['bl'],'','']
    print(n,len(r['td']),len(tg),r['ten'],'|',r['td'])
open(sys.argv[1],'w').write('\n'.join(o))

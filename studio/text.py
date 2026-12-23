"""[chạy trong thư mục tập] tạo subtitles.vi/ja.srt và UPLOAD.md từ timeline + upload.json"""
import json
T=json.load(open('build/timeline.json'));U=json.load(open('upload.json'));f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,int(t%1*1000));m=lambda t:'%d:%02d'%(t//60,t%60)
for k in('vi','ja'):
    with open(f'subtitles.{k}.srt','w')as o:
        for i,l in enumerate(T['lines']):o.write(f"{i+1}\n{f(l['t0'])} --> {f(l['t1'])}\n{l['vi'] if k=='vi' else l['cap'].replace('{','').replace('}','')}\n\n")
ch=['0:00 オープニング']+[f"{m(e['t'])} 第{e['a'].split('|')[0]}章 {e['a'].split('|')[1]}"for e in T['ev']if e['c']=='chapter']
end=next(e['t']for e in T['ev']if e['c']=='end');n='\n'
desc=f"""{U['desc']}

💬 {U['ask']}

▼目次
{n.join(ch)}

▼音声
VOICEVOX:ずんだもん
VOICEVOX:四国めたん
VOICEVOX:玄野武宏

▼音楽
{U['music']}

▼参考文献
{n.join('・'+r for r in U['refs'])}

※背景イラストはAIで生成しています。人物や場面の絵はイメージです。
{U.get('note','')+n if U.get('note') else ''}
{U['tags']}"""
assert len(desc)<4900,len(desc)
open('UPLOAD.md','w').write(f"""# {U['vi']}

**Tiêu đề (chọn 1)**
1. {U['t1']}
2. {U['t2']}

**Nghĩa:** {U['mean']}

**Nên đăng:** {U['when']}

**Mô tả** (giữ các dòng VOICEVOX: điều kiện giấy phép)

```
{desc}
```

**Bình luận ghim:** {U['pin']}

**Thumbnail:** `thumbnail.jpg`  |  **Phụ đề:** `subtitles.ja.srt`, `subtitles.vi.srt`

**Màn hình kết thúc:** từ {m(end)} (20 giây) đã chừa sẵn 2 khung video và 1 nút đăng ký.

**Khi YouTube hỏi về nội dung AI:** tranh nền và giọng đọc là tổng hợp, hãy khai báo đúng như vậy.
""")
print(ch[-1],'| end',m(end),'| dài',m(T['dur']),'| mô tả',len(desc),'ký tự')

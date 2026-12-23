"""Tạo phụ đề .srt và UPLOAD.md (mốc chương tự lấy từ timeline)."""
import json
T=json.load(open('build/timeline.json'));f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,int(t%1*1000));m=lambda t:'%d:%02d'%(t//60,t%60)
for k in('vi','ja'):
    with open(f'subtitles.{k}.srt','w')as o:
        for i,l in enumerate(T['lines']):o.write(f"{i+1}\n{f(l['t0'])} --> {f(l['t1'])}\n{l['vi'] if k=='vi' else l['cap'].replace('{','').replace('}','')}\n\n")
ch=['0:00 オープニング']+[f"{m(e['t'])} 第{e['a'].split('|')[0]}章 {e['a'].split('|')[1]}"for e in T['ev']if e['c']=='chapter']
end=[e['t']for e in T['ev']if e['c']=='end'][0]
open('UPLOAD.md','w').write(f"""# Thông tin đăng YouTube (copy – dán)

**Tiêu đề (chọn 1)**
1. 「寝なくても平気」な人の99％は、ただの寝不足。人は眠らないとどうなるのか【ショートスリーパーの真実】
2. 11日間眠らなかった高校生に起きたこと…「ショートスリーパー」の正体とは【ゆっくり聞ける睡眠ミステリー】

**Thumbnail:** `thumbnail.jpg`  |  **Phụ đề tải lên:** `subtitles.ja.srt`, `subtitles.vi.srt`

**Mô tả** (giữ các dòng VOICEVOX: điều kiện giấy phép)

```
今年話題になった「ショートスリーパー」。本物は何時間寝ているのか？眠らないと、人はどうなるのか？
ヒツジとフクロウ先生が、研究をもとに解説します。
睡眠不足チェック、あなたは何個あてはまった？コメントで教えてね！

▼目次
{chr(10).join(ch)}

▼音声
VOICEVOX:ずんだもん
VOICEVOX:四国めたん
VOICEVOX:玄野武宏

▼参考文献
・エビリー「YouTube流行語大賞2026」 https://kamuitracker.com/blog/archives/23212
・UCSF（短時間睡眠と遺伝子） https://www.ucsf.edu/news/2019/08/415261/after-10-year-search-scientists-find-second-short-sleep-gene
・柳沢正史教授の対談（週プレNEWS） https://news.nicovideo.jp/watch/nw17305134
・Randy Gardner（NPR, 2024） https://www.npr.org/2024/01/28/1227217274/sleep-deprivation-record
・Van Dongen et al., Sleep, 2003 https://pubmed.ncbi.nlm.nih.gov/12683469/
・Williamson & Feyer, 2000 https://pmc.ncbi.nlm.nih.gov/articles/PMC1739867
・Xie et al., Science, 2013 https://pubmed.ncbi.nlm.nih.gov/24136970/
・Fultz et al., Science, 2019 https://pubmed.ncbi.nlm.nih.gov/31672896
・Prather et al., Sleep, 2015 https://pmc.ncbi.nlm.nih.gov/articles/PMC4531398
・RAND Europe「Why Sleep Matters」 https://www.rand.org/pubs/research_reports/RR1791.html
・NASA（仮眠の研究） https://ntrs.nasa.gov/search.jsp?R=19950006379
・厚生労働省「健康づくりのための睡眠ガイド2023」 https://www.mhlw.go.jp/content/001305530.pdf

※背景イラストはAIで生成しています。人物の絵はイメージです。
※一般的な情報です。強い眠気や不調が続く場合は、医療機関へご相談ください。

#ショートスリーパー #睡眠 #ずんだもん #雑学 #解説
```

**Bình luận ghim:** 睡眠不足チェック、何個あてはまった？ 0・1・2・3 で教えてね🐑💤

**Màn hình kết thúc:** từ {m(end)} (16 giây) đã chừa sẵn 2 khung video và 1 nút đăng ký.
**Khi đăng:** trong YouTube Studio, trả lời câu hỏi về nội dung AI cho đúng (tranh nền và giọng đọc là tổng hợp).

# Dựng lại / sửa video
1. Sửa `script.txt` (lời thoại, cảnh `@bg`, đồ họa `@fx`, nhạc `@music`).
2. Bật VOICEVOX engine (cổng 50021), rồi chạy lần lượt:
   `python3 1_voice.py && python3 2_audio.py && node 3_render.js && python3 4_text.py`
   (tranh nền gốc ở `art/`; tách lớp: `python layers.py art <thư_mục_Depth-Anything-V2-Small>`; thumbnail: `node 3_render.js thumb`)

Nhạc: tự soạn bằng code, nhạc cụ FluidR3 GM (MIT). Tranh: Animagine XL 3.1 + SDXL-Lightning (OpenRAIL++). Font: OFL.
""")
print('\n'.join(ch),m(end))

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
1. なぜ日本人はクリスマスにチキンを食べるのか？サンタの正体と、泣ける「本当の話」6選
2. 【クリスマス】戦争が止まった夜。サンタの「本当の話」を知っていますか？

**Thumbnail:** `thumbnail.jpg`  |  **Phụ đề tải lên:** `subtitles.ja.srt`, `subtitles.vi.srt`

**Mô tả** (giữ các dòng VOICEVOX: điều kiện giấy phép)

```
サンタの赤い服は、コカ・コーラが決めた？ トナカイは、オス？メス？ なぜ日本だけ、チキン？
ヒツジとフクロウ先生が、クリスマスの「本当の話」を6つ紹介します。
後半は、ハンカチを用意してどうぞ。

🎄今年のクリスマス、どう過ごす？コメントで教えてね！

▼目次
{chr(10).join(ch)}

▼音声
VOICEVOX:ずんだもん
VOICEVOX:四国めたん
VOICEVOX:玄野武宏

▼音楽（著作権保護期間が終了した曲を、独自に編曲）
きよしこの夜／ジングルベル／牧人羊を（The First Nowell）／ひいらぎかざろう／We Wish You a Merry Christmas／キャロル・オブ・ザ・ベル

▼参考文献
・インテージ「2026年クリスマス事情」 https://www.intage.co.jp/gallery/2026christmas/
・The Coca-Cola Company（サンタの歴史） https://www.coca-colacompany.com/about-us/history/haddon-sundblom-and-the-coca-cola-santas
・聖ニコラウスからサンタへ（TIME） https://time.com/5068085/st-nicholas-santa-history/
・トナカイの角と目（PBS） https://www.pbs.org/newshour/science/7-things-didnt-know-reindeer
・Ince et al., BMJ, 2012（赤い鼻） https://pmc.ncbi.nlm.nih.gov/articles/PMC3524369
・ルドルフの誕生（NPR） https://www.npr.org/2013/12/25/256579598/writing-rudolph-the-original-red-nosed-manuscript
・12月25日の由来（National Geographic） https://www.nationalgeographic.com/history/article/christmas-jesus-birthday-ancient-rome-saturnalia-sol-invictus
・日本最古のクリスマス（現代ビジネス） https://gendai.media/articles/-/48951
・大正天皇祭とクリスマス（現代ビジネス） https://gendai.media/articles/-/50194
・KFCとクリスマス（CNN） https://www.cnn.co.jp/business/35147384.html
・KFCの売り上げ（フードリンクニュース） https://www.foodrink.co.jp/news/2024/02/1475402.html
・サンタ追跡の始まり（Military Times） https://www.militarytimes.com/veterans/military-history/2025/12/24/the-real-story-of-how-norad-began-tracking-santa-claus/
・サンタの速さ（英エクセター大学） https://sciencedaily.com/releases/2016/12/161214115137.htm
・クリスマス休戦（The Gazette） https://www.thegazette.co.uk/awards-and-accreditation/content/287
・ヴァージニアの手紙（The Public Domain Review） https://publicdomainreview.org/collection/yes-virginia-there-is-a-santa-claus-1897/

※背景イラストはAIで生成しています。人物や場面の絵はイメージです。
※手紙と社説は、英語の原文をもとに要約・翻訳したものです。

#クリスマス #サンタクロース #ずんだもん #雑学 #解説
```

**Bình luận ghim:** 今年のクリスマスは… 🎄家族 🍰ひとり 💼仕事 💑恋人・友だち どれ？教えてね🐑

**Màn hình kết thúc:** từ {m(end)} (16 giây) đã chừa sẵn 2 khung video và 1 nút đăng ký.
**Khi đăng:** trong YouTube Studio, trả lời câu hỏi về nội dung AI cho đúng (tranh nền và giọng đọc là tổng hợp).

# Dựng lại / sửa video
Sửa `script.txt`, bật VOICEVOX engine (cổng 50021), rồi chạy:
`python3 1_voice.py && python3 2_audio.py && node 3_render.js && python3 4_text.py`
Tách lớp tranh: `python layers.py art <thư_mục_Depth-Anything-V2-Small>`; thumbnail: `node 3_render.js thumb`; đồ Noel của Cừu: `santa.py`.

Nhạc cụ: FluidR3 GM (MIT). Tranh: Animagine XL 3.1 + SDXL-Lightning (OpenRAIL++). Font: OFL.
""")
print('\n'.join(ch),m(end))

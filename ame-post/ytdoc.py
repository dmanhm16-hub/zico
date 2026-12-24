"""ytdoc.doc(...) writes epN/output/YOUTUBE.md in the house format; @@CH@@ is filled by ytch.py after the mix."""
import os
R = os.path.dirname(os.path.abspath(__file__)); T = open(f"{R}/ep4/output/YOUTUBE.md").read(); cred = T[T.index("▼ 第1話「"):T.index("※声は音声合成です。")]
def doc(ep, label, name, t1, t1v, alts, body, tags, idea, kw, pin, pinv, when, notes=""):
    s = f"""# {label}: nội dung đăng YouTube (copy – paste)

## Tiêu đề / タイトル
{t1}

*({t1v} | Bưu điện Ngày Mưa, {name})*

Phương án A/B:
- {alts[0]}
- {alts[1]}

## Mô tả / 概要欄
```
{body.strip()}

▼ チャプター
@@CH@@

{cred}※声は音声合成です。物語・人物は、すべてフィクションです。

{tags}
```
*({idea})*

## Thẻ / タグ
{kw}, オリジナルアニメ, 短編アニメ, 泣けるアニメ, 感動, 絵本, 読み聞かせ, 大人の絵本, あめふり郵便局

## Bình luận ghim / 固定コメント
```
{pin.strip()}
```
*({pinv})*

## Khi tải lên
- {when}
- Thay dòng `（ここに第1話のURL）` bằng link tập 1. 20 giây cuối là đoạn chữ chạy, đặt màn hình kết thúc ở đó.
- Ngôn ngữ video: **日本語**. Phụ đề: `subtitles_ja.srt` (Nhật), `subtitles_vi.srt` (Việt). Thumbnail: `thumbnail.jpg`.
- **Bắt buộc giữ phần クレジット** trong mô tả: đó là điều kiện dùng giọng đọc.
{notes}"""
    os.makedirs(f"{R}/{ep}/output", exist_ok=True); open(f"{R}/{ep}/output/YOUTUBE.md", "w").write(s)

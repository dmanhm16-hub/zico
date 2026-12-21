# -*- coding: utf-8 -*-
"""Ghép video: khung 3D (576x1024) -> 1080x1920, chèn phụ đề, ghép âm thanh.

    python3 compose.py            # -> out/ong_ngoai_gac_keo_len3d.mp4
    python3 compose.py --draft    # cho phép thiếu khung (dùng khung gần nhất) để xem thử
"""
import argparse
import json
import os
import subprocess
import sys
import unicodedata

import cairo
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
FR = os.path.join(OUT, "frames")
FPS = 50          # v5
W, H = 1080, 1920
CAP_FONT = "Montserrat SemiBold"
EMPH_FONT = "Playfair Display"
CAP_Y = 1185          # ~62% chiều cao, như video mẫu (vị trí ưu tiên)
CAP_CANDS = [1185, 1300, 1420, 1540, 1660, 1060, 940]   # dời phụ đề khi khung mặt nằm ở dải này
BAND = (-110, 34)     # phần phụ đề chiếm theo chiều dọc quanh đường chân chữ (chữ nhấn to nhất)


_MAP = None


def src_frame(f, tl):
    """Khung đã render ứng với khung f của timeline hiện tại.
    Nếu giọng/nhịp đổi sau khi render (out/timeline_render.json là timeline lúc render), mỗi shot được
    co giãn từng đoạn: phần có lời [0, voice_d] -> [0, voice_d cũ], phần đuôi -> đuôi cũ. Không cần render lại."""
    global _MAP
    if _MAP is None:
        rp = os.path.join(OUT, "timeline_render.json")
        old = json.load(open(rp)) if os.path.exists(rp) else tl
        nfr = int(round(tl["total"] * FPS))
        _MAP = []
        for g in range(nfr):
            T = g / FPS
            s = next((x for x in tl["shots"] if x["t0"] <= T < x["t1"]), tl["shots"][-1])
            o = old["shots"][s["i"]]
            t = T - s["t0"]
            vn, vo = s["voice_d"], o["voice_d"]
            dn, do = s["t1"] - s["t0"], o["t1"] - o["t0"]
            if t <= vn:
                to = t * vo / vn
            else:
                to = vo + (t - vn) * (do - vo) / max(1e-6, dn - vn)
            f0o, f1o = int(round(o["t0"] * FPS)), int(round(o["t1"] * FPS))
            _MAP.append(int(min(max(round((o["t0"] + to) * FPS), f0o), f1o - 1)))
    return _MAP[f]


def caption_rows(tl):
    """Chọn cao độ phụ đề cho từng shot sao cho không đè lên mặt nhân vật (theo out/faces/*.json)."""
    rows = []
    fdir = os.path.join(OUT, "faces")
    for s in tl["shots"]:
        f0, f1 = int(round(s["t0"] * FPS)), int(round(s["t1"] * FPS))
        boxes = []
        for f in range(f0, f1):
            p = os.path.join(fdir, f"f_{src_frame(f, tl):05d}.json")
            if os.path.exists(p):
                boxes.append(json.load(open(p)))
        best, best_bad = CAP_Y, 1e9
        for y in CAP_CANDS:
            top, bot = y + BAND[0], y + BAND[1]
            bad = sum(any(b[1] < bot and b[3] > top and b[0] < 1020 and b[2] > 60 for b in fb) for fb in boxes)
            if bad < best_bad - 0.5:
                best, best_bad = y, bad
            if bad == 0:
                break
        rows.append(best)
    return rows


def nfc(s):
    return unicodedata.normalize("NFC", s)


def clamp01(x):
    return max(0.0, min(1.0, x))


def back_out(x, s=1.7):
    x = clamp01(x) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def text_w(ctx, s, size, face, slant, weight):
    ctx.save()
    ctx.select_font_face(face, slant, weight)
    ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    ctx.restore()
    return w


def text_shadowed(ctx, s, x, y, size, face, slant, weight, color, shadow=0.6):
    ctx.save()
    ctx.select_font_face(face, slant, weight)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    tx = x - ext.width / 2 - ext.x_bearing
    for dx, dy, a in ((0, 3, 0.25), (0, 5, 0.18), (2, 7, 0.12), (-2, 7, 0.12), (0, 9, 0.08)):
        ctx.move_to(tx + dx * size / 60, y + dy * size / 60)
        ctx.text_path(s)
        ctx.set_source_rgba(0, 0, 0, a * shadow / 0.55)
        ctx.fill()
    ctx.move_to(tx, y)
    ctx.text_path(s)
    ctx.set_source_rgba(0, 0, 0, 0.35)
    ctx.set_line_width(size * 0.06)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke_preserve()
    ctx.set_source_rgba(*color)
    ctx.fill()
    ctx.restore()


def draw_caption(ctx, caps, T, cy=CAP_Y):
    for c in caps:
        if c["t0"] <= T < c["t1"]:
            break
    else:
        return
    a = back_out(clamp01((T - c["t0"]) / 0.16))
    txt = nfc(c["text"])
    if c["emph"]:
        size = 118
        w = text_w(ctx, txt, size, EMPH_FONT, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD)
        if w > 960:
            size *= 960 / w
        ctx.save()
        ctx.translate(W / 2, cy)
        ctx.scale(a, a)
        text_shadowed(ctx, txt, 0, 0, size, EMPH_FONT, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD,
                      (0.99, 0.92, 0.76, 1), 0.85)
        ctx.restore()
    else:
        size = 62
        w = text_w(ctx, txt, size, CAP_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        if w > 960:
            size *= 960 / w
        ctx.save()
        ctx.translate(W / 2, cy)
        ctx.push_group()
        text_shadowed(ctx, txt, 0, 0, size, CAP_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL,
                      (1, 1, 1, 1), 0.7)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(clamp01(a))
        ctx.restore()


def grade(x):
    """Chỉnh màu nhẹ cho ấm và tươi như video mẫu: bão hoà +20%, tương phản chữ S nhẹ, ám ấm."""
    x = x / 255.0
    lum = (x * np.array([0.2126, 0.7152, 0.0722], np.float32)).sum(-1, keepdims=True)
    x = lum + (x - lum) * 1.2
    x = np.clip(x, 0, 1)
    x = np.clip(x * 1.04, 0, 1)
    x = x + 0.35 * (x - x * x) * (2 * x - 1)      # S-curve nhẹ (tăng tương phản)
    x = x * np.array([1.03, 1.0, 0.96], np.float32)
    return np.clip(x, 0, 1) * 255.0


_VIG = None


def vignette():
    global _VIG
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
        _VIG = (1 - 0.22 * np.clip((r - 0.55) / 0.6, 0, 1) ** 1.5)[..., None]
    return _VIG


def frame_img(f, draft):
    p = os.path.join(FR, f"f_{f:05d}.jpg")
    if not os.path.exists(p):
        if not draft:
            raise FileNotFoundError(p)
        k = f
        while k > 0 and not os.path.exists(os.path.join(FR, f"f_{k:05d}.jpg")):
            k -= 1
        p = os.path.join(FR, f"f_{k:05d}.jpg")
        if not os.path.exists(p):
            return Image.new("RGB", (W, H), (40, 40, 40))
    return Image.open(p).convert("RGB")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--out", default=os.path.join(OUT, "ong_ngoai_gac_keo_len3d_v5_1.mp4"))
    a = ap.parse_args()
    tl = json.load(open(os.path.join(OUT, "timeline.json")))
    nfr = int(round(tl["total"] * FPS))
    rows = caption_rows(tl)
    print("cao độ phụ đề theo shot:", rows, flush=True)
    audio = os.path.join(OUT, "tmp", "audio.wav")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", audio,
                          "-vf", "hqdn3d=0:0:2.5:2.5",          # v5: khử nhấp nháy/hạt theo thời gian (không làm mờ chi tiết)
                          "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p",
                          # v5: to hơn mẫu (-15,7 LUFS) -> ~-12 LUFS; limiter lấy mẫu x4 giữ true peak < -1 dBFS sau AAC
                          "-af", "aresample=176400,volume=8.6dB,alimiter=limit=0.81:attack=2:release=60:level=false,aresample=44100",
                          "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
                          "-shortest", "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    vig = vignette()
    for f in range(nfr):
        T = f / FPS
        im = frame_img(src_frame(f, tl), a.draft)
        if im.size != (W, H):
            im = im.resize((W, H), Image.LANCZOS)
            im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=45, threshold=2))
        else:   # v5: render thẳng Full HD -> chỉ làm nét rất nhẹ, ngưỡng cao để không nổi hạt
            im = im.filter(ImageFilter.UnsharpMask(radius=1.0, percent=28, threshold=4))
        arr = grade(np.asarray(im).astype(np.float32)) * vig
        rgb = np.clip(arr, 0, 255).astype(np.uint8)
        bgra = np.empty((H, W, 4), np.uint8)
        bgra[..., 0] = rgb[..., 2]
        bgra[..., 1] = rgb[..., 1]
        bgra[..., 2] = rgb[..., 0]
        bgra[..., 3] = 255
        surf = cairo.ImageSurface.create_for_data(bgra, cairo.FORMAT_ARGB32, W, H)
        ctx = cairo.Context(surf)
        for s in tl["shots"]:
            if s["t0"] <= T < s["t1"]:
                draw_caption(ctx, s["caps"], T, rows[s["i"]])
                break
        surf.flush()
        p.stdin.write(bgra.tobytes())
        if f % 200 == 0:
            print("ghép", f, "/", nfr, flush=True)
    p.stdin.close()
    p.wait()
    print("xong:", a.out)


if __name__ == "__main__":
    sys.exit(main())

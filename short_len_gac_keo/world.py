# -*- coding: utf-8 -*-
"""Bối cảnh (vẽ một lần rồi làm mờ kiểu xoá phông) và đạo cụ len đan."""
import math
import os
import random

import cairo
import numpy as np
from PIL import Image, ImageFilter

from knit import (W, H, hexc, mix, knit, ellipse, rr, soft_shadow, STRAW, clamp01, bead_eye, blush)

FEET = 1560          # đường chân nhân vật trong toạ độ thế giới


def _surface_to_pil(surf):
    w, h = surf.get_width(), surf.get_height()
    a = np.ndarray(shape=(h, surf.get_stride() // 4, 4), dtype=np.uint8, buffer=surf.get_data())[:, :w]
    rgb = a[..., [2, 1, 0]].copy()
    return Image.fromarray(rgb, "RGB")


def pil_to_surface(img):
    img = img.convert("RGB")
    w, h = img.size
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    a = np.ndarray(shape=(h, surf.get_stride() // 4, 4), dtype=np.uint8, buffer=surf.get_data())
    arr = np.asarray(img)
    a[:, :w, 0] = arr[..., 2]; a[:, :w, 1] = arr[..., 1]; a[:, :w, 2] = arr[..., 0]; a[:, :w, 3] = 255
    surf.mark_dirty()
    return surf


def _sky(ctx, top, bot, horizon=1250):
    g = cairo.LinearGradient(0, 0, 0, horizon)
    g.add_color_stop_rgba(0, *top); g.add_color_stop_rgba(1, *bot)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()


def _cloud(ctx, x, y, s):
    for dx, dy, r in ((-90, 10, 60), (-30, -30, 80), (50, -10, 70), (110, 15, 50), (0, 25, 70)):
        ctx.new_sub_path(); ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
    knit(ctx, hexc('#fbfaf6'), stitch=1.2, shade=0.8, gloss=0.2)


def _tram_tree(ctx, x, base, top, w, rng, flowers=True, pale=0.0):
    trunk = mix(hexc('#e8e2d6')[:3], (0.85, 0.88, 0.9), pale) + (1,)
    ctx.move_to(x - w / 2, base)
    ctx.curve_to(x - w / 2 + 4, base - 300, x - w * 0.3, top + 200, x - 5, top)
    ctx.line_to(x + 5, top)
    ctx.curve_to(x + w * 0.3, top + 200, x + w / 2 - 4, base - 300, x + w / 2, base)
    ctx.close_path()
    knit(ctx, trunk, stitch=0.8, angle=math.pi / 2, shade=0.65)
    leaf = mix(hexc('#78b06a')[:3], (0.75, 0.85, 0.8), pale) + (1,)
    for k in range(6):
        lx = x + rng.uniform(-110, 110)
        ly = top + rng.uniform(-70, 60)
        r = rng.uniform(55, 85)
        ctx.new_sub_path(); ctx.arc(lx, ly, r, 0, 2 * math.pi)
    knit(ctx, leaf, stitch=1.0, shade=0.55)
    if flowers:
        for k in range(10):
            fx, fy = x + rng.uniform(-130, 130), top + rng.uniform(-80, 70)
            ellipse(ctx, fx, fy, 9, 15, rng.uniform(-0.4, 0.4))
            knit(ctx, hexc('#fbf6e6'), stitch=0.4, shade=0.75, gloss=0.3)


def bg_forest(dusk=0.0, seed=8):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    top, bot = hexc('#9fd3ee'), hexc('#f6e7c4')
    if dusk:
        top = mix(top[:3], (0.98, 0.6, 0.42), dusk) + (1,)
        bot = mix(bot[:3], (1.0, 0.83, 0.6), dusk) + (1,)
    _sky(ctx, top, bot)
    sun = cairo.RadialGradient(820, 520, 10, 820, 520, 420)
    sun.add_color_stop_rgba(0, 1, 0.97, 0.85, 0.85); sun.add_color_stop_rgba(1, 1, 0.97, 0.85, 0)
    ctx.set_source(sun); ctx.paint()
    _cloud(ctx, 260, 280, 1.0); _cloud(ctx, 860, 180, 0.8)
    rng = random.Random(seed)
    for i in range(12):            # rừng xa
        x = rng.uniform(-40, W + 40)
        _tram_tree(ctx, x, 1300, rng.uniform(500, 760), 26, rng, flowers=False, pale=0.55)
    # cỏ + đất
    ctx.rectangle(0, 1240, W, H)
    knit(ctx, hexc('#86b562'), stitch=1.4, shade=0.75, light=(0, -0.6))
    ctx.move_to(0, 1700); ctx.curve_to(300, 1620, 700, 1760, W, 1660); ctx.line_to(W, H); ctx.line_to(0, H)
    ctx.close_path()
    knit(ctx, hexc('#6f9e52'), stitch=1.4, shade=0.7)
    for i in range(6):             # cây gần, chừa khoảng trống giữa rừng
        x = rng.choice([rng.uniform(-60, 260), rng.uniform(830, W + 60)])
        _tram_tree(ctx, x, 1420, rng.uniform(180, 420), 44, rng)
    for i in range(40):            # bụi cỏ
        gx, gy = rng.uniform(0, W), rng.uniform(1280, 1900)
        for k in range(3):
            ctx.move_to(gx + k * 8, gy); ctx.line_to(gx + k * 8 + rng.uniform(-14, 14), gy - rng.uniform(25, 50))
        ctx.set_source_rgba(*hexc('#4f7d3a')); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    if dusk:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.6, 0.25, 0.1, 0.12 * dusk); ctx.fill()
    return _surface_to_pil(surf)


def _palm(ctx, x, base, top, rng, lean=0.0):
    segs = 12
    for k in range(segs):
        u0, u1 = k / segs, (k + 1) / segs
        y0, y1 = base + (top - base) * u0, base + (top - base) * u1
        xx0, xx1 = x + lean * (u0 ** 2) * 200, x + lean * (u1 ** 2) * 200
        rr(ctx, min(xx0, xx1) - 22, y1, 44 + abs(xx1 - xx0), y0 - y1 + 6, 16)
        knit(ctx, hexc('#9a7148'), stitch=0.7, shade=0.6)
    tx = x + lean * 200
    for k in range(8):
        a = -math.pi / 2 + (k - 3.5) * 0.42
        ctx.save(); ctx.translate(tx, top); ctx.rotate(a)
        ctx.move_to(0, 0); ctx.curve_to(80, -40, 180, -20, 240, 60); ctx.curve_to(170, 10, 80, 10, 0, 0)
        ctx.restore()
    knit(ctx, hexc('#5e9e4c'), stitch=0.8, shade=0.55)


def bg_yard(dusk=0.0):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    top, bot = hexc('#a9d8f2'), hexc('#f7e3bd')
    if dusk:
        top = mix(top[:3], (0.95, 0.58, 0.45), dusk) + (1,)
        bot = mix(bot[:3], (1.0, 0.8, 0.58), dusk) + (1,)
    _sky(ctx, top, bot)
    _cloud(ctx, 200, 230, 0.9); _cloud(ctx, 900, 330, 0.7)
    rng = random.Random(4)
    _palm(ctx, 120, 1250, 520, rng, 0.25)
    _palm(ctx, 980, 1250, 600, rng, -0.2)
    # nhà lá
    ctx.rectangle(180, 820, 720, 430)
    knit(ctx, hexc('#c9a26a'), stitch=0.9, tex=STRAW, shade=0.65)       # vách tre
    rr(ctx, 470, 940, 150, 310, 10); knit(ctx, hexc('#5a3e2a'), stitch=0.7, shade=0.5)   # cửa
    for wx in (260, 720):
        rr(ctx, wx, 930, 110, 100, 8); knit(ctx, hexc('#4f7f6a'), stitch=0.7)
    ctx.move_to(120, 860); ctx.line_to(330, 600); ctx.line_to(760, 600); ctx.line_to(960, 860); ctx.close_path()
    knit(ctx, hexc('#b88a4e'), stitch=1.0, tex=STRAW, angle=0.5, shade=0.55)   # mái lá
    # đống rơm
    ctx.move_to(880, 1250); ctx.curve_to(890, 1000, 1060, 1000, 1080, 1250); ctx.close_path()
    knit(ctx, hexc('#e3bf6a'), stitch=0.9, tex=STRAW, shade=0.6)
    # sân đất
    ctx.rectangle(0, 1240, W, H)
    knit(ctx, hexc('#d79a63'), stitch=1.5, shade=0.72, light=(0, -0.7))
    for i in range(18):
        gx, gy = rng.uniform(0, W), rng.uniform(1300, 1900)
        for k in range(3):
            ctx.move_to(gx + k * 8, gy); ctx.line_to(gx + k * 8 + rng.uniform(-12, 12), gy - rng.uniform(20, 45))
        ctx.set_source_rgba(*hexc('#6f9e52')); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    if dusk:
        ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.6, 0.25, 0.1, 0.14 * dusk); ctx.fill()
    return _surface_to_pil(surf)


def bg_room():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    for k in range(9):   # vách ván gỗ
        rr(ctx, k * 125 - 10, -20, 122, 1320, 6)
        knit(ctx, mix(hexc('#7a5236')[:3], (0, 0, 0), 0.1 * (k % 2)) + (1,), stitch=0.9, angle=math.pi / 2, shade=0.55)
    rr(ctx, 600, 330, 340, 400, 20); knit(ctx, hexc('#6b4a30'), stitch=0.7)
    rr(ctx, 625, 355, 290, 350, 14)
    g = cairo.LinearGradient(0, 355, 0, 705)
    g.add_color_stop_rgba(0, *hexc('#1b2a55')); g.add_color_stop_rgba(1, *hexc('#3a4f86'))
    ctx.set_source(g); ctx.fill()
    ctx.arc(720, 450, 42, 0, 2 * math.pi); knit(ctx, hexc('#fff1c4'), stitch=0.5, shade=0.85, gloss=0.4)
    ctx.rectangle(0, 1290, W, H)
    knit(ctx, hexc('#9a6b45'), stitch=1.3, shade=0.6)
    ctx.rectangle(0, 0, W, H); ctx.set_source_rgba(0.05, 0.07, 0.2, 0.35); ctx.fill()
    return _surface_to_pil(surf)


BG_FUNCS = {
    "forest": lambda: bg_forest(0.0), "forest_dusk": lambda: bg_forest(0.85),
    "yard": lambda: bg_yard(0.0), "yard_dusk": lambda: bg_yard(0.8), "room": bg_room,
}


def load_bg(name, cache_dir, blur=7):
    os.makedirs(cache_dir, exist_ok=True)
    p = os.path.join(cache_dir, f"bg_{name}_b{blur}.png")
    if not os.path.exists(p):
        img = BG_FUNCS[name]()
        if blur:
            img = img.filter(ImageFilter.GaussianBlur(blur))
        img.save(p)
    return pil_to_surface(Image.open(p))


# ---------------------------------------------------------------- đạo cụ
KEO_A = (330, 930)
KEO_B = (790, 840)
WOOD = hexc('#b98a5c')


def keo(ctx, p=1.0, a=KEO_A, b=KEO_B, base=FEET - 40, s=1.0):
    """Cây kèo gác nghiêng trên hai cọc chạc chữ Y."""
    if p <= 0:
        return
    for (px, py) in (a, b):
        rr(ctx, px - 18 * s, py, 36 * s, base - py, 14 * s)
        knit(ctx, hexc('#8a6240'), stitch=0.7, angle=math.pi / 2, shade=0.55)
        for sd in (-1, 1):
            ctx.save(); ctx.translate(px, py + 10 * s); ctx.rotate(sd * 0.5)
            rr(ctx, -12 * s, -70 * s, 24 * s, 80 * s, 10 * s); ctx.restore()
        knit(ctx, hexc('#8a6240'), stitch=0.6, angle=math.pi / 2, shade=0.55)
    ax, ay = a; bx, by = b
    lift = (1 - p) * 260
    ang = math.atan2((by - lift * 0.4) - (ay + lift), bx - ax)
    L = math.hypot(bx - ax, by - ay) + 110 * s
    ctx.save()
    ctx.translate(ax - 50 * s * math.cos(ang), ay - 20 * s + lift)
    ctx.rotate(ang)
    rr(ctx, 0, -22 * s, L, 44 * s, 22 * s)
    ctx.restore()
    knit(ctx, hexc('#ddd0b6'), stitch=0.7, shade=0.6)


def comb(ctx, grow=1.0, cut=0.0, a=KEO_A, b=KEO_B, t=0.0):
    """Tổ ong treo dưới kèo. cut: 0..1 phần ngọn mật đã cắt."""
    if grow <= 0.02:
        return
    ax, ay = a; bx, by = b
    mx, my = (ax + bx) / 2 + 40, (ay + by) / 2 + 6
    ang = math.atan2(by - ay, bx - ax)
    L, D = 360 * grow, 330 * grow
    ctx.save(); ctx.translate(mx, my); ctx.rotate(ang)

    def shape():
        ctx.new_path(); ctx.move_to(-L / 2, 0)
        ctx.curve_to(-L / 2, D * 1.15, L / 2, D * 1.15, L / 2, 0); ctx.close_path()
    shape()
    knit(ctx, hexc('#c99a52'), stitch=0.6, shade=0.55)       # ổ (nâu)
    ctx.save(); shape(); ctx.clip()
    if cut < 1:
        ctx.rectangle(-L / 2 + L * cut, -10, L, D * 0.45)
        knit(ctx, hexc('#f4ae24'), stitch=0.55, shade=0.6, gloss=0.45)   # ngọn mật
    else:
        ctx.rectangle(-L / 2, -10, L, D * 0.45)
        knit(ctx, hexc('#ead9b5'), stitch=0.55, shade=0.7)
    ctx.set_source_rgba(0.35, 0.2, 0.05, 0.25); ctx.set_line_width(2.5)
    r = 14
    for row in range(int(D * 1.2 / (r * 1.5)) + 1):
        for col in range(int(L / (r * 1.73)) + 2):
            cx = -L / 2 + col * r * 1.73 + (row % 2) * r * 0.86
            cy = row * r * 1.5
            for k in range(6):
                aa = math.pi / 6 + k * math.pi / 3
                (ctx.move_to if k == 0 else ctx.line_to)(cx + r * math.cos(aa), cy + r * math.sin(aa))
            ctx.close_path()
    ctx.stroke()
    ctx.restore()
    if grow > 0.7 and cut < 0.5:
        ph = (t * 0.7) % 1
        ellipse(ctx, L * 0.22, D * 0.62 + ph * 90, 11, 14)
        knit(ctx, hexc('#f4ae24'), stitch=0.3, gloss=0.6)
    ctx.restore()


def comb_point(u, v, grow=1.0, a=KEO_A, b=KEO_B):
    ax, ay = a; bx, by = b
    mx, my = (ax + bx) / 2 + 40, (ay + by) / 2 + 6
    ang = math.atan2(by - ay, bx - ax)
    L, D = 360 * grow, 330 * grow
    x, y = u * L, v * D
    return mx + x * math.cos(ang) - y * math.sin(ang), my + x * math.sin(ang) + y * math.cos(ang)


def jar(ctx, x, y, s=1.0, fill=0.9):
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 4, 90)
    rr(ctx, -72, -190, 144, 190, 36)
    ctx.save(); ctx.clip()
    ctx.set_source_rgba(0.95, 0.97, 1, 0.35); ctx.paint()
    ctx.rectangle(-80, -190 * fill, 160, 200)
    g = cairo.LinearGradient(-72, 0, 72, 0)
    g.add_color_stop_rgba(0, *hexc('#d98410')); g.add_color_stop_rgba(0.45, *hexc('#f8b733'))
    g.add_color_stop_rgba(1, *hexc('#c06f08'))
    ctx.set_source(g); ctx.fill()
    ctx.restore()
    rr(ctx, -72, -190, 144, 190, 36)
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(4); ctx.stroke()
    rr(ctx, -50, -165, 18, 120, 9); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    rr(ctx, -56, -225, 112, 42, 14)
    knit(ctx, hexc('#c8473c'), stitch=0.5, gloss=0.3)
    ctx.restore()


def coin(ctx, x, y, s=1.0, t=0.0):
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y)
    sx = abs(math.cos(t * 5)) * 0.8 + 0.2
    ctx.scale(s * sx, s)
    ctx.arc(0, 0, 40, 0, 2 * math.pi)
    knit(ctx, hexc('#f2c53d'), stitch=0.4, gloss=0.55, shade=0.6)
    ctx.restore()


def puff(ctx, x, y, r, a=1.0, color='#f4f2ee'):
    if a <= 0.01 or r <= 1:
        return
    ctx.push_group()
    for dx, dy, k in ((-0.4, 0.1, 0.7), (0.3, -0.1, 0.8), (0, -0.35, 0.75), (0, 0.2, 0.9)):
        ctx.new_sub_path(); ctx.arc(x + dx * r, y + dy * r, r * k, 0, 2 * math.pi)
    knit(ctx, hexc(color), stitch=0.9, shade=0.78, gloss=0.2)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def smoke(ctx, x, y, t, amount=1.0, seed=2):
    rng = random.Random(seed)
    for i in range(int(14 * amount)):
        ph = (t * 0.5 + i / 14) % 1
        px = x + ph * rng.uniform(120, 320) + math.sin(t * 2 + i) * 20
        py = y - ph * rng.uniform(250, 480)
        puff(ctx, px, py, 34 + ph * 70, 0.85 * (1 - ph) * amount)


def torch(ctx, t):
    ctx.save(); ctx.rotate(-0.3)
    rr(ctx, -20, -20, 40, 170, 14)
    knit(ctx, hexc('#a98457'), stitch=0.5, tex=STRAW, angle=math.pi / 2)
    fl = 1 + 0.15 * math.sin(t * 23)
    ctx.move_to(-24, -16); ctx.curve_to(-36, -70 * fl, -4, -90 * fl, 6, -120 * fl)
    ctx.curve_to(22, -80 * fl, 36, -50, 24, -16); ctx.close_path()
    knit(ctx, hexc('#ff9a2e'), stitch=0.4, shade=0.8, gloss=0.5)
    ctx.restore()


def knife(ctx, t):
    ctx.save(); ctx.rotate(-1.0)
    rr(ctx, -16, -60, 32, 80, 12); knit(ctx, hexc('#6b4a2f'), stitch=0.5)
    ctx.move_to(-12, -60); ctx.line_to(-8, -200); ctx.curve_to(4, -214, 18, -200, 14, -180); ctx.line_to(12, -60)
    ctx.close_path()
    g = cairo.LinearGradient(-12, 0, 14, 0)
    g.add_color_stop_rgba(0, 0.7, 0.74, 0.78, 1); g.add_color_stop_rgba(0.5, 0.97, 0.98, 1, 1)
    g.add_color_stop_rgba(1, 0.6, 0.64, 0.7, 1)
    ctx.set_source(g); ctx.fill()
    ctx.restore()


def net(ctx, t):
    ctx.save(); ctx.rotate(0.25)
    rr(ctx, -9, -260, 18, 270, 9); knit(ctx, hexc('#9a6b45'), stitch=0.5, angle=math.pi / 2)
    ellipse(ctx, 0, -320, 62, 70)
    ctx.set_source_rgba(1, 1, 1, 0.3); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc('#e8d9a8')); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()


def calendar(ctx, x, y, s, day):
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 160, 120, 0.3)
    rr(ctx, -130, -150, 260, 290, 26); knit(ctx, hexc('#faf6ee'), stitch=0.6, shade=0.8)
    rr(ctx, -130, -150, 260, 78, 26); knit(ctx, hexc('#d6453d'), stitch=0.6)
    ctx.select_font_face("Montserrat ExtraBold", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    for s_, size, yy, col in (("NGÀY", 40, -98, (1, 1, 1, 1)), (str(day), 130, 60, hexc('#3a2a24'))):
        ctx.set_font_size(size)
        e = ctx.text_extents(s_)
        ctx.move_to(-e.width / 2 - e.x_bearing, yy + size * 0.35)
        ctx.set_source_rgba(*col); ctx.show_text(s_)
    ctx.restore()


def wax(ctx, x, y, s=1.0):
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 4, 110)
    ctx.move_to(-95, 0); ctx.line_to(-75, -100); ctx.line_to(75, -100); ctx.line_to(95, 0); ctx.close_path()
    knit(ctx, hexc('#f0c95a'), stitch=0.6, gloss=0.4)
    ctx.restore()


def plate(ctx, x, y, s=1.0, t=0.0):
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_shadow(ctx, 0, 10, 170)
    ellipse(ctx, 0, 0, 160, 48); knit(ctx, hexc('#f7f5f0'), stitch=0.6, shade=0.8)
    rng = random.Random(5)
    for i in range(24):
        px, py = rng.uniform(-105, 105), rng.uniform(-32, 6)
        ellipse(ctx, px, py, 17, 10, rng.uniform(-0.5, 0.5))
        knit(ctx, hexc('#efc26a'), stitch=0.3, gloss=0.4)
    for i in range(7):
        px, py = rng.uniform(-95, 95), rng.uniform(-28, 4)
        ellipse(ctx, px, py, 14, 4, rng.uniform(-0.6, 0.6))
        ctx.set_source_rgba(*hexc('#3f8f3a')); ctx.fill()
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1
        puff(ctx, -50 + k * 50, -60 - ph * 150, 16 + ph * 22, 0.7 * (1 - ph))
    ctx.restore()


def fire(ctx, x, y, s, t):
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, (dx, h, c) in enumerate(((-60, 150, '#ff7a2e'), (50, 120, '#ff7a2e'), (0, 200, '#ff9f3a'))):
        fl = 1 + 0.12 * math.sin(t * 17 + k)
        ctx.move_to(dx - 50, 0); ctx.curve_to(dx - 70, -h * 0.5 * fl, dx - 10, -h * 0.7 * fl, dx, -h * fl)
        ctx.curve_to(dx + 15, -h * 0.6, dx + 70, -h * 0.4 * fl, dx + 50, 0); ctx.close_path()
        knit(ctx, hexc(c), stitch=0.6, shade=0.8, gloss=0.5)
    ctx.move_to(-35, 0); ctx.curve_to(-40, -70, 0, -90, 0, -110); ctx.curve_to(10, -80, 40, -60, 35, 0); ctx.close_path()
    knit(ctx, hexc('#ffd84a'), stitch=0.5, shade=0.9, gloss=0.5)
    ctx.restore()


def rain_cloud(ctx, x, y, s, t):
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(6):
        ph = (t * 1.8 + k * 0.17) % 1
        ellipse(ctx, -75 + k * 30, 40 + ph * 150, 7, 13)
        ctx.set_source_rgba(0.45, 0.7, 0.95, 1 - ph); ctx.fill()
    for dx, dy, r in ((-70, 0, 55), (0, -35, 75), (75, 0, 55), (0, 15, 60)):
        ctx.new_sub_path(); ctx.arc(dx, dy, r, 0, 2 * math.pi)
    knit(ctx, hexc('#9aa7b4'), stitch=0.9, shade=0.65)
    ctx.restore()


def x_mark(ctx, x, y, s):
    if s <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1):
        ctx.save(); ctx.rotate(sd * math.pi / 4)
        rr(ctx, -120, -26, 240, 52, 26); ctx.restore()
        knit(ctx, hexc('#e0473f'), stitch=0.6, gloss=0.35)
    ctx.restore()


def tram_branch(ctx, x, y, s, t):
    """Cành tràm cận cảnh với bông tràm trắng ngà."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-600, 80); ctx.curve_to(-300, 20, 100, 60, 500, -40)
    ctx.set_source_rgba(*hexc('#8a6a4a')); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    rng = random.Random(6)
    for i in range(7):
        bx = -480 + i * 150
        by = 60 - i * 12
        ctx.save(); ctx.translate(bx, by); ctx.rotate(rng.uniform(-0.3, 0.3) + math.sin(t * 1.5 + i) * 0.04)
        rr(ctx, -30, -150, 60, 150, 30)
        ctx.restore()
        knit(ctx, hexc('#fbf3dc'), stitch=0.35, shade=0.7, gloss=0.3)
        for k in range(3):
            ellipse(ctx, bx + rng.uniform(-60, 60), by + rng.uniform(10, 60), 40, 14, rng.uniform(-0.8, 0.8))
            knit(ctx, hexc('#6fa560'), stitch=0.5)
    ctx.restore()


def desk(ctx, x, y):
    rr(ctx, x - 310, y - 320, 620, 46, 16); knit(ctx, hexc('#b07c50'), stitch=0.8, shade=0.6)
    for lx in (x - 280, x + 240):
        rr(ctx, lx, y - 280, 40, 280, 12); knit(ctx, hexc('#8a5a36'), stitch=0.7, angle=math.pi / 2)
    rr(ctx, x - 40, y - 352, 210, 34, 6); knit(ctx, hexc('#f5f2ea'), stitch=0.5, shade=0.8)
    rr(ctx, x - 30, y - 378, 190, 28, 6); knit(ctx, hexc('#7fc3e8'), stitch=0.5)
    # đèn bàn
    ctx.move_to(x - 230, y - 320); ctx.line_to(x - 200, y - 500); ctx.line_to(x - 120, y - 530)
    ctx.set_source_rgba(*hexc('#3a3a3a')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.move_to(x - 165, y - 575); ctx.line_to(x - 40, y - 500); ctx.line_to(x - 120, y - 455); ctx.close_path()
    knit(ctx, hexc('#3fa27a'), stitch=0.5, gloss=0.3)


def lamp_glow(ctx, x, y, a=0.6):
    g = cairo.RadialGradient(x, y, 20, x, y, 750)
    g.add_color_stop_rgba(0, 1, 0.88, 0.55, a)
    g.add_color_stop_rgba(1, 1, 0.88, 0.55, 0)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()

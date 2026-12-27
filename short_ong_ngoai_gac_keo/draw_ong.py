# -*- coding: utf-8 -*-
"""Hình vẽ riêng cho chuyện "gác kèo ong" ở rừng tràm."""
import math
import random

import cairo

from draw import (W, H, GROUND, INK, hexc, fs, rr, ellipse, text, sky, shadow)

HONEY = hexc('#f5b324')
HONEY_D = hexc('#d98c0f')
WAX = hexc('#f3d9a0')


# ---------------------------------------------------------------- con ong
def bee(ctx, x, y, s=1.0, t=0.0, flip=False, angry=False):
    if abs(s) < 1e-3:
        return
    ctx.save()
    ctx.translate(x, y + math.sin(t * 11) * 6 * s)
    ctx.scale(-s if flip else s, s)
    # cánh
    flap = 0.6 + 0.4 * math.sin(t * 60)
    for dx in (-8, 10):
        ctx.save(); ctx.translate(dx, -26); ctx.scale(1, flap)
        ellipse(ctx, 0, -14, 16, 22)
        ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill_preserve()
        ctx.set_source_rgba(*INK); ctx.set_line_width(3); ctx.stroke()
    # kim
    ctx.move_to(-36, 0); ctx.line_to(-52, 4); ctx.line_to(-36, 8); ctx.close_path()
    fs(ctx, INK, 2)
    # thân sọc
    ellipse(ctx, 0, 4, 38, 26)
    ctx.save(); ctx.clip_preserve()
    ctx.set_source_rgba(*hexc('#ffcf33')); ctx.fill()
    ctx.set_source_rgba(*hexc('#2a2222'))
    for k in (-20, 2):
        ctx.rectangle(k, -30, 11, 70)
    ctx.fill(); ctx.restore()
    ellipse(ctx, 0, 4, 38, 26)
    ctx.set_source_rgba(*INK); ctx.set_line_width(4); ctx.stroke()
    # đầu
    ctx.arc(34, -2, 17, 0, 2 * math.pi)
    fs(ctx, hexc('#2a2222'), 3)
    ctx.arc(39, -6, 5, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    if angry:
        ctx.move_to(32, -18); ctx.line_to(46, -12)
        ctx.set_source_rgba(1, 0.3, 0.3, 1); ctx.set_line_width(4); ctx.stroke()
    # râu
    ctx.move_to(38, -16); ctx.curve_to(42, -30, 50, -34, 56, -30)
    ctx.set_source_rgba(*INK); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def swarm(ctx, cx, cy, n, rx, ry, t, s=0.35, seed=1, angry=False):
    rng = random.Random(seed)
    for i in range(n):
        ph = rng.uniform(0, 6.28)
        sp = rng.uniform(0.6, 1.4)
        a = ph + t * sp * 1.6
        x = cx + math.cos(a) * rx * rng.uniform(0.4, 1)
        y = cy + math.sin(a * 1.3) * ry * rng.uniform(0.4, 1)
        bee(ctx, x, y, s * rng.uniform(0.8, 1.1), t + i, flip=math.sin(a) > 0, angry=angry)


# ---------------------------------------------------------------- rừng tràm
def melaleuca_bg(ctx, t, dusk=0.0, night=0.0):
    top, bot = hexc('#bfe6d6'), hexc('#f3f0d2')
    if dusk:
        top = tuple(a * (1 - dusk) + b * dusk for a, b in zip(top, hexc('#f29a5c')))
        bot = tuple(a * (1 - dusk) + b * dusk for a, b in zip(bot, hexc('#ffd8a0')))
    sky(ctx, top, bot)
    rng = random.Random(8)
    # lớp cây xa (mờ)
    for layer, (alpha, scale, n) in enumerate(((0.45, 0.6, 14), (1.0, 1.0, 7))):
        for i in range(n):
            x = rng.uniform(-60, W + 60)
            if layer == 1 and 330 < x < 750:   # chừa khoảng trống ở giữa rừng
                x = x - 330 if x < 540 else x + 330
            w = 26 * scale
            top_y = rng.uniform(120, 380)
            ctx.move_to(x - w / 2, GROUND)
            ctx.curve_to(x - w / 2 + 6, GROUND - 400, x - w / 3, top_y + 200, x - 4, top_y)
            ctx.line_to(x + 4, top_y)
            ctx.curve_to(x + w / 3, top_y + 200, x + w / 2 - 6, GROUND - 400, x + w / 2, GROUND)
            ctx.close_path()
            if layer == 0:
                ctx.set_source_rgba(0.85, 0.85, 0.8, alpha); ctx.fill()
            else:
                fs(ctx, hexc('#e9e4d8'), 5)
                ctx.set_source_rgba(0.6, 0.55, 0.5, 0.6); ctx.set_line_width(3)
                for k in range(6):
                    yy = GROUND - 120 - k * 150
                    ctx.move_to(x - w / 2 + 4, yy); ctx.line_to(x + w / 2 - 6, yy - 18)
                ctx.stroke()
            # tán lá
            sway = math.sin(t * 1.3 + i) * 5
            for k in range(5):
                lx = x + rng.uniform(-90, 90) * scale + sway
                ly = top_y + rng.uniform(-60, 40)
                r = rng.uniform(45, 70) * scale
                ctx.arc(lx, ly, r, 0, 2 * math.pi)
                if layer == 0:
                    ctx.set_source_rgba(0.55, 0.72, 0.55, alpha); ctx.fill()
                else:
                    fs(ctx, hexc('#7fb77e'), 5)
                    # bông tràm trắng
                    for _ in range(3):
                        fx, fy = lx + rng.uniform(-r, r) * 0.7, ly + rng.uniform(-r, r) * 0.7
                        ctx.arc(fx, fy, 9, 0, 2 * math.pi)
                        ctx.set_source_rgba(1, 1, 0.95, 1); ctx.fill()
    # mặt đất ẩm + nước
    ctx.rectangle(-300, GROUND - 30, W + 600, H)
    ctx.set_source_rgba(*hexc('#6b7f4a')); ctx.fill()
    ctx.rectangle(-300, GROUND + 130, W + 600, H)
    ctx.set_source_rgba(*hexc('#4f7f7a')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(5)
    for k in range(6):
        yy = GROUND + 170 + k * 60
        ctx.move_to(-20, yy)
        for xx in range(0, W + 60, 60):
            ctx.line_to(xx, yy + math.sin(xx * 0.02 + t * 2 + k) * 6)
        ctx.stroke()
    # cỏ
    ctx.set_source_rgba(*hexc('#4e6b35')); ctx.set_line_width(5)
    for gx in range(0, W, 26):
        ctx.move_to(gx, GROUND - 20); ctx.line_to(gx + 8, GROUND - 52 - (gx * 7) % 20)
    ctx.stroke()
    if night:
        ctx.rectangle(-300, -300, W + 600, H + 600)
        ctx.set_source_rgba(0.05, 0.08, 0.2, 0.55 * night); ctx.fill()


# ---------------------------------------------------------------- kèo + tổ ong
KEO_A = (300, 760)    # đầu thấp
KEO_B = (820, 620)    # đầu cao


def keo(ctx, p=1.0, a=KEO_A, b=KEO_B):
    """Cây kèo gác nghiêng trên hai cọc. p: 0..1 quá trình gác."""
    if p <= 0:
        return
    for (px, py) in (a, b):
        ctx.rectangle(px - 14, py, 28, GROUND - py)
        fs(ctx, hexc('#8a6240'), 5)
        # chạc chữ Y
        ctx.move_to(px - 30, py - 30); ctx.line_to(px, py + 6); ctx.line_to(px + 30, py - 30)
        ctx.set_source_rgba(*INK); ctx.set_line_width(14); ctx.stroke_preserve()
        ctx.set_source_rgba(*hexc('#8a6240')); ctx.set_line_width(7); ctx.stroke()
    ax, ay = a; bx, by = b
    lift = (1 - p) * 220
    ctx.save()
    ctx.move_to(ax - 40, ay - 14 + lift); ctx.line_to(bx + 40 * p, by - 14 + lift * 0.4)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*INK); ctx.set_line_width(36); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc('#d8cbb3')); ctx.set_line_width(24); ctx.stroke()
    ctx.restore()


def comb(ctx, grow=1.0, cut=0.0, t=0.0, a=KEO_A, b=KEO_B, bees=True):
    """Tổ ong treo dưới kèo. grow: 0..1 độ lớn; cut: 0..1 phần ngọn (mật) đã cắt."""
    if grow <= 0.01:
        return
    ax, ay = a; bx, by = b
    mx, my = (ax + bx) / 2, (ay + by) / 2 - 14
    ang = math.atan2(by - ay, bx - ax)
    L = 330 * grow
    D = 320 * grow
    ctx.save()
    ctx.translate(mx, my); ctx.rotate(ang)
    # nửa ellip treo dưới kèo
    def shape():
        ctx.new_path()
        ctx.move_to(-L / 2, 0)
        ctx.curve_to(-L / 2, D * 1.1, L / 2, D * 1.1, L / 2, 0)
        ctx.close_path()
    shape()
    ctx.save(); ctx.clip()
    # ngọn = phần mật (sát kèo, bên đầu cao)  | ổ = phần ấu trùng
    ctx.rectangle(-L, -10, 2 * L, D * 1.2)
    ctx.set_source_rgba(*hexc('#c99a52')); ctx.fill()     # ổ (nâu)
    if cut < 1:
        ctx.rectangle(-L / 2 + L * cut, -10, L, D * 0.42)
        ctx.set_source_rgba(*HONEY); ctx.fill()          # ngọn mật
    else:
        ctx.rectangle(-L / 2, -10, L, D * 0.42)
        ctx.set_source_rgba(*hexc('#e8d6b0')); ctx.fill()  # chỗ đã cắt
    # vân lục giác
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2)
    r = 13
    for row in range(int(D * 1.2 / (r * 1.5)) + 1):
        for col in range(int(2 * L / (r * 1.73)) + 2):
            cx = -L + col * r * 1.73 + (row % 2) * r * 0.86
            cy = row * r * 1.5
            for k in range(6):
                aa = math.pi / 6 + k * math.pi / 3
                (ctx.move_to if k == 0 else ctx.line_to)(cx + r * math.cos(aa), cy + r * math.sin(aa))
            ctx.close_path()
    ctx.stroke()
    ctx.restore()
    shape()
    ctx.set_source_rgba(*INK); ctx.set_line_width(6); ctx.stroke()
    # giọt mật
    if grow > 0.7 and cut < 0.5:
        ph = (t * 0.8) % 1
        ctx.arc(L * 0.25, D * 0.55 + ph * 80, 9, 0, 2 * math.pi)
        fs(ctx, HONEY, 3)
    ctx.restore()
    if bees:
        rng = random.Random(3)
        for i in range(int(18 * grow)):
            u, v = rng.uniform(-0.4, 0.4), rng.uniform(0.1, 0.8)
            px = mx + math.cos(ang) * u * L - math.sin(ang) * v * D
            py = my + math.sin(ang) * u * L + math.cos(ang) * v * D
            bee(ctx, px + math.sin(t * 3 + i) * 6, py, 0.22, t + i * 0.3, flip=i % 2 == 0)


# ---------------------------------------------------------------- đạo cụ
def smoke(ctx, x, y, t, amount=1.0, seed=2):
    rng = random.Random(seed)
    for i in range(int(16 * amount)):
        ph = (t * 0.6 + i / 16) % 1
        px = x + ph * rng.uniform(80, 260) + math.sin(t * 2 + i) * 20
        py = y - ph * rng.uniform(200, 420)
        r = 30 + ph * 70
        ctx.arc(px, py, r, 0, 2 * math.pi)
        ctx.set_source_rgba(0.92, 0.92, 0.92, 0.55 * (1 - ph) * amount); ctx.fill()


def torch(ctx, x, y, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.4)
    rr(ctx, -16, -10, 32, 140, 10)
    fs(ctx, hexc('#a98457'), 5)
    for k in range(3):
        ctx.move_to(-22, 10 + k * 30); ctx.line_to(22, 0 + k * 30)
    ctx.set_source_rgba(*INK); ctx.set_line_width(4); ctx.stroke()
    fl = 1 + 0.15 * math.sin(t * 25)
    ctx.move_to(-20, -8); ctx.curve_to(-30, -60 * fl, 0, -70 * fl, 6, -100 * fl)
    ctx.curve_to(20, -60 * fl, 30, -40, 20, -8); ctx.close_path()
    fs(ctx, hexc('#ff9f2e'), 4)
    ctx.restore()


def knife(ctx, x, y, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    rr(ctx, -70, -12, 60, 24, 8); fs(ctx, hexc('#6b4a2f'), 5)
    ctx.move_to(-10, -14); ctx.line_to(110, -6); ctx.curve_to(120, 4, 110, 14, 90, 14); ctx.line_to(-10, 12)
    ctx.close_path(); fs(ctx, hexc('#d8dde2'), 5)
    ctx.restore()


def jar(ctx, x, y, s=1.0, fill=1.0, label=None):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rr(ctx, -70, -170, 140, 170, 30)
    ctx.save(); ctx.clip_preserve()
    ctx.set_source_rgba(0.9, 0.95, 1, 0.5); ctx.fill()
    ctx.rectangle(-80, -170 * fill, 160, 180)
    ctx.set_source_rgba(*HONEY); ctx.fill()
    ctx.restore()
    rr(ctx, -70, -170, 140, 170, 30)
    ctx.set_source_rgba(*INK); ctx.set_line_width(6); ctx.stroke()
    rr(ctx, -50, -200, 100, 34, 8); fs(ctx, hexc('#c0392b'), 5)
    ctx.move_to(-40, -140); ctx.line_to(-40, -40)
    ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(10); ctx.stroke()
    if label:
        text(ctx, label, 0, -80, 34, INK + (1,), None)
    ctx.restore()


def wax_block(ctx, x, y, s=1.0):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-90, 0); ctx.line_to(-70, -90); ctx.line_to(70, -90); ctx.line_to(90, 0); ctx.close_path()
    fs(ctx, hexc('#f2cf63'), 6)
    ellipse(ctx, 0, -90, 70, 16); fs(ctx, hexc('#f8e08a'), 5)
    ctx.restore()


def plate(ctx, x, y, s=1.0, t=0.0):
    """Dĩa nhộng ong rang lá chanh."""
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 150, 42); fs(ctx, (1, 1, 1, 1), 6)
    rng = random.Random(5)
    for i in range(22):
        px, py = rng.uniform(-100, 100), rng.uniform(-30, 8)
        ellipse(ctx, px, py, 16, 9); fs(ctx, hexc('#f2c46a'), 3)
    for i in range(6):
        px, py = rng.uniform(-90, 90), rng.uniform(-26, 6)
        ctx.move_to(px - 12, py); ctx.line_to(px + 12, py - 3)
        ctx.set_source_rgba(*hexc('#3f8f3a')); ctx.set_line_width(5); ctx.stroke()
    for k in range(3):   # khói thơm
        ph = (t * 0.7 + k / 3) % 1
        ctx.move_to(-40 + k * 40, -40 - ph * 120)
        ctx.curve_to(-60 + k * 40, -80 - ph * 120, -20 + k * 40, -100 - ph * 120, -40 + k * 40, -140 - ph * 120)
        ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph)); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def fire_icon(ctx, x, y, s, t):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fl = 1 + 0.1 * math.sin(t * 20)
    ctx.move_to(0, 60); ctx.curve_to(-80, 50, -70, -40 * fl, -10, -110 * fl)
    ctx.curve_to(0, -50, 40, -60, 30, -90 * fl); ctx.curve_to(90, -30, 70, 50, 0, 60)
    fs(ctx, hexc('#ff6b2e'), 6)
    ctx.move_to(0, 50); ctx.curve_to(-35, 40, -30, -10, 0, -40)
    ctx.curve_to(30, -10, 35, 40, 0, 50); ctx.set_source_rgba(*hexc('#ffd23f')); ctx.fill()
    ctx.restore()


def rain_cloud(ctx, x, y, s, t):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(5):
        ph = (t * 2 + k * 0.2) % 1
        ctx.move_to(-60 + k * 30, 30 + ph * 90); ctx.line_to(-68 + k * 30, 55 + ph * 90)
    ctx.set_source_rgba(*hexc('#4aa3df')); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for dx, dy, r in ((-50, 0, 45), (0, -25, 60), (55, 0, 45)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi)
    fs(ctx, hexc('#8c9aa8'), 6)
    ctx.restore()


def x_mark(ctx, x, y, s):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1):
        ctx.move_to(-80, -80 * sd); ctx.line_to(80, 80 * sd)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*INK); ctx.set_line_width(46); ctx.stroke_preserve()
    ctx.set_source_rgba(*hexc('#e63946')); ctx.set_line_width(30); ctx.stroke()
    ctx.restore()


def net(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -200)
    ctx.set_source_rgba(*hexc('#8a6240')); ctx.set_line_width(10); ctx.stroke()
    ellipse(ctx, 0, -250, 55, 60)
    ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill_preserve()
    ctx.set_source_rgba(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def calendar(ctx, x, y, s, day):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rr(ctx, -120, -140, 240, 260, 22); fs(ctx, (1, 1, 1, 1), 8)
    rr(ctx, -120, -140, 240, 70, 22); fs(ctx, hexc('#e63946'), 8)
    text(ctx, "NGÀY", 0, -105, 40, (1, 1, 1, 1), None)
    text(ctx, str(day), 0, 20, 120, INK + (1,), None)
    ctx.restore()


def room_night(ctx, t):
    sky(ctx, hexc('#2c3e66'), hexc('#3b4f7d'), H)
    rr(ctx, 650, 260, 300, 360, 20); fs(ctx, hexc('#0f1a33'), 8)
    ctx.arc(760, 360, 40, 0, 2 * math.pi); ctx.set_source_rgba(*hexc('#fff3c4')); ctx.fill()
    ctx.set_source_rgba(*INK); ctx.set_line_width(6)
    ctx.move_to(800, 265); ctx.line_to(800, 615); ctx.move_to(655, 440); ctx.line_to(945, 440); ctx.stroke()
    # ánh đèn bàn
    g = cairo.RadialGradient(330, 900, 20, 330, 900, 700)
    g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.55)
    g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()
    ctx.rectangle(-200, GROUND - 20, W + 400, H)
    ctx.set_source_rgba(*hexc('#5a4030')); ctx.fill()


def study_desk(ctx, x, y):
    rr(ctx, x - 300, y - 300, 600, 40, 10); fs(ctx, hexc('#a0704a'), 7)
    for lx in (x - 270, x + 240):
        ctx.rectangle(lx, y - 262, 30, 262); fs(ctx, hexc('#8a5a36'), 6)
    # đèn bàn
    ctx.move_to(x - 220, y - 300); ctx.line_to(x - 180, y - 470); ctx.line_to(x - 110, y - 500)
    ctx.set_source_rgba(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(x - 150, y - 540); ctx.line_to(x - 40, y - 470); ctx.line_to(x - 110, y - 430); ctx.close_path()
    fs(ctx, hexc('#3fa27a'), 6)
    # vở
    rr(ctx, x - 40, y - 330, 200, 30, 4); fs(ctx, (1, 1, 1, 1), 5)
    rr(ctx, x - 30, y - 352, 180, 22, 4); fs(ctx, hexc('#8fd3ff'), 5)

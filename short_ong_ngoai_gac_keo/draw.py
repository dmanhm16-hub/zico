# -*- coding: utf-8 -*-
"""Các hàm vẽ hoạt hình kiểu cartoon (viền đậm, màu tươi) bằng cairo."""
import math
import random
import cairo

W, H = 1080, 1920
GROUND = 1380          # đường chân nhân vật
INK = (0.16, 0.11, 0.10)


# ---------------------------------------------------------------- tiện ích
def hexc(h, a=1.0):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def ease_out(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = max(0.0, min(1.0, x))
    return 3 * x * x - 2 * x * x * x


def back_out(x):
    x = max(0.0, min(1.0, x))
    c1, c3 = 1.9, 2.9
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def clamp01(x):
    return max(0.0, min(1.0, x))


def fs(ctx, fill, lw=7, stroke=INK):
    """fill + stroke kiểu cartoon."""
    ctx.set_source_rgba(*fill)
    ctx.fill_preserve()
    ctx.set_source_rgba(*stroke) if len(stroke) == 4 else ctx.set_source_rgb(*stroke)
    ctx.set_line_width(lw)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


def rr(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def ellipse(ctx, cx, cy, rx, ry):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(rx, ry)
    ctx.new_sub_path()
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()


def text(ctx, s, x, y, size, color=(1, 1, 1, 1), outline=INK, olw=12,
         face="Inter", weight=cairo.FONT_WEIGHT_BOLD, anchor="center"):
    ctx.save()
    ctx.select_font_face(face, cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    if anchor == "center":
        tx = x - ext.width / 2 - ext.x_bearing
    elif anchor == "left":
        tx = x
    else:
        tx = x - ext.x_advance
    ty = y + size * 0.36
    ctx.move_to(tx, ty)
    ctx.text_path(s)
    if outline is not None:
        ctx.set_source_rgba(*(outline if len(outline) == 4 else outline + (1,)))
        ctx.set_line_width(olw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
    ctx.set_source_rgba(*color)
    ctx.fill()
    ctx.restore()
    return ext.x_advance


def text_width(ctx, s, size, face="Inter", weight=cairo.FONT_WEIGHT_BOLD):
    ctx.save()
    ctx.select_font_face(face, cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    ctx.restore()
    return w


def shadow(ctx, x, y, rx, a=0.25):
    ctx.set_source_rgba(0, 0, 0, a)
    ellipse(ctx, x, y, rx, rx * 0.22)
    ctx.fill()


# ---------------------------------------------------------------- nhân vật
RAT_GRAY = hexc('#8d939e')
RAT_BELLY = hexc('#c9ccd3')
PINK = hexc('#f4a3b4')


def rat(ctx, x, y, s, t=0.0, tail=True, flip=False, walk=0.0, eye_glow=False,
        look=0.0, squash=0.0, holding_coin=False, wink=False):
    """Chuột hoạt hình. (x, y) = điểm chạm đất. walk = tốc độ chạy (0 = đứng)."""
    if abs(s) < 1e-3:
        return
    ctx.save()
    bob = -abs(math.sin(t * 14)) * 10 * min(walk, 1) if walk else math.sin(t * 3) * 2
    shadow(ctx, x, y + 2, 70 * s)
    ctx.translate(x, y + bob * s)
    ctx.scale(-s if flip else s, s * (1 - squash))
    # đuôi
    if tail:
        wave = math.sin(t * 9) * 18
        ctx.move_to(-48, -32)
        ctx.curve_to(-110, -10 + wave, -140, -80 - wave, -190, -55 + wave * 0.6)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_source_rgba(*INK)
        ctx.set_line_width(17)
        ctx.stroke_preserve()
        ctx.set_source_rgba(*PINK)
        ctx.set_line_width(8)
        ctx.stroke()
    else:
        # cụt đuôi: miếng băng nhỏ
        rr(ctx, -66, -46, 22, 22, 6)
        fs(ctx, hexc('#fff3e0'), 5)
        ctx.move_to(-62, -40); ctx.line_to(-48, -28)
        ctx.set_line_width(3); ctx.set_source_rgba(*hexc('#d9534f')); ctx.stroke()
    # chân
    ph = t * 16 if walk else 0
    for i, fx in enumerate((-22, 30)):
        dx = math.sin(ph + i * math.pi) * 12 if walk else 0
        ellipse(ctx, fx + dx, -4, 17, 9)
        fs(ctx, PINK, 5)
    # thân
    ellipse(ctx, 0, -48, 64, 44)
    fs(ctx, RAT_GRAY, 7)
    ellipse(ctx, 10, -36, 40, 24)
    ctx.set_source_rgba(*RAT_BELLY); ctx.fill()
    # tai sau
    ctx.arc(30, -100, 20, 0, 2 * math.pi)
    fs(ctx, RAT_GRAY, 6)
    # đầu
    ctx.move_to(30, -95)
    ctx.curve_to(70, -110, 112, -80, 118, -60)
    ctx.curve_to(112, -42, 70, -30, 34, -38)
    ctx.close_path()
    fs(ctx, RAT_GRAY, 7)
    # tai trước
    ctx.arc(52, -104, 22, 0, 2 * math.pi)
    fs(ctx, RAT_GRAY, 6)
    ctx.arc(52, -104, 13, 0, 2 * math.pi)
    ctx.set_source_rgba(*PINK); ctx.fill()
    # mũi
    ctx.arc(118, -60, 9, 0, 2 * math.pi)
    fs(ctx, hexc('#e76f8a'), 5)
    # mắt
    ex, ey = 78 + look * 3, -72
    if eye_glow:
        ctx.arc(ex, ey, 13, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 0.9, 0.2, 1); ctx.fill()
        ctx.arc(ex, ey, 22, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 0.9, 0.2, 0.25); ctx.fill()
    elif wink:
        ctx.move_to(ex - 10, ey); ctx.curve_to(ex - 4, ey - 8, ex + 4, ey - 8, ex + 10, ey)
        ctx.set_line_width(5); ctx.set_source_rgba(*INK); ctx.stroke()
    else:
        ctx.arc(ex, ey, 11, 0, 2 * math.pi)
        fs(ctx, (1, 1, 1, 1), 4)
        ctx.arc(ex + 3, ey + 1, 6, 0, 2 * math.pi)
        ctx.set_source_rgba(*INK); ctx.fill()
        ctx.arc(ex + 5, ey - 2, 2, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    # ria
    ctx.set_line_width(3); ctx.set_source_rgba(*INK)
    for dy in (-6, 4):
        ctx.move_to(112, -58 + dy * 0.3); ctx.line_to(150, -66 + dy * 2.2)
    ctx.stroke()
    if holding_coin:
        coin(ctx, 120, -10, 0.55, t)
    ctx.restore()


def coin(ctx, x, y, s=1.0, t=0.0, spin=True):
    if abs(s) < 1e-3:
        return
    ctx.save()
    ctx.translate(x, y)
    sx = abs(math.cos(t * 5)) * 0.8 + 0.2 if spin else 1
    ctx.scale(s * sx, s)
    ctx.arc(0, 0, 42, 0, 2 * math.pi)
    fs(ctx, hexc('#f7c948'), 7)
    ctx.arc(0, 0, 30, 0, 2 * math.pi)
    ctx.set_source_rgba(*hexc('#e0a526')); ctx.set_line_width(5); ctx.stroke()
    if sx > 0.55:
        text(ctx, "1", 0, -2, 38, hexc('#a86a00'), None)
    ctx.restore()


def tail_piece(ctx, x, y, s=1.0, ang=0.0):
    if abs(s) < 1e-3:
        return
    ctx.save()
    ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.curve_to(-15, -25, 15, 25, 42, 0)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*INK); ctx.set_line_width(15); ctx.stroke_preserve()
    ctx.set_source_rgba(*PINK); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


SKIN = hexc('#f3c9a2')


def person(ctx, x, y, s, kind="worker", t=0.0, talk=False, arm_l=0.3, arm_r=0.3,
           mood="neutral", walk=0.0, flip=False, prop=None, sweat=False, bump=0.0):
    """Người hoạt hình. kind: 'official' (quan Pháp) | 'worker' (dân, đội nón lá) | 'citizen'.
    arm_l / arm_r: góc tay (rad, 0 = buông thẳng, pi/2 = giơ ngang, pi = giơ lên)."""
    if abs(s) < 1e-3:
        return
    ctx.save()
    bob = -abs(math.sin(t * 9)) * 8 if walk else math.sin(t * 2.4) * 3
    shadow(ctx, x, y + 2, 85 * s)
    ctx.translate(x, y + bob * s)
    ctx.scale(-s if flip else s, s)
    if kind == "official":
        body_c, pants_c, hat = hexc('#f4f1e8'), hexc('#e6e0cf'), "helmet"
        belly = 1.18
    elif kind == "worker":
        body_c, pants_c, hat = hexc('#5b7fa6'), hexc('#3b4a5e'), "non"
        belly = 1.0
    elif kind == "grandpa":
        body_c, pants_c, hat = hexc('#8a5a3c'), hexc('#2f2a28'), "grandpa"
        belly = 1.05
    elif kind == "grandma":
        body_c, pants_c, hat = hexc('#7d4f8f'), hexc('#2f2a28'), "grandma"
        belly = 1.08
    elif kind == "kid":
        body_c, pants_c, hat = hexc('#e5533d'), hexc('#2f5d8a'), "kid"
        belly = 0.95
    else:
        body_c, pants_c, hat = hexc('#b5654a'), hexc('#4a3b36'), "non"
        belly = 1.0
    # chân
    for i, lx in enumerate((-30, 30)):
        dx = math.sin(t * 9 + i * math.pi) * 14 if walk else 0
        rr(ctx, lx - 17 + dx, -120, 34, 115, 14)
        fs(ctx, pants_c, 7)
        ellipse(ctx, lx + dx + 8, -6, 28, 13)
        fs(ctx, hexc('#3a2a22'), 6)
    # tay sau (trái)
    def arm(ax, ang, side):
        ctx.save()
        ctx.translate(ax, -280)
        ctx.rotate(-side * ang)
        rr(ctx, -16, -10, 32, 135, 16)
        fs(ctx, body_c, 7)
        ctx.arc(0, 128, 19, 0, 2 * math.pi)
        fs(ctx, SKIN, 6)
        if prop and side == 1:
            prop(ctx, 0, 150)
        ctx.restore()
    arm(-70 * belly, arm_l, -1)
    # thân
    ctx.move_to(-62 * belly, -300)
    ctx.curve_to(-88 * belly, -220, -80 * belly, -130, -60, -110)
    ctx.line_to(60, -110)
    ctx.curve_to(80 * belly, -130, 88 * belly, -220, 62 * belly, -300)
    ctx.curve_to(30, -320, -30, -320, -62 * belly, -300)
    ctx.close_path()
    fs(ctx, body_c, 7)
    if kind == "official":
        for by in (-260, -215, -170):
            ctx.arc(0, by, 7, 0, 2 * math.pi)
            fs(ctx, hexc('#d4a72c'), 3)
        ctx.move_to(-20, -305); ctx.line_to(0, -270); ctx.line_to(20, -305)
        ctx.set_source_rgba(*INK); ctx.set_line_width(5); ctx.stroke()
    # đầu
    hy = -390
    ctx.arc(0, hy, 78, 0, 2 * math.pi)
    fs(ctx, SKIN, 7)
    # mắt
    for ex in (-28, 28):
        if mood == "shock":
            ctx.arc(ex, hy - 8, 15, 0, 2 * math.pi)
            fs(ctx, (1, 1, 1, 1), 4)
            ctx.arc(ex, hy - 8, 5, 0, 2 * math.pi)
            ctx.set_source_rgba(*INK); ctx.fill()
        elif mood == "happy":
            ctx.move_to(ex - 12, hy - 4); ctx.curve_to(ex - 5, hy - 16, ex + 5, hy - 16, ex + 12, hy - 4)
            ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
        else:
            ellipse(ctx, ex, hy - 6, 8, 11)
            ctx.set_source_rgba(*INK); ctx.fill()
    # má
    for ex in (-48, 48):
        ellipse(ctx, ex, hy + 18, 14, 8)
        ctx.set_source_rgba(0.95, 0.5, 0.5, 0.45); ctx.fill()
    # miệng
    mo = (0.5 + 0.5 * math.sin(t * 22)) if talk else 0
    if mood == "shock":
        ellipse(ctx, 0, hy + 38, 16, 22)
        fs(ctx, hexc('#7a2630'), 5)
    elif mo > 0.15:
        ellipse(ctx, 0, hy + 34, 18, 6 + 12 * mo)
        fs(ctx, hexc('#7a2630'), 5)
    else:
        ctx.move_to(-20, hy + 30); ctx.curve_to(-8, hy + 42, 8, hy + 42, 20, hy + 30)
        ctx.set_line_width(6); ctx.set_source_rgba(*INK); ctx.stroke()
    # ria mép quan Pháp
    if kind == "official":
        for sd in (-1, 1):
            ctx.move_to(0, hy + 18)
            ctx.curve_to(sd * 25, hy + 2, sd * 55, hy + 8, sd * 70, hy - 6)
            ctx.curve_to(sd * 62, hy + 22, sd * 30, hy + 30, 0, hy + 24)
            ctx.close_path()
            fs(ctx, hexc('#3b2a22'), 4)
    if bump:
        ctx.arc(46, hy + 6, 26 * bump, 0, 2 * math.pi)
        fs(ctx, hexc('#ff7a6b'), 5)
    if hat == "grandpa":
        # tóc bạc hai bên, chòm râu, khăn rằn quàng cổ
        for sd in (-1, 1):
            ellipse(ctx, sd * 70, hy - 20, 18, 34)
            fs(ctx, hexc('#eeeeee'), 5)
        ctx.move_to(-22, hy + 52); ctx.curve_to(-14, hy + 110, 14, hy + 110, 22, hy + 52)
        ctx.close_path(); fs(ctx, hexc('#f2f2f2'), 5)
        for sd in (-1, 1):
            ctx.move_to(0, hy - 30); ctx.curve_to(sd * 20, hy - 40, sd * 40, hy - 36, sd * 48, hy - 24)
            ctx.set_line_width(7); ctx.set_source_rgba(*hexc('#f2f2f2')); ctx.stroke()
        _khan_ran(ctx, 0, -305, 1.0)
    elif hat == "grandma":
        ctx.arc(0, hy - 62, 46, 0, 2 * math.pi)
        fs(ctx, hexc('#9a9a9a'), 6)
        ctx.arc(0, hy - 40, 80, math.pi * 1.05, math.pi * 1.95)
        ctx.set_line_width(26); ctx.set_source_rgba(*hexc('#9a9a9a')); ctx.stroke()
        _khan_ran(ctx, 0, -305, 0.9)
    elif hat == "kid":
        ctx.arc(0, hy - 18, 80, math.pi * 1.02, math.pi * 1.98)
        ctx.line_to(60, hy - 50); ctx.line_to(-60, hy - 50); ctx.close_path()
        fs(ctx, hexc('#2a2222'), 6)
        ctx.move_to(-10, hy - 92); ctx.curve_to(-20, hy - 140, 20, hy - 150, 26, hy - 120)
        ctx.set_line_width(10); ctx.set_source_rgba(*hexc('#2a2222')); ctx.stroke()
    elif hat == "helmet":
        ellipse(ctx, 0, hy - 52, 118, 22)
        fs(ctx, hexc('#efe7cf'), 7)
        ctx.arc(0, hy - 55, 80, math.pi, 2 * math.pi)
        ctx.close_path()
        fs(ctx, hexc('#efe7cf'), 7)
        ctx.rectangle(-80, hy - 75, 160, 14)
        ctx.set_source_rgba(*hexc('#9b2c2c')); ctx.fill()
    else:
        ctx.move_to(-135, hy - 40)
        ctx.line_to(0, hy - 150)
        ctx.line_to(135, hy - 40)
        ctx.curve_to(60, hy - 28, -60, hy - 28, -135, hy - 40)
        ctx.close_path()
        fs(ctx, hexc('#e9cf8e'), 7)
        ctx.set_line_width(3); ctx.set_source_rgba(*hexc('#b8955a'))
        for k in (-1, -0.45, 0.1, 0.65):
            ctx.move_to(0, hy - 148); ctx.line_to(135 * k, hy - 36)
        ctx.stroke()
    if sweat:
        ph = (t * 1.5) % 1
        ctx.save(); ctx.translate(95, hy - 40 + ph * 50)
        ctx.move_to(0, -18); ctx.curve_to(14, 0, 12, 14, 0, 14); ctx.curve_to(-12, 14, -14, 0, 0, -18)
        fs(ctx, hexc('#8fd3ff'), 4)
        ctx.restore()
    # tay trước (phải)
    arm(70 * belly, arm_r, 1)
    ctx.restore()


def _khan_ran(ctx, x, y, s):
    """Khăn rằn caro đen trắng quàng cổ."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D = ctx
    rr(D, -70, -22, 140, 40, 18)
    D.save(); D.clip_preserve()
    D.set_source_rgba(*hexc('#f5f5f5')); D.fill()
    D.set_source_rgba(*hexc('#222222'))
    for k in range(-80, 90, 20):
        D.rectangle(k, -30, 9, 60); D.rectangle(-80, -20 + (k % 40) * 0.5, 160, 7)
    D.fill(); D.restore()
    rr(D, -70, -22, 140, 40, 18)
    D.set_source_rgba(*INK); D.set_line_width(5); D.stroke()
    ctx.restore()


# ---------------------------------------------------------------- bối cảnh
def sky(ctx, top, bottom, h=GROUND):
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgba(0, *top)
    g.add_color_stop_rgba(1, *bottom)
    ctx.set_source(g)
    ctx.rectangle(-400, -400, W + 800, h + 400)
    ctx.fill()


def colonial_building(ctx, x, w, h, color, t=0.0):
    base = GROUND - 40
    top = base - h
    # mái
    ctx.move_to(x - 14, top + 10)
    ctx.line_to(x + w + 14, top + 10)
    ctx.line_to(x + w - 10, top - 40)
    ctx.line_to(x + 10, top - 40)
    ctx.close_path()
    fs(ctx, hexc('#b5483b'), 6)
    ctx.rectangle(x, top + 10, w, h - 10)
    fs(ctx, color, 6)
    # gờ tầng
    ctx.rectangle(x - 6, top + h * 0.48, w + 12, 16)
    fs(ctx, hexc('#f6e7c1'), 5)
    # cửa sổ chớp xanh
    cols = max(2, int(w // 120))
    for r in range(2):
        for c in range(cols):
            wx = x + (c + 0.5) * w / cols - 30
            wy = top + 50 + r * h * 0.47
            rr(ctx, wx, wy, 60, 105, 28)
            fs(ctx, hexc('#3f7d5a'), 5)
            ctx.set_source_rgba(*INK); ctx.set_line_width(3)
            ctx.move_to(wx + 30, wy + 4); ctx.line_to(wx + 30, wy + 104)
            for k in range(4):
                ctx.move_to(wx + 6, wy + 35 + k * 18); ctx.line_to(wx + 54, wy + 35 + k * 18)
            ctx.stroke()
            if r == 0:
                ctx.rectangle(wx - 10, wy + 105, 80, 12)
                fs(ctx, hexc('#2f3a3a'), 4)


def tree(ctx, x, y, s=1.0, t=0.0):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rr(ctx, -18, -220, 36, 230, 12)
    fs(ctx, hexc('#7a5236'), 6)
    sway = math.sin(t * 1.5) * 6
    for (cx, cy, r) in ((-70, -270, 85), (60, -290, 95), (0, -360, 100), (-20, -240, 80)):
        ctx.arc(cx + sway, cy, r, 0, 2 * math.pi)
        fs(ctx, hexc('#5fae5a'), 6)
    ctx.restore()


def street_bg(ctx, t, pan=0.0, dusk=0.0):
    top = hexc('#ffd59e'); bot = hexc('#fff1d6')
    if dusk:
        top = tuple(a * (1 - dusk) + b * dusk for a, b in zip(top, hexc('#5a1f2e')))
        bot = tuple(a * (1 - dusk) + b * dusk for a, b in zip(bot, hexc('#c0503a')))
    sky(ctx, top, bot)
    # mây
    for i, (cx, cy) in enumerate(((180, 260), (760, 180), (1000, 380))):
        x = (cx + t * 12 * (i + 1) - pan * 0.2) % (W + 400) - 200
        for dx, r in ((-50, 45), (0, 62), (55, 45)):
            ctx.arc(x + dx, cy, r, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.85 * (1 - dusk)); ctx.fill()
    ctx.save()
    ctx.translate(-pan, 0)
    colors = ['#f2c14e', '#efb36c', '#f2c14e', '#e8a95b', '#f0c868']
    x = -200
    i = 0
    while x < W + 400 + pan:
        w = 300 + (i * 70) % 120
        h = 560 + (i * 131) % 220
        colonial_building(ctx, x, w, h, hexc(colors[i % len(colors)]), t)
        x += w + 30
        i += 1
    ctx.restore()
    for tx in (90, 560, 1010):
        tree(ctx, tx - pan * 1.1 % 1, GROUND - 30, 0.9, t)
    # vỉa hè + đường
    ctx.rectangle(-400, GROUND - 40, W + 800, 60)
    fs(ctx, hexc('#d9cbb0'), 6)
    ctx.rectangle(-400, GROUND + 20, W + 800, H)
    ctx.set_source_rgba(*hexc('#8a7a6a')); ctx.fill()
    ctx.set_source_rgba(*hexc('#a39280'))
    for k in range(-2, 8):
        ctx.rectangle(k * 220 - (pan * 1.3) % 220, GROUND + 260, 120, 18)
    ctx.fill()
    if dusk:
        ctx.rectangle(-400, -400, W + 800, H + 800)
        ctx.set_source_rgba(0.35, 0.02, 0.05, 0.25 * dusk); ctx.fill()


def sewer_bg(ctx, t, glow=0.0):
    sky(ctx, hexc('#1e2a2a'), hexc('#2e3d3b'), H)
    # vòm gạch
    for k, sc in enumerate((1.0, 0.72, 0.5)):
        cx, cy = W / 2, 900 + k * 40
        rw, rh = 620 * sc, 760 * sc
        a = 0.5 - k * 0.12
        ctx.arc(cx, cy, rw, math.pi, 2 * math.pi)
        ctx.line_to(cx + rw, cy + rh)
        ctx.line_to(cx - rw, cy + rh)
        ctx.close_path()
        ctx.set_source_rgba(0.42 * a + 0.1, 0.3 * a + 0.1, 0.25 * a + 0.1, 1)
        ctx.fill()
    # gạch
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(4)
    for row in range(16):
        y = 120 + row * 90
        off = 60 if row % 2 else 0
        ctx.move_to(0, y); ctx.line_to(W, y)
        for c in range(-1, 10):
            ctx.move_to(c * 120 + off, y); ctx.line_to(c * 120 + off, y + 90)
    ctx.stroke()
    # tâm tối
    g = cairo.RadialGradient(W / 2, 800, 50, W / 2, 800, 420)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.95)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.arc(W / 2, 800, 420, 0, 2 * math.pi); ctx.fill()
    # gờ đi bộ + nước
    ctx.rectangle(-200, GROUND - 20, W + 400, 70)
    fs(ctx, hexc('#55615c'), 6)
    ctx.rectangle(-200, GROUND + 50, W + 400, H)
    ctx.set_source_rgba(*hexc('#2f5a4d')); ctx.fill()
    ctx.set_source_rgba(0.6, 0.9, 0.75, 0.35); ctx.set_line_width(6)
    for k in range(8):
        y = GROUND + 120 + k * 60
        ctx.move_to(-50, y)
        for xx in range(0, W + 100, 60):
            ctx.line_to(xx, y + math.sin(xx * 0.03 + t * 3 + k) * 8)
        ctx.stroke()
    if glow:
        ctx.rectangle(0, 0, W, H)
        ctx.set_source_rgba(0.9, 0.7, 0.2, 0.12 * glow); ctx.fill()


def office_bg(ctx, t):
    sky(ctx, hexc('#efdcb4'), hexc('#e6cfa0'), H)
    # ván gỗ chân tường
    ctx.rectangle(-200, 1050, W + 400, 330)
    fs(ctx, hexc('#9c6b45'), 6)
    for k in range(-1, 9):
        ctx.rectangle(k * 150 + 20, 1090, 110, 240)
        ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    # cửa sổ
    rr(ctx, 650, 260, 300, 440, 150)
    fs(ctx, hexc('#9fd6f0'), 8)
    ctx.set_source_rgba(*INK); ctx.set_line_width(6)
    ctx.move_to(800, 270); ctx.line_to(800, 700); ctx.move_to(655, 480); ctx.line_to(945, 480); ctx.stroke()
    # bản đồ Hà Nội
    rr(ctx, 110, 300, 400, 300, 10)
    fs(ctx, hexc('#f7ecd0'), 7)
    ellipse(ctx, 300, 460, 40, 70)
    fs(ctx, hexc('#7ec0d8'), 4)                  # Hồ Gươm
    ctx.move_to(130, 380); ctx.curve_to(250, 340, 350, 560, 490, 520)
    ctx.set_source_rgba(*hexc('#7ec0d8')); ctx.set_line_width(14); ctx.stroke()  # sông
    text(ctx, "HÀ NỘI", 310, 335, 36, INK + (1,), None)
    # sàn
    ctx.rectangle(-200, GROUND - 20, W + 400, H)
    ctx.set_source_rgba(*hexc('#7a5236')); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(4)
    for k in range(10):
        ctx.move_to(-200, GROUND + 40 + k * 70); ctx.line_to(W + 200, GROUND + 40 + k * 70)
    ctx.stroke()


def desk(ctx, x, y, w=560):
    rr(ctx, x - w / 2, y - 260, w, 50, 10)
    fs(ctx, hexc('#8a5a36'), 7)
    rr(ctx, x - w / 2 + 20, y - 215, w - 40, 215, 8)
    fs(ctx, hexc('#9c6b45'), 7)
    rr(ctx, x - 60, y - 180, 120, 60, 8)
    fs(ctx, hexc('#b07a50'), 5)


def night_bg(ctx, t):
    sky(ctx, hexc('#101a3a'), hexc('#2b3a6b'))
    random.seed(4)
    for _ in range(60):
        sx, sy = random.uniform(0, W), random.uniform(0, 900)
        a = 0.5 + 0.5 * math.sin(t * 3 + sx)
        ctx.arc(sx, sy, random.uniform(2, 4), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 0.9, a); ctx.fill()
    ctx.arc(820, 300, 90, 0, 2 * math.pi)
    ctx.set_source_rgba(*hexc('#fff3c4')); ctx.fill()
    ctx.arc(855, 280, 80, 0, 2 * math.pi)
    ctx.set_source_rgba(*hexc('#101a3a', 0.0)); ctx.fill()
    # đồi + tre
    ctx.move_to(-200, 1150)
    ctx.curve_to(200, 1000, 600, 1120, 1300, 1000)
    ctx.line_to(1300, H); ctx.line_to(-200, H); ctx.close_path()
    ctx.set_source_rgba(*hexc('#1d3a2e')); ctx.fill()
    for bx in (60, 140, 980, 1040):
        for k in range(3):
            ctx.move_to(bx + k * 14, 1180)
            ctx.curve_to(bx + k * 14, 900, bx + 30 + k * 10 + math.sin(t + k) * 10, 700, bx + 50 + k * 20, 620)
            ctx.set_source_rgba(*hexc('#2f5f3e')); ctx.set_line_width(10); ctx.stroke()
    ctx.rectangle(-200, GROUND - 20, W + 400, H)
    ctx.set_source_rgba(*hexc('#3a3226')); ctx.fill()


def burst_bg(ctx, t, c1='#ffcf4d', c2='#ffb02e'):
    ctx.rectangle(-400, -400, W + 800, H + 800)
    ctx.set_source_rgba(*hexc(c1)); ctx.fill()
    ctx.save(); ctx.translate(W / 2, H * 0.42); ctx.rotate(t * 0.25)
    for k in range(16):
        a0 = k * 2 * math.pi / 16
        ctx.move_to(0, 0)
        ctx.arc(0, 0, 2200, a0, a0 + math.pi / 16)
        ctx.close_path()
    ctx.set_source_rgba(*hexc(c2)); ctx.fill()
    ctx.restore()


def label(ctx, s, x, y, size=64, bg='#c0392b', fg=(1, 1, 1, 1), scale=1.0, rot=0.0):
    if abs(scale) < 1e-3:
        return
    ctx.save()
    ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale)
    w = text_width(ctx, s, size) + size * 1.0
    h = size * 1.6
    rr(ctx, -w / 2 + 8, -h / 2 + 10, w, h, 22)
    ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    rr(ctx, -w / 2, -h / 2, w, h, 22)
    fs(ctx, hexc(bg), 8)
    text(ctx, s, 0, 0, size, fg, None)
    ctx.restore()


def sign(ctx, x, y, lines, scale=1.0, rot=0.0, bg='#fff4d6', fg=INK + (1,), size=80):
    if abs(scale) < 1e-3:
        return
    ctx.save()
    ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale)
    w = max(text_width(ctx, l, size) for l in lines) + 120
    h = len(lines) * size * 1.3 + 80
    rr(ctx, -w / 2 + 12, -h / 2 + 14, w, h, 26)
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    rr(ctx, -w / 2, -h / 2, w, h, 26)
    fs(ctx, hexc(bg), 10)
    for i, l in enumerate(lines):
        text(ctx, l, 0, -h / 2 + 40 + size * 0.65 + i * size * 1.3, size, fg, None)
    ctx.restore()


def bulb(ctx, x, y, s, on=1.0, t=0.0):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if on:
        for k in range(10):
            a = k * 2 * math.pi / 10 + t
            ctx.move_to(math.cos(a) * 95, math.sin(a) * 95 - 20)
            ctx.line_to(math.cos(a) * 130, math.sin(a) * 130 - 20)
        ctx.set_source_rgba(1, 0.85, 0.2, on); ctx.set_line_width(10)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(0, -20, 70, 0, 2 * math.pi)
    fs(ctx, hexc('#fff27a') if on else hexc('#dddddd'), 8)
    rr(ctx, -32, 45, 64, 50, 10)
    fs(ctx, hexc('#9aa3ad'), 7)
    ctx.restore()


def pop_mark(ctx, s, x, y, scale, color='#ffffff', size=150, rot=0.0):
    if abs(scale) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale)
    text(ctx, s, 0, 0, size, hexc(color), INK + (1,), 18)
    ctx.restore()


def heart(ctx, x, y, s):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 30)
    ctx.curve_to(-60, -10, -40, -60, 0, -30)
    ctx.curve_to(40, -60, 60, -10, 0, 30)
    fs(ctx, hexc('#ff5d73'), 6)
    ctx.restore()


def basket(ctx, x, y, s=1.0, fill=0.0):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, -80); ctx.line_to(70, -80); ctx.line_to(55, 0); ctx.line_to(-55, 0); ctx.close_path()
    fs(ctx, hexc('#c89b5a'), 6)
    ctx.set_source_rgba(*hexc('#9b7340')); ctx.set_line_width(4)
    for k in range(1, 4):
        ctx.move_to(-70 + k * 4, -80 + k * 20); ctx.line_to(70 - k * 4, -80 + k * 20)
    ctx.stroke()
    ctx.restore()


def lantern(ctx, x, y, s=1.0, t=0.0):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    g = cairo.RadialGradient(0, 0, 10, 0, 0, 260)
    g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.45 + 0.05 * math.sin(t * 9))
    g.add_color_stop_rgba(1, 1, 0.85, 0.4, 0)
    ctx.set_source(g); ctx.arc(0, 0, 260, 0, 2 * math.pi); ctx.fill()
    rr(ctx, -26, -40, 52, 80, 12)
    fs(ctx, hexc('#ffd36b'), 6)
    ctx.restore()


def scissors(ctx, x, y, s=1.0, open_=0.3):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1):
        ctx.save(); ctx.rotate(sd * open_)
        ctx.move_to(0, 0); ctx.line_to(110, -10 * sd); ctx.line_to(110, 4 * sd); ctx.close_path()
        fs(ctx, hexc('#cfd8dc'), 5)
        ctx.arc(-40, 12 * sd, 22, 0, 2 * math.pi)
        fs(ctx, hexc('#e74c3c'), 6)
        ctx.restore()
    ctx.restore()


def skull_sign(ctx, x, y, s, t=0.0):
    if abs(s) < 1e-3:
        return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -190); ctx.line_to(200, 150); ctx.line_to(-200, 150); ctx.close_path()
    fs(ctx, hexc('#ffd23f'), 12)
    ctx.arc(0, 10, 62, 0, 2 * math.pi)
    fs(ctx, (1, 1, 1, 1), 6)
    rr(ctx, -35, 50, 70, 50, 10)
    fs(ctx, (1, 1, 1, 1), 6)
    for ex in (-24, 24):
        ctx.arc(ex, 8, 15, 0, 2 * math.pi)
        ctx.set_source_rgba(*INK); ctx.fill()
    ctx.restore()

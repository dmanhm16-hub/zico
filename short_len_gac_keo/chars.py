# -*- coding: utf-8 -*-
"""Nhân vật len đan (amigurumi), thiết kế gốc cho video này:
  - Mão: mèo mướp xám, đội nón lá, quàng khăn rằn xanh lá (người kể chuyện)
  - Ông ngoại: quấn khăn rằn trên đầu, áo bà ba chàm, ria mép bạc
  - Bà ngoại: áo bà ba đỏ mận, búi tóc bạc cài lược
  - Ong mật len
Gốc toạ độ mỗi nhân vật = điểm giữa hai bàn chân.
"""
import math
import random

import cairo

from knit import (hexc, mix, knit, ellipse, rr, bead_eye, blush, mouth, soft_shadow,
                  blink_at, talk_open, STRAW, clamp01)

CAT = hexc('#9ea3ab')
CAT_D = hexc('#6f747c')
CREAM = hexc('#f3ece0')
PINK = hexc('#f2a1ad')
SKIN = hexc('#f1c39b')
WHITE_YARN = hexc('#f6f3ec')
INDIGO = hexc('#3e5c86')
MAROON = hexc('#8c3c4a')
PANTS = hexc('#2e2a2c')
GREEN_SCARF = hexc('#2f7d4f')
STRAW_C = hexc('#e0c07a')


def _arm(ctx, x, y, ang, length, r, sleeve, hand, side, prop=None, t=0.0):
    """Tay tròn kiểu thú bông, xoay quanh vai. ang: 0 = buông, +: giơ ra ngoài/lên."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-side * ang)
    ellipse(ctx, 0, length * 0.5, r, length * 0.55)
    knit(ctx, sleeve, stitch=0.8)
    ctx.arc(0, length, r * 0.95, 0, 2 * math.pi)
    knit(ctx, hand, stitch=0.7)
    if prop:
        ctx.translate(0, length)
        ctx.rotate(side * ang)       # đồ vật luôn đứng thẳng
        prop(ctx, t)
    ctx.restore()


def non_la(ctx, x, y, w, tilt=0.0):
    """Nón lá: (x, y) = giữa vành nón."""
    ctx.save()
    ctx.translate(x, y); ctx.rotate(tilt)
    ctx.move_to(-w, 0)
    ctx.curve_to(-w * 0.55, -w * 0.25, -w * 0.12, -w * 0.62, 0, -w * 0.7)
    ctx.curve_to(w * 0.12, -w * 0.62, w * 0.55, -w * 0.25, w, 0)
    ctx.curve_to(w * 0.5, w * 0.12, -w * 0.5, w * 0.12, -w, 0)
    ctx.close_path()
    knit(ctx, STRAW_C, stitch=1.0, tex=STRAW, shade=0.7, gloss=0.3)
    # vòng nan
    ctx.set_source_rgba(0.55, 0.4, 0.2, 0.35); ctx.set_line_width(w * 0.012)
    for k in (0.3, 0.55, 0.8):
        ctx.move_to(-w * k, -w * 0.7 * (1 - k) + w * 0.02)
        ctx.curve_to(-w * k * 0.4, -w * 0.7 * (1 - k) + w * 0.1 * k, w * k * 0.4, -w * 0.7 * (1 - k) + w * 0.1 * k,
                     w * k, -w * 0.7 * (1 - k) + w * 0.02)
    ctx.stroke()
    ctx.restore()


def khan_ran(ctx, path_fn, base=hexc('#2f7d4f'), check=hexc('#f3ece0'), cell=22):
    """Tô một path bằng vải khăn rằn caro."""
    path_fn()
    ctx.save()
    ctx.clip_preserve()
    x0, y0, x1, y1 = ctx.path_extents()
    knit(ctx, base, stitch=0.7, preserve=True)
    ctx.clip()
    ctx.set_source_rgba(*check[:3], 0.75)
    i = 0
    yy = y0 - cell
    while yy < y1 + cell:
        ctx.rectangle(x0 - cell, yy, x1 - x0 + 2 * cell, cell * 0.35)
        yy += cell
    xx = x0 - cell
    while xx < x1 + cell:
        ctx.rectangle(xx, y0 - cell, cell * 0.35, y1 - y0 + 2 * cell)
        xx += cell
        i += 1
    ctx.fill()
    ctx.restore()
    ctx.new_path()


# ---------------------------------------------------------------- Mão (mèo)
def cat(ctx, x, y, s=1.0, t=0.0, talk=False, mood="happy", arm_l=0.15, arm_r=0.15,
        flip=False, hat=True, walk=0.0, prop=None, bump=0.0, look=(0, 0), tilt=0.0, sweat=False):
    if s <= 0.001:
        return
    soft_shadow(ctx, x, y + 4, 190 * s)
    ctx.save()
    breathe = 1 + 0.012 * math.sin(t * 2.6)
    hop = -abs(math.sin(t * 9)) * 22 * walk
    ctx.translate(x, y + hop * s)
    ctx.scale((-s if flip else s), s)
    # đuôi
    ctx.new_path()
    for k in range(14):
        u = k / 13
        tx = 95 + 120 * u + 25 * math.sin(t * 2 + u * 3)
        ty = -110 - 170 * u + 40 * math.sin(u * 3.1)
        ctx.new_sub_path(); ctx.arc(tx, ty, 30 - 10 * u, 0, 2 * math.pi)
    knit(ctx, CAT, stitch=0.75)
    # chân
    for i, lx in enumerate((-55, 55)):
        lift = max(0, math.sin(t * 9 + i * math.pi)) * 14 * walk
        ellipse(ctx, lx, -36 - lift, 48, 40)
        knit(ctx, CAT, stitch=0.8)
        ellipse(ctx, lx, -14 - lift, 40, 18)
        knit(ctx, CREAM, stitch=0.6, gloss=0.1)
    # tay sau
    _arm(ctx, -92, -250, arm_l, 120, 36, CAT, CREAM, -1, t=t)
    # thân
    ctx.save(); ctx.translate(0, -160); ctx.scale(1, breathe); ctx.translate(0, 160)
    ellipse(ctx, 0, -165, 122, 140)
    knit(ctx, CAT)
    ellipse(ctx, 0, -145, 78, 100)
    knit(ctx, CREAM, gloss=0.12)
    # khăn rằn xanh
    def scarf():
        ctx.new_path()
        ellipse(ctx, 0, -282, 120, 40)
        ctx.new_sub_path()
        ctx.move_to(40, -280); ctx.line_to(95, -270); ctx.line_to(110, -170); ctx.line_to(62, -175)
        ctx.close_path()
    khan_ran(ctx, scarf, GREEN_SCARF)
    ctx.restore()
    # đầu
    ctx.save()
    ctx.translate(0, -300); ctx.rotate(tilt + 0.03 * math.sin(t * 1.7)); ctx.translate(0, 300)
    for sd in (-1, 1):   # tai
        ctx.move_to(sd * 150, -470); ctx.line_to(sd * 120, -600); ctx.line_to(sd * 50, -525); ctx.close_path()
        knit(ctx, CAT, stitch=0.75)
        ctx.move_to(sd * 130, -490); ctx.line_to(sd * 115, -565); ctx.line_to(sd * 75, -525); ctx.close_path()
        knit(ctx, PINK, stitch=0.6, gloss=0.1)
    ellipse(ctx, 0, -405, 175, 150)
    knit(ctx, CAT)
    # sọc mướp
    ctx.set_source_rgba(*CAT_D[:3], 0.8); ctx.set_line_width(13); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-38, 0, 38):
        ctx.move_to(dx * 1.1, -540); ctx.line_to(dx * 0.8, -495)
    ctx.stroke()
    for sd in (-1, 1):
        ctx.move_to(sd * 170, -420); ctx.line_to(sd * 135, -415)
        ctx.move_to(sd * 172, -385); ctx.line_to(sd * 140, -385)
    ctx.stroke()
    # mõm
    ellipse(ctx, 0, -350, 88, 60)
    knit(ctx, CREAM, stitch=0.7, gloss=0.15)
    bl = blink_at(t, 0.3)
    if mood == "happy" and not talk:
        for sd in (-1, 1):
            ctx.move_to(sd * 85, -410); ctx.curve_to(sd * 75, -432, sd * 45, -432, sd * 35, -410)
            ctx.set_source_rgba(0.08, 0.06, 0.06, 1); ctx.set_line_width(9); ctx.stroke()
    else:
        er = 24 if mood != "shock" else 28
        bead_eye(ctx, -62, -415, er, 0 if mood == "shock" else bl, look)
        bead_eye(ctx, 62, -415, er, 0 if mood == "shock" else bl, look)
        if mood == "shock":
            for sd in (-1, 1):
                ctx.move_to(sd * 90, -470); ctx.line_to(sd * 40, -462)
            ctx.set_source_rgba(*CAT_D); ctx.set_line_width(9); ctx.stroke()
    blush(ctx, -112, -355, 34); blush(ctx, 112, -355, 34)
    if bump:
        ctx.arc(120, -385, 38 * bump, 0, 2 * math.pi)
        knit(ctx, hexc('#f07a6e'), stitch=0.5, gloss=0.3)
    # mũi + miệng
    ctx.move_to(-14, -378); ctx.line_to(14, -378); ctx.line_to(0, -362); ctx.close_path()
    ctx.set_source_rgba(*hexc('#e2778a')); ctx.fill()
    op = talk_open(t, talk) if mood != "shock" else 0.6
    mouth(ctx, 0, -342, 52, op)
    # ria (chỉ khâu)
    ctx.set_source_rgba(0.3, 0.25, 0.25, 0.6); ctx.set_line_width(3)
    for sd in (-1, 1):
        for dy in (-6, 8):
            ctx.move_to(sd * 60, -350 + dy); ctx.line_to(sd * 115, -356 + dy * 1.8)
    ctx.stroke()
    if hat:
        non_la(ctx, 0, -535, 235, -0.05)
        for sd in (-1, 1):   # tai lú ra hai bên nón
            ctx.move_to(sd * 165, -500); ctx.line_to(sd * 175, -585); ctx.line_to(sd * 105, -530); ctx.close_path()
            knit(ctx, CAT, stitch=0.75)
    ctx.restore()
    if sweat:
        ph = (t * 1.4) % 1
        ctx.save(); ctx.translate(150, -480 + ph * 60)
        ctx.move_to(0, -22); ctx.curve_to(18, 0, 14, 18, 0, 18); ctx.curve_to(-14, 18, -18, 0, 0, -22)
        ctx.set_source_rgba(0.6, 0.85, 1, 0.9); ctx.fill()
        ctx.restore()
    # tay trước
    _arm(ctx, 92, -250, arm_r, 120, 36, CAT, CREAM, 1, prop=prop, t=t)
    ctx.restore()


# ---------------------------------------------------------------- Ông ngoại
def grandpa(ctx, x, y, s=1.0, t=0.0, talk=False, mood="happy", arm_l=0.1, arm_r=0.1,
            flip=False, walk=0.0, prop=None, tilt=0.0, sweat=False):
    if s <= 0.001:
        return
    soft_shadow(ctx, x, y + 4, 200 * s)
    ctx.save()
    hop = -abs(math.sin(t * 8)) * 16 * walk
    ctx.translate(x, y + hop * s)
    ctx.scale((-s if flip else s), s)
    # chân + dép
    for i, lx in enumerate((-50, 50)):
        lift = max(0, math.sin(t * 8 + i * math.pi)) * 14 * walk
        rr(ctx, lx - 38, -230 - lift, 76, 215, 34)
        knit(ctx, PANTS, stitch=0.8, shade=0.55)
        ellipse(ctx, lx + 8, -14 - lift, 50, 20)
        knit(ctx, hexc('#c98d4a'), stitch=0.6)
    _arm(ctx, -118, -470, arm_l, 200, 40, INDIGO, SKIN, -1, t=t)
    # áo bà ba
    ctx.move_to(-120, -500)
    ctx.curve_to(-150, -400, -150, -270, -125, -205)
    ctx.curve_to(-60, -190, 60, -190, 125, -205)
    ctx.curve_to(150, -270, 150, -400, 120, -500)
    ctx.curve_to(60, -530, -60, -530, -120, -500)
    ctx.close_path()
    knit(ctx, INDIGO)
    for by in (-450, -390, -330, -270):
        ctx.arc(0, by, 9, 0, 2 * math.pi)
        knit(ctx, hexc('#d8d0c0'), stitch=0.4, gloss=0.4)
    for sd in (-1, 1):   # túi áo
        rr(ctx, sd * 70 - 38, -300, 76, 62, 14)
        knit(ctx, mix(INDIGO[:3], (0, 0, 0), 0.12) + (1,), stitch=0.7)
    # đầu
    ctx.save()
    ctx.translate(0, -540); ctx.rotate(tilt + 0.025 * math.sin(t * 1.5)); ctx.translate(0, 540)
    for sd in (-1, 1):
        ctx.arc(sd * 150, -650, 32, 0, 2 * math.pi)
        knit(ctx, SKIN, stitch=0.6)
    ctx.arc(0, -665, 158, 0, 2 * math.pi)
    knit(ctx, SKIN)
    for sd in (-1, 1):   # tóc bạc hai bên
        ellipse(ctx, sd * 140, -700, 34, 52)
        knit(ctx, WHITE_YARN, stitch=0.5, gloss=0.1)
    # khăn rằn quấn đầu (đen trắng)
    def band():
        ctx.new_path()
        ctx.move_to(-162, -720)
        ctx.curve_to(-150, -840, 150, -840, 162, -720)
        ctx.curve_to(100, -745, -100, -745, -162, -720)
        ctx.close_path()
        ctx.new_sub_path()
        ellipse(ctx, 150, -760, 38, 28, 0.5)
        ctx.new_sub_path()
        ctx.move_to(165, -765); ctx.line_to(225, -720); ctx.line_to(205, -690); ctx.line_to(160, -740); ctx.close_path()
    khan_ran(ctx, band, hexc('#2b2b2b'), hexc('#f3ece0'), 20)
    bl = blink_at(t, 1.1)
    if mood == "happy" and not talk:
        for sd in (-1, 1):
            ctx.move_to(sd * 75, -660); ctx.curve_to(sd * 65, -680, sd * 40, -680, sd * 30, -660)
            ctx.set_source_rgba(0.08, 0.06, 0.06, 1); ctx.set_line_width(9); ctx.stroke()
    else:
        for sd in (-1, 1):
            bead_eye(ctx, sd * 55, -665, 20 if mood != "shock" else 24, 0 if mood == "shock" else bl)
    # lông mày bạc rậm
    for sd in (-1, 1):
        lift = 18 if mood == "shock" else 0
        ellipse(ctx, sd * 58, -705 - lift, 42, 16, sd * 0.15)
        knit(ctx, WHITE_YARN, stitch=0.45, gloss=0.1)
    blush(ctx, -95, -615, 36); blush(ctx, 95, -615, 36)
    ctx.arc(0, -625, 30, 0, 2 * math.pi)       # mũi
    knit(ctx, mix(SKIN[:3], (0.9, 0.5, 0.4), 0.25) + (1,), stitch=0.5)
    op = talk_open(t, talk) if mood != "shock" else 0.7
    mouth(ctx, 0, -568, 50, op)
    # ria mép bạc (phủ lên miệng)
    for sd in (-1, 1):
        ellipse(ctx, sd * 42, -592 + op * 4, 52, 24, -sd * 0.25)
        knit(ctx, WHITE_YARN, stitch=0.45, gloss=0.1)
    ctx.restore()
    if sweat:
        ph = (t * 1.4) % 1
        ctx.save(); ctx.translate(170, -720 + ph * 60)
        ctx.move_to(0, -22); ctx.curve_to(18, 0, 14, 18, 0, 18); ctx.curve_to(-14, 18, -18, 0, 0, -22)
        ctx.set_source_rgba(0.6, 0.85, 1, 0.9); ctx.fill()
        ctx.restore()
    _arm(ctx, 118, -470, arm_r, 200, 40, INDIGO, SKIN, 1, prop=prop, t=t)
    ctx.restore()


# ---------------------------------------------------------------- Bà ngoại
def grandma(ctx, x, y, s=1.0, t=0.0, talk=False, mood="happy", arm_l=0.1, arm_r=0.1,
            flip=False, walk=0.0, prop=None):
    if s <= 0.001:
        return
    soft_shadow(ctx, x, y + 4, 190 * s)
    ctx.save()
    ctx.translate(x, y - abs(math.sin(t * 8)) * 14 * walk * s)
    ctx.scale((-s if flip else s), s)
    for lx in (-45, 45):
        rr(ctx, lx - 34, -200, 68, 186, 30)
        knit(ctx, PANTS, stitch=0.8, shade=0.55)
        ellipse(ctx, lx + 8, -14, 46, 18)
        knit(ctx, hexc('#d88f9a'), stitch=0.6)
    _arm(ctx, -112, -440, arm_l, 185, 38, MAROON, SKIN, -1, t=t)
    ctx.move_to(-115, -470)
    ctx.curve_to(-150, -380, -150, -240, -122, -180)
    ctx.curve_to(-60, -165, 60, -165, 122, -180)
    ctx.curve_to(150, -240, 150, -380, 115, -470)
    ctx.curve_to(60, -500, -60, -500, -115, -470)
    ctx.close_path()
    knit(ctx, MAROON)
    for by in (-420, -360, -300, -240):
        ctx.arc(0, by, 8, 0, 2 * math.pi)
        knit(ctx, hexc('#e8d8b8'), stitch=0.4, gloss=0.4)
    ctx.save()
    ctx.translate(0, -510); ctx.rotate(0.03 * math.sin(t * 1.3 + 1)); ctx.translate(0, 510)
    ctx.arc(0, -775, 62, 0, 2 * math.pi)      # búi tóc
    knit(ctx, hexc('#b9b6b2'), stitch=0.55)
    rr(ctx, -55, -800, 110, 16, 8)            # lược gỗ
    knit(ctx, hexc('#9a6a3c'), stitch=0.4, gloss=0.3)
    ctx.arc(0, -630, 150, 0, 2 * math.pi)
    knit(ctx, SKIN)
    ctx.move_to(-152, -630)
    ctx.curve_to(-160, -760, 160, -760, 152, -630)
    ctx.curve_to(110, -700, -110, -700, -152, -630)
    ctx.close_path()
    knit(ctx, hexc('#b9b6b2'), stitch=0.55)
    bl = blink_at(t, 2.2)
    if mood == "happy" and not talk:
        for sd in (-1, 1):
            ctx.move_to(sd * 72, -625); ctx.curve_to(sd * 62, -645, sd * 38, -645, sd * 28, -625)
            ctx.set_source_rgba(0.08, 0.06, 0.06, 1); ctx.set_line_width(9); ctx.stroke()
    else:
        for sd in (-1, 1):
            bead_eye(ctx, sd * 52, -630, 19, bl)
    blush(ctx, -92, -580, 36); blush(ctx, 92, -580, 36)
    ctx.arc(0, -592, 22, 0, 2 * math.pi)
    knit(ctx, mix(SKIN[:3], (0.9, 0.5, 0.4), 0.25) + (1,), stitch=0.5)
    mouth(ctx, 0, -550, 48, talk_open(t, talk))
    ctx.restore()
    _arm(ctx, 112, -440, arm_r, 185, 38, MAROON, SKIN, 1, prop=prop, t=t)
    ctx.restore()


# ---------------------------------------------------------------- Ong len
def bee(ctx, x, y, s=1.0, t=0.0, flip=False, angry=False):
    if s <= 0.001:
        return
    ctx.save()
    ctx.translate(x, y + math.sin(t * 9) * 8 * s)
    ctx.scale(-s if flip else s, s)
    flap = 0.55 + 0.45 * abs(math.sin(t * 40))
    for dx in (-14, 16):     # cánh nỉ trắng
        ctx.save(); ctx.translate(dx, -40); ctx.scale(1, flap)
        ellipse(ctx, 0, -30, 30, 42, 0.2 if dx > 0 else -0.2)
        ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill_preserve()
        ctx.set_source_rgba(0.7, 0.75, 0.8, 0.6); ctx.set_line_width(3); ctx.stroke()
    ellipse(ctx, 0, 0, 62, 48)
    ctx.save(); ctx.clip_preserve()
    knit(ctx, hexc('#f7c22f'), stitch=0.55, preserve=True)
    ctx.restore()
    ctx.new_path()
    ctx.save()
    ellipse(ctx, 0, 0, 62, 48); ctx.clip()
    for k in (-30, 2):
        ctx.rectangle(k, -60, 18, 120)
    knit(ctx, hexc('#2c2626'), stitch=0.5)
    ctx.restore()
    ctx.move_to(-60, -6); ctx.line_to(-82, 2); ctx.line_to(-60, 10); ctx.close_path()
    ctx.set_source_rgba(0.15, 0.12, 0.12, 1); ctx.fill()
    ctx.arc(58, -10, 34, 0, 2 * math.pi)
    knit(ctx, hexc('#2c2626'), stitch=0.5, shade=0.8)
    bead_eye(ctx, 70, -16, 9 if not angry else 10)
    if angry:
        ctx.move_to(56, -36); ctx.line_to(82, -26)
        ctx.set_source_rgba(1, 0.35, 0.35, 1); ctx.set_line_width(5); ctx.stroke()
    else:
        blush(ctx, 78, 4, 10, 0.6)
    ctx.set_source_rgba(0.15, 0.12, 0.12, 1); ctx.set_line_width(4)
    ctx.move_to(62, -40); ctx.curve_to(66, -70, 80, -76, 90, -70); ctx.stroke()
    ctx.arc(90, -70, 6, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def swarm(ctx, cx, cy, n, rx, ry, t, s=0.35, seed=1, angry=False):
    rng = random.Random(seed)
    for i in range(n):
        ph = rng.uniform(0, 6.28)
        sp = rng.uniform(0.6, 1.4)
        a = ph + t * sp * 1.5
        x = cx + math.cos(a) * rx * rng.uniform(0.4, 1)
        y = cy + math.sin(a * 1.3) * ry * rng.uniform(0.4, 1)
        bee(ctx, x, y, s * rng.uniform(0.8, 1.1), t + i, flip=math.sin(a) > 0, angry=angry)

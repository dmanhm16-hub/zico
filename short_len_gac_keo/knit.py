# -*- coding: utf-8 -*-
"""Bộ vẽ phong cách "len đan" (amigurumi): mũi đan chữ V, khối mềm, mắt hạt cườm.

Mọi hình đều tô bằng knit(ctx, màu): tô màu nền + họa tiết mũi đan (overlay)
+ đổ bóng khối (multiply) + điểm sáng (screen). Không viền đen.
"""
import math
import random

import cairo
import numpy as np

W, H = 1080, 1920


def hexc(h, a=1.0):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def mix(c1, c2, k):
    return tuple(a * (1 - k) + b * k for a, b in zip(c1, c2))


def clamp01(x):
    return max(0.0, min(1.0, x))


def ease_out(x):
    x = clamp01(x)
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = clamp01(x)
    return 3 * x * x - 2 * x * x * x


def back_out(x):
    x = clamp01(x)
    c1, c3 = 1.7, 2.7
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


# ---------------------------------------------------------------- họa tiết mũi đan
def _surface_from_gray(g):
    """g: mảng float 0..1 (độ sáng, 0.5 = trung tính) -> ImageSurface ARGB32."""
    h, w = g.shape
    v = (np.clip(g, 0, 1) * 255).astype(np.uint8)
    arr = np.zeros((h, w, 4), np.uint8)
    arr[..., 0] = v; arr[..., 1] = v; arr[..., 2] = v; arr[..., 3] = 255
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    stride = surf.get_stride()
    buf = surf.get_data()
    a = np.ndarray(shape=(h, stride // 4, 4), dtype=np.uint8, buffer=buf)
    a[:, :w, :] = arr
    surf.mark_dirty()
    return surf


def _make_stockinette(cw=40, ch=34, seed=0):
    """Một ô mũi đan (2 nhánh chữ V) độ phân giải cao, lặp được."""
    yy, xx = np.mgrid[0:ch, 0:cw].astype(np.float32)
    g = np.full((ch, cw), 0.30, np.float32)
    for side in (-1, 1):
        cx = cw / 2 + side * cw * 0.24
        for oy in (-ch, 0, ch):
            cy = ch * 0.5 + oy
            # elip nghiêng tạo nhánh chữ V
            ang = side * 0.55
            dx, dy = xx - cx, yy - cy
            u = dx * math.cos(ang) + dy * math.sin(ang)
            v = -dx * math.sin(ang) + dy * math.cos(ang)
            d = (u / (cw * 0.22)) ** 2 + (v / (ch * 0.62)) ** 2
            leg = np.clip(1 - d, 0, 1)
            shade = 0.30 + 0.48 * np.sqrt(leg) - 0.10 * (v / ch)
            g = np.where(leg > 0, np.maximum(g, shade), g)
    rng = np.random.default_rng(seed)
    g += rng.normal(0, 0.03, g.shape).astype(np.float32)   # lông len
    return g


def _make_tile(rep=4):
    base = _make_stockinette()
    tile = np.tile(base, (rep, rep))
    # biến thiên nhẹ giữa các mũi
    rng = np.random.default_rng(1)
    ch, cw = base.shape
    for i in range(rep):
        for j in range(rep):
            tile[i * ch:(i + 1) * ch, j * cw:(j + 1) * cw] += rng.normal(0, 0.025)
    tile = 0.5 + (tile - 0.5) * 0.62
    return _surface_from_gray(tile)


TILE = _make_tile()
TILE_W = TILE.get_width()


def _straw_tile():
    """Vân cói/lá (nón lá, mái lá)."""
    h, w = 64, 64
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    g = 0.5 + 0.16 * np.sin(xx / w * 2 * math.pi * 6) + 0.06 * np.sin(yy / h * 2 * math.pi * 2)
    g += np.random.default_rng(3).normal(0, 0.03, g.shape)
    return _surface_from_gray(g.astype(np.float32))


STRAW = _straw_tile()


def knit(ctx, color, stitch=1.0, angle=0.0, light=(-0.35, -0.45), shade=0.5, gloss=0.26,
         tex=None, preserve=False):
    """Tô path hiện tại theo kiểu len đan."""
    x0, y0, x1, y1 = ctx.path_extents()
    if x1 - x0 < 1 or y1 - y0 < 1:
        ctx.new_path()
        return
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    r = max(x1 - x0, y1 - y0) * 0.62
    ctx.save()
    ctx.set_source_rgba(*color)
    ctx.fill_preserve()
    ctx.clip_preserve()
    # họa tiết mũi đan
    pat = cairo.SurfacePattern(tex or TILE)
    pat.set_extend(cairo.EXTEND_REPEAT)
    pat.set_filter(cairo.FILTER_GOOD)
    m = cairo.Matrix()
    m.rotate(-angle)
    s = 1.7 / max(0.05, stitch)
    m.scale(s, s)
    m.translate(-cx, -cy)
    pat.set_matrix(m)
    ctx.set_operator(cairo.OPERATOR_OVERLAY)
    ctx.set_source(pat)
    ctx.paint()
    # khối (tối dần ra mép, sáng ở phía nguồn sáng)
    lx, ly = cx + light[0] * r, cy + light[1] * r
    g = cairo.RadialGradient(lx, ly, r * 0.05, cx, cy, r * 1.25)
    g.add_color_stop_rgba(0, 1, 1, 1, 1)
    g.add_color_stop_rgba(0.55, 0.9, 0.88, 0.88, 1)
    g.add_color_stop_rgba(1, shade, shade * 0.95, shade * 0.97, 1)
    ctx.set_operator(cairo.OPERATOR_MULTIPLY)
    ctx.set_source(g)
    ctx.paint()
    if gloss:
        g2 = cairo.RadialGradient(lx, ly, 0, lx, ly, r * 0.7)
        g2.add_color_stop_rgba(0, 1, 1, 1, gloss)
        g2.add_color_stop_rgba(1, 1, 1, 1, 0)
        ctx.set_operator(cairo.OPERATOR_SCREEN)
        ctx.set_source(g2)
        ctx.paint()
    ctx.restore()
    if not preserve:
        ctx.new_path()


def fuzz_edge(ctx, color, w=3.0):
    """Viền lông len mờ (không phải nét đen)."""
    ctx.set_source_rgba(*mix(color[:3], (0, 0, 0), 0.25), 0.35)
    ctx.set_line_width(w)
    ctx.stroke()


def soft_shadow(ctx, x, y, rx, a=0.28):
    if rx <= 1:
        return
    g = cairo.RadialGradient(x, y, 0, x, y, rx)
    g.add_color_stop_rgba(0, 0, 0, 0, a)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.save()
    ctx.translate(x, y); ctx.scale(1, 0.25); ctx.translate(-x, -y)
    ctx.set_source(g)
    ctx.arc(x, y, rx, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()


def ellipse(ctx, cx, cy, rx, ry, rot=0.0):
    ctx.save()
    ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(max(rx, 0.01), max(ry, 0.01))
    ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()


def rr(ctx, x, y, w, h, r):
    r = max(0.1, min(r, w / 2, h / 2))
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def bead_eye(ctx, x, y, r, blink=0.0, look=(0, 0)):
    """Mắt hạt cườm đen bóng; blink 0..1."""
    if blink > 0.85:
        ctx.move_to(x - r, y); ctx.curve_to(x - r * 0.4, y + r * 0.5, x + r * 0.4, y + r * 0.5, x + r, y)
        ctx.set_source_rgba(0.08, 0.06, 0.06, 1); ctx.set_line_width(r * 0.35)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        return
    ctx.save()
    ctx.translate(x + look[0] * r * 0.15, y + look[1] * r * 0.15)
    ctx.scale(1, 1 - blink)
    g = cairo.RadialGradient(-r * 0.3, -r * 0.35, r * 0.05, 0, 0, r)
    g.add_color_stop_rgba(0, 0.35, 0.3, 0.3, 1)
    g.add_color_stop_rgba(0.5, 0.07, 0.05, 0.05, 1)
    g.add_color_stop_rgba(1, 0.02, 0.02, 0.02, 1)
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    ctx.set_source(g); ctx.fill()
    ctx.arc(-r * 0.32, -r * 0.36, r * 0.26, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.arc(r * 0.35, r * 0.3, r * 0.11, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    ctx.restore()


def blush(ctx, x, y, r, a=0.45):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, 1, 0.45, 0.45, a)
    g.add_color_stop_rgba(1, 1, 0.45, 0.45, 0)
    ctx.set_source(g)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()


def blink_at(t, seed=0.0):
    """0..1 mức nhắm mắt, chớp mắt mỗi ~3.3 giây."""
    ph = (t + seed * 1.7) % 3.3
    if ph < 0.14:
        return math.sin(ph / 0.14 * math.pi)
    return 0.0


def mouth(ctx, x, y, w, open_=0.0, smile=True):
    if open_ > 0.12:
        ellipse(ctx, x, y + w * 0.1, w * 0.45, w * (0.15 + 0.4 * open_))
        ctx.set_source_rgba(*hexc('#5a1f24')); ctx.fill()
        ellipse(ctx, x, y + w * (0.18 + 0.3 * open_), w * 0.28, w * 0.12 * open_ + 1)
        ctx.set_source_rgba(*hexc('#e86a77')); ctx.fill()
    else:
        ctx.move_to(x - w * 0.4, y)
        if smile:
            ctx.curve_to(x - w * 0.2, y + w * 0.3, x + w * 0.2, y + w * 0.3, x + w * 0.4, y)
        else:
            ctx.line_to(x + w * 0.4, y)
        ctx.set_source_rgba(*hexc('#4a2a24')); ctx.set_line_width(w * 0.09)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def talk_open(t, on):
    if not on:
        return 0.0
    v = 0.5 + 0.5 * math.sin(t * 19) * math.sin(t * 7.3 + 1)
    return max(0.0, v)


def text_shadowed(ctx, s, x, y, size, face, slant, weight, color, shadow=0.55, anchor="center"):
    ctx.save()
    ctx.select_font_face(face, slant, weight)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    tx = x - ext.width / 2 - ext.x_bearing if anchor == "center" else x
    ty = y
    # bóng đổ mềm (nhiều lớp lệch)
    for k, (dx, dy, a) in enumerate(((0, 4, 0.22), (0, 6, 0.16), (2, 8, 0.12), (-2, 8, 0.12), (0, 10, 0.08))):
        ctx.move_to(tx + dx * size / 60, ty + dy * size / 60)
        ctx.text_path(s)
        ctx.set_source_rgba(0, 0, 0, a * shadow / 0.55)
        ctx.fill()
    ctx.move_to(tx, ty)
    ctx.text_path(s)
    ctx.set_source_rgba(0, 0, 0, 0.35)
    ctx.set_line_width(size * 0.06)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke_preserve()
    ctx.set_source_rgba(*color)
    ctx.fill()
    ctx.restore()
    return ext.x_advance


def text_w(ctx, s, size, face, slant, weight):
    ctx.save()
    ctx.select_font_face(face, slant, weight)
    ctx.set_font_size(size)
    w = ctx.text_extents(s).x_advance
    ctx.restore()
    return w

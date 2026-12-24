"""Bối cảnh và nhân vật."""
import os, sys, bpy, numpy as np
from math import pi
from mathutils import Vector
from len import *
len_ = sys.modules['len']

BEAR = np.array([.50, .215, .068]); CREAM = np.array([.95, .69, .45]); RED = np.array([.68, .022, .03])
SNOW = np.array([.86, .88, .92]); SKY = np.array([.10, .27, .42]); PINE = np.array([.035, .19, .13])
GOLD = np.array([.86, .47, .08]); DARK = np.array([.028, .014, .01]); PINK = np.array([.80, .24, .20])

def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def gz(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    return 1.7 * sm((-x - 2.2) / 5) + .9 * sm((x - 3.2) / 5) + .75 * sm((y - 2.2) / 5) + .05 * np.sin(x * 1.3 + 1) * np.cos(y * 1.1)

ROSE = np.array([.84, .33, .35])
class Puppet:
    """Búp bê len có khớp: 'gau' (Nâu) hoặc 'tho' (Thỏ Hồng)."""
    def __init__(s, kind='gau'):
        len_.TL = .76 if len_.NET else 1.
        s.kind = kind; tho = kind == 'tho'; s.k = .74 if tho else 1.; BEAR = ROSE if tho else globals()['BEAR']
        s.H = np.array([.61, .55, .55]) if tho else np.array([.68, .58, .56]); qh = s.H / np.array([.68, .58, .56])   # bán trục của đầu
        s.root = empty('root'); s.body = empty('body', s.root, (0, 0, .42)); s.head = empty('head', s.body, (0, -.02, .80))
        def belly(P, C):
            m = (P[:, 1] < 0) & ((P[:, 0] / .29) ** 2 + ((P[:, 2] - .30) / .33) ** 2 < 1); C[m] = CREAM; return C
        revolve('than', ell(.47, .50, cz=.38, pear=.16), .088, BEAR, .9, s.body, colfn=belly)
        hd = empty('hc', s.head, (0, 0, .46)); s.hc = hd
        revolve('dau', ell(s.H[0], s.H[2]), .088, BEAR, s.H[1] / s.H[0], hd)
        for sg in (-1, 1):
            if tho:
                e = empty('tai', hd, (sg * .22, .04, .44)); revolve('tai', ell(.155, .47, cz=.42), .075, BEAR, .55, e)
                i = empty('taiT', e, (0, -.062, .42)); revolve('taiT', ell(.088, .35), .058, CREAM, .5, i); setattr(s, 'earL' if sg < 0 else 'earR', e); continue
            e = empty('tai', hd, (sg * .50, .04, .43)); e.rotation_euler = (0, sg * .55, 0)
            revolve('tai', ell(.215, .215, a0=-.45), .078, BEAR, .52, e)
            i = empty('taiT', e, (0, -.075, .0)); revolve('taiT', ell(.125, .125), .062, CREAM, .5, i)
            setattr(s, 'earL' if sg < 0 else 'earR', e)
        if tho: pompom('duoitho', .19, SNOW, 1500, .006, s.body).location = (0, .46, .2)
        mz = empty('mom', hd, (0, -.50 * qh[1], -.15)); mz.scale = (.84,) * 3 if tho else (1,) * 3; s.mz = mz
        revolve('mom', ell(.255, .19), .066, CREAM, .72, mz)
        # mũi thêu
        for k, z in enumerate(np.linspace(-.045, .055, 6)):
            w = .055 + .045 * (k / 5) ** .7; x = np.linspace(-w, w, 12)
            yarn('mui', np.stack([x, -.215 + 1.6 * x ** 2, .085 + z + 0 * x], 1), .0135, ROSE * [.5, .2, .25] if tho else DARK, (0, -1, 0), mz, plies=2)
        yarn('nhan', [(0, -.205 - .0 * t, .045 - .085 * t) for t in np.linspace(0, 1, 8)], .011, DARK, (0, -1, 0), mz, plies=2)
        def on_mz(x, z): return -.72 * .255 * np.sqrt(np.maximum(1 - (x / .255) ** 2 - (z / .19) ** 2, .02)) - .044
        def mouth(nm, x, z, r=.019):
            x, z = np.asarray(x), np.asarray(z); return yarn(nm, np.stack([x, on_mz(x, z), z], 1), r, DARK, (0, -1, 0), mz, plies=2)
        t = np.linspace(-1, 1, 24); a = np.linspace(0, 2 * pi, 28)
        s.mouths = {'smile': mouth('cuoi', .10 * t, -.085 + .05 * t ** 2 - .0), 'sad': mouth('buon', .07 * t, -.05 - .035 * t ** 2),
                    'o': mouth('o', .042 * np.cos(a), -.085 + .042 * np.sin(a), .017)}
        # miệng cười to: khoang miệng và lưỡi
        big = empty('mieng', mz, (0, on_mz(0, -.09) + .012, -.092))
        for r, sc, z, c in ((.062, (1, .35, .86), 0, (.10, .012, .015)), (.036, (1, .5, .6), -.028, (.75, .16, .16))):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=32, ring_count=18); m = bpy.context.object; m.scale = sc; m.location = (0, -.008 if z else 0, z); m.parent = big
            bpy.ops.object.shade_smooth(); m.data.materials.append(plain('mieng%d' % (z != 0), c, .7))
        big.scale = (1.55, 1.2, 1.12); s.mouths['big'] = big
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.034, segments=24, ring_count=14); s.tear = bpy.context.object; s.tear.scale = (.8, .6, 1.25); s.tear.parent = hd
        bpy.ops.object.shade_smooth(); s.tear.data.materials.append(plain('le', (.35, .62, .95), .05, 1.)); s.tear.hide_render = True
        # mắt
        s.eyes = {'open': [], 'happy': [], 'shut': []}; s.brows = []
        for sg in (-1, 1):
            ex, ez = sg * .285 * qh[0], .07
            y = -s.H[1] * np.sqrt(1 - (ex / s.H[0]) ** 2 - (ez / s.H[2]) ** 2)
            e = empty('mat', hd, (ex, y - .035, ez)); e.rotation_euler = (0, 0, sg * .33)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.098, segments=40, ring_count=24); b = bpy.context.object
            b.scale = (.92, .62, 1.08); b.parent = e; bpy.ops.object.shade_smooth(); b.data.materials.append(plain('bead', (.006, .004, .004), .08, 1.))
            # đốm sáng khâu trên mắt
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.025, segments=16, ring_count=10); g = bpy.context.object
            g.location = (-.034, -.056, .044); g.scale = (1, .4, 1); g.parent = e; bpy.ops.object.shade_smooth(); g.data.materials.append(plain('glint', (.95, .95, .95), .4))
            g2 = ()
            if len_.NET: c = g.copy(); c.location = (.032, -.054, -.046); c.scale = (.52, .25, .52); bpy.context.collection.objects.link(c); g2 = (c,)
            s.eyes['open'].append((e, b, g, *g2))
            for nm, k in (('happy', -1), ('shut', 1)):
                q = yarn(nm, np.stack([.10 * t, .02 * t ** 2 - .078, k * (.075 * t ** 2 - .04)], 1), .025, DARK, (0, -1, 0), e, plies=2); s.eyes[nm].append((q,))
            w = empty('may', hd, (sg * .28 * qh[0], -.575 * qh[1], .235)); w.rotation_euler = (0, 0, sg * .3); s.brows.append(w)
            yarn('may', np.stack([.062 * t, .02 * t ** 2 - .02, -.018 * t ** 2], 1), 0.022, BEAR * .13, (0, -1, 0), w, plies=2)
            ck = empty('ma', hd, (sg * .47 * qh[0], -.475 * qh[1], -.12)); ck.rotation_euler = (pi / 2, 0, sg * .78)
            th = np.linspace(.6, 5.2 * pi, 110); rr = .016 * th / pi * 1.0 + .004
            yarn('ma', np.stack([rr * np.cos(th), rr * np.sin(th), .0 * th], 1), .0125, PINK, (0, 0, 1), ck, plies=2)
        # tay chân
        s.arms, s.legs = [], []
        cap = lambda L, r0, r1: np.concatenate([[(1e-3, -L - r1)], [(r1 * np.sin(a), -L - r1 * np.cos(a)) for a in np.linspace(.2, pi / 2, 9)], [(r0 * np.cos(a), r0 * np.sin(a)) for a in np.linspace(0, pi / 2 * .97, 9)]])
        for sg in (-1, 1):
            a = empty('tay', s.body, (sg * .40, -.03, .62)); s.arms.append(a)
            revolve('tay', cap(.36, .125, .155), .078, BEAR, 1, a, colfn=lambda P, C: np.where(P[:, 2:] < -.42, CREAM, C))
            l = empty('chan', s.root, (sg * .235, 0, .40)); s.legs.append(l)
            revolve('chan', cap(.20, .17, .20), .082, BEAR, 1, l)
            f = empty('ban', l, (0, -.10, -.27)); revolve('ban', ell(.205, .135), .078, CREAM, 1.28, f)
        # khăn: từng hàng mũi là một vật để "tự đan"
        s.scarf = []; s.neck = empty('co', s.body, (0, -.02, .80)); sw = .085
        n = 40
        for i in range(n):
            th = pi * 1.5 + .35 - 2 * pi * i / n * 1.0; v = np.linspace(-1, 1, 4)
            R = .43 + .085 * np.sqrt(1 - (v * .8) ** 2); z = .015 + v * .115 - .05 * np.sin(th) * -1
            f = lambda th: np.stack([R * np.cos(th), R * .92 * np.sin(th), z], 1)
            P = f(th); Y = f(th - .01) - f(th); N = np.stack([np.cos(th) * (1 - .3 * abs(v)), np.sin(th) * (1 - .3 * abs(v)), v * .75], 1)
            s.scarf.append(stitches('khan', P, np.cross(Y, N), Y, sw, 2 * pi * .5 / n, np.tile(RED if (i // 5) % 2 == 0 else CREAM, (4, 1)), s.neck, fuzz=16))
        s.tails = []
        for (x, L, r0) in ((.13, 12, -.10), (.27, 10, .22)):
            tl = empty('duoi', s.neck, (x, -.46, -.05)); tl.rotation_euler = (0, r0 * -1, 0); s.tails.append((tl, r0))
            for i in range(L):
                v = np.linspace(-1.5, 1.5, 4) * sw * .92; z = -i * .055
                P = np.stack([v, np.full(4, -.06 - .05 * np.sin(min(i / 7, 1) * pi / 2) + .012 * abs(np.arange(4) - 1.5)), np.full(4, z)], 1)
                s.scarf.append(stitches('duoi', P, np.tile([-1., 0, 0], (4, 1)), np.tile([0, 0, -1.], (4, 1)), sw, .055, np.tile(RED if (i // 4) % 2 == 0 else CREAM, (4, 1)), tl, fuzz=16))
            fr = empty('tua', tl); s.scarf.append(fr)
            for q in np.linspace(-1.6, 1.6, 7) * sw:
                yarn('tua', [(q + .012 * np.sin(t * 5 + q * 90), -.11, -(L - .3) * .055 - .13 * t) for t in np.linspace(0, 1, 14)], .015, RED, (0, -1, 0), fr, plies=2, fuzz=40)
        len_.TL = 1.

    def show(s, eye='open', mouth='smile', scarf=0, on=True):
        for o in s.root.children_recursive: o.hide_render = not on
        if not on: return
        for k, L in s.eyes.items():
            for g in L:
                for o in (g[1:] if k == 'open' else g): o.hide_render = bool(k != eye)
        for k, o in s.mouths.items():
            for c in [o] + list(o.children): c.hide_render = k != mouth
        s.tear.hide_render = True
        for i, o in enumerate(s.scarf):
            h = bool(i >= scarf); o.hide_render = h
            for c in o.children_recursive: c.hide_render = h

def tree(h=2.6, sw=.12, col=PINE):
    prof = [(1e-3, 0)]
    for k in range(3):
        z0 = h * (.12 + .27 * k); r = h * (.33 - .085 * k); prof += [(r * .93, z0 - .03), (r, z0 + .05), (r * .42 if k < 2 else 1e-3, z0 + h * (.27 if k < 2 else .34))]
    o = empty('cay')
    def c(P, C):
        r = np.hypot(P[:, 0], P[:, 1]); m = np.zeros(len(P), bool)
        for k in range(3):
            z0 = h * (.12 + .27 * k); d = P[:, 2] - z0; edge = .10 * h * .5 + .045 * np.sin(np.arctan2(P[:, 1], P[:, 0]) * 7 + k)
            m |= (d > -.02) & (d < edge) & (r > h * (.33 - .085 * k) * .55)
        C[m] = SNOW * .97; return C
    revolve('cay', prof, sw, col, 1, o, T_LO, 6, colfn=c)
    p = pompom('ngu', .17, GOLD, 900, .007, o); p.location = (0, 0, h * 1.03)
    revolve('goc', [(1e-3, -.25), (.13, -.25), (.13, .3), (1e-3, .3)], .09, BEAR * .5, 1, o, T_LO, 0)
    return o

def dup(o, loc, sc=1., rz=0.):
    m = {}
    for q in [o] + list(o.children_recursive):
        c = q.copy(); bpy.context.scene.collection.objects.link(c); m[q] = c
        if q.parent in m: c.parent = m[q.parent]
    r = m[o]; r.location = loc; r.scale = (sc,) * 3; r.rotation_euler = (0, 0, rz); return r

def house(p):
    """Ngôi nhà tròn đan len, cửa sổ sáng đèn, ống khói."""
    o = empty('nha', None, (p[0], p[1], float(gz(*p)) - .1)); RF = np.array([.50, .10, .06])
    revolve('tuong', [(1e-3, 0), (.98, 0), (1.02, .5), (.98, 1.15), (1e-3, 1.16)], .115, CREAM * [.95, .92, .9], 1, o, T_MID, 6)
    def snowy(P, C):
        a = np.arctan2(P[:, 1], P[:, 0]); C[P[:, 2] < 1.18 + .07 * np.sin(a * 9)] = SNOW; C[P[:, 2] > 2.0 + .06 * np.sin(a * 6)] = SNOW; return C
    revolve('mai', [(1e-3, 1.02), (1.30, 1.0), (1.32, 1.1), (.85, 1.62), (.42, 2.15), (1e-3, 2.4)], .115, RF, 1, o, T_MID, 6, colfn=snowy)
    w = empty('cs', o, (.34, -.96, .66)); w.rotation_euler = (0, 0, .34); shine(revolve('cs', ell(.21, .23), .06, [1., .62, .18], .22, w, T_MID, 4), 1.2, 'cuaso')
    yarn('cs1', [(0, -.075 + .5 * x * x, x) for x in np.linspace(-.21, .21, 12)], .02, BEAR * .5, (0, -1, 0), w); yarn('cs2', [(x, -.075 + .5 * x * x, 0) for x in np.linspace(-.2, .2, 12)], .02, BEAR * .5, (0, -1, 0), w)
    a = np.linspace(0, 2 * pi, 40); yarn('cs3', np.stack([.225 * np.cos(a), 0 * a - .03, .245 * np.sin(a)], 1), .03, BEAR * .6, (0, -1, 0), w, fuzz=300)
    d = empty('cua', o, (-.32, -.95, .42)); d.rotation_euler = (0, 0, -.32); revolve('cua', ell(.25, .44), .07, PINE * [2, 1.6, 1.5], .2, d, T_MID, 6)
    pompom('num', .035, GOLD, 200, .004, d).location = (.13, -.07, 0)
    c = empty('ok', o, (.62, .1, 1.45)); revolve('ok', [(1e-3, 0), (.14, 0), (.14, .75), (1e-3, .75)], .08, BEAR * .8, 1, c, T_MID, 5)

def campfire(p):
    """Lửa trại: khúc củi đan và ngọn lửa len."""
    o = empty('lua', None, (p[0], p[1], float(gz(*p)) + .06)); fl = []
    for k in range(5):
        c = empty('cui', o, (.17 * np.cos(k * 1.257), .17 * np.sin(k * 1.257), .06)); c.rotation_euler = (0, 1.25, k * 1.257)
        revolve('cui', [(1e-3, -.3), (.07, -.3), (.075, .22), (1e-3, .22)], .055, BEAR * [.5, .6, .8], 1, c, T_MID, 8)
    for x, y, h, r, c in ((0, .03, .62, .17, (1, .16, .02)), (-.12, -.05, .42, .12, (1, .27, .03)), (.13, -.04, .46, .12, (1, .24, .03)), (.01, -.12, .30, .10, (1, .58, .10))):
        e = empty('ngon', o, (x, y, .08)); revolve('ngon', [(1e-3, 0), (r * .8, .06 * h), (r, .25 * h), (r * .72, .5 * h), (r * .3, .8 * h), (1e-3, h)], .05, c, 1, e, T_MID, 10); shine(e, 1.25, 'lua'); fl.append(e)
    l = bpy.data.lights.new('lua', 'POINT'); l.color = (1, .42, .12); l.shadow_soft_size = .16; q = link('luaL', l, o); q.location = (0, -.1, .62)
    return o, fl, l

def ground():
    """Thảm tuyết đan."""
    sw = .19; sh = .155
    xs = np.arange(-13, 13, sw); ys = np.arange(-4.4, 8.5, sh); X, Y = np.meshgrid(xs, ys); x, y = X.ravel(), Y.ravel()
    keep = np.abs(x) < 3.8 + (y + 6) * .68; x, y = x[keep], y[keep]
    f = lambda x, y: np.stack([x, y, gz(x, y)], 1); P = f(x, y); e = .01
    tint = np.where((np.sin(x * .9) + np.sin(y * 1.4 + x * .4) > .9)[:, None], SNOW * [.93, .97, 1.03], SNOW)
    near = np.hypot(x - .4, y) < 4.2
    for nm, k, fz, tp in (('tuyet', near, 9, T_HI), ('tuyetxa', ~near, 1, T_LO)):
        stitches(nm, P[k], (f(x + e, y) - P)[k], (f(x, y + e) - P)[k], sw, sh, tint[k], None, tp, fz, .55, rad=.0022)
TREE0 = (3.7, 3.6); HOUSE = (-2.0, 6.3)
TREES = ((-3.5, 5.0, 1.05, 1), (5.3, 5.6, 1.3, 2), (-5.6, 6.2, 1.2, 3), (2.2, 6.6, .85, 4), (-.3, 7.6, .7, 5), (7.3, 4.6, 1.15, 6), (-7.6, 4.9, 1.1, 7), (8.8, 6.8, 1.3, 8))
def world():
    ground()
    # nền trời đan, cong nhẹ
    sw = .27; sh = .22; X, Z = np.meshgrid(np.arange(-15, 15, sw), np.arange(-.5, 13.5, sh)); x, z = X.ravel(), Z.ravel()
    f = lambda x, z: np.stack([x, 11 - .02 * x ** 2, z], 1); P = f(x, z); g = np.clip(z / 9, 0, 1)[:, None]
    C = np.array([.42, .56, .62]) * (1 - g) ** 1.6 + SKY * (1 - (1 - g) ** 1.6)
    st = rng.random(len(x)) < .022; ss = st & (z > 3); C[ss] = CREAM
    for nm, k in (('troi', ~ss), ('sao', ss)):
        o = stitches(nm, P[k] - [0, .06 * (nm == 'sao'), 0], np.tile([1., 0, 0], (k.sum(), 1)), np.tile([0, 0, 1.], (k.sum(), 1)), sw, sh, C[k], None, T_LO)
    shine(o, 0, 'sao')
    V = np.array([(-24, 11.3, -2), (24, 11.3, -2), (24, 11.3, 16), (-24, 11.3, 16)]); mesh_obj('troiS', V, np.array([[0, 1, 2, 3]]), np.tile(SKY * .4, (4, 1)), wool())
    # đồi xa
    for (x, y, r, h, c) in ((-5.5, 9, 5, 2.9, (.50, .63, .72)), (4.8, 9.6, 5.5, 2.5, (.42, .56, .67)), (.3, 8.7, 4.2, 1.75, (.62, .72, .79))):
        o = empty('doi', None, (x, y, 0)); revolve('doi', ell(r, h, a0=0), .23, c, .35, o, T_LO, 0)
    # trăng cuộn tròn từ một sợi len
    th = np.linspace(.4, 19 * pi, 900); rr = .055 * th / pi
    m = yarn('trang', np.stack([rr * np.cos(th), 0 * th, rr * np.sin(th)], 1), .058, GOLD * [1.05, 1.15, 1.6], (0, -1, 0), None, plies=3, fuzz=5000); m.location = (3.1, 9.0, 5.7); shine(m, 0, 'trang')
    for (x, z, s) in ((-3.9, 6.0, 1.0), (.2, 7.0, .7)):
        for (dx, dz, r) in ((-.75, -.06, .42), (0, .1, .62), (.75, -.04, .45)):
            o = empty('may', None, (x + dx * s, 9.2 - .2 * r, z + dz * s)); revolve('may', ell(r * s * 1.1, r * s), .15, SNOW * .95, .6, o, T_LO, 5)
    t = tree(); t.location = (*TREE0, float(gz(*TREE0)) - .22); t.rotation_euler = (0, .02, .4)
    for x, y, s, r in TREES:
        dup(t, (x, y, float(gz(x, y)) - .25 * s), s, r)
    house(HOUSE)

def lights():
    def area(n, loc, size, power, col, tgt=(0, 0, 1)):
        l = bpy.data.lights.new(n, 'AREA'); l.size = size; l.energy = power; l.color = col; o = link(n, l); o.location = loc
        o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
    L = {}
    L['key'] = area('key', (-5.5, -6, 7.5), 2.6, 1050, (1, .84, .66)); L['fill'] = area('fill', (6.5, -5.5, 3.5), 5, 210, (.62, .78, 1))
    L['rim'] = area('rim', (4.5, 5, 6), 2.2, 620, (1, .88, .74)); L['bg'] = area('bg', (0, 3, 9.5), 6, 720, (.88, .92, 1), (0, 11, 4))
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (.45, .6, .85, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .58
    return L, w.node_tree.nodes['Background']

MOOD = {  # (công suất, màu) của key, fill, rim, bg; màu trời; độ sáng trời; sáng sao; cửa sổ
 'lanh': ((820, (.86, .88, 1)), (260, (.55, .74, 1)), (560, (.80, .88, 1)), (620, (.74, .84, 1)), (.40, .58, .90), .60, .05, 1.4),
 'am':   ((1180, (1, .80, .56)), (230, (.80, .80, 1)), (800, (1, .78, .52)), (760, (1, .90, .80)), (.52, .60, .80), .56, .0, 1.0),
 'dem':  ((330, (.46, .58, 1)), (110, (.35, .50, 1)), (420, (.45, .62, 1)), (190, (.36, .50, 1)), (.10, .17, .42), .46, .8, 2.6)}
def mood(L, bg, a, b=None, k=0.):
    A, B = MOOD[a], MOOD[b or a]; mx = lambda x, y: tuple(np.asarray(x, float) * (1 - k) + np.asarray(y, float) * k)
    for i, n in enumerate(('key', 'fill', 'rim', 'bg')):
        L[n].data.energy = A[i][0] * (1 - k) + B[i][0] * k; L[n].data.color = mx(A[i][1], B[i][1])
    bg.inputs[0].default_value = (*mx(A[4], B[4]), 1); bg.inputs[1].default_value = A[5] * (1 - k) + B[5] * k
    power('sao', A[6] * (1 - k) + B[6] * k); power('cuaso', A[7] * (1 - k) + B[7] * k); power('trang', .32 if a == 'dem' else .1)

def camera():
    c = bpy.data.cameras.new('cam'); o = link('cam', c); bpy.context.scene.camera = o; c.dof.use_dof = True; c.sensor_width = 36; return o
def aim(cam, loc, tgt, lens, fstop=1.1, focus=None):
    loc, tgt = Vector(loc), Vector(tgt); cam.location = loc; cam.rotation_euler = (tgt - loc).to_track_quat('-Z', 'Y').to_euler()
    cam.data.lens = lens; cam.data.dof.focus_distance = ((Vector(focus) if focus is not None else tgt) - loc).length; cam.data.dof.aperture_fstop = fstop

def setup(w=1280, h=720, spp=7):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = w, h; r.use_persistent_data = True; r.threads_mode = 'FIXED'; r.threads = int(os.environ.get('LUONG', os.cpu_count()))
    c = s.cycles; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.use_denoising = True
    c.max_bounces = 2; c.diffuse_bounces = 1; c.use_fast_gi = True; c.fast_gi_method = 'REPLACE'; c.ao_bounces_render = 1; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'BALANCED'; c.glossy_bounces = 2; c.transmission_bounces = 0; c.caustics_reflective = False; c.sample_clamp_indirect = 3
    s.cycles_curves.shape = 'RIBBONS'
    if len_.NET: c.use_fast_gi = False; c.max_bounces = 3; c.diffuse_bounces = 2; c.denoising_prefilter = 'ACCURATE'; c.denoising_quality = 'HIGH'; c.adaptive_threshold = .03; s.view_settings.exposure = .08
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .35
    r.image_settings.file_format = 'PNG'

"""MV len theo nhạc "Một bước yêu vạn dặm đau" (đoạn 60 giây), 12 hình/giây.
Dùng: python mv.py <thư mục ra> <đầu> <cuối> [bước] [rộng] [spp]"""
import sys, os
os.environ.setdefault('NET', '1')                           # bản nét
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'phim-len'))
import numpy as np, canh
from canh import sm
def gz(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    return .7 * sm((-x - 4.2) / 5) + .7 * sm((x - 4.2) / 5) + .75 * sm((y - 2.2) / 5) + .03 * np.sin(x * 1.3 + 1) * np.cos(y * 1.1)
canh.gz = gz; canh.HOUSE = (-4.7, 6.0); canh.TREE0 = (4.6, 3.4)
canh.TREES = ((-3.4, 7.2, .8, 5), (-6.9, 4.6, 1.2, 1), (6.4, 5.4, 1.3, 2), (3.0, 6.9, .9, 4), (-7.6, 6.6, 1.3, 3), (8.3, 6.6, 1.25, 8), (-9.2, 5.2, 1.1, 7), (9.0, 4.2, 1.0, 6))
E_ = 1.72                                                   # nửa bề rộng khe núi
def ground():
    """Hai vách tuyết đan, ở giữa là khe núi đầy mây."""
    from canh import stitches, T_HI, T_LO, SNOW
    sw, sh, R = .19, .155, .36; x0 = -13.; a1 = -E_ - R - x0; a2 = a1 + R * np.pi / 2; S = np.arange(0, a2 + 3.0, sw); Yv = np.arange(-8.4, 8.5, sh)
    for sg in (-1, 1):
        def F(s, y):
            a = np.clip((s - a1) / R, 0, np.pi / 2); x = np.where(s < a1, x0 + s, -E_ - R + R * np.sin(a)); d = np.where(s < a1, 0, -R * (1 - np.cos(a))) - np.maximum(s - a2, 0)
            w = sm((x + 4.6) / 2.4) * (.17 * np.sin(y * .8 + 1.3 * sg) + .07 * np.sin(y * 2.3 + sg)) * np.clip((np.abs(y + .2) - .7) / 1.5, 0, 1)
            z = gz(x * -sg, y) + d; return np.stack([(x + w) * -sg, y, z], -1)
        s, y = [q.ravel() for q in np.meshgrid(S, Yv)]; P = F(s, y); k = np.abs(P[:, 0]) < 4.2 + (y + 8.4) * .62; s, y, P = s[k], y[k], P[k]; e = .01
        X = (F(s + e, y) - F(s - e, y)) * -sg; Y = F(s, y + e) - F(s, y - e)
        c = np.where((np.sin(P[:, 0] * .9) + np.sin(y * 1.4 + P[:, 0] * .4) > .9)[:, None], SNOW * [.93, .97, 1.03], SNOW); c = c * (1 - .45 * np.clip(-(P[:, 2] + .2) / 2.4, 0, 1))[:, None] ** [1.25, 1.1, .9]
        near = (np.abs(P[:, 0]) < 4.4) & (y > -3.2) & (y < 3) & (P[:, 2] > -1.3)
        for nm, q, fz, tp in (('tuyet', near, 9, T_HI), ('tuyetxa', ~near, 1, T_LO)): stitches(nm, P[q], X[q], Y[q], sw, sh, c[q], None, tp, fz, .55, rad=.0022)
    # vách cuối khe
    xs, zs = [q.ravel() for q in np.meshgrid(np.arange(-3.4, 3.4, .23), np.arange(-4.2, .9, .19))]; m = len(xs); from canh import mesh_obj, wool
    stitches('vach', np.stack([xs, 8.1 - .12 * np.cos(xs), zs], 1), np.tile([1., 0, 0], (m, 1)), np.tile([0, 0, 1.], (m, 1)), .23, .19, np.array([.55, .67, .78]) * (1 - .35 * np.clip(-zs / 3, 0, 1))[:, None], None, T_LO)
    mesh_obj('vachS', np.array([(-4, 8.5, -5.), (4, 8.5, -5), (4, 8.5, .9), (-4, 8.5, .9)]), np.array([[0, 1, 2, 3]]), np.tile([.28, .36, .45], (4, 1)), wool())
canh.ground = ground
import phim
from phim import *
phim.gz = gz

BEAT = .4412; B0 = 1.51
CUTS = [('a', 0), ('b', 5.25), ('c', 8.92), ('d', 12.83), ('e', 15.83), ('g', 19.08), ('h', 23.5), ('i', 27.08), ('j', 31.08), ('k', 33.25), ('l', 38.42), ('m', 43.25), ('n', 48.0), ('o', 53.25)]
TOTAL = 720
# mốc bắt đầu từng chữ hát (căn tự động theo lời), kèm mốc hết câu
WORDS = [(1.2, 2.13, 2.57, 3.11, 3.54, 3.83, 4.13, 4.5, 5.0), (5.2, 5.57, 6.1, 6.37, 6.93, 7.26, 7.66, 8.06, 8.8), (9.54, 10.42, 10.86, 11.28, 11.74, 12.28, 12.75), (12.95, 13.81, 14.19, 14.65, 15.09, 15.68),
         (15.75, 16.06, 16.43, 16.97, 17.36, 17.73, 18.18, 18.55, 19.03), (19.2, 19.61, 20.01, 20.46, 20.98, 21.24, 21.54, 22.01, 23.1), (23.95, 24.36, 24.73, 25.2, 25.55, 25.95, 26.42, 27.06, 27.81, 30.6), (33.2, 33.6, 34.05, 34.7)]
def bob(t, k=2): return abs(np.sin(np.pi * (t - B0) / (BEAT * k)))
def sing(t): return any(a - .03 <= t < b - .13 for L in WORDS for a, b in zip(L, L[1:]))
def pulse(t, t0, w): return max(0., 1 - abs(t - t0) / w)

class MV(Film):
    NB = 24; CO = (-2.62, -2.05)
    def __init__(s):
        world(); s.L, s.bg = lights(); s.cam = camera(); s.b = Puppet('gau'); s.r = Puppet('tho')
        s.br = empty('bong'); s.bl = ball('cuon', s.R, .03, RED, s.br); s.bl.rotation_mode = 'QUATERNION'; s.bl.location = (0, 0, s.R)
        g = np.random.default_rng(3); p = pompom('bt', .062, SNOW * 1.08, 520, .0042); s.fl = []
        # bông tuyết móc sáu cánh
        from canh import sweep, mesh_obj, wool; V, F, m = [], [], 0; shine(p, .22, 'tuyetroi')
        for a in np.arange(6) * pi / 3:
            d, e = np.array([np.cos(a), 0, np.sin(a)]), np.array([-np.sin(a), 0, np.cos(a)]); w = np.linspace(0, 1, 9)[:, None]; L = [w * d * .135]
            for r in (.055, .092):
                for sg in (-1, 1): L.append(d * r + w * (d * .6 + e * sg) * (.046 if r < .06 else .032))
            for P in L: v, q = sweep(P + 0., .0075, (0, -1, 0), plies=2, sides=5); V.append(v); F.append(q + m); m += len(v)
        fk = mesh_obj('hoatuyet', np.concatenate(V), np.concatenate(F), np.tile(SNOW * 1.1, (m, 1)), wool()); shine(fk, .22, 'tuyetroi'); fk.location = (0, 0, -90)
        while len(s.fl) < 170:
            x, y = g.uniform(-9, 9), g.uniform(-5.5, 8); o = p if not s.fl else link('bt', (fk if len(s.fl) % 5 < 3 else p).data); o.scale = (g.uniform(.65, 1.2) if len(s.fl) % 5 < 3 else g.uniform(.3, .75),) * 3; s.fl.append((o, x, y, g.uniform(0, 7.5), g.uniform(.42, .8), g.uniform(0, 6)))
        s.puffs = [link('bui', p.data) for _ in range(44)]; q = pompom('khoi', .2, SNOW * .95, 1500, .009); s.smoke = [q] + [link('khoi', q.data) for _ in range(5)]; s.st = []; s.np = 0
        # mây trong khe núi
        s.fog = []; pr = [revolve('suong', ell(.62, .36), .125, SNOW * c, .8, empty('sg', None, (0, 0, -50)), T_LO, 6) for c in ([.80, .88, 1.0], [.90, .95, 1.03])]
        for i in range(46):
            e = empty('sg'); o = pr[i % 2]
            for q in [o] + list(o.children): c = link('sg', q.data, e)
            y = -8 + 16.5 * i / 46; s.fog.append((e, g.uniform(-1.15, 1.15), y, -1.75 + g.uniform(-.3, .25), g.uniform(.75, 1.25), g.uniform(0, 6))); e.rotation_euler = (0, 0, g.uniform(0, 6)); e.scale = (s.fog[-1][4],) * 3
        # đám mây với không tới
        s.cloud = empty('may_cao')
        for dx, dz, r in ((-.62, -.05, .36), (0, .09, .52), (.62, -.03, .38)): revolve('mc', ell(r * 1.1, r), .085, SNOW * .98, .7, empty('mc', s.cloud, (dx, 0, dz)), T_MID, 12)
        # cầu len: từng hàng một
        s.deck = []; w = np.linspace(-.40, .40, 8); sw = w[1] - w[0]
        for i in range(s.NB):
            P = np.stack([np.full(8, s.bx(i)), -.2 + w, np.full(8, s.bz(i)) + .02 * np.abs(w / .4) ** 3], 1); c = np.tile(RED if (i // 4) % 2 == 0 else CREAM, (8, 1)); sl = s.bz(i + .5) - s.bz(i - .5)
            s.deck.append(stitches('cau', P, np.tile([0, -1., 0], (8, 1)), np.tile([.085, 0, sl], (8, 1)), sw, .085, c, None, T_HI, 14))
        # ngọn cỏ ven đường
        s.co = empty('co', None, (*s.CO, float(gz(*s.CO)) - .04)); s.la = []
        for k, (h, b, a) in enumerate(((.68, .16, 0), (.46, -.17, 2.2), (.36, .24, 4.0), (.24, -.22, 1.2), (.52, .03, 5.2))):
            e = empty('la', s.co); w = np.linspace(0, 1, 40); s.la.append(e); G = np.array([.20, .46, .13]) * (1 + .12 * k)
            yarn('co', np.stack([b * w ** 2 + .03 * np.cos(a) * (1 - w), .03 * np.sin(a) + 0 * w, h * w], 1), .034 * (1 - .15 * k), G, (0, -1, 0), e, fuzz=420)
        # tuyết bão
        s.bao = [(link('bt', p.data), g.uniform(0, 12), g.uniform(-2.6, 4.5), g.uniform(-.6, 4.6), g.uniform(7, 12), g.uniform(.5, 1.15)) for _ in range(230)]
        # đèn lồng len
        s.lamp = []
        for sg in (-1, 1):
            e = empty('den', None, (sg * 3.05, -.75, float(gz(sg * 3.05, -.75)) + .30)); G = revolve('den', ell(.17, .21), .055, [1., .55, .13], 1, e, T_MID, 8); shine(G, 1.0, 'den')
            for z in (-.21, .21): revolve('nap', [(1e-3, z - .035), (.10, z - .035), (.10, z + .035), (1e-3, z + .035)], .05, BEAR * .45, 1, e, T_MID, 6)
            a = np.linspace(0, pi, 16); yarn('quai', np.stack([.09 * np.cos(a), 0 * a, .24 + .12 * np.sin(a)], 1), .014, BEAR * .4, (0, -1, 0), e, fuzz=60)
            l = bpy.data.lights.new('den', 'POINT'); l.color = (1, .55, .20); l.shadow_soft_size = .2; o = link('denL', l, e); o.location = (-sg * .28, -.42, .35); s.lamp.append(l)
    def bx(s, i): return -E_ - .08 + i * .085
    def bz(s, i): return .045 + float(gz(-1.8, -.2)) - .16 * (np.clip(i, 0, 40) / 24) ** 2
    def floor(s, x):
        """Độ cao mặt cầu so với mặt tuyết."""
        i = (x + E_ + .08) / .085; return (s.bz(i) + .06 - float(gz(x, -.2))) if i > 0 else 0
    def bridge(s, n):
        for i, o in enumerate(s.deck):
            for q in [o] + list(o.children): q.hide_render = bool(i >= n)
    def hand(s, b, i):
        bpy.context.view_layer.update(); return np.array(b.arms[i].matrix_world @ Vector((0, -.05, -.47)))
    def string(s, p, q, sag=.3, vib=0., t=0., r=.021, u=(0, 1)):
        w = np.linspace(u[0], u[1], 90); P = p + (q - p) * w[:, None]; P[:, 2] += -4 * sag * w * (1 - w) + vib * np.sin(pi * w * 3) * np.sin(t * 60); s.strand(P, r, (0, -1, .2)); return P
    def loop(s, b, t=0.):
        """Mẩu sợi còn lại ôm trong lòng."""
        bpy.context.view_layer.update(); M = b.body.matrix_world; a = np.linspace(0, 5.4 * pi, 150); r = .10 + .035 * np.sin(a * .37)
        P = np.stack([r * np.cos(a) * 1.25, -.60 + .035 * np.sin(a * 1.3), .36 + r * np.sin(a)], 1); s.strand(np.array([M @ Vector(p) for p in P]), .021, (0, -1, 0))
    def tear(s, b, q, sg=-1):
        if not 0 < q < 1: return
        k = b.H[0] / .68; x, z = sg * (.285 * k + .05 * q), -.03 - .25 * q; y = -b.H[1] * np.sqrt(max(1 - (x / b.H[0]) ** 2 - (z / b.H[2]) ** 2, .05)) - .045
        b.tear.location = (x, y, z); b.tear.scale = np.array([.8, .6, 1.25]) * min(1, q * 5) * 1.1; b.tear.hide_render = False

    def frame(s, f):
        t = f / FPS; s.clear(); n, t0 = [c for c in CUTS if c[1] <= t + 1e-6][-1]; night = t > 31.05
        Tf = t if t < 31.05 else 31.05 + max(0, t - 33.6) * .7                     # tuyết đứng yên khi sợi tơ đứt
        for o, x, y, z0, v, ph in s.fl:
            z = (z0 - v * Tf) % 7.5; X = x + .22 * np.sin(Tf * 1.1 + ph); gap = abs(X) < 1.6; o.location = (X, y, float(gz(x, y)) + z - .05 - 1.6 * gap); o.rotation_euler = (.5 * np.sin(Tf + ph), ph + Tf * .5, .7 * np.sin(Tf * .6 + ph))
            hx = {'k': -2.2, 'l': 2.2, 'd': 0, 'g': .4, 'e': 2.2, 'i': 0}.get(n); o.hide_render = bool((n == 'h' and y < 3.5) or y < 1 and ((abs(abs(X) - 2.2) < 1.3) if hx is None else abs(X - hx) < 1.9))
        for i, o in enumerate(s.smoke):
            q = (Tf * .28 + i / 6) % 1; hx, hy = canh.HOUSE; o.location = (hx + .62 + .5 * q + .12 * np.sin(q * 9), hy + .1, float(gz(hx, hy)) + 2.25 + 2.3 * q); o.scale = ((.35 + 1.0 * q) * (1 - q ** 5),) * 3
        for e, x, y, z, k, ph in s.fog: e.location = (x + .12 * np.sin(Tf * .5 + ph), y + .1 * np.sin(Tf * .4 + ph * 2), z + .06 * np.sin(Tf * .8 + ph))
        s.cloud.location = (0, 0, -60); sw = np.sin(np.pi * (t - B0) / (2 * BEAT))
        for k, e in enumerate(s.la): e.rotation_euler = (0, .13 * sw + .05 * np.sin(t * 5 + k * 2) + (-.5 * K(t, (19.5, 0), (20.4, 1)) if n == 'g' else 0), 0); e.scale = (1, 1, 1 + (.35 * K(t, (12.9, 0), (14.6, 1), (15.2, 1), (15.8, 0)) if n == 'd' and k == 0 else 0))
        s.co.location.z = -50 if n in 'khl' else float(gz(*s.CO)) - .04
        W = K(t, (19.2, 0), (20.2, 1)) if n == 'g' else 0
        for i, (o, x, y, z, v, k) in enumerate(s.bao): o.hide_render = bool(n != 'g' or i > 230 * W); o.location = ((x - v * t) % 12 - 6 - .8, y, z + .22 * np.sin(t * 4 + i) + .02 * ((x - v * t) % 12)); o.scale = (1.5 * k, .55 * k, .55 * k); o.rotation_euler = (0, .16, 0)
        for l in s.lamp: l.energy = 0 if not night else 46 * K(t, (31.6, 0), (33.0, 1)) * (1 + .05 * np.sin(t * 13) + .03 * np.sin(t * 31))
        power('den', .12 if not night else K(t, (31.6, .12), (33, 1.5)))
        s.vis(False); s.bridge(0); s.b.show(); s.r.show(); getattr(s, 'c_' + n)(t, t - t0, f)
        if n != 'i':                                          # tuyết không che mặt
            bpy.context.view_layer.update(); c = np.array(s.cam.location)
            for b in (s.b, s.r):
                h = np.array(b.hc.matrix_world.translation); d = h - c; L = np.linalg.norm(d); d /= L
                for q in (s.bao if n == 'g' else []) + s.fl:
                    v = np.array(q[0].location) - c; k = v @ d
                    if 0 < k < L + .3 and np.linalg.norm(v - k * d) < (.80 * b.k + .12) * k / L: q[0].hide_render = True

    BX, RX, Y0 = -2.42, 2.36, -.2
    def nau(s, f, **k): s.pose(s.b, f, **{**dict(x=s.BX, y=s.Y0), **k})
    def tho(s, f, **k): s.pose(s.r, f, **{**dict(x=s.RX, y=s.Y0), **k})

    # Câu 1: yêu nhau, nhìn nhau qua sợi tơ hồng
    def c_a(s, t, u, f):
        mood(s.L, s.bg, 'am'); b = bob(t); sw = np.sin(np.pi * (t - B0) / (2 * BEAT)); wv = K(t, (.3, 0), (.8, 1), (2.4, 1), (3.0, 0))
        s.b.show('happy' if 1.0 < t < 2.3 else 'shut' if s.blink(t, 3.2) else 'open', 'o' if sing(t) else 'smile', 64); s.r.show('happy' if t > 2.4 else 'shut' if s.blink(t, .7) else 'open', 'smile')
        s.nau(f, z=.05 * b, sq=1 + .03 * (b - .5), rz=.42, look=(-.03, .08 * sw, .35), side=.05 * sw, L=(.15 + 1.5 * wv, .1 + .1 * wv), R=(.5, .55), brow=(.16, .05), swing=.08 * sw)
        s.tho(f, z=.05 * b, sq=1 + .03 * (b - .5), rz=-.42, look=(-.10, -.08 * sw, -.35), side=-.05 * sw, L=(.5, .6), R=(.2 + 1.5 * K(t, (1.9, 0), (2.3, 1)) + .3 * np.sin(t * 12) * (t > 2.3), .1), brow=(.16, .05), ear=.05 + .1 * b)
        s.string(s.hand(s.b, 1), s.hand(s.r, 0), .22 + .05 * b); aim(s.cam, (K(u, (0, -.5), (5.2, .1)), K(u, (0, -6.3), (5.2, -6.9)), 1.0), (0, 0, 1.95), 28.5, 1.8, (-1.6, -.5, 1.4))
    # ...nhưng không thể nào bước qua: máy lùi lên cao, lộ ra khe núi
    def c_b(s, t, u, f):
        ts, t = t, t - 1.4; u *= 1.3                        # ts: giờ nhạc, t: giờ diễn
        mood(s.L, s.bg, 'am', 'lanh', K(t, (4, 0), (7.5, 1))); x = K(t, (4.6, s.BX), (5.0, -2.25), (5.5, -2.25), (5.9, -2.05), (6.9, -2.05), (7.3, -2.4)); lean = K(t, (6.1, 0), (6.45, .20), (6.75, .20), (7.1, -.14), (7.7, 0)); z = hop(t, 4.6, .4, .1)[0] + hop(t, 5.5, .4, .1)[0] + hop(t, 6.85, .42, .16)[0]
        s.puff(t, 6.35, (-1.75, -.35, .0), 12, .9, (1.1, -.2, .1), 3, .75); al = K(t, (6.3, 0), (6.6, 1))
        s.b.show('shut' if s.blink(t, 5.2) else 'open', 'o' if sing(ts) or 6.3 < t < 7.2 else 'sad' if t > 7.2 else 'smile', 64); s.r.show('shut' if s.blink(t, 4.7, 7.6) else 'open', 'o' if 6.3 < t < 7.3 else 'sad' if t > 7.3 else 'smile')
        s.nau(f, x=x, z=z, rz=.62, lean=lean, look=(K(t, (5.4, 0), (6, .42), (7.2, .3), (7.8, -.02)), 0, .3), L=(.2 + 1.2 * al * (t < 7.4), .2), R=(.5 + .8 * al * (t < 7.4), .5), brow=(.16 + .26 * al, .04), swing=.1 * np.sin(t * 7))
        s.tho(f, rz=-.55, z=hop(t, 6.4, .3, .1)[0], look=(K(t, (6.2, -.1), (6.6, .1)), 0, -.3), L=(.5, .7 + .5 * al), R=(.2, .3 + .7 * al), brow=(.16 + .3 * al, .04), ear=.08 + .5 * al)
        s.string(s.hand(s.b, 1), s.hand(s.r, 0), .30 + .06 * np.sin(t * 3)); aim(s.cam, (K(u, (0, .1), (4.8, .9)), K(u, (0, -6.9), (3.6, -9.6), (4.8, -9.9)), K(u, (0, 1.6), (3.6, 5.6), (4.8, 5.9))), (0, K(u, (0, 0), (3.6, .55)), K(u, (0, 1.6), (3.6, .45))), 36, 2.4, (0, -.2, 1))
    # Câu 2: ngỡ chỉ là một đoạn đường: tháo khăn đan cầu, bước đi theo nhịp
    def c_c(s, t, u, f):
        mood(s.L, s.bg, 'lanh', 'am', K(u, (0, .3), (1.5, .75))); n = int(np.clip(K(u, (1.0, 0), (3.5, s.NB)), 0, s.NB)); x = min(K(u, (1.5, s.BX), (3.85, -.2)), max(s.bx(n) - .42, s.BX)); ph = np.pi * (t - B0) / BEAT; w = K(u, (1.4, 0), (1.7, 1)); sc = int(K(u, (1.0, 64), (3.5, 22)))
        s.b.show('open' if not s.blink(t, 9.6) else 'shut', 'o' if sing(t) else 'smile', max(sc, 1)); s.r.show('open', 'o' if u < 3 else 'smile'); g = K(u, (.9, 1), (1.4, 0))
        s.nau(f, x=x, z=s.floor(x) + .07 * abs(np.sin(ph)) * w, rz=.95 * w + (.2 + .3 * (1 - g)) * (1 - w), side=.07 * np.sin(ph) * w, look=(.10 + .22 * g, -.05 * np.sin(ph), -.12 * (1 - g) - .25 * g), L=(.3, .3 + .45 * np.sin(ph) * w), R=(.35, .5 - .45 * np.sin(ph) * w), brow=(.12, .06), swing=.12 * np.sin(ph))
        for l, k in zip(s.b.legs, (1, -1)): l.rotation_euler = (-.55 * k * np.sin(ph) * w, 0, 0)
        s.tho(f, rz=-.7, z=.05 * bob(t), look=(-.08, 0, -.15), L=(.5, .9), R=(.4, .8), brow=(.2, .06), ear=.12 + .1 * bob(t)); s.bridge(n)
        if n > 0: ex, h = s.bx(n) + .30, .10 * abs(np.sin(ph * 2)); s.ballat((ex, -.2, s.bz(n) + .02 + h), .55, 1 + .1 * np.cos(ph * 4), ((0, 1, 0), ex * 4)); s.string(s.hand(s.b, 1), np.array([ex, -.2, s.bz(n) + .25 + h]), .16, r=.024)
        m = K(u, (.9, 0), (1.6, 1)); fc = np.array([*s.CO, .4]) * (1 - m) + np.array([x, -.6, 1.2]) * m
        aim(s.cam, (K(u, (0, -3.0), (.8, -2.95), (3.9, .2)), K(u, (0, -3.65), (.8, -3.8), (3.9, -6.9)), K(u, (0, .42), (.8, .48), (3.9, 2.4))), (K(u, (0, -2.5), (.8, -2.45), (3.9, .15)), K(u, (0, -1.6), (3.9, -.1)), K(u, (0, .46), (.8, .52), (1.7, .9), (3.9, .95))), 36, K(u, (0, .9), (1.5, 1.8)), tuple(fc))
    # ...làm sao với tới được mây
    def c_d(s, t, u, f):
        mood(s.L, s.bg, 'am', 'lanh', .3 * K(u, (1, 0), (3.4, 1))); J = ((.55, .5, .42), (1.32, .52, .62)); z = sum(hop(u, *j)[0] for j in J); sq = np.prod([hop(u, a, w, 1)[1] for a, w, _ in J]); up = K(u, (.2, 0), (.6, 1), (2.05, 1), (2.6, .1)); x = -.2
        s.cloud.location = (K(u, (0, -.35), (1.4, .1), (3.0, 1.5)), -.45, 3.42 + K(u, (0, 0), (.5, .0), (.9, .28), (1.35, .28), (1.95, .85), (3.0, 1.3)) + .05 * np.sin(u * 3)); s.bridge(s.NB)
        s.b.show('shut' if s.blink(t, 14.7) else 'open', 'o' if sing(t) and u < 2.75 else 'sad' if u > 2.1 else 'smile', 22); s.r.show('open', 'smile')
        s.nau(f, x=x, z=s.floor(x) + z, sq=sq, rz=.25, look=(K(u, (0, -.2), (.6, -.55), (2.1, -.55), (2.8, .22)), .06 * np.sin(u * 4), .12), L=(.3 + 1.45 * up, .3), R=(.3 + 1.55 * up + .15 * np.sin(u * 14) * up, .25), leg=min(z, .4), brow=(.2 + .2 * (u > 2.1), .06), side=.06 * np.sin(u * 3))
        s.tho(f, rz=-.7, look=(-.35 * up, 0, -.1), L=(.4, .9), R=(.4, .8), brow=(.25, .05), ear=.2)
        aim(s.cam, (K(u, (0, -.6), (3.0, -.2)), -5.6, K(u, (0, 1.0), (3.0, 1.35))), (K(u, (0, .1), (3.0, .35)), 0, K(u, (0, 2.15), (2.0, 2.4), (3.0, 2.1))), 28, 1.8, (-.2, -.6, 1.7))
    # Câu 3: lời giã từ của Thỏ
    def c_e(s, t, u, f):
        mood(s.L, s.bg, 'lanh', 'am', .15); wv = K(u, (1.5, 0), (1.9, 1), (2.9, 1), (3.3, 0)); s.b.show('open', 'sad', 22); s.bridge(s.NB); s.nau(f, x=-.2, z=s.floor(-.2), rz=1.0, look=(0, 0, 0), L=(.2, .3), R=(.4, .9), brow=(.4, .02))
        sh = .10 * np.sin(np.pi * (t - B0) / BEAT) * K(u, (.5, 0), (.7, 1), (1.4, 1), (1.6, 0)); s.r.show('shut' if s.blink(t, 16.0) or 1.0 < u < 1.35 or u > 3.2 else 'open', 'o' if sing(t) and u < 1.3 else 'sad')
        s.tho(f, rz=-.35, look=(K(u, (0, .05), (.6, .22), (1.5, .02), (2.9, .05), (3.4, .3)), .06, -.18 + 2.4 * sh), L=(.25, .4), R=(.15 + 1.35 * wv + .28 * np.sin(u * 9) * wv, .15), brow=(.48, .02), ear=K(u, (0, .45), (1.5, .8)), lean=.03, sq=1 + .01 * np.sin(u * 4)); s.tear(s.r, (u - 1.5) / 1.9)
        aim(s.cam, (K(u, (0, 1.7), (3.6, 2.05)), K(u, (0, -4.5), (3.6, -3.9)), 1.35), (K(u, (0, 2.05), (3.6, 2.2)), 0, 1.10), 48, 1.4, (2.3, -.7, 1.2))
    # ...cầu thiếu một đoạn, khăn đã hết len
    def c_g(s, t, u, f):
        mood(s.L, s.bg, 'lanh', 'dem', .42 * K(u, (0, 0), (1.2, 1))); n = int(K(u, (0, s.NB), (.9, s.NB), (2.75, 0))); s.bridge(n); x = K(u, (0, -.2), (.45, -.05), (.95, -.05), (2.45, -1.8), (2.85, -2.45)); ph = np.pi * (t - B0) / BEAT * 2; run = K(u, (.9, 0), (1.05, 1), (2.4, 1), (2.6, 0)); jp = hop(u, 2.4, .48, .42); fall = K(u, (2.82, 0), (3.05, 1)); rc = K(u, (.05, 0), (.4, 1), (.75, 1), (.95, 0)); hg = K(u, (3.1, 0), (3.6, 1)); W = K(u, (.1, 0), (1.1, 1)); sh = s.shiver(f, .012) * W
        if u < 2.4 and n > 0: x = min(x, s.bx(n) - .12)
        s.puff(t, 19.08 + 2.88, (-2.5, -.2, .15), 18, 1.4, (-.6, -.2, .8), 77)
        s.b.show('shut' if 2.88 < u < 3.05 or u > 3.65 else 'open', 'o' if sing(t) else 'sad', int(K(u, (.3, 22), (2.5, 0)))); s.r.show('shut' if s.blink(t, 20.6, 22.4) else 'open', 'o' if 1 < u < 2.9 else 'sad')
        s.nau(f, x=x, z=(s.floor(x) if u < 2.45 else 0) + .09 * abs(np.sin(ph)) * run + jp[0], sq=jp[1], rz=K(u, (0, .95), (.9, .95), (1.1, -.95), (2.45, -.95), (2.85, .4)), side=.08 * np.sin(ph) * run - .07 * W + sh, sit=fall, lean=.14 * rc + .05 * hg, look=(-.05 + .42 * hg, sh, .1 * fall), swing=-.5 * W,
              L=(.3 + 1.0 * run - .62 * hg, .3 + 1.0 * rc + .5 * np.sin(ph) * run + .75 * hg), R=(.2 + 1.1 * run - .55 * hg, .4 + 1.15 * rc - .5 * np.sin(ph) * run + .65 * hg), brow=(.45, .03))
        if run > .2:
            for l, k in zip(s.b.legs, (1, -1)): l.rotation_euler = (-.75 * k * np.sin(ph) * run, 0, 0)
        s.tho(f, x=2.14 + .12 * W, rz=-.95, lean=.10 * rc, side=.10 * W + sh, look=(-.05 + .12 * W, 0, 0), L=(.3, .5 + .9 * max(rc, W * .9)), R=(.3, .4 + .9 * max(rc, W * .7)), brow=(.48, .04), ear=.45 + .25 * W + .06 * np.sin(t * 17) * W, swing=-.3 * W)
        if 0 < n < s.NB: q = np.linspace(0, 1, 60); e = np.array([s.bx(n), -.2, s.bz(n) + .04]); s.strand(np.stack([e[0] - .9 * W * q ** 1.5 + .22 * np.sin(q * 7 - u * 14) * q, e[1] - .5 * q, e[2] - .5 * q + .35 * np.sin(q * 5 + u * 12) * q], 1), .024, (0, -1, 0))
        aim(s.cam, (K(u, (0, .7), (2.5, -.8), (4.4, -1.75)) + sh, K(u, (0, -6.4), (1.3, -7.6), (2.5, -7.3), (4.4, -4.9)), K(u, (0, 1.9), (1.3, 2.9), (2.5, 2.7), (4.4, 1.5))), (K(u, (0, .9), (1.3, .15), (2.5, -.9), (4.4, -2.3)), 0, K(u, (0, .98), (1.3, .8), (4.4, .98))), 38, 1.9, (x, -.5, 1.1))
    # Câu 4: cầu tuột từng hàng, Nâu chạy lùi lại rồi ngã xuống bên bờ
    def c_h(s, t, u, f):
        """Giấc mơ: gặp nhau trên mây, muốn gọi mà không dám."""
        mood(s.L, s.bg, 'dem', 'am', .5 * K(u, (0, .6), (1.4, 1), (3.5, .5))); s.bridge(0); H = 4.1; dr = K(u, (1.75, 0), (3.58, 1.25)); g = np.random.default_rng(8)
        for i, (e, *_) in enumerate(s.fog):
            a, r = i * 2.4, np.sqrt((i + .5) / 46); x = 1.95 * r * np.cos(a); e.location = (x + (dr if x > 0 else -.25 * dr), -.05 + .85 * r * np.sin(a), H - .44 - .18 * r + g.uniform(-.05, .05) + .02 * np.sin(t * 2 + i))
        bx, rx = -.72 - .25 * dr, .70 + dr; up = lambda x: H - float(gz(x, -.2)) + .03 * np.sin(u * 2.2); rc = K(u, (1.9, 0), (2.4, 1), (3.0, 1), (3.35, .0)); cv = K(u, (3.0, 0), (3.35, 1)); hp = K(u, (.2, 0), (.6, 1), (1.7, 1), (2.0, 0))
        s.b.show('happy' if .5 < u < 1.4 else 'shut' if s.blink(t, 25.1) or u > 3.3 else 'open', 'o' if sing(t) and u < 3.05 else 'smile' if u < 1.8 else 'sad'); s.r.show('happy' if .6 < u < 1.7 else 'open' if not s.blink(t, 25.6) else 'shut', 'smile' if u < 2.4 else 'sad')
        s.nau(f, x=bx, z=up(bx) + .04 * bob(t) * hp, rz=.75, lean=.16 * rc, look=(-.05 + .28 * cv, .05 * hp, .1), L=(.2, .3 + .85 * hp + 1.1 * rc + .75 * cv), R=(.25 - .5 * cv, .4 + .75 * hp + 1.15 * rc + 1.35 * cv), brow=(.14 + .32 * K(u, (1.8, 0), (2.2, 1)), .05))
        s.tho(f, x=rx, z=up(rx) + .04 * bob(t) * hp, rz=-.75 + .35 * min(dr, 1), look=(-.08, -.05 * hp, -.15 * min(dr, 1)), L=(.25, .4 + .75 * hp + .5 * rc), R=(.2, .3 + .85 * hp), brow=(.16 + .3 * K(u, (2.2, 0), (2.6, 1)), .05), ear=.06 + .5 * K(u, (2.1, 0), (2.9, 1)))
        s.string(s.hand(s.b, 1), s.hand(s.r, 0), .16 * (1 - min(dr, 1)) + .04)
        aim(s.cam, (K(u, (0, -.15), (3.6, .25)), K(u, (0, -5.4), (1.6, -5.0), (3.6, -5.9)), H + .95), (K(u, (0, 0), (3.6, .22)), 0, H + .80), 31, 1.7, (0, -.5, H + .9))
    # ...sợi tơ căng rồi tước từng tao
    BRK = (28.47, 29.77, 31.05)
    def c_i(s, t, u, f):
        mood(s.L, s.bg, 'lanh', 'dem', .25 * K(u, (1, 0), (3.9, 1))); pull = K(u, (0, .1), (3.8, 1)); s.b.show('shut' if s.blink(t, 28.0, 29.8) else 'open', 'o' if sing(t) else 'sad'); s.r.show('shut' if s.blink(t, 28.7) else 'open', 'sad')
        s.nau(f, rz=.75, lean=-.05 - .1 * pull, look=(.0, 0, .1), L=(.2, .8), R=(.25, 1.35), brow=(.45, .03)); s.tho(f, rz=-.75, lean=-.05 - .1 * pull, look=(-.06, 0, -.1), L=(.25, 1.35), R=(.2, .8), brow=(.5, .03), ear=.6)
        p, q = s.hand(s.b, 1), s.hand(s.r, 0); vib = .006 + .02 * max(pulse(t, b, .3) if t > b else 0 for b in s.BRK); sag = .28 * (1 - pull) ** 2 + .01; w = np.linspace(0, 1, 500); P = p + (q - p) * w[:, None]; P[:, 2] += -4 * sag * w * (1 - w) + vib * np.sin(pi * w * 3) * np.sin(t * 60)
        op = K(u, (.3, 0), (3.6, 1))
        for i in range(3):
            loose = t > s.BRK[i]; env = np.exp(-((w - .5) / (.035 + .05 * op)) ** 2); a = w * 210 + i * 2 * pi / 3; rr = .0105 + .045 * op * env * (1.3 if loose else .55); Q = P + np.stack([0 * w, rr * np.cos(a * (1 - .55 * env * op)), rr * np.sin(a * (1 - .55 * env * op))], 1)
            if not loose: s.strand(Q, .0125, (0, -1, .2)); continue
            c = K(t, (s.BRK[i], .004), (s.BRK[i] + .5, .05 + .02 * i))
            for m, sg in ((w < .5 - c, 1), (w > .5 + c, -1)):
                D = Q[m].copy(); dd = np.clip(1 - np.abs(w[m] - .5 + sg * c) / .06, 0, 1) ** 2; D[:, 2] += (.10 * np.sin(i * 2 + 1) - .05) * dd; D[:, 1] -= .06 * dd; s.strand(D, .0125, (0, -1, .2))
        aim(s.cam, (K(u, (0, -.5), (3.9, .12)), K(u, (0, -6.6), (2.4, -3.3), (3.9, -2.5)), K(u, (0, 1.6), (3.9, 1.15))), (0, -.4, K(u, (0, 1.1), (2.4, .93), (3.9, .93))), 42, K(u, (0, 1.6), (3, .8)), (0, float(P[250][1]), float(P[250][2])))
    # Lặng: sợi tơ đứt, tuyết đứng yên giữa không trung
    def drape(s, h, o, sg, q, slip=0.):
        """Sợi từ tay rơi dần, vắt qua mép vực. q: 0 căng ngang .. 1 buông."""
        L = np.linalg.norm(o - h) / 2; w = np.linspace(0, 1, 120) * L + slip; g0 = float(gz(sg * 1.9, -.4)) + .11; edge = sg * -1; xe = sg * (E_ - .10)
        A = h + (o - h) * (w / (2 * L) * .97)[:, None]; d1 = np.hypot(xe - h[0], h[2] - g0 - .05)
        x = np.where(w < d1, h[0] + (xe - h[0]) * w / d1, xe + edge * .10 * np.minimum((w - d1) * 4, 1)); z = np.where(w < d1, h[2] + (g0 + .05 - h[2]) * (w / d1) ** .8, g0 + .05 - (w - d1)); C = np.stack([x, h[1] - .25 * np.minimum(w, 1), z], 1)
        e = np.clip(q * 1.6 - .6 * (1 - w / L), 0, 1)[:, None]; e = e * e * (3 - 2 * e); return A * (1 - e) + C * e + np.stack([0 * w, 0 * w, .25 * np.sin(pi * e[:, 0]) * w / L], 1)
    def c_j(s, t, u, f):
        mood(s.L, s.bg, 'lanh', 'dem', K(u, (0, .25), (2.0, 1))); rec = float(np.exp(-u * 5)); s.b.show('open' if u < 1.5 else 'shut', 'o' if u < .9 else 'sad'); s.r.show('open' if u < 1.7 else 'shut', 'o' if u < .9 else 'sad')
        hd = K(u, (.9, 0), (2, 1)); s.nau(f, rz=.6, lean=-.18 * rec + .06 * hd, look=(.0 + .35 * hd, 0, .1), L=(.15, .8 - .5 * hd), R=(.2, 1.3 - .6 * hd), brow=(.45, .03), jit=.3); s.tho(f, rz=-.6, lean=-.18 * rec + .06 * hd, look=(.0 + .35 * hd, 0, -.1), L=(.2, 1.3 - .6 * hd), R=(.15, .8 - .5 * hd), brow=(.5, .03), ear=.6 + .35 * hd, jit=.3)
        p, q = s.hand(s.b, 1), s.hand(s.r, 0)
        for h, o, sg in ((p, q, -1), (q, p, 1)): s.strand(s.drape(h, o, sg, K(u, (.05, 0), (1.5, 1))), .021, (0, -1, .2))
        aim(s.cam, (0, K(u, (0, -8.6), (2.25, -9.3)), K(u, (0, 3.2), (2.25, 3.6))), (0, 0, .8), 38, 2.2, (-2, -.4, 1.2))
    # Đêm: Nâu ngồi bên bờ vực, ôm mẩu tơ, khẽ nói
    def c_k(s, t, u, f):
        mood(s.L, s.bg, 'dem'); say = any(a < t < a + .3 for a in (33.2, 33.6, 34.1)); s.b.show('shut' if s.blink(t, 33.3, 35.3) or 36.3 < t < 37.3 else 'open', 'o' if say else 'sad'); s.r.show('shut', 'sad')
        hg = K(t, (35.8, 0), (36.5, 1)); s.nau(f, x=-2.25, sit=1, rz=.22, look=(K(t, (33.3, .02), (35.2, .0), (35.9, .38), (37.2, .30), (38, .04)), .05 + .08 * hg, K(t, (33.3, .42), (35.2, .42), (35.9, .05), (37.3, .05), (38, .3))), L=(-.30 - .05 * hg, .95 + .12 * hg), R=(-.32 - .05 * hg, .92 + .12 * hg), brow=(.42, .03), lean=.03 + .05 * hg, sq=1 + .015 * np.sin(u * 2.4))
        s.tho(f, x=2.2, sit=1, rz=-.3, look=(.35, 0, 0), L=(-.3, .9), R=(-.3, .9), ear=.9); s.loop(s.b); s.tear(s.b, (t - 35.6) / 1.7, 1)
        aim(s.cam, (K(u, (0, -1.5), (5, -1.85)), K(u, (0, -5.0), (5, -4.2)), 1.45), (-2.18, 0, K(u, (0, 1.12), (5, 1.18))), 44, 1.3, (-2.25, -.7, 1.3))
    # Thỏ ở bờ bên kia
    def c_l(s, t, u, f):
        mood(s.L, s.bg, 'dem'); s.b.show('shut', 'sad'); s.nau(f, x=-2.25, sit=1, rz=.3, look=(.3, 0, 0), L=(-.3, .95), R=(-.3, .95), brow=(.4, .03)); hg = K(t, (40.0, 0), (40.7, 1)); h = .004 * np.sin(t * 40) * (t < 41)
        s.r.show('shut' if s.blink(t, 39.2) or 40.3 < t < 41.6 else 'open', 'sad'); s.tho(f, x=2.2 + h, sit=1, rz=-.22, look=(K(t, (38.4, .22), (39.8, .1), (40.5, .36), (41.6, .3), (42.5, .05)), -.05 - .10 * hg, K(t, (38.4, -.05), (39.0, -.42), (40, -.42), (40.6, -.05), (42.4, -.25))), L=(-.30, .92 + .12 * hg), R=(-.32, .95 + .12 * hg), brow=(.5, .03), lean=.03 + .06 * hg, ear=K(t, (38.4, .95), (42, .8), (42.6, .7)), sq=1 + .015 * np.sin(u * 2.4))
        s.loop(s.r); s.tear(s.r, (t - 39.6) / 1.8); aim(s.cam, (K(u, (0, 1.5), (4.9, 1.85)), K(u, (0, -4.5), (4.9, -3.8)), 1.2), (2.16, 0, K(u, (0, .86), (4.9, .92))), 46, 1.2, (2.2, -.6, 1.0))
    # Toàn cảnh đêm, hai bờ
    def c_m(s, t, u, f):
        mood(s.L, s.bg, 'dem'); up = K(t, (45.6, 0), (46.6, 1)); s.b.show('shut' if s.blink(t, 44.2, 47.0) else 'open', 'sad'); s.r.show('shut' if s.blink(t, 44.9) else 'open', 'sad'); br = .012 * np.sin(u * 2.2)
        s.nau(f, x=-2.25, sit=1, rz=.4, look=(.22 - .6 * up, 0, .25), L=(-.3, .95), R=(-.32, .92), brow=(.38, .04), sq=1 + br); s.tho(f, x=2.2, sit=1, rz=-.4, look=(.22 - .6 * up, 0, -.25), L=(-.3, .92), R=(-.32, .95), brow=(.4, .04), ear=.75 - .4 * up, sq=1 - br); s.loop(s.b); s.loop(s.r)
        aim(s.cam, (K(u, (0, .5), (4.8, 0)), K(u, (0, -8.4), (4.8, -10.2)), K(u, (0, 3.6), (4.8, 2.6))), (0, 0, K(u, (0, .5), (4.8, 1.75))), 37, 1.9, (0, -.3, 1))
    # Nhạc dâng: hai đầu tơ tự bay lên tìm nhau, chỉ còn một chút mà không chạm được
    def tail(s, h, sg, k, t, gap=.15):
        """Đường tơ từ tay tới gần điểm giữa, vẽ tới phần k."""
        w = np.linspace(0, 1, 120) * k; e = np.array([sg * gap, -.1, 2.55 + .03 * np.sin(t * 5 + sg)]); c1 = h + [sg * .15, -.35, 1.25]; c2 = e + [sg * 1.25, 0, -.75]; W = w[:, None]; P = (1 - W) ** 3 * h + 3 * (1 - W) ** 2 * W * c1 + 3 * (1 - W) * W * W * c2 + W ** 3 * e
        P[:, 0] += .16 * np.sin(w * 9 - t * 3.2) * w * (1 - w) * 2; P[:, 2] += .10 * np.sin(w * 12 - t * 4) * w * (1 - w) * 2; return P
    FALL, LET = 56.0, 57.0
    def rise(s, t, k, gap=.15):
        p, q = s.hand(s.b, 1), s.hand(s.r, 0); fl = K(t, (s.FALL, 0), (s.LET, 1))
        if t > s.LET: p, q = s.h0                            # tơ đã rời tay: neo ở chỗ tay lúc thả
        for h, o, sg in ((p, q, -1), (q, p, 1)):
            P = s.tail(h, sg, k, min(t, s.FALL), gap)
            if fl > 0:
                w = np.linspace(0, 1, 120); e = np.clip(fl * 1.5 - .5 * (1 - w), 0, 1)[:, None] ** 1.6; P = P * (1 - e) + s.drape(h, o, sg, 1, 3.2 * max(0, t - s.LET - .1) ** 1.7) * e
            m = len(s.st); s.strand(P, .03, (0, -1, .1))
            if len(s.st) > m: shine(s.st[-1], (.42 + .2 * bob(t)) * (1 - K(t, (s.FALL - .1, 0), (s.FALL + .5, 1))), 'tim')
    def c_n(s, t, u, f):
        mood(s.L, s.bg, 'dem'); g = K(t, (48.3, 0), (53.6, .9)); st = K(t, (49.3, 0), (50.0, 1)); s.b.show('shut' if s.blink(t, 50.9) else 'open', 'o' if t < 51.4 else 'sad'); s.r.show('shut' if s.blink(t, 50.4) else 'open', 'o' if t < 51.8 else 'sad')
        s.nau(f, x=-2.25, sit=1 - st, z=.12 * np.sin(pi * st), rz=.45, look=(-.18 - .18 * g, .04 * np.sin(u * 2), .22), L=(.1, .5), R=(.35 + .75 * g, .85 + .2 * g), brow=(.40, .06)); s.tho(f, x=2.2, sit=1 - st, z=.12 * np.sin(pi * st), rz=-.45, look=(-.22 - .18 * g, -.04 * np.sin(u * 2), -.22), L=(.35 + .75 * g, .85 + .2 * g), R=(.1, .5), brow=(.44, .06), ear=K(t, (48.3, .7), (50.5, .3)))
        s.rise(t, max(g, .04)); aim(s.cam, (0, K(u, (0, -7.6), (5.2, -8.0)), K(u, (0, 1.5), (5.2, 1.8))), (0, 0, K(u, (0, 1.35), (5.2, 1.85))), 37, 1.9, (0, -.3, 1.5))
    # Tơ rơi xuống vực; hai bạn quay lưng đi về hai phía, đèn tắt dần
    h0 = None
    def c_o(s, t, u, f):
        if t > s.LET and s.h0 is None:                       # tính chỗ tay lúc thả, không phụ thuộc hình đã render trước
            s.c_o(s.LET, s.LET - 53.25, int(s.LET * FPS)); s.h0 = (s.hand(s.b, 1), s.hand(s.r, 0)); s.clear()
        mood(s.L, s.bg, 'dem'); k = K(t, (53.25, .86), (54.9, 1)); near = K(t, (54.6, 0), (55.5, 1)); d = K(t, (s.FALL, 0), (s.LET, 1)); tn = K(t, (57.25, 0), (57.95, 1)); wk = K(t, (57.75, 0), (60, 1)); wr = K(t, (57.95, 0), (60, .9)); st = K(t, (57.7, 0), (57.95, 1)); ph = np.pi * (t - B0) / BEAT
        off = K(t, (57.8, 1), (59.5, .0))
        for l in s.lamp: l.energy *= off
        power('den', 1.5 * off + .06); power('cuaso', 2.6 * K(t, (58.3, 1), (59.6, .1)))
        s.b.show('shut' if s.blink(t, 54.4) or 56.7 < t < 57.4 else 'open', 'o' if s.FALL < t < 56.5 else 'sad'); s.r.show('shut' if s.blink(t, 54.0) or 56.8 < t < 57.6 else 'open', 'o' if s.FALL < t < 56.5 else 'sad'); lf = 1.1 * (1 - d); tr = .02 * np.sin(t * 38) * near * (1 - d)
        s.nau(f, x=-2.25 - 1.35 * wk, y=-.2 + 1.0 * wk, z=.05 * abs(np.sin(ph)) * st, rz=.45 - 2.65 * tn, lean=.12 * near * (1 - d) + .06 * tn, look=(-.36 + .72 * d, tr, .22 * (1 - tn)), L=(.15, .4 - .2 * d), R=(.15 + lf * .85, .3 + .75 * (1 - d) + tr), brow=(.45, .04), side=.05 * np.sin(ph) * st)
        s.tho(f, x=2.2 + 1.3 * wr, y=-.2 + 1.0 * wr, z=.05 * abs(np.cos(ph)) * st, rz=-.45 + 2.65 * tn, lean=.12 * near * (1 - d) + .06 * tn, look=(-.40 + .76 * d, -tr, -.22 * (1 - tn)), L=(.15 + lf * .85, .3 + .75 * (1 - d) - tr), R=(.15, .4 - .2 * d), brow=(.48, .04), side=.05 * np.cos(ph) * st, ear=.3 + .65 * d)
        for b, a in ((s.b, np.sin(ph)), (s.r, np.cos(ph))):
            for l, m in zip(b.legs, (1, -1)): l.rotation_euler = (-.5 * m * a * st, 0, 0)
        if t < 58.3: s.rise(t, k, .15 - .07 * near)
        aim(s.cam, (0, K(u, (0, -8.0), (2.6, -7.2), (3.6, -7.6), (6.8, -11.2)), K(u, (0, 1.8), (2.6, 2.0), (6.8, 3.7))), (0, 0, K(u, (0, 1.85), (2.6, 1.95), (3.9, 1.35), (6.8, 1.0))), 37, 2.0, (0, -.1, 1.5))

if __name__ == '__main__':
    out, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); step, w, spp = [int(x) for x in (sys.argv[4:] + ['1', '1920', '2'][len(sys.argv) - 4:])]
    os.makedirs(out, exist_ok=True); S = None
    for f in range(a, min(b, TOTAL), step):
        fn = f'{out}/{f:04d}.png'
        if os.path.exists(fn): continue
        if S is None: setup(w, w * 9 // 16, spp); S = MV()
        S.frame(f); bpy.context.scene.render.filepath = fn; bpy.ops.render.render(write_still=True); print('OK', f, flush=True)

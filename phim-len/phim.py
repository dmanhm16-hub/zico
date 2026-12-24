"""CUỘN LEN ĐỎ - phim stop-motion len, 12 hình/giây.
Dùng: python phim.py <thư mục ra> <đầu> <cuối> [bước] [rộng] [spp]"""
import sys, os
from canh import *
from mathutils import Quaternion
from PIL import Image, ImageDraw, ImageFont
FPS = 12
SHOTS = [('title', 3.5), ('c1', 6), ('c2', 5.5), ('c3', 6), ('c4', 6), ('c5', 7), ('c6', 5), ('c7', 5), ('c8', 4.5), ('c9', 7.5), ('c10', 9), ('end', 3)]
TOTAL = round(sum(d for _, d in SHOTS) * FPS)

def K(t, *ks):
    """Nội suy mềm giữa các khoá (thời gian, giá trị)."""
    if t <= ks[0][0]: return ks[0][1]
    for (a, u), (b, v) in zip(ks, ks[1:]):
        if t <= b: return u + (v - u) * float(sm((t - a) / (b - a)))
    return ks[-1][1]
def hop(t, t0, d, h):
    """Nhảy parabol; trả về (độ cao, độ bẹp)."""
    x = (t - t0) / d
    if 0 <= x <= 1: return 4 * h * x * (1 - x), 1 + .10 * abs(1 - 2 * x)
    e = (t0 - t) if t < t0 else (t - t0 - d)
    return 0, 1 - .2 * max(0, 1 - e / .2) if e < .2 else 1

# ---------- thẻ chữ đan ----------
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
HEART = ['.##.##.', '#######', '#######', '.#####.', '..###..', '...#...']
TREE = ['...#...', '..###..', '...#...', '..###..', '.#####.', '..###..', '.#####.', '#######', '...#...']
def card(lines, bg, fg, ac):
    NX, NY = 128, 88; sw = .1; sh = 7.2 / 88 * 1.0
    big = 10; im = Image.new('L', (NX * big, int(NY * big * sh / sw)), 0); d = ImageDraw.Draw(im); H = im.size[1]
    f = ImageFont.truetype(FONT, 100)
    fs = int(100 * NX * big * .81 / max(max(d.textlength(l, font=f) for l in lines), 620)); f = ImageFont.truetype(FONT, fs)
    for i, l in enumerate(lines): d.text((NX * big / 2, H / 2 + (i - (len(lines) - 1) / 2) * fs * 1.2), l, 255, font=f, anchor='mm')
    m = np.asarray(im.resize((NX, NY), Image.BOX)) > 115; G = np.zeros((NY, NX), int); G[m] = 1
    def motif(p, r0, c, step, off=0):
        for x in range(off, NX - 6, step):
            for i, l in enumerate(p):
                for j, q in enumerate(l):
                    if q == '#' and 0 <= x + j < NX and G[r0 + i, x + j] == 0: G[r0 + i, x + j] = c
    motif(TREE, 6, 1, 16, 4); motif(HEART, 7, 2, 16, 12); motif(TREE, NY - 15, 1, 16, 4); motif(HEART, NY - 13, 2, 16, 12)
    for r in (3, 17, NY - 18, NY - 4): G[r, ::2] = 1
    pal = np.array([bg, fg, ac]); rows = []
    for r in range(NY):
        x = (np.arange(NX) - NX / 2 + .5) * sw; P = np.stack([x, .03 * np.sin(x * 1.1 + r * .05), np.full(NX, (NY / 2 - r) * sh)], 1)
        rows.append(stitches('hang', P, np.tile([1., 0, 0], (NX, 1)), np.tile([0, 0, 1.], (NX, 1)), sw, sh, pal[G[r]], None, T_MID, 9, .6, rad=.0011))
    mesh_obj('ban', np.array([(-9, .3, -6), (9, .3, -6), (9, .3, 6), (-9, .3, 6)]), np.array([[0, 1, 2, 3]]), np.tile(np.array([.10, .27, .42]) * .5, (4, 1)), wool())
    return rows[::-1]

class Card:
    def __init__(s, kind):
        s.rows = card(['CUỘN LEN', 'ĐỎ'], RED * .9, CREAM, CREAM * [1, .75, .4]) if kind == 'title' else card(['ẤM RỒI!'], SKY * [.6, .8, .9], CREAM, RED)
        def area(loc, size, p, col):
            l = bpy.data.lights.new('a', 'AREA'); l.size = size; l.energy = p; l.color = col; o = link('a', l); o.location = loc
            o.rotation_euler = (-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        area((-7, -5, 6), 2.5, 900, (1, .86, .7)); area((7, -8, 1), 5, 260, (.75, .86, 1))
        w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = .4
        s.cam = camera(); s.kind = kind; s.nd = []
        if kind == 'title':
            for k in range(2):
                e = empty('que', None); z = np.linspace(-6.6, 6.6, 60); r = np.where(np.abs(z) > 6.2, .02 + .07 * (6.6 - np.abs(z)) / .4, .09)
                a = np.linspace(0, 2 * pi, 24, endpoint=False); V = np.stack([np.repeat(z, 24), (r[:, None] * np.cos(a)).ravel(), (r[:, None] * np.sin(a)).ravel()], 1)
                i = np.arange(59)[:, None] * 24; j = np.arange(24)[None]; F = np.stack([i + j, i + 24 + j, i + 24 + (j + 1) % 24, i + (j + 1) % 24], -1).reshape(-1, 4)
                q = mesh_obj('que', V, F, np.ones(3), plain('go', (.62, .36, .15), .35, .4), e); s.nd.append(e)
    def frame(s, t, f):
        n = int(K(t, (0, 14), (2.0, 88))) if s.kind == 'title' else 88
        for i, o in enumerate(s.rows):
            o.hide_render = i >= n
            for c in o.children: c.hide_render = i >= n
        if s.nd:
            z = (n - 44) * 7.2 / 88; g = 1 if n % 2 else -1; o = K(t, (1.95, 0), (2.4, 5)); w = np.sin(t * 21)
            s.nd[0].location = (.25 * w, -.16, z + o); s.nd[0].rotation_euler = (0, .012 * w, 0)
            s.nd[1].location = (5.2 + 1.1 * w - 1.5, -.42 - .1 * g, z + .55 + .12 * w + o * 1.2); s.nd[1].rotation_euler = (0, -.16 + .05 * w, .05)
        d = K(t, (0, 13.2), (3.5, 12.0)); aim(s.cam, (.5 * np.sin(t * .5) - .3, -d, -.5 + .2 * t), (0, 0, 0), 42, 2.8)

# ---------- phim ----------
class Film:
    R = .42
    def __init__(s):
        world(); s.L, s.bg = lights(); s.cam = camera(); s.b = Puppet('gau'); s.r = Puppet('tho'); s.fire = campfire((0, -1.25))
        s.br = empty('bong'); s.bl = ball('cuon', s.R, .03, RED, s.br); s.bl.rotation_mode = 'QUATERNION'; s.bl.location = (0, 0, s.R)
        g = np.random.default_rng(3); p = pompom('bt', .062, SNOW * 1.08, 520, .0042); s.fl = []
        while len(s.fl) < 150:
            x, y = g.uniform(-8.5, 8.5), g.uniform(-3.6, 8.0)
            o = p if not s.fl else link('bt', p.data); o.scale = (g.uniform(.5, 1.15),) * 3; s.fl.append((o, x, y, g.uniform(0, 7.5), g.uniform(.42, .8), g.uniform(0, 6)))
        s.puffs = [link('bui', p.data) for _ in range(44)]
        q = pompom('khoi', .2, SNOW * .95, 1500, .009); s.smoke = [q] + [link('khoi', q.data) for _ in range(5)]
        s.st = []; s.np = 0
    # ----- tiện ích -----
    def strand(s, P, r=.03, up=(.1, -.2, 1)):
        P = np.asarray(P, float)
        if len(P) < 4: return
        q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        if q[-1] < .1: return
        u = np.linspace(0, q[-1], max(8, int(q[-1] / .02))); s.st.append(yarn('soi', np.stack([np.interp(u, q, P[:, i]) for i in range(3)], 1), r, RED, up, None, fuzz=int(q[-1] * 190)))
    def clear(s):
        for o in s.st:
            for q in list(o.children) + [o]:
                d = q.data; bpy.data.objects.remove(q); (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.hair_curves).remove(d)
        s.st = []; s.np = 0
        for o in s.puffs: o.hide_render = True
    def puff(s, t, t0, p, n=12, v=1.4, d=(0, -.2, .8), seed=1, life=.75):
        """Bụi tuyết tung lên."""
        x = t - t0
        if not 0 <= x < life: return
        g = np.random.default_rng(seed)
        for i in range(n):
            if s.np >= len(s.puffs): return
            o = s.puffs[s.np]; s.np += 1; w = norm(np.asarray(d, float) + .75 * g.standard_normal(3)) * v * g.uniform(.5, 1.1)
            q = np.asarray(p, float) + w * x * (1 - .35 * x) - [0, 0, 1.5 * x * x]; q[2] = max(q[2], float(gz(q[0], q[1])) + .04)
            o.location = q; o.rotation_euler = (x * 5 + i, i, 0); o.scale = (g.uniform(.4, .95) * (1 - (x / life) ** 3),) * 3; o.hide_render = False
    def pose(s, b, f, x=0, y=0, z=0, rz=0, sq=1, lean=0, side=0, look=(0, 0, 0), L=(.12, 0), R=(.12, 0), brow=(0, 0), leg=0, swing=0, ear=0, sit=0, tilt=0, jit=1):
        """L/R: (dang ngang, đưa trước) của hai tay. ear: gấu = cụp trước, thỏ = độ rủ 0..1. sit: 0..1 ngồi bệt."""
        g = np.random.default_rng(f * 2 + (b.kind == 'tho')); j = lambda k=.006: float(g.normal(0, k)) * jit; k = b.k
        b.root.location = (x, y, float(gz(x, y)) - .02 + z - .27 * sit * k); b.root.rotation_euler = (tilt, 0, rz); w = sq ** -.5 * k; b.root.scale = (w, w, sq * k)
        b.body.rotation_euler = (lean + j(.003), side + j(.003), 0); b.head.rotation_euler = (look[0] + j(), look[1] + j(), look[2] + j())
        for a, sg, (o, fw) in zip(b.arms, (-1, 1), (L, R)): a.rotation_euler = (-fw + j(.012), -sg * o + j(.012), 0)
        lg = leg + 1.38 * sit
        for l, sg in zip(b.legs, (-1, 1)): l.rotation_euler = (-lg, -sg * lg * .16, sg * .22 * sit)
        for w, sg in zip(b.brows, (-1, 1)): w.rotation_euler = (0, sg * brow[0], sg * .3); w.location.z = .235 + brow[1]
        for t, r0 in b.tails: t.rotation_euler = (-abs(swing) * .4 - .25 * sit, -r0 + swing, 0)
        for e, sg in ((b.earL, -1), (b.earR, 1)):
            e.rotation_euler = (ear, sg * .55, 0) if b.kind == 'gau' else (-.25 * ear + j(.02), sg * (.16 + 2.1 * ear) + swing * .5, 0)
    def ballat(s, p, k=1, sq=1, roll=None):
        s.br.location = p; w = sq ** -.5 * k; s.br.scale = (w, w, sq * k)
        if roll: s.bl.rotation_quaternion = Quaternion(roll[0], roll[1])
        s.vis(True)
    def vis(s, on):
        for o in [s.bl] + list(s.bl.children): o.hide_render = not on
    def shiver(s, f, a): return a * (1 if f % 2 else -1)
    def blink(s, t, *ts): return any(a < t < a + .17 for a in ts)

    def frame(s, shot, t, f):
        s.clear(); T = f / FPS; cam_free = {'c7': (2.2, -.8)}.get(shot, (0, 0)); night = shot == 'c10'
        for o, x, y, z0, v, ph in s.fl:
            z = (z0 - v * T) % 7.5; X = x + .22 * np.sin(T * 1.1 + ph); o.location = (X, y, float(gz(x, y)) + z - .05); o.rotation_euler = (T + ph, ph, T * .6)
            o.hide_render = bool((abs(X - cam_free[0]) < 2.0 and y < 1.2) if shot != 'c7' else (y < 4.8 and .6 < X < 4.2))   # không che mặt nhân vật
        for i, o in enumerate(s.smoke):
            q = (T * .28 + i / 6) % 1; o.location = (-2.0 + .62 + .5 * q + .12 * np.sin(q * 9), 6.4, float(gz(-2, 6.3)) + 2.25 + 2.3 * q); o.scale = ((.35 + 1.0 * q) * (1 - q ** 5),) * 3; o.rotation_euler = (i, q * 2, 0)
        fo, fl, ll = s.fire
        for o in fo.children_recursive: o.hide_render = not night
        g = np.random.default_rng(f)
        for i, e in enumerate(fl): e.scale = (1 + .07 * g.normal(), 1 + .07 * g.normal(), 1 + .16 * np.sin(T * 9 + i * 2) + .07 * g.normal()); e.rotation_euler = (.1 * np.sin(T * 7 + i), .14 * np.sin(T * 8 + i * 1.7), T * .8)
        ll.energy = 78 * (1 + .12 * np.sin(T * 11) + .07 * g.normal())
        s.vis(False); s.r.show(on=False); s.T = T; getattr(s, shot)(t, f)
    HUG = ((-.42, 1.15), (-.42, 1.02))

    # 1. Toàn cảnh: máy hạ từ trời xuống
    def c1(s, t, f):
        mood(s.L, s.bg, 'lanh'); h = s.shiver(f, K(t, (3.9, .004), (4.4, .016))); up = K(t, (1.9, .10), (2.6, -.36), (3.8, -.34), (4.5, .24))
        s.b.show('shut' if s.blink(t, 1.7, 3.2, 4.3) else 'open', 'sad')
        s.pose(s.b, f, x=h * .7, look=(up, h * 1.4, K(t, (2, -.15), (2.6, .32), (3.7, .25), (4.5, 0))), L=s.HUG[0], R=s.HUG[1], brow=(.42, .02), lean=.05, side=h, sq=1 + .012 * np.sin(t * 4))
        aim(s.cam, (K(t, (0, -1.4), (6, .15)), K(t, (0, -12.6), (6, -8.7)), K(t, (0, 3.9), (6, 2.0))), (K(t, (0, -.7), (6, 0)), .3, K(t, (0, 5.7), (3.4, 1.8), (6, 1.35))), 38, 1.4, (0, -.4, 1.4))
    # 2. Run cầm cập, hắt xì
    def c2(s, t, f):
        mood(s.L, s.bg, 'lanh'); S = 3.55; inh = K(t, (2.5, 0), (3.45, 1)) * (t < S); out = float(np.exp(-(t - S) * 5)) if t >= S else 0; rec = K(t, (4.2, 0), (4.6, 1))
        h = s.shiver(f, .02 * (1 - inh) * (1 - .6 * rec)); s.puff(t, S - .01, (.0, -1.0, 1.02), 13, 3.0, (-.9, -.9, .1), 4, .8); s.puff(t, S - .01, (.0, -1.0, 1.02), 13, 3.0, (.9, -.9, .1), 5, .8); s.puff(t, S, (0, -.3, .1), 8, 1.2, (0, 0, 1), 9)
        s.b.show('shut' if 2.9 < t < 4.05 or s.blink(t, .9, 4.55, 4.85) else 'open', 'o' if 2.7 < t < S + .25 else 'sad')
        s.pose(s.b, f, x=h * .6, y=-.05 * out, z=.05 * out, sq=1 + .05 * inh - .13 * out, look=(.16 - .55 * inh + .30 * out - .06 * rec, h * 1.6 + .10 * rec, -.12 * rec), lean=.05 - .14 * inh + .26 * out,
               L=(-.42 + .3 * inh + .5 * out, 1.15 - .5 * inh), R=(-.42 + .3 * inh + .5 * out, 1.02 - .5 * inh), brow=(.42 - .1 * rec, .02 + .06 * inh), side=h, ear=-.5 * out + .25 * inh)
        aim(s.cam, (K(t, (0, .9), (5.5, .35)), K(t, (0, -6.0), (5.5, -5.1)), 1.8), (-.02, 0, 1.38), 50, 1.3, (0, -.6, 1.6))
    # 3. Cuộn len lăn tới
    A, B = np.array([-7.6, 3.2]), np.array([-1.5, -.8])
    def c3(s, t, f):
        t0 = t; t = t - .5; mood(s.L, s.bg, 'lanh', 'am', .25 * K(t, (0, 0), (5, 1)))
        L = np.linalg.norm(s.B - s.A); d = (s.B - s.A) / L; u = max(K(t, (-.9, -.5), (2.5, 1.035), (2.9, 1)), 0); p = s.A + (s.B - s.A) * u
        J = ((.75, .5, .42), (1.25, .38, .22), (1.63, .28, .1), (3.85, .36, .42), (4.35, .4, .6)); z = sum(hop(t, *j)[0] for j in J); sq = 1.
        for a, w, _ in J[3:]: sq *= hop(t, a, w, 1)[1]
        for i, (a, w, h) in enumerate(J[:3]): q = s.A + (s.B - s.A) * max(K(a + w, (-.9, -.5), (2.5, 1.035)), 0); s.puff(t, a + w, (*q, float(gz(*q)) + .05), 9 - 2 * i, 1.2, (.5, -.3, .9), 20 + i, .6)
        s.ballat((*p, float(gz(*p)) - .02 + z), 1, sq, ((-d[1], d[0], 0), u * L / s.R))
        g = np.linspace(K(t, (2.8, 0), (3.75, 1)), 1, 160) * u; q = s.A + (s.B - s.A) * g[:, None]; o = .16 * np.sin(g * 21) * np.minimum(1, (u - g) * 6); q = q + o[:, None] * [-d[1], d[0]]
        if t < 3.7: s.strand(np.column_stack([q, gz(q[:, 0], q[:, 1]) + .125 + (z + .02) * np.clip(1 - (u - g) * 9, 0, 1) ** 2]))
        yaw = float(np.clip(np.arctan2(p[0], 2.6 - .4 * p[1]), -1.05, 0)); k = K(t, (3.2, 0), (3.6, 1)); hz = min(z, .6); al = K(t, (-.4, 0), (-.1, 1))
        s.b.show('shut' if s.blink(t, 1.9, 3.3) else 'open', 'smile' if t > 4.6 else 'o' if t > -.2 else 'sad')
        s.pose(s.b, f, look=(K(t, (0, -.1), (2.4, .22)) - hz * .35, -.26 * k + .3 * K(t, (4.7, 0), (5.1, 1)), yaw * al), L=(.13 + .1 * k, K(t, (-.4, 1.1), (.1, .55), (3, .25), (3.4, .9))), R=(.1 * k, K(t, (-.4, 1.), (.1, .4))),
               z=hop(t, -.35, .28, .09)[0], brow=(K(t, (-.4, .42), (-.1, .08), (4.6, .2)), .05), lean=.10 * k - .02, side=-.05 * k, ear=-.2 * al * (t < .3))
        aim(s.cam, (K(t, (-.5, -.6), (5.5, -.35)), K(t, (-.5, -10.2), (2.6, -8.0), (5.5, -7.0)), K(t, (0, 2.7), (5.5, 1.9))), (K(t, (0, -1.5), (3, -.65)), 0, K(t, (0, 1.5), (3, 1.2))), 42, 1.3, (-.4, -.6, 1.2))
    # 4. Làm quen: chọc, ngã phịch, cuộn len đáp lên đầu
    def c4(s, t, f):
        mood(s.L, s.bg, 'lanh', 'am', .25 + .2 * t / 6); pk = max(1 - abs(t - 1.15) / .22, 0) + max(1 - abs(t - 1.75) / .22, 0); fall = K(t, (2.35, 0), (2.7, 1)); lau = K(t, (4.75, 0), (5.0, 1))
        st = hop(t, 2.2, .3, .16)[0]; p0 = np.array([-1.02, -.86]); HD = np.array([0, .22, 0])
        lz = 1.965 - .02; w = np.clip((t - 3.0) / .7, 0, 1); hz = float(gz(*p0)) - .02
        if t < 3.0:
            z, sq = hop(t, 2.05, .42, .95); q = hop(t, 2.62, .24, .15); z += q[0]; sq *= 1 - .20 * min(pk, 1)
            if 2.86 < t: sq = .74
            P = np.array([*p0, hz + z])
        else:
            P = np.array([*(p0 * (1 - w) + np.array([HD[0], HD[1]]) * w), hz * (1 - w) + (lz + .02) * w + 4 * 1.0 * w * (1 - w) * .9]); sq = 1 + .08 * (w < 1) - .22 * float(np.exp(-(t - 3.7) * 6)) * np.cos((t - 3.7) * 16) * (w >= 1)
        gig = lau * .022 * np.sin(t * 24); wob = .10 * np.sin((t - 3.7) * 5) * (w >= 1); hd = -.16 * float(np.exp(-(t - 3.7) * 5)) * (t >= 3.7)
        P = P + np.array([.10 * wob, 0, gig * 1.5 + hd * .3 if w >= 1 else 0]); s.ballat(P, 1 if t < 3 else 1 - .14 * w, sq, ((.2, 1, .1), 2 + (t - 3.0) * 6 * (0 < w < 1) + wob + 4.2 * (w >= 1)))
        s.puff(t, 2.7, (0, .1, .15), 16, 1.5, (0, -.2, 1), 31); s.puff(t, 2.47, (*p0, .1), 8, 1.1, (0, 0, 1), 32)
        s.b.show('happy' if t > 4.75 else 'shut' if 2.62 < t < 2.86 or s.blink(t, .5, 3.7, 4.3) else 'open', 'big' if t > 4.75 else 'o' if t > 2.1 else 'smile')
        tr = -.95 if t < 3.0 else -.95 * (1 - w); up = K(t, (3.0, 0), (3.3, 1), (3.65, .55), (3.9, 1), (4.7, 1), (4.95, .15))
        s.pose(s.b, f, y=.22 * fall, z=st + gig, sit=fall, sq=1 - .16 * float(np.exp(-(t - 2.72) * 7)) * (t > 2.72) + hd * .5, tilt=-.10 * fall * (1 - .5 * lau), look=(K(t, (0, .24), (2.05, .26), (2.3, -.15), (2.9, .1)) - .22 * up + hd, .5 * wob - .04, tr * (1 - .5 * fall)),
               L=(.05 + .9 * fall * (1 - .6 * lau), .35 + 1.05 * min(pk, 1) * (1 - fall) + .3 * fall), R=(.15 + .9 * fall * (1 - .6 * lau), .25 + .4 * fall), brow=(.12 if t < 2.1 or t > 4.6 else -.05, .05 + .03 * fall), lean=.12 * (1 - fall) * K(t, (.4, 0), (.9, 1)) - .04 * fall, side=-.07 * (1 - fall), ear=-.4 * hd)
        aim(s.cam, (K(t, (0, -.6), (6, .25)), K(t, (0, -6.6), (6, -6.3)), K(t, (0, 1.6), (6, 1.75))), (K(t, (0, -.45), (2.4, -.3), (3.8, 0)), 0, K(t, (0, 1.1), (3, 1.15), (3.8, 1.35))), 45, 1.5, (-.1, -.5, 1.2))
    # 5. Khăn tự đan
    N = 64
    def orbit(s, t, c=(0, 0), t1=5.0, zt=2.2, turns=2.5, a0=-2.65, r1=1.7, zn=.9, r0=.05):
        q = K(t, (.5, 0), (t1, 1)); a = a0 + q * 2 * pi * turns; r = K(t, (.5, r0), (1.3, r1), (t1 - 1.3, r1 - .3), (t1, r1)); z = K(t, (.5, zt), (1.4, zn + .1), (t1 - .9, zn), (t1, 0))
        return np.array([c[0] + r * np.cos(a), c[1] + r * np.sin(a), z]), a, r
    def coil(s, t, orb, k, nz, end, c=(0, 0), nr=.56):
        ages = np.linspace(0, min(1.3, t - .55) * K(t, (end - .45, 1), (end, .02)), 100); P = []
        for g in ages:
            q, b, rr = orb(t - g); w = float(sm(g / 1.15)); rr = rr * (1 - w) + nr * w; zz = (q[2] + s.R * k + float(gz(q[0], q[1]))) * (1 - w) + nz * w; P.append((c[0] + rr * np.cos(b), c[1] + rr * np.sin(b), zz))
        s.strand(P)
    def c5(s, t, f):
        mood(s.L, s.bg, 'lanh', 'am', K(t, (0, .45), (4.8, 1))); p, a, r = s.orbit(t); k = K(t, (0, .86), (4.6, .62)); h, sq = hop(t, 5.0, .3, .2)
        if t < .5: sq = K(t, (0, 1), (.38, .7), (.5, 1.2)); p[:2] = 0
        s.ballat((p[0], p[1], (float(gz(p[0], p[1])) - .02) * min(1, r) + p[2] + h), k, sq, ((.3, .2, 1), a * 2.5))
        if .75 < t < 5.1: s.coil(t, s.orbit, k, 1.24, 5.1)
        n = int(K(t, (1.5, 0), (5.2, s.N))) if t > 1.5 else 0; al = K(t, (5.1, 0), (5.5, 1)); hp = K(t, (6.1, 0), (6.4, 1))
        s.b.show('happy' if t > 6.1 else 'shut' if s.blink(t, .5, 2.6, 5.3) else 'open', 'smile' if t > 5.5 else 'o', n); fol = .55 * np.cos(a) * (1 - al) * K(t, (.6, 0), (1.2, 1))
        s.pose(s.b, f, z=hop(t, .7, .25, .08)[0], sq=hop(t, .7, .25, .08)[1] * (1 + .02 * np.sin(t * 7) * hp) * (1 - .06 * (t < .5) * (sq < .9)), look=(-.18 * (t < .7) + .32 * al * (1 - hp) - .06 * hp - .04, .16 * np.sin(t * 5) * hp, fol),
               L=(K(t, (.5, .3), (1.1, 1.1), (5.1, 1.0), (5.6, .0)), K(t, (5.1, .1), (5.6, 1.5))), R=(K(t, (.5, .3), (1.1, 1.1), (5.1, 1.0), (5.6, .0)), K(t, (5.1, .1), (5.6, 1.4))), brow=(.15, .05), side=.05 * np.sin(a) * (1 - al), swing=.14 * np.sin(t * 9) * K(t, (4.6, 1), (6.6, .15)), ear=-.08 * np.sin(a))
        aim(s.cam, (K(t, (0, .25), (7, .35)), K(t, (0, -6.9), (1.4, -7.4), (4.4, -7.3), (7, -5.6)), 1.95), (K(t, (0, 0), (5, 0), (7, -.2)), 0, K(t, (0, 1.45), (1.6, 1.2), (5, 1.25), (7, 1.35))), 44, 1.5, (0, -.5, 1.3))
    # 6. Nhảy múa
    def c6(s, t, f):
        mood(s.L, s.bg, 'am'); z, sq = 0, 1; J = (.3, .95, 1.6, 2.5)
        for i, a in enumerate(J):
            q = hop(t, a, .46 if i < 3 else .62, .55 if i < 3 else .85); z += q[0]; sq *= q[1]; s.puff(t, a + (.46 if i < 3 else .62), (0, -.1, .08), 11, 1.4, (0, -.3, .8), 40 + i, .6)
        g0 = np.array([-1.5, -.8]); h, bs = 0, 1
        for a in (0, .65, 1.3, 1.95, 2.6, 3.25, 3.9): q = hop(t, a, .44, .65); h += q[0]; bs *= q[1]
        mv = K(t, (2.2, 0), (3.3, 1)); an = -2.65 + mv * 2.1; rr = 1.7; bp = np.array([rr * np.cos(an), rr * np.sin(an)]) * (1 - mv) + np.array([1.4, -.8]) * mv + [0, -.5 * np.sin(pi * mv)]
        s.ballat((*bp, float(gz(*bp)) - .02 + h), .62, bs, ((.2, 1, .3), t * 6)); spin = 2 * pi * K(t, (2.48, 0), (3.12, 1)); sw = np.sin(t * 6)
        up = K(t, (.1, 0), (.4, 1), (3.3, 1), (3.8, .25)); s.b.show('happy', 'big' if t < 3.9 else 'smile', 99)
        s.pose(s.b, f, z=z, sq=sq, rz=spin, look=(-.1 * up, .13 * sw, 0), leg=min(z, .4) * 1.1, L=(.15 + 1.55 * up + .22 * sw * up, .15), R=(.15 + 1.55 * up - .22 * sw * up, .15), brow=(.18, .05), side=.07 * sw, swing=.36 * np.sin(t * 9) * K(t, (3.2, 1), (4.6, .2)), ear=.35 * np.clip(z, 0, .5))
        aim(s.cam, (K(t, (0, -.8), (5, .5)), K(t, (0, -7.4), (5, -8.0)), K(t, (0, 1.2), (5, 1.6))), (0, 0, K(t, (0, 1.5), (5, 1.45))), 41, 1.6, (0, -.4, 1.5))
    # 7. Thỏ Hồng sau gốc cây
    def c7(s, t, f):
        mood(s.L, s.bg, 'am', 'lanh', .75); s.b.show(on=False); h = s.shiver(f, .022); s.r.show('shut' if s.blink(t, 1.3, 2.75, 4.2) or 2.2 < t < 2.5 else 'open', 'sad'); sn = max(0, 1 - abs(t - 2.35) / .2)
        s.pose(s.r, f, x=2.82 + h * .5, y=4.15, rz=-.12, look=(K(t, (0, .28), (3.1, .26), (3.6, -.08)) - .15 * sn, h * 1.5 + .06, K(t, (3.1, .1), (3.6, -.38))), L=s.HUG[0], R=s.HUG[1], brow=(.5, .02), lean=.07, side=h, sq=1 + .05 * sn, ear=K(t, (3.2, 1), (3.7, .72)))
        q = np.clip((t - 1.2) / 2.2, 0, 1)
        if 0 < q < 1:
            e = s.r; x, z = -.285 * .9 - .05 * q, -.03 - .24 * q; y = -e.H[1] * np.sqrt(max(1 - (x / e.H[0]) ** 2 - (z / e.H[2]) ** 2, .05)) - .045; e.tear.location = (x, y, z); e.tear.scale = np.array([.8, .6, 1.25]) * min(1, q * 5); e.tear.hide_render = False
        aim(s.cam, (K(t, (0, .2), (5, 1.55)), K(t, (0, -3.8), (5, -.6)), K(t, (0, 2.1), (5, 1.75))), (K(t, (0, 2.3), (5, 2.72)), 4.1, K(t, (0, 1.45), (5, 1.32))), 50, 1.4, (2.82, 3.8, 1.4))
    # 8. Nâu nhìn khăn rồi mỉm cười
    def c8(s, t, f):
        mood(s.L, s.bg, 'am', 'lanh', .35 * (1 - K(t, (2.4, 0), (3.4, 1)))); dn = K(t, (1.35, 0), (1.7, 1), (2.7, 1), (3.0, 0)); nod = K(t, (3.35, 0), (3.5, 1), (3.65, 0), (3.8, 1), (3.95, 0)); ok = K(t, (2.9, 0), (3.2, 1))
        s.b.show('happy' if t > 3.25 else 'shut' if s.blink(t, .7, 1.45, 2.8) else 'open', 'smile' if t > 2.6 else 'sad' if t > .35 else 'smile', 99)
        s.pose(s.b, f, look=(.02 + .36 * dn + .18 * nod - .05 * ok, .05 * dn - .10 * ok, K(t, (.1, 0), (.45, .55), (1.3, .55), (1.7, .12), (2.7, .12), (3.0, .5))), L=(-.25 * dn, .2 + 1.0 * dn + .2 * ok), R=(-.30 * dn, .2 + 1.15 * dn + .1 * ok), brow=(.34 - .16 * ok, .03 + .03 * ok), lean=.05 * dn, sq=1 + .012 * np.sin(t * 4), swing=.05 * np.sin(t * 4), ear=.1 * dn)
        s.ballat((-1.35, -.55, float(gz(-1.35, -.55)) - .02), .62, 1 + .05 * np.sin(t * 5), ((0, 1, 0), .5))
        aim(s.cam, (K(t, (0, .7), (4.5, .3)), K(t, (0, -5.4), (4.5, -4.7)), 1.75), (.02, 0, 1.42), 50, 1.3, (0, -.6, 1.5))
    # 9. Chia đôi chiếc khăn
    C = np.array([.98, -.05])
    def c9(s, t, f):
        mood(s.L, s.bg, 'am'); u = t - 1.3; z = 0; sq = 1; X = K(t, (.05, 2.9), (.5, 1.95), (.6, 1.95), (1.05, s.C[0])); Y = K(t, (0, .9), (1.05, s.C[1]))
        for a in (.05, .6): q = hop(t, a, .45, .32); z += q[0]; sq *= q[1]; s.puff(t, a + .45, (1.95 if a < .3 else s.C[0], .3 if a < .3 else 0, .1), 8, 1.1, (0, -.2, 1), 50 + int(a * 10), .6)
        hap = K(t, (5.6, 0), (5.9, 1)); hug = K(t, (6.3, 0), (6.8, 1)); jy = hop(t, 5.65, .42, .38); z += jy[0]; sq *= jy[1]; s.puff(t, 6.07, (s.C[0], -.1, .08), 9, 1.2, (0, -.2, .8), 58, .6)
        bx, by = -.82 + .24 * hug, 0; X -= .22 * hug; tz = .74
        orb = lambda q: s.orbit(q, tuple(s.C), 4.0, .95, 2.28, pi * 1.2, 1.12, .66, 1.12)
        n1 = int(K(t, (2.0, 64), (5.0, 53))); n2 = int(K(t, (2.3, 0), (5.3, 64))) if t > 2.3 else 0; k = .62
        p, a, r = orb(u); g0 = np.array([-1.75, -.75]); st = K(u, (-.9, 0), (.5, 1)); start = np.array([s.C[0] - .05, s.C[1], 1.25])
        if u < .5: q = np.array([g0[0] * (1 - st) + orb(.5)[0][0] * st, g0[1] * (1 - st) + (orb(.5)[0][1] - .75 * np.sin(pi * st)) * st, (.95) * st + .7 * np.sin(pi * st)]); r = 1
        else: q = p
        hb, bs = hop(u, 4.0, .3, .2); s.ballat((q[0], q[1], (float(gz(q[0], q[1])) - .02) + q[2] + hb), k, bs, ((.3, .2, 1), a * 2.5 + t))
        if .7 < u < 4.05: s.coil(u, orb, k, 1.24 * tz + .02, 4.05, tuple(s.C), .56 * tz)
        if .1 < u < 3.75:                       # sợi tháo từ đuôi khăn của Nâu chạy sang cuộn len
            w = np.linspace(0, 1, 60); tail = np.array([bx + .30, -.60, 1.12 - .052 * max(n1 - 53, 0)]); ce = np.array([q[0], q[1], q[2] + s.R * k]); wh = K(u, (.1, 0), (.5, 1), (3.35, 1), (3.75, 0))
            P = tail + (ce - tail) * w[:, None] * wh; P[:, 2] -= .32 * np.sin(pi * w) * wh; P[:, 1] -= .30 * np.sin(pi * w) * wh; s.strand(P, .026)
        s.b.show('happy' if t > 5.7 else 'shut' if s.blink(t, .9, 3.2) else 'open', 'big' if 5.7 < t < 6.6 else 'smile', n1 if n1 > 53 else 53)
        lk = .62 - .22 * hug; s.pose(s.b, f, x=bx, y=by, rz=.18, look=(.10 + .04 * np.sin(t * 3), .06 - .2 * hug * -1, lk), L=(.15, .25 + .3 * hug), R=(K(t, (.9, .1), (1.4, .35), (5, .35), (5.6, .1)) + .2 * hug, K(t, (.9, .2), (1.4, 1.15), (5, 1.0), (5.6, .5)) + .3 * hug), brow=(.16, .05), side=.10 * hug, swing=.07 * np.sin(t * 5), sq=1 + .012 * np.sin(t * 4))
        cold = 1 - K(t, (3.2, 0), (4.6, 1)); h = s.shiver(f, .016 * cold); eye = 'happy' if t > 5.6 else 'shut' if s.blink(t, 1.3, 2.7, 4.9) else 'open'; s.r.show(eye, 'big' if 5.6 < t < 6.7 else 'smile' if t > 4.7 else 'o' if t > 1.9 else 'sad', n2)
        fol = .4 * np.cos(a) * (1 - K(u, (3.3, 0), (3.8, 1))) if u > .5 else 0
        s.pose(s.r, f, x=X + h * .5, y=Y, z=z, sq=sq, rz=-.18 - .35 * (t < 1.0), leg=min(z, .3), look=(K(t, (0, .1), (1.2, -.14), (4.7, -.05), (4.9, .25), (5.5, -.1)), h + .07 - .24 * hug, -.5 + .35 * hug if t < 1.8 or t > 5.4 else fol), L=(K(t, (1.0, -.42), (1.6, .9), (5.2, .8), (5.5, 1.5), (6.2, .3)), K(t, (1, 1.1), (1.6, .1))), R=(K(t, (1.0, -.42), (1.6, .9), (5.2, .8), (5.5, 1.5), (6.2, .2)), K(t, (1, 1.), (1.6, .1))),
               brow=(.48 * cold + .14 * (1 - cold), .03 + .03 * hap), side=h - .10 * hug, swing=.12 * np.sin(t * 9) * K(t, (5, 1), (7, .2)), ear=K(t, (1.8, .85), (4.4, .45), (5.5, .4), (5.7, 0)) + .2 * min(z, .4))
        aim(s.cam, (K(t, (0, .35), (7.5, .1)), K(t, (0, -8.0), (5.4, -7.3), (7.5, -5.9)), 1.8), (K(t, (0, .3), (1.4, .1), (7.5, .08)), 0, K(t, (0, 1.15), (7.5, 1.2))), 44, 1.7, (.1, -.45, 1.2))
    # 10. Đêm bên lửa trại
    def heart(s, q):
        a = 2 * pi * np.asarray(q) + pi; x = 16 * np.sin(a) ** 3; z = 13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)
        return np.stack([x * .058, .3 + 0 * x, 3.42 + z * .055], -1)
    def c10(s, t, f):
        mood(s.L, s.bg, 'dem'); sw = np.sin(t * 2.2); lk = K(t, (3.0, 0), (3.5, 1), (6.2, 1), (6.8, 0)); cud = K(t, (6.6, 0), (7.3, 1)); k = .62; h0 = s.heart(0) - [0, 0, s.R * k]; g0 = np.array([1.75, -.75, float(gz(1.75, -.75)) - .02]); g1 = np.array([-1.75, -.75, float(gz(-1.75, -.75)) - .02])
        w = K(t, (3.7, 0), (5.6, 1)); hx = s.heart(w)
        if t < 3.7: v = K(t, (3.1, 0), (3.7, 1)); P = g0 * (1 - v) + h0 * v + [0, -.3 * np.sin(pi * v), .4 * np.sin(pi * v)]; bs = K(t, (2.8, 1), (3.05, .7), (3.15, 1.15), (3.6, 1))
        elif t < 5.6: P = hx - [0, 0, s.R * k]; bs = 1
        else: v = np.clip((t - 5.6) / .6, 0, 1); P = h0 * (1 - v) + g1 * v; P[2] = h0[2] * (1 - v * v) + g1[2] * v * v + hop(t, 6.2, .34, .25)[0]; bs = hop(t, 6.2, .34, .25)[1] if t > 6.0 else 1
        s.ballat(P, k, bs, ((.2, 1, .3), t * 4 if 3 < t < 6.4 else 0))
        if t > 3.78: s.strand(s.heart(np.linspace(0, w, 220)), .046 * (1 + .04 * np.sin(t * 6)), (0, -1, 0)); shine(s.st[-1], .55, 'tim') if s.st else None
        hdx = float(hx[0]) * .3 * lk; e1 = 'happy' if t > 6.6 or 1.2 < t < 2.6 else 'shut' if s.blink(t, .5, 4.4) else 'open'; e2 = 'happy' if t > 6.9 or 1.6 < t < 2.8 else 'shut' if s.blink(t, .8, 5.0) else 'open'
        s.b.show(e1, 'o' if 3.6 < t < 5.2 else 'smile', 53); s.r.show(e2, 'big' if 3.8 < t < 6.2 else 'smile', 64)
        warm = 1 - lk; s.pose(s.b, f, x=-.66, y=.05, sit=1, rz=.16, look=(.05 - .42 * lk, .10 * sw * warm + .20 * cud, .15 * warm * (1 - cud) + hdx), L=(.1, .75 + .1 * sw), R=(.0 + .3 * cud, .85 - .1 * sw), brow=(.16, .05), side=.05 * sw + .06 * cud, swing=.04 * sw, sq=1 + .01 * np.sin(t * 3))
        s.pose(s.r, f, x=.50, y=-.02, sit=1, rz=-.16, look=(.02 - .42 * lk, .10 * sw * warm - .26 * cud, -.15 * warm * (1 - cud) + hdx), L=(.05, .85 + .1 * sw), R=(.1, .8 - .1 * sw), brow=(.16, .05), side=.05 * sw - .12 * cud, swing=.05 * sw, ear=.10 + .08 * sw + .25 * cud, sq=1 + .01 * np.sin(t * 3 + 1))
        aim(s.cam, (K(t, (0, .5), (9, 0)), K(t, (0, -6.0), (2.6, -6.6), (3.9, -9.3), (9, -10.8)), K(t, (0, 1.5), (3.9, 2.0), (9, 2.3))), (0, 0, K(t, (0, .95), (2.6, 1.05), (3.9, 1.9), (9, 1.85))), 42, 1.5, (0, -.35, 1.1))

if __name__ == '__main__':
    out, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); step, w, spp = [int(x) for x in (sys.argv[4:] + ['1', '1920', '2'][len(sys.argv) - 4:])]
    os.makedirs(out, exist_ok=True); cur = None
    for f in range(a, min(b, TOTAL), step):
        fn = f'{out}/{f:04d}.png'
        if os.path.exists(fn): continue
        t = f / FPS
        for n, d in SHOTS:
            if t < d - 1e-6: break
            t -= d
        kind = n if n in ('title', 'end') else 'film'
        if kind != cur: setup(w, w * 9 // 16, spp); S = Film() if kind == 'film' else Card(kind); cur = kind
        S.frame(t, f) if kind != 'film' else S.frame(n, t, f)
        bpy.context.scene.cycles.samples = spp + (n == 'c10')
        bpy.context.scene.render.filepath = fn; bpy.ops.render.render(write_still=True); print('OK', f, flush=True)

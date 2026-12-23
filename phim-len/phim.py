"""CUỘN LEN ĐỎ - phim stop-motion len, 12 hình/giây.
Dùng: python phim.py <thư mục ra> <đầu> <cuối> [bước] [rộng] [spp]"""
import sys, os
from canh import *
from mathutils import Quaternion
from PIL import Image, ImageDraw, ImageFont
FPS = 12
SHOTS = [('title', 2.5), ('s1', 5), ('s2', 3.5), ('s3', 5.5), ('s4', 5.5), ('s5', 6.5), ('end', 2.5)]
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
        rows.append(stitches('hang', P, np.tile([1., 0, 0], (NX, 1)), np.tile([0, 0, 1.], (NX, 1)), sw, sh, pal[G[r]], None, T_LO, 7, .6, rad=.0013))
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
        s.cam = camera(); s.kind = kind
    def frame(s, t, f):
        n = K(t, (0, 16), (1.25, 88)) if s.kind == 'title' else 88
        for i, o in enumerate(s.rows):
            o.hide_render = i >= n
            for c in o.children: c.hide_render = i >= n
        d = K(t, (0, 13.6), (2.5, 12.3)); aim(s.cam, (.5 * np.sin(t * .5) - .3, -d, -.5 + .2 * t), (0, 0, 0), 42, 2.8)

# ---------- phim ----------
class Film:
    R = .42
    def __init__(s):
        world(); lights(); s.cam = camera(); s.b = Bear()
        s.br = empty('bong'); s.bl = ball('cuon', s.R, .03, RED, s.br); s.bl.rotation_mode = 'QUATERNION'; s.bl.location = (0, 0, s.R)
        p = pompom('bong_tuyet', .062, SNOW * 1.05, 420, .0045); s.fl = []; g = np.random.default_rng(3)
        while len(s.fl) < 85:
            x, y = g.uniform(-6, 6), g.uniform(-3.4, 7.5)
            if abs(x) < 1.6 + max(0, -y) * .1 and y < 1.2: continue
            o = p if not s.fl else link('bt', p.data); o.scale = (g.uniform(.65, 1.25),) * 3; s.fl.append((o, x, y, g.uniform(0, 7.5), g.uniform(.45, .8), g.uniform(0, 6)))
        s.st = []
    def strand(s, P, r=.03):
        P = np.asarray(P, float)
        if len(P) < 4: return
        q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        if q[-1] < .1: return
        u = np.linspace(0, q[-1], max(8, int(q[-1] / .022))); s.st.append(yarn('soi', np.stack([np.interp(u, q, P[:, i]) for i in range(3)], 1), r, RED, (.1, -.2, 1), None, fuzz=int(q[-1] * 160)))
    def clear(s):
        for o in s.st:
            for q in list(o.children) + [o]:
                d = q.data; bpy.data.objects.remove(q); (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.hair_curves).remove(d)
        s.st = []
    def pose(s, f, x=0, y=0, z=0, rz=0, sq=1, lean=0, side=0, look=(0, 0, 0), L=(.12, 0), Rr=(.12, 0), brow=(0, 0), leg=0, swing=0, ear=0):
        g = np.random.default_rng(f); j = lambda k=.008: float(g.normal(0, k)); b = s.b      # rung nhẹ kiểu stop-motion
        b.root.location = (x, y, float(gz(x, y)) - .02 + z); b.root.rotation_euler = (0, 0, rz); w = sq ** -.5; b.root.scale = (w, w, sq)
        b.body.rotation_euler = (lean + j(.004), side + j(.004), 0)
        b.head.rotation_euler = (look[0] + j(), look[1] + j(), look[2] + j())
        for a, sg, (o, fw) in zip(b.arms, (-1, 1), (L, Rr)): a.rotation_euler = (-fw + j(.015), -sg * o + j(.015), 0)
        for l, sg in zip(b.legs, (-1, 1)): l.rotation_euler = (-leg, -sg * leg * .5, 0)
        for w, sg in zip(b.brows, (-1, 1)): w.rotation_euler = (0, sg * brow[0], sg * .3); w.location.z = .235 + brow[1]
        for t, r0 in b.tails: t.rotation_euler = (-abs(swing) * .4, -r0 + swing, 0)
        for e, sg in ((b.earL, -1), (b.earR, 1)): e.rotation_euler = (ear, sg * .55, 0)
    def ballat(s, p, k=1, sq=1, roll=None):
        """p: điểm chạm đất của cuộn len."""
        s.br.location = p; w = sq ** -.5 * k; s.br.scale = (w, w, sq * k)
        if roll: s.bl.rotation_quaternion = Quaternion(roll[0], roll[1])
        for o in [s.bl] + list(s.bl.children): o.hide_render = False
    def noball(s):
        for o in [s.bl] + list(s.bl.children): o.hide_render = True

    def frame(s, shot, t, f):
        s.clear(); T = f / FPS
        for o, x, y, z0, v, ph in s.fl:
            z = (z0 - v * T) % 7.5; o.location = (x + .22 * np.sin(T * 1.1 + ph), y, float(gz(x, y)) + z - .05); o.rotation_euler = (T + ph, ph, T * .6)
        getattr(s, shot)(t, f)
    def shiver(s, f, a): return a * (1 if f % 2 else -1)
    HUG = ((-.42, 1.15), (-.42, 1.02))

    def s1(s, t, f):
        s.noball(); a = K(t, (1.6, .012), (2.2, .004), (3.2, .004), (3.7, .02)); h = s.shiver(f, a)
        up = K(t, (1.5, .12), (2.1, -.34), (3.0, -.34), (3.6, .22)); s.b.show('shut' if 1.35 < t < 1.55 or 3.5 < t < 3.75 else 'open', 'sad')
        s.pose(f, x=h * .7, look=(up, h * 1.5, K(t, (1.6, 0), (2.2, .3), (3, .3), (3.6, 0))), L=s.HUG[0], Rr=s.HUG[1], brow=(.42, .02), lean=.05, side=h)
        aim(s.cam, (K(t, (0, -.8), (5, 0)), K(t, (0, -12.2), (5, -9.6)), K(t, (0, 3.5), (5, 2.2))), (0, .3, K(t, (0, 4.3), (2.6, 1.75), (5, 1.45))), 38, 1.6, (0, -.4, 1.4))
    def s2(s, t, f):
        s.noball(); al = K(t, (1.7, 0), (1.95, 1)); h = s.shiver(f, .02 * (1 - al))
        s.b.show('shut' if .7 < t < .95 or 1.62 < t < 1.75 or 2.75 < t < 2.9 else 'open', 'o' if t > 1.85 else 'sad')
        s.pose(f, x=h * .6, look=(K(t, (0, .2), (1.6, .16), (1.95, -.12)), h * 1.6 - .1 * al, -.62 * al), L=(-.42 + .55 * al, 1.15 - .6 * al), Rr=(-.42 + .4 * al, 1.02 - .3 * al),
               brow=(.42 - .34 * al, .02 + .04 * al), lean=.05 - .07 * al, side=h, z=hop(t, 1.72, .28, .10)[0], sq=hop(t, 1.72, .28, .1)[1], ear=.0 - .25 * al * (1 if t < 2.2 else .3))
        aim(s.cam, (K(t, (0, .75), (3.5, .25)), K(t, (0, -5.9), (3.5, -5.2)), 1.75), (-.05, 0, 1.42), 50, 1.5, (0, -.6, 1.6))
    A, B = np.array([-7.6, 3.2]), np.array([-1.5, -.8])
    def s3(s, t, f):
        L = np.linalg.norm(s.B - s.A); d = (s.B - s.A) / L; u = K(t, (-1.1, -.55), (2.5, 1.035), (2.9, 1)); u = max(u, 0); p = s.A + (s.B - s.A) * u
        z = sum(hop(t, a, w, h)[0] for a, w, h in ((.75, .5, .42), (1.25, .38, .22), (1.63, .28, .1), (3.75, .36, .45), (4.25, .4, .6)))
        sq = 1.
        for a, w in ((3.75, .36), (4.25, .4)): sq *= hop(t, a, w, 1)[1]
        s.ballat((p[0], p[1], float(gz(*p)) - .02 + z), 1, sq, ((-d[1], d[0], 0), u * L / s.R))
        g = np.linspace(K(t, (2.7, 0), (3.7, 1)), 1, 160) * u; q = s.A + (s.B - s.A) * g[:, None]; o = .16 * np.sin(g * 21) * np.minimum(1, (u - g) * 6); q = q + o[:, None] * [-d[1], d[0]]
        P = np.column_stack([q, gz(q[:, 0], q[:, 1]) + .125 + (z + .02) * np.clip(1 - (u - g) * 9, 0, 1) ** 2])
        if t < 3.65: s.strand(P)
        a = p - [0, 0]; yaw = float(np.clip(np.arctan2(a[0], 2.6 - .4 * a[1]), -1.05, 0)); k = K(t, (3.2, 0), (3.6, 1)); hz = min(z, .6)
        s.b.show('shut' if 1.9 < t < 2.05 or 3.3 < t < 3.45 else 'open', 'smile' if t > 4.45 else 'o')
        s.pose(f, look=(K(t, (0, -.1), (2.4, .22)) - hz * .35, -.26 * k + .3 * K(t, (4.6, 0), (5, 1)), yaw), L=(.13 + .1 * k, K(t, (0, .55), (3, .25), (3.4, .9))), Rr=(.0 + .1 * k, .4),
               brow=(K(t, (3, .1), (4.6, .22)), .05), lean=.10 * k - .02, side=-.05 * k)
        aim(s.cam, (K(t, (0, -.6), (5.5, -.35)), K(t, (0, -10.2), (2.6, -8.2), (5.5, -7.3)), K(t, (0, 2.7), (5.5, 1.9))), (K(t, (0, -1.5), (3, -.65)), 0, K(t, (0, 1.5), (3, 1.2))), 42, 1.5, (-.4, -.6, 1.2))
    N = 64
    def orbit(s, t):
        """Vị trí cuộn len khi bay vòng quanh gấu."""
        q = K(t, (.6, 0), (3.6, 1)); a = np.arctan2(-.8, -1.5) + q * 2 * pi * 2; r = 1.7 - .35 * np.sin(q * pi); z = K(t, (.6, 0), (1.2, .75), (2.8, 1.0), (3.6, 0))
        return np.array([r * np.cos(a), r * np.sin(a), z]), a, r
    def s4(s, t, f):
        p, a, r = s.orbit(t); k = K(t, (.8, 1), (3.5, .62)); h, sq = hop(t, 3.6, .3, .22)
        if t < .6: h, sq = 0, K(t, (.2, 1), (.5, .72), (.6, 1.15))
        s.ballat((p[0], p[1], float(gz(p[0], p[1])) - .02 + p[2] + h), k, sq, ((.3, .2, 1), a * 2.5))
        if .7 < t < 3.75:
            ages = np.linspace(0, min(1.25, t - .6) * K(t, (3.3, 1), (3.75, 0.02)), 90); P = []
            for g in ages:
                c, b, rr = s.orbit(t - g); w = float(sm(g / 1.1)); rr = rr * (1 - w) + .56 * w; zz = (c[2] + s.R * k + float(gz(c[0], c[1]))) * (1 - w) + 1.24 * w
                P.append((rr * np.cos(b), rr * np.sin(b), zz))
            s.strand(P)
        n = int(K(t, (1.3, 0), (3.9, s.N))) if t > 1.3 else 0; al = K(t, (3.7, 0), (4.1, 1)); hp = K(t, (4.6, 0), (4.9, 1))
        s.b.show('happy' if t > 4.6 else 'shut' if 1.0 < t < 1.15 or 3.75 < t < 3.9 else 'open', 'smile' if t > 4.1 else 'o', n)
        fol = .5 * np.cos(a) * (1 - al) * K(t, (.3, .3), (.8, 1)) if t > .3 else -.35
        s.pose(f, z=hop(t, .75, .25, .08)[0], sq=hop(t, .75, .25, .08)[1] * (1 + .02 * np.sin(t * 7) * hp), look=(.30 * al * (1 - hp) - .06 * hp - .05, .16 * np.sin(t * 5) * hp, fol),
               L=(K(t, (.5, .2), (1, 1.05), (3.7, 1.0), (4.2, .0)), K(t, (3.7, .1), (4.2, 1.5))), Rr=(K(t, (.5, .1), (1, 1.05), (3.7, 1.0), (4.2, .0)), K(t, (3.7, .1), (4.2, 1.4))),
               brow=(.15, .05), side=.05 * np.sin(a) * (1 - al), swing=.12 * np.sin(t * 9) * K(t, (3.6, 1), (5.2, .15)))
        aim(s.cam, (K(t, (0, -.35), (5.5, .3)), K(t, (0, -7.6), (3.2, -7.6), (5.5, -6.3)), 1.95), (K(t, (0, -.3), (1.2, 0), (3.6, 0), (5.5, -.28)), 0, K(t, (0, 1.2), (3.4, 1.2), (5.5, 1.25))), 44, 1.7, (0, -.5, 1.3))
    def heart(s, q):
        a = 2 * pi * np.asarray(q) + pi; x = 16 * np.sin(a) ** 3; z = 13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a)
        return np.stack([x * .062, -.1 + 0 * x, 3.62 + z * .058], -1)
    def s5(s, t, f):
        z, sq = 0, 1
        for a in (.35, 1.05, 1.75):
            q = hop(t, a, .46, .55); z += q[0]; sq *= q[1]
        g0 = np.array([-1.5, -.8]); k = .62; h = 0; bs = 1
        for a in (.0, .7, 1.4, 2.1):
            q = hop(t, a, .46, .7); h += q[0]; bs *= q[1]
        gp = np.array([*g0, float(gz(*g0)) - .02 + h]); H0 = s.heart(0) - [0, 0, s.R * k]
        if 2.8 < t:
            u = K(t, (2.8, 0), (3.2, 1)); w = K(t, (3.2, 0), (4.6, 1)); v = K(t, (4.6, 0), (5.05, 1))
            up = gp * (1 - u) + H0 * u if t < 3.2 else s.heart(w) - [0, 0, s.R * k]
            gp = up if t < 4.6 else np.array([H0[0] * (1 - v) + 1.45 * v, -.1 - .7 * v, H0[2] * (1 - v ** 2) + (float(gz(1.45, -.8)) - .02) * v ** 2 + hop(t, 5.05, .35, .3)[0]])
            bs = hop(t, 5.05, .35, .3)[1] if t > 4.9 else 1
            if t > 3.25: s.strand(s.heart(np.linspace(0, w, 200)), .042 * (1 + .04 * np.sin(t * 8)))
        s.ballat(gp, k, bs, ((.2, 1, .3), t * 5))
        up = K(t, (.15, 0), (.45, 1), (2.2, 1), (2.6, 0)); wv = K(t, (4.3, 0), (4.6, 1)); lk = K(t, (2.7, 0), (3.1, 1), (4.5, 1), (4.8, 0))
        s.b.show('open' if 2.6 < t < 4.7 and not 3.6 < t < 3.75 else 'happy', 'o' if 3.0 < t < 4.2 else 'smile', 99)
        sway = np.sin(t * 5.2); hx = s.heart(K(t, (3.2, 0), (4.6, 1)))[0]
        s.pose(f, z=z, sq=sq, look=(-.42 * lk - .08 * up, .12 * sway * (1 - lk), .35 * hx * lk), leg=min(z, .4) * 1.1,
               L=(.15 + 1.6 * up + .15 * sway * up, .15 + .5 * lk), Rr=(.15 + 1.6 * up + (1.85 + .36 * np.sin(t * 9)) * wv - .15 * sway * up, .15 + .5 * lk + .1 * wv),
               brow=(.18, .05), side=.06 * sway * (1 - lk), swing=.32 * np.sin(t * 9) * K(t, (0, 1), (2.6, .9), (3.4, .15)))
        aim(s.cam, (K(t, (0, -.7), (3, 0)), K(t, (0, -7.8), (2.2, -8.6), (3.4, -10.3), (6.5, -10.8)), K(t, (0, 1.4), (3.4, 2.2))), (K(t, (0, -.3), (3, 0)), 0, K(t, (0, 1.55), (2.2, 1.6), (3.3, 2.25))), 42, 1.6, (0, -.4, 1.6))

if __name__ == '__main__':
    out, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); step, w, spp = [int(x) for x in (sys.argv[4:] + ['1', '1280', '7'][len(sys.argv) - 4:])]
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
        bpy.context.scene.render.filepath = fn; bpy.ops.render.render(write_still=True); print('OK', f, flush=True)

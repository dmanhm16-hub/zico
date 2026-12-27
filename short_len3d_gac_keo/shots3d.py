# -*- coding: utf-8 -*-
"""Hoạt cảnh 42 shot (3D), bản 2 ~90 s theo nhịp cắt cảnh 2–3,5 s của video mẫu. Mỗi shot: bối cảnh, nhóm hiện, hàm hoạt hình f(S, t, d, sp).

t  : giây trong shot; d: độ dài shot; sp(t): 1 khi giọng đọc đang nói (để nhép miệng).
Toạ độ rừng: kèo ở gốc (y = 0.35), tổ ong dưới kèo; sân nhà lá ở x = 40; phòng học ở x = 80; kênh ở x = 120.
"""
import math

import bpy
from mathutils import Vector

import sets as St
from actors import FX, Bee, Grandma, Grandpa, Mao, heading_to
from lib3d import look_at
from sets import COMB_TOP, COMB_X, POST_A, POST_B, RIVER_X, ROOM_X, WATER_Z, YARD_X, beam_z

NBEES = 18
DOF_K = 0.24


def clamp01(x):
    return max(0.0, min(1.0, x))


def E(x):
    x = clamp01(x)
    return x * x * (3 - 2 * x)


def seg(t, a, b):
    return clamp01((t - a) / (b - a)) if b > a else float(t >= a)


def lerp(a, b, x):
    return a + (b - a) * x


def lerp3(a, b, x):
    return tuple(lerp(p, q, x) for p, q in zip(a, b))


def back_out(x, s=1.7):
    x = clamp01(x) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def pop(t, a, dur=0.25):
    return back_out(seg(t, a, a + dur))


# =================================================================== sân khấu
class Stage:
    def __init__(self):
        self.sky = St.Sky()
        self.forest = St.Forest()
        self.keo = St.Keo()
        self.comb = St.Comb()
        self.yard = St.Yard()
        self.room = St.Room()
        self.river = St.River()
        self.minikeo = self.room.mini
        self.P = St.Props()
        self.jars = [St.Jar(i) for i in range(5)]
        self.mao = Mao()
        self.ong = Grandpa()
        self.ba = Grandma()
        self.bees = [Bee(i) for i in range(NBEES)]
        cam = bpy.data.cameras.new("cam")
        cam.sensor_fit = "HORIZONTAL"
        cam.sensor_width = 36
        cam.dof.use_dof = True
        cam.clip_start = 0.05
        cam.clip_end = 200
        self.cam_ob = bpy.data.objects.new("cam", cam)
        bpy.context.scene.collection.objects.link(self.cam_ob)
        bpy.context.scene.camera = self.cam_ob
        self.groups = ([self.forest, self.keo, self.comb, self.yard, self.room, self.river, self.minikeo, self.mao, self.ong,
                        self.ba] + self.bees + self.jars + self.P.all_groups())
        self.beam_parts = [o for o in self.keo.coll.objects if o.name == "beam"]

    # ---- điều khiển chung
    def setup(self, spec):
        for g in self.groups:
            g.show(False)
            if g.root is not None and g.root.parent is not None and g not in (self.comb,):
                g.root.parent = None
        for name in spec.get("show", []):
            self.named(name).show(True)
        self.sky.preset(spec.get("sky", "day"), {"forest": (0, 0, 0), "yard": (YARD_X, 0, 0),
                                                  "room": (ROOM_X, 0, 0),
                                                  "river": (RIVER_X, 0, 0)}[spec["set"]])
        self.named(spec["set"]).show(True)
        if spec["set"] == "forest":
            self.keo.show(True)
        for i in range(spec.get("bees", 0)):
            self.bees[i].show(True)
        for o in self.beam_parts:
            o.hide_render = not spec.get("beam", True)
        self.comb.set(1.0, 1.0)
        self.mao.bump.scale = (1e-3,) * 3
        self.mao.puff.scale = (1e-3,) * 3
        self.ong.sweat.scale = (1e-3,) * 3
        self.yard.table.location = (YARD_X, 0.25, 0)
        for j in self.jars:
            j.level(1.0)
            j.root.scale = (1, 1, 1)
        for g in self.P.all_groups():
            if g.root is not None:
                g.root.scale = (1, 1, 1)
                g.root.rotation_euler = (0, 0, 0)

    def named(self, n):
        P = self.P
        table = {"forest": self.forest, "yard": self.yard, "room": self.room, "keo": self.keo, "comb": self.comb,
                 "mao": self.mao, "ong": self.ong, "ba": self.ba, "minikeo": self.minikeo,
                 "river": self.river}
        if n in table:
            return table[n]
        if n.startswith("jar"):
            return self.jars[int(n[3:])]
        return getattr(P, n)

    def hold(self, g, hand, loc=(0, 0, 0), rot=(0, 0, 0)):
        g.root.parent = hand
        g.root.location = loc
        g.root.rotation_euler = tuple(math.radians(a) for a in rot)

    def cam(self, pos, target, lens=45, fstop=2.4, focus=None):
        c = self.cam_ob
        # v5: máy quay "sống": rung tay rất nhẹ, đẩy cận nhanh khi chữ nhấn bật lên, rung ở câu chốt,
        # thu nhỏ theo shot (FX lens_k) để nhân vật không bị cắt mép
        T = FX["t"]
        dist = (Vector(target) - Vector(pos)).length
        hx = (math.sin(T * 1.1) * 0.6 + math.sin(T * 2.9 + 1.0) * 0.4) * 0.004 * dist
        hz = (math.sin(T * 1.6 + 2.0) * 0.6 + math.sin(T * 3.7) * 0.4) * 0.003 * dist
        sk = FX["shake"] * 0.012 * dist
        jit = Vector((hx + sk * math.sin(T * 53), 0, hz + sk * math.sin(T * 61 + 1)))
        c.location = Vector(pos) + jit
        look_at(c, Vector(target) + jit * 0.5)
        lens = lens * FX["lens_k"] * (1 + 0.08 * FX["emph"])
        c.data.lens = lens
        c.data.dof.aperture_fstop = fstop * DOF_K     # nhân vật len là đồ chơi nhỏ -> DOF rất nông
        fp = Vector(focus if focus is not None else target)
        c.data.dof.focus_distance = (fp - Vector(pos)).length

    def camm(self, t, d, p0, p1, tg0, tg1=None, lens=45, fstop=2.4, focus=None):
        u = E(t / d) if d > 0 else 0
        self.cam(lerp3(p0, p1, u), lerp3(tg0, tg1 or tg0, u), lens, fstop, focus)

    # ---- ong
    def bee_path(self, i, t, fn, scale=0.3, dt=0.04):
        p = fn(t)
        q = fn(t + dt)
        hd = heading_to(q[0] - p[0], q[1] - p[1]) if math.hypot(q[0] - p[0], q[1] - p[1]) > 1e-4 else 0
        self.bees[i].pose(t, p, heading=hd, scale=scale, bank=(q[0] - p[0]) * 300)

    def bees_orbit(self, idxs, t, c, rx=0.6, ry=0.35, rz=0.2, speed=0.8, scale=0.3):
        for k, i in enumerate(idxs):
            ph = k * 2.39
            sp = speed * (0.8 + 0.4 * ((k * 37) % 10) / 10) * (1 if k % 2 else -1)

            def f(tt, ph=ph, sp=sp, k=k):
                a = tt * sp + ph
                return (c[0] + rx * math.cos(a) * (0.7 + 0.3 * math.sin(k)), c[1] + ry * math.sin(a),
                        c[2] + rz * math.sin(a * 1.7 + k))
            self.bee_path(i, t, f, scale)

    def bees_on_comb(self, idxs, t, grow=1.0, scale=0.2, head=True):
        for k, i in enumerate(idxs):
            u = ((k * 53) % 17) / 17 * 1.6 - 0.8
            v = 0.1 + ((k * 29) % 11) / 13
            if not head and u < -0.25:
                u = -u * 0.6
            u += 0.05 * math.sin(t * 1.3 + k)
            v += 0.04 * math.cos(t * 1.1 + k * 2)
            x, y, z = self.comb.surface(u, v, grow)
            self.bees[i].pose(t, (x, y - 0.02, z), heading=(k * 47) % 360 - 180, scale=scale, flap=k % 3 == 0,
                              pitch=-80)

    def bees_fly(self, idxs, t, p0, p1, dur=1.5, scale=0.3, stagger=0.15, wob=0.15, spread=0.35):
        for k, i in enumerate(idxs):
            off = ((k * 37) % 7 - 3) / 3 * spread, ((k * 11) % 5 - 2) / 2 * spread * 0.5, ((k * 13) % 5 - 2) / 2 * spread

            def f(tt, k=k, off=off):
                u = clamp01((tt - k * stagger) / dur)
                e = E(u)
                b = lerp3((p0[0] + off[0], p0[1] + off[1], p0[2] + off[2]), (p1[0] + off[0] * 0.4,
                                                                               p1[1] + off[1] * 0.4,
                                                                               p1[2] + off[2] * 0.4), e)
                return (b[0], b[1], b[2] + wob * math.sin(tt * 5 + k) * (1 - e * 0.7))
            self.bee_path(i, t, f, scale)


# =================================================================== các shot
COMB_C = (COMB_X + 0.05, 0.22, COMB_TOP - 0.3)


def s00(S, t, d, sp):
    S.ong.pose(t, (-0.75, -0.55, 0), face=22, mood="happy", arm_l=(75 + 8 * math.sin(t * 3), 25), arm_r=(10, 5),
               head=(6, 8, 0))
    S.bees_orbit(range(10), t, COMB_C, 0.75, 0.4, 0.25, 1.0, 0.3)
    S.camm(t, d, (0.15, -3.4, 1.35), (0.05, -2.8, 1.38), (-0.15, 0.0, 1.22), lens=40, fstop=2.8,
           focus=(-0.6, -0.4, 1.3))


def s01(S, t, d, sp):
    S.bees_on_comb(range(10), t)
    S.bees_fly(range(10, 14), t, (1.6, -0.3, 2.2), (0.3, 0.2, 1.55), dur=1.6, scale=0.28, stagger=0.35)
    S.camm(t, d, (0.75, -1.3, 1.42), (0.5, -1.15, 1.5), (0.1, 0.3, 1.5), (0.12, 0.3, 1.52), lens=50, fstop=2.0)


def s02(S, t, d, sp):
    hit = 0.55 * d
    k = seg(t, hit, hit + 0.12)
    walk = 1.0 if t < 0.4 * d else 0.0
    x = lerp(1.05, 0.62, E(t / (0.45 * d)))
    x += 0.22 * E(seg(t, hit, hit + 0.3))
    S.mao.pose(t, (x, -0.45, 0), face=-30 + 25 * k, walk=walk * 0.6, mood="shock" if t > hit else "neutral",
               arm_l=(lerp(10, 120, k), lerp(0, 40, k)), arm_r=(lerp(10, 120, k), lerp(0, 40, k)),
               jump=0.12 * math.sin(math.pi * seg(t, hit, hit + 0.35)), head=(lerp(0, -12, k), 0, -8))
    if t > hit:
        S.mao.bump.scale = (back_out(seg(t, hit, hit + 0.25)),) * 3
    # ong lao vào mặt Mão
    S.bees_orbit(range(4), t, COMB_C, 0.5, 0.3, 0.2, 1.2, 0.28)

    def f(tt):
        u = E(seg(tt, 0.25 * d, hit))
        p = lerp3((0.25, 0.1, 1.55), (x - 0.15, -0.72, 1.0), u)
        if tt > hit:
            p = lerp3(p, (x - 0.45, -0.9, 1.4), E(seg(tt, hit, d)))
        return p
    S.bee_path(4, t, f, 0.42)
    S.camm(t, d, (0.95, -2.05, 1.02), (0.95, -1.95, 1.02), (0.62, -0.4, 0.86), lens=45, fstop=2.4,
           focus=(x, -0.45, 0.85))


def _jar_in_hands(S, who, t, lift, jar):
    """Đặt hũ mật trước ngực nhân vật (hai tay ôm)."""
    r = who.root.location
    z = 0.95 + 0.25 * lift
    jar.root.location = (r[0], r[1] - 0.33, z)
    jar.root.scale = (1.3, 1.3, 1.3)


def s03(S, t, d, sp):
    tx = YARD_X
    for i, x in enumerate((-0.48, -0.16, 0.16, 0.48)):
        S.jars[i].root.location = (tx + x, 0.12, 0.69)
    lift = E(seg(t, 0.25 * d, 0.62 * d))
    S.ong.pose(t, (tx, 0.75, 0), mood="happy", arm_l=(14, 45 + 20 * lift), arm_r=(14, 45 + 20 * lift),
               head=(4 * math.sin(t * 2), 0, -3))
    _jar_in_hands(S, S.ong, t, lift, S.jars[4])
    S.jars[4].root.location = (tx, 0.4, 0.6 + 0.1 * lift)
    S.camm(t, d, (tx + 0.1, -2.5, 1.3), (tx + 0.05, -1.95, 1.32), (tx, 0.4, 1.08), lens=42, fstop=2.8,
           focus=(tx, 0.42, 1.2))


def s04(S, t, d, sp):
    x = YARD_X + 0.6
    w = math.sin(t * 13) * 25
    S.mao.pose(t, (x, -0.3, 0), face=-8, talk=sp(t), mood="neutral", arm_r=(150 + w * 0.3, 10 + w * 0.6),
               arm_l=(12, 0), head=(-6, -5, -4), jump=0.05 * abs(math.sin(t * 6)))
    S.camm(t, d, (x - 0.05, -1.75, 0.92), (x - 0.05, -1.6, 0.92), (x, -0.3, 0.8), lens=50, fstop=2.0)


def s05(S, t, d, sp):
    S.bees[0].pose(t, (0.1 + 0.05 * math.sin(t * 2), -0.95, 1.42 + 0.03 * math.sin(t * 3)),
                   heading=38 + 10 * math.sin(t * 1.5), scale=1.0, bank=8 * math.sin(t * 2), pitch=-8)
    S.bees_orbit(range(1, 9), t, COMB_C, 0.7, 0.35, 0.25, 1.1, 0.3)
    S.camm(t, d, (0.15, -1.95, 1.47), (0.15, -1.82, 1.46), (0.15, -0.95, 1.36), lens=50, fstop=1.8,
           focus=(0.1, -0.95, 1.42))


def s06(S, t, d, sp):
    u = E(seg(t, 0, 0.75 * d))
    x = lerp(-2.4, -0.4, u)
    walking = 1.0 if t < 0.75 * d else 0.0
    bump = math.sin(math.pi * seg(t, 0.78 * d, 0.95 * d))
    S.ong.pose(t, (x, -0.35, 0), face=70 * (1 - seg(t, 0.75 * d, 0.95 * d)) + 10, walk=walking * 0.7,
               mood="happy", arm_r=(150, 10), arm_l=(10, 0), squash=1 - 0.05 * bump)
    # khúc tràm trên vai
    S.P.log.root.location = (x + 0.0, -0.38, 1.62 - 0.04 * bump)
    S.P.log.root.rotation_euler = (0, math.radians(8), math.radians(lerp(70, 10, seg(t, 0.75 * d, 0.95 * d))))
    S.camm(t, d, (-0.7, -4.0, 1.4), (-0.2, -3.6, 1.4), (-0.8, 0.0, 1.05), (-0.25, 0.0, 1.08), lens=36, fstop=3.2,
           focus=(x, -0.35, 1.2))


def s07(S, t, d, sp):
    S.ong.pose(t, (-0.3, -0.15, 0), face=8, mood="happy", arm_l=(22, 75), arm_r=(22, 75), head=(5, 0, -2))
    S.P.log.root.location = (-0.3, -0.58, 1.05 + 0.02 * math.sin(t * 3))
    S.P.log.root.rotation_euler = (0, math.radians(-4), 0)
    S.P.log.root.scale = (0.75, 1, 1)
    S.mao.pose(t, (0.45, -0.85, 0), face=-35, mood="neutral", head=(0, 0, -16), look=(0, 1), arm_l=(10, 0),
               arm_r=(10, 0))
    S.camm(t, d, (0.15, -2.75, 1.2), (0.1, -2.5, 1.22), (-0.05, -0.3, 1.08), lens=42, fstop=2.6,
           focus=(-0.3, -0.5, 1.2))


def s08(S, t, d, sp):
    k = E(seg(t, 0.05 * d, 0.45 * d))
    back = 1 - seg(t, 0.55 * d, 0.85 * d)
    face = 180 - 175 * E(seg(t, 0.55 * d, 0.85 * d))
    S.ong.pose(t, (0.05, -0.05 - 0.35 * (1 - back), 0), face=face, mood="happy",
               arm_l=(lerp(20, 165, k * back), lerp(70, 10, k)), arm_r=(lerp(20, 165, k * back), lerp(70, 10, k)),
               head=(0, 0, -15 * k * back), walk=0.4 if 0.55 * d < t < 0.85 * d else 0)
    # khúc tràm: từ tay ông lên chạc kèo
    start = (0.05, 0.35, 1.25)
    mid = ((POST_A[0] + POST_B[0]) / 2, 0.35, (POST_A[2] + POST_B[2]) / 2 + 0.05)
    S.P.log.root.location = lerp3(start, mid, k)
    ang = math.degrees(math.atan2(POST_B[2] - POST_A[2], POST_B[0] - POST_A[0]))
    S.P.log.root.rotation_euler = (0, math.radians(-ang * k), 0)
    S.P.log.root.scale = (0.98, 1, 1)
    S.camm(t, d, (0.25, -3.7, 1.55), (0.2, -3.4, 1.55), (0.05, 0.2, 1.35), lens=38, fstop=3.5)


def s09(S, t, d, sp):
    a = seg(t, 0.0, 0.35 * d)
    b = seg(t, 0.35 * d, 0.6 * d)
    c = seg(t, 0.6 * d, d)
    if t < 0.35 * d:
        al, ar = (12, 0), (lerp(10, 165, E(a * 2)), 10)
    elif t < 0.6 * d:
        al, ar = (lerp(10, 150, E(b * 2)), 25), (lerp(165, 10, E(b * 2)), 10)
    else:
        al, ar = (lerp(150, 90, E(c * 2)), lerp(25, 60, E(c * 2)) + 10 * math.sin(t * 4)), (10, 0)
    S.ong.pose(t, (0.15, -0.12, 0), face=-5, mood="happy" if t < 0.35 * d else "neutral", arm_l=al, arm_r=ar,
               head=(0, 0, -12 if 0.35 * d < t < 0.6 * d else 0), look=(0, 1 if t > 0.35 * d else 0))
    S.bees_fly(range(6), t, (-2.2, 0.6, 1.75), (2.4, 0.2, 1.65), dur=1.4, scale=0.28, stagger=0.3)
    S.bees_on_comb(range(6, 12), t, grow=0.35, scale=0.18)
    S.comb.set(0.35, 1.0)
    S.camm(t, d, (0.35, -2.8, 1.4), (0.2, -2.5, 1.45), (0.12, 0.1, 1.38), lens=40, fstop=2.8,
           focus=(0.15, -0.12, 1.35))


def s10(S, t, d, sp):
    sw = math.sin(t * 6.5)
    S.mao.pose(t, (0.65, -0.45, 0), face=-15, talk=sp(t), mood="neutral", arm_r=(115 + 35 * sw, 30 + 20 * sw),
               arm_l=(15, 10), head=(8, -10, -6), look=(-1, 1), jump=0.04 * abs(sw))
    S.hold(S.P.net, S.mao.hand_r, (0, -0.02, 0.0), (180, 0, 0))
    S.P.net.root.scale = (0.7, 0.7, 0.7)
    S.bees_orbit(range(5), t, (0.35, -0.6, 1.45), 0.5, 0.3, 0.2, 2.2, 0.3)
    S.camm(t, d, (0.75, -2.15, 1.05), (0.72, -2.0, 1.05), (0.6, -0.35, 0.98), lens=40, fstop=2.4,
           focus=(0.65, -0.45, 0.9))


def s11(S, t, d, sp):
    shake = math.sin(t * 16) * 22 * (1 - seg(t, 0.7 * d, d) * 0.6)
    S.ong.pose(t, (0, -0.1, 0), face=0, talk=sp(t), mood="neutral", head=(0, shake, 0),
               arm_r=(25, 75 + 12 * math.sin(t * 20)), arm_l=(10, 0))
    S.camm(t, d, (0.0, -1.5, 1.52), (0.0, -1.38, 1.52), (0.0, -0.1, 1.34), lens=50, fstop=2.0)


def s12(S, t, d, sp):
    S.comb.set(0.25 * E(seg(t, 0.55 * d, d)) + 1e-3, 1.0)
    S.bees_fly(range(16), t, (3.2, 1.5, 2.6), (COMB_X + 0.05, 0.25, 1.62), dur=1.5, scale=0.24, stagger=0.09,
               spread=0.45)
    peek = E(seg(t, 0.1 * d, 0.4 * d))
    S.ong.pose(t, (-0.95, -1.0, 0), face=20, mood="neutral", jump=-0.45 + 0.2 * peek, head=(10, 15, 0),
               look=(1, 1), arm_l=(10, 0), arm_r=(10, 0))
    S.mao.pose(t, (-0.38, -1.2, 0), face=25, mood="shock" if t > 0.6 * d else "neutral",
               jump=-0.2 + 0.15 * peek, head=(-8, 12, -5), look=(1, 1))
    S.P.bush.root.location = (-0.62, -1.45, 0)
    S.camm(t, d, (-0.65, -3.7, 1.2), (-0.5, -3.5, 1.25), (0.0, 0.2, 1.4), lens=38, fstop=4.0,
           focus=(-0.7, -1.2, 1.0))


def s13(S, t, d, sp):
    bx, by, bz = -1.9, -1.4, 1.5
    S.P.branch.root.location = (bx, by, bz)
    S.P.branch.root.rotation_euler = (0, 0, math.radians(-8))
    for k in range(5):
        def f(tt, k=k):
            j = (k * 2 + int(tt * 0.8 + k * 0.3)) % 5
            j2 = (j + 1) % 5
            u = E(((tt * 0.8 + k * 0.3) % 1) * 2.5 - 1.5)
            xa = bx + (-0.7, -0.35, 0.0, 0.32, 0.7)[j]
            xb = bx + (-0.7, -0.35, 0.0, 0.32, 0.7)[j2]
            return (lerp(xa, xb, u), by - 0.09, bz - 0.06 + 0.12 * math.sin(math.pi * u))
        S.bee_path(k, t, f, 0.28)
    S.camm(t, d, (bx - 0.3, by - 1.25, bz + 0.05), (bx + 0.25, by - 1.2, bz + 0.05), (bx - 0.2, by, bz - 0.05),
           (bx + 0.25, by, bz - 0.05), lens=50, fstop=2.0)


def s14(S, t, d, sp):
    g = lerp(0.3, 1.0, E(seg(t, 0.05 * d, 0.9 * d)))
    S.comb.set(g, 1.0)
    S.P.cal.root.location = (POST_A[0] + 0.0, 0.26, 1.12)
    for i, pg in enumerate(S.P.cal_pages):
        on = (i == 0 and t < 0.33 * d) or (i == 1 and 0.33 * d <= t < 0.66 * d) or (i == 2 and t >= 0.66 * d)
        pg.scale = (1, 1, 1) if on else (1e-3,) * 3
    S.P.cal.root.scale = (1 + 0.08 * math.sin(math.pi * seg((t % (0.33 * d)), 0, 0.15)),) * 3
    S.bees_on_comb(range(int(4 + 10 * g)), t, grow=g, scale=0.2)
    S.mao.pose(t, (0.62, -0.85, 0), face=-28, mood="shock" if t > 0.85 * d else "neutral", head=(0, 0, -14),
               look=(-1, 1), arm_l=(10, 0), arm_r=(10, 0))
    S.camm(t, d, (0.3, -2.75, 1.3), (0.25, -2.5, 1.32), (0.05, 0.15, 1.3), lens=40, fstop=3.0)


def s15(S, t, d, sp):
    rub = math.sin(t * 22) * 10
    S.mao.pose(t, (0.6, -0.35, 0), face=-5, talk=sp(t), mood="happy", arm_l=(28 + rub, 70), arm_r=(28 - rub, 70),
               head=(8 * math.sin(t * 3), 0, -5), jump=0.03 * abs(math.sin(t * 5)))
    S.camm(t, d, (0.62, -1.95, 0.98), (0.62, -1.8, 0.98), (0.6, -0.35, 0.8), lens=48, fstop=2.0)


def s16(S, t, d, sp):
    wave = math.sin(t * 5)
    S.ong.pose(t, (-0.55, -0.3, 0), face=35, mood="neutral", arm_l=(40 + 25 * wave, 80), arm_r=(10, 0),
               head=(0, 10, -8))
    S.hold(S.P.torch, S.ong.hand_l, (0, -0.03, 0.0), (180, 0, 0))
    bpy.context.view_layer.update()
    tip = S.ong.hand_l.matrix_world @ Vector((0, -0.03, -0.45))     # đầu bó un đang cháy
    goal = (COMB_X + 0.25, 0.3, 2.15)                               # khói cuộn qua tổ rồi bay lên
    for i, g in enumerate(S.P.smoke):
        ph = (t * 0.6 + i / len(S.P.smoke)) % 1
        g.show(True)
        e = ph ** 0.8
        p = lerp3(tuple(tip), goal, e)
        g.root.location = (p[0] + 0.07 * math.sin(t * 2.3 + i * 1.7) * e, p[1] + 0.05 * math.cos(i),
                           p[2] + 0.12 * math.sin(math.pi * e))
        sc = (0.25 + 1.2 * ph) * (1 - E(seg(ph, 0.8, 1.0)))
        g.root.scale = (sc, sc, sc)
    S.bees_fly(range(10), t, (COMB_X, 0.2, 1.55), (2.6, 0.6, 2.2), dur=1.4, scale=0.26, stagger=0.12, spread=0.5)
    S.camm(t, d, (0.25, -3.0, 1.45), (0.2, -2.7, 1.48), (-0.05, 0.1, 1.42), lens=40, fstop=2.8,
           focus=(-0.2, -0.2, 1.4))


def s17(S, t, d, sp):
    cut = seg(t, 0.4 * d, 0.75 * d)
    drop = E(seg(t, 0.75 * d, d))
    S.comb.set(1.0, 1.0, head_off=(-0.05 * drop, -0.1 * drop, -0.45 * drop))
    hx, hy, hz = COMB_X - 0.22, 0.2, COMB_TOP - 0.15
    S.P.knife.root.location = (hx + 0.12 - 0.05 * cut, hy - 0.06, hz + 0.15 - 0.35 * E(cut))
    S.P.knife.root.rotation_euler = (math.radians(-15), math.radians(-30 + 20 * cut), 0)
    S.ong.pose(t, (-0.95, -0.35, 0), face=40, mood="neutral", arm_l=(70, 70), head=(0, 15, -10))
    S.mao.pose(t, (-0.1, -0.25, 0), face=10, mood="happy" if drop > 0.5 else "neutral", arm_l=(165, 0),
               arm_r=(165, 0), head=(0, 0, -15), look=(0, 1))
    S.P.basin.root.location = (-0.1, -0.27, 1.38)
    S.bees_on_comb(range(8), t, scale=0.18, head=False)
    S.camm(t, d, (-0.05, -1.55, 1.5), (-0.05, -1.45, 1.5), (-0.05, 0.2, 1.42), lens=45, fstop=2.2)


def s18(S, t, d, sp):
    S.comb.set(1.0, 1e-3)
    S.ong.pose(t, (-0.6, -0.45, 0), face=25, mood="neutral", arm_l=(65 + 5 * math.sin(t * 3), 45), arm_r=(10, 0),
               head=(5, 10, -5), look=(1, 1))
    S.bees_on_comb(range(10), t, scale=0.19, head=False)
    S.bees_fly(range(10, 13), t, (1.8, -0.4, 2.0), (0.4, 0.2, 1.5), dur=1.5, scale=0.26, stagger=0.4)
    S.camm(t, d, (0.1, -2.4, 1.45), (0.05, -2.2, 1.46), (-0.05, 0.15, 1.42), lens=42, fstop=2.6,
           focus=(0.2, 0.2, 1.45))


def s19(S, t, d, sp):
    h = back_out(seg(t, 0.1 * d, 0.7 * d), 1.2)
    S.comb.set(1.0, max(1e-3, h))
    S.ong.pose(t, (-0.65, -0.45, 0), face=20, mood="happy", arm_r=(150 + 10 * math.sin(t * 8), 20), arm_l=(10, 0),
               head=(8 * math.sin(t * 2), 0, 0))
    S.mao.pose(t, (0.75, -0.65, 0), face=-25, mood="happy", jump=0.12 * abs(math.sin(t * 6)),
               arm_l=(140, 10), arm_r=(140, 10))
    S.bees_on_comb(range(12), t, scale=0.19)
    S.bees_orbit(range(12, 16), t, COMB_C, 0.8, 0.4, 0.25, 1.0, 0.27)
    S.camm(t, d, (0.1, -3.1, 1.4), (0.05, -2.8, 1.42), (0.0, 0.05, 1.3), lens=38, fstop=3.2)


def s20(S, t, d, sp):
    tx = YARD_X
    for i, x in enumerate((-0.48, -0.16, 0.16, 0.48)):
        S.jars[i].root.location = (tx + x, 0.12, 0.69)
        S.jars[i].level(max(1e-3, E(seg(t, 0.1 * d + i * 0.18 * d, 0.3 * d + i * 0.18 * d))))
    k = min(3, int(t / (0.22 * d)))
    px = tx - 0.48 + 0.32 * k
    S.P.pot.root.location = (px + 0.12, 0.16, 0.9)
    S.P.pot.root.rotation_euler = (0, math.radians(-50 - 8 * math.sin(t * 6)), 0)
    S.P.pot.root.scale = (0.85, 0.85, 0.85)
    S.ong.pose(t, (px + 0.5, 0.62, 0), face=-28, mood="happy", arm_r=(-5, 70), arm_l=(15, 55),
               head=(0, -12, -14), look=(-1, -1))
    S.mao.pose(t, (tx + 0.95, -0.3, 0), face=-35, mood="happy", arm_r=(10, 0),
               arm_l=(100, 30 + 15 * math.sin(t * 9)), head=(0, -10, -5))
    S.camm(t, d, (tx + 0.1, -2.0, 1.22), (tx + 0.1, -1.85, 1.22), (tx + 0.05, 0.2, 0.95), lens=40, fstop=2.8,
           focus=(tx, 0.12, 0.85))


def s21(S, t, d, sp):
    tx = YARD_X
    S.ong.pose(t, (tx - 0.1, 0.6, 0), mood="happy", arm_l=(14, 65), arm_r=(14, 65), head=(6 * math.sin(t * 3), 0, 0))
    S.jars[4].root.location = (tx - 0.1, 0.27, 0.64)
    S.jars[4].root.scale = (1.3,) * 3
    for i, g in enumerate(S.P.coins):
        a = (0.5 + 0.12 * i) * d
        if t > a:
            g.show(True)
            p = pop(t, a, 0.3)
            g.root.location = (tx - 0.45 + 0.35 * i, 0.15, 1.75 + 0.1 * math.sin(t * 3 + i))
            g.root.scale = (p * 1.2,) * 3
            g.root.rotation_euler = (0, 0, t * 6 + i)
        else:
            g.show(False)
    S.mao.pose(t, (tx + 0.75, -0.25, 0), face=-30, mood="happy", jump=0.15 * abs(math.sin(t * 7)),
               arm_l=(150, 10), arm_r=(150, 10))
    S.camm(t, d, (tx + 0.25, -2.4, 1.35), (tx + 0.2, -2.2, 1.36), (tx + 0.15, 0.2, 1.22), lens=40, fstop=2.8,
           focus=(tx, 0.3, 1.3))


def s22(S, t, d, sp):
    tx = YARD_X
    wipe = seg(t, 0.3 * d, 0.75 * d)
    up = math.sin(math.pi * wipe)
    S.ong.pose(t, (tx, 0.55, 0), mood="sad", arm_r=(lerp(8, 16, up) + 9 * math.sin(t * 13) * up, lerp(0, 168, up)),
               arm_l=(8, 0), head=(-6 + 6 * up, 0, 6 + 6 * up), lean=6 * seg(t, 0.6 * d, d))
    S.ong.sweat.scale = (back_out(seg(t, 0.1 * d, 0.3 * d)),) * 3
    S.ong.sweat.location = (0.21, -0.2, 0.42 - 0.12 * seg(t, 0.3 * d, d))
    S.yard.table.location = (tx + 3, 0.25, 0)
    S.camm(t, d, (tx, -1.25, 1.5), (tx, -1.15, 1.5), (tx, 0.55, 1.33), lens=50, fstop=2.0)


def s23(S, t, d, sp):
    fx = 0.55
    S.P.fire.root.location = (fx, -0.35, 0)
    out = seg(t, 0.55 * d, d)
    for i, f in enumerate(S.P.flames):
        fl = 1 + 0.15 * math.sin(t * 17 + i * 2)
        s = max(1e-3, (1 - out) * fl)
        f.scale = (s, s, s * (1 + 0.1 * math.sin(t * 11 + i)))
    run = E(seg(t, 0, 0.45 * d))
    x = lerp(-1.4, 0.05, run)
    throw = seg(t, 0.4 * d, 0.6 * d)
    S.ong.pose(t, (x, -0.4, 0), face=lerp(75, 50, run), walk=1.2 if run < 1 else 0, mood="shock",
               arm_l=(lerp(20, 60, throw), lerp(60, 120, throw)), arm_r=(lerp(20, 60, throw), lerp(60, 120, throw)),
               lean=8)
    S.P.bucket.root.location = (x + 0.33, -0.5, 0.75 + 0.2 * throw)
    S.P.bucket.root.rotation_euler = (0, math.radians(-100 * throw), 0)
    for i, g in enumerate(S.P.splash):
        if t > 0.5 * d:
            g.show(True)
            u = seg(t, 0.5 * d, 0.85 * d)
            g.root.location = (x + 0.45 + u * (0.15 + 0.03 * i), -0.5 + 0.03 * (i - 5), 1.0 + 0.5 * u - 1.6 * u * u
                               + 0.02 * i)
            s = 1 - seg(t, 0.8 * d, 0.95 * d) + 1e-3
            g.root.scale = (s, s, s)
        else:
            g.show(False)
    S.camm(t, d, (-0.1, -2.9, 1.05), (0.05, -2.7, 1.05), (0.1, -0.2, 0.75), lens=36, fstop=3.0,
           focus=(0.3, -0.4, 0.7))


def s24(S, t, d, sp):
    S.P.cloud.root.location = (0.15, 0.3, 2.75 + 0.03 * math.sin(t * 2))
    for i, dr in enumerate(S.P.drops):
        ph = (t * 1.6 + (i * 0.37) % 1) % 1
        dr.location = (-0.6 + (i * 0.061) % 1.3, -0.1 + (i * 0.13) % 0.4 - 0.2, -0.2 - ph * 2.6)
    S.bees_fly(range(6), t, (COMB_X, 0.15, 1.5), (2.8, -0.2, 2.0), dur=1.1, scale=0.26, stagger=0.1, spread=0.4)
    S.mao.pose(t, (0.8, -0.95, 0), face=-25, mood="sad", head=(10, 0, -12), look=(-1, 1), arm_l=(10, 0),
               arm_r=(10, 0))
    S.comb.set(0.8, 1.0)
    S.camm(t, d, (0.45, -3.1, 1.35), (0.4, -2.9, 1.38), (0.25, 0.0, 1.55), lens=36, fstop=3.2,
           focus=(0.6, -0.6, 1.2))


def s25(S, t, d, sp):
    hit = 0.35 * d
    k = seg(t, hit, hit + 0.15)
    S.mao.pose(t, (0, -0.1, 0), face=0, talk=sp(t) if t < hit else 0, mood="shock" if t > hit else "neutral",
               arm_r=(lerp(10, 120, k), lerp(0, 75, k)), arm_l=(lerp(10, 40, k), 0),
               jump=0.12 * abs(math.sin((t - hit) * 7)) * (t > hit), head=(lerp(0, 10, k), 0, 0))
    S.mao.bump.scale = (1.35 * back_out(seg(t, hit, hit + 0.3)) + 1e-3,) * 3

    def f(tt):
        u = E(seg(tt, 0.05 * d, hit))
        p = lerp3((-1.0, -0.9, 1.4), (-0.25, -0.38, 0.75), u)
        if tt > hit:
            p = lerp3(p, (-0.9, -0.8, 1.5), E(seg(tt, hit, d)))
        return p
    S.bees[0].show(True)
    S.bee_path(0, t, f, 0.45)
    S.camm(t, d, (0.0, -1.6, 0.98), (0.0, -1.48, 0.98), (0.0, -0.1, 0.86), lens=50, fstop=2.0)


def s26(S, t, d, sp):
    tx = YARD_X
    S.ba.pose(t, (tx + 0.15, 0.75, 0), face=-10, mood="happy", arm_r=(25 + 12 * math.sin(t * 8), 70),
              arm_l=(15, 30), head=(6 * math.sin(t * 2), 0, -10))
    S.P.pot.root.location = (tx + 0.15, 0.25, 0.69)
    S.jars[0].root.location = (tx - 0.45, 0.15, 0.69)
    S.jars[0].root.scale = (pop(t, 0.1),) * 3
    S.P.wax.root.location = (tx + 0.55, 0.05, 0.69)
    S.P.wax.root.scale = (pop(t, 0.5 * d),) * 3
    for i, g in enumerate(S.P.steam[:3]):
        g.show(True)
        ph = (t * 0.7 + i / 3) % 1
        g.root.location = (tx + 0.15 + 0.05 * math.sin(t * 3 + i), 0.25, 0.95 + ph * 0.5)
        g.root.scale = ((0.6 + ph) * (1 - ph),) * 3
    S.camm(t, d, (tx + 0.15, -1.95, 1.22), (tx + 0.1, -1.8, 1.22), (tx + 0.05, 0.25, 0.98), lens=40, fstop=2.8)


def s27(S, t, d, sp):
    tx = YARD_X
    S.yard.table.location = (tx + 3, 0.25, 0)
    S.ba.pose(t, (tx - 0.05, 0.35, 0), face=25, mood="happy", arm_l=(25, 80), arm_r=(25, 80),
              head=(0, 10, -8))
    S.P.pan.root.location = (tx + 0.05, -0.02, 0.98 + 0.03 * math.sin(t * 9))
    for i, g in enumerate(S.P.steam[:4]):
        g.show(True)
        ph = (t * 0.8 + i / 4) % 1
        g.root.location = (tx + 0.05 + 0.12 * math.sin(t * 2 + i * 1.7), -0.12 + 0.05 * math.cos(i), 1.05 + ph * 0.7)
        g.root.scale = ((0.4 + ph * 0.9) * (1 - ph),) * 3
    lean = math.sin(math.pi * seg(t, 0.15 * d, 0.85 * d))
    S.mao.pose(t, (tx + 0.6, -0.25, 0), face=-45, talk=0, mood="happy", lean=18 * lean, head=(10 * lean, 0, -10),
               arm_l=(10, 0), arm_r=(10, 0), jump=0.03 * math.sin(t * 12) * lean)
    S.camm(t, d, (tx + 0.35, -1.8, 1.2), (tx + 0.3, -1.65, 1.2), (tx + 0.25, 0.1, 1.0), lens=45, fstop=2.4,
           focus=(tx + 0.1, 0.0, 1.0))


def s28(S, t, d, sp):
    tx = YARD_X
    S.ong.pose(t, (tx - 0.6, 0.75, 0), face=15, mood="happy", arm_r=(120, 20), arm_l=(10, 0))
    S.ba.pose(t, (tx + 0.6, 0.8, 0), face=-15, mood="happy", arm_l=(120, 20), arm_r=(10, 0))
    S.mao.pose(t, (tx + 0.95, -0.25, 0), face=-25, mood="happy", jump=0.1 * abs(math.sin(t * 8)),
               arm_l=(150, 10), arm_r=(150, 10))
    S.jars[0].root.location = (tx - 0.4, 0.15, 0.69)
    S.jars[0].root.scale = (pop(t, 0.05),) * 3
    S.P.wax.root.location = (tx + 0.0, 0.15, 0.69)
    S.P.wax.root.scale = (pop(t, 0.3),) * 3
    S.P.pan.root.location = (tx + 0.42, 0.1, 0.69)
    S.P.pan.root.scale = (pop(t, 0.55) * 0.9,) * 3
    S.camm(t, d, (tx + 0.1, -2.75, 1.45), (tx + 0.1, -2.6, 1.45), (tx + 0.1, 0.4, 1.02), lens=36, fstop=3.2)


def s29(S, t, d, sp):
    tx = YARD_X
    S.yard.table.location = (tx + 3, 0.25, 0)
    stroke = math.sin(t * 4) * 6
    S.ong.pose(t, (tx + 0.15, 0.7, 0), face=-12, talk=sp(t), mood="neutral", arm_r=(46 + stroke * 0.6, 142 + stroke),
               arm_l=(10, 0), head=(5, -8, -3))
    S.mao.pose(t, (tx - 0.55, 0.05, 0), face=40, mood="neutral", head=(0, 10, -12 + 6 * math.sin(t * 3)),
               look=(1, 1), arm_l=(10, 0), arm_r=(10, 0))
    S.camm(t, d, (tx - 0.05, -2.15, 1.28), (tx - 0.05, -1.75, 1.3), (tx - 0.05, 0.4, 1.12), lens=40, fstop=2.6,
           focus=(tx + 0.15, 0.6, 1.3))


def s30(S, t, d, sp):
    tx = YARD_X
    S.yard.table.location = (tx + 3, 0.25, 0)
    g = math.sin(t * 2.5)
    S.ong.pose(t, (tx, 0.75, 0), face=-5, talk=sp(t), mood="neutral" if t < 0.75 * d else "happy",
               arm_l=(35 + 15 * g, 70), arm_r=(10, 0), head=(6 * g, 0, -2))
    S.bees_fly([0], t, (tx - 2.5, 2.0, 1.9), (tx + 2.5, 1.6, 1.7), dur=2.0, scale=0.3)
    S.camm(t, d, (tx - 0.05, -1.3, 1.52), (tx - 0.05, -1.15, 1.52), (tx, 0.75, 1.35), lens=52, fstop=2.0)


def s31(S, t, d, sp):
    rx = ROOM_X
    place = E(seg(t, 0.1 * d, 0.42 * d))
    turn = E(seg(t, 0.45 * d, 0.65 * d))
    S.mao.pose(t, (rx + 0.15, 0.12, 0), face=lerp(140, 360, turn), mood="happy" if turn > 0.5 else "neutral",
               arm_l=(lerp(25, 30, place) + 20 * math.sin(t * 15) * (turn > 0.9), lerp(80, 110, place)),
               arm_r=(lerp(25, 30, place) - 20 * math.sin(t * 15) * (turn > 0.9), lerp(80, 110, place)),
               head=(0, 0, -10 * (1 - turn)))
    m = S.minikeo
    m.show(True)
    p0 = (rx + 0.15, -0.18, 0.62)
    p1 = (rx + 0.1, 0.85, 0.65)
    m.root.location = lerp3(p0, p1, place) if t < 0.45 * d else p1
    m.root.location = (m.root.location[0], m.root.location[1], m.root.location[2] + 0.12 * math.sin(math.pi * place))
    S.camm(t, d, (rx + 0.35, -1.75, 1.1), (rx + 0.3, -1.55, 1.1), (rx + 0.2, 0.5, 0.85), lens=40, fstop=2.6,
           focus=(rx + 0.15, 0.2, 0.85))


def s32(S, t, d, sp):
    rx = ROOM_X
    S.minikeo.root.location = (rx + 0.1, 0.85, 0.65)
    k = E(seg(t, 0, 0.45 * d))
    S.ong.pose(t, (rx + lerp(1.6, 0.95, k), 0.4, 0), face=-35, walk=0.6 if k < 1 else 0, talk=sp(t),
               mood="neutral", head=(lerp(0, -15, k), -15, 0), look=(-1, 0), lean=8 * k, arm_r=(10, 0),
               arm_l=(10, 0))
    S.mao.pose(t, (rx + 0.15, 0.15, 0), face=25, mood="neutral", head=(0, 10, -5), look=(1, 1))
    S.camm(t, d, (rx + 0.75, -1.8, 1.38), (rx + 0.75, -1.65, 1.38), (rx + 0.8, 0.4, 1.2), lens=40, fstop=2.6,
           focus=(rx + 1.0, 0.4, 1.35))


def s33(S, t, d, sp):
    rx = ROOM_X
    S.minikeo.root.location = (rx + 0.1, 0.85, 0.65)
    arr = d - 2.4
    land = d - 1.6
    boing = d - 1.1
    shock = t > boing
    back = E(seg(t, boing, boing + 0.3))            # quay lại nhìn máy quay sau tiếng "boing"
    look = E(seg(t, arr, arr + 0.45))               # quay sang nhìn con ong bay tới bàn học
    S.mao.pose(t, (rx + 0.2, 0.15, 0), face=lerp(lerp(20, 105, look), 5, back),
               talk=sp(t), mood="happy" if shock else "neutral",
               arm_l=(lerp(15, 150, back), 10), arm_r=(lerp(15, 150, back), 10),
               jump=0.12 * abs(math.sin((t - boing) * 8)) * shock, head=(8 * math.sin(t * 2), 0, -3))
    S.ong.pose(t, (rx + 0.95, 0.4, 0), face=lerp(lerp(-30, -110, look), -18, back),
               mood="shock" if boing < t < boing + 0.55 else ("happy" if shock else "neutral"),
               head=(-12 if t < arr else 0, 0, 0), arm_r=(10, 0), arm_l=(lerp(10, 60, back), lerp(0, 90, back)),
               lean=4)

    def f(tt):
        u = E(seg(tt, arr, land))
        p = lerp3((rx - 0.9, 1.3, 1.6), (rx - 0.3, 0.7, 0.7), u)
        return (p[0], p[1], p[2] + 0.15 * math.sin(math.pi * u))
    S.bees[0].show(t > arr)
    S.bee_path(0, t, f, 0.42)
    if t > land:
        S.bees[0].pose(t, (rx - 0.3, 0.7, 0.7 + 0.04 * math.sin(math.pi * seg(t, boing, boing + 0.3))),
                       heading=-25, scale=0.42, flap=t < boing + 0.3)
    S.camm(t, d, (rx + 0.55, -2.05, 1.2), (rx + 0.45, -1.5, 1.15), (rx + 0.5, 0.5, 0.95), (rx + 0.42, 0.55, 0.92),
           lens=38, fstop=2.8, focus=(rx + 0.4, 0.3, 0.95))


# ------------------------------------------------------------------- shot mới của bản 2
def _ripple(S, i, t, loc, period=1.2, off=0.0, size=1.0):
    g = S.P.ripples[i]
    g.show(True)
    ph = ((t + off) / period) % 1
    g.root.location = (loc[0], loc[1], WATER_Z + 0.005)
    sc = (0.3 + 1.6 * ph) * size
    g.root.scale = (sc, sc, max(1e-3, (1 - ph)))


def s_river_wide(S, t, d, sp):
    """'Nhà tui ở mé rừng tràm, sát bên con kênh.' — toàn cảnh, Mão vẫy tay trên cầu ván."""
    rx = RIVER_X
    w = math.sin(t * 9)
    S.mao.pose(t, (rx + 0.6, 2.05, 0.23), face=-6, mood="happy", arm_r=(150 + 12 * w, 15 + 10 * w), arm_l=(12, 0),
               head=(6 * math.sin(t * 3), 0, -3), jump=0.03 * abs(math.sin(t * 5)))
    S.P.xuong.root.location = (rx - 0.9, 1.45, WATER_Z + 0.07 + 0.015 * math.sin(t * 2.1))
    S.P.xuong.root.rotation_euler = (math.radians(1.5 * math.sin(t * 1.7)), 0, math.radians(8))
    _ripple(S, 0, t, (rx - 0.9, 1.1), 1.6)
    _ripple(S, 1, t, (rx - 0.9, 1.1), 1.6, 0.8)
    S.camm(t, d, (rx + 0.2, -3.6, 1.7), (rx + 0.35, -3.0, 1.3), (rx + 0.45, 3.0, 1.3), (rx + 0.5, 3.0, 1.15),
           lens=30, fstop=5.0, focus=(rx + 0.6, 2.05, 0.7))


def s_river_pole(S, t, d, sp):
    """'Sáng nào ông cũng chống xuồng vô rừng thăm thợ.' — ông chống sào, máy quay chạy theo."""
    rx = RIVER_X
    bx = rx - 1.3 + 0.75 * t
    by = 0.55
    bob = 0.012 * math.sin(t * 3.1)
    S.P.xuong.root.location = (bx, by, WATER_Z + 0.07 + bob)
    S.P.xuong.root.rotation_euler = (math.radians(1.2 * math.sin(t * 2.3)), 0, 0)
    per = 1.25
    u = (t % per) / per
    push = math.sin(math.pi * min(1.0, u / 0.7))
    S.ong.pose(t, (bx - 0.45, by, WATER_Z + 0.22 + bob), face=62, mood="happy",
               arm_r=(lerp(30, 55, push), lerp(55, -10, u)), arm_l=(lerp(60, 80, push), lerp(70, 25, u)),
               lean=4 + 8 * push, head=(4 * math.sin(t * 2), -25, -4), squash=1 - 0.03 * push)
    bpy.context.view_layer.update()
    hand = S.ong.hand_r.matrix_world.translation
    foot = Vector((bx - 0.75 - 0.9 * u, by + 0.08, WATER_Z - 0.9))
    dv = hand - foot
    S.P.pole.root.location = foot
    S.P.pole.root.rotation_euler = dv.to_track_quat("Z", "Y").to_euler()
    wx = foot.x + dv.x * (WATER_Z - foot.z) / dv.z
    _ripple(S, 0, t, (wx, by + 0.05), per, 0.0, 0.6)
    _ripple(S, 1, t, (bx - 1.1, by), 0.9, 0.0, 1.0)
    _ripple(S, 2, t, (bx - 1.5, by), 0.9, 0.45, 1.2)
    S.cam((bx + 0.15, -2.6, 1.15), (bx - 0.05, by, 0.85), lens=36, fstop=3.5, focus=(bx - 0.45, by, 1.0))


def s_pat(S, t, d, sp):
    """'Ông nói gác kèo cũng giống cất nhà cho thuê.' — ông vỗ vỗ khúc kèo, gật gù tự hào."""
    pat = abs(math.sin(t * 7))
    up = E(seg(t, 0.0, 0.25 * d))
    S.ong.pose(t, (-0.72, 0.1, 0), face=18, mood="happy", arm_r=(lerp(10, 158, up) - 10 * pat * up, lerp(0, 25, up)),
               arm_l=(35, -10), head=(5 * math.sin(t * 2), 8, lerp(0, -10, up) + 6 * math.sin(t * 4)), lean=-3)
    S.camm(t, d, (-0.15, -2.35, 0.8), (-0.2, -2.1, 0.86), (-0.55, 0.3, 1.45), (-0.6, 0.3, 1.42), lens=34, fstop=3.0,
           focus=(-0.72, 0.1, 1.3))


def s_welcome(S, t, d, sp):
    """'Nhà đẹp thì khách mới tới.' — ong bay tới, ông dang tay đón khách."""
    op = E(seg(t, 0.0, 0.3 * d))
    bow = math.sin(math.pi * seg(t, 0.45 * d, 0.95 * d))
    S.ong.pose(t, (0.45, -0.25, 0), face=-22, mood="happy", arm_l=(lerp(10, 100, op), lerp(0, 30, op)),
               arm_r=(lerp(10, 100, op), lerp(0, 30, op)), lean=12 * bow, head=(0, -12, -6 * bow))
    S.bees_fly(range(7), t, (-2.4, 0.5, 2.5), (COMB_X - 0.2, 0.3, 1.78), dur=1.1, scale=0.28, stagger=0.08,
               spread=0.4)
    S.camm(t, d, (0.35, -2.75, 1.35), (0.3, -2.55, 1.38), (0.05, 0.15, 1.45), lens=34, fstop=3.2,
           focus=(0.45, -0.25, 1.3))


def s_drowsy(S, t, d, sp):
    """'Khói chỉ làm ong lừ đừ, chứ hổng có chết.' — cận ong ngồi trên kèo gật gù trong khói, rồi bật dậy."""
    bx = -0.45
    bz = beam_z(bx) + 0.15
    wake = 0.6 * d
    up = back_out(seg(t, wake, wake + 0.3))
    droop = 1 - E(seg(t, wake, wake + 0.2))
    S.bees[0].pose(t, (bx, 0.33, bz + 0.16 * up), heading=18 + 8 * math.sin(t * 1.1) * droop,
                   scale=0.85, bank=10 * math.sin(t * 1.4) * droop,
                   pitch=lerp(-6, 20 + 6 * math.sin(t * 1.9), droop), flap=t > wake)
    S.bees_on_comb(range(1, 7), t, scale=0.18)
    for i, g in enumerate(S.P.smoke[:6]):
        g.show(True)
        ph = (t * 0.22 + i / 6) % 1
        g.root.location = (bx - 0.9 + 1.8 * ph, 0.2 + 0.25 * math.sin(i * 2.1), bz - 0.1 + 0.25 * math.sin(i * 1.3 + ph))
        sc = (0.6 + 0.5 * math.sin(i)) * math.sin(math.pi * ph) * (1 - 0.7 * seg(t, wake, d))
        g.root.scale = (max(1e-3, sc),) * 3
    S.camm(t, d, (bx + 0.12, -0.72, bz + 0.12), (bx + 0.1, -0.62, bz + 0.12), (bx, 0.33, bz + 0.02),
           lens=55, fstop=1.8, focus=(bx, 0.33, bz))


def s_squeeze(S, t, d, sp):
    """'Mật vắt ra vàng óng, thơm mùi bông tràm.' — ông vắt tàng mật, mật chảy thành dòng xuống thau."""
    tx = YARD_X
    S.P.squeeze.root.location = (tx, 0.15, 0.69)
    q = math.sin(t * 5)
    S.P.chunk.scale = (1 + 0.05 * q, 1 + 0.03 * q, 1 - 0.09 * q)
    S.P.chunk.rotation_euler = (0, math.radians(4 * math.sin(t * 2.5)), 0)
    r = 1 + 0.25 * math.sin(t * 13)
    S.P.stream.scale = (r, r, 1)
    S.P.sq_honey.scale = (1, 1, max(0.05, lerp(0.15, 1.0, seg(t, 0, d))))
    S.ong.pose(t, (tx, 0.72, 0), face=0, mood="happy", arm_l=(18 + 4 * q, 74), arm_r=(18 + 4 * q, 74),
               head=(4 * math.sin(t * 2), 0, -14))
    S.camm(t, d, (tx + 0.25, -1.05, 1.12), (tx + 0.18, -0.92, 1.1), (tx, 0.2, 0.98), lens=42, fstop=2.2,
           focus=(tx, 0.15, 0.95))


def s_grin(S, t, d, sp):
    """'Nghe sướng hả?' — Mão cười híp mắt, xu vàng xoay quanh."""
    tx = YARD_X
    x = tx + 0.55
    S.mao.pose(t, (x, -0.25, 0), face=-12, mood="happy", arm_r=(70 + 10 * math.sin(t * 10), 75),
               arm_l=(12, 0), head=(10 * math.sin(t * 4), -6, -6), jump=0.04 * abs(math.sin(t * 7)))
    for i, g in enumerate(S.P.coins):
        g.show(True)
        a = t * 2.4 + i * 2.09
        g.root.location = (x + 0.5 * math.cos(a), -0.25 + 0.3 * math.sin(a), 0.98 + 0.06 * math.sin(a * 2))
        g.root.scale = (pop(t, 0.05 * i, 0.25) * 0.9,) * 3
        g.root.rotation_euler = (0, 0, t * 6 + i)
    S.camm(t, d, (x, -2.05, 1.0), (x, -1.9, 1.0), (x, -0.25, 0.8), lens=46, fstop=2.0)


def s_swollen(S, t, d, sp):
    """'Tui bị một lần, ba ngày hổng mở mắt nổi.' — Mão sưng híp mắt, quờ quạng đụng cọc kèo."""
    hit = 0.3 * d
    x = lerp(0.05, -0.55, E(seg(t, 0, hit))) + 0.25 * E(seg(t, hit, hit + 0.35))
    turn = E(seg(t, hit + 0.3, hit + 0.75))
    grope = math.sin(t * 6) * 12
    S.mao.pose(t, (x, 0.22, 0), face=lerp(-70, -8, turn), walk=0.6 if t < hit else 0.0, mood="sad",
               arm_l=(18 + grope, lerp(85, 20, turn)), arm_r=(18 - grope, lerp(85, 20, turn)),
               jump=0.1 * math.sin(math.pi * seg(t, hit, hit + 0.3)),
               squash=1 - 0.08 * math.sin(math.pi * seg(t, hit, hit + 0.2)), head=(lerp(0, 8, turn), 0, -4))
    S.mao.puff.scale = (1, 1, 1)
    S.mao.bump.scale = (0.9,) * 3
    S.camm(t, d, (-0.35, -2.05, 1.0), (-0.32, -1.9, 1.0), (-0.45, 0.25, 0.8), lens=42, fstop=2.6,
           focus=(x, 0.22, 0.8))


SHOTS3D = [
    dict(set="forest", show=["ong", "comb"], bees=10, fn=s00),                      # 0 đám thợ kỳ cục
    dict(set="forest", show=["comb"], bees=14, fn=s01),                             # 1 làm sáng tới tối
    dict(set="forest", show=["mao", "comb"], bees=5, fn=s02),                       # 2 đánh sưng mặt
    dict(set="yard", show=["ong", "jar0", "jar1", "jar2", "jar3", "jar4"], fn=s03),  # 3 mấy lít vàng
    dict(set="yard", show=["mao"], fn=s04),                                         # 4 Tui là Mão
    dict(set="forest", show=["comb"], bees=9, fn=s05),                              # 5 ong mật
    dict(set="river", show=["mao", "xuong"], fn=s_river_wide),                      # 6 mé rừng, con kênh
    dict(set="river", show=["ong", "xuong", "pole"], fn=s_river_pole),              # 7 chống xuồng
    dict(set="forest", show=["ong", "log"], beam=False, fn=s06),                    # 8 gác kèo
    dict(set="forest", show=["ong", "mao", "log"], beam=False, fn=s07),             # 9 khúc tràm thẳng
    dict(set="forest", show=["ong", "log"], beam=False, fn=s08),                    # 10 gác nghiêng
    dict(set="forest", show=["ong", "comb"], bees=12, fn=s09),                      # 11 cao vừa tầm đầu
    dict(set="forest", show=["ong"], fn=s_pat),                                     # 12 cất nhà cho thuê
    dict(set="forest", show=["ong"], bees=7, fn=s_welcome),                         # 13 khách mới tới
    dict(set="forest", show=["mao", "net"], bees=5, fn=s10),                        # 14 bắt ong về thả hả?
    dict(set="forest", show=["ong"], fn=s11),                                       # 15 Hổng có!
    dict(set="forest", show=["ong", "mao", "comb", "bush"], bees=16, fn=s12),       # 16 tự bu lại làm tổ
    dict(set="forest", show=["branch"], bees=5, fn=s13),                            # 17 bông tràm
    dict(set="forest", show=["comb", "cal", "mao"], bees=14, fn=s14),               # 18 hai chục ngày
    dict(set="forest", show=["mao"], fn=s15),                                       # 19 ăn ong
    dict(set="forest", show=["ong", "comb", "torch"], bees=10, fn=s16),             # 20 đốt bó un
    dict(set="forest", show=["comb"], bees=7, fn=s_drowsy),                         # 21 lừ đừ
    dict(set="forest", show=["ong", "mao", "comb", "knife", "basin"], bees=8, fn=s17),  # 22 cắt ngọn
    dict(set="forest", show=["ong", "comb"], bees=13, fn=s18),                      # 23 chừa ổ ong con
    dict(set="forest", show=["ong", "mao", "comb"], bees=16, fn=s19),               # 24 ăn mấy lần
    dict(set="yard", show=["ong", "squeeze"], fn=s_squeeze),                        # 25 mật vắt ra
    dict(set="yard", show=["ong", "mao", "pot", "jar0", "jar1", "jar2", "jar3"], fn=s20),  # 26 mấy lít mật
    dict(set="yard", show=["ong", "mao", "jar4"], fn=s21),                          # 27 mấy trăm ngàn
    dict(set="yard", show=["mao"], fn=s_grin),                                      # 28 nghe sướng hả?
    dict(set="yard", show=["ong"], fn=s22),                                         # 29 đâu có sướng
    dict(set="forest", sky="dusk", show=["ong", "fire", "bucket"], fn=s23),         # 30 cháy rừng
    dict(set="forest", sky="rain", show=["mao", "comb", "cloud"], bees=6, fn=s24),  # 31 mưa dầm
    dict(set="forest", show=["mao"], bees=1, fn=s25),                               # 32 bánh bao
    dict(set="forest", show=["mao"], fn=s_swollen),                                 # 33 hổng mở mắt nổi
    dict(set="yard", show=["ba", "pot", "jar0", "wax"], fn=s26),                    # 34 sáp ong
    dict(set="yard", show=["ba", "mao", "pan"], fn=s27),                            # 35 rang nhộng
    dict(set="yard", show=["ong", "ba", "mao", "jar0", "wax", "pan"], fn=s28),      # 36 không bỏ thứ gì
    dict(set="yard", sky="dusk", show=["ong", "mao"], fn=s29),                      # 37 mình chỉ mời nó
    dict(set="yard", sky="dusk", show=["ong"], bees=1, fn=s30),                     # 38 năm sau nó còn về
    dict(set="room", sky="night", show=["mao"], fn=s31),                            # 39 gác kèo trên bàn
    dict(set="room", sky="night", show=["ong", "mao", "minikeo"], fn=s32),          # 40 mày gác cái gì
    dict(set="room", sky="night", show=["ong", "mao", "minikeo"], bees=1, fn=s33),  # 41 làm bài tập giùm
]

# -*- coding: utf-8 -*-
"""Bối cảnh + đạo cụ len 3D: rừng tràm có kèo ong, sân nhà lá, phòng học ban đêm."""
import math
import os
import random

import bpy

from lib3d import (Group, HERE, bead, box, plane_img, cone, cyl, emission, empty, felt, hexc, image_mat, knit, plain,
                   sphere, torus, tube)

YARD_X = 40.0
ROOM_X = 80.0
RIVER_X = 120.0
WATER_Z = -0.03
POST_A = (-0.95, 0.35, 1.62)     # đầu thấp của kèo
POST_B = (1.05, 0.35, 2.04)      # đầu cao của kèo


def beam_z(x):
    return POST_A[2] + (x - POST_A[0]) / (POST_B[0] - POST_A[0]) * (POST_B[2] - POST_A[2])


COMB_X = 0.15
COMB_TOP = beam_z(COMB_X) - 0.03


# =================================================================== bầu trời + ánh sáng
class Sky:
    def __init__(self):
        sc = bpy.context.scene
        w = bpy.data.worlds.new("sky")
        sc.world = w
        nt = w.node_tree
        N, L = nt.nodes, nt.links
        N.clear()
        out = N.new("ShaderNodeOutputWorld")
        bg = N.new("ShaderNodeBackground")
        tc = N.new("ShaderNodeTexCoord")
        sep = N.new("ShaderNodeSeparateXYZ")
        mr = N.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value = -0.05
        mr.inputs["From Max"].default_value = 0.7
        ramp = N.new("ShaderNodeValToRGB")
        self.ramp = ramp.color_ramp
        L.new(tc.outputs["Generated"], sep.inputs[0])
        L.new(sep.outputs["Z"], mr.inputs["Value"])
        L.new(mr.outputs["Result"], ramp.inputs["Fac"])
        L.new(ramp.outputs["Color"], bg.inputs["Color"])
        L.new(bg.outputs[0], out.inputs[0])
        self.bg = bg
        sun = bpy.data.lights.new("sun", "SUN")
        self.sun_l = sun
        self.sun = bpy.data.objects.new("sun", sun)
        sc.collection.objects.link(self.sun)
        fill = bpy.data.lights.new("fill", "AREA")
        fill.size = 6
        self.fill_l = fill
        self.fill = bpy.data.objects.new("fill", fill)
        sc.collection.objects.link(self.fill)

    def preset(self, name, origin=(0, 0, 0)):
        r = self.ramp
        ox, oy, oz = origin
        if name == "day":
            c0, c1, st = "#e9f1ea", "#9fc6e6", 1.0
            self.sun_l.energy, self.sun_l.color, self.sun_l.angle = 3.2, (1.0, 0.95, 0.86), math.radians(9)
            self.sun.rotation_euler = (math.radians(48), math.radians(12), math.radians(-35))
            self.fill_l.energy, self.fill_l.color = 120, (0.9, 0.95, 1.0)
        elif name == "dusk":
            c0, c1, st = "#ffd2a1", "#d98d78", 0.9
            self.sun_l.energy, self.sun_l.color, self.sun_l.angle = 2.6, (1.0, 0.72, 0.5), math.radians(10)
            self.sun.rotation_euler = (math.radians(72), math.radians(8), math.radians(-60))
            self.fill_l.energy, self.fill_l.color = 90, (1.0, 0.8, 0.7)
        elif name == "rain":
            c0, c1, st = "#c9d3d6", "#93a5b0", 0.9
            self.sun_l.energy, self.sun_l.color, self.sun_l.angle = 1.2, (0.9, 0.95, 1.0), math.radians(25)
            self.sun.rotation_euler = (math.radians(40), math.radians(10), math.radians(-20))
            self.fill_l.energy, self.fill_l.color = 140, (0.85, 0.9, 1.0)
        else:  # night
            c0, c1, st = "#2a3552", "#141b33", 0.6
            self.sun_l.energy, self.sun_l.color, self.sun_l.angle = 0.25, (0.6, 0.7, 1.0), math.radians(20)
            self.sun.rotation_euler = (math.radians(55), 0, math.radians(30))
            self.fill_l.energy, self.fill_l.color = 55, (0.6, 0.68, 1.0)
        r.elements[0].color = hexc(c0)
        r.elements[1].color = hexc(c1)
        self.bg.inputs["Strength"].default_value = st
        self.fill.location = (ox - 2.5, oy - 4.5, oz + 3.0)
        self.fill.rotation_euler = (math.radians(55), 0, math.radians(-30))


# =================================================================== cây cối
def _crown(name, base, parent, mat, n=6, size=0.8, seed=0):
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, 6.28)
        r = rnd.uniform(0, size * 0.7)
        sphere(f"{name}_c{i}", (base[0] + r * math.cos(a), base[1] + r * math.sin(a), base[2] + rnd.uniform(-0.3, 0.5)),
               (size * rnd.uniform(0.6, 1.0),) * 3, mat, parent, seg=16)


def tram_tree(name, loc, h, seed):
    bark = knit("#ddd3c2", color2="#b8ab95", pattern="stripes_z", pscale=7, st=0.05, name="tram_bark")
    leaf = knit("#6f9f55", st=0.06, name="tram_leaf")
    leaf2 = knit("#83b062", st=0.06, name="tram_leaf2")
    root = empty(name, loc)
    cyl(f"{name}_t", (0, 0, h / 2), 0.1 + seed % 3 * 0.02, h, bark, root, r2=0.07, seg=12)
    _crown(name, (0, 0, h), root, leaf if seed % 2 else leaf2, n=5, size=0.9, seed=seed)
    return root


def bush(name, loc, s=0.5, seed=0, col="#5f9446"):
    m = knit(col, st=0.035, name=f"bush_{col}")
    root = empty(name, loc)
    rnd = random.Random(seed)
    for i in range(4):
        sphere(f"{name}_{i}", (rnd.uniform(-s, s) * 0.8, rnd.uniform(-s, s) * 0.4, s * rnd.uniform(0.35, 0.7)),
               s * rnd.uniform(0.55, 0.85), m, root, seg=16)
    return root


def flower_tram(name, loc, parent, s=1.0):
    """Chùm bông tràm trắng (hình bàn chải) — các búi len trắng."""
    fl = felt("#fbf7ea")
    tip = felt("#f3e7b0")
    root = empty(name, loc, parent)
    for i in range(16):          # các búi nhỏ xoắn quanh trục -> bông tràm dạng bàn chải
        a = i * 2.4
        r = 0.026 * s
        sphere(f"{name}_{i}", (r * math.cos(a), r * math.sin(a), -i * 0.011 * s), 0.016 * s,
               tip if i % 3 == 0 else fl, root, seg=8)
    return root


# =================================================================== rừng tràm + kèo
class Forest(Group):
    def __init__(self):
        super().__init__("forest")
        with self:
            self.root = empty("forest_root")
            self.trees = []
            cyl("forest_ground", (0, 4, -0.05), 26, 0.1, knit("#8dbb5e", st=0.05, name="grass"), seg=48)
            rnd = random.Random(3)
            k = 0
            while k < 46:
                x, y = rnd.uniform(-12, 12), rnd.uniform(-9, 20)
                if math.hypot(x, y - 0.35) < 3.0 or (abs(x) < 3.0 and y < -1.5):
                    continue
                self.trees.append(tram_tree(f"tram{k}", (x, y, 0), rnd.uniform(5.5, 8.5), k))
                k += 1
            for i in range(26):
                x, y = rnd.uniform(-8, 8), rnd.uniform(-6, 12)
                if math.hypot(x, y - 0.35) < 2.2 or (abs(x) < 1.6 and y < -1.0):
                    continue
                bush(f"bush{i}", (x, y, 0), rnd.uniform(0.3, 0.6), i, rnd.choice(["#5f9446", "#6aa34f", "#7bb35a"]))
            # cỏ thấp lốm đốm
            for i in range(40):
                x, y = rnd.uniform(-5, 5), rnd.uniform(-4, 6)
                sphere(f"tuft{i}", (x, y, 0.0), (0.12, 0.12, 0.06), knit("#79a94f", st=0.03, name="tuft"), seg=12)
            # v5: phấn hoa / bụi nắng lơ lửng quanh kèo (trôi chậm, nhoè theo độ sâu trường ảnh)
            pol = felt("#fff4c8")
            self.pollen = []
            for i in range(36):
                b = (rnd.uniform(-2.2, 2.2), rnd.uniform(-2.6, 2.0), rnd.uniform(0.35, 2.2))
                self.pollen.append((sphere(f"pollen{i}", b, rnd.uniform(0.006, 0.011), pol, seg=8), b, rnd.uniform(0, 6.28)))

    def wind(self, T):
        """v5: cây tràm đung đưa trong gió (mỗi cây một pha), phấn hoa trôi."""
        for i, tr in enumerate(self.trees):
            ph = i * 1.7
            tr.rotation_euler = (math.radians(0.45 * math.sin(T * 0.9 + ph) + 0.2 * math.sin(T * 2.1 + ph)),
                                 math.radians(0.45 * math.sin(T * 0.7 + ph * 1.3)), 0)
        for ob, b, ph in self.pollen:
            ob.location = (b[0] + 0.18 * math.sin(T * 0.23 + ph), b[1] + 0.12 * math.sin(T * 0.19 + 2 * ph),
                           b[2] + 0.1 * math.sin(T * 0.31 + 3 * ph))


class Keo(Group):
    """Kèo ong: hai cọc tràm có chạc + khúc tràm gác nghiêng."""

    def __init__(self):
        super().__init__("keo")
        bark = knit("#d9cdb6", color2="#bfae90", pattern="stripes_z", pscale=12, st=0.022, name="keo_bark")
        with self:
            self.root = empty("keo_root")
            for nm, (x, y, z) in (("a", POST_A), ("b", POST_B)):
                cyl(f"post_{nm}", (x, y, z / 2 - 0.04), 0.055, z - 0.02, bark, self.root, r2=0.045, seg=14)
                for side in (-1, 1):
                    cyl(f"fork_{nm}{side}", (x + side * 0.03, y, z - 0.02), 0.025, 0.14, bark, self.root,
                        rot=(0, side * 25, 0), seg=10)
            self.beam = empty("beam_piv", (0, 0, 0), self.root)
            self.log = _log("beam", POST_A, POST_B, bark, self.beam)


def _log(name, a, b, mat, parent, r=0.05):
    ax, ay, az = a
    bx, by, bz = b
    L = math.dist(a, b) + 0.4
    ang = math.degrees(math.atan2(bz - az, bx - ax))
    return cyl(name, ((ax + bx) / 2, (ay + by) / 2, (az + bz) / 2 + r * 0.6), r, L, mat, parent,
               rot=(0, 90 - ang, 0), seg=14)


class Comb(Group):
    """Tổ ong dưới kèo: phần ổ (nhộng) + phần 'ngọn' chứa mật có thể cắt rời."""

    def __init__(self):
        super().__init__("comb")
        brood = knit("#d9a441", color2="#b9802a", pattern="checker", pscale=70, st=0.01, name="comb_brood")
        honey = knit("#f3b52f", st=0.012, rough=0.32, sheen=0.2, lo=0.8, hi=1.15, name="comb_honey")
        with self:
            self.root = empty("comb_root", (COMB_X, 0.35, COMB_TOP))
            self.grow = empty("comb_grow", (0, 0, 0), self.root)
            self.grow.rotation_euler = (0, math.radians(-12), 0)
            # bánh tổ dẹt hình bán nguyệt treo dọc theo kèo (2 lớp sáp)
            sphere("comb_main", (0.08, 0, -0.2), (0.4, 0.075, 0.32), brood, self.grow, rot=(0, 0, 0))
            sphere("comb_main2", (0.12, 0.03, -0.16), (0.36, 0.07, 0.27), brood, self.grow)
            box("comb_cap", (0.05, 0, 0.0), (0.82, 0.12, 0.08), brood, self.grow)
            self.head = empty("comb_head", (-0.22, 0, -0.06), self.grow)
            sphere("comb_hon", (0, -0.004, -0.06), (0.19, 0.082, 0.2), honey, self.head)
            self.drips = []
            for i in range(3):
                d = sphere(f"drip{i}", (-0.08 + i * 0.07, -0.02, -0.33 + i * 0.01), (0.02, 0.02, 0.03),
                           plain("#f0a020", rough=0.1, coat=1.0, name="honey_drop"), self.head, seg=12)
                self.drips.append(d)

    def set(self, grow=1.0, head=1.0, head_off=(0, 0, 0)):
        g = max(grow, 1e-3)
        self.grow.scale = (g, g, g)
        h = max(head, 1e-3)
        self.head.scale = (h, h, h)
        self.head.location = (-0.22 + head_off[0], head_off[1], -0.06 + head_off[2])

    def surface(self, u, v, grow=1.0):
        """Điểm trên mặt trước tổ (u: -1..1 ngang, v: 0..1 dọc) theo toạ độ thế giới (xấp xỉ)."""
        x = COMB_X + 0.08 + u * 0.36 * grow
        z = COMB_TOP - (0.06 + v * 0.42) * grow
        y = 0.35 - 0.075 * grow * math.sqrt(max(0.05, 1 - u * u)) - 0.01
        return (x, y, z)


# =================================================================== sân nhà lá
class Yard(Group):
    def __init__(self):
        super().__init__("yard")
        ox = YARD_X
        thatch = knit("#c49a55", color2="#a87e3d", pattern="stripes_z", pscale=30, st=0.04, name="thatch")
        wall = knit("#d9bd8e", color2="#c4a173", pattern="stripes_x", pscale=9, st=0.03, name="wall_weave")
        with self:
            self.root = empty("yard_root", (ox, 0, 0))
            cyl("yard_ground", (ox, 3, -0.05), 24, 0.1, knit("#d6ad74", st=0.05, name="dirt"), seg=48)
            # nhà lá
            hx, hy = ox + 0.2, 4.2
            box("house_wall", (hx, hy, 1.15), (5.0, 2.4, 2.3), wall)
            for side in (-1, 1):
                box(f"roof{side}", (hx, hy + side * 0.85, 2.85), (5.8, 2.1, 0.18), thatch, rot=(side * 32, 0, 0))
            box("ridge", (hx, hy, 3.42), (5.9, 0.25, 0.22), thatch)
            box("door", (hx, hy - 1.21, 0.95), (0.95, 0.05, 1.9), knit("#6b4426", st=0.02, name="door"))
            for side in (-1, 1):
                box(f"win{side}", (hx + side * 1.6, hy - 1.21, 1.35), (0.8, 0.05, 0.65),
                    knit("#3f7c69", color2="#356a59", pattern="stripes_x", pscale=12, st=0.02, name="shutter"))
            # dừa
            rnd = random.Random(5)
            for i, (x, y) in enumerate(((ox - 3.6, 2.0), (ox + 3.9, 1.6), (ox - 5.5, 5.5), (ox + 5.8, 6.0))):
                bend = 0.6 if x > ox else -0.6
                trunk = knit("#9b7a55", color2="#7f6243", pattern="stripes_z", pscale=18, st=0.04, name="palm_trunk")
                tube(f"palm{i}", [(x, y, 0), (x + bend * 0.2, y, 2.0), (x + bend * 0.7, y, 3.8), (x + bend, y, 5.2)],
                     0.14, trunk, taper=[1.2, 1.0, 0.9, 0.8])
                top = (x + bend, y, 5.2)
                for j in range(8):
                    a = j * 45 + rnd.uniform(-10, 10)
                    sphere(f"frond{i}_{j}", (top[0] + 0.8 * math.cos(math.radians(a)),
                                              top[1] + 0.8 * math.sin(math.radians(a)), top[2] - 0.2),
                           (1.0, 0.22, 0.05), knit("#5c9a43", st=0.04, name="frond"),
                           rot=(0, 18, a), seg=16)
            sphere("haystack", (ox + 2.8, 2.6, 0.0), (0.9, 0.9, 0.75), knit("#e2bd5b", st=0.035, name="hay"))
            for i, (x, y, s) in enumerate(((ox - 2.2, 2.9, 0.5), (ox + 1.6, 3.0, 0.45), (ox - 3.0, 0.5, 0.4))):
                bush(f"ybush{i}", (x, y, 0), s, i + 30, "#6aa34f")
            # bàn tre
            self.table = empty("table", (ox + 0.0, 0.25, 0))
            tb = knit("#b07a45", color2="#94622f", pattern="stripes_x", pscale=20, st=0.02, name="bamboo")
            box("table_top", (0, 0, 0.66), (1.5, 0.7, 0.06), tb, self.table)
            for sx in (-1, 1):
                for sy in (-1, 1):
                    cyl(f"table_leg{sx}{sy}", (sx * 0.65, sy * 0.28, 0.33), 0.03, 0.66, tb, self.table, seg=10)


# =================================================================== kênh rạch mé rừng tràm
def nipa(name, loc, s=1.0, seed=0):
    """Bụi dừa nước: tàu lá dài vươn xiên lên từ mặt nước."""
    rnd = random.Random(seed)
    leaf = knit("#5f9a44", color2="#77ad55", pattern="stripes_x", pscale=40, st=0.03, name="nipa_leaf")
    root = empty(name, loc)
    for j in range(7):
        a = j * 51 + rnd.uniform(-12, 12)
        tilt = rnd.uniform(28, 52)
        L = s * rnd.uniform(1.6, 2.3)
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        st_ = math.sin(math.radians(tilt))
        pts = [(0, 0, 0), (ca * L * 0.25 * st_, sa * L * 0.25 * st_, L * 0.35),
               (ca * L * 0.6 * st_, sa * L * 0.6 * st_, L * 0.65), (ca * L * st_ * 1.05, sa * L * st_ * 1.05, L * 0.72)]
        tube(f"{name}_f{j}", pts, 0.05 * s, leaf, root, taper=[1.0, 1.4, 1.0, 0.25])
    return root


class River(Group):
    """Con kênh: bờ gần (máy quay), mặt nước len xanh, bờ xa có nhà lá, cầu ván, dừa nước, rừng tràm."""

    def __init__(self):
        super().__init__("river")
        ox = RIVER_X
        grass = knit("#8dbb5e", st=0.05, name="grass")
        mud = knit("#9b7b55", st=0.04, name="bank_mud")
        water = knit("#4f9a98", color2="#6cb3ac", pattern="stripes_x", pscale=26, st=0.04, rough=0.28, sheen=0.25,
                     bump=0.35, name="water")
        thatch = knit("#c49a55", color2="#a87e3d", pattern="stripes_z", pscale=30, st=0.04, name="thatch")
        wall = knit("#d9bd8e", color2="#c4a173", pattern="stripes_x", pscale=9, st=0.03, name="wall_weave")
        plank = knit("#a7784a", color2="#8d6238", pattern="stripes_x", pscale=16, st=0.02, name="plank")
        with self:
            self.root = empty("river_root", (ox, 0, 0))
            box("water", (ox, 2.0, WATER_Z - 0.05), (60, 40, 0.1), water)
            # bờ xa (y > 2.6) và bờ gần (y < -1.4), mép đất bùn
            box("bank_far", (ox, 12.6, 0.0), (60, 20, 0.24), grass)
            box("bank_far_mud", (ox, 2.62, -0.02), (60, 0.25, 0.2), mud, rot=(-25, 0, 0))
            box("bank_near", (ox, -11.4, 0.0), (60, 20, 0.24), grass)
            box("bank_near_mud", (ox, -1.42, -0.02), (60, 0.25, 0.2), mud, rot=(25, 0, 0))
            # nhà lá bên kia kênh
            hx, hy = ox + 1.2, 5.0
            box("rhouse_wall", (hx, hy, 1.15), (4.2, 2.2, 2.1), wall)
            for side in (-1, 1):
                box(f"rroof{side}", (hx, hy + side * 0.8, 2.65), (4.9, 1.95, 0.16), thatch, rot=(side * 32, 0, 0))
            box("rridge", (hx, hy, 3.18), (5.0, 0.22, 0.2), thatch)
            box("rdoor", (hx - 0.6, hy - 1.11, 0.95), (0.85, 0.05, 1.7), knit("#6b4426", st=0.02, name="door"))
            box("rwin", (hx + 0.9, hy - 1.11, 1.3), (0.75, 0.05, 0.6),
                knit("#3f7c69", color2="#356a59", pattern="stripes_x", pscale=12, st=0.02, name="shutter"))
            # cầu ván ra kênh
            box("dock", (hx - 0.6, 2.75, 0.2), (0.7, 1.9, 0.06), plank)
            for i, (dx, dy) in enumerate(((-0.3, 2.0), (0.3, 2.0), (-0.3, 3.0), (0.3, 3.0))):
                cyl(f"dock_post{i}", (hx - 0.6 + dx, dy, 0.05), 0.04, 0.4, plank, seg=10)
            # dừa nước hai bên mép kênh
            for i, (x, y, sc) in enumerate(((ox - 2.6, 2.55, 1.1), (ox - 4.2, 2.7, 1.3), (ox + 3.6, 2.6, 1.2),
                                             (ox + 5.4, 2.7, 1.0), (ox - 1.2, 2.75, 0.8), (ox + 2.6, -1.35, 0.9),
                                             (ox - 3.4, -1.3, 1.0), (ox + 6.5, -1.3, 1.2), (ox - 6.0, 2.6, 1.2))):
                nipa(f"nipa{i}", (x, y, WATER_Z), sc, i + 3)
            # rừng tràm phía sau + bụi
            rnd = random.Random(11)
            k = 0
            while k < 22:
                x, y = ox + rnd.uniform(-10, 10), rnd.uniform(7.0, 18)
                if abs(x - hx) < 2.8 and y < 7.5:
                    continue
                tram_tree(f"rtram{k}", (x, y, 0.1), rnd.uniform(5.0, 8.0), k + 7)
                k += 1
            for i in range(10):
                x, y = ox + rnd.uniform(-7, 7), rnd.uniform(3.2, 6.5)
                if abs(x - hx) < 2.6:
                    continue
                bush(f"rbush{i}", (x, y, 0.1), rnd.uniform(0.35, 0.6), i + 50, rnd.choice(["#5f9446", "#6aa34f"]))
            for i in range(14):
                x = ox + rnd.uniform(-5, 5)
                sphere(f"rtuft{i}", (x, rnd.uniform(-3.5, -1.6), 0.12), (0.14, 0.14, 0.07),
                       knit("#79a94f", st=0.03, name="tuft"), seg=12)


# =================================================================== phòng học ban đêm
class Room(Group):
    def __init__(self):
        super().__init__("room")
        ox = ROOM_X
        plank = knit("#8a5d3b", color2="#74492c", pattern="stripes_x", pscale=5, st=0.03, name="plank_wall")
        floor = knit("#9b6b45", color2="#87593a", pattern="stripes_x", pscale=4, st=0.03, name="plank_floor")
        with self:
            self.root = empty("room_root", (ox, 0, 0))
            box("room_floor", (ox, 0, -0.05), (8, 8, 0.1), floor)
            box("room_wall", (ox, 1.6, 1.6), (8, 0.1, 3.2), plank)
            box("room_wall2", (ox - 2.6, 0, 1.6), (0.1, 8, 3.2), plank)
            # cửa sổ + trăng
            box("win_frame", (ox - 0.9, 1.53, 1.75), (1.1, 0.06, 1.0), knit("#5b3a22", st=0.02, name="win_frame"))
            box("win_sky", (ox - 0.9, 1.5, 1.75), (0.95, 0.02, 0.85), emission("#243a6e", 0.8))
            sphere("moon", (ox - 0.65, 1.48, 1.95), (0.12, 0.01, 0.12), emission("#fff3c8", 4.0), seg=24)
            box("win_bar", (ox - 0.9, 1.49, 1.75), (0.04, 0.02, 0.85), knit("#5b3a22", st=0.02, name="win_frame"))
            # bàn học
            self.desk = empty("desk", (ox + 0.1, 0.9, 0))
            wd = knit("#a8744a", color2="#93623b", pattern="stripes_x", pscale=10, st=0.02, name="desk_wood")
            box("desk_top", (0, 0, 0.62), (1.5, 0.7, 0.06), wd, self.desk)
            for sx in (-1, 1):
                box(f"desk_leg{sx}", (sx * 0.68, 0, 0.3), (0.06, 0.6, 0.6), wd, self.desk)
            for i, (c, w) in enumerate((("#c0392b", 0.32), ("#2e86c1", 0.3), ("#f1c40f", 0.28))):
                box(f"book{i}", (0.45, 0.05, 0.68 + i * 0.05), (w, 0.22, 0.045), knit(c, st=0.012, name=f"book{c}"),
                    self.desk, rot=(0, 0, i * 6))
            box("notebook", (-0.05, -0.1, 0.66), (0.36, 0.26, 0.02), knit("#f7f3e8", st=0.01, name="paper"),
                self.desk, rot=(0, 0, -8))
            for i in range(5):
                box(f"line{i}", (-0.05, -0.17 + i * 0.035, 0.671), (0.3, 0.004, 0.002), plain("#8fb4d8"), self.desk,
                    rot=(0, 0, -8))
            cyl("pencil", (0.15, -0.15, 0.68), 0.008, 0.2, plain("#f4c430", rough=0.5), self.desk, rot=(90, 0, 70))
            # đèn bàn
            lamp = knit("#3b8f6e", st=0.012, name="lamp")
            cyl("lamp_base", (-0.55, 0.15, 0.67), 0.09, 0.03, lamp, self.desk)
            tube("lamp_arm", [(-0.55, 0.15, 0.68), (-0.5, 0.15, 0.95), (-0.35, 0.1, 1.05)], 0.015, lamp, self.desk)
            cone("lamp_shade", (-0.3, 0.08, 1.0), 0.11, 0.15, lamp, self.desk, rot=(0, 140, 0))
            lt = bpy.data.lights.new("lamp_light", "POINT")
            lt.energy = 80
            lt.color = (1.0, 0.78, 0.5)
            lt.shadow_soft_size = 0.15
            self.light = bpy.data.objects.new("lamp_light", lt)
            self.coll.objects.link(self.light)
            self.light.parent = self.desk
            self.light.location = (-0.25, 0.0, 0.92)
            rl = bpy.data.lights.new("room_warm", "AREA")
            rl.energy = 130
            rl.size = 2.0
            rl.color = (1.0, 0.85, 0.65)
            ob = bpy.data.objects.new("room_warm", rl)
            self.coll.objects.link(ob)
            ob.location = (ox + 1.5, -2.0, 2.6)
            ob.rotation_euler = (math.radians(50), 0, math.radians(35))
            # kèo nhỏ trên bàn
            self.mini = Group("minikeo")
        bark = knit("#d9cdb6", color2="#bfae90", pattern="stripes_z", pscale=30, st=0.01, name="mini_bark")
        with self.mini:
            self.mini.root = empty("mini_root")
            for x, h in ((-0.16, 0.18), (0.16, 0.24)):
                cyl(f"mini_post{x}", (x, 0, h / 2), 0.012, h, bark, self.mini.root, seg=8)
            _log("mini_beam", (-0.2, 0, 0.18), (0.2, 0, 0.24), bark, self.mini.root, r=0.014)


# =================================================================== đạo cụ
class Jar(Group):
    def __init__(self, idx):
        super().__init__(f"jar{idx}")
        with self:
            self.root = empty(f"jar{idx}_root")
            cyl(f"jar{idx}_glass", (0, 0, 0.11), 0.075, 0.22, plain("#fff7e6", rough=0.05, alpha=0.12, name="glass"),
                self.root, seg=20)
            self.honey = empty(f"jar{idx}_hpiv", (0, 0, 0.005), self.root)
            cyl(f"jar{idx}_honey", (0, 0, 0.1), 0.068, 0.2, plain("#e0860a", rough=0.12, coat=1.0, name="honey",
                                                                   emit=0.35), self.honey, seg=20)
            cyl(f"jar{idx}_lid", (0, 0, 0.235), 0.08, 0.04, knit("#c0392b", st=0.01, name="lid_red"), self.root, seg=20)
            cyl(f"jar{idx}_cloth", (0, 0, 0.225), 0.092, 0.02, knit("#f3ece0", color2="#c0392b", pattern="checker",
                                                                     pscale=60, st=0.008, name="lid_cloth"),
                self.root, seg=20)

    def level(self, v):
        self.honey.scale = (1, 1, max(1e-3, v))


class Props:
    """Gom các đạo cụ nhỏ (mỗi thứ là một Group để bật/tắt)."""

    def __init__(self):
        P = self
        # khúc tràm rời (để ông vác / gác)
        P.log = Group("log")
        bark = knit("#d9cdb6", color2="#bfae90", pattern="stripes_z", pscale=12, st=0.022, name="keo_bark")
        with P.log:
            P.log.root = empty("log_root")
            cyl("log_m", (0, 0, 0), 0.05, 2.3, bark, P.log.root, rot=(0, 90, 0), seg=14)
        # vợt bắt ong
        P.net = Group("net")
        with P.net:
            P.net.root = empty("net_root")
            cyl("net_handle", (0, 0, 0.3), 0.015, 0.6, knit("#a8744a", st=0.01, name="handle"), P.net.root, seg=10)
            torus("net_ring", (0, 0, 0.72), 0.14, 0.012, knit("#e0c07a", st=0.01, name="ring"), P.net.root,
                  rot=(90, 0, 0))
            sphere("net_mesh", (0, 0.06, 0.72), (0.135, 0.12, 0.135), plain("#ffffff", rough=0.9, alpha=0.35,
                                                                          name="netmesh"), P.net.root, seg=16)
        # bó un (đuốc khói) + khói bông gòn
        P.torch = Group("torch")
        with P.torch:
            P.torch.root = empty("torch_root")
            for i in range(5):
                a = i * 72
                cyl(f"torch_s{i}", (0.02 * math.cos(math.radians(a)), 0.02 * math.sin(math.radians(a)), 0.2), 0.022,
                    0.45, knit("#c9a35e", st=0.01, name="strawbundle"), P.torch.root, seg=8)
            torus("torch_tie", (0, 0, 0.18), 0.05, 0.012, knit("#7a5230", st=0.008, name="tie"), P.torch.root)
            sphere("torch_ember", (0, 0, 0.43), 0.05, emission("#ff7a2a", 6.0), P.torch.root, seg=12)
        P.smoke = []
        for i in range(10):
            g = Group(f"smoke{i}")
            with g:
                g.root = empty(f"smoke{i}_root")
                sphere(f"smoke{i}_s", (0, 0, 0), 0.12, felt("#e9e6e0"), g.root, seg=16)
            P.smoke.append(g)
        # dao
        P.knife = Group("knife")
        with P.knife:
            P.knife.root = empty("knife_root")
            box("knife_blade", (0, 0, 0.12), (0.05, 0.008, 0.2), plain("#cfd6dc", rough=0.25, metal=0.9), P.knife.root)
            cyl("knife_handle", (0, 0, -0.03), 0.02, 0.12, knit("#6b4426", st=0.008, name="khandle"), P.knife.root)
        # thau hứng mật
        P.basin = Group("basin")
        with P.basin:
            P.basin.root = empty("basin_root")
            cyl("basin_b", (0, 0, 0.04), 0.22, 0.08, plain("#c9ced3", rough=0.3, metal=0.8), P.basin.root,
                r2=0.26, seg=28)
            torus("basin_rim", (0, 0, 0.08), 0.26, 0.012, plain("#c9ced3", rough=0.3, metal=0.8), P.basin.root)
        # lịch (1, 12, 20)
        P.cal = Group("calendar")
        with P.cal:
            P.cal.root = empty("cal_root")
            box("cal_back", (0, 0.01, 0), (0.36, 0.02, 0.42), knit("#c0392b", st=0.01, name="cal_red"), P.cal.root)
            P.cal_pages = []
            for day in (1, 12, 20):
                pth = os.path.join(HERE, "assets", f"cal_{day}.png")
                pg = plane_img(f"cal_p{day}", (0, -0.004, -0.02), 0.32, 0.36, image_mat(pth, f"calm{day}", 0.3),
                               P.cal.root)
                P.cal_pages.append(pg)
        # xu vàng
        P.coins = []
        for i in range(3):
            g = Group(f"coin{i}")
            with g:
                g.root = empty(f"coin{i}_root")
                cyl(f"coin{i}_c", (0, 0, 0), 0.1, 0.022, plain("#f2c14e", rough=0.2, metal=1.0, name="gold"),
                    g.root, rot=(90, 0, 0), seg=28)
                cyl(f"coin{i}_h", (0, -0.012, 0), 0.03, 0.005, plain("#b8860b", rough=0.3, metal=1.0), g.root,
                    rot=(90, 0, 0), seg=4)
            P.coins.append(g)
        # mây mưa + hạt mưa
        P.cloud = Group("cloud")
        with P.cloud:
            P.cloud.root = empty("cloud_root")
            cm = knit("#8e9aa6", st=0.03, name="cloud")
            for i, (x, z, s) in enumerate(((-0.4, 0, 0.35), (0, 0.12, 0.45), (0.42, 0.02, 0.36), (0.2, -0.1, 0.3),
                                           (-0.2, -0.08, 0.32))):
                sphere(f"cloud{i}", (x, 0, z), (s, s * 0.8, s * 0.85), cm, P.cloud.root, seg=20)
            P.drops = []
            dm = plain("#a9d6f5", rough=0.1, alpha=0.8, name="raindrop")
            for i in range(26):
                P.drops.append(sphere(f"drop{i}", (0, 0, 0), (0.012, 0.012, 0.05), dm, P.cloud.root, seg=8))
        # lửa + xô nước
        P.fire = Group("fire")
        with P.fire:
            P.fire.root = empty("fire_root")
            for i in range(3):
                cyl(f"firewood{i}", (0, 0, 0.04), 0.03, 0.4, knit("#6b4426", st=0.01, name="wood"), P.fire.root,
                    rot=(90, 0, i * 60), seg=8)
            P.flames = []
            for i, (c, s) in enumerate((("#ff4a00", 0.16), ("#ff8a00", 0.11), ("#ffc400", 0.065))):
                f = empty(f"flame{i}", (0, -0.02 * i, 0.06), P.fire.root)
                sphere(f"flame{i}_s", (0, 0, s), (s, s, s), emission(c, 2.2), f, seg=16)
                cone(f"flame{i}_c", (0, 0, s * 2.1), s * 0.97, s * 2.4, emission(c, 2.2), f, seg=16)
                P.flames.append(f)
            fl = bpy.data.lights.new("fire_light", "POINT")
            fl.energy = 60
            fl.color = (1.0, 0.55, 0.25)
            ob = bpy.data.objects.new("fire_light", fl)
            P.fire.coll.objects.link(ob)
            ob.parent = P.fire.root
            ob.location = (0, 0, 0.35)
        P.bucket = Group("bucket")
        with P.bucket:
            P.bucket.root = empty("bucket_root")
            cyl("bucket_b", (0, 0, 0.12), 0.12, 0.24, knit("#2e86c1", st=0.012, name="bucket"), P.bucket.root,
                r2=0.14, seg=20)
            cyl("bucket_w", (0, 0, 0.22), 0.125, 0.01, plain("#9fd8ff", rough=0.05, name="water"), P.bucket.root,
                seg=20)
        P.splash = []
        for i in range(10):
            g = Group(f"splash{i}")
            with g:
                g.root = empty(f"splash{i}_root")
                sphere(f"splash{i}_s", (0, 0, 0), 0.03, plain("#9fd8ff", rough=0.05, alpha=0.85, name="water"), g.root,
                       seg=10)
            P.splash.append(g)
        # sáp ong, nồi, chảo nhộng, đĩa
        P.wax = Group("wax")
        with P.wax:
            P.wax.root = empty("wax_root")
            cyl("wax_cake", (0, 0, 0.04), 0.13, 0.08, knit("#f4d77a", st=0.01, name="wax"), P.wax.root, seg=24)
        P.pot = Group("pot")
        with P.pot:
            P.pot.root = empty("pot_root")
            cyl("pot_b", (0, 0, 0.1), 0.17, 0.2, knit("#4a4a4a", st=0.012, name="pot"), P.pot.root, seg=24)
            cyl("pot_wax", (0, 0, 0.19), 0.155, 0.01, plain("#f4c94a", rough=0.2, coat=0.6, name="meltwax"),
                P.pot.root, seg=24)
            cyl("pot_stick", (0.05, 0, 0.3), 0.012, 0.35, knit("#a8744a", st=0.01, name="handle"), P.pot.root,
                rot=(0, 20, 0), seg=8)
        P.pan = Group("pan")
        with P.pan:
            P.pan.root = empty("pan_root")
            cyl("pan_b", (0, 0, 0.03), 0.2, 0.06, plain("#2b2b2b", rough=0.4, metal=0.6), P.pan.root, r2=0.23, seg=28)
            cyl("pan_h", (0.38, 0, 0.06), 0.02, 0.3, knit("#6b4426", st=0.008, name="wood"), P.pan.root,
                rot=(0, 90, 0), seg=8)
            rnd = random.Random(9)
            pm = knit("#f2e3b6", st=0.006, name="pupa")
            lf = knit("#4f8f3f", st=0.006, name="lime_leaf")
            for i in range(14):
                a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 0.15)
                sphere(f"pupa{i}", (r * math.cos(a), r * math.sin(a), 0.07), (0.03, 0.018, 0.016), pm, P.pan.root,
                       rot=(0, 0, rnd.uniform(0, 180)), seg=10)
            for i in range(5):
                a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 0.14)
                sphere(f"lime{i}", (r * math.cos(a), r * math.sin(a), 0.08), (0.035, 0.012, 0.004), lf, P.pan.root,
                       rot=(0, 0, rnd.uniform(0, 180)), seg=8)
        P.steam = []
        for i in range(6):
            g = Group(f"steam{i}")
            with g:
                g.root = empty(f"steam{i}_root")
                sphere(f"steam{i}_s", (0, 0, 0), 0.06, plain("#ffffff", rough=0.9, alpha=0.3, name="steam"), g.root,
                       seg=12)
            P.steam.append(g)
        # cành tràm ra bông (cận cảnh)
        P.branch = Group("branch")
        with P.branch:
            P.branch.root = empty("branch_root")
            tw = knit("#8a6a4a", st=0.01, name="twig")
            tube("branch_t", [(-0.9, 0, 0), (-0.4, 0, 0.06), (0.1, 0, 0.02), (0.6, 0, 0.1), (0.95, 0, 0.05)], 0.025, tw,
                 P.branch.root)
            leaf = knit("#6f9f55", st=0.008, name="tram_leaf_s")
            P.flowers = []
            for i, x in enumerate((-0.7, -0.52, -0.35, -0.15, 0.0, 0.18, 0.32, 0.5, 0.7)):
                for k, side in enumerate((-1, 1)):
                    sphere(f"bleaf{i}{k}", (x + 0.06, side * 0.03, 0.07), (0.11, 0.025, 0.01), leaf, P.branch.root,
                           rot=(side * 30, -30, side * 20), seg=12)
                P.flowers.append(flower_tram(f"flw{i}", (x, -0.02 + 0.03 * (i % 2), -0.01), P.branch.root, 1.5))
        P.bush = Group("bush")     # bụi cây tiền cảnh để ông và Mão nấp
        with P.bush:
            P.bush.root = empty("fgbush_root")
            m = knit("#5f9446", st=0.03, name="fgbush")
            for i, (x, z, r) in enumerate(((-0.35, 0.18, 0.3), (0.1, 0.22, 0.34), (0.5, 0.16, 0.28), (-0.05, 0.4, 0.24))):
                sphere(f"fgbush{i}", (x, 0, z), r, m, P.bush.root, seg=20)
        P.stool = Group("stool")
        # xuồng ba lá + sào
        P.xuong = Group("xuong")
        with P.xuong:
            P.xuong.root = empty("xuong_root")
            hull = knit("#8a5a32", color2="#74482a", pattern="stripes_z", pscale=22, st=0.025, name="hull")
            sphere("xuong_hull", (0, 0, 0), (1.25, 0.34, 0.2), hull, P.xuong.root, seg=40)
            sphere("xuong_in", (0, 0, 0.165), (1.12, 0.27, 0.04), knit("#5a3a22", st=0.02, name="hull_in"),
                   P.xuong.root, seg=40)
            torus("xuong_rim", (0, 0, 0.18), 1.0, 0.03, hull, P.xuong.root, scale=(1.17, 0.3, 1.0))
            box("xuong_seat", (0.35, 0, 0.17), (0.08, 0.5, 0.04), knit("#a7784a", st=0.02, name="plank"),
                P.xuong.root)
        P.pole = Group("pole")
        with P.pole:
            P.pole.root = empty("pole_root")
            cyl("pole_c", (0, 0, 1.5), 0.022, 3.0, knit("#cdb98f", color2="#b49f74", pattern="stripes_z", pscale=30,
                                                         st=0.012, name="pole"), P.pole.root, seg=10)
        P.ripples = []
        for i in range(4):
            g = Group(f"ripple{i}")
            with g:
                g.root = empty(f"ripple{i}_root")
                torus(f"ripple{i}_t", (0, 0, 0), 0.3, 0.012, knit("#d6efe9", st=0.01, name="ripple"), g.root,
                      scale=(1.0, 0.45, 0.4))
            P.ripples.append(g)
        # miếng tàng mật đang vắt + dòng mật chảy
        P.squeeze = Group("squeeze")
        with P.squeeze:
            P.squeeze.root = empty("squeeze_root")
            P.chunk = empty("chunk", (0, 0, 0.36), P.squeeze.root)
            sphere("chunk_h", (0, 0, 0), (0.2, 0.09, 0.13), knit("#f3b52f", st=0.012, rough=0.32, sheen=0.2, lo=0.8,
                                                                hi=1.15, name="comb_honey"), P.chunk, seg=24)
            for i in range(6):
                sphere(f"chunk_d{i}", (-0.15 + 0.06 * i, -0.06, -0.1 - 0.012 * (i % 2)), 0.022,
                       plain("#f0a020", rough=0.1, coat=1.0, name="honey_drop"), P.chunk, seg=12)
            P.stream = empty("stream", (0, 0, 0.26), P.squeeze.root)
            cyl("stream_c", (0, 0, -0.13), 0.018, 0.26, plain("#f0a020", rough=0.08, coat=1.0, emit=0.4,
                                                              name="honey_stream"), P.stream, seg=12)
            basin_m = plain("#c9ced3", rough=0.3, metal=0.8)
            cyl("sq_basin", (0, 0, 0.04), 0.22, 0.08, basin_m, P.squeeze.root, r2=0.26, seg=28)
            torus("sq_rim", (0, 0, 0.08), 0.26, 0.012, basin_m, P.squeeze.root)
            P.sq_honey = empty("sq_hpiv", (0, 0, 0.01), P.squeeze.root)
            cyl("sq_honey_c", (0, 0, 0.03), 0.215, 0.06, plain("#e0860a", rough=0.12, coat=1.0, name="honey",
                                                              emit=0.35), P.sq_honey, seg=28)
        with P.stool:
            P.stool.root = empty("stool_root")
            tb = knit("#b07a45", color2="#94622f", pattern="stripes_x", pscale=20, st=0.02, name="bamboo")
            cyl("stool_top", (0, 0, 0.36), 0.2, 0.05, tb, P.stool.root, seg=20)
            for i in range(4):
                a = math.radians(45 + i * 90)
                cyl(f"stool_leg{i}", (0.13 * math.cos(a), 0.13 * math.sin(a), 0.17), 0.022, 0.34, tb, P.stool.root,
                    seg=8)

    def all_groups(self):
        out = []
        for v in vars(self).values():
            if isinstance(v, Group):
                out.append(v)
            elif isinstance(v, list):
                out += [g for g in v if isinstance(g, Group)]
        return out


def make_calendar_images():
    from PIL import Image, ImageDraw, ImageFont
    font = os.path.join(HERE, "fonts", "Montserrat-ExtraBold.ttf")
    for day in (1, 12, 20):
        p = os.path.join(HERE, "assets", f"cal_{day}.png")
        im = Image.new("RGB", (256, 256), (250, 246, 236))
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, 256, 60], fill=(205, 60, 50))
        d.text((128, 30), "NGÀY", fill=(255, 255, 255), anchor="mm", font=ImageFont.truetype(font, 34))
        d.text((128, 158), str(day), fill=(40, 40, 40), anchor="mm", font=ImageFont.truetype(font, 130))
        im.save(p)

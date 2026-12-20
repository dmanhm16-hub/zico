# -*- coding: utf-8 -*-
"""Nhân vật len 3D: Mão (mèo mướp đội nón lá, khăn rằn xanh), ông ngoại, bà ngoại, ong.

Giữ đúng ngoại hình bản 2D: màu len, trang phục, mắt hạt cườm, má hồng.
Nhân vật nhìn về phía -Y. Trục: X sang phải (của người xem), Z lên trên.
"""
import math

from lib3d import (Group, arc_pts, bead, box, cone, cyl, empty, felt, knit, plain, sphere, torus, tube)

CAT, CAT_D, CREAM, PINK = "#9ea3ab", "#6f747c", "#f3ece0", "#f2a1ad"
SKIN, WHITE_YARN, INDIGO, MAROON = "#f1c39b", "#f6f3ec", "#3e5c86", "#8c3c4a"
PANTS, GREEN_SCARF, STRAW = "#2e2a2c", "#2f7d4f", "#e0c07a"


# Hiệu ứng chung do render.py đặt mỗi khung: emph = độ nhấn (0..1) ngay lúc chữ nhấn bật lên,
# shake = rung máy ở câu chốt, lens_k = hệ số tiêu cự theo shot (thu nhỏ để nhân vật không bị cắt mép).
FX = {"t": 0.0, "emph": 0.0, "shake": 0.0, "lens_k": 1.0}


def talk_curve(t, k=0.0):
    """Độ mở miệng khi nói: nhịp âm tiết ~6/s, không đều cho tự nhiên."""
    v = abs(math.sin(t * 9.3 + k)) * 0.65 + abs(math.sin(t * 5.1 + 1.3 + k)) * 0.35
    return 0.15 + 0.85 * v


def blink_amt(t, off=0.0, period=2.9):
    p = (t + off) % period
    return 1.0 if p < 0.11 else 0.0


class Actor(Group):
    blink_off = 0.0

    def _std_face(self, head, eye_x, eye_y, eye_z, eye_r, mouth_at, blush_at, blush_r, happy_r=None):
        """Mắt hạt cườm + cung mắt cười + miệng (cười / mở) + má hồng."""
        self.eyes = []
        for side in (-1, 1):
            e = empty(f"{self.name}_eye{side}", (side * eye_x, eye_y, eye_z), head)
            sphere(f"{self.name}_eyeb{side}", (0, 0, 0), (eye_r, eye_r * 0.65, eye_r * 1.08), bead(), e, seg=20)
            sphere(f"{self.name}_eyeh{side}", (eye_r * 0.3, -eye_r * 0.55, eye_r * 0.4), eye_r * 0.28,
                   plain("#ffffff", rough=0.2, emit=0.6), e, seg=12)
            self.eyes.append(e)
        hr = happy_r or eye_r * 1.1
        self.happy = []
        for side in (-1, 1):
            h = empty(f"{self.name}_hap{side}", (side * eye_x, eye_y - 0.004, eye_z), head)
            tube(f"{self.name}_hapc{side}", arc_pts(0, 0, -hr * 0.35, hr, hr * 0.8, 20, 160, 9), hr * 0.22,
                 plain("#1a1414", rough=0.5), h)
            h.scale = (1e-3,) * 3
            self.happy.append(h)
        mx, my, mz, mw = mouth_at
        self.mouth = empty(f"{self.name}_mouth", (mx, my, mz), head)
        self.smile = empty(f"{self.name}_smile", (0, 0, 0), self.mouth)
        tube(f"{self.name}_smilec", arc_pts(0, 0, mw * 0.55, mw, mw * 0.6, 200, 340, 9, y_bulge=0.0), mw * 0.13,
             plain("#3a1c1c", rough=0.5), self.smile)
        self.open = empty(f"{self.name}_open", (0, 0.004, -mw * 0.1), self.mouth)
        sphere(f"{self.name}_openm", (0, 0, 0), (mw * 0.95, mw * 0.45, mw * 0.8), plain("#5a1f26", rough=0.6),
               self.open, seg=20)
        sphere(f"{self.name}_tongue", (0, -mw * 0.12, -mw * 0.45), (mw * 0.6, mw * 0.4, mw * 0.3),
               plain("#e8838f", rough=0.6), self.open, seg=16)
        self.mw = mw
        for side in (-1, 1):
            bx, by, bz = blush_at
            sphere(f"{self.name}_blush{side}", (side * bx, by, bz), blush_r, felt("#f4a3ad"), head, seg=16)

    def face(self, t, talk=0.0, mood="neutral", look=(0, 0), blink=True):
        """talk: 0..1 (1 = đang nói); mood: neutral | happy | shock | sad | angry."""
        b = blink_amt(t, self.blink_off) if blink and mood != "happy" else 0.0
        es = 1.22 if mood == "shock" else 1.0
        for e in self.eyes:
            e.scale = (es, es, max(0.08, es * (1 - b)))
        for i, e in enumerate(self.eyes):
            base = self._eye_base[i]
            e.location = (base[0] + look[0] * 0.012, base[1], base[2] + look[1] * 0.012)
        hs = 1.0 if mood == "happy" else 1e-3
        for h in self.happy:
            h.scale = (hs, hs, hs)
        if mood == "happy":
            for e in self.eyes:
                e.scale = (1e-3,) * 3
        if mood == "shock":
            o = 0.85 + 0.15 * math.sin(t * 7)
            self.open.scale = (0.75, 1, 1.25 * o)
            self.smile.scale = (1e-3,) * 3
        elif talk > 0:
            o = talk * talk_curve(t, self.blink_off)
            self.open.scale = (0.55 + 0.4 * o, 1, max(1e-3, o))
            self.smile.scale = (1, 1, 1) if o < 0.35 else (1e-3,) * 3
        else:
            self.open.scale = (1e-3,) * 3
            self.smile.scale = (1, 1, -1 if mood == "sad" else 1)

    def arms(self, l=(8, 0), r=(8, 0), swing=0.0):
        """(nâng ngang, đưa ra trước) theo độ. swing: biên độ vung tay khi đi."""
        al, ar = self.arm_l, self.arm_r
        al.rotation_euler = (math.radians(-(l[1] + swing)), math.radians(-l[0]), 0)
        ar.rotation_euler = (math.radians(-(r[1] - swing)), math.radians(r[0]), 0)

    def body_pose(self, t, walk=0.0, bob=1.0, lean=0.0, squash=1.0, jump=0.0, head=(0, 0, 0), sway=1.0):
        """walk: tốc độ bước (0 = đứng). head: (nghiêng, quay, cúi) độ."""
        br = 1 + 0.018 * math.sin(t * 2.6 + self.blink_off) * bob
        ph = t * 9.0 * walk
        step = math.sin(ph) if walk else 0.0
        self.body.location.z = self.hip_z + (abs(math.sin(ph)) * 0.035 * min(1, walk * 3) if walk else 0) + jump
        self.body.scale = (1 / math.sqrt(squash), 1 / math.sqrt(squash), squash * br)
        self.body.rotation_euler = (math.radians(lean + step * 2), 0,
                                    math.radians(math.sin(t * 1.3 + self.blink_off) * 2.5 * sway + step * 4))
        self.leg_l.rotation_euler = (math.radians(step * 28), 0, 0)
        self.leg_r.rotation_euler = (math.radians(-step * 28), 0, 0)
        self.leg_l.location.z = self.leg_z + jump
        self.leg_r.location.z = self.leg_z + jump
        tilt, turn, nod = head
        self.head.rotation_euler = (math.radians(nod + math.sin(t * 1.7 + 0.5) * 1.5 * sway),
                                    math.radians(tilt + math.sin(t * 1.1) * 2 * sway),
                                    math.radians(turn))
        return step

    def life(self, t, talk, arm_l, arm_r, head, jump, squash, look, rest):
        """v5: cử chỉ khi nói (tay vung theo câu, gật đầu theo âm tiết, nghiêng đầu), nảy người ở chữ nhấn,
        liếc mắt khi im lặng. Tay đang cầm đồ (khác tư thế nghỉ) thì giữ nguyên."""
        k = self.blink_off
        tilt, turn, nod = head
        if talk > 0:
            e = FX["emph"]
            nod += talk * (3.5 * math.sin(t * 7.1 + k) + 1.8 * math.sin(t * 3.3 + k)) - 7.0 * e
            tilt += talk * 4.0 * math.sin(t * 2.1 + k)
            if tuple(arm_r) == rest:
                arm_r = (arm_r[0] + talk * (16 + 12 * math.sin(t * 2.6 + k)),
                         arm_r[1] + talk * (24 + 16 * math.sin(t * 3.4 + k + 0.8)))
            if tuple(arm_l) == rest:
                arm_l = (arm_l[0] + talk * (6 + 5 * math.sin(t * 2.2 + k + 2.0)),
                         arm_l[1] + talk * (10 + 8 * math.sin(t * 3.0 + k + 2.0)))
            jump += 0.03 * e
            squash *= 1 + 0.07 * e
        if tuple(look) == (0, 0):
            q = math.floor((t + k) * 1.25)          # liếc mắt từng nhịp ~0,8 s
            look = (0.9 * math.sin(q * 2.7 + k), 0.35 * math.sin(q * 1.9 + 2 * k))
        return arm_l, arm_r, (tilt, turn, nod), jump, squash, look

    def _finish(self):
        self._eye_base = [tuple(e.location) for e in self.eyes]
        self.hip_z = self.body.location.z
        self.leg_z = self.leg_l.location.z


# --------------------------------------------------------------------------- Mão
class Mao(Actor):
    blink_off = 0.7

    def __init__(self):
        super().__init__("mao")
        with self:
            fur = knit(CAT, color2=CAT_D, pattern="tabby", pscale=3.2, st=0.021, name="mao_fur")
            cream = knit(CREAM, st=0.019, name="mao_cream")
            pink = felt(PINK)
            self.root = empty("mao_root")
            # chân
            self.leg_l = empty("mao_leg_l", (0.09, 0, 0.13), self.root)
            self.leg_r = empty("mao_leg_r", (-0.09, 0, 0.13), self.root)
            for lg in (self.leg_l, self.leg_r):
                sphere(lg.name + "_m", (0, -0.01, -0.06), (0.07, 0.075, 0.08), fur, lg)
                sphere(lg.name + "_f", (0, -0.05, -0.1), (0.075, 0.1, 0.05), cream, lg)
            # thân
            self.body = empty("mao_body", (0, 0, 0.12), self.root)
            sphere("mao_torso", (0, 0, 0.17), (0.2, 0.18, 0.22), fur, self.body)
            sphere("mao_belly", (0, -0.085, 0.15), (0.14, 0.11, 0.16), cream, self.body)
            # khăn rằn xanh
            scarf = knit(GREEN_SCARF, color2=CREAM, pattern="checker", pscale=22, st=0.012, name="scarf_green")
            torus("mao_scarf", (0, 0, 0.37), 0.155, 0.05, scarf, self.body, rot=(-6, 0, 0))
            sphere("mao_knot", (0.07, -0.15, 0.34), (0.055, 0.035, 0.05), scarf, self.body)
            self.flap = sphere("mao_flap", (0.1, -0.16, 0.25), (0.05, 0.022, 0.09), scarf, self.body, rot=(0, -20, 0))
            # tay
            self.arm_l = empty("mao_arm_l", (0.17, 0, 0.3), self.body)
            self.arm_r = empty("mao_arm_r", (-0.17, 0, 0.3), self.body)
            self.hand_l = empty("mao_hand_l", (0, -0.02, -0.21), self.arm_l)
            self.hand_r = empty("mao_hand_r", (0, -0.02, -0.21), self.arm_r)
            for a in (self.arm_l, self.arm_r):
                sphere(a.name + "_m", (0, 0, -0.09), (0.055, 0.055, 0.12), fur, a)
                sphere(a.name + "_p", (0, -0.01, -0.19), 0.06, cream, a)
            # đuôi cong
            self.tail = empty("mao_tail", (0, 0.15, 0.06), self.body)
            tube("mao_tailc", [(0, 0, 0), (0.04, 0.12, 0.03), (0.13, 0.2, 0.16), (0.13, 0.18, 0.31),
                               (0.05, 0.13, 0.37)], 0.042, fur, self.tail, taper=[1, 1, 1, 0.95, 0.8])
            # đầu
            self.head = empty("mao_head", (0, 0, 0.4), self.body)
            self.ears = []
            sphere("mao_skull", (0, 0, 0.24), (0.3, 0.26, 0.25), fur, self.head)
            sphere("mao_muzzle", (0, -0.205, 0.165), (0.12, 0.075, 0.085), cream, self.head)
            sphere("mao_nose", (0, -0.272, 0.205), (0.03, 0.02, 0.022), pink, self.head, seg=16)
            for side in (-1, 1):   # râu mèo
                for k in (-1, 1):
                    tube(f"mao_wh{side}{k}", [(side * 0.08, -0.26, 0.17 + k * 0.012),
                                              (side * 0.17, -0.27, 0.175 + k * 0.03),
                                              (side * 0.25, -0.25, 0.18 + k * 0.05)], 0.003,
                         plain("#ffffff", rough=0.6), self.head)
            for side in (-1, 1):   # tai
                ear = empty(f"mao_ear{side}", (side * 0.23, 0.0, 0.36), self.head, rot=(0, side * 58, 0))
                self.ears.append((ear, side))
                cone(f"mao_earo{side}", (0, 0, 0.08), 0.1, 0.2, fur, ear)
                cone(f"mao_eari{side}", (0, -0.04, 0.07), 0.065, 0.14, pink, ear, rot=(-8, 0, 0))
            self._std_face(self.head, 0.12, -0.222, 0.27, 0.046, (0, -0.268, 0.145, 0.04),
                           (0.19, -0.165, 0.17), (0.05, 0.02, 0.032))
            # nón lá
            self.hat = empty("mao_hat", (0, 0.0, 0.48), self.head, rot=(-4, 0, 0))
            straw = knit(STRAW, color2="#c9a35e", pattern="stripes_z", pscale=26, st=0.012, name="straw")
            cone("mao_hatc", (0, 0, 0.1), 0.41, 0.2, straw, self.hat, seg=40)
            torus("mao_hatrim", (0, 0, 0.0), 0.405, 0.012, straw, self.hat)
            # má sưng (bị ong chích) — ẩn mặc định
            self.bump = empty("mao_bump", (-0.2, -0.16, 0.17), self.head)
            sphere("mao_bumps", (0, 0, 0), (0.12, 0.1, 0.11), knit("#f08a8a", st=0.014, name="bump"), self.bump)
            self.bump.scale = (1e-3,) * 3
            # mí mắt sưng híp (bị ong chích, "ba ngày hổng mở mắt nổi") — ẩn mặc định
            self.puff = empty("mao_puff", (0, -0.215, 0.28), self.head)
            pm = knit("#e9a3a3", st=0.012, name="puff")
            for side in (-1, 1):
                sphere(f"mao_puff{side}", (side * 0.12, 0, 0.0), (0.085, 0.06, 0.07), pm, self.puff, seg=20)
                box(f"mao_slit{side}", (side * 0.12, -0.058, -0.005), (0.075, 0.006, 0.008), bead(), self.puff)
            self.puff.scale = (1e-3,) * 3
        self._finish()

    def pose(self, t, loc=(0, 0, 0), face=0.0, talk=0.0, mood="neutral", arm_l=(10, 0), arm_r=(10, 0),
             walk=0.0, head=(0, 0, 0), jump=0.0, squash=1.0, look=(0, 0), lean=0.0, tail=1.0):
        arm_l, arm_r, head, jump, squash, look = self.life(t, talk, arm_l, arm_r, head, jump, squash, look, (10, 0))
        self.root.location = loc
        self.root.rotation_euler = (0, 0, math.radians(face))
        self.body_pose(t, walk, head=head, jump=jump, squash=squash, lean=lean)
        self.arms(arm_l, arm_r, swing=25 * math.sin(t * 9 * walk) if walk else 0)
        self.tail.rotation_euler = (0, math.radians(math.sin(t * 2.2) * 12 * tail), math.radians(math.sin(t * 1.4) * 10))
        # v5: tai giật nhẹ từng lúc (mỗi tai một nhịp), đuôi khăn đung đưa theo người
        for ear, side in self.ears:
            p = (t + (0.9 if side > 0 else 0.0)) % 2.6
            flick = math.sin(math.pi * p / 0.18) * 14 if p < 0.18 else 0.0
            ear.rotation_euler = (math.radians(flick * 0.4), math.radians(side * (58 + flick)), 0)
        self.flap.rotation_euler = (math.radians(math.sin(t * 3.1) * 6 + (8 if walk else 0) * math.sin(t * 9 * walk)),
                                    math.radians(-20 + math.sin(t * 2.3) * 5), 0)
        self.face(t, talk, mood, look)


# --------------------------------------------------------------------------- người già
class Elder(Actor):
    def __init__(self, name, shirt, female=False):
        super().__init__(name)
        self.female = female
        with self:
            sh = knit(shirt, st=0.024, name=f"{name}_shirt")
            sh_d = knit(shirt, st=0.024, lo=0.42, hi=0.85, name=f"{name}_shirt_d")
            skin = knit(SKIN, st=0.016, lo=0.78, hi=1.08, bump=0.4, name="skin")
            pants = knit(PANTS, st=0.022, lo=0.6, hi=1.5, name="pants")
            white = knit(WHITE_YARN, st=0.016, name="white_yarn")
            self.root = empty(f"{name}_root")
            self.leg_l = empty(f"{name}_leg_l", (0.1, 0, 0.5), self.root)
            self.leg_r = empty(f"{name}_leg_r", (-0.1, 0, 0.5), self.root)
            for lg in (self.leg_l, self.leg_r):
                cyl(lg.name + "_m", (0, 0, -0.23), 0.085, 0.46, pants, lg, r2=0.095)
                sphere(lg.name + "_f", (0, -0.045, -0.47), (0.075, 0.12, 0.04),
                       knit("#8a5a32", st=0.012, name="sandal"), lg)
                sphere(lg.name + "_s", (0, -0.035, -0.445), (0.06, 0.1, 0.03), skin, lg)
            self.body = empty(f"{name}_body", (0, 0, 0.46), self.root)
            sphere(f"{name}_torso", (0, 0, 0.3), (0.28, 0.23, 0.37), sh, self.body)
            # cúc áo bà ba + túi
            for k, z in enumerate((0.52, 0.42, 0.32, 0.22)):
                y = -0.23 * math.sqrt(max(0.0, 1 - ((z - 0.3) / 0.37) ** 2)) - 0.006
                sphere(f"{name}_btn{k}", (0, y, z), 0.018, plain("#efe6d6", rough=0.3, coat=0.5), self.body, seg=12)
            for side in (-1, 1):
                box(f"{name}_pocket{side}", (side * 0.13, -0.19, 0.13), (0.1, 0.02, 0.08), sh_d, self.body,
                    rot=(-25, 0, side * 22))
            self.arm_l = empty(f"{name}_arm_l", (0.26, 0, 0.55), self.body)
            self.arm_r = empty(f"{name}_arm_r", (-0.26, 0, 0.55), self.body)
            for a in (self.arm_l, self.arm_r):
                sphere(a.name + "_m", (0, 0, -0.17), (0.075, 0.075, 0.21), sh, a)
                sphere(a.name + "_h", (0, -0.01, -0.37), 0.068, skin, a)
            self.hand_l = empty(f"{name}_hand_l", (0, -0.02, -0.39), self.arm_l)
            self.hand_r = empty(f"{name}_hand_r", (0, -0.02, -0.39), self.arm_r)
            self.head = empty(f"{name}_head", (0, 0, 0.66), self.body)
            sphere(f"{name}_skull", (0, 0, 0.27), (0.29, 0.26, 0.28), skin, self.head)
            sphere(f"{name}_nose", (0, -0.27, 0.25), (0.052, 0.042, 0.045), knit("#eaa98a", st=0.01, name="nose"),
                   self.head, seg=16)
            for side in (-1, 1):
                sphere(f"{name}_ear{side}", (side * 0.285, 0.0, 0.25), (0.045, 0.04, 0.07), skin, self.head, seg=16)
            self._std_face(self.head, 0.11, -0.247, 0.32, 0.036, (0, -0.258, 0.14, 0.045),
                           (0.17, -0.215, 0.21), (0.055, 0.02, 0.035), happy_r=0.042)
            if not female:
                hair = white  # tóc bạc, lông mày, râu trắng
                for side in (-1, 1):
                    sphere(f"{name}_side{side}", (side * 0.25, 0.04, 0.33), (0.09, 0.13, 0.1), hair, self.head)
                    sphere(f"{name}_brow{side}", (side * 0.115, -0.245, 0.4), (0.075, 0.03, 0.032), hair, self.head,
                           rot=(0, side * -12, 0))
                    sphere(f"{name}_mus{side}", (side * 0.075, -0.272, 0.19), (0.095, 0.045, 0.042), hair,
                           self.head, rot=(0, side * 18, side * -8))
                sphere(f"{name}_back", (0, 0.16, 0.25), (0.22, 0.12, 0.12), hair, self.head)
                # khăn rằn đen trắng quấn đầu
                kr = knit("#2b2b2b", color2=CREAM, pattern="checker", pscale=24, st=0.012, name="scarf_bw")
                sphere(f"{name}_cap", (0, 0.02, 0.43), (0.295, 0.27, 0.17), kr, self.head, rot=(-8, 0, 0))
                torus(f"{name}_band", (0, 0.0, 0.405), 0.265, 0.045, kr, self.head, rot=(-8, 0, 0),
                      scale=(1, 0.93, 1))
                sphere(f"{name}_knot", (0.255, 0.05, 0.46), (0.05, 0.06, 0.055), kr, self.head)
                sphere(f"{name}_tail1", (0.29, 0.07, 0.39), (0.03, 0.05, 0.08), kr, self.head, rot=(0, 25, 0))
                sphere(f"{name}_tail2", (0.3, 0.12, 0.4), (0.028, 0.04, 0.075), kr, self.head, rot=(0, 40, 0))
            # giọt mồ hôi — ẩn mặc định
            self.sweat = empty(f"{name}_sweat", (0.2, -0.22, 0.42), self.head)
            sphere(f"{name}_sweats", (0, 0, 0), (0.035, 0.025, 0.05), plain("#8fd3ff", rough=0.05, coat=1.0),
                   self.sweat, seg=16)
            self.sweat.scale = (1e-3,) * 3
            if female:
                hair = knit("#a9a5a0", st=0.015, name="gray_hair")
                sphere(f"{name}_hair", (0, 0.035, 0.36), (0.305, 0.275, 0.22), hair, self.head, rot=(-14, 0, 0))
                sphere(f"{name}_bun", (0, 0.21, 0.47), 0.11, hair, self.head)
                box(f"{name}_comb", (0, 0.24, 0.56), (0.13, 0.03, 0.035), knit("#9a6a3c", st=0.008, name="comb"),
                    self.head, rot=(10, 0, 0))
                for side in (-1, 1):
                    sphere(f"{name}_brow{side}", (side * 0.11, -0.25, 0.39), (0.05, 0.02, 0.014), hair, self.head)
        self._finish()

    def pose(self, t, loc=(0, 0, 0), face=0.0, talk=0.0, mood="neutral", arm_l=(8, 0), arm_r=(8, 0),
             walk=0.0, head=(0, 0, 0), jump=0.0, squash=1.0, look=(0, 0), lean=0.0):
        arm_l, arm_r, head, jump, squash, look = self.life(t, talk, arm_l, arm_r, head, jump, squash, look, (8, 0))
        self.root.location = loc
        self.root.rotation_euler = (0, 0, math.radians(face))
        self.body_pose(t, walk, head=head, jump=jump, squash=squash, lean=lean)
        self.arms(arm_l, arm_r, swing=22 * math.sin(t * 9 * walk) if walk else 0)
        self.face(t, talk, mood, look)


class Grandpa(Elder):
    blink_off = 1.6

    def __init__(self):
        super().__init__("ong", INDIGO)


class Grandma(Elder):
    blink_off = 0.2

    def __init__(self):
        super().__init__("ba", MAROON, female=True)


# --------------------------------------------------------------------------- ong
class Bee(Group):
    def __init__(self, idx):
        super().__init__(f"bee{idx}")
        self.k = idx * 1.37
        with self:
            yel = knit("#f7c22f", color2="#2c2626", pattern="stripes_y", pscale=9.0, st=0.008, name="bee_body")
            blk = knit("#2c2626", st=0.008, name="bee_black")
            wing = plain("#ffffff", rough=0.35, alpha=0.75, name="bee_wing", spec=0.3)
            self.root = empty(f"bee{idx}_root")
            self.body = empty(f"bee{idx}_body", (0, 0, 0), self.root)
            sphere(f"bee{idx}_abd", (0, 0.03, 0), (0.085, 0.12, 0.085), yel, self.body)
            sphere(f"bee{idx}_head", (0, -0.1, 0.02), 0.062, blk, self.body)
            for side in (-1, 1):
                sphere(f"bee{idx}_eye{side}", (side * 0.03, -0.152, 0.035), 0.016, plain("#ffffff", rough=0.2),
                       self.body, seg=12)
                sphere(f"bee{idx}_pup{side}", (side * 0.031, -0.165, 0.035), 0.009, bead(), self.body, seg=10)
                tube(f"bee{idx}_ant{side}", [(side * 0.02, -0.13, 0.07), (side * 0.04, -0.17, 0.12),
                                             (side * 0.06, -0.16, 0.15)], 0.005, blk, self.body)
                sphere(f"bee{idx}_ball{side}", (side * 0.06, -0.16, 0.152), 0.012, blk, self.body, seg=10)
                sphere(f"bee{idx}_blush{side}", (side * 0.05, -0.135, 0.0), (0.014, 0.006, 0.009),
                       plain("#f08090", rough=0.6), self.body, seg=10)
            cone(f"bee{idx}_sting", (0, 0.155, 0), 0.02, 0.05, blk, self.body, rot=(-90, 0, 0), seg=12)
            self.wings = []
            for side in (-1, 1):
                w = empty(f"bee{idx}_wing{side}", (side * 0.03, 0.0, 0.07), self.body)
                sphere(f"bee{idx}_wm{side}", (side * 0.06, 0.03, 0.035), (0.06, 0.04, 0.008), wing, w,
                       rot=(0, side * -25, 0), seg=16)
                self.wings.append(w)

    def pose(self, t, loc, heading=0.0, scale=0.35, bank=0.0, flap=True, pitch=0.0):
        self.root.location = loc
        self.root.rotation_euler = (math.radians(pitch), math.radians(bank), math.radians(heading))
        self.root.scale = (scale * 1.45,) * 3
        a = math.sin(t * 47 + self.k) * 38 if flap else 10
        for side, w in zip((-1, 1), self.wings):
            w.rotation_euler = (0, math.radians(side * a), 0)
        self.body.location.z = math.sin(t * 6 + self.k) * 0.015


def heading_to(dx, dy):
    """Góc quay quanh Z để mặt ong (hướng -Y) nhìn theo vector (dx, dy)."""
    return math.degrees(math.atan2(dx, -dy))

# -*- coding: utf-8 -*-
"""Kịch bản phân cảnh: mỗi câu thoại = một shot (cắt cảnh liên tục như video mẫu).

text : phụ đề; phần trong *...* hiện thành chữ nhấn (serif nghiêng, to) và vẫn được đọc.
speak: văn bản cho giọng đọc (None = lấy text bỏ dấu *).
bg   : bối cảnh; cam: (cx, cy, zoom) đầu shot, cam2: cuối shot (đẩy máy / lia máy).
draw : hàm vẽ tiền cảnh f(ctx, t, d) với t = thời gian trong shot, d = độ dài shot.
sfx  : [(giây trong shot, tên hiệu ứng, âm lượng)].
"""
import math

import chars as C
import world as Wd
from knit import clamp01, ease_out, ease_in_out, back_out
from world import FEET, KEO_A, KEO_B


def since(t, a, d=0.35):
    return clamp01((t - a) / d)


def lerp(a, b, x):
    return a + (b - a) * x


def bees_to_comb(ctx, t, n, grow, start_x=1250, seed=0, speed=0.55):
    for i in range(n):
        ph = clamp01(t * speed - i * 0.05)
        tx, ty = Wd.comb_point(((i * 37) % 9 - 4) / 10, 0.2 + (i % 5) / 8, max(grow, 0.3))
        sx, sy = start_x + (i % 4) * 70, 380 + (i % 6) * 70
        e = ease_in_out(ph)
        C.bee(ctx, lerp(sx, tx, e) + math.sin(t * 5 + i) * 10 * (1 - e),
              lerp(sy, ty, e), 0.32, t + i, flip=True)


def bees_on_comb(ctx, t, grow, n=14, s=0.26, seed=3):
    for i in range(int(n * grow)):
        u = ((i * 53) % 17) / 17 - 0.45
        v = 0.15 + ((i * 29) % 11) / 16
        x, y = Wd.comb_point(u * 0.9, v, grow)
        C.bee(ctx, x + math.sin(t * 3 + i) * 6, y + math.cos(t * 2.4 + i) * 4, s, t + i * 0.4, flip=i % 2 == 0)


# --------------------------------------------------------------------- các shot
def d01(ctx, t, d):
    Wd.keo(ctx); Wd.comb(ctx, 1.0, 0, t=t); bees_on_comb(ctx, t, 1.0)
    C.swarm(ctx, 600, 980, 6, 300, 160, t, 0.3, seed=2)


def d02(ctx, t, d):
    Wd.keo(ctx); Wd.comb(ctx, 1.0, 0, t=t); bees_on_comb(ctx, t, 1.0)
    for i in range(8):
        ph = (t * 0.45 + i / 8) % 1
        out = i % 2 == 0
        x = lerp(700, 1250, ph if out else 1 - ph)
        y = lerp(950, 420 + i * 40, ph if out else 1 - ph)
        C.bee(ctx, x, y, 0.3, t + i, flip=not out)


def d03(ctx, t, d):
    Wd.keo(ctx); Wd.comb(ctx, 1.0, 0, t=t); bees_on_comb(ctx, t, 1.0)
    k = ease_out(clamp01(t / (d * 0.45)))
    x = lerp(1250, 780, k)
    stung = t > d * 0.55
    C.cat(ctx, x, FEET + 40, 0.8, t, walk=1 if k < 1 else 0, flip=True, mood="shock" if stung else "happy",
          bump=clamp01((t - d * 0.55) / 0.3), arm_r=1.8 if stung else 0.2, arm_l=1.8 if stung else 0.2)
    if t > d * 0.35:
        C.swarm(ctx, x, FEET - 420, 9, 170, 90, t * 1.8, 0.32, seed=9, angry=True)


def d04(ctx, t, d):
    C.grandpa(ctx, 540, FEET - 30, 0.85, t, talk=False, mood="happy", arm_l=0.7, arm_r=0.7)
    for i in range(4):
        Wd.jar(ctx, 250 + i * 195, FEET + 210, 0.95 * back_out(since(t, 0.3 + i * 0.18, 0.35)))


def d05(ctx, t, d):
    C.cat(ctx, 540, FEET, 0.95, t, talk=True, mood="neutral", arm_r=2.3 + 0.25 * math.sin(t * 9))


def d06(ctx, t, d):
    C.bee(ctx, 540, 900, 3.3 * back_out(since(t, 0.05, 0.4)), t)
    C.swarm(ctx, 540, 900, 5, 420, 300, t, 0.35, seed=12)


def d07(ctx, t, d):
    p = ease_in_out(since(t, 0.3, d * 0.8))
    Wd.keo(ctx, p)
    C.grandpa(ctx, 250, FEET, 0.85, t, mood="neutral", arm_l=2.5 if p < 1 else 0.2, arm_r=2.5 if p < 1 else 0.3)


def d08(ctx, t, d):
    Wd.keo(ctx)
    C.grandpa(ctx, 270, FEET, 0.9, t, mood="happy", arm_r=2.55 + 0.08 * math.sin(t * 6))


def d09(ctx, t, d):
    Wd.keo(ctx)


def d10(ctx, t, d):
    Wd.keo(ctx)
    C.grandpa(ctx, 250, FEET, 0.85, t, talk=False, mood="happy", arm_r=1.55)
    for i in range(5):
        ph = (t * 0.35 + i / 5) % 1
        C.bee(ctx, lerp(1200, 620, ph), 560 + math.sin(ph * 6 + i) * 50 + i * 30, 0.3, t + i, flip=True)


def d11(ctx, t, d):
    C.cat(ctx, 560, FEET, 0.95, t, talk=True, mood="neutral", arm_r=1.0, prop=Wd.net, look=(1, -1))


def d12(ctx, t, d):
    C.grandpa(ctx, 470, FEET, 0.9, t, talk=True, mood="neutral", tilt=0.12 * math.sin(t * 9), arm_r=0.3)
    Wd.x_mark(ctx, 715, 800, 0.6 * back_out(since(t, 0.15, 0.3)))


def d13(ctx, t, d):
    g = 0.05 + 0.3 * ease_out(clamp01(t / d))
    Wd.keo(ctx); Wd.comb(ctx, g, 0, t=t)
    bees_to_comb(ctx, t, 16, g)


def d14(ctx, t, d):
    Wd.tram_branch(ctx, 600, 860, 1.25, t)
    for i in range(4):
        ph = (t * 0.4 + i / 4) % 1
        C.bee(ctx, lerp(150, 950, ph), 640 + math.sin(ph * 8 + i) * 40 + i * 30, 0.55, t + i)


def d15(ctx, t, d):
    q = ease_in_out(clamp01(t / max(1.0, d - 0.3)))
    Wd.keo(ctx); Wd.comb(ctx, 0.35 + 0.65 * q, 0, t=t); bees_on_comb(ctx, t, 0.35 + 0.65 * q)
    Wd.calendar(ctx, 880, 560, 0.8 * back_out(since(t, 0.05, 0.3)), 1 + int(19 * q))


def d16(ctx, t, d):
    C.cat(ctx, 540, FEET, 0.95, t, talk=True, mood="neutral", arm_l=2.2, arm_r=2.2, hat=True)


def d17(ctx, t, d):
    amt = clamp01((t - 0.5) / 0.8)
    Wd.keo(ctx); Wd.comb(ctx, 1.0, 0, t=t)
    bees_on_comb(ctx, t, 1 - amt)
    C.swarm(ctx, lerp(650, 960, amt), lerp(1000, 420, amt), 14, 150, 110, t, 0.3, seed=21)
    C.grandpa(ctx, 210, FEET, 0.9, t, mood="neutral", arm_r=2.0, prop=Wd.torch)
    Wd.smoke(ctx, 350, 1000, t, amt)


def d18(ctx, t, d):
    cut = ease_in_out(since(t, 0.3, d * 0.8))
    Wd.keo(ctx); Wd.comb(ctx, 1.0, cut, t=t)
    x, y = Wd.comb_point(lerp(-0.5, 0.5, cut), 0.32)
    ctx.save(); ctx.translate(x, y + 60); Wd.knife(ctx, t); ctx.restore()


def d19(ctx, t, d):
    Wd.keo(ctx); Wd.comb(ctx, 1.0, 1.0, t=t)
    for i in range(9):
        x, y = Wd.comb_point(((i * 31) % 9 - 4) / 10, 0.62 + (i % 3) * 0.13)
        C.bee(ctx, x, y, 0.16, t + i * 0.5, flip=i % 2 == 0)


def d20(ctx, t, d):
    cut = 1 - ease_in_out(clamp01(t / d))
    Wd.keo(ctx); Wd.comb(ctx, 1.0, cut, t=t)
    bees_to_comb(ctx, t, 14, 1.0, speed=0.7)


def d21(ctx, t, d):
    for i in range(5):
        fill = 0.9 * ease_out(since(t, 0.2 + i * 0.35, 0.6))
        Wd.jar(ctx, 200 + i * 170, FEET, 0.85, max(0.02, fill))


def d22(ctx, t, d):
    def hold(c, tt):
        Wd.jar(c, 0, 40, 0.6)
    C.grandpa(ctx, 540, FEET, 0.9, t, mood="happy", arm_r=1.4, arm_l=0.6, prop=hold)
    for k in range(7):
        cp = since(t, 0.2 + k * 0.3, 1.0)
        if 0 < cp < 1:
            Wd.coin(ctx, lerp(150 + k * 120, 200 + k * 110, cp), lerp(300, FEET, cp), 0.9, t + k)


def d23(ctx, t, d):
    C.grandpa(ctx, 540, FEET, 0.9, t, talk=True, mood="neutral", sweat=True, arm_r=2.7, tilt=-0.06)


def d24(ctx, t, d):
    Wd.fire(ctx, 820, 1330, 1.1 * back_out(since(t, 0.1, 0.4)), t)
    Wd.smoke(ctx, 760, 1180, t, 0.8, seed=5)
    C.grandpa(ctx, 260, FEET, 0.9, t, mood="shock", sweat=True, arm_l=0.6, arm_r=0.6)


def d25(ctx, t, d):
    Wd.keo(ctx); Wd.comb(ctx, 0.6, 0, t=t)
    Wd.rain_cloud(ctx, 560, 420, 1.4 * back_out(since(t, 0.05, 0.4)), t)
    for i in range(10):
        ph = clamp01(t * 0.6 - i * 0.06)
        x, y = Wd.comb_point(((i * 31) % 9 - 4) / 10, 0.3, 0.6)
        C.bee(ctx, lerp(x, -150, ease_in_out(ph)), lerp(y, 500 + i * 40, ease_in_out(ph)), 0.3, t + i, flip=False)


def d26(ctx, t, d):
    C.cat(ctx, 540, FEET, 0.95, t, talk=t > 0.4, mood="shock" if t > 0.6 else "neutral",
          bump=1.7 * clamp01((t - 0.6) / 0.5), arm_r=2.4 if t > 0.6 else 0.2)
    C.swarm(ctx, 540, 820, 6, 300, 120, t * 1.8, 0.4, seed=4, angry=True)


def d27(ctx, t, d):
    Wd.jar(ctx, 360, FEET + 60, back_out(since(t, 0.1, 0.35)))
    Wd.wax(ctx, 720, FEET + 60, 1.1 * back_out(since(t, d * 0.45, 0.35)))


def d28(ctx, t, d):
    def hold(c, tt):
        Wd.plate(c, 0, 20, 0.55, tt)
    C.grandma(ctx, 470, FEET, 0.9, t, talk=False, mood="happy", arm_r=1.5, prop=hold)
    C.cat(ctx, 860, FEET + 40, 0.75, t, flip=True, mood="happy", talk=False, tilt=0.15 * math.sin(t * 2))


def d29(ctx, t, d):
    Wd.jar(ctx, 240, FEET + 60, back_out(since(t, 0.05, 0.3)))
    Wd.wax(ctx, 540, FEET + 60, back_out(since(t, 0.3, 0.3)))
    Wd.plate(ctx, 840, FEET + 20, 0.8 * back_out(since(t, 0.55, 0.3)), t)


def d30(ctx, t, d):
    C.grandpa(ctx, 380, FEET, 0.9, t, talk=True, mood="neutral", arm_r=1.1 + 0.2 * math.sin(t * 3))
    C.cat(ctx, 790, FEET + 40, 0.75, t, flip=True, mood="neutral", look=(-1, 0))


def d31(ctx, t, d):
    C.grandpa(ctx, 380, FEET, 0.9, t, talk=True, mood="neutral", tilt=0.05 * math.sin(t * 2), arm_r=1.3)


def d32(ctx, t, d):
    Wd.lamp_glow(ctx, 330, 1050, 0.55)
    p = ease_in_out(since(t, 0.6, d * 0.6))
    Wd.keo(ctx, p, a=(470, 1170), b=(690, 1130), base=FEET + 40 - 320, s=0.6)
    Wd.desk(ctx, 560, FEET + 40)
    C.cat(ctx, 260, FEET + 120, 0.8, t, mood="happy" if p >= 1 else "neutral", arm_r=2.4 if p < 1 else 0.3)


def d33(ctx, t, d):
    Wd.lamp_glow(ctx, 330, 1050, 0.55)
    Wd.keo(ctx, 1, a=(470, 1170), b=(690, 1130), base=FEET + 40 - 320, s=0.6)
    Wd.desk(ctx, 560, FEET + 40)
    gx = lerp(1250, 880, ease_out(since(t, 0, 0.8)))
    C.grandpa(ctx, gx, FEET + 40, 0.9, t, flip=True, walk=1 if gx > 885 else 0, talk=t > 0.6,
              mood="neutral", tilt=0.1)


def d34(ctx, t, d):
    Wd.lamp_glow(ctx, 330, 1050, 0.55)
    Wd.keo(ctx, 1, a=(470, 1170), b=(690, 1130), base=FEET + 40 - 320, s=0.6)
    Wd.desk(ctx, 560, FEET + 40)
    landed = since(t, d - 2.2, 1.2)
    C.cat(ctx, 270, FEET + 120, 0.85, t, talk=t < d - 2.0, mood="shock" if landed >= 1 else "neutral",
          look=(1, 0))
    C.grandpa(ctx, 860, FEET + 40, 0.85, t, flip=True, mood="shock" if landed >= 1 else "neutral")
    if landed > 0:
        C.bee(ctx, lerp(1150, 640, ease_out(landed)), lerp(500, 1150, ease_out(landed)), 0.5, t, flip=True)


SHOTS = [
    dict(text="Ông ngoại tôi có một đám thợ *kỳ cục lắm*.", bg="forest", cam=(600, 1000, 1.9), cam2=(600, 1000, 2.05),
         draw=d01, sfx=[(0.1, "buzz", 0.7)]),
    dict(text="Làm từ sáng tới tối, không lương, không nghỉ.", bg="forest", cam=(620, 950, 1.25), cam2=(620, 950, 1.35),
         draw=d02, sfx=[(0.2, "buzz", 0.5)]),
    dict(text="Ai lại gần là bị đánh *sưng mặt*.", bg="forest", cam=(760, 1200, 1.45), draw=d03,
         sfx=[(1.0, "buzz", 0.9), ("0.55d", "boing", 1.0)]),
    dict(text="Vậy mà mỗi mùa, tụi nó còn nộp cho ông *mấy lít vàng*.", bg="yard", cam=(540, 1300, 1.12),
         cam2=(540, 1300, 1.2), draw=d04, sfx=[(0.3, "pop", 0.6), (0.48, "pop", 0.6), (0.66, "pop", 0.6),
                                               (0.84, "pop", 0.6), (1.4, "ding", 0.7)]),
    dict(text="Tôi là Mão,", bg="yard", cam=(540, 1180, 2.0), draw=d05, sfx=[]),
    dict(text="còn đám thợ của ông ngoại là *ong mật*.", bg="forest", cam=(540, 900, 1.0), cam2=(540, 900, 1.08),
         draw=d06, sfx=[(0.05, "pop", 0.8), (0.2, "buzz", 0.8)]),
    dict(text="Muốn ong tới làm, trước hết phải *gác kèo*.", bg="forest", cam=(540, 1100, 1.0), cam2=(540, 1100, 1.05), draw=d07,
         sfx=[("0.85d", "thud", 0.9)]),
    dict(text="Kèo là một khúc cây tràm thẳng,", bg="forest", cam=(380, 1000, 1.55), cam2=(460, 980, 1.6), draw=d08),
    dict(text="gác nghiêng nghiêng giữa khoảng trống trong rừng.", bg="forest", cam=(540, 1050, 1.0),
         cam2=(540, 1050, 1.1), draw=d09),
    dict(text="Cao vừa tầm đầu, có bóng mát, có đường cho ong bay ra bay vô.", bg="forest", cam=(540, 1050, 1.02),
         draw=d10, sfx=[(0.5, "buzz", 0.5)]),
    dict(text="Xong rồi đi bắt ong về thả hả?", bg="forest", cam=(580, 1200, 1.75), draw=d11, sfx=[(0.1, "whoosh", 0.5)]),
    dict(text="*Hổng có!*", speak="Hổng có!", bg="forest", cam=(520, 1000, 1.9), draw=d12, sfx=[(0.15, "thud", 1.0)]),
    dict(text="Ong đi kiếm chỗ ở, thấy kèo vừa ý là tự bu lại làm tổ.", bg="forest", cam=(600, 950, 1.3), draw=d13,
         sfx=[(0.2, "buzz", 0.8), (1.5, "buzz", 0.6)]),
    dict(text="Bông tràm nở trắng rừng, khỏi cần ai cho ăn.", bg="forest", cam=(540, 880, 1.05), cam2=(600, 880, 1.1),
         draw=d14),
    dict(text="Chừng hai chục ngày, tổ đã *nặng trĩu mật*.", bg="forest", cam=(620, 920, 1.2), draw=d15,
         sfx=[(0.1, "pop", 0.8), ("0.9d", "ding", 0.8)]),
    dict(text="Giờ tới khúc *ăn ong*.", bg="forest", cam=(540, 1180, 2.0), draw=d16, sfx=[(0.0, "whoosh", 0.6)]),
    dict(text="Ông ngoại đốt bó un, khói bay mù mịt, ong dạt qua một bên.", bg="forest", cam=(560, 1050, 1.1),
         draw=d17, sfx=[(0.4, "whoosh", 0.7), (0.8, "buzz", 0.8)]),
    dict(text="Ông chỉ cắt cái ngọn chứa mật,", bg="forest", cam=(620, 1000, 1.85), draw=d18,
         sfx=[(0.4, "snip", 1.0), (1.0, "snip", 0.9)]),
    dict(text="còn phần ổ nuôi ong con thì chừa lại.", bg="forest", cam=(620, 1040, 1.95), draw=d19),
    dict(text="Có vậy ong mới làm tiếp, một kèo ăn được *mấy lần*.", bg="forest", cam=(600, 950, 1.3), draw=d20,
         sfx=[(0.3, "buzz", 0.7)]),
    dict(text="Một tổ lớn cho mấy lít mật,", bg="yard", cam=(540, 1400, 1.2), draw=d21,
         sfx=[(0.3, "pour", 0.7), (1.0, "pour", 0.6)]),
    dict(text="mật ong rừng tràm bán *mấy trăm ngàn* một lít.", bg="yard", cam=(540, 1100, 1.3), draw=d22,
         sfx=[(0.6, "coin", 0.7), (0.9, "coin", 0.6), (1.2, "coin", 0.6), (1.5, "coin", 0.6)]),
    dict(text="Nhưng mà làm chủ thợ *đâu có sướng*.", bg="yard", cam=(540, 960, 1.9), draw=d23),
    dict(text="Mùa khô phải canh cháy rừng,", bg="forest_dusk", cam=(540, 1150, 1.1), draw=d24,
         sfx=[(0.1, "whoosh", 0.7)]),
    dict(text="mưa dầm thì ong bỏ đi,", bg="forest", cam=(560, 900, 1.2), draw=d25, sfx=[(0.1, "rain", 0.7)]),
    dict(text="vụng tay là bị chích sưng như *cái bánh bao*.", bg="forest", cam=(540, 1150, 2.0), draw=d26,
         sfx=[(0.5, "buzz", 0.8), (0.65, "boing", 1.0)]),
    dict(text="Mật thì bán, sáp ong đem nấu,", bg="yard", cam=(540, 1400, 1.3), draw=d27,
         sfx=[(0.1, "pop", 0.7), ("0.45d", "pop", 0.7)]),
    dict(text="nhộng ong bà ngoại rang lá chanh *thơm điếc mũi*.", bg="yard", cam=(600, 1150, 1.35), draw=d28,
         sfx=[(0.2, "sizzle", 0.5)]),
    dict(text="*Không bỏ thứ gì hết.*", speak="Không bỏ thứ gì hết.", bg="yard", cam=(540, 1400, 1.15), draw=d29,
         sfx=[(0.05, "pop", 0.6), (0.3, "pop", 0.6), (0.55, "pop", 0.6)]),
    dict(text="Ông ngoại nói: mình không có bắt nó, mình chỉ mời nó.", bg="yard_dusk", cam=(560, 1150, 1.15),
         draw=d30),
    dict(text="Lấy vừa đủ, chừa đường sống, năm sau nó còn về.", bg="yard_dusk", cam=(400, 990, 1.85),
         cam2=(400, 990, 1.95), draw=d31),
    dict(text="Tôi nghe xong, đem một cây kèo gác ngay trên bàn học.", bg="room", cam=(540, 1250, 1.05), draw=d32,
         sfx=[(0.6, "whoosh", 0.5), ("0.65d", "thud", 0.7)]),
    dict(text="Ông ngoại hỏi: mày gác cái gì đó?", bg="room", cam=(740, 1080, 1.45), draw=d33,
         sfx=[(0.05, "steps", 0.6)]),
    dict(text="Dạ, con gác thử, coi có ai tới *làm bài tập giùm* không.", bg="room", cam=(560, 1200, 1.1),
         draw=d34, tail=2.4, sfx=[("-2.2", "buzz", 0.9), ("-1.0", "boing", 0.9)]),
]

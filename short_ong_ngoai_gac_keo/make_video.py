# -*- coding: utf-8 -*-
"""Dựng video Short dọc 1080x1920 kiểu "true-story cartoon short".

    python3 make_video.py            # dựng toàn bộ -> out/ong_ngoai_gac_keo.mp4
    python3 make_video.py --preview  # chỉ xuất vài khung hình mẫu vào out/preview/

Cần: python3, pycairo, numpy, ffmpeg, espeak-ng (giọng đọc tiếng Việt).
"""
import json
import math
import os
import random
import subprocess
import sys
import unicodedata
import wave
from multiprocessing import Pool

import cairo
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import draw as D  # noqa: E402
import draw_ong as O  # noqa: E402
from draw import W, H, GROUND, hexc, ease_out, back_out, clamp01, ease_in_out  # noqa: E402
from script import SCENES, TITLE  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
TMP = os.path.join(OUT, "tmp")
FPS = 30
SR = 44100
VOICE = dict(voice="vi-vn-x-south", speed=165, pitch=50)
GAP_LINE = 0.22
GAP_SCENE = 0.40
LEAD_IN = 0.35
TAIL = 1.8


# =================================================================== AUDIO: TTS
def nfc(s):
    return unicodedata.normalize("NFC", s)


def read_wav(path):
    with wave.open(path) as w:
        sr = w.getframerate()
        n = w.getnframes()
        data = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
        if w.getnchannels() == 2:
            data = data.reshape(-1, 2).mean(1)
    if sr != SR:
        x_old = np.linspace(0, 1, len(data), endpoint=False)
        x_new = np.linspace(0, 1, int(len(data) * SR / sr), endpoint=False)
        data = np.interp(x_new, x_old, data).astype(np.float32)
    return data


def trim_silence(x, thr=0.01):
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x
    a = max(0, idx[0] - int(0.02 * SR))
    b = min(len(x), idx[-1] + int(0.05 * SR))
    return x[a:b]


def tts(text, path):
    if not os.path.exists(path):
        subprocess.run(["espeak-ng", "-v", VOICE["voice"], "-s", str(VOICE["speed"]),
                        "-p", str(VOICE["pitch"]), "-w", path, text], check=True)
    return trim_silence(read_wav(path))


def word_times(caption, start, dur):
    """Ước lượng thời điểm từng chữ theo độ dài âm tiết."""
    words = caption.split()
    weights = [len(w.strip(",.:!?…")) + 2.5 + (2.0 if w[-1] in ",.:!?…" else 0) for w in words]
    total = sum(weights)
    t = start
    out = []
    for w, wt in zip(words, weights):
        d = dur * wt / total
        out.append({"w": w, "t0": t, "t1": t + d})
        t += d
    return out


def build_timeline():
    os.makedirs(TMP, exist_ok=True)
    t = LEAD_IN
    lines, scenes, voice_clips = [], [], []
    for si, (name, ls) in enumerate(SCENES):
        s0 = t if si else 0.0
        marks = []
        for li, (cap, spoken) in enumerate(ls):
            cap = nfc(cap)
            audio = tts(nfc(spoken or cap), os.path.join(TMP, f"v_{si:02d}_{li}.wav"))
            d = len(audio) / SR
            marks.append(t - s0)
            voice_clips.append((t, audio))
            lines.append({"scene": si, "text": cap, "t0": t, "t1": t + d,
                          "words": word_times(cap, t, d)})
            t += d + GAP_LINE
        t += GAP_SCENE - GAP_LINE
        scenes.append({"name": name, "t0": s0, "marks": marks})
    total = t + TAIL
    for i, s in enumerate(scenes):
        s["t1"] = scenes[i + 1]["t0"] if i + 1 < len(scenes) else total
        s["dur"] = s["t1"] - s["t0"]
    return {"scenes": scenes, "lines": lines, "total": total}, voice_clips


# =================================================================== AUDIO: SFX + nhạc
def env(n, a=0.005, r=0.1):
    e = np.ones(n, np.float32)
    na, nr = int(a * SR), int(r * SR)
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def sfx(name):
    rng = np.random.default_rng(abs(hash(name)) % 2**32)
    if name == "whoosh":
        n = int(0.4 * SR)
        noise = rng.standard_normal(n).astype(np.float32)
        out = np.zeros(n, np.float32)
        # bộ lọc thông thấp một cực với tần số cắt quét lên
        y = 0.0
        for i in range(n):
            a = 0.02 + 0.25 * (i / n)
            y += a * (noise[i] - y)
            out[i] = y
        return out * np.sin(np.linspace(0, math.pi, n)) * 1.6
    if name == "pop":
        n = int(0.09 * SR); tt = np.arange(n) / SR
        f = np.linspace(500, 1300, n)
        return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-tt * 40) * 0.6
    if name == "ding":
        n = int(1.0 * SR); tt = np.arange(n) / SR
        s = sum(np.sin(2 * math.pi * f * tt) * a for f, a in ((1568, 1), (2349, 0.5), (3136, 0.3)))
        return s * np.exp(-tt * 5) * 0.35
    if name == "coin":
        n = int(0.5 * SR); tt = np.arange(n) / SR
        s = np.where(tt < 0.07, np.sin(2 * math.pi * 1976 * tt), np.sin(2 * math.pi * 2637 * tt))
        return s * np.exp(-tt * 7) * 0.3
    if name == "squeak":
        n = int(0.16 * SR); tt = np.arange(n) / SR
        f = 2600 + 900 * np.sin(tt * 2 * math.pi * 18)
        return np.sin(2 * math.pi * np.cumsum(f) / SR) * env(n, 0.01, 0.05) * 0.18
    if name == "boom":
        n = int(1.6 * SR); tt = np.arange(n) / SR
        f = 70 * np.exp(-tt * 1.5) + 28
        s = np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.2)
        s += rng.standard_normal(n) * np.exp(-tt * 12) * 0.25
        return s * 0.9
    if name == "snip":
        n = int(0.18 * SR)
        s = np.zeros(n, np.float32)
        for k, off in enumerate((0, int(0.08 * SR))):
            m = int(0.03 * SR)
            s[off:off + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 150) * 0.5
        return s
    if name == "stamp":
        n = int(0.4 * SR); tt = np.arange(n) / SR
        s = np.sin(2 * math.pi * 90 * tt) * np.exp(-tt * 14)
        s += rng.standard_normal(n) * np.exp(-tt * 40) * 0.4
        return s * 0.8
    if name == "buzz":
        n = int(1.0 * SR); tt = np.arange(n) / SR
        f = 210 + 25 * np.sin(2 * math.pi * 7 * tt) + 15 * np.sin(2 * math.pi * 2.3 * tt)
        ph = np.cumsum(f) / SR
        saw = 2 * (ph % 1) - 1
        am = 0.6 + 0.4 * np.sin(2 * math.pi * 13 * tt)
        return saw * am * env(n, 0.08, 0.3) * 0.16
    if name == "tick":
        n = int(0.03 * SR); tt = np.arange(n) / SR
        return np.sin(2 * math.pi * 3200 * tt) * np.exp(-tt * 200) * 0.25
    if name == "riser":
        n = int(1.2 * SR); tt = np.arange(n) / SR
        f = 200 + 900 * (tt / tt[-1]) ** 2
        return np.sin(2 * math.pi * np.cumsum(f) / SR) * (tt / tt[-1]) * 0.12
    raise ValueError(name)


def note_hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def pluck(freq, dur, amp=0.2, bright=6.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = (np.sin(2 * math.pi * freq * tt) + 0.35 * np.sin(4 * math.pi * freq * tt)
         + 0.12 * np.sin(6 * math.pi * freq * tt))
    return (s * np.exp(-tt * bright) * amp).astype(np.float32)


def music(total, timeline):
    """Nhạc nền pizzicato vui nhộn, tự tổng hợp, có đoạn tắt nhạc khi twist."""
    bpm = 116
    beat = 60 / bpm
    out = np.zeros(int((total + 2) * SR), np.float32)
    prog = [(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [57, 60, 65]), (43, [59, 62, 67])]
    melody = [72, 76, 79, 76, 74, 72, 71, 72, 69, 72, 76, 72, 71, 74, 79, 74]
    nbeats = int(total / beat) + 1
    for b in range(nbeats):
        t0 = b * beat
        bar = (b // 4) % 4
        root, chord = prog[bar]
        i0 = int(t0 * SR)

        def add(sig, at):
            j = int(at * SR)
            if j >= len(out):
                return
            seg = sig[:len(out) - j]
            out[j:j + len(seg)] += seg
        if b % 2 == 0:
            add(pluck(note_hz(root - 12), 0.6, 0.32, 5), t0)
        add(pluck(note_hz(chord[b % 3]), 0.3, 0.08, 9), t0 + beat / 2)
        add(pluck(note_hz(chord[(b + 1) % 3]), 0.3, 0.07, 9), t0 + beat / 2 + 0.01)
        if (b // 16) % 2 == 1:
            add(pluck(note_hz(melody[b % 16]), 0.35, 0.09, 7), t0)
        # hi-hat nhẹ
        n = int(0.04 * SR)
        hh = np.random.default_rng(b).standard_normal(n).astype(np.float32) * np.exp(-np.arange(n) / SR * 120) * 0.03
        add(hh, t0 + beat / 2)
        _ = i0
    # tắt nhạc ở đoạn twist + dịch hạch để tạo kịch tính (keyframe gain)
    keys = [(0.0, 1.0)]
    for s in timeline["scenes"]:
        if s["name"] == "punch":
            x0 = s["t0"] + s["marks"][1]
            x1 = s["t0"] + s["marks"][2]
            keys += [(x0 - 0.2, 1.0), (x0 + 0.2, 0.0), (x1 + 1.6, 0.0), (x1 + 1.9, 1.0)]
    keys.append((len(out) / SR, 1.0))
    kt, kv = zip(*keys)
    g = np.interp(np.arange(len(out)) / SR, kt, kv).astype(np.float32)
    return out * g


def build_audio(timeline, voice_clips, sfx_events, path):
    total = timeline["total"]
    n = int((total + 0.5) * SR)
    voice = np.zeros(n, np.float32)
    for t0, a in voice_clips:
        i = int(t0 * SR)
        voice[i:i + len(a)] += a[:n - i]
    voice /= (np.abs(voice).max() + 1e-6)
    voice *= 0.9
    # nén nhẹ hơi đồng đều
    mus = music(total, timeline)[:n]
    # ducking nhạc dưới giọng đọc
    k = int(0.15 * SR)
    envv = np.convolve(np.abs(voice), np.ones(k) / k, mode="same")
    duck = 1 - 0.55 * np.clip(envv * 12, 0, 1)
    mus = mus * duck * 0.55
    fx = np.zeros(n, np.float32)
    for t0, name, vol in sfx_events:
        s = sfx(name).astype(np.float32) * vol
        i = int(t0 * SR)
        if i >= n:
            continue
        fx[i:i + len(s)] += s[:n - i]
    mix = voice + mus + fx * 0.8
    # fade out cuối
    fo = int(1.0 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    pcm = (mix * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())


# =================================================================== CẢNH
def since(t, a, d=0.35):
    return clamp01((t - a) / d)


def lerp(a, b, x):
    return a + (b - a) * x


def torch_prop(t):
    return lambda c, x, y: O.torch(c, x, y - 20, t)


def knife_prop(c, x, y):
    O.knife(c, x, y - 10, -1.2)


def net_prop(c, x, y):
    O.net(c, x, y + 60, 0.9)


def sc_hook(ctx, t, dur, m):
    O.melaleuca_bg(ctx, t)
    O.keo(ctx, 1.0)
    O.comb(ctx, 0.9, 0, t, bees=False)
    O.swarm(ctx, 560, 760, 22, 260, 140, t, 0.2, seed=4)
    D.person(ctx, 210, GROUND, 0.9, "grandpa", t, talk=t < m[1], mood="happy", arm_r=0.5)
    D.label(ctx, "ĐÁM THỢ KỲ CỤC", W / 2, 260, 74, '#3a7d44', scale=back_out(since(t, 0.15, 0.4)))
    if m[1] <= t < m[2]:
        lt = t - m[1]
        kx = lerp(1250, 800, ease_out(clamp01(lt / 1.0)))
        stung = lt > 1.3
        D.person(ctx, kx, GROUND + 20, 0.72, "kid", t, walk=1 if lt < 1.0 else 0, flip=True,
                 mood="shock" if stung else "happy", bump=clamp01((lt - 1.3) / 0.3), arm_r=1.4 if stung else 0.3)
        if lt > 1.0:
            O.swarm(ctx, kx, GROUND - 330, 10, 120, 80, t * 2, 0.3, seed=9, angry=True)
        if stung:
            D.pop_mark(ctx, "ÁI DA!", kx - 40, 980, back_out(since(lt, 1.3, 0.25)), '#ff5a4e', 110, -0.1)
    if t >= m[2]:
        lt = t - m[2]
        for i in range(4):
            O.jar(ctx, 470 + i * 160, GROUND + 60, 0.8 * back_out(since(lt, 0.2 + i * 0.15, 0.3)), 0.85)
        D.pop_mark(ctx, "VÀNG?!", 700, 1000, back_out(since(lt, 0.9, 0.3)), '#ffd23f', 120, 0.08)


def sc_reveal(ctx, t, dur, m):
    D.burst_bg(ctx, t)
    O.bee(ctx, W / 2, 780, 3.4 * back_out(since(t, 0.1, 0.45)), t)
    D.person(ctx, 200, GROUND + 60, 0.75, "kid", t, talk=True, mood="happy", arm_r=2.6)
    D.person(ctx, 880, GROUND + 60, 0.85, "grandpa", t + 1, flip=True, mood="happy", arm_r=2.4)
    D.label(ctx, "ONG MẬT RỪNG TRÀM", W / 2, 300, 72, '#1f1f1f', fg=hexc('#ffd23f'),
            scale=back_out(since(t, 0.9, 0.35)))
    O.swarm(ctx, W / 2, 780, 8, 420, 260, t, 0.3, seed=12)


def sc_gac_keo(ctx, t, dur, m):
    O.melaleuca_bg(ctx, t)
    p = ease_in_out(since(t, 0.4, 1.6))
    O.keo(ctx, p)
    D.person(ctx, 150, GROUND, 0.9, "grandpa", t, arm_l=2.6 if p < 1 else 0.3, arm_r=2.6 if p < 1 else 0.5,
             mood="happy" if p >= 1 else "neutral", talk=False)
    D.label(ctx, "GÁC KÈO", W / 2, 260, 84, '#8a5a36', scale=back_out(since(t, 0.3, 0.35)))
    if t > m[1]:
        D.label(ctx, "CÂY TRÀM THẲNG · GÁC NGHIÊNG", W / 2, 400, 48, '#3a7d44',
                scale=back_out(since(t, m[1] + 0.3, 0.3)))
    if t > m[2]:
        lt = t - m[2]
        # thước đo "vừa tầm đầu"
        ctx.save()
        ctx.set_dash([18, 14]); ctx.set_source_rgba(*hexc('#e63946')); ctx.set_line_width(6)
        ctx.move_to(150, 900); ctx.line_to(900, 900); ctx.stroke()
        ctx.restore()
        D.label(ctx, "VỪA TẦM ĐẦU", 600, 1000, 50, '#e63946', scale=back_out(since(lt, 0.2, 0.3)))
        # đường bay của ong
        for i in range(5):
            ph = (t * 0.35 + i / 5) % 1
            x = lerp(1150, 600, ph)
            y = 560 + math.sin(ph * 6 + i) * 60 + i * 20
            O.bee(ctx, x, y, 0.3, t + i, flip=True)


def sc_tu_toi(ctx, t, dur, m):
    O.melaleuca_bg(ctx, t)
    O.keo(ctx, 1.0)
    if t < m[1]:
        D.person(ctx, 820, GROUND, 0.75, "kid", t, walk=1, flip=True, arm_r=1.2, prop=net_prop, mood="happy")
        D.person(ctx, 200, GROUND, 0.9, "grandpa", t, talk=True, mood="neutral", arm_r=1.6)
        O.x_mark(ctx, 780, 820, back_out(since(t, m[0] + 1.6, 0.25)))
    else:
        lt = t - m[1]
        g = 0.35 * ease_out(clamp01(lt / (dur - m[1])))
        O.comb(ctx, max(0.02, g), 0, t)
        # đàn ong kéo tới
        for i in range(18):
            ph = clamp01(lt * 0.7 - i * 0.04)
            x = lerp(1200 + (i % 5) * 60, 560 + math.sin(i) * 120, ease_in_out(ph))
            y = lerp(300 + (i % 7) * 60, 820 + math.cos(i) * 60, ease_in_out(ph))
            O.bee(ctx, x + math.sin(t * 4 + i) * 10, y, 0.28, t + i, flip=True)
        D.person(ctx, 160, GROUND, 0.85, "grandpa", t, mood="happy", arm_r=0.4)
        if t > m[2]:
            D.label(ctx, "BÔNG TRÀM NỞ TRẮNG RỪNG", W / 2, 260, 56, '#3a7d44',
                    scale=back_out(since(t, m[2] + 0.2, 0.3)))


def sc_lon_to(ctx, t, dur, m):
    O.melaleuca_bg(ctx, t)
    O.keo(ctx, 1.0)
    q = ease_in_out(clamp01(t / max(1.0, dur - 0.6)))
    O.comb(ctx, 0.35 + 0.65 * q, 0, t)
    day = 1 + int(19 * q)
    O.calendar(ctx, 840, 330, back_out(since(t, 0.1, 0.3)), day)
    D.person(ctx, 150, GROUND, 0.85, "grandpa", t, mood="happy" if q > 0.9 else "neutral")


def sc_an_ong(ctx, t, dur, m):
    O.melaleuca_bg(ctx, t)
    O.keo(ctx, 1.0)
    cut = ease_in_out(since(t, m[1] + 0.6, 1.4)) if t > m[1] else 0.0
    O.comb(ctx, 1.0, cut, t, bees=t < m[0] + 0.8)
    smoke_amt = clamp01((t - m[0] - 0.6) / 0.8) * (1 - 0.6 * clamp01((t - m[2]) / 1.0))
    if t < m[1]:
        D.person(ctx, 200, GROUND, 0.9, "grandpa", t, arm_r=1.9, prop=torch_prop(t), mood="neutral")
    else:
        D.person(ctx, 200, GROUND, 0.9, "grandpa", t, arm_r=2.2 + 0.25 * math.sin(t * 8) * (cut < 1),
                 prop=knife_prop, mood="happy")
    O.smoke(ctx, 330, 900, t, smoke_amt)
    # ong dạt qua một bên
    O.swarm(ctx, 930, 400, 16, 140, 120, t, 0.25, seed=21)
    D.label(ctx, "ĂN ONG", W / 2, 230, 84, '#c0392b', scale=back_out(since(t, m[0] + 0.1, 0.3)))
    if t > m[1]:
        D.label(ctx, "CẮT NGỌN (MẬT)", 300, 420, 46, '#d98c0f', scale=back_out(since(t, m[1] + 0.4, 0.3)), rot=-0.05)
        D.label(ctx, "CHỪA Ổ (ONG CON)", 760, 1060, 46, '#7a5236', scale=back_out(since(t, m[1] + 1.6, 0.3)), rot=0.04)
    if t > m[2]:
        D.label(ctx, "1 KÈO · ĂN NHIỀU LẦN", W / 2, 340, 58, '#3a7d44', scale=back_out(since(t, m[2] + 0.2, 0.3)))


def sc_tien(ctx, t, dur, m):
    D.burst_bg(ctx, t, '#ffe08a', '#ffd25e')
    for i in range(5):
        O.jar(ctx, 160 + i * 190, 1150, 0.95 * back_out(since(t, 0.2 + i * 0.18, 0.3)), 0.9)
    D.sign(ctx, W / 2, 420, ["MẤY TRĂM NGÀN", "/ 1 LÍT"], scale=back_out(since(t, m[0] + 1.8, 0.35)),
           rot=-0.04, size=84)
    for k in range(5):
        cp = since(t, 2.2 + k * 0.4, 0.8)
        if 0 < cp < 1:
            D.coin(ctx, lerp(200, 900, cp), 760 - math.sin(cp * math.pi) * 240, 0.8, t)


def sc_kho(ctx, t, dur, m):
    O.melaleuca_bg(ctx, t, dusk=0.5)
    stung = t > m[1] + 2.4
    D.person(ctx, 540, GROUND, 0.85, "kid", t, sweat=True, mood="shock" if stung else "neutral",
             bump=1.6 * clamp01((t - m[1] - 2.4) / 0.4), arm_r=1.3 if stung else 0.3)
    D.label(ctx, "ĐÂU CÓ SƯỚNG", W / 2, 260, 80, '#1f1f1f', fg=hexc('#ffd23f'), scale=back_out(since(t, 0.2, 0.35)))
    if t > m[1]:
        O.fire_icon(ctx, 220, 620, back_out(since(t, m[1] + 0.2, 0.3)), t)
        if since(t, m[1] + 0.2, 0.3) > 0.5:
            D.text(ctx, "CHÁY RỪNG", 220, 740, 44, (1, 1, 1, 1), D.INK + (1,), 10)
        O.rain_cloud(ctx, 860, 560, back_out(since(t, m[1] + 1.2, 0.3)), t)
        if since(t, m[1] + 1.2, 0.3) > 0.5:
            D.text(ctx, "ONG BỎ ĐI", 860, 740, 44, (1, 1, 1, 1), D.INK + (1,), 10)
    if stung:
        O.swarm(ctx, 540, GROUND - 360, 9, 140, 90, t * 2, 0.3, seed=5, angry=True)
        D.pop_mark(ctx, "SƯNG!", 760, 900, back_out(since(t, m[1] + 2.5, 0.25)), '#ff5a4e', 100, 0.1)


def sc_khong_bo(ctx, t, dur, m):
    D.burst_bg(ctx, t, '#bfe8c9', '#a8ddb6')
    O.jar(ctx, 200, 700, back_out(since(t, 0.2, 0.3)), 0.9)
    D.text(ctx, "MẬT", 200, 760, 52, (1, 1, 1, 1), D.INK + (1,), 12)
    O.wax_block(ctx, 540, 660, 1.1 * back_out(since(t, 1.3, 0.3)))
    if t > 1.3:
        D.text(ctx, "SÁP", 540, 760, 52, (1, 1, 1, 1), D.INK + (1,), 12)
    O.plate(ctx, 860, 640, back_out(since(t, 2.6, 0.3)), t)
    if t > 2.6:
        D.text(ctx, "NHỘNG RANG", 860, 760, 46, (1, 1, 1, 1), D.INK + (1,), 12)
    D.person(ctx, 540, GROUND + 40, 0.9, "grandma", t, talk=t > 2.6 and t < m[1], mood="happy",
             arm_r=1.5 + 0.3 * math.sin(t * 7), arm_l=0.4)
    if t > m[1]:
        D.label(ctx, "KHÔNG BỎ THỨ GÌ!", W / 2, 300, 72, '#c0392b', scale=back_out(since(t, m[1], 0.3)), rot=-0.04)


def sc_loi_ong(ctx, t, dur, m):
    O.melaleuca_bg(ctx, t, dusk=0.85)
    O.keo(ctx, 1.0)
    O.comb(ctx, 0.7, 0, t)
    D.person(ctx, 300, GROUND, 0.95, "grandpa", t, talk=True, mood="happy", arm_r=1.2 + 0.2 * math.sin(t * 3))
    D.person(ctx, 820, GROUND + 30, 0.7, "kid", t + 2, flip=True, mood="happy")
    if t < m[1]:
        D.sign(ctx, W / 2, 330, ["MÌNH KHÔNG BẮT NÓ,", "MÌNH CHỈ MỜI NÓ"], scale=back_out(since(t, m[0] + 0.6, 0.35)),
               size=64, rot=-0.02)
    else:
        D.sign(ctx, W / 2, 330, ["LẤY VỪA ĐỦ,", "NĂM SAU NÓ CÒN VỀ"], scale=back_out(since(t, m[1] + 0.1, 0.35)),
               size=64, rot=0.02)


def sc_punch(ctx, t, dur, m):
    O.room_night(ctx, t)
    p = ease_in_out(since(t, m[0] + 1.0, 1.0))
    O.keo(ctx, p, a=(420, 1000), b=(720, 960))
    O.study_desk(ctx, 540, GROUND)
    kid_mood = "happy" if t > m[2] else "neutral"
    D.person(ctx, 240, GROUND + 40, 0.8, "kid", t, talk=t > m[2], mood=kid_mood, arm_r=2.0 if p < 1 else 0.4)
    if t > m[1]:
        gx = lerp(1250, 880, ease_out(since(t, m[1], 0.8)))
        D.person(ctx, gx, GROUND + 20, 0.9, "grandpa", t, flip=True, walk=1 if gx > 881 else 0,
                 talk=m[1] + 0.8 < t < m[2], mood="shock" if t > m[2] + 2.2 else "neutral")
        if t < m[2]:
            D.pop_mark(ctx, "?", gx - 20, 760, back_out(since(t, m[1] + 0.8, 0.3)), '#ffd23f', 160)
    if t > m[2] + 1.8:
        # một con ong tới thiệt!
        bt = since(t, m[2] + 1.8, 1.2)
        O.bee(ctx, lerp(1150, 600, ease_out(bt)), lerp(420, 960, ease_out(bt)), 0.6, t, flip=True)
        if bt >= 1:
            D.pop_mark(ctx, "!", 600, 840, back_out(since(t, m[2] + 3.0, 0.25)), '#ff5a4e', 150)


SCENE_FUNCS = {
    "hook": sc_hook, "reveal": sc_reveal, "gac_keo": sc_gac_keo, "tu_toi": sc_tu_toi,
    "lon_to": sc_lon_to, "an_ong": sc_an_ong, "tien": sc_tien, "kho": sc_kho,
    "khong_bo": sc_khong_bo, "loi_ong": sc_loi_ong, "punch": sc_punch,
}


def scene_sfx(timeline):
    ev = []
    for s in timeline["scenes"]:
        a, m, name = s["t0"], s["marks"], s["name"]
        if a > 0:
            ev.append((a, "whoosh", 0.5))
        if name == "hook":
            ev += [(0.15, "pop", 1), (0.3, "buzz", 0.5)]
            ev += [(m[1] + 1.0, "buzz", 1.0), (m[1] + 1.3, "stamp", 1.0), (m[1] + 1.35, "pop", 1)]
            ev += [(m[2] + 0.2 + i * 0.15, "pop", 0.6) for i in range(4)] + [(m[2] + 0.9, "ding", 0.8)]
        elif name == "reveal":
            ev += [(a + 0.1, "buzz", 1.0), (a + 0.9, "pop", 1)]
        elif name == "gac_keo":
            ev += [(a + 0.3, "pop", 1), (a + 1.9, "stamp", 0.8)]
            ev += [(a + m[1] + 0.3, "pop", 0.8), (a + m[2] + 0.2, "pop", 0.8), (a + m[2], "buzz", 0.5)]
        elif name == "tu_toi":
            ev += [(a + m[0] + 1.6, "stamp", 1.2), (a + m[1], "buzz", 0.9), (a + m[1] + 1.2, "buzz", 0.7)]
            ev.append((a + m[2] + 0.2, "pop", 0.8))
        elif name == "lon_to":
            ev += [(a + 0.1, "pop", 1)] + [(a + 0.3 + k * 0.12, "tick", 1) for k in range(int((s["dur"] - 1) / 0.12))]
            ev.append((a + s["dur"] - 0.6, "ding", 0.9))
        elif name == "an_ong":
            ev += [(a + m[0] + 0.1, "pop", 1), (a + m[0] + 0.6, "whoosh", 0.8), (a + m[0] + 0.8, "buzz", 0.8)]
            ev += [(a + m[1] + 0.6, "snip", 1.2), (a + m[1] + 1.4, "snip", 1.0), (a + m[1] + 1.6, "pop", 0.8)]
            ev.append((a + m[2] + 0.2, "ding", 0.7))
        elif name == "tien":
            ev += [(a + 0.2 + i * 0.18, "pop", 0.6) for i in range(5)] + [(a + m[0] + 1.8, "stamp", 0.8)]
            ev += [(a + 2.2 + k * 0.4 + 0.75, "coin", 0.7) for k in range(5)]
        elif name == "kho":
            ev += [(a + 0.2, "pop", 1), (a + m[1] + 0.2, "pop", 0.8), (a + m[1] + 1.2, "pop", 0.8)]
            ev += [(a + m[1] + 2.0, "buzz", 1.0), (a + m[1] + 2.4, "stamp", 1.0), (a + m[1] + 2.5, "pop", 1)]
        elif name == "khong_bo":
            ev += [(a + 0.2, "pop", 0.8), (a + 1.3, "pop", 0.8), (a + 2.6, "pop", 0.8), (a + m[1], "stamp", 1)]
        elif name == "loi_ong":
            ev += [(a + m[0] + 0.6, "pop", 0.8), (a + m[1] + 0.1, "pop", 0.8)]
        elif name == "punch":
            ev += [(a + m[0] + 1.0, "whoosh", 0.6), (a + m[0] + 2.0, "stamp", 0.7), (a + m[1] + 0.8, "pop", 0.8)]
            ev += [(a + m[2] + 1.8, "buzz", 1.0), (a + m[2] + 3.0, "pop", 1), (a + m[2] + 3.1, "ding", 0.9)]
    return ev


# =================================================================== PHỤ ĐỀ
def caption_chunks(timeline):
    chunks = []
    for ln in timeline["lines"]:
        cur = []
        for w in ln["words"]:
            cur.append(w)
            if len(cur) >= 3 or w["w"][-1] in ",.:!?…":
                chunks.append(cur); cur = []
        if cur:
            chunks.append(cur)
    # mỗi cụm hiển thị đến khi cụm sau bắt đầu (tối đa +0.4s)
    out = []
    for i, c in enumerate(chunks):
        end = c[-1]["t1"] + 0.35
        if i + 1 < len(chunks):
            end = min(end, chunks[i + 1][0]["t0"])
        out.append({"words": c, "t0": c[0]["t0"], "t1": end})
    return out


def draw_caption(ctx, chunks, T):
    for c in chunks:
        if c["t0"] <= T < c["t1"]:
            break
    else:
        return
    words = [w["w"].upper() for w in c["words"]]
    size = 96
    gap = 40
    widths = [D.text_width(ctx, w, size, "Inter", cairo.FONT_WEIGHT_BOLD) for w in words]
    total = sum(widths) + gap * (len(words) - 1)
    if total > 980:
        size *= 980 / total
        widths = [w * 980 / total for w in widths]
        gap *= 980 / total
        total = 980
    y = 1550
    appear = back_out(clamp01((T - c["t0"]) / 0.12))
    x = W / 2 - total / 2
    for w, ww, wd in zip(words, widths, c["words"]):
        active = wd["t0"] <= T < wd["t1"]
        done = T >= wd["t1"]
        pop = 1.0
        if active:
            pop = 1 + 0.08 * (1 - clamp01((T - wd["t0"]) / 0.12))
        color = hexc('#ffd23f') if active else (1, 1, 1, 1) if done or not active else (1, 1, 1, 1)
        ctx.save()
        ctx.translate(x + ww / 2, y)
        ctx.scale(pop * appear, pop * appear)
        D.text(ctx, w, 0, 0, size, color, D.INK + (1,), size * 0.2, "Inter", cairo.FONT_WEIGHT_BOLD)
        ctx.restore()
        x += ww + gap


# =================================================================== RENDER
def scene_at(timeline, T):
    for s in timeline["scenes"]:
        if s["t0"] <= T < s["t1"]:
            return s
    return timeline["scenes"][-1]


def shake_amount(timeline, T):
    amt = 0.0
    hits = {"hook": [(1, 1.3)], "tu_toi": [(0, 1.6)], "kho": [(1, 2.4)], "khong_bo": [(1, 0.0)]}
    for s in timeline["scenes"]:
        for li, off in hits.get(s["name"], []):
            tt = T - (s["t0"] + s["marks"][li] + off)
            amt += 14 * max(0, 1 - tt / 0.4) * (tt >= 0)
    return amt


def render_frame(timeline, chunks, T):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    s = scene_at(timeline, T)
    t = T - s["t0"]
    ctx.save()
    # camera: punch-in đầu cảnh + zoom chậm + rung
    z = 1.0 + 0.05 * (t / s["dur"]) + 0.14 * (1 - ease_out(clamp01(t / 0.35)))
    amt = shake_amount(timeline, T)
    sx = math.sin(T * 91) * amt
    sy = math.cos(T * 73) * amt
    ctx.translate(W / 2 + sx, H * 0.45 + sy)
    ctx.scale(z, z)
    ctx.translate(-W / 2, -H * 0.45)
    SCENE_FUNCS[s["name"]](ctx, t, s["dur"], s["marks"])
    ctx.restore()
    # nền mờ cho phụ đề
    g = cairo.LinearGradient(0, 1420, 0, 1760)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(0.5, 0, 0, 0, 0.28)
    g.add_color_stop_rgba(1, 0, 0, 0, 0)
    ctx.set_source(g); ctx.rectangle(0, 1420, W, 340); ctx.fill()
    draw_caption(ctx, chunks, T)
    # flash trắng nhẹ lúc chuyển cảnh
    if 0 < s["t0"] and t < 0.12:
        ctx.rectangle(0, 0, W, H)
        ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - t / 0.12)); ctx.fill()
    return surf


def render_segment(args):
    idx, f0, f1, timeline, chunks = args
    path = os.path.join(TMP, f"seg_{idx:02d}.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", path],
                         stdin=subprocess.PIPE)
    for f in range(f0, f1):
        surf = render_frame(timeline, chunks, f / FPS)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    p.wait()
    return path


def main():
    os.makedirs(OUT, exist_ok=True)
    timeline, voice_clips = build_timeline()
    chunks = caption_chunks(timeline)
    with open(os.path.join(OUT, "timeline.json"), "w", encoding="utf-8") as f:
        json.dump(timeline, f, ensure_ascii=False, indent=1)
    total = timeline["total"]
    print(f"Tổng thời lượng: {total:.1f}s, {len(timeline['scenes'])} cảnh")

    if "--preview" in sys.argv:
        pdir = os.path.join(OUT, "preview")
        os.makedirs(pdir, exist_ok=True)
        for s in timeline["scenes"]:
            for k, mk in enumerate(s["marks"]):
                T = s["t0"] + mk + 1.6
                render_frame(timeline, chunks, T).write_to_png(os.path.join(pdir, f"{s['name']}_{k}.png"))
        print("preview ->", pdir)
        return

    audio = os.path.join(TMP, "audio.wav")
    build_audio(timeline, voice_clips, scene_sfx(timeline), audio)
    nframes = int(total * FPS)
    nproc = os.cpu_count() or 2
    step = math.ceil(nframes / nproc)
    jobs = [(i, i * step, min(nframes, (i + 1) * step), timeline, chunks) for i in range(nproc)]
    with Pool(nproc) as pool:
        segs = pool.map(render_segment, jobs)
    lst = os.path.join(TMP, "segs.txt")
    with open(lst, "w") as f:
        for s in segs:
            f.write(f"file '{s}'\n")
    final = os.path.join(OUT, "ong_ngoai_gac_keo.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", audio, "-c:v", "copy",
                    "-af", "highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest",
                    "-metadata", f"title={TITLE}", "-movflags", "+faststart", final], check=True)
    print("XONG ->", final)


if __name__ == "__main__":
    main()

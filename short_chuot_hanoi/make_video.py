# -*- coding: utf-8 -*-
"""Dựng video Short dọc 1080x1920 kiểu "true-story cartoon short".

    python3 make_video.py            # dựng toàn bộ -> out/chuot_hanoi_1902.mp4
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
from draw import W, H, GROUND, hexc, ease_out, back_out, clamp01, ease_in_out  # noqa: E402
from script import SCENES, TITLE  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
TMP = os.path.join(OUT, "tmp")
FPS = 30
SR = 44100
VOICE = dict(voice="vi", speed=160, pitch=42)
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
        if s["name"] == "twist":
            keys += [(s["t0"] - 0.1, 1.0), (s["t0"] + 0.15, 0.0), (s["t1"] - 0.2, 0.0), (s["t1"] + 0.2, 1.0)]
        if s["name"] == "plague":
            a = s["t0"] + s["marks"][1]
            keys += [(a - 0.3, 1.0), (a, 0.0), (s["t1"] - 0.2, 0.0), (s["t1"] + 0.3, 1.0)]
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


def sc_hook(ctx, t, dur, m):
    D.street_bg(ctx, t, pan=t * 18)
    shock = t > m[1] + 0.4
    give = since(t, m[0] + 2.2, 0.8)
    D.person(ctx, 300, GROUND, 0.95, "official", t, talk=(t < m[1] and not shock),
             arm_r=1.2 if give < 1 and t > m[0] + 1.8 else 0.25, arm_l=0.2,
             mood="shock" if shock else "happy", sweat=shock)
    D.person(ctx, 790, GROUND, 0.9, "worker", t + 1, flip=True,
             arm_r=1.3 if give > 0 else 0.3, mood="happy" if give >= 1 and not shock else ("shock" if shock else "neutral"))
    if 0 < give < 1:
        x = 400 + 300 * give
        y = 1000 - math.sin(give * math.pi) * 260
        D.coin(ctx, x, y, 0.9, t)
    if t > m[1]:
        rng = random.Random(7)
        n = int(min(36, (t - m[1]) * 16))
        for i in range(n):
            lane = i % 5
            speed = rng.uniform(420, 620)
            start = m[1] + i * 0.06
            x = -150 + (t - start) * speed if lane % 2 == 0 else W + 150 - (t - start) * speed
            x = (x + 200) % (W + 400) - 200 if t - start > 3 else x
            D.rat(ctx, x, GROUND + 40 + lane * 34, 0.55 + 0.06 * lane, t + i, flip=lane % 2 == 1, walk=1)
        if shock:
            D.pop_mark(ctx, "?!", 300, 700, back_out(since(t, m[1] + 0.4, 0.3)), '#ff5a4e', 170)
    p = back_out(since(t, 0.1, 0.45))
    D.label(ctx, "HÀ NỘI · 1902", W / 2, 230, 78, '#c0392b', scale=p)


def sc_sewer_build(ctx, t, dur, m):
    ctx.save()
    ctx.rectangle(0, 0, W, 760); ctx.clip()
    ctx.translate(0, -640)
    D.street_bg(ctx, t)
    ctx.restore()
    # đất
    ctx.rectangle(0, 740, W, H)
    D.fs(ctx, hexc('#7b5a3e'), 6)
    rng = random.Random(3)
    for _ in range(60):
        ctx.arc(rng.uniform(0, W), rng.uniform(800, H), rng.uniform(5, 14), 0, 2 * math.pi)
        ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    p = ease_in_out(clamp01(t / max(0.5, m[1] - 0.3)))
    # ống cống chính
    x1 = -40 + (W + 80) * p
    if p > 0:
        D.rr(ctx, -40, 1040, x1 + 40, 230, 110)
        D.fs(ctx, hexc('#b9b3a6'), 9)
        D.rr(ctx, -40, 1070, x1 + 10, 170, 85)
        ctx.set_source_rgba(*hexc('#3a3330')); ctx.fill()
    # ống đứng
    pv = ease_out(since(t, 0.2, 1.0))
    for vx in (260, 800):
        h = 330 * pv
        ctx.rectangle(vx - 45, 745, 90, h)
        D.fs(ctx, hexc('#b9b3a6'), 8)
        ctx.rectangle(vx - 25, 748, 50, h - 6)
        ctx.set_source_rgba(*hexc('#3a3330')); ctx.fill()
    D.label(ctx, "CỐNG NGẦM HIỆN ĐẠI", W / 2, 900, 62, '#2d6a8f', scale=back_out(since(t, 0.6, 0.4)))
    if t > m[1]:
        q = since(t, m[1], 1.6)
        x = 1180 - 600 * ease_out(q)
        D.rat(ctx, x, 1245, 0.6, t, walk=1 if q < 1 else 0, flip=True)
        # vali nhỏ
        ctx.save(); ctx.translate(x - 60, 1210)
        D.rr(ctx, -30, -30, 60, 44, 8); D.fs(ctx, hexc('#c0392b'), 5)
        ctx.restore()
        if q >= 1:
            for k in range(3):
                hp = since(t, m[1] + 1.6 + k * 0.25, 0.8)
                if hp > 0:
                    D.heart(ctx, x + 40 + k * 50 - 50, 1110 - hp * 120, 0.6 * (1 - 0.4 * hp))


def sc_rats_multiply(ctx, t, dur, m):
    D.sewer_bg(ctx, t)
    rng = random.Random(11)
    n = int(min(70, 2 ** (t * 3.2)))
    pts = []
    for i in range(70):
        pts.append((rng.uniform(80, W - 80), rng.uniform(700, GROUND + 380), rng.uniform(0.35, 0.75), rng.random() < 0.5))
    pts.sort(key=lambda p: p[1])
    order = sorted(range(70), key=lambda i: rng.random())[:n]
    shown = set(order)
    for i, (x, y, s, fl) in enumerate(pts):
        if i in shown:
            k = order.index(i)
            a = back_out(since(t, k * 0.02 + math.log2(k + 1) / 3.2, 0.25))
            D.rat(ctx, x, y, s * a, t + i, flip=fl, eye_glow=y < 1000)
    D.label(ctx, "HÀNG VẠN CON", W / 2, 300, 80, '#1f1f1f', fg=hexc('#ffd23f'),
            scale=back_out(since(t, m[0] + 0.9, 0.35)))


def sc_catchers(ctx, t, dur, m):
    D.sewer_bg(ctx, t, glow=1)
    walk_in = ease_out(since(t, 0, 1.4))
    for i, bx in enumerate((-260, -40)):
        x = bx + 520 * walk_in
        D.lantern(ctx, x + 150, 980, 1.0, t)
        D.person(ctx, x, GROUND, 0.85, "worker", t + i, walk=1 if walk_in < 1 else 0,
                 arm_r=1.4, arm_l=0.5, mood="neutral")
        D.basket(ctx, x - 40, GROUND, 0.9)
    rng = random.Random(5)
    for i in range(9):
        sp = rng.uniform(350, 550)
        x = 700 + (t * sp + i * 160) % 700
        D.rat(ctx, x, GROUND + 50 + (i % 3) * 40, 0.5, t + i, walk=1)
    if t > m[1]:
        q = clamp01((t - m[1] - 0.4) / 1.6)
        val = int(20000 * ease_out(q))
        s = f"{val:,}".replace(",", ".")
        sc = back_out(since(t, m[1], 0.3))
        ctx.save(); ctx.translate(W / 2, 360); ctx.scale(sc, sc)
        D.text(ctx, "MỖI NGÀY", 0, -110, 56, hexc('#ffffff'), D.INK + (1,), 12)
        D.text(ctx, s + "+", 0, 30, 170, hexc('#ffd23f'), D.INK + (1,), 22)
        D.text(ctx, "CON CHUỘT", 0, 170, 60, hexc('#ffffff'), D.INK + (1,), 12)
        ctx.restore()


def sc_idea(ctx, t, dur, m):
    D.office_bg(ctx, t)
    idea = t > m[1] + 0.9
    D.person(ctx, 540, GROUND - 40, 1.05, "official", t, talk=(m[1] < t < m[2] or t > m[2]),
             mood="happy" if idea else "neutral", sweat=t < m[1],
             arm_r=2.6 if idea else 0.4, arm_l=0.3)
    D.desk(ctx, 540, GROUND + 60, 640)
    # chồng giấy
    for k in range(5):
        D.rr(ctx, 300 + k * 3, GROUND - 230 - k * 18, 150, 22, 4)
        D.fs(ctx, (1, 1, 1, 1), 4)
    if idea:
        b = back_out(since(t, m[1] + 0.9, 0.3))
        D.bulb(ctx, 540, 610, 0.9 * b, 1.0, t)
    if t > m[2]:
        sp = since(t, m[2] + 0.2, 0.25)
        sc = 2.2 - 1.2 * ease_out(sp)
        if sp > 0:
            D.sign(ctx, W / 2, 470, ["1 ĐUÔI CHUỘT", "= 1 XU"], scale=sc, rot=-0.04, size=96)
            D.coin(ctx, 860, 640, 1.1 * back_out(since(t, m[2] + 0.6, 0.3)), t)
            D.tail_piece(ctx, 215, 640, 1.2 * back_out(since(t, m[2] + 0.6, 0.3)), 0.3)


def tail_prop(ctx, x, y):
    D.tail_piece(ctx, x, y, 0.9, 1.2)


def sc_bounty(ctx, t, dur, m):
    D.street_bg(ctx, t)
    D.person(ctx, 210, GROUND - 40, 0.85, "official", t, talk=False, mood="happy", arm_r=0.9 + 0.4 * math.sin(t * 6))
    D.desk(ctx, 210, GROUND + 40, 380)
    D.sign(ctx, 210, 560, ["1 ĐUÔI = 1 XU"], scale=0.6, size=80)
    for i, bx in enumerate((520, 740, 960, 1180)):
        x = bx - min(t * 40, 60)
        D.person(ctx, x, GROUND + 10 + i * 6, 0.72, "citizen" if i % 2 else "worker", t + i * 0.7,
                 flip=True, walk=1, arm_r=1.5, prop=tail_prop, mood="happy")
    # đống đuôi chuột
    n = int(min(90, t * 22))
    rng = random.Random(2)
    for i in range(n):
        h = 40 + i * 2.6
        x = 410 + rng.uniform(-1, 1) * (140 - i * 0.6)
        y = GROUND + 120 - rng.uniform(0, h * 0.8) * (1 - abs(x - 410) / 300)
        D.tail_piece(ctx, x, y, 0.8, rng.uniform(-1, 1))
    for k in range(6):
        cp = since(t, 0.4 + k * 0.55, 0.6)
        if 0 < cp < 1:
            D.coin(ctx, 300 + 260 * cp, 880 - math.sin(cp * math.pi) * 220, 0.6, t)
    if t > m[1]:
        D.label(ctx, "+1 XU  +1 XU  +1 XU", W / 2, 300, 58, '#2e8b57', scale=back_out(since(t, m[1], 0.3)))


def sc_twist(ctx, t, dur, m):
    D.street_bg(ctx, t, pan=40)
    ctx.rectangle(0, 0, W, H)
    ctx.set_source_rgba(0.05, 0.05, 0.15, 0.25 * clamp01(t / 0.6)); ctx.fill()
    D.person(ctx, 930, GROUND, 0.85, "official", t, flip=True, mood="shock" if t > m[1] else "neutral",
             sweat=t > m[1], arm_r=0.6, arm_l=0.6)
    if t > m[0] + 0.6:
        for i in range(5):
            st = m[0] + 0.6 + i * 0.45
            x = -200 + (t - st) * 330
            if x > -200:
                D.rat(ctx, x, GROUND + 40 + (i % 3) * 50, 0.75, t + i, tail=False, walk=1)
                if t > m[1]:
                    D.pop_mark(ctx, "?", x - 40, GROUND - 140, back_out(since(t, m[1] + i * 0.1, 0.3)), '#ffd23f', 110)
    if t > m[1]:
        D.label(ctx, "KHÔNG CÓ ĐUÔI?!", W / 2, 320, 78, '#c0392b', scale=back_out(since(t, m[1] + 0.2, 0.3)), rot=-0.05)


def sc_snip(ctx, t, dur, m):
    D.burst_bg(ctx, t, '#9ad0ec', '#84c3e3')
    ctx.rectangle(-200, GROUND - 10, W + 400, H)
    ctx.set_source_rgba(*hexc('#6d8fa3')); ctx.fill()
    if t < m[1]:
        D.person(ctx, 230, GROUND, 0.95, "worker", t, mood="happy", arm_r=1.6)
        snip_t = m[0] + 1.0
        rx = 640 if t < snip_t + 0.5 else 640 + (t - snip_t - 0.5) * 900
        D.rat(ctx, rx, GROUND, 1.4, t, tail=t < snip_t, walk=1 if t > snip_t + 0.5 else 0,
              squash=0.08 * math.sin(t * 20) if snip_t < t < snip_t + 0.5 else 0)
        op = 0.45 if t < snip_t else 0.02
        sx = 220 + 180 * ease_out(since(t, m[0], 0.7))
        D.scissors(ctx, sx + 120, GROUND - 120, 1.2, op)
        if t > snip_t:
            f = t - snip_t
            D.tail_piece(ctx, 430, GROUND - 100 + min(f, 0.5) * 2 * 110, 1.3, 0.4 + f * 3)
            D.pop_mark(ctx, "XOẸT!", 560, 640, back_out(since(t, snip_t, 0.2)) * (1 if f < 1.2 else 0), '#ffffff', 120, -0.1)
    else:
        lt = t - m[1]
        D.rat(ctx, W / 2, GROUND - 40, 1.1, t, tail=False, holding_coin=False)
        rng = random.Random(9)
        n = int(min(14, 2 ** (lt * 2.0)))
        for i in range(n):
            ang = i * 2.4
            r = 260 + (i % 3) * 70
            x = W / 2 + math.cos(ang) * r
            y = GROUND - 40 - abs(math.sin(ang)) * r * 0.9 + 120
            a = back_out(since(lt, math.log2(i + 1) / 2.0, 0.3))
            D.rat(ctx, x, y, 0.45 * a, t + i, flip=math.cos(ang) < 0)
            fly = since(lt, math.log2(i + 1) / 2.0, 1.0)
            if 0 < fly < 1:
                ctx.save()
                D.text(ctx, "+1 đuôi", x, y - 130 - fly * 80, 42, hexc('#ffd23f', 1 - fly), D.INK + (1 - fly,), 9)
                ctx.restore()
        _ = rng


def sc_farm(ctx, t, dur, m):
    D.night_bg(ctx, t)
    rng = random.Random(21)
    for p, (px, pw) in enumerate(((60, 440), (560, 460))):
        py = GROUND - 30
        for _ in range(12):
            x = px + rng.uniform(40, pw - 40)
            y = py + rng.uniform(-30, 110)
            D.rat(ctx, x, y, 0.42, t + rng.random() * 9, flip=rng.random() < 0.5)
        # hàng rào gỗ
        for k in range(0, int(pw) + 1, 55):
            D.rr(ctx, px + k - 10, py - 140, 22, 290, 6)
            D.fs(ctx, hexc('#8a6240'), 5)
        for yy in (py - 90, py + 30):
            D.rr(ctx, px - 20, yy, pw + 40, 24, 8)
            D.fs(ctx, hexc('#a3774f'), 5)
    D.person(ctx, 900, GROUND + 230, 0.75, "worker", t, mood="happy", arm_r=1.3,
             prop=lambda c, x, y: D.lantern(c, x, y, 0.6, t))
    D.sign(ctx, W / 2, 520, ["TRẠI NUÔI CHUỘT"], scale=back_out(since(t, 0.3, 0.35)), rot=0.04,
           bg='#c99a62', size=76)


def sc_plague(ctx, t, dur, m):
    if t < m[1]:
        D.office_bg(ctx, t)
        D.person(ctx, 540, GROUND - 40, 1.05, "official", t, mood="shock", sweat=True, arm_l=0.4, arm_r=0.4)
        D.desk(ctx, 540, GROUND + 60, 640)
        D.sign(ctx, W / 2, 470, ["1 ĐUÔI CHUỘT", "= 1 XU"], scale=1.0, rot=-0.04, size=96)
        sp = since(t, m[0] + 0.5, 0.18)
        if sp > 0:
            sc = 2.5 - 1.5 * ease_out(sp)
            ctx.save(); ctx.translate(W / 2, 480); ctx.rotate(-0.25); ctx.scale(sc, sc)
            D.rr(ctx, -260, -85, 520, 170, 20)
            ctx.set_source_rgba(*hexc('#d62828', 0.9)); ctx.set_line_width(16); ctx.stroke()
            D.text(ctx, "HỦY BỎ", 0, 0, 120, hexc('#d62828', 0.92), None)
            ctx.restore()
    else:
        lt = t - m[1]
        D.street_bg(ctx, t, dusk=clamp01(lt / 1.0))
        for i in range(4):
            D.rat(ctx, 160 + i * 260, GROUND + 60 + (i % 2) * 50, 0.6, t + i, tail=i % 2 == 0, eye_glow=True)
        s = back_out(since(lt, 0.5, 0.35))
        D.skull_sign(ctx, W / 2, 660, 1.0 * s, t)
        D.label(ctx, "DỊCH HẠCH · 1903", W / 2, 990, 74, '#1f1f1f', fg=hexc('#ffd23f'),
                scale=back_out(since(lt, 0.9, 0.3)))


def sc_moral(ctx, t, dur, m):
    D.burst_bg(ctx, t)
    D.label(ctx, "BÀI HỌC", W / 2, 260, 84, '#1f1f1f', fg=hexc('#ffd23f'), scale=back_out(since(t, 0.1, 0.35)))
    if t > m[1]:
        rng = random.Random(13)
        for i in range(int(min(60, (t - m[1]) * 30))):
            x = rng.uniform(40, W - 40)
            st = m[1] + i * 0.033
            y = -60 + (t - st) * rng.uniform(700, 1000)
            y = min(y, GROUND + 60 + rng.uniform(0, 160))
            D.tail_piece(ctx, x, y, 0.9, rng.uniform(0, 6) + (t - st) * 2 * (y < GROUND))
    D.rat(ctx, W / 2, GROUND - 20, 2.0, t, holding_coin=True, wink=t > m[1] + 0.5, tail=True)


SCENE_FUNCS = {
    "hook": sc_hook, "sewer_build": sc_sewer_build, "rats_multiply": sc_rats_multiply,
    "catchers": sc_catchers, "idea": sc_idea, "bounty": sc_bounty, "twist": sc_twist,
    "snip": sc_snip, "farm": sc_farm, "plague": sc_plague, "moral": sc_moral,
}


def scene_sfx(timeline):
    ev = []
    for s in timeline["scenes"]:
        a, m, name = s["t0"], s["marks"], s["name"]
        if a > 0:
            ev.append((a, "whoosh", 0.5))
        if name == "hook":
            ev += [(0.1, "pop", 1), (m[0] + 2.2, "coin", 1)]
            ev += [(m[1] + 0.05 + k * 0.18, "squeak", 0.8) for k in range(8)]
            ev.append((m[1] + 0.4, "pop", 1))
        elif name == "sewer_build":
            ev += [(a + 0.6, "pop", 1), (a + m[1] + 1.7, "pop", 0.6)]
        elif name == "rats_multiply":
            ev += [(a + k * 0.14, "squeak", 0.7) for k in range(int(s["dur"] / 0.14))]
            ev.append((a + m[0] + 0.9, "pop", 1))
        elif name == "catchers":
            ev += [(a + m[1] + 0.4 + k * 0.08, "tick", 1) for k in range(20)]
            ev.append((a + m[1] + 2.0, "ding", 0.8))
        elif name == "idea":
            ev += [(a + m[1] + 0.9, "ding", 1), (a + m[2] + 0.2, "stamp", 1), (a + m[2] + 0.6, "coin", 1)]
        elif name == "bounty":
            ev += [(a + 0.4 + k * 0.55 + 0.6, "coin", 0.7) for k in range(6)]
            ev.append((a + m[1], "pop", 1))
        elif name == "twist":
            ev += [(a + m[0] + 0.1, "riser", 1), (a + m[1], "boom", 0.7), (a + m[1] + 0.2, "pop", 1)]
        elif name == "snip":
            ev += [(a + m[0] + 1.0, "snip", 1.2), (a + m[0] + 1.5, "squeak", 1)]
            ev += [(a + m[1] + math.log2(i + 1) / 2.0, "pop", 0.5) for i in range(14)]
        elif name == "farm":
            ev += [(a + 0.3, "pop", 1)] + [(a + 0.5 + k * 0.4, "squeak", 0.5) for k in range(6)]
        elif name == "plague":
            ev += [(a + m[0] + 0.5, "stamp", 1.3), (a + m[1] + 0.5, "boom", 1)]
        elif name == "moral":
            ev += [(a + 0.1, "pop", 1), (a + m[1] + 0.5, "ding", 0.8)]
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
    for s in timeline["scenes"]:
        if s["name"] == "twist":
            amt += 14 * max(0, 1 - (T - (s["t0"] + s["marks"][1])) / 0.5) * (T >= s["t0"] + s["marks"][1])
        if s["name"] == "plague":
            for mk in (s["marks"][0] + 0.5, s["marks"][1] + 0.5):
                tt = T - (s["t0"] + mk)
                amt += 22 * max(0, 1 - tt / 0.5) * (tt >= 0)
        if s["name"] == "idea":
            tt = T - (s["t0"] + s["marks"][2] + 0.4)
            amt += 12 * max(0, 1 - tt / 0.3) * (tt >= 0)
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
    final = os.path.join(OUT, "chuot_hanoi_1902.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", audio, "-c:v", "copy",
                    "-af", "highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest",
                    "-metadata", f"title={TITLE}", "-movflags", "+faststart", final], check=True)
    print("XONG ->", final)


if __name__ == "__main__":
    main()

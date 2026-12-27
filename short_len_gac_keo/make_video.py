# -*- coding: utf-8 -*-
"""Dựng video Short phong cách "len đan" 1080x1920.

    python3 make_video.py             # -> out/ong_ngoai_gac_keo_len.mp4
    python3 make_video.py --preview   # ảnh mẫu mỗi shot -> out/preview/

Cần: python3, pycairo, numpy, pillow, ffmpeg, espeak-ng; font trong thư mục fonts/ (cài vào ~/.fonts).
"""
import json
import math
import os
import re
import subprocess
import sys
import unicodedata
import wave
from multiprocessing import Pool

import cairo
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from knit import W, H, clamp01, back_out, text_shadowed, text_w  # noqa: E402
import world as Wd  # noqa: E402
from shots import SHOTS  # noqa: E402

OUT = os.path.join(HERE, "out")
TMP = os.path.join(OUT, "tmp")
FPS = 30
SR = 44100
VOICE = dict(voice="vi-vn-x-south", speed=172, pitch=58)
GAP = 0.14
LEAD = 0.25
TITLE = "Ông ngoại tôi có một đám thợ không lương"
CAP_FONT = "Montserrat SemiBold"
EMPH_FONT = "Playfair Display"


def nfc(s):
    return unicodedata.normalize("NFC", s)


# =================================================================== giọng đọc
def read_wav(path):
    with wave.open(path) as w:
        sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if ch == 2:
        x = x.reshape(-1, 2).mean(1)
    if sr != SR:
        x = np.interp(np.linspace(0, len(x), int(len(x) * SR / sr), endpoint=False),
                      np.arange(len(x)), x).astype(np.float32)
    return x


def trim(x, thr=0.01):
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x
    return x[max(0, idx[0] - int(0.02 * SR)): idx[-1] + int(0.04 * SR)]


def tts(text, path):
    """Dùng file giọng có sẵn nếu đã có (có thể thay bằng giọng thu âm / TTS khác cùng tên)."""
    if not os.path.exists(path):
        subprocess.run(["espeak-ng", "-v", VOICE["voice"], "-s", str(VOICE["speed"]), "-p", str(VOICE["pitch"]),
                        "-w", path, text], check=True)
    return trim(read_wav(path))


def split_caption(text):
    """-> [(chuỗi, nhấn?)] ; phần thường cắt thành cụm <= 5 chữ, ngắt ở dấu câu."""
    out = []
    for i, part in enumerate(re.split(r"\*", text)):
        part = part.strip()
        if not part:
            continue
        if i % 2 == 1:
            out.append((part, True))
            continue
        cur = []
        for w in part.split():
            cur.append(w)
            if len(cur) >= 5 or w[-1] in ",.:!?":
                out.append((" ".join(cur), False)); cur = []
        if cur:
            out.append((" ".join(cur), False))
    return out


def build_timeline():
    os.makedirs(TMP, exist_ok=True)
    t = LEAD
    shots, clips = [], []
    for i, sh in enumerate(SHOTS):
        text = nfc(sh["text"])
        speak = nfc(sh.get("speak") or text.replace("*", ""))
        a = tts(speak, os.path.join(TMP, f"v_{i:02d}.wav"))
        dv = len(a) / SR
        clips.append((t, a))
        d = dv + GAP + sh.get("tail", 0.0)
        t0 = 0.0 if i == 0 else t
        chunks = split_caption(text)
        wts = [len(c) + 3 for c, _ in chunks]
        tot = sum(wts)
        ct, caps = t, []
        for (c, emph), wt in zip(chunks, wts):
            cd = dv * wt / tot
            caps.append({"text": c, "emph": emph, "t0": ct, "t1": ct + cd})
            ct += cd
        caps[-1]["t1"] = t + dv + GAP
        shots.append({"i": i, "t0": t0, "t1": t + d, "voice_t0": t, "voice_d": dv, "caps": caps})
        t += d
    return {"shots": shots, "total": t}, clips


# =================================================================== nhạc + hiệu ứng
def ks_pluck(freq, dur, amp=0.25, decay=0.996, bright=0.5, seed=0):
    """Karplus-Strong (dây gảy kiểu ukulele) — tính theo từng chu kỳ cho nhanh."""
    n = int(dur * SR)
    N = max(2, int(SR / freq))
    rng = np.random.default_rng(seed)
    buf = rng.uniform(-1, 1, N).astype(np.float32)
    buf = np.convolve(buf, np.ones(3) / 3, mode="same") * bright + buf * (1 - bright)
    out = np.zeros(n + N, np.float32)
    out[:N] = buf
    k = N
    while k < n:
        prev = out[k - N:k]
        nxt = decay * 0.5 * (prev + np.roll(prev, 1))
        m = min(N, n - k)
        out[k:k + m] = nxt[:m]
        k += N
    sig = out[:n] * amp
    sig[: int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR))
    return sig


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def music(total):
    bpm = 96
    beat = 60 / bpm
    n = int((total + 2) * SR)
    out = np.zeros(n, np.float32)
    prog = [(53, [65, 69, 72]), (48, [64, 67, 72]), (50, [62, 65, 69]), (46, [62, 65, 70])]   # F C Dm Bb
    melody = [77, 76, 74, 72, 74, 76, 77, 79, 81, 79, 77, 76, 74, 72, 70, 72]

    def add(sig, at):
        j = int(at * SR)
        if j < n:
            m = min(len(sig), n - j)
            out[j:j + m] += sig[:m]
    nb = int(total / beat) + 2
    for b in range(nb):
        t0 = b * beat
        bar = (b // 4) % 4
        root, ch = prog[bar]
        if b % 4 == 0:   # pad giữ nốt (ngân dài) cho cả ô nhịp
            L = int(4 * beat * SR)
            tt = np.arange(L) / SR
            pad = sum(np.sin(2 * math.pi * hz(m_) * tt) for m_ in ch) / 3
            env = np.minimum(1, tt / 0.6) * np.minimum(1, (tt[-1] - tt) / 0.6)
            add((pad * env * 0.045).astype(np.float32), t0)
            add(ks_pluck(hz(root - 12), 1.4, 0.32, 0.997, 0.8, seed=b), t0)
        if b % 4 == 2:
            add(ks_pluck(hz(root - 12 + 7), 1.0, 0.22, 0.996, 0.8, seed=b), t0)
        # ukulele rải 8 nốt móc đơn
        for h in range(2):
            note = ch[(b * 2 + h) % 3] + (12 if (b * 2 + h) % 6 == 5 else 0)
            add(ks_pluck(hz(note), 0.6, 0.10, 0.993, 0.4, seed=b * 2 + h), t0 + h * beat / 2)
        if (b // 16) % 2 == 1:
            add(ks_pluck(hz(melody[b % 16]), 0.8, 0.12, 0.995, 0.3, seed=99 + b), t0)
        # shaker nhẹ
        L = int(0.05 * SR)
        sh = np.random.default_rng(b).standard_normal(L).astype(np.float32)
        sh = np.diff(sh, prepend=0) * np.exp(-np.arange(L) / SR * 70) * 0.025
        add(sh, t0 + beat / 2)
    return out


def env_(n, a, r):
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
        n = int(0.45 * SR)
        x = rng.standard_normal(n).astype(np.float32)
        y = np.zeros(n, np.float32); acc = 0.0
        for i in range(n):
            a = 0.02 + 0.22 * math.sin(math.pi * i / n)
            acc += a * (x[i] - acc); y[i] = acc
        return y * np.sin(np.linspace(0, math.pi, n)) * 1.3
    if name == "pop":
        n = int(0.1 * SR); tt = np.arange(n) / SR
        f = np.linspace(380, 1100, n)
        return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-tt * 35) * 0.5
    if name == "ding":
        n = int(1.1 * SR); tt = np.arange(n) / SR
        s = sum(np.sin(2 * math.pi * f * tt) * a for f, a in ((1397, 1), (2093, 0.45), (2794, 0.2)))
        return s * np.exp(-tt * 4.5) * 0.3
    if name == "coin":
        n = int(0.45 * SR); tt = np.arange(n) / SR
        s = np.where(tt < 0.06, np.sin(2 * math.pi * 1976 * tt), np.sin(2 * math.pi * 2637 * tt))
        return s * np.exp(-tt * 8) * 0.25
    if name == "buzz":
        n = int(1.1 * SR); tt = np.arange(n) / SR
        f = 225 + 25 * np.sin(2 * math.pi * 6 * tt) + 12 * np.sin(2 * math.pi * 1.7 * tt)
        saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
        return saw * (0.6 + 0.4 * np.sin(2 * math.pi * 11 * tt)) * env_(n, 0.1, 0.35) * 0.12
    if name == "boing":
        n = int(0.6 * SR); tt = np.arange(n) / SR
        f = 180 + 260 * np.exp(-tt * 6) * (1 + 0.3 * np.sin(2 * math.pi * 14 * tt))
        return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-tt * 5) * 0.45
    if name == "thud":
        n = int(0.35 * SR); tt = np.arange(n) / SR
        s = np.sin(2 * math.pi * 85 * tt) * np.exp(-tt * 16) + rng.standard_normal(n) * np.exp(-tt * 60) * 0.2
        return s * 0.7
    if name == "snip":
        n = int(0.2 * SR); s = np.zeros(n, np.float32)
        for off in (0, int(0.09 * SR)):
            m = int(0.03 * SR)
            s[off:off + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 140) * 0.45
        return s
    if name in ("rain", "sizzle", "pour"):
        n = int(1.6 * SR)
        x = rng.standard_normal(n).astype(np.float32)
        if name == "pour":
            x = np.convolve(x, np.ones(12) / 12, mode="same") * 3
        drops = (rng.random(n) < (0.002 if name == "rain" else 0.004)).astype(np.float32)
        x = x * 0.15 + np.convolve(drops, np.exp(-np.arange(200) / 30), mode="same") * 0.5
        return x * env_(n, 0.15, 0.5) * 0.35
    if name == "steps":
        n = int(0.9 * SR); s = np.zeros(n, np.float32)
        for k in range(3):
            j = int(k * 0.28 * SR); m = int(0.06 * SR); tt = np.arange(m) / SR
            s[j:j + m] += np.sin(2 * math.pi * 110 * tt) * np.exp(-tt * 50) * 0.5
        return s
    raise ValueError(name)


def build_audio(tl, clips, path):
    total = tl["total"]
    n = int((total + 0.5) * SR)
    voice = np.zeros(n, np.float32)
    for t0, a in clips:
        i = int(t0 * SR); voice[i:i + len(a)] += a[:n - i]
    voice = voice / (np.abs(voice).max() + 1e-6) * 0.92
    mus = music(total)[:n]
    k = int(0.2 * SR)
    envv = np.convolve(np.abs(voice), np.ones(k) / k, mode="same")
    mus = mus * (1 - 0.45 * np.clip(envv * 10, 0, 1)) * 0.6
    fx = np.zeros(n, np.float32)
    for sh, spec in zip(tl["shots"], SHOTS):
        d = sh["t1"] - sh["t0"]
        if sh["i"] > 0 and sh["i"] % 3 == 0:
            spec_sfx = [(0.0, "whoosh", 0.25)]
        else:
            spec_sfx = []
        for at, name, vol in spec_sfx + list(spec.get("sfx", [])):
            if isinstance(at, str):
                at = d * float(at[:-1]) if at.endswith("d") else d + float(at)
            s = sfx(name).astype(np.float32) * vol
            i = int((sh["t0"] + at) * SR)
            if 0 <= i < n:
                fx[i:i + len(s)] += s[:n - i]
    mix = voice + mus + fx * 0.7
    fo = int(1.2 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())


# =================================================================== hình
_BG = {}


def bg_surface(name):
    if name not in _BG:
        _BG[name] = Wd.load_bg(name, TMP, blur=7)
    return _BG[name]


def cam_at(spec, u):
    c1 = spec["cam"]
    c2 = spec.get("cam2") or (c1[0], c1[1], c1[2] * 1.04)
    e = u * u * (3 - 2 * u)
    cx, cy, z = (a + (b - a) * e for a, b in zip(c1, c2))
    hw, hh = W / (2 * z), H / (2 * z)
    cx = min(max(cx, hw), W - hw)
    cy = min(max(cy, hh), H - hh)
    return cx, cy, z


def draw_caption(ctx, caps, T):
    for c in caps:
        if c["t0"] <= T < c["t1"]:
            break
    else:
        return
    a = back_out(clamp01((T - c["t0"]) / 0.14))
    y = 1210
    if c["emph"]:
        size = 124
        w = text_w(ctx, c["text"], size, EMPH_FONT, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD)
        if w > 980:
            size *= 980 / w
        ctx.save(); ctx.translate(W / 2, y); ctx.scale(a, a)
        text_shadowed(ctx, c["text"], 0, 0, size, EMPH_FONT, cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_BOLD,
                      (0.99, 0.92, 0.78, 1), 0.8)
        ctx.restore()
    else:
        size = 60
        w = text_w(ctx, c["text"], size, CAP_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        if w > 960:
            size *= 960 / w
        ctx.save(); ctx.translate(W / 2, y)
        ctx.push_group()
        text_shadowed(ctx, c["text"], 0, 0, size, CAP_FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL,
                      (1, 1, 1, 1), 0.6)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp01(a))
        ctx.restore()


def shot_at(tl, T):
    for sh in tl["shots"]:
        if sh["t0"] <= T < sh["t1"]:
            return sh
    return tl["shots"][-1]


def render_frame(tl, T):
    sh = shot_at(tl, T)
    spec = SHOTS[sh["i"]]
    d = sh["t1"] - sh["t0"]
    t = T - sh["t0"]
    cx, cy, z = cam_at(spec, clamp01(t / d))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ctx.save()
    ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-cx, -cy)
    ctx.set_source_surface(bg_surface(spec["bg"]), 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_BILINEAR)
    ctx.paint()
    spec["draw"](ctx, t, d)
    ctx.restore()
    # làm tối nhẹ 4 góc (vignette)
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.28)
    ctx.set_source(g); ctx.paint()
    draw_caption(ctx, sh["caps"], T)
    return surf


def render_segment(args):
    idx, f0, f1, tl = args
    path = os.path.join(TMP, f"seg_{idx:02d}.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                          "-crf", "19", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        s = render_frame(tl, f / FPS)
        s.flush()
        p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait()
    return path


def main():
    os.makedirs(TMP, exist_ok=True)
    tl, clips = build_timeline()
    with open(os.path.join(OUT, "timeline.json"), "w", encoding="utf-8") as f:
        json.dump(tl, f, ensure_ascii=False, indent=1)
    print(f"Thời lượng {tl['total']:.1f}s, {len(tl['shots'])} shot")
    for name in sorted({s["bg"] for s in SHOTS}):
        bg_surface(name)
    if "--preview" in sys.argv:
        pdir = os.path.join(OUT, "preview"); os.makedirs(pdir, exist_ok=True)
        for sh in tl["shots"]:
            T = sh["t0"] + (sh["t1"] - sh["t0"]) * 0.6
            render_frame(tl, T).write_to_png(os.path.join(pdir, f"s{sh['i'] + 1:02d}.png"))
        print("preview ->", pdir)
        return
    audio = os.path.join(TMP, "audio.wav")
    build_audio(tl, clips, audio)
    nframes = int(tl["total"] * FPS)
    nproc = os.cpu_count() or 2
    step = math.ceil(nframes / nproc)
    jobs = [(i, i * step, min(nframes, (i + 1) * step), tl) for i in range(nproc)]
    with Pool(nproc) as pool:
        segs = pool.map(render_segment, jobs)
    lst = os.path.join(TMP, "segs.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{s}'\n" for s in segs)
    final = os.path.join(OUT, "ong_ngoai_gac_keo_len.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", audio,
                    "-c:v", "copy", "-af",
                    "highpass=f=70,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.5",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-metadata", f"title={TITLE}",
                    "-movflags", "+faststart", final], check=True)
    print("XONG ->", final)


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""Âm thanh: giọng đọc neural (Piper/VITS qua sherpa-onnx) + nhạc nền êm + hiệu ứng sạch.

    python3 audio.py      # -> out/tmp/audio.wav + out/timeline.json

Bản len 2D cũ bị "rè" vì: giọng espeak (formant), đàn Karplus-Strong kích bằng nhiễu trắng,
shaker nhiễu và tiếng ong sóng răng cưa. Bản này chỉ dùng sóng sin/ắc-mô-nic thấp,
lọc thông thấp cho nhạc, EQ nhẹ cho giọng. Mục tiêu tỉ lệ năng lượng >4 kHz ~0,1 như video mẫu.
"""
import json
import os
import re
import sys
import unicodedata

import numpy as np
import soundfile as sf
from scipy import signal

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from script import LINES  # noqa: E402

OUT = os.path.join(HERE, "out")
TMP = os.path.join(OUT, "tmp")
SR = 44100
MODEL = os.path.join(HERE, "models", "vits-piper-vi_VN-vais1000-medium")
SPEED = 1.06       # tốc độ đọc của mô hình
PITCH = 1.04       # nâng cao độ nhẹ (giọng trẻ hơn) bằng đổi tần số lấy mẫu
GAP = 0.10         # khoảng nghỉ giữa các câu: mẫu gần như đọc liền
LEAD = 0.30
RNG = np.random.default_rng(7)


def nfc(s):
    return unicodedata.normalize("NFC", s)


# =================================================================== giọng đọc
_TTS = None


def _engine():
    global _TTS
    if _TTS is None:
        import sherpa_onnx
        d = MODEL + "/"
        cfg = sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
            vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=d + "vi_VN-vais1000-medium.onnx",
                                                       tokens=d + "tokens.txt", data_dir=d + "espeak-ng-data"),
            num_threads=4))
        _TTS = sherpa_onnx.OfflineTts(cfg)
    return _TTS


def trim(x, thr=0.012):
    env = np.convolve(np.abs(x), np.ones(256) / 256, mode="same")
    idx = np.where(env > thr)[0]
    if len(idx) == 0:
        return x
    return x[max(0, idx[0] - int(0.015 * SR)): idx[-1] + int(0.05 * SR)]


def tts(text, path):
    if not os.path.exists(path):
        a = _engine().generate(text, sid=0, speed=SPEED)
        sf.write(path, np.array(a.samples, dtype="float32"), a.sample_rate)
    x, sr = sf.read(path, dtype="float32")
    # đổi cao độ: phát ở sr*PITCH rồi lấy mẫu lại về SR (lọc chống răng cưa của resample_poly)
    up, down = SR, int(round(sr * PITCH))
    g = np.gcd(up, down)
    y = signal.resample_poly(x, up // g, down // g).astype(np.float32)
    # EQ giọng: cắt ù dưới 80 Hz, giảm nhẹ dải xì >6 kHz, nhấn ấm 200 Hz
    sos = signal.butter(2, 80, "highpass", fs=SR, output="sos")
    y = signal.sosfilt(sos, y)
    lo = signal.sosfilt(signal.butter(2, 6000, "lowpass", fs=SR, output="sos"), y)
    y = 0.75 * y + 0.25 * lo
    warm = signal.sosfilt(signal.butter(2, [150, 300], "bandpass", fs=SR, output="sos"), y)
    pres = signal.sosfilt(signal.butter(2, [2000, 3800], "bandpass", fs=SR, output="sos"), y)
    y = y + 0.12 * warm + 0.35 * pres     # ấm + rõ chữ (dải 2–4 kHz), không đẩy dải xì
    y = trim(y.astype(np.float32))
    fi = int(0.008 * SR)
    y[:fi] *= np.linspace(0, 1, fi)
    y[-fi:] *= np.linspace(1, 0, fi)
    return y


def split_caption(text):
    """-> [(chuỗi, nhấn?)]: phần thường cắt cụm <= 4 chữ, ngắt ở dấu câu; phần nhấn đứng riêng."""
    out = []
    for i, part in enumerate(re.split(r"\*", text)):
        part = part.strip()
        if not part:
            continue
        if i % 2 == 0 and out and not any(ch.isalnum() for ch in part):
            out[-1] = (out[-1][0] + part, out[-1][1])      # dấu câu đứng sau chữ nhấn -> gộp vào
            continue
        if i % 2 == 1:
            out.append((part, True))
            continue
        words = part.split()
        cur = []
        for j, w in enumerate(words):
            cur.append(w)
            left = len(words) - j - 1
            nxt = words[j + 1] if left else ""
            clause_end = bool(nxt) and nxt[-1] in ",.:!?" and len(cur) < 5   # gộp nốt chữ cuối mệnh đề
            if (len(cur) >= 4 and left != 1 and not clause_end) or w[-1] in ",.:!?":
                out.append((" ".join(cur), False)); cur = []
        if cur:
            out.append((" ".join(cur), False))
    return out


def build_timeline():
    os.makedirs(TMP, exist_ok=True)
    t = LEAD
    shots, clips = [], []
    for i, ln in enumerate(LINES):
        text = nfc(ln["text"])
        speak = nfc(ln.get("speak") or text.replace("*", ""))
        a = tts(speak, os.path.join(TMP, f"v_{i:02d}.wav"))
        dv = len(a) / SR
        clips.append((t, a))
        d = dv + GAP + ln.get("tail", 0.0)
        t0 = 0.0 if i == 0 else t
        chunks = split_caption(text)
        wts = [len(c) + 4 for c, _ in chunks]
        tot = sum(wts)
        ct, caps = t, []
        for (c, emph), wt in zip(chunks, wts):
            cd = dv * wt / tot
            caps.append({"text": c, "emph": emph, "t0": ct, "t1": ct + cd})
            ct += cd
        caps[-1]["t1"] = t + d
        shots.append({"i": i, "t0": t0, "t1": t + d, "voice_t0": t, "voice_d": dv, "caps": caps})
        t += d
    return {"shots": shots, "total": t}, clips


# =================================================================== nhạc nền
def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def adsr(n, a, r, sr=SR):
    e = np.ones(n, np.float32)
    na, nr = max(1, int(a * sr)), max(1, int(r * sr))
    e[:na] = np.linspace(0, 1, na) ** 2
    e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e


def kalimba(f, dur, amp):
    """Tiếng phím gõ êm (kalimba/marimba): sin cơ bản + bội 2 nhẹ + bội 'thanh' tắt nhanh."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 3.2)
    s += 0.18 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 6)
    s += 0.07 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 28)
    s *= adsr(n, 0.004, 0.08)
    return (s * amp).astype(np.float32)


def pad(freqs, dur, amp):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.zeros(n)
    for f in freqs:
        for det in (-0.6, 0.6):
            ph = RNG.uniform(0, 6.28)
            s += np.sin(2 * np.pi * (f + det) * t + ph) + 0.12 * np.sin(4 * np.pi * (f + det) * t + ph)
    s *= adsr(n, 0.6, 0.7) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.25 * t))
    return (s * amp / (2 * len(freqs))).astype(np.float32)


def bass(f, dur, amp):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)
    s *= adsr(n, 0.01, 0.15) * np.exp(-t * 1.2)
    return (s * amp).astype(np.float32)


def soft_tick(amp):
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 1250 * t) * np.exp(-t * 70) + 0.5 * np.sin(2 * np.pi * 820 * t) * np.exp(-t * 50)
    return (s * amp).astype(np.float32)


def music(total):
    """Nhạc vui nhẹ nhàng kiểu quê: F – C – Dm – Bb, 100 bpm, kalimba + pad + bass."""
    n = int((total + 2) * SR)
    out = np.zeros(n, np.float32)

    def add(sig, at):
        i = int(at * SR)
        if i < n:
            out[i:i + len(sig)] += sig[:n - i]

    bpm = 100
    beat = 60 / bpm
    bar = 4 * beat
    chords = [(53, [65, 69, 72]), (48, [64, 67, 72]), (50, [65, 69, 74]), (46, [65, 70, 74])]
    penta = [72, 74, 77, 79, 81, 84]
    motifs = [
        [(0, 0), (1, 2), (1.5, 3), (2.5, 2), (3, 1)],
        [(0, 3), (0.5, 4), (1, 3), (2, 1), (3, 2)],
        [(0, 2), (1, 0), (1.5, 1), (2, 2), (3.5, 4)],
        [(0, 5), (1, 4), (2, 2), (2.5, 3), (3, 1)],
    ]
    t, k = 0.0, 0
    while t < total + 1:
        root, ch = chords[k % 4]
        add(pad([hz(m) for m in ch], bar + 0.8, 0.22), t)
        add(bass(hz(root - 12 + 12), beat * 1.6, 0.30), t)
        add(bass(hz(root - 12 + 12), beat * 1.4, 0.22), t + 2 * beat)
        # rải hợp âm nhẹ
        for j, m in enumerate(ch + [ch[1] + 12]):
            add(kalimba(hz(m), 1.2, 0.07), t + beat * (0.5 + j * 0.5) + 2 * beat * (j // 2) * 0)
        # giai điệu (nghỉ 1 ô mỗi 4 ô cho thoáng)
        if k % 4 != 3:
            for off, idx in motifs[(k // 4 + k) % 4]:
                add(kalimba(hz(penta[idx]), 1.4, 0.16), t + off * beat)
        for b in range(4):
            add(soft_tick(0.035), t + b * beat + beat * 0.5)
        t += bar; k += 1
    # lọc thông thấp mềm ~3,2 kHz + cắt dưới 45 Hz
    out = signal.sosfiltfilt(signal.butter(3, 3200, "lowpass", fs=SR, output="sos"), out)
    out = signal.sosfilt(signal.butter(2, 45, "highpass", fs=SR, output="sos"), out)
    return out.astype(np.float32)


# =================================================================== hiệu ứng
def lp_noise(n, fc, order=4):
    x = RNG.normal(0, 1, n)
    return signal.sosfilt(signal.butter(order, fc, "lowpass", fs=SR, output="sos"), x)


def sfx(name):
    def tt(d):
        return np.arange(int(d * SR)) / SR
    if name == "whoosh":                     # gió thổi: nhiễu dải thấp quét lên rồi xuống
        t = tt(0.55)
        x = RNG.normal(0, 1, len(t))
        sweep = 400 + 900 * np.sin(np.pi * t / t[-1])
        y = np.zeros_like(x); lp = 0.0; bp = 0.0
        for i in range(len(x)):          # bộ lọc trạng thái biến thiên (SVF) đơn giản
            f = 2 * np.sin(np.pi * sweep[i] / SR)
            hp = x[i] - lp - 0.9 * bp
            bp += f * hp; lp += f * bp
            y[i] = bp
        return (y / (np.abs(y).max() + 1e-6) * np.sin(np.pi * t / t[-1]) ** 2 * 0.6).astype(np.float32)
    if name == "pop":
        t = tt(0.12)
        f = 700 * np.exp(-t * 18) + 260
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 32) * 0.6).astype(np.float32)
    if name == "ding":
        t = tt(1.2)
        s = sum(a * np.sin(2 * np.pi * 880 * r * t) * np.exp(-t * dcy) for r, a, dcy in
                ((1, 1, 3), (2.0, 0.3, 5), (3.0, 0.1, 8)))
        return (s * 0.35 * adsr(len(t), 0.003, 0.05)).astype(np.float32)
    if name == "coin":
        t = tt(0.45)
        s = np.sin(2 * np.pi * 1318 * t) * (t < 0.07) + np.sin(2 * np.pi * 1760 * t) * (t >= 0.07)
        return (s * np.exp(-t * 9) * 0.25 * adsr(len(t), 0.002, 0.05)).astype(np.float32)
    if name == "buzz":                       # tiếng ong: sin 230 Hz rung, đập theo nhịp cánh, không răng cưa
        t = tt(1.1)
        f = 225 + 14 * np.sin(2 * np.pi * 7 * t) + 8 * np.sin(2 * np.pi * 2.3 * t)
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
        s *= (0.75 + 0.25 * np.sin(2 * np.pi * 31 * t)) * np.sin(np.pi * t / t[-1]) ** 1.5
        return (s * 0.22).astype(np.float32)
    if name == "boing":
        t = tt(0.6)
        f = 180 + 120 * np.exp(-t * 4) * np.cos(2 * np.pi * 9 * t)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4.5) * 0.5).astype(np.float32)
    if name == "thud":
        t = tt(0.35)
        f = 110 * np.exp(-t * 6) + 45
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
        s += 0.15 * lp_noise(len(t), 600) * np.exp(-t * 40)
        return (s * 0.9).astype(np.float32)
    if name == "snip":
        t = tt(0.12)
        s = lp_noise(len(t), 2500) * np.exp(-t * 60) * 0.5 + np.sin(2 * np.pi * 1500 * t) * np.exp(-t * 80) * 0.3
        return s.astype(np.float32)
    if name == "rain":
        t = tt(3.0)
        s = lp_noise(len(t), 1800) * 0.12
        for _ in range(70):              # giọt mưa = tiếng 'tóc' sin nhỏ
            i = RNG.integers(0, len(t) - 3000)
            q = np.arange(2500) / SR
            s[i:i + 2500] += np.sin(2 * np.pi * RNG.uniform(500, 1100) * q) * np.exp(-q * 90) * 0.12
        return (s * adsr(len(t), 0.3, 0.8)).astype(np.float32)
    if name == "sizzle":
        t = tt(2.2)
        s = lp_noise(len(t), 3000) * 0.18 * (0.7 + 0.3 * np.sin(2 * np.pi * 3 * t))
        return (s * adsr(len(t), 0.2, 0.6)).astype(np.float32)
    if name == "pour":
        t = tt(1.4)
        s = np.zeros(len(t))
        for k in range(22):
            i = int(k * len(t) / 24)
            q = np.arange(3000) / SR
            f = RNG.uniform(260, 420) * (1 + 3 * q)
            s[i:i + 3000] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-q * 40) * 0.25
        return (s * adsr(len(t), 0.05, 0.3)).astype(np.float32)
    if name == "steps":
        out = np.zeros(int(1.2 * SR), np.float32)
        for k in range(4):
            t = tt(0.12)
            s = np.sin(2 * np.pi * (90 * np.exp(-t * 10) + 60) * t) * np.exp(-t * 35) * 0.5
            i = int(k * 0.28 * SR)
            out[i:i + len(s)] += s
        return out
    if name == "splash":
        t = tt(0.7)
        return (lp_noise(len(t), 1500) * np.exp(-t * 7) * 0.4).astype(np.float32)
    if name == "sigh":                       # 'haizz' nhẹ: nhiễu thở dải thấp
        t = tt(0.8)
        return (lp_noise(len(t), 900) * np.sin(np.pi * t / t[-1]) ** 2 * 0.12).astype(np.float32)
    raise KeyError(name)


def at_time(at, d):
    if isinstance(at, str):
        return d * float(at[:-1]) if at.endswith("d") else d + float(at)
    return at


def build_audio(tl, clips, path):
    total = tl["total"]
    n = int((total + 0.6) * SR)
    voice = np.zeros(n, np.float32)
    for t0, a in clips:
        i = int(t0 * SR)
        voice[i:i + len(a)] += a[:n - i]
    # nén nhẹ giọng (đều âm lượng giữa các câu)
    k = int(0.03 * SR)
    env = np.sqrt(np.convolve(voice ** 2, np.ones(k) / k, mode="same")) + 1e-4
    gain = np.clip((0.12 / env) ** 0.35, 0.6, 1.8)
    gain = np.convolve(gain, np.ones(k) / k, mode="same")
    voice = voice * gain
    voice = voice / (np.abs(voice).max() + 1e-6) * 0.9

    mus = music(total)[:n]
    mus = mus / (np.abs(mus).max() + 1e-6)
    k = int(0.25 * SR)
    venv = np.convolve(np.abs(voice), np.ones(k) / k, mode="same")
    duck = 1 - 0.55 * np.clip(venv * 12, 0, 1)
    mus = mus * duck * 0.30

    fx = np.zeros(n, np.float32)
    for sh, ln in zip(tl["shots"], LINES):
        d = sh["t1"] - sh["t0"]
        lst = list(ln.get("sfx", []))
        if sh["i"] > 0 and sh["i"] % 4 == 0 and not any(s[1] == "whoosh" for s in lst):
            lst.append((0.0, "whoosh", 0.22))       # chuyển cảnh có tiếng gió nhẹ như mẫu
        for at, name, vol in lst:
            s = sfx(name) * vol
            i = int((sh["t0"] + at_time(at, d)) * SR)
            if 0 <= i < n:
                fx[i:i + len(s)] += s[:n - i]
    mix = voice + mus + fx * 0.55
    fo = int(1.5 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    sf.write(path, mix.astype(np.float32), SR, subtype="PCM_16")
    return mix


def metrics(x):
    X = np.abs(np.fft.rfft(x[: SR * 60])) ** 2
    f = np.fft.rfftfreq(min(len(x), SR * 60), 1 / SR)
    return {"hf_ratio_4k": float(X[f > 4000].sum() / X.sum()), "clip": float(np.mean(np.abs(x) > 0.99))}


def main():
    tl, clips = build_timeline()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "timeline.json"), "w") as f:
        json.dump(tl, f, ensure_ascii=False, indent=1)
    mix = build_audio(tl, clips, os.path.join(TMP, "audio.wav"))
    print("tổng", round(tl["total"], 2), "s |", metrics(mix))


if __name__ == "__main__":
    main()

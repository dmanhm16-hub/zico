# -*- coding: utf-8 -*-
"""Âm thanh: giọng đọc neural (Piper/VITS qua sherpa-onnx) + nhạc nền êm + hiệu ứng sạch.

    python3 audio.py      # -> out/tmp/audio.wav + out/timeline.json

Bản len 2D cũ bị "rè" vì: giọng espeak (formant), đàn Karplus-Strong kích bằng nhiễu trắng,
shaker nhiễu và tiếng ong sóng răng cưa. Bản này chỉ dùng sóng sin/ắc-mô-nic thấp,
lọc thông thấp cho nhạc, EQ nhẹ cho giọng. Mục tiêu tỉ lệ năng lượng >4 kHz ~0,1 như video mẫu.
"""
import hashlib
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
SPEED = 1.00       # v4: theo nhịp mẫu (đo trên giọng tách từ mẫu: ~5,0–5,5 đỉnh âm tiết/giây khi nói)
F0_TARGET = 168.0  # v4: cao độ trung vị như mẫu (A 174 Hz, B 156 Hz trên giọng tách)
F0_EXPAND = 1.50   # v4: ngữ điệu rộng như mẫu (p10–p90: mẫu 106–294 Hz, mình 121–279 Hz)
FORMANT = 1.08     # v4: hạ formant nhẹ cho hợp cao độ trầm
GAP = 0.22         # v4: nghỉ giữa câu để tỉ lệ thời gian nói ~70% như mẫu (v3 78%)
LEAD = 0.25
MUSIC_DB = 11.0    # v5.1: giọng to, nhạc nhỏ lại (cùng với nhường giọng: nhạc thấp hơn giọng ~16 dB khi đang nói)
# Nhạc nền mẫu (bạn đã có quyền dùng): tách bằng tach_nhac_mau.py. Có file thì dùng, không thì tự tổng hợp.
MUSIC_FILE = os.path.join(HERE, "models", "nhac_mau_A.wav")
# Đoạn nhạc liền mạch trong video mẫu A, giữa các lần nhạc tự tắt (đo bằng RMS, giây)
A_DROP_MAIN = 69.19                      # lần tắt nhạc 0,8 s ở câu chốt giữa video mẫu
A_PHRASES = [(11.4, 27.58), (27.76, 69.19), (69.99, 103.77)]
BPM = 126          # v3: nhanh hơn mẫu (117) một chút cho vui, nảy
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


def restyle(x, sr):
    """Đổi cao độ + giãn ngữ điệu + hạ formant bằng bộ mã hoá WORLD (không méo như đổi tốc độ phát)."""
    import pyworld as pw
    x = x.astype(np.float64)
    f0, t = pw.harvest(x, sr, f0_floor=70, f0_ceil=520, frame_period=5.0)
    sp = pw.cheaptrick(x, f0, t, sr)
    ap = pw.d4c(x, f0, t, sr)
    v = f0 > 0
    if v.sum() > 10:
        med = np.median(f0[v])
        f0n = np.where(v, F0_TARGET * (f0 / med) ** F0_EXPAND, 0.0)
        f0n = np.where(v, np.clip(f0n, 80, 420), 0.0)
    else:
        f0n = f0
    nb = sp.shape[1]
    k = np.arange(nb)
    src = np.clip(k * FORMANT, 0, nb - 1)
    sp2 = np.stack([np.interp(src, k, row) for row in sp])
    ap2 = np.stack([np.interp(src, k, row) for row in ap])
    y = pw.synthesize(f0n, sp2, ap2, sr, 5.0)
    return y.astype(np.float32)


EQ_MATCH = [(0, 0), (100, 2), (125, 1.5), (160, 0), (200, 0.5), (250, 1.5), (315, 0), (400, 0), (500, 1),
            (630, 1.5), (800, 2), (1000, 4.5), (1250, 4.5), (1600, 5), (2000, 6.5), (2500, 7), (3150, 5),
            (4000, 0), (5000, -2), (6300, -1), (8000, -2), (22050, -4)]
_EQ = None


def _match_eq():
    global _EQ
    if _EQ is None:
        f = np.array([a for a, _ in EQ_MATCH]) / (SR / 2)
        g = 10 ** (np.array([b for _, b in EQ_MATCH]) / 20)
        _EQ = signal.firwin2(1023, f, g) / 10 ** (1.0 / 20)
    return _EQ


def tts(text, path):
    raw = path.replace(".wav", "_raw.wav")
    if not os.path.exists(raw):
        a = _engine().generate(text, sid=0, speed=SPEED)
        sf.write(raw, np.array(a.samples, dtype="float32"), a.sample_rate)
    if not os.path.exists(path):
        x, sr = sf.read(raw, dtype="float32")
        sf.write(path, restyle(x, sr), sr)
    x, sr = sf.read(path, dtype="float32")
    g = np.gcd(SR, sr)
    y = signal.resample_poly(x, SR // g, sr // g).astype(np.float32)
    # EQ giọng: cắt ù dưới 80 Hz, rồi EQ khớp phổ trung bình giọng mẫu (đo theo 1/3 quãng tám trên giọng
    # tách từ 2 video mẫu): mẫu sáng hơn hẳn ở 1–3,2 kHz. Trên 4 kHz không tăng để khỏi chói/rè.
    sos = signal.butter(2, 80, "highpass", fs=SR, output="sos")
    y = signal.sosfilt(sos, y)
    y = signal.fftconvolve(y, _match_eq(), mode="same")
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
        key = hashlib.md5(f"{speak}|{SPEED}|{F0_TARGET}|{F0_EXPAND}|{FORMANT}".encode()).hexdigest()[:10]
        a = tts(speak, os.path.join(TMP, f"v2_{i:02d}_{key}.wav"))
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
        shots.append({"i": i, "t0": t0, "t1": t + d, "voice_t0": t, "voice_d": dv, "caps": caps,
                      "syl": len(speak.split())})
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


def music_box(f, dur, amp):
    """Hộp nhạc / chuông nhỏ: sin cơ bản + bội lệch (thanh rung) tắt nhanh, không nhiễu."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 4.0)
    s += 0.30 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 5)
    s += 0.06 * np.sin(2 * np.pi * 6.27 * f * t) * np.exp(-t * 22)
    s *= adsr(n, 0.002, 0.06)
    return (s * amp).astype(np.float32)


def marimba(f, dur, amp):
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 7) + 0.25 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 26)
    s *= adsr(n, 0.003, 0.04)
    return (s * amp).astype(np.float32)


def pluck(f, dur, amp):
    """Gảy dây ngắn, nảy (pizzicato): tắt nhanh, có chút bội âm."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + 0.35 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 16)
    s += 0.12 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 24)
    s *= adsr(n, 0.002, 0.03)
    return (s * amp).astype(np.float32)


def kick(amp):
    """Trống bass mềm: sin quét 110 -> 48 Hz, không nhiễu."""
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    f = 48 + 62 * np.exp(-t * 28)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14)
    return (s * amp).astype(np.float32)


def shaker(amp):
    """Lắc nhẹ: nhiễu lọc dải 3–7 kHz rất ngắn, nhỏ (không chói)."""
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    x = signal.sosfilt(signal.butter(2, [3000, 7000], "bandpass", fs=SR, output="sos"), RNG.normal(0, 1, n))
    return (x * np.exp(-t * 90) * adsr(n, 0.004, 0.01) * amp).astype(np.float32)


def apply_drops(out, drops):
    """Tắt nhạc ở câu chốt (fade 30 ms vào, 250 ms ra) như video mẫu."""
    n = len(out)
    g = np.ones(n, np.float32)
    for at, dl in drops:
        i0, i1 = int(at * SR), int((at + dl) * SR)
        r = int(0.03 * SR)
        g[max(0, i0 - r):i0] = np.minimum(g[max(0, i0 - r):i0], np.linspace(1, 0, i0 - max(0, i0 - r)))
        g[i0:i1] = 0
        g[i1:i1 + int(0.25 * SR)] = np.minimum(g[i1:i1 + int(0.25 * SR)], np.linspace(0, 1, int(0.25 * SR))[:len(g[i1:i1 + int(0.25 * SR)])])
    return (out * g).astype(np.float32)


def sample_music(total, drops=()):
    """Nhạc nền lấy từ video mẫu A (đã tách giọng). Căn để lần tắt nhạc 0,8 s của mẫu (69,19 s) rơi đúng
    câu chốt đầu tiên của mình; hết đoạn thì nối tiếp các đoạn liền mạch khác (cuối câu nhạc -> đầu câu nhạc,
    đúng chỗ mẫu cũng tắt nhạc), fade 15 ms ở mối nối."""
    x, sr = sf.read(MUSIC_FILE, dtype="float32", always_2d=True)
    x = x.mean(1)
    if sr != SR:
        x = signal.resample_poly(x, SR, sr).astype(np.float32)
    n = int((total + 2) * SR)
    s0 = A_DROP_MAIN - drops[0][0] if drops else A_PHRASES[1][0]
    s0 = max(A_PHRASES[1][0], s0)
    pieces = [x[int(s0 * SR):int(A_PHRASES[2][1] * SR)]]
    k = 0
    while sum(len(p) for p in pieces) < n:
        a, b = A_PHRASES[k % len(A_PHRASES)]
        pieces.append(x[int(a * SR):int(b * SR)].copy())
        k += 1
    f = int(0.015 * SR)
    for p in pieces:
        p[:f] *= np.linspace(0, 1, f)
        p[-f:] *= np.linspace(1, 0, f)
    out = np.concatenate(pieces)[:n]
    fi = int(0.3 * SR)
    out[:fi] *= np.linspace(0, 1, fi)
    out = signal.sosfilt(signal.butter(2, 40, "highpass", fs=SR, output="sos"), out)
    return apply_drops(out.astype(np.float32), drops)


def music(total, drops=()):
    """v3 (vui, nảy): 126 BPM, Rê trưởng ngũ cung, hộp nhạc + pizzicato móc đơn, bass nảy (gốc–năm–tám),
    trống bass mềm phách 1–3, mõ phách 2–4, lắc rất nhẹ. drops = [(t, dài)] tắt nhạc để nhấn câu chốt."""
    n = int((total + 2) * SR)
    out = np.zeros(n, np.float32)

    def add(sig, at):
        i = int(at * SR)
        if 0 <= i < n:
            out[i:i + len(sig)] += sig[:n - i]

    beat = 60 / BPM
    e8 = beat / 2
    bar = 4 * beat
    swing = 0.06 * beat                         # nhún nhẹ ở nốt móc đơn thứ hai
    # D – G – D – A  |  D – G – Bm – A
    prog = [(38, [62, 66, 69]), (43, [62, 67, 71]), (38, [62, 66, 69]), (45, [61, 64, 69]),
            (38, [62, 66, 69]), (43, [62, 67, 71]), (47, [62, 66, 71]), (45, [61, 64, 69])]
    penta = [74, 76, 78, 81, 83, 86, 88]          # D5 E5 F#5 A5 B5 D6 E6
    motifs = [   # (phách, bậc) — nhiều móc đơn, nhảy quãng cho vui
        [(0, 0), (0.5, 2), (1, 3), (1.5, 2), (2, 4), (3, 3), (3.5, 2)],
        [(0, 3), (0.5, 4), (1, 5), (2, 4), (2.5, 3), (3, 2)],
        [(0, 2), (0.5, 3), (1, 5), (1.5, 4), (2, 3), (2.5, 2), (3, 3)],
        [(0, 1), (0.5, 2), (1, 4), (2, 2), (2.5, 1), (3, 0)],
        [(0, 5), (0.5, 6), (1, 5), (1.5, 4), (2, 3), (3, 4), (3.5, 5)],
        [(0, 4), (0.5, 3), (1, 2), (2, 3), (2.5, 4), (3, 2)],
        [(0, 2), (0.5, 4), (1, 3), (1.5, 2), (2, 3), (3, 0)],
        [(0, 1), (0.5, 2), (1, 3), (1.5, 4), (2, 5)],
    ]
    arp = [0, 2, 1, 2, 0, 2, 1, 2]
    bass_pat = [(0, 0, 0.6), (1.5, 7, 0.35), (2, 12, 0.5), (3, 7, 0.4), (3.5, 0, 0.3)]   # (phách, quãng, dài)
    t, k = 0.0, 0
    while t < total + 1:
        root, ch = prog[k % 8]
        for off, iv, dl in bass_pat:                                     # bass nảy
            add(bass(hz(root + iv), dl * beat + 0.1, 0.30), t + off * beat)
        add(pad([hz(m) for m in ch], bar + 0.3, 0.04), t)
        for j in range(8):                                               # pizzicato rải móc đơn
            m = ch[arp[j]]
            add(pluck(hz(m + 12 * (j % 2 == 1)), 0.35, 0.055 + 0.02 * (j % 2 == 0)), t + j * e8 + swing * (j % 2))
        for b in range(4):
            if b % 2 == 0:
                add(kick(0.30), t + b * beat)
            else:
                add(soft_tick(0.07), t + b * beat)
            add(shaker(0.025), t + b * beat + e8 + swing)
        if k % 8 != 7:                                                  # hộp nhạc: giai điệu ngũ cung
            for off, idx in motifs[k % 8]:
                add(music_box(hz(penta[idx]), 0.8, 0.14), t + off * beat + (swing if off % 1 else 0))
        else:                                                           # ô cuối: mõ dồn lấy đà
            for j in range(4):
                add(soft_tick(0.05 + 0.015 * j), t + 2 * beat + j * e8)
        t += bar; k += 1
    out = signal.sosfiltfilt(signal.butter(3, 7000, "lowpass", fs=SR, output="sos"), out)
    out = signal.sosfilt(signal.butter(2, 40, "highpass", fs=SR, output="sos"), out)
    # tắt nhạc ở câu chốt (fade 30 ms vào/ra) như video mẫu
    g = np.ones(n, np.float32)
    for at, dl in drops:
        i0, i1 = int(at * SR), int((at + dl) * SR)
        r = int(0.03 * SR)
        g[max(0, i0 - r):i0] = np.minimum(g[max(0, i0 - r):i0], np.linspace(1, 0, i0 - max(0, i0 - r)))
        g[i0:i1] = 0
        g[i1:i1 + int(0.25 * SR)] = np.minimum(g[i1:i1 + int(0.25 * SR)], np.linspace(0, 1, int(0.25 * SR))[:len(g[i1:i1 + int(0.25 * SR)])])
    return (out * g).astype(np.float32)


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
    if name == "riser":                      # dồn lên 0,7 s: sin quét 300 -> 1200 Hz + nhiễu dải giữa, to dần
        t = tt(0.7)
        f = 300 * 4 ** (t / t[-1])
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.5
        s += signal.sosfilt(signal.butter(2, [800, 3000], "bandpass", fs=SR, output="sos"), RNG.normal(0, 1, len(t))) * 0.25
        return (s * (t / t[-1]) ** 2 * 0.7).astype(np.float32)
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
    if name == "water":                      # nước kênh vỗ nhẹ: các tiếng 'bủm' sin trầm + nhiễu thấp
        t = tt(2.4)
        s = lp_noise(len(t), 500) * 0.05
        for _ in range(14):
            i = RNG.integers(0, len(t) - 4000)
            q = np.arange(3500) / SR
            f = RNG.uniform(180, 380) * (1 + 1.5 * q)
            s[i:i + 3500] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-q * 30) * 0.12
        return (s * adsr(len(t), 0.3, 0.6)).astype(np.float32)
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
    # v5: nén giọng chặt hơn (giọng đều, nổi, "sát tai" như video mẫu)
    k = int(0.03 * SR)
    env = np.sqrt(np.convolve(voice ** 2, np.ones(k) / k, mode="same")) + 1e-4
    gain = np.clip((0.12 / env) ** 0.75, 0.45, 3.2)   # v5.1: nén giọng chặt hơn nữa -> giọng dày, to đều
    gain = np.convolve(gain, np.ones(k) / k, mode="same")
    voice = voice * gain
    # v5: chữ nhấn (*...* trong kịch bản) to hơn 3,5 dB
    eg = np.ones(n, np.float32)
    r = int(0.03 * SR)
    for sh in tl["shots"]:
        for c in sh["caps"]:
            if c["emph"]:
                i0, i1 = int(c["t0"] * SR), int(c["t1"] * SR)
                eg[i0:i1] = np.maximum(eg[i0:i1], 1.5)
                eg[max(0, i0 - r):i0] = np.maximum(eg[max(0, i0 - r):i0], np.linspace(1, 1.5, i0 - max(0, i0 - r)))
                eg[i1:i1 + r] = np.maximum(eg[i1:i1 + r], np.linspace(1.5, 1, len(eg[i1:i1 + r])))
    voice = voice * eg
    voice = np.tanh(voice / (np.abs(voice).max() + 1e-6) * 1.6) / np.tanh(1.6) * 0.9   # bão hoà rất nhẹ cho dày tiếng

    drops = []
    for sh, ln in zip(tl["shots"], LINES):
        if ln.get("drop"):
            drops.append((sh["voice_t0"] - 0.05, sh["voice_d"] + 0.15))
        if "drop_at" in ln:
            drops.append((sh["t1"] + ln["drop_at"], 0.75))
    use_sample = os.path.exists(MUSIC_FILE)
    mus = (sample_music if use_sample else music)(total, drops)[:n]
    print("nhạc nền:", "nhạc mẫu A" if use_sample else "tự tổng hợp", flush=True)
    k = int(0.25 * SR)
    venv = np.convolve(np.abs(voice), np.ones(k) / k, mode="same")
    duck = 1 - (0.45 if use_sample else 0.45) * np.clip(venv * 12, 0, 1)   # v5.1: nhạc nhường giọng sâu hơn (~-5 dB khi nói)
    mus = mus * duck
    # mức nhạc: thấp hơn giọng ~12 dB (mẫu 10–14 dB), đo trên đoạn có tiếng nói
    vm = venv > 0.02
    rv = np.sqrt(np.mean(voice[vm] ** 2)); rm = np.sqrt(np.mean(mus[vm] ** 2)) + 1e-9
    mus = mus * (rv / rm) * 10 ** (-MUSIC_DB / 20)

    fx = np.zeros(n, np.float32)
    for sh, ln in zip(tl["shots"], LINES):
        d = sh["t1"] - sh["t0"]
        lst = list(ln.get("sfx", []))
        if sh["i"] > 0 and not any(s[1] == "whoosh" for s in lst):
            lst.append((-0.12, "whoosh", 0.32 if sh["i"] % 2 else 0.24))   # v5: mọi lần chuyển cảnh có tiếng vút như mẫu
        for c in sh["caps"]:
            if c["emph"]:
                lst.append((c["t0"] - sh["t0"], "pop", 0.45))             # v5: 'pốp' khi chữ nhấn bật lên
        if ln.get("drop") or "drop_at" in ln:
            at = (sh["voice_t0"] - sh["t0"] - 0.05) if ln.get("drop") else (d + ln["drop_at"])
            lst.append((at - 0.7, "riser", 0.5))                           # v5: dồn lên trước câu chốt
        for at, name, vol in lst:
            s = sfx(name) * vol
            i = int((sh["t0"] + at_time(at, d)) * SR)
            if 0 <= i < n:
                fx[i:i + len(s)] += s[:n - i]
    mix = voice + mus + fx * 0.45   # v5.1: hiệu ứng nhỏ lại theo nhạc
    # v5: hạ nhẹ dải >6 kHz của cả bản trộn để to mà không chói/rè
    mix = 0.8 * mix + 0.2 * signal.sosfiltfilt(signal.butter(2, 6000, "lowpass", fs=SR, output="sos"), mix)
    fo = int(1.5 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo)
    mix /= max(1.0, np.abs(mix).max() / 0.95)
    sf.write(path, mix.astype(np.float32), SR, subtype="PCM_16")
    return mix


def metrics(x):
    X = np.abs(np.fft.rfft(x[: SR * 60])) ** 2
    f = np.fft.rfftfreq(min(len(x), SR * 60), 1 / SR)
    return {"hf_ratio_4k": round(float(X[f > 4000].sum() / X.sum()), 4),
            "clip": float(np.mean(np.abs(x) > 0.99)),
            "rms_db": round(float(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)), 1)}


def voice_stats(tl, clips):
    """Cao độ trung vị + độ dao động (bán cung) + tốc độ âm tiết, để so với mẫu."""
    import pyworld as pw
    f0s = []
    for _, a in clips:
        y = signal.resample_poly(a, 1, 2).astype(np.float64)
        f0, _ = pw.harvest(y, SR // 2, f0_floor=70, f0_ceil=520, frame_period=10)
        f0s.append(f0[f0 > 0])
    f0 = np.concatenate(f0s)
    st = 12 * np.log2(f0 / np.median(f0))
    syl = sum(s["syl"] for s in tl["shots"])
    vd = sum(s["voice_d"] for s in tl["shots"])
    return {"f0_med": round(float(np.median(f0)), 1), "f0_p10_p90": [round(float(np.percentile(f0, 10))),
            round(float(np.percentile(f0, 90)))], "f0_std_st": round(float(st.std()), 2),
            "syl_per_s_speech": round(syl / vd, 2), "syl_per_s_total": round(syl / tl["total"], 2)}


def main():
    tl, clips = build_timeline()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "timeline.json"), "w") as f:
        json.dump(tl, f, ensure_ascii=False, indent=1)
    mix = build_audio(tl, clips, os.path.join(TMP, "audio.wav"))
    print("tổng", round(tl["total"], 2), "s |", metrics(mix))
    print("giọng", voice_stats(tl, clips))


if __name__ == "__main__":
    main()

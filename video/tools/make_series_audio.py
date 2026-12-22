# Score, effects and final mix for one series episode, all synthesised (no samples, no licences).
# usage: python3 -I tools/make_series_audio.py <events.json> <episode id>   (run from the video folder)
# Reads public/ep/<id>/vo.wav; writes public/ep/<id>/mix.wav (48 kHz stereo). The events come from tools/dump_events.ts:
# a whoosh into each cut, ticks while each lower third types, a boom on each stamp, a pop on each map label or glyph.
import sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
import json
EV = json.load(open(sys.argv[1]))[sys.argv[2]]
EP = sys.argv[2]
LEN = EV["len"]
N = int(LEN * SR)
rng = np.random.default_rng(7)
t_all = np.arange(N) / SR

def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
def hz(note):  # MIDI note -> Hz
    return 440.0 * 2 ** ((note - 69) / 12)
def saw(f, n, ph=0.0):
    x = (np.arange(n) / SR * f + ph) % 1.0
    return 2 * x - 1
def env_ar(n, att, rel):
    e = np.ones(n)
    a, r = int(att * SR), int(rel * SR)
    if a: e[:a] = np.linspace(0, 1, a) ** 2
    if r: e[-r:] *= np.linspace(1, 0, r) ** 2
    return e
def place(buf, x, at):
    i = int(at * SR)
    if i < 0: x, i = x[-i:], 0
    if i >= len(buf): return
    x = x[: len(buf) - i]
    buf[i : i + len(x)] += x
def reverb(x, secs=2.8, wet=0.35, seed=1):
    r = np.random.default_rng(seed)
    n = int(secs * SR)
    ir = r.standard_normal(n) * np.exp(-np.arange(n) / SR * 6.9 / secs)
    ir = lp(ir, 5000)
    ir /= np.sqrt((ir ** 2).sum())
    y = fftconvolve(x, ir)[: len(x)]
    return x * (1 - wet) + y * wet * 1.2

# ------------------------------------------------------------------ score
L = np.zeros(N); R = np.zeros(N)
# sections: a new chord roughly every 7-11 s, always on a cut
bounds, last = [0.0], 0.0
for c in EV["cuts"]:
    if c - last >= 7.0 and LEN - c > 4.0:
        bounds.append(c); last = c
bounds.append(LEN)
PROG = [[50, 53, 57], [46, 50, 53], [43, 46, 50], [45, 49, 52], [46, 50, 53, 57], [50, 53, 57, 64], [43, 46, 50, 53], [45, 49, 52, 55]]
drone_amp = np.interp(t_all, [0, 2, LEN - 4, LEN - 1.2, LEN], [0, 1, 1.15, 0.9, 0.0])
d1 = np.sin(2 * np.pi * hz(26) * t_all) * 0.5
d2 = lp(saw(hz(38), N) + saw(hz(38) * 1.004, N, 0.3), 180) * 0.35
drone = (d1 + d2) * (0.8 + 0.2 * np.sin(2 * np.pi * t_all / 7.5)) * drone_amp
L += drone; R += drone
for j, (a, b) in enumerate(zip(bounds, bounds[1:])):
    notes = PROG[j % (len(PROG) - 1)] if b < LEN else PROG[-1]  # long films go round the progression again
    n = int((b - a + 1.2) * SR)
    e = env_ar(n, 1.2, 1.6)
    pl = np.zeros(n); pr = np.zeros(n)
    for k, m in enumerate(notes):
        f = hz(m)
        pl += saw(f * 0.997, n, 0.1 * k) + saw(f * 1.002, n, 0.37 * k)
        pr += saw(f * 1.003, n, 0.23 * k) + saw(f * 0.999, n, 0.51 * k)
    sweep = 500 + 500 * np.sin(np.linspace(0, np.pi, n))
    g = 0.055 / len(notes) ** 0.5
    place(L, lp(pl, 900) * (sweep / 1000) * e * g, a - 0.6); place(R, lp(pr, 900) * (sweep / 1000) * e * g, a - 0.6)
def thump(f0=58, dur=0.35, amp=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = f0 * (1 + 0.8 * np.exp(-tt * 40))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 13) * amp
# heartbeat from the second section, quickening toward the end
p0 = bounds[1] if len(bounds) > 2 else 8.0
x = p0
while x < LEN - 2.5:
    bpm = np.interp(x, [p0, LEN], [62, 84])
    k = np.interp(x, [p0, p0 + 1.5, LEN - 4, LEN - 2.5], [0.3, 1, 1, 0.3]) * 0.55
    h = thump(amp=k); place(L, h, x); place(R, h, x)
    h2 = thump(f0=52, amp=k * 0.6); place(L, h2, x + 0.24); place(R, h2, x + 0.24)
    x += 60 / bpm
# plucked ostinato over the middle third
def pluck(f, amp):
    n = int(1.2 * SR); tt = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * h * tt) / h ** 1.3 for h in range(1, 6))
    return lp(x, 2400) * np.exp(-tt * 5) * amp
a0, a1 = LEN * 0.35, LEN * 0.72
x, i = a0, 0
while x < a1:
    pk = pluck(hz([62, 65, 69, 65][i % 4]), 0.035 * np.interp(x, [a0, a0 + 1.5, a1 - 1.5, a1], [0.3, 1, 1, 0.2]))
    pan = 0.5 + 0.3 * np.sin(i * 1.7)
    place(L, pk * (1 - pan), x); place(R, pk * pan, x)
    x += 60 / 144; i += 1
L = reverb(L, 3.0, 0.38, 1); R = reverb(R, 3.0, 0.38, 2)

# ------------------------------------------------------------------ effects
SL = np.zeros(N); SR_ = np.zeros(N)
def both(x, at, pan=0.5):
    place(SL, x * (1 - pan) * 2 ** 0.5, at); place(SR_, x * pan * 2 ** 0.5, at)
def whoosh(dur=0.7):
    n = int(dur * SR); tt = np.linspace(0, 1, n)
    x = rng.standard_normal(n)
    e = tt ** 2.5 * (1 - np.clip((tt - 0.92) / 0.08, 0, 1))
    return (bp(x, 200, 1200) * (1 - tt) + bp(x, 1200, 5000) * tt) * e * 0.5
def boom(amp=1.0):
    n = int(2.2 * SR); tt = np.arange(n) / SR
    f = 30 + 60 * np.exp(-tt * 9)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.2) + lp(rng.standard_normal(n), 2500) * np.exp(-tt * 18) * 0.6) * amp
def tick(f=2600, amp=0.25):
    n = int(0.03 * SR); tt = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * 0.7, f * 1.3) * np.exp(-tt * 180) * amp * 3
def popfx(amp=0.5):
    n = int(0.18 * SR); tt = np.arange(n) / SR
    f = 900 * np.exp(-tt * 14) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 28) * amp
for i, c in enumerate(EV["cuts"]):
    both(whoosh(), c - 0.7, 0.35 + 0.3 * (i % 2))
for s in EV["stamps"]:
    both(boom(1.1), s - 0.02)
for s0 in EV["lts"]:
    for k in range(12):
        both(tick(2600 if k % 2 else 1900, 0.16), s0 + 0.45 + k * 0.075, 0.6)
for at in EV["pops"]:
    both(popfx(0.5), at, 0.45)
for at in EV["bills"]:
    both(tick(1200, 0.22), at, 0.4)
SL = reverb(SL, 1.2, 0.2, 3); SR_ = reverb(SR_, 1.2, 0.2, 4)

# ------------------------------------------------------------------ mix
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"public/ep/{EP}/vo.wav", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
vo = np.frombuffer(raw, np.float32).astype(np.float64)
vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]
vo = vo / np.abs(vo).max() * 0.89
def peak_db(x): return 20 * np.log10(np.abs(x).max() + 1e-12)
def rms_db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)
mus = np.stack([L, R], 1); sfx = np.stack([SL, SR_], 1)
mus *= 10 ** ((rms_db(vo) - 14 - rms_db(mus)) / 20)
venv = lp(np.abs(vo), 6)
mus *= (1 - 0.37 * np.clip(venv / (venv.max() * 0.25), 0, 1))[:, None]
sfx *= 10 ** ((peak_db(vo) - 8 - peak_db(sfx)) / 20)
mixed = mus + sfx + vo[:, None]
mixed = np.tanh(mixed / 0.95) * 0.95 if np.abs(mixed).max() > 0.95 else mixed
sf.write(f"public/ep/{EP}/mix.wav", mixed.astype(np.float32), SR, subtype="PCM_16")
print(EP, "sections", [round(b, 1) for b in bounds], "| voice %.1f  music %.1f/%.1f  sfx %.1f  mix %.1f dB" % (peak_db(vo), peak_db(mus), rms_db(mus), peak_db(sfx), peak_db(mixed)))

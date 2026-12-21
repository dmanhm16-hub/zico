# Builds the score, the sound effects and the final mix for KuwaitFilm, all synthesised (no samples, no licences).
# usage: python3 -I tools/make_audio.py <narration.wav> <out_dir>
# Writes music.wav, sfx.wav and kuwait_mix.wav (48 kHz stereo). Event times follow TIMELINE in src/gulf/KuwaitFilm.tsx.
import sys, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
LEN = 59.81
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

# drone on D, breathing, through the whole film; it thins out for the "old claim" and swells at the end
drone_amp = np.interp(t_all, [0, 2, 43.5, 45, 52, 58.5, 59.81], [0, 1, 1, 0.6, 0.8, 1.25, 0.0])
d1 = np.sin(2 * np.pi * hz(26) * t_all) * 0.5
d2 = lp(saw(hz(38), N) + saw(hz(38) * 1.004, N, 0.3), 180) * 0.35
breath = 0.8 + 0.2 * np.sin(2 * np.pi * t_all / 7.5)
drone = (d1 + d2) * breath * drone_amp
L += drone; R += drone

# pads: dark chords that follow the story (Dm, Bb, Gm, A, Dm-add9 for the claim, then Bb -> A for the end)
CHORDS = [
    (0.0, 9.0, [50, 53, 57]),       # Dm      the invasion
    (9.0, 15.3, [46, 50, 53]),      # Bb      why / eight years of war
    (15.3, 24.1, [43, 46, 50]),     # Gm      debt, "Kuwait said no"
    (24.1, 35.1, [45, 49, 52]),     # A       oil
    (35.1, 43.8, [46, 50, 53, 57]), # Bbmaj7  the accusation
    (43.8, 53.2, [50, 53, 57, 64]), # Dm add9 the old claim
    (53.2, 56.2, [46, 50, 53]),     # Bb      Jeddah
    (56.2, 59.81, [45, 49, 52, 55]),# A7      the tanks roll
]
for a, b, notes in CHORDS:
    n = int((b - a + 1.2) * SR)
    e = env_ar(n, 1.2, 1.6)
    pl = np.zeros(n); pr = np.zeros(n)
    for k, m in enumerate(notes):
        f = hz(m)
        pl += saw(f * 0.997, n, 0.1 * k) + saw(f * 1.002, n, 0.37 * k)
        pr += saw(f * 1.003, n, 0.23 * k) + saw(f * 0.999, n, 0.51 * k)
    sweep = 500 + 500 * np.sin(np.linspace(0, np.pi, n))  # the filter opens and closes over the chord
    pl = lp(pl, 900) * (sweep / 1000); pr = lp(pr, 900) * (sweep / 1000)
    g = 0.055 / len(notes) ** 0.5
    place(L, pl * e * g, a - 0.6); place(R, pr * e * g, a - 0.6)

# heartbeat pulse (lub-dub), from "Start with money"; faster in the oil section, gone in the claim, back for the end
def thump(f0=58, dur=0.35, amp=1.0):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = f0 * (1 + 0.8 * np.exp(-tt * 40))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 13) * amp
def pulse(a, b, bpm, amp):
    p = 60 / bpm; x = a
    while x < b:
        k = np.interp(x, [a, a + 1.5, b - 1, b], [0.3, 1, 1, 0.4]) * amp
        h = thump(amp=k); place(L, h, x); place(R, h, x)
        h2 = thump(f0=52, amp=k * 0.6); place(L, h2, x + 0.24); place(R, h2, x + 0.24)
        x += p
pulse(11.0, 24.1, 62, 0.5)
pulse(24.1, 43.6, 72, 0.55)
pulse(53.2, 58.3, 84, 0.7)

# a quiet plucked ostinato (D F A) for the oil and accusation sections
def pluck(f, amp):
    n = int(1.2 * SR); tt = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * h * tt) / h ** 1.3 for h in range(1, 6))
    return lp(x, 2400) * np.exp(-tt * 5) * amp
seq = [62, 65, 69, 65]
x, i = 24.3, 0
while x < 43.4:
    pk = pluck(hz(seq[i % 4]), 0.035 * np.interp(x, [24.3, 26, 42, 43.4], [0.3, 1, 1, 0.2]))
    pan = 0.5 + 0.3 * np.sin(i * 1.7)
    place(L, pk * (1 - pan), x); place(R, pk * pan, x)
    x += 60 / 144; i += 1

# an eerie high tone for "an old claim"
n = int(10 * SR); tt = np.arange(n) / SR
eerie = (np.sin(2 * np.pi * hz(81) * tt + 0.3 * np.sin(2 * np.pi * 5 * tt)) * 0.02) * env_ar(n, 2.5, 3.0)
place(L, eerie, 43.6); place(R, eerie * 0.8, 43.7)

# the rise into the last line: filtered noise swelling up to the stamp
n = int(4.4 * SR)
riser = bp(rng.standard_normal(n), 300, 3000) * (np.linspace(0, 1, n) ** 3) * 0.06
place(L, riser, 54.1); place(R, riser[::-1][::-1] * 0.95, 54.1)

L = reverb(L, 3.0, 0.38, 1); R = reverb(R, 3.0, 0.38, 2)

# ------------------------------------------------------------------ effects
SL = np.zeros(N); SR_ = np.zeros(N)
def both(x, at, pan=0.5):
    place(SL, x * (1 - pan) * 2 ** 0.5, at); place(SR_, x * pan * 2 ** 0.5, at)
def whoosh(dur=0.7):
    n = int(dur * SR); tt = np.linspace(0, 1, n)
    x = rng.standard_normal(n)
    lo = bp(x, 200, 1200); hi = bp(x, 1200, 5000)
    e = tt ** 2.5 * (1 - np.clip((tt - 0.92) / 0.08, 0, 1))
    return (lo * (1 - tt) + hi * tt) * e * 0.5
def boom(amp=1.0):
    n = int(2.2 * SR); tt = np.arange(n) / SR
    f = 30 + 60 * np.exp(-tt * 9)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.2)
    crack = lp(rng.standard_normal(n), 2500) * np.exp(-tt * 18) * 0.6
    return (body + crack) * amp
def tick(f=2600, amp=0.25):
    n = int(0.03 * SR); tt = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * 0.7, f * 1.3) * np.exp(-tt * 180) * amp * 3
def popfx(amp=0.5):
    n = int(0.18 * SR); tt = np.arange(n) / SR
    f = 900 * np.exp(-tt * 14) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 28) * amp

CUTS = [6.34, 8.99, 12.38, 15.25, 19.58, 24.13, 30.12, 35.12, 39.72, 43.75, 53.19, 56.13]
for i, c in enumerate(CUTS):
    both(whoosh(), c - 0.7, 0.35 + 0.3 * (i % 2))
# stamps: INVADED on the war-room table, INVADE in the study
both(boom(1.0), 0 + 4.0 / (5.45 / 6.34) - 0.02)
both(boom(1.2), 56.13 + (5.42 - 3.3) / 0.9 - 0.02)
# lower thirds type on: ticks while the slug types (starts 0.45 s after the rule, lasts 0.9 s)
LT_STARTS = [0.3, 8.99 + 0.3, 15.25 + 0.25, 19.58 + 0.2, 19.58 + 2.95, 24.13 + 1.4, 30.12 + 0.5, 35.12 + 0.9, 43.75 + 0.4, 43.75 + 5.6, 53.19 + 0.2, 56.13 + 0.3]
for s0 in LT_STARTS:
    for k in range(12):
        both(tick(2600 if k % 2 else 1900, 0.16), s0 + 0.45 + k * 0.075, 0.6)
# map labels and glyphs landing
for at in [6.34 + 0.5 / 1.24, 6.34 + 1.7 / 1.24, 12.38 + 0.1 / 0.73, 12.38 + 0.9 / 0.73, 39.72 + 0.4 / 0.77, 39.72 + 1.5 / 0.77, 8.99 + 0.7 / 1.097, 30.12 + 0.3]:
    both(popfx(0.5), at, 0.45)
# bills hitting the desk
for k in range(14):
    both(tick(1200, 0.22), 15.25 + (k / 14) * 2.1 * 0.9 / 1.062 + 0.17, 0.4)
SL = reverb(SL, 1.2, 0.2, 3); SR_ = reverb(SR_, 1.2, 0.2, 4)

# ------------------------------------------------------------------ mix
vo_path, out = sys.argv[1], sys.argv[2]
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", vo_path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
vo = np.frombuffer(raw, np.float32).astype(np.float64)
vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]
vo = vo / np.abs(vo).max() * 0.89  # voice peak about -1 dB

def peak_db(x): return 20 * np.log10(np.abs(x).max() + 1e-12)
def rms_db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)
mus = np.stack([L, R], 1); sfx = np.stack([SL, SR_], 1)
# the music bed sits about 14 dB under the voice (RMS); it dips a further 4 dB while the voice speaks
mus *= 10 ** ((rms_db(vo) - 14 - rms_db(mus)) / 20)
venv = lp(np.abs(vo), 6)
duck = 1 - 0.37 * np.clip(venv / (venv.max() * 0.25), 0, 1)
mus *= duck[:, None]
# effects peak about 8 dB under the voice peak
sfx *= 10 ** ((peak_db(vo) - 8 - peak_db(sfx)) / 20)
mixed = mus + sfx + vo[:, None]
mixed = np.tanh(mixed / 0.95) * 0.95 if np.abs(mixed).max() > 0.95 else mixed
sf.write(f"{out}/music.wav", mus.astype(np.float32), SR)
sf.write(f"{out}/sfx.wav", sfx.astype(np.float32), SR)
sf.write(f"{out}/kuwait_mix.wav", mixed.astype(np.float32), SR, subtype="PCM_16")
print("voice peak %.1f dB  music peak %.1f / rms %.1f dB  sfx peak %.1f dB  mix peak %.1f dB" % (peak_db(vo), peak_db(mus), rms_db(mus), peak_db(sfx), peak_db(mixed)))

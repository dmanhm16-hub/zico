"""Voices + score + synthesized sound effects -> work/mix.wav"""
import sys, os, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
EP = os.environ.get("EP") or os.path.dirname(os.path.abspath(__file__))   # episode folder
W = sys.argv[1]; SR = 48000; TL = json.load(open(f"{W}/timeline.json")); n = int(TL["total"] * SR); rng = np.random.default_rng(7)
T = {s["id"]: s for s in TL["shots"]}; t0 = lambda i, o=0: T[i]["t0"] + o; ln = lambda i, k, o=0: T[i]["t0"] + T[i]["lines"][k]["a"] + o; le = lambda i, k, o=0: T[i]["t0"] + T[i]["lines"][k]["b"] + o; end = lambda i, o=0: T[i]["t0"] + T[i]["d"] + o
filt = lambda x, f, b="low", o=2: sosfilt(butter(o, f, b, fs=SR, output="sos"), x, axis=0)
voice = np.zeros((n, 2), np.float32); music = np.zeros((n, 2), np.float32); fx = np.zeros((n, 2), np.float32)
def put(bus, x, t, g=1.0, pan=0.0):
    if x.ndim == 1: x = np.stack([x * min(1, 1 - pan), x * min(1, 1 + pan)], 1)
    i = int(t * SR); x = x[max(0, -i):]; i = max(0, i); x = x[: max(0, n - i)]; bus[i:i + len(x)] += (x * g).astype(np.float32)
tt = lambda d: np.arange(int(d * SR)) / SR
# ---- voices, with light room/outdoor reverb -----------------------------------------
ir = rng.standard_normal((int(.5 * SR), 2)) * np.exp(-np.arange(int(.5 * SR)) / SR * 11)[:, None]; ir = filt(ir, 4500); ir /= np.sqrt((ir ** 2).sum(0))
FB = {i for i in T if i.startswith("fb_")}; PAN = {"KY": -.12, "HA": .1, "PO": -.03}
for s in TL["shots"]:
    for i, l in enumerate(s["lines"]):
        a, sr = sf.read(f"{W}/voice/{s['id']}_{i}.wav"); a = resample_poly(a, 160, 147); a = filt(a, 75, "high"); f = int(.008 * SR); a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
        # gentle compression evens out word-to-word level
        env = np.sqrt(filt(a ** 2, 12, o=1).clip(1e-8)); a = a * (np.maximum(env, .03) / .13) ** -.3
        put(voice, a, s["t0"] + l["a"], 1.0, PAN.get(l["who"], 0)); w = .16 if s["id"] in FB else .04 if l["who"] == "N" else .07
        put(voice, fftconvolve(np.stack([a, a], 1), ir, axes=0), s["t0"] + l["a"], w)
# ---- music ----------------------------------------------------------------------------
for c in json.load(open(f"{W}/cues.json")):
    x, _ = sf.read(f"{W}/cues/{c['name']}.wav"); d = c["t1"] - c["t0"] + 1.2; x = x[: int(d * SR)]; e = np.ones(len(x)); a, b = int(c["fin"] * SR), int((c["fout"] + .6) * SR); e[:a] *= np.linspace(0, 1, a); e[-b:] *= np.linspace(1, 0, min(b, len(x))) ** 1.3
    rms = np.sqrt((x ** 2).mean()); put(music, x * e[:, None], c["t0"], .085 / rms * c["gain"])
# ---- one-shots ----------------------------------------------------------------------------------
def thunder(d=5): t = tt(d); x = filt(rng.standard_normal(len(t)), 170) * 7; return x * np.minimum(t / .05, 1) * (np.exp(-t * .9) + .5 * np.exp(-((t - 1.3) / .5) ** 2))
def chime(notes, gap=.07, d=1.8, g=.12): x = np.zeros(int((d + gap * len(notes)) * SR)); [x.__setitem__(slice(int(i * gap * SR), int(i * gap * SR) + int(d * SR)), x[int(i * gap * SR): int(i * gap * SR) + int(d * SR)] + sum(np.sin(2 * np.pi * 440 * 2 ** ((q - 69) / 12) * h * tt(d)) * a * np.exp(-tt(d) * (2.6 + h * 1.4)) for h, a in ((1, 1), (2.76, .3), (5.4, .12))) * g) for i, q in enumerate(notes)]; return x
def whoosh(d=.7, f=(500, 2600), g=.5): t = tt(d); x = rng.standard_normal(len(t)); lo, hi = filt(x, [f[0] * .6, f[0] * 1.6], "band"), filt(x, [f[1] * .6, f[1] * 1.5], "band"); k = np.sin(np.pi * t / d); return (lo * (1 - t / d) + hi * (t / d)) * k ** 2 * g
def paper(): x = whoosh(.28, (2200, 5200), .5); return x * (1 + .8 * np.sign(np.sin(2 * np.pi * 34 * tt(.28))))
def step(wet=True): t = tt(.12); x = filt(rng.standard_normal(len(t)), [260, 1500], "band") * np.exp(-t * 45) + np.sin(2 * np.pi * 95 * t) * np.exp(-t * 50) * .6; return x + (filt(rng.standard_normal(len(t)), [2000, 6000], "band") * np.exp(-((t - .03) / .02) ** 2) * .7 if wet else 0)
def drop(f=1100, d=.5): t = tt(d); return np.sin(2 * np.pi * (f * t + 260 * t ** 2 * 3)) * np.exp(-t * 14) * np.minimum(t / .002, 1)
def pop(): t = tt(.16); return np.sin(2 * np.pi * (260 * t + 2600 * t ** 2)) * np.exp(-t * 22) + filt(rng.standard_normal(len(t)), 1800) * np.exp(-t * 40) * .5
def splash(d=.8, g=1): t = tt(d); return filt(rng.standard_normal(len(t)), [500, 5200], "band") * np.minimum(t / .015, 1) * np.exp(-t * 6) * g
def bell(): return chime([88, 84], .16, 1.6, .12)
def door(): t = tt(.6); return np.sin(2 * np.pi * np.cumsum(330 + 120 * np.sin(t * 9) + 30 * np.sin(t * 60)) / SR) * np.sin(np.pi * t / .6) ** 2 * .1 + filt(rng.standard_normal(len(t)), 900) * np.sin(np.pi * t / .6) * .1
def bird(): x = np.zeros(int(1.1 * SR)); [x.__setitem__(slice(i := int(q * SR), i + 3600), np.sin(2 * np.pi * np.cumsum(f + 900 * np.sin(np.linspace(0, np.pi, 3600))) / SR) * np.hanning(3600)) for q, f in zip((0, .13, .3, .42, .7), (3300, 3900, 3500, 4200, 3700))]; return x
def croak(): t = tt(.34); return np.sign(np.sin(2 * np.pi * 27 * t)).clip(0) * np.sin(2 * np.pi * 210 * t) * np.sin(np.pi * t / .34)
def heart(): t = tt(.7); f = lambda o: np.sin(2 * np.pi * 52 * (t - o)) * np.exp(-((t - o - .05) / .05) ** 2); return f(0) + .7 * f(.24)
def wind(d): t = tt(d); x = rng.standard_normal(len(t)); return (filt(x, [180, 700], "band") * 1.2 + filt(x, [700, 1700], "band") * .7 * (.5 + .5 * np.sin(t * 3.1))) * np.sin(np.pi * t / d) ** .8
steps = lambda a, b, per, g, w=True: [put(fx, step(w), a + i * per, g * rng.uniform(.75, 1.1), .15 * (-1) ** i) for i in range(int((b - a) / per))]
P = lambda x, t, g, pan=0: put(fx, x, t, g, pan)
exec(open(f"{EP}/sfx.py").read())
# ---- rain: 40 s stereo loop + level automation --------------------------------------------
L = 40 * SR; m = L + 2 * SR; r = rng.standard_normal((m, 2)); r = filt(filt(r, 900, "high", 1), 7500, "low", 1) * .5; low = filt(rng.standard_normal((m, 2)), 420, "low", 2) * .9; r += low
r *= (1 + .12 * filt(rng.standard_normal((m, 1)), .4, "low", 1) * 60).clip(.7, 1.3)
for _ in range(5200): # individual drops
    i = rng.integers(0, m - 3000); d = rng.integers(200, 1600); f = rng.uniform(900, 5200); k = np.arange(d) / SR; y = np.sin(2 * np.pi * f * k * (1 + 2 * k)) * np.exp(-k * rng.uniform(180, 700)) * rng.uniform(.1, .9) ** 2 * 1.6; pn = rng.uniform(0, 1); r[i:i + d, 0] += y * (1 - pn); r[i:i + d, 1] += y * pn
x = np.linspace(0, 1, 2 * SR)[:, None]; r[: 2 * SR] = r[: 2 * SR] * x + r[L:] * (1 - x); r = r[:L]; r /= np.sqrt((r ** 2).mean()); r = np.tile(r, (n // L + 1, 1))[:n]
lv = np.zeros(n); ins = np.zeros(n)
for s in TL["shots"]: a, b = int(s["t0"] * SR), int((s["t0"] + s["d"]) * SR) + 1; lv[a:b] = LV.get(s["id"], 0); ins[a:b] = s["id"] in IN
k = int(.7 * SR); box = np.ones(k) / k; lv = fftconvolve(np.pad(lv, k, mode="edge"), box, "same")[k:-k]; ins = fftconvolve(np.pad(ins, k, mode="edge"), box, "same")[k:-k]
fx += ((r * (1 - ins)[:, None] + filt(r, 1100) * 1.5 * ins[:, None]) * (lv * .021)[:, None]).astype(np.float32)
# ---- ducking and master -------------------------------------------------------------------------------
e = np.abs(voice).max(1); e = e[: n // 480 * 480].reshape(-1, 480).max(1); act = (e > .02).astype(float); act = np.convolve(np.pad(act, (25, 45), mode="edge"), np.ones(71) / 71, "same")[25:-45]; act = np.minimum(1, act * 1.7); duck = np.interp(np.arange(n), np.arange(len(act)) * 480, act)[:, None]
music *= 1 - globals().get("DUCK", .52) * duck; fx *= 1 - .3 * duck
q = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9); print("rms dB  voice %.1f  music %.1f  fx %.1f" % (q(voice), q(music), q(fx)))
mix = voice * 1.0 + music * 1.0 + fx; f = int(1.5 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]; pk = np.abs(mix).max(); print("peak", pk); mix = np.tanh(mix * .8) ; sf.write(f"{W}/mix.wav", mix, SR, subtype="PCM_24")

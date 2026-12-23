"""Nhạc nền ngũ cung + tiếng động (tổng hợp 100%, không dùng mẫu có bản quyền) trộn với giọng đọc -> audio/mix.wav"""
import json, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import lfilter, butter, sosfilt, fftconvolve
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open("audio/timeline.json")); Q, SC, LN = T["cue"], T["scenes"], T["lines"]
SR = 48000; N = int(T["dur"] * SR); R = np.random.default_rng(7)
mus, fx, vo = np.zeros((N, 2)), np.zeros((N, 2)), np.zeros(N)
def put(bus, x, t, g=1.0, pan=0.0):
    i = int(t * SR); j = max(0, -i); x = x[j:]; i = max(0, i); n = min(len(x), N - i)
    if n > 0:
        bus[i:i + n, 0] += x[:n] * g * np.cos((pan + 1) * np.pi / 4) * 1.2; bus[i:i + n, 1] += x[:n] * g * np.sin((pan + 1) * np.pi / 4) * 1.2
tt = lambda d: np.arange(int(d * SR)) / SR
def filt(x, f, kind, o=2): return sosfilt(butter(o, f, kind, fs=SR, output="sos"), x)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
_c = {}
def pluck(m, d=1.6, br=.5):  # đàn tranh (Karplus–Strong), có nhấn nhá nhẹ
    k = (m, d, br)
    if k not in _c:
        p = SR / hz(m); n = int(p); x = np.zeros(int(d * SR)); b = R.uniform(-1, 1, n); b = lfilter([br], [1, br - 1], b); x[:n] = b - b.mean()
        a = np.zeros(n + 2); a[0] = 1; g = .9965 ** (220 / hz(m) if m < 57 else 1); f = p - n; a[n] = -g * (1 - f * .5) * .5 - g * .25; a[n + 1] = -g - a[n]
        y = lfilter([1], a, x); y *= np.minimum(1, (len(y) - np.arange(len(y))) / (.08 * SR)); _c[k] = y / (np.abs(y).max() + 1e-9)
    return _c[k]
def flute(m, d, slide=0):  # sáo trúc
    t = tt(d + .12); vib = 1 + .006 * np.sin(2 * np.pi * 5.4 * t) * np.clip((t - .18) * 5, 0, 1); f = hz(m) * vib * 2 ** (slide * np.exp(-t * 22) / 12)
    ph = 2 * np.pi * np.cumsum(f) / SR; e = np.minimum(1, t / .05) * np.clip((d + .12 - t) / .12, 0, 1)
    return (np.sin(ph) + .28 * np.sin(2 * ph) + .1 * np.sin(3 * ph) + .05 * filt(R.standard_normal(len(t)), [1500, 5000], "band")) * e * .5
def drum(f=78, d=.55, n=.25):  # trống cái
    t = tt(d); return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.1 * np.exp(-t * 38))) / SR) * np.exp(-t * 7.5) + n * filt(R.standard_normal(len(t)), 900, "low") * np.exp(-t * 40)
def mo(f=900): t = tt(.12); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.52 * t)) * np.exp(-t * 55)
def cym(d=.5, k=9): t = tt(d); return filt(R.standard_normal(len(t)), 5200, "high") * np.exp(-t * k) * .6
def noise_sweep(d, a, b, sh=2):  # vút
    x = R.standard_normal(int(d * SR)); u = np.linspace(0, 1, len(x)); X = np.zeros_like(x); K = 24
    for i in range(K):
        f = a * (b / a) ** (i / (K - 1)); w = np.exp(-((u * (K - 1) - i) ** 2) / 1.6); X += filt(x, [f * .7, min(f * 1.4, 20000)], "band", 1) * w
    return X * np.sin(np.pi * u) ** sh
def boing(a=180, b=420, d=.4): t = tt(d); f = a + (b - a) * t / d + 40 * np.sin(2 * np.pi * 17 * t) * np.exp(-t * 6); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6)
def popx(f=520): t = tt(.11); return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.6 * t / .11)) / SR) * np.exp(-t * 30)
def roar(d=1.1, f=74):
    t = tt(d); jit = np.cumsum(R.standard_normal(len(t))) ; jit = filt(jit - jit.mean(), 14, "high"); jit /= np.abs(jit).max()
    ph = 2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * t / d)) * (1 + .12 * jit)) / SR; s = 2 * ((ph / (2 * np.pi)) % 1) - 1
    x = s * (1 + .7 * np.sign(np.sin(2 * np.pi * 31 * t))) + .8 * R.standard_normal(len(t)); y = filt(x, [160, 620], "band") * 1.5 + filt(x, [900, 1700], "band") * .7
    return np.tanh(y * 1.5) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .6
def crackle(d, dens=26):
    x = np.zeros(int(d * SR)); 
    for _ in range(int(d * dens)): i = R.integers(0, len(x) - 900); n = R.integers(60, 700); x[i:i + n] += R.standard_normal(n) * np.exp(-np.arange(n) / (n / 5)) * R.uniform(.2, 1)
    return filt(x, 900, "high") + filt(R.standard_normal(len(x)), [60, 420], "band") * .5
def fade(x, a=.4, b=.6): n = len(x); e = np.minimum(1, np.arange(n) / (a * SR)) * np.minimum(1, (n - np.arange(n)) / (b * SR)); return x * e

# ── NHẠC: điệu Bắc (Rê Mi Sol La Si), câu nhạc tự viết ──
SCALE = [62, 64, 67, 69, 71]
deg = lambda k: SCALE[k % 5] + 12 * (k // 5)
A = [(0, 5), (1, 7), (1.5, 6), (2, 5), (3, 3), (4, 4), (5, 5), (5.5, 4), (6, 2)]
B = [(0, 7), (1, 8), (1.5, 7), (2, 6), (3, 5), (4, 6), (4.5, 5), (5, 4), (6, 5)]
C = [(0, 5), (.5, 6), (1, 7), (2, 9), (3, 8), (4, 7), (5, 5), (5.5, 6), (6, 7)]
D = [(0, 9), (1, 8), (1.5, 7), (2, 6), (2.5, 7), (3, 5), (4, 4), (5, 2), (6, 0)]
def section(t0, t1, bpm, g=1, lead="zither", dr=1, sneaky=False, tr=0, form=(A, B, C, D)):
    b = 60 / bpm; bar = 0
    while t0 + bar * 8 * b < t1 - .3:
        s = t0 + bar * 8 * b; ph = form[bar % len(form)]; ok = lambda t: t < t1 - .15
        for i, (q, k) in enumerate(ph):
            t = s + q * b; nx = ph[i + 1][0] if i + 1 < len(ph) else 8
            if not ok(t): continue
            if lead in ("flute", "both"): put(mus, flute(deg(k) + 12 + tr, min((nx - q) * b * .92, t1 - t), -1.5 if i % 3 == 0 else 0), t, .13 * g, .25)
            if lead in ("zither", "both"):
                put(mus, pluck(deg(k) + tr + (0 if sneaky else 12), .35 if sneaky else 1.5), t, .3 * g, -.2)
                if not sneaky and nx - q >= 1: put(mus, pluck(deg(k) + tr, 1.3), t + b * .5, .14 * g, -.3)
        for q in range(8):
            t = s + q * b
            if not ok(t): break
            root = [0, 0, 2, 2, 3, 3, 0, 0][q] if bar % 2 == 0 else [3, 3, 2, 2, 0, 0, 2, 2][q]
            if q % 2 == 0: put(mus, pluck(deg(root) - 24 + tr, 1.0, .25), t, .42 * g)
            elif not sneaky: put(mus, pluck(deg(root + 2) - 12 + tr, .6, .35), t, .16 * g, .3)
            if dr:
                if q % 4 == 0: put(mus, drum(), t, .34 * dr * g)
                if q % 4 == 3: put(mus, drum(120, .3), t + b * .5, .16 * dr * g, .15)
                put(mus, mo(900 if q % 2 else 700), t + (b * .5 if q % 2 else 0), .10 * dr * g, .4)
                if dr > 1: put(mus, drum(98, .25), t, .2 * g, -.2); put(mus, drum(140, .2), t + b * .5, .14 * g, .2); put(mus, cym(.12, 40), t + b * .5, .08 * g, .4)
        bar += 1
def gliss(t, up=True, g=.2, n=12): 
    for i in range(n): put(mus, pluck(deg(i if up else n - i) + 7 + 5, 1.2), t + i * .038, g * (.6 + .4 * i / n), -.6 + 1.2 * i / n)
s = lambda k: SC[k]["s"]; e = lambda k: SC[k]["e"]
section(0, s("title"), 118, .8, "zither", .9, True, 0, (A, D))
for t, f, g in ((Q["t1"], 70, 1.0), (Q["t2"], 78, 1.0), (Q["t3"], 88, .8)): put(fx, drum(f, .9, .5), t, .85 * g); put(fx, cym(1.1, 4), t, .22 * g)
gliss(Q["t3"] + .25, True, .26)
for i in range(10): put(mus, drum(90 + i * 3, .25), Q["t3"] + .75 + i * .075, .1 + i * .02)
section(s("field"), LN["a4"]["s"] - .3, 104, .95, "both", .8)
section(LN["a4"]["s"] - .3, s("meet"), 100, .7, "zither", .5, True, 0, (D,))
section(s("meet"), s("ask"), 96, .75, "zither", .6, True, 0, (A, D, B, D))
section(s("ask"), Q["leap"], 112, .7, "flute", .6)
section(LN["c3"]["s"], Q["idea"], 100, .65, "zither", .6, True, -5, (D, A))
section(Q["idea"] + .5, s("tie"), 108, .75, "zither", .8, True, 0, (C, B, A, D))
section(s("tie"), LN["d2"]["s"] - .2, 150, .85, "both", 1.2, False, 0, (C, B))
section(LN["d2"]["s"] - .2, Q["k1"] - .15, 104, .7, "zither", .7, True, 0, (A, B))
section(Q["k1"], s("fire"), 132, .8, "both", 1.4, False, 2, (C,))
section(s("fire"), LN["e3"]["s"] - .2, 156, .85, "zither", 2, False, -2, (D, B))
section(LN["e3"]["s"] - .2, Q["bonk"] - .35, 132, .8, "both", 1.2, False, 0, (C, A, B, D))
section(LN["e6"]["s"] - .1, s("escape"), 80, .7, "flute", 0, False, 0, (D,))
section(s("escape"), Q["snap"], 140, .75, "zither", 1.6, True, -2, (D,))
section(Q["snap"] + .2, LN["g2"]["s"] - .3, 164, .9, "both", 2, False, 0, (C, B))
section(LN["g2"]["s"] - .3, s("end"), 78, .7, "flute", 0, False, 0, (A,))
section(s("end"), LN["k3"]["s"] - .2, 100, .9, "both", .8, False, 0, (A, B, C, D))
section(LN["k3"]["s"] - .2, Q["card"], 96, .65, "zither", .5, True, 0, (A,))
section(Q["card"], T["dur"] - .9, 120, 1.0, "both", 1.2, False, 0, (D,)); put(fx, drum(66, 1.0, .5), T["dur"] - .85, .7); put(fx, cym(.8, 5), T["dur"] - .85, .2)

# ── TIẾNG ĐỘNG ──
wh = noise_sweep(.55, 500, 5000); whd = noise_sweep(.5, 4000, 400)
for k in list(SC)[1:]: put(fx, wh, s(k) - .3, .5)
for t in (LN["h2"]["s"] - .2, LN["h3"]["s"] - .2, Q["k1"] - .2, Q["k2"] - .15): put(fx, wh, t - .1, .35)
def sparkle(t, g=.12):
    for i, m in enumerate((86, 91, 95, 98)): put(fx, np.sin(2 * np.pi * hz(m) * tt(.5)) * np.exp(-tt(.5) * 9), t + i * .06, g, -.4 + i * .25)
put(fx, boing(160, 520), Q["stripe"], .4); sparkle(Q["stripe"] + .1); put(fx, boing(300, 120, .45), Q["teeth"], .35)
def bird(t, p):
    for i in range(3): x = tt(.09); put(fx, np.sin(2 * np.pi * np.cumsum(3100 + 900 * np.sin(x * 60)) / SR) * np.sin(np.pi * x / .09), t + i * .13, .035, p)
for t in np.arange(s("field") + .8, s("ask"), 2.9): bird(t + R.uniform(0, 1), R.uniform(-.8, .8))
def moo(d=.9): t = tt(d); f = 118 * (1 + .12 * np.sin(np.pi * t / d)); ph = 2 * np.pi * np.cumsum(f) / SR; return filt(2 * ((ph / 2 / np.pi) % 1) - 1, [120, 520], "band") * np.sin(np.pi * t / d) ** .7
put(fx, moo(), LN["a3"]["e"] + .02, .4, .3); put(fx, moo(.7), Q["buf7"] + .35, .35, -.3)
for t in (LN["a3"]["w"][0][1], LN["a3"]["w"][1][1]): put(fx, noise_sweep(.16, 1500, 7000, 1), t - .16, .45, -.3); put(fx, cym(.08, 60), t, .35, -.3)
put(fx, popx(400), Q["wow"], .4)
for i in range(7): put(fx, mo(420 if i % 2 else 480), LN["b1"]["s"] + 1.1 + i * .42, .22, -.7 + i * .12)
for k in ("fish", "hat", "banana"): put(fx, popx(560), Q[k] - .1, .4)
put(fx, popx(300), LN["b5"]["s"], .3)
put(fx, wh, Q["leap"] - .1, .6); put(fx, drum(54, .8, .8), Q["land"], .95); put(fx, roar(1.05), Q["land"] - .05, .55)
put(fx, boing(300, 900, .35), Q["land"] + .12, .3); sparkle(Q["idea"], .2); put(fx, popx(700), Q["idea"], .4)
for i in range(5): put(fx, boing(200, 380, .22), LN["c10"]["s"] + i * .39, .2)
for a, b in (("loop1", "loop2"), ("loop2", "loop3"), ("loop3", "tight")): put(fx, noise_sweep(max(.35, Q[b] - Q[a]), 700, 2600), Q[a], .4)
def creak(d=.3): t = tt(d); return filt(np.sign(np.sin(2 * np.pi * np.cumsum(60 + 90 * t / d) / SR)), [500, 2200], "band") * np.sin(np.pi * t / d)
put(fx, creak(), Q["tight"], .3); put(fx, drum(100, .3), Q["tight"] + .05, .5); put(fx, creak(.25), LN["d2"]["s"] + .1, .2)
for i in range(4): put(fx, filt(R.standard_normal(9000), 2500, "high") * np.exp(-np.arange(9000) / 1800), Q["straw"] + i * .3, .14)
put(fx, noise_sweep(.7, 300, 1800, 1), Q["lit"] - .1, .6)
f0, f1 = Q["lit"] + .2, Q["k1"] - .15; put(fx, fade(crackle(f1 - f0)), f0, .16)
put(fx, drum(66, .9, .6), Q["k1"], .8); put(fx, cym(.9, 5), Q["k1"], .22); put(fx, drum(74, .9, .6), Q["k2"], .9); put(fx, cym(1.0, 5), Q["k2"], .26)
put(fx, fade(crackle(LN["e3"]["s"] - s("fire") + .6, 40)), s("fire") - .1, .3); put(fx, roar(1.3, 82), LN["e1"]["w"][8][1], .42); put(fx, fade(crackle(Q["roll"] + 3 - LN["e3"]["s"], 26)), LN["e3"]["s"], .1)
for i in range(6): put(fx, drum(62, .35, .4), Q["roll"] + .9 + i * .48, .3, -.2)
put(fx, noise_sweep(.3, 900, 3500), Q["bonk"] - .3, .5); put(fx, mo(330), Q["bonk"], 1.0); put(fx, mo(240), Q["bonk"] + .01, 1.0); put(fx, drum(58, .7, 1.0), Q["bonk"], 1.0); put(fx, cym(.7, 6), Q["bonk"], .25)
for i in range(5): put(fx, mo(1500 + 180 * i), Q["bonk"] + .95 + i * .09, .24, -.6 + i * .3); put(fx, mo(1300 + 150 * i), Q["bonk"] + 1.35 + i * .08, .12, -.6 + i * .3)
for i in range(6): bird(Q["bonk"] + 1.2 + i * .42, .7 * np.sin(i * 2))
put(fx, fade(crackle(Q["bolt"] - s("escape") + .8, 40)), s("escape"), .26)
put(fx, cym(.12, 45), Q["snap"], .8); put(fx, drum(150, .2, .6), Q["snap"], .7); put(fx, roar(.8, 90), Q["snap"] + .05, .4); put(fx, wh, Q["bolt"] - .35, .7)
for i in range(int((LN["g2"]["s"] - .35 - Q["bolt"]) / .21)):
    for k in (0, .07): put(fx, drum(88, .16, .5), Q["bolt"] + i * .21 + k, .34, .3)
t = tt(e("escape") - LN["g2"]["s"]); cr = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 27 * t) > 0) * (np.sin(2 * np.pi * 1.3 * t) > .2); put(fx, fade(cr), LN["g2"]["s"], .018, .5)
put(fx, noise_sweep(1.3, 6000, 900, 1), Q["mark"], .16); put(fx, drum(60, 1.0, .4), Q["black"], .7); sparkle(Q["black"] + .05, .16)
for k in ("p1", "p2", "p3"): put(fx, whd, Q[k] - .3, .45); put(fx, drum(80, .4, .4), Q[k], .5)
sparkle(Q["head"] - .85, .18); put(fx, popx(520), LN["k3"]["s"] + .1, .35); put(fx, roar(.6, 70), LN["k3"]["s"] - .35, .2); put(fx, wh, Q["card"] - .3, .5); sparkle(Q["card"], .2)

# ── TRỘN ──
for id, l in LN.items():
    x, _ = sf.read(f"audio/voice/{id}.wav"); i = int(l["s"] * SR); n = min(len(x), N - i); vo[i:i + n] += x[:n]
ir = R.standard_normal((int(.9 * SR), 2)) * np.exp(-np.arange(int(.9 * SR)) / (.2 * SR))[:, None]; ir /= np.sqrt((ir ** 2).sum(0))
mus += .22 * np.stack([fftconvolve(mus[:, c], ir[:, c])[:N] for c in (0, 1)], 1)
en = np.sqrt(np.maximum(0, lfilter([1 - np.exp(-1 / (.09 * SR))], [1, -np.exp(-1 / (.09 * SR))], vo ** 2))); duck = 1 - .58 * np.clip(en / .07, 0, 1)
vs = np.stack([vo, vo], 1) * 1.0 + .035 * np.stack([fftconvolve(vo, ir[:, c])[:N] for c in (0, 1)], 1)
nm = lambda x, r: x * r / (np.sqrt((x ** 2).mean()) + 1e-9)
mix = vs * 1.15 + nm(mus, .075) * duck[:, None] + fx * .42 * (.45 + .55 * duck)[:, None]
sf.write("audio/_pre.wav", np.tanh(mix * .8) / .8 * .8, SR, subtype="FLOAT")
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "audio/_pre.wav", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(r[r.rindex("{"):]); subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "audio/_pre.wav", "-af", f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000", "audio/mix.wav"], check=True); os.remove("audio/_pre.wav")
db = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1); m = en > .03
print("giọng", db(vo[m]), "| nhạc dưới lời", db((nm(mus, .075) * duck[:, None])[m]), "| tiếng động", db((fx * .42)[m]), "| LUFS trước", j["input_i"], "TP", j["input_tp"])

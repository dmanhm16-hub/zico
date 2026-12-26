"""Synthesised SFX + ducked mix. usage: mix.py <project> <bed.wav> <out.wav>   (writes sfx.wav stem + cues.json too)"""
import sys, re, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve, lfilter
P, BED, OUT = sys.argv[1:4]; D = json.load(open(f'{P}/assets/audio/words.json')); S = {s['id']: s for s in D['segs']}; W = D['words']; SR = 48000; N = int(D['duration'] * SR); R = np.random.default_rng(7)
wd = lambda w, k=0: [t for t, x in W if x.strip('.,?').lower() == w][k]
T = lambda d: np.arange(int(d * SR)) / SR
def flt(x, lo=None, hi=None, o=2):
    if lo and hi: s = butter(o, [lo, hi], 'band', fs=SR, output='sos')
    elif lo: s = butter(o, lo, 'high', fs=SR, output='sos')
    else: s = butter(o, hi, 'low', fs=SR, output='sos')
    return sosfilt(s, x)
nz = lambda d: R.standard_normal(int(d * SR))
def sweep(f0, f1, d, c=1): t = T(d); f = f0 * (f1 / f0) ** ((t / d) ** c); return np.sin(2 * np.pi * np.cumsum(f) / SR)
def env(d, a=.004, k=5): t = T(d); return np.minimum(1, t / a) * np.exp(-k * t / d)
def nrm(x): return x / (np.abs(x).max() + 1e-9)
def boom(d=1.3, f=72): return nrm(sweep(f * 1.9, f * .5, d, .35) * env(d, .003, 5) + .5 * flt(nz(d), None, 170) * env(d, .002, 9) + .12 * flt(nz(d), 900, 5000) * env(d, .001, 60))
def whoosh(d=.5, lo=350, hi=3800, pk=.55):
    n = nz(d); t = np.linspace(0, 1, len(n)); e = np.exp(-((t - pk) / .22) ** 2); o = np.zeros_like(n); B = 10
    for i in range(B): c = lo * (hi / lo) ** (i / (B - 1)); o += flt(n, c * .8, min(c * 1.25, 20000)) * np.exp(-((t / pk * (B * .62) - i) / 2.2) ** 2)
    return nrm(o * e)
def ding(f=1568, d=1.0): t = T(d); return nrm(sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-k * t) for r, a, k in ((1, 1, 5), (2.76, .5, 9), (5.4, .25, 16), (1.002, .6, 4.5))) * np.minimum(1, t / .002))
def pop(f=520): return nrm(sweep(f, f * 2.4, .09) * env(.09, .003, 4))
def boing(): d = .55; t = T(d); f = 190 + 130 * np.exp(-3 * t) * np.sin(2 * np.pi * 11 * t) + 160 * t; x = np.cumsum(f) / SR; return nrm((np.sin(2 * np.pi * x) + .4 * np.sin(4 * np.pi * x)) * env(d, .004, 3.5))
def voice(fc, forms, d, br=.05):
    ph = np.cumsum(fc) / SR; s = 2 * (ph % 1) - 1 + br * nz(d)[:len(ph)]; o = np.zeros_like(s); H = 256
    for (fa, bw, g) in forms:
        y = np.zeros(len(s)); z1 = z2 = 0.; r = np.exp(-np.pi * bw / SR); f = np.broadcast_to(fa, (len(s),)); zi = np.zeros(2)
        for i in range(0, len(s), H): a = [1, -2 * r * np.cos(2 * np.pi * f[i] / SR), r * r]; y[i:i + H], zi = lfilter([1 - r], a, s[i:i + H], zi=zi)
        o += g * y
    return nrm(o)
def quack():
    d = .16; t = T(d); f = 330 - 110 * t / d; x = voice(f, [(900, 160, 1), (1750, 220, .8), (2900, 300, .4)], d, .15) * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .04); return nrm(np.concatenate([x, np.zeros(int(.06 * SR)), x * .85]))
def meow(p=1., d=.8, sad=0):
    t = T(d); u = t / d; f = p * (420 + 260 * np.sin(np.pi * np.minimum(1, u * 1.25)) - 170 * u - sad * 120 * u); f *= 1 + .012 * np.sin(2 * np.pi * 6 * t)
    o = np.interp(u, [0, .2, .5, .85, 1], [380, 700, 1000, 620, 380]); g = np.interp(u, [0, .2, .5, .85, 1], [2500, 2200, 1500, 1100, 900]); return nrm(voice(f, [(o, 110, 1), (g, 160, .6), (3400, 300, .2)], d, .04) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .16))
def purr(d): t = T(d); return nrm(flt(nz(d), 45, 420) * (.35 + .65 * np.maximum(0, np.sin(2 * np.pi * 23 * t)) ** 2) * (.6 + .4 * np.sin(2 * np.pi * .8 * t)) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .25))
def snore(): d = 1.1; t = T(d); return nrm(flt(nz(d), 90, 700) * (.3 + .7 * np.maximum(0, np.sin(2 * np.pi * 31 * t))) * np.sin(np.pi * t / d) ** 1.5)
def click(f=2600): return nrm(ding(f, .06) * env(.06, .001, 6) + .3 * flt(nz(.06), 3000, 9000) * env(.06, .001, 14))
def wind(d): t = T(d); a = flt(nz(d), 260, 620); b = flt(nz(d), 700, 1300); m = .5 + .5 * np.sin(2 * np.pi * .33 * t + 1); return nrm((a * (.5 + .5 * m) + .5 * b * m ** 2) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5))
def ice():
    d = .6; o = np.zeros(int(d * SR))
    for i in range(16): j = int(R.random() ** 1.7 * .42 * SR); g = click(2200 + R.random() * 4200); o[j:j + len(g)] += g * R.random()
    return nrm(o + .8 * flt(nz(d), 2500, 9000) * env(d, .001, 22))
def shimmer(d=1.4, up=1):
    o = np.zeros(int((d + .8) * SR)); sc = [1047, 1319, 1568, 1976, 2093, 2637, 3136, 3951]
    for i in range(18): f = sc[int((i if up else 17 - i) / 18 * 8)] * (1 + R.normal() * .003); g = ding(f, .7) * (.4 + .5 * R.random()); j = int(i / 18 * d * .7 * SR); o[j:j + len(g)] += g
    return nrm(o)
def step(): return nrm(flt(nz(.11), 700, 5200) * env(.11, .006, 5) + .9 * sweep(150, 70, .11) * env(.11, .002, 6))
def creak(): d = .75; t = T(d); f = 210 + 170 * (t / d) + 40 * np.sin(2 * np.pi * 5 * t); p = (np.cumsum(f * .22) / SR) % 1; return nrm(flt((p < .08).astype(float) - .08, 300, 3200) * np.sin(np.pi * t / d) ** .6)
def flip(): return nrm(np.concatenate([flt(nz(.05), 1500, 9000) * env(.05, .002, 4) * a for a in (.5, .7, 1)]))
def cheer(d=1.5):
    o = np.zeros(int(d * SR))
    for i in range(12): f0 = 230 + 330 * R.random(); t = T(d); f = f0 * (1 + .25 * np.sin(np.pi * t / d) + .02 * np.sin(2 * np.pi * (5 + R.random() * 2) * t + i)); o += voice(f, [(750 + 250 * R.random(), 140, 1), (1400 + R.random() * 500, 200, .7), (2700, 300, .3)], d, .2) * .3
    return nrm((o + .25 * flt(nz(d), 900, 4500)) * np.minimum(1, T(d) / .12) * np.minimum(1, (d - T(d)) / .6))
def trom(): return np.concatenate([voice(np.full(int(dd * SR), f) * (1 + .02 * np.sin(2 * np.pi * 6 * T(dd)[:int(dd * SR)])), [(520, 120, 1), (1150, 200, .5)], dd) * np.minimum(1, T(dd) / .02) * np.minimum(1, (dd - T(dd)) / .05) for f, dd in ((233, .2), (220, .2), (196, .42))])
sfx = np.zeros((N + SR * 3, 2)); cues = []
def put(name, x, t, g=.5, pan=0.):
    i = max(0, int(t * SR)); x = x[:len(sfx) - i]; a = (pan + 1) * np.pi / 4; sfx[i:i + len(x), 0] += x * g * np.cos(a) * 1.2; sfx[i:i + len(x), 1] += x * g * np.sin(a) * 1.2; cues.append((round(t, 2), name))
s = lambda k: S[k]['s']
e_ = lambda k: S[k]['e']
def W_(k, word, q=0): return [t for t, y in W if S[k]['s'] - .002 <= t <= S[k]['e'] and re.sub(r'[^a-z0-9]', '', y.lower()) == word][q]
ribbit = lambda: nrm(np.concatenate([voice(190 + 150 * T(.1) / .1, [(700, 120, 1), (1500, 200, .7)], .1, .3) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 42 * T(.1)))) * np.hanning(int(.1 * SR)), np.zeros(int(.05 * SR)), voice(230 + 190 * T(.15) / .15, [(820, 120, 1), (1700, 200, .7)], .15, .3) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 42 * T(.15)))) * np.hanning(int(.15 * SR))]))
def loop(name, fn, t0, t1, dt, g):                      # one cue, repeated foley underneath
    k = 0; t = t0
    while t < t1: put(name, fn(k), t, g, .2 * (-1) ** k); t += dt; k += 1
    if k > 1: del cues[-(k - 1):]
def steps(name, k, a, b, dt=.2, g=.28): loop(name, lambda i: step(), a, b, dt, g)
def rumble(d): t = T(d); return nrm(flt(nz(d), 30, 240) * (.6 + .4 * np.sin(2 * np.pi * 7 * t)) * np.minimum(1, t / .15) * np.minimum(1, (d - t) / .12))
def mew(): return meow(1.75, .42)
def unwind(d): t = T(d); return nrm(flt(nz(d), 900, 4200) * (.5 + .5 * np.sin(2 * np.pi * (16 + 14 * t / d) * t)) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .08))
def clang(d=1.5, f=410): t = T(d); return nrm(sum(a * np.sin(2 * np.pi * f * r * t + i) * np.exp(-k * t) for i, (r, a, k) in enumerate(((1, 1, 3.2), (1.52, .8, 4), (2.41, .75, 5), (3.17, .6, 7), (4.36, .5, 9), (6.1, .35, 14)))) + .8 * np.pad(flt(nz(.05), 1500, 9000) * env(.05, .001, 7), (0, len(t) - int(.05 * SR))))
def punch_hit(d=.8, f=98): n = int(d * SR); return nrm(boom(d, f) + .75 * np.pad(flt(nz(.12), 700, 6000) * env(.12, .001, 8), (0, n - int(.12 * SR))))
def rubble(d=1.0):
    o = np.zeros(int(d * SR))
    for i in range(26): j = int(R.random() ** 1.4 * (d - .13) * SR); g = flt(nz(.1), 250 + 900 * R.random(), 2600 + 2500 * R.random()) * env(.1, .002, 6) * (.3 + .7 * R.random()) * (1 - .6 * j / len(o)); o[j:j + len(g)] += g
    return nrm(o + .35 * flt(nz(d), 80, 420) * env(d, .01, 4))
def glass(d=1.1):
    o = np.zeros(int((d + .4) * SR)); n = int(.18 * SR); o[:n] += 1.3 * flt(nz(.18), 1800, 12000)[:n] * env(.18, .001, 6)[:n]
    for i in range(30): j = int(R.random() ** 1.6 * d * SR); g = ding(2400 + 4200 * R.random(), .22) * (.15 + .5 * R.random()); o[j:j + len(g)] += g
    return nrm(o)
def buzz(d, f=205, a=1.): t = T(d); w = f * (1 + .07 * np.sin(2 * np.pi * 3.1 * t) + .05 * np.sin(2 * np.pi * 7.3 * t)); p = np.cumsum(w) / SR; return nrm(flt(2 * (p % 1) - 1, 350, 4200) * (.75 + .25 * np.sin(2 * np.pi * 5 * t)) * np.minimum(1, t / .06) * np.minimum(1, (d - t) / .06))
def stomp(k=1.): return nrm(boom(1.2, 46 * k) + .3 * np.pad(rubble(.5), (0, int(1.2 * SR) - int(.5 * SR))))
def charge(d=.5): t = T(d); return nrm((np.sin(2 * np.pi * np.cumsum(180 * 5 ** (t / d)) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(362 * 5 ** (t / d)) / SR)) * (t / d) ** 1.5 * np.minimum(1, (d - t) / .02))
def thunder(d=1.5): t = T(d); return nrm(flt(nz(d), 30, 420) * (np.exp(-2.4 * t) + .5 * np.exp(-((t - .5) / .2) ** 2)) + .5 * np.pad(flt(nz(.09), 1200, 9000) * env(.09, .001, 6), (0, len(t) - int(.09 * SR))))
def knock(): return nrm(np.sin(2 * np.pi * 620 * T(.07)) * env(.07, .001, 7) + .3 * flt(nz(.07), 900, 4000) * env(.07, .001, 12))
def ouch(d=.5): return nrm(sweep(180, 90, d) * env(d, .02, 2))
def fire(d): t = T(d); return nrm((flt(nz(d), 250, 2600) * (.6 + .4 * np.sin(2 * np.pi * 9 * t + 2 * np.sin(23 * t))) + .5 * flt(nz(d), 60, 260)) * np.minimum(1, t / .1) * np.minimum(1, (d - t) / .1))
def fizzle(d=.7): t = T(d); return nrm(flt(nz(d), 2200, 9000) * np.exp(-4 * t / d) + .7 * sweep(700, 110, d) * env(d, .01, 3))
def splat(d=.6): return nrm(boom(d, 105) + .8 * np.pad(flt(nz(.3), 300, 2600) * env(.3, .004, 6), (0, int(d * SR) - int(.3 * SR))))
def squeak(d=.22, up=1): t = T(d); return nrm(sweep(700, 1050 if up else 560, d) * (.6 + .4 * np.sin(2 * np.pi * 38 * t)) * env(d, .02, 2))
def slide(f0, f1, d): t = T(d); return nrm(sweep(f0, f1, d) * (1 + .2 * np.sin(2 * np.pi * 7 * t)) * env(d, .03, 1.2))
def tick(k): return nrm(click(1500 if k % 2 else 2100))
def zip_(d=.3, r=0): x = nrm(sweep(260, 1500, d) * env(d, .05, 1.4) + .8 * whoosh(d, 600, 6000)); return x[::-1] if r else x
def horn(d=.45): return nrm(sum(voice(np.full(int(d * SR), f), [(700, 160, 1), (1500, 220, .6)], d, .02) for f in (392, 494)) * np.minimum(1, T(d) / .02) * np.minimum(1, (d - T(d)) / .08))
def siren(d): t = T(d); f = 520 + 260 * np.sin(2 * np.pi * .8 * t - 1.5); return nrm(voice(f, [(900, 200, 1), (1800, 300, .5)], d, .02) * np.minimum(1, t / .2) * np.minimum(1, (d - t) / .3))
def firework(d=1.4): o = nrm(boom(d, 95)); c = np.zeros_like(o); [c.__setitem__(slice(q, q + 480), c[q:q + 480] + flt(nz(.01), 2500, 11000)[:480] * R.random()) for q in (int((.12 + R.random() * .8) * SR) for _ in range(46))]; return nrm(o + .5 * nrm(c))
def swell(d): t = T(d); return nrm(flt(nz(d), 60, 900) * (t / d) ** 2.2 + .5 * sweep(48, 130, d) * (t / d) ** 2)
def ghost(d=.6, f=420): t = T(d); return nrm(voice(f * (1 + .25 * np.sin(np.pi * t / d) + .03 * np.sin(2 * np.pi * 7 * t)), [(480, 120, 1), (900, 200, .5)], d, .25) * np.sin(np.pi * t / d) ** .7)
def slither(d): t = T(d); return nrm(flt(nz(d), 500, 2600) * (.3 + .7 * np.maximum(0, np.sin(2 * np.pi * 5 * t))) * np.sin(np.pi * t / d) ** .5)
def growl(d, f=62): t = T(d); return nrm(voice(f * (1 + .1 * np.sin(2 * np.pi * 2.3 * t)) * np.ones(len(t)), [(260, 120, 1), (520, 160, .8), (1100, 300, .3)], d, .5) * (.55 + .45 * np.sin(2 * np.pi * 26 * t)) * np.minimum(1, t / .08) * np.minimum(1, (d - t) / .2))
def slam(): return nrm(boom(.6, 105) + .8 * np.pad(knock(), (0, int(.6 * SR) - int(.07 * SR))) + .4 * np.pad(flt(nz(.12), 500, 5000) * env(.12, .001, 8), (0, int(.6 * SR) - int(.12 * SR))))
def flap(): return nrm(whoosh(.34, 90, 1100, .4) + .5 * boom(.34, 60))
def rain(d): t = T(d); return nrm((flt(nz(d), 1400, 9000) * .6 + flt(nz(d), 300, 900) * .5) * np.minimum(1, t / .12) * np.minimum(1, (d - t) / .12))
def crunch(): return nrm(np.pad(rubble(.32), (0, int(.4 * SR) - int(.32 * SR))) + .8 * boom(.4, 88))
def splice(a, b, k=.5): n = max(len(a), len(b)); return nrm(np.pad(a, (0, n - len(a))) + k * np.pad(b, (0, n - len(b))))
def cow(d=.9): t = T(d); u = t / d; return nrm(voice(165 * (1 + .14 * np.sin(np.pi * u) - .1 * u), [(np.interp(u, [0, .25, 1], [260, 560, 420]), 110, 1), (np.interp(u, [0, .25, 1], [800, 1250, 950]), 180, .5)], d, .08) * np.minimum(1, t / .12) * np.minimum(1, (d - t) / .25))
def bark(d=.55): t = T(d); one = lambda q, f: voice(f * (1.5 - .8 * T(q) / q), [(420, 150, 1), (980, 220, .8), (2100, 300, .3)], q, .5) * env(q, .008, 4); a = one(.26, 92); return nrm(np.pad(a, (0, len(t) - len(a))) + np.pad(one(.26, 84), (len(t) - int(.26 * SR), 0))) + 0
def chirp(): return nrm(np.concatenate([sweep(2600, 3600, .09) * env(.09, .01, 2), np.zeros(int(.07 * SR)), sweep(3000, 2300, .12) * env(.12, .01, 2)]))
def float_(d, f0=240, f1=620): t = T(d); return nrm((sweep(f0, f1, d) + .5 * sweep(f0 * 1.5, f1 * 1.5, d)) * (1 + .3 * np.sin(2 * np.pi * 6 * t)) * np.sin(np.pi * t / d) ** .7)      # gravity letting go
def rope_(d): t = T(d); p = (np.cumsum(95 + 260 * (t / d) ** 2) / SR) % 1; return nrm(flt((p < .1).astype(float) - .1, 250, 2600) * (.4 + .6 * t / d) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .03))
def bonk(f=310): d = .9; t = T(d); return nrm(boom(d, 88) + .7 * sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-k * t) for r, a, k in ((1, 1, 7), (2.32, .8, 8), (4.25, .5, 11), (6.63, .3, 15))))
def gring(f=1250, d=1.6): t = T(d); return nrm(sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-k * t) for r, a, k in ((1, 1, 2.6), (1.004, .7, 2.4), (2.71, .5, 5), (5.15, .3, 9))) * np.minimum(1, t / .004))
def tinkle(d=1.6, up=1): t = T(d); return shimmer(d, up)
def drop(): return nrm(sweep(380, 900, .12) * env(.12, .004, 3) + .4 * sweep(620, 1300, .12) * env(.12, .02, 4))
tw = lambda k: s(k)
def notes(fs, d=.16): return nrm(sum(np.pad(np.pad(sum(a * np.sin(2 * np.pi * f * r * T(1.1)) * np.exp(-k * T(1.1)) for r, a, k in ((1, 1, 4), (2, .5, 6), (3, .25, 9), (4.02, .12, 12))) * np.minimum(1, T(1.1) / .003), (int(i * d * SR), 0)), (0, int((len(fs) - i) * d * SR)))[:int((1.1 + len(fs) * d) * SR)] for i, f in enumerate(fs)))      # a small piano
def crash_piano(d=1.5): t = T(d); return nrm(sum(np.sin(2 * np.pi * f * t + i) * np.exp(-(2.2 + .3 * i) * t) for i, f in enumerate((55, 98, 117, 139, 208, 233, 311, 370, 466, 554, 740, 987))) * np.minimum(1, t / .002) + .6 * flt(nz(d), 500, 6000) * env(d, .001, 16))
def elephant(d=.7): t = T(d); u = t / d; return nrm(np.tanh(2 * voice(310 * (1 + .55 * np.sin(np.pi * np.minimum(1, u * 1.2)) ** .7 + .03 * np.sin(2 * np.pi * 27 * t)), [(850, 200, 1), (1700, 260, .9), (2900, 400, .6)], d, .25)) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .2))
def hey(k): d = .16; t = T(d); return nrm(voice((430 + 60 * (k % 5)) * (1 + .25 * np.sin(np.pi * t / d)), [(700, 140, 1), (2100, 220, .7)], d, .08) * np.hanning(len(t)))
def notes(fs, d=.16):                                      # a small piano; whole samples, so every spacing works
    t = T(1.1); o = np.zeros(int((1.1 + len(fs) * d) * SR) + 8)
    for i, f in enumerate(fs): c = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-k * t) for r, a, k in ((1, 1, 4), (2, .5, 6), (3, .25, 9), (4.02, .12, 12))) * np.minimum(1, t / .003); j = int(i * d * SR); o[j:j + len(c)] += c
    return nrm(o)
def snare(d=.16): return nrm(flt(nz(d), 1200, 8000) * env(d, .001, 7) + .8 * sweep(260, 170, d) * env(d, .001, 7))
def march(d, bpm=204., roll=1):                          # little toy drums: boom, tap-tap
    n = int(d * SR); x = np.zeros(n); q = 60 / bpm
    for i in range(int(d / q) + 1):
        for off, c, g in ((0, boom(.3, 82) if i % 2 == 0 else snare(), .9 if i % 2 == 0 else .7),) + (((q / 2, snare(.1), .4), (q * .75, snare(.08), .3)) if roll and i % 2 else ()):
            j = int((i * q + off) * SR)
            if j < n: x[j:j + len(c)] += g * c[:n - j]
    return nrm(x * np.minimum(1, (d - T(d)) / .12))
def feet(d, r=9., f=1.): return nrm(sum(np.pad(step(), (int(t * SR), 0))[:int(d * SR)] if len(np.pad(step(), (int(t * SR), 0))) >= int(d * SR) else np.pad(np.pad(step(), (int(t * SR), 0)), (0, int(d * SR) - int(t * SR) - len(step()))) for t in np.arange(0, d - .02, 1 / r) + .012 * np.sin(np.arange(len(np.arange(0, d - .02, 1 / r))) * 7)))
def wave(d): return nrm(flt(nz(d), 200, 2600) * (.35 + .65 * np.sin(np.pi * T(d) / d) ** 2) * np.minimum(1, T(d) / .15) * np.minimum(1, (d - T(d)) / .25))
def rusty(): return nrm(squeak(.12) + .4 * squeak(.12, 0))
# act 1: they walk home
put('rain', rain(1.8), .0, .2); put('little feet', feet(1.7, 7), .02, .26); h = W_('hook', 'home'); put('HOME boom', splice(punch_hit(1.4, 52), gring(660, 1.4), .5), h - .02, .56); put('puddle', splat(.3), .5, .14, .3)
steps('one walk', 0, s('years') + .02, W_('years', 'years') + .1, .29, .2); put('leaves', wind(.5), W_('years', 'some', 1) - .04, .14); put('snow', wind(.5), W_('years', 'thirty') - .04, .2); h = W_('years', 'thirty'); put('THIRTY boom', splice(boom(1.1, 62), clang(1.1, 300), .4), h - .02, .48); put('years go by', whoosh(.7, 300, 4800), W_('years', 'years') - .04, .16)
put('choo choo', nrm(np.concatenate([horn(.22), np.zeros(int(.06 * SR)), horn(.34)])), s('guy') + .02, .13, .4); loop('train wheels', lambda k: nrm(np.concatenate([click(1500), np.zeros(int(.05 * SR)), click(1300)])), s('guy') + .1, s('friends') - .1, .21, .12); put('snore', snore(), s('guy') + .1, .12, -.3); h = W_('guy', 'train'); put('train bell', ding(1568, .6), h + .3, .16)
put('more wheels', feet(.6, 12), s('friends') + .05, .16); h = W_('friends', 'friends'); put('FRIENDS boom', splice(punch_hit(1.2, 58), notes([523, 659, 784, 1047], .05), .7), h - .02, .56); put('bed springs', boing(), h + .3, .18)
# act 2: everybody lost something
put('rain on the umbrella', rain(1.7), s('nico') - .02, .13); steps('steps', 0, s('nico') + .05, s('nico') + 1.6, .37, .13); put('hello pop', pop(420), W_('nico', 'nico') - .03, .2); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .42, -.3)
put('tea', nrm(flt(nz(1.2), 500, 2600) * (.6 + .4 * np.sin(2 * np.pi * 9 * T(1.2)))), s('gran') + .5, .07); put('cup', glass(.3), W_('gran', 'back') + .1, .08); h = W_('gran', 'mad'); put('MAD boom', splice(punch_hit(1.1, 62), growl(.5), .4), h - .02, .52); put('steam from the ears', fizzle(.6), h + .22, .2)
put('taken', whoosh(.3, 400, 4000), W_('teacher', 'takes') - .1, .2); put('crate', slam(), W_('teacher', 'away') + .05, .2); loop('they arrive', lambda k: pop(300 + 45 * k), W_('teacher', 'they'), W_('teacher', 'to'), .06, .13); h = W_('teacher', 'school'); put('SCHOOL boom', splice(boom(1.0, 68), ding(988, .8), .5), h - .02, .48); put('school bell', nrm(np.concatenate([ding(1319, .09)] * 6)), h + .3, .1)
put('microphone', squeak(.3), s('mayor') + .02, .1); put('fist on the desk', slam(), W_('mayor', 'never') - .02, .28); put('a cough', nrm(ouch(.18)), W_('mayor', 'toy') + .34, .12)
put('gallop', feet(.5, 11), s('unicorn') - .02, .22); h = W_('unicorn', 'unicorn'); put('UNICORN boom', splice(boom(1.1, 66), shimmer(1.2), .8), h - .02, .5); loop('knock knock', lambda k: knock(), W_('unicorn', 'knocked') + .02, W_('unicorn', 'knocked') + .42, .15, .34)
# act 3: ten thousand toys
put('hard rain', rain(1.9), s('drums') - .02, .19); put('thunder', thunder(1.4), W_('drums', 'hard') - .02, .3); h = W_('drums', 'drums'); put('drums far away', march(.8), W_('drums', 'heard') - .1, .16); put('DRUMS boom', splice(punch_hit(1.0, 60), snare(), .6), h - .02, .5); put('the glass hears it', gring(1760, .6), h + .3, .12)
put('the march', march(1.75), s('army') - .06, .32); put('ten thousand feet', feet(1.7, 21), s('army') - .02, .3); put('rain on tin', rain(1.7), s('army'), .12); h = W_('army', 'ten'); put('TEN boom', splice(boom(1.5, 48), stomp(), .5), h - .02, .54)
put('the march goes on', march(1.6), s('past') - .06, .24); put('feet go past', feet(1.5, 17), s('past') - .02, .22, -.3); put('window', creak(), W_('past', 'every') - .1, .1, .4)
put('the last steps', march(.45, roll=0), s('mine') - .06, .3); h = W_('mine', 'stopped'); put('all stop at once', slam(), h - .02, .34); h = W_('mine', 'mine'); put('riser', swell(.34), h - .36, .2); put('MINE boom', splice(punch_hit(1.6, 46), gring(440, 1.6), .5), h - .02, .6)
put('door', creak(), s('never') - .12, .22); put('quiet rain', rain(1.0), s('never'), .07); h = W_('never', 'never'); put('NEVER thud', boom(.8, 78), h - .02, .38)
put('tin steps', nrm(np.concatenate([np.concatenate([click(1900), np.zeros(int(.17 * SR))]) for _ in range(2)])), s('soldier') + .02, .2); put('salute', splice(clang(.6, 720), snare(), .5), W_('soldier', 'saluted') + .1, .22); put('heels', click(1300), W_('soldier', 'saluted') + .42, .24); put('hm', notes([392, 330], .13), W_('soldier', 'me') + .1, .17)
put('riser 2', swell(.3), W_('to', 'waffles') - .31, .24); h = W_('to', 'waffles'); put('WAFFLES boom', splice(punch_hit(1.6, 46), notes([262, 392, 523], .06), .6), h - .02, .62); put('ten thousand bows', nrm(whoosh(.7, 160, 2400, .35)), h + .34, .24)
# act 4: the tag
put('one drop', drop(), s('tag') + .06, .2); put('tiny tag', splice(flip(), ding(2093, .4), .4), W_('tag', 'tiny') + .28, .18); put('heart', boom(.3, 58), W_('tag', 'tag') + .1, .3); h = W_('tag', 'nico'); put('NICO boom', splice(punch_hit(1.5, 48), glass(.8), .15), h - .02, .58); put('heart 2', boom(.3, 58), h + .3, .26)
put('waves', wave(2.4), s('beach') - .06, .2); put('music box', notes([784, 988, 1175, 988, 784, 659], .18), s('beach') + .1, .13); put('gulls', chirp(), W_('beach', 'beach') + .1, .08, -.5); put('he drifts away', slide(520, 240, .6), W_('beach', 'lost') + .1, .13); put('small cry', mew(), W_('beach', 'three') + .1, .12, -.2)
put('big wave', splice(wave(.6), splat(.5), .6), s('walked') - .02, .3); put('thunder far', thunder(.8), s('walked') + .05, .16); loop('hop hop', lambda k: splice(squeak(.12), step(), .7), s('walked') + .56, s('walked') + .95, .24, .24); put('snow storm', wind(.75), W_('walked', 'he', 2) - .04, .26); steps('snow steps', 0, W_('walked', 'he', 2), S['walked']['e'], .15, .16)
steps('up to the door', 0, s('real') + .02, W_('real', 'found') + .1, .28, .18); put('one knock', knock(), W_('real', 'door') + .08, .34); put('swell', swell(.5), W_('real', 'real') - .52, .26); h = W_('real', 'real'); put('REAL boom', splice(punch_hit(1.6, 50), shimmer(1.6), .7), h - .02, .56); put('first ribbit', ribbit(), h + .36, .42)
# act 5: how
loop('heads shake', lambda k: rusty(), W_('how', 'did') + .02, W_('how', 'back'), .13, .11); h = W_('how', 'how'); put('HOW boom', splice(boom(.9, 66), pop(330), .5), h - .02, .46); put('heads tilt', splice(squeak(.2), creak(), .5), h + .2, .14)
put('soft step', step(), W_('hug', 'showed') - .02, .14); h = W_('hug', 'hugged'); put('HUGGED boom', splice(boom(1.2, 60), gring(784, 1.4), .7), h - .02, .46); put('squeeze', squeak(.18), h + .28, .16); put('warm chord', notes([523, 659, 784, 1047], .07), h + .34, .18)
for q, w_ in enumerate(('one', 'one', 'every', 'town')): put(f'door opens {q + 1}', splice(creak(), knock(), .5), W_('doors', w_, 1 if q == 1 else 0) - .02, .19, (-.5, -.2, .2, .5)[q])
put('oh!', cheer(.9), W_('doors', 'opened') + .16, .2); put('bells of light', notes([659, 784, 988, 1175], .1), W_('doors', 'opened') + .3, .14)
put('lamp hum', nrm(buzz(1.3, 120)), s('bear') + .02, .03); put('low notes', notes([330, 294, 262, 220], .27), W_('bear', 'no') - .05, .15); put('last drops', drop(), W_('bear', 'left') + .3, .15, .4); put('two hops', splice(step(), drop(), .6), W_('bear', 'lives'), .22, -.4); put('one more hop', splice(step(), drop(), .6), W_('bear', 'far'), .24, -.2)
put('morning birds', nrm(np.concatenate([chirp(), np.zeros(int(.3 * SR)), chirp()])), s('sandwich') + .02, .1, .5); steps('the road', 0, s('sandwich') + .05, S['sandwich']['e'], .33, .16); h = W_('sandwich', 'sandwiches'); put('SANDWICHES boom', splice(boom(.9, 70), boing(), .6), h - .02, .44); put('ta-da', notes([784, 988, 1175], .06), h + .3, .18); put('yes ribbit', ribbit(), h + .42, .26, -.3)
# act 6: your door
h = W_('you', 'you'); put('YOU boom', boom(.9, 66), h - .02, .38); put('hm?', notes([392, 494], .12), W_('you', 'lose') + .1, .17)
for q in (0, .18, .35): put(f'knock {q}', splice(knock(), boom(.25, 88), .7), s('door') - .02 + q, .46)
put('rain outside', rain(1.3), s('door'), .08); h = W_('door', 'door'); put('DOOR boom', splice(punch_hit(1.2, 48), knock(), .5), h - .02, .56); put('handle', creak(), h + .1, .2)
put('it opens', nrm(creak()), s('loop') - .04, .22); put('drums at the door', march(.85), s('loop') + .03, .2)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('nico', 'gran', 'mayor', 'soldier', 'tag', 'doors', 'sandwich', 'you'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
sfx = sfx[:N]
# --- room reverb on sfx
ir = np.stack([R.standard_normal(int(.7 * SR)) * np.exp(-T(.7) * 9) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); wet = np.stack([fftconvolve(flt(sfx[:, c], 250), ir[:, c])[:N] for c in range(2)], 1); sfx = sfx + .16 * wet
# --- voice chain
vo, r = sf.read(f'{P}/assets/audio/vo.wav'); vo = resample_poly(vo, SR // r, 1)[:N]; vo = np.pad(vo, (0, N - len(vo))); vo = flt(vo, 75) + .22 * flt(vo, 2500, 6000) - .12 * flt(vo, 180, 420)
def follow(x, a, rel):
    H = 48; e = np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x), H)) / H); o = np.zeros_like(e); y = 0; ca, cr = np.exp(-H / SR / a), np.exp(-H / SR / rel)
    for i, v in enumerate(e): c = ca if v > y else cr; y = c * y + (1 - c) * v; o[i] = y
    return np.interp(np.arange(len(x)), np.arange(len(e)) * H, o)
e = follow(vo, .004, .09); gdb = np.minimum(0, -(20 * np.log10(e + 1e-6) + 24) * (1 - 1 / 2.0)); vo = vo * 10 ** (np.maximum(gdb, -9) / 20); vo = vo / np.sqrt((vo[np.abs(vo) > .01] ** 2).mean()) * .15
# --- bed + ducking + dramatic dips
bed, r = sf.read(BED); bed = bed[:N]; bed = np.pad(bed, ((0, N - len(bed)), (0, 0))); bed = bed / np.sqrt((bed ** 2).mean()) * .062
act = follow(vo, .03, .22); act = np.clip(act / .09, 0, 1); g = 1 - .52 * act; tt = np.arange(N) / SR
for a, b in ((W_('hook', 'home') - 0.12, W_('hook', 'home') - .03), (W_('years', 'thirty') - 0.12, W_('years', 'thirty') - .03), (W_('friends', 'friends') - 0.12, W_('friends', 'friends') - .03), (W_('gran', 'mad') - 0.12, W_('gran', 'mad') - .03), (W_('unicorn', 'unicorn') - 0.12, W_('unicorn', 'unicorn') - .03), (W_('drums', 'drums') - 0.12, W_('drums', 'drums') - .03), (W_('mine', 'mine') - 0.16, W_('mine', 'mine') - .03), (W_('to', 'waffles') - 0.16, W_('to', 'waffles') - .03), (W_('tag', 'nico') - 0.14, W_('tag', 'nico') - .03), (W_('real', 'real') - 0.16, W_('real', 'real') - .03), (W_('how', 'how') - 0.12, W_('how', 'how') - .03), (W_('door', 'door') - 0.14, W_('door', 'door') - .03), (e_('door') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (W_('hook', 'home'), 1.06), (s('years'), 0.96), (W_('friends', 'friends') - .03, 0.92), (W_('friends', 'friends'), 1.08), (s('nico'), 0.98), (W_('gran', 'mad'), 1.08), (s('teacher'), 0.96), (s('mayor'), 0.94), (W_('unicorn', 'unicorn'), 1.08), (s('drums'), 0.84), (W_('drums', 'drums'), 1.0), (s('army'), 1.1), (s('past'), 1.04), (s('mine'), 0.88), (W_('mine', 'mine'), 1.1), (s('never'), 0.92), (s('soldier'), 0.84), (W_('to', 'waffles') - .03, 0.8), (W_('to', 'waffles'), 1.12), (s('tag'), 0.8), (W_('tag', 'nico'), 1.08), (s('beach'), 0.82), (s('walked'), 1.0), (s('real'), 0.84), (W_('real', 'real'), 1.12), (s('how'), 0.96), (s('hug'), 0.9), (s('doors'), 1.0), (s('bear'), 0.78), (s('sandwich'), 0.94), (W_('sandwich', 'sandwiches'), 1.06), (s('you'), 0.96), (s('door'), 0.86), (W_('door', 'door'), 1.12), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
mix = bed + sfx * (1 - .25 * act)[:, None] * .58 + vo[:, None]
f = int(.02 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]
import pyloudnorm as pl
m = pl.Meter(SR); x = mix
for _ in range(4):                                   # loudness -> lookahead limiter, repeat
    x = x * 10 ** ((-14.1 - m.integrated_loudness(x)) / 20); pk = np.abs(x).max(1); L = 240; from scipy.ndimage import maximum_filter1d, uniform_filter1d
    gr = np.minimum(1, .80 / np.maximum(maximum_filter1d(pk, 2 * L + 1), 1e-9)); x = x * uniform_filter1d(gr, L)[:, None]
sf.write(OUT, x, SR, subtype='PCM_16'); sf.write(OUT.replace('mix', 'sfx'), sfx * .58, SR, subtype='PCM_16')
json.dump(sorted(cues), open(f'{P}/assets/audio/cues.json', 'w'), indent=0)
rms = np.sqrt(np.add.reduceat((x.mean(1)) ** 2, np.arange(0, N, 2400)) / 2400); db = 20 * np.log10(rms + 1e-9); print(f'LUFS {m.integrated_loudness(x):.2f} peak {20*np.log10(np.abs(x).max()):.2f} RMS {20*np.log10(np.sqrt((x**2).mean())):.1f} P10 {np.percentile(db,10):.1f} DR {np.percentile(db,95)-np.percentile(db,10):.1f} cues {len(cues)} booms {sum("boom" in c[1].lower() or "hit" in c[1] or "slam" in c[1] for c in cues)}')

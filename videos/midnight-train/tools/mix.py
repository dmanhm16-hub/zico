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
def giant(k=1.): return nrm(splice(boom(.7, 44 * k), crunch(), .5))
def train(d, r=5.):
    n = int(d * SR); x = np.zeros(n)
    for i in range(int(d * r)):
        c = nrm(flt(nz(.16), 160, 1800) * env(.16, .01, 6)) * (1. if i % 2 == 0 else .55); j = int(i / r * SR); x[j:j + len(c)] += c[:max(0, n - j)]
    return nrm(x * np.minimum(1, T(d) / .05) * np.minimum(1, (d - T(d)) / .1))
def whistle(d, k=1.):                                      # a steam whistle: three pipes and a lot of air
    t = T(d); b = 1 - .06 * np.exp(-t * 14); x = sum(a * np.sin(2 * np.pi * np.cumsum(f * k * b * (1 + .004 * np.sin(2 * np.pi * 6 * t))) / SR) for f, a in ((622, 1), (740, .8), (932, .6), (1245, .25)))
    return nrm((x * .5 + .5 * flt(nz(d), 700, 5000)) * np.minimum(1, t / .05) * np.minimum(1, (d - t) / .12))
def steam(d): return nrm(flt(nz(d), 900, 7000) * env(d, .02, 3.2 / d))
def rails(d): 
    n = int(d * SR); x = np.zeros(n + SR)
    for i in range(int(d / .34) + 1):
        for q, a in ((0, 1), (.09, .7)): c = nrm(click(420) + 0) * a; j = int((i * .34 + q) * SR); x[j:j + len(c)] += c[:max(0, len(x) - j)]
    return nrm(x[:n])
# act 1: the train and its passengers
put('whistle', whistle(1.0), .0, .22, -.2); put('train rolls in', train(1.5, 6), .0, .3); put('brakes', squeak(.5), .75, .07, .2); h = W_('hook', 'future'); put('doors', splice(whoosh(.4, 300, 3000), clang(.4, 700), .3), h - .14, .26); put('FUTURE boom', splice(punch_hit(1.4, 48), shimmer(1.2), .5), h - .02, .56); put('steam', steam(.9), h + .1, .16)
put('clock', click(1800), s('minute') + .02, .2); loop('tick', lambda k: click(1500 if k % 2 else 1900), s('minute') + .2, S['minute']['e'], .1, .24); put('ding', ding(1568, .7), W_('minute', 'minute') - .02, .2); put('poke', pop(520), W_('minute', 'then') + .1, .18)
put('door 2', splice(whoosh(.35, 300, 3000), clang(.3, 760), .3), s('guy') + .1, .18); put('snore', snore(), s('guy') + .35, .15, -.3); h = W_('guy', 'asleep'); put('ASLEEP boom', splice(punch_hit(1.0, 58), crunch(), .5), h - .02, .52); put('snore 2', snore(), h + .3, .22, -.3)
put('ticket', flip(), s('nico') + .04, .2); put('hello pop', pop(420), W_('nico', 'nico') - .03, .22); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .42, -.3)
# act 2: everybody meets themselves
loop('ladles', lambda k: clang(.25, 900 + 120 * (k % 3)), W_('gran', 'they') - .02, S['gran']['e'], .12, .15); h = W_('gran', 'soup'); put('SOUP boom', splice(boom(.9, 66), splat(.5), .6), h - .02, .46); put('soup drops', drop(), h + .3, .2, .3)
put('paper pile', flip(), s('teacher') + .1, .18); put('riser', swell(.3), W_('teacher', 'test') - .32, .2); h = W_('teacher', 'cancel'); put('yell hit', splice(slam(), pop(260), .4), h - .02, .28); h = W_('teacher', 'test'); put('TEST boom', splice(punch_hit(1.2, 50), whoosh(.7, 300, 5200, .3), .5), h - .02, .56); loop('paper rain', lambda k: flip(), h + .1, h + .5, .13, .1)
put('strain', creak(), W_('baker', 'he') - .02, .2); put('metal', clang(.6, 300), W_('baker', 'he') + .1, .14); h = W_('baker', 'muscles'); put('MUSCLES boom', splice(punch_hit(1.3, 48), clang(.9, 220), .4), h - .02, .56); put('wow', cheer(.6), h + .16, .15)
put('ta-da', notes([523, 659, 784], .07), s('mayor') + .05, .15); put('it falls', slide(900, 220, .5), W_('mayor', 'statue') - .5, .14); h = W_('mayor', 'statue'); put('STATUE boom', splice(giant(.9), clang(1.0, 180), .4), h - .02, .62); put('dove', chirp(), h + .32, .2, .3)
put('wood sign', knock(), s('rule') + .02, .26); h = W_('rule', 'never'); put('NEVER hit', splice(boom(.9, 58), gring(392, 1.0), .4), h - .02, .4); h = W_('rule', 'driver'); put('DRIVER boom', splice(punch_hit(1.4, 44), growl(.8, 52), .4), h - .02, .54); put('steam 2', steam(.7), h + .18, .14)
# act 3: nobody comes
put('night wind', wind(1.4), s('wait') - .02, .13); steps('steps', 0, s('wait') + .05, s('wait') + .9, .3, .13); put('doors 3', splice(whoosh(.35, 300, 3000), clang(.4, 700), .3), W_('empty', 'opened') - .1, .24); h = W_('empty', 'nobody'); put('NOBODY thud', boom(1.0, 70), h - .02, .44); put('a leaf', wind(.6), h + .1, .12)
put('night 1', splice(boom(.6, 82), flip(), .5), s('nights') - .02, .3); put('night 2', splice(boom(.7, 72), gring(1320, .5), .4), W_('nights', 'a') - .04, .36); h = W_('nights', 'nobody'); put('NOBODY boom', splice(boom(1.3, 54), notes([330, 262], .2), .4), h - .02, .48)
loop('whispers', lambda k: nrm(flt(nz(.12), 2500, 7000) * env(.12, .02, 5)), s('said') + .02, W_('said', 'maybe') - .02, .1, .1); h = W_('said', 'no'); put('NO thud', splice(boom(1.2, 56), notes([349, 294], .2), .4), h - .02, .44); put('sad notes', notes([392, 330, 294], .24), h + .2, .12)
put('ribbit 2', ribbit(), s('waved') + .04, .34, -.3); put('little wave', notes([988, 1175], .1), W_('waved', 'waved') - .02, .13); h = W_('waved', 'front'); put('low hm', boom(1.0, 60), h - .02, .34); put('steam 3', steam(.6), h + .1, .14)
# act 4: he breaks the rule
put('storm wind', wind(1.6), s('last') - .06, .2); put('far whistle', whistle(1.0, .84), s('last') + .02, .15, -.5); put('train 2', train(1.6, 5), s('last'), .16, -.4)
put('train 3', train(1.5, 8), s('ran') - .04, .26, .3); steps('run', 0, s('ran') - .02, W_('ran', 'jumped') - .02, .11, .32); put('riser 2', swell(.3), W_('ran', 'jumped') - .32, .24); h = W_('ran', 'jumped'); put('JUMPED boom', splice(punch_hit(1.1, 54), whoosh(.6, 200, 3000, .3), .5), h - .02, .54)
put('up up up', slide(160, 760, .9), s('flew') + .02, .15); put('lift', rumble(.9), s('flew') - .02, .3); h = W_('flew', 'clouds'); put('CLOUDS boom', splice(punch_hit(1.5, 46), notes([392, 523, 659, 784, 1047], .06), .55), h - .02, .58); put('sky shimmer', shimmer(1.5), W_('flew', 'over') - .02, .16);
put('rails', rails(2.2), s('wagon') - .02, .1); put('door slides', creak(), s('wagon') + .02, .18); put('snore 3', snore(), s('wagon') + .5, .13, -.4); put('snore 4', snore(), s('wagon') + 1.3, .12, .4); h = W_('wagon', 'tomorrow'); put('TOMORROW boom', splice(boom(1.1, 58), notes([523, 494, 392], .16), .5), h - .02, .38)
steps('steps 2', 0, s('door') - .02, s('door') + .55, .28, .16); h = W_('door', 'name'); put('NAME boom', splice(punch_hit(1.4, 46), gring(660, 1.3), .5), h + .02, .42); put('fire', fizzle(.7), h + .1, .14)
put('door wheel', squeak(.25), s('driver') - .04, .12); put('fire 2', nrm(rumble(1.5) * .6 + .4 * fizzle(1.5)), s('driver') - .02, .16); put('riser 3', swell(.36), W_('driver', 'me') - .38, .3); h = W_('driver', 'me'); put('ME boom', splice(punch_hit(1.7, 42), notes([392, 523, 659, 784], .05), .5), h - .02, .64); put('warm', shimmer(1.2), h + .14, .16)
# act 5: somebody has to drive
put('fire 3', fizzle(1.3), s('stay') - .02, .08); put('soft notes', notes([523, 494, 392, 330], .26), s('stay') + .1, .13); h = W_('stay', 'somebody'); put('SOMEBODY hit', boom(.9, 64), h - .02, .36); put('lever', splice(clang(.3, 500), click(900), .5), W_('stay', 'drive') - .02, .24)
put('over the town', train(1.9, 6), s('bring') - .04, .16); h = W_('bring', 'everybody'); put('EVERYBODY boom', splice(boom(1.1, 58), notes([392, 523, 659, 784], .06), .6), h - .02, .48); put('whistle 2', whistle(.7), h + .3, .1, .4); put('cheer 2', cheer(.9), W_('bring', 'every') - .02, .18); put('gold dust', tinkle(1.2, 0), h + .2, .12)
h = W_('looked', 'never'); put('NEVER thud', splice(boom(1.4, 50), notes([349, 294, 262], .2), .5), h - .02, .48); put('quiet wind', wind(1.0), h, .13); put('ribbit 3', ribbit(), s('looked') + .3, .2, .3)
put('old ribbit', nrm(np.interp(np.arange(0, len(ribbit()) , .72), np.arange(len(ribbit())), ribbit())), s('frog') + .5, .4, .3); h = W_('frog', 'beard'); put('BEARD boom', splice(boom(1.0, 62), boing(), .4), h - .02, .46); put('ribbit!', ribbit(), h + .22, .42, -.3)
put('hat on', splice(slam(), pop(300), .5), W_('hat', 'hat') - .02, .3); h = W_('hat', 'big'); put('hat drops', bonk(260), h - .02, .34); h = W_('hat', 'yet'); put('YET boom', splice(boom(1.2, 56), notes([392, 494, 587], .14), .6), h - .02, .4)
put('rope', creak(), s('pull') + .06, .2); h = W_('pull', 'whistle'); put('WHISTLE', whistle(1.5), h - .04, .3); put('WHISTLE boom', splice(punch_hit(1.4, 48), shimmer(1.4), .5), h - .02, .52); put('star', notes([523, 659, 784, 1047, 1319], .06), h + .1, .2)
put('train leaves', train(1.9, 4), s('now') - .02, .18, .3); put('wave', pop(480), s('now') + .4, .15); h = W_('now', 'back'); put('BACK boom', splice(boom(1.2, 58), notes([392, 523, 659, 784], .08), .7), h - .02, .48)
# act 6: listen
put('hush', wind(1.5), s('you') - .02, .12); h = W_('you', 'you'); put('YOU boom', boom(.9, 66), h - .02, .38); put('far whistle 2', whistle(.9, .9), W_('you', 'hear') + .06, .14, -.6)
put('doors 4', splice(whoosh(.4, 300, 3000), clang(.4, 700), .3), s('off') - .06, .28); put('steam 4', steam(1.0), s('off') + .05, .18); steps('someone', 0, s('off') + .2, W_('off', 'looks') - .02, .24, .26); h = W_('off', 'you'); put('YOU boom 2', splice(punch_hit(1.4, 46), gring(523, 1.3), .5), h - .02, .6)
put('steam 5', steam(.5), s('loop') - .04, .16); put('train again', train(.7, 6), s('loop'), .24)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('guy', 'nico', 'baker', 'mayor', 'waved', 'hat', 'you', 'off'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('hook', 'future') - 0.12, W_('hook', 'future') - .03), (W_('guy', 'asleep') - 0.12, W_('guy', 'asleep') - .03), (W_('gran', 'soup') - 0.1, W_('gran', 'soup') - .03), (W_('teacher', 'test') - 0.12, W_('teacher', 'test') - .03), (W_('mayor', 'statue') - 0.14, W_('mayor', 'statue') - .03), (W_('rule', 'driver') - 0.12, W_('rule', 'driver') - .03), (W_('nights', 'nobody') - 0.1, W_('nights', 'nobody') - .03), (W_('said', 'no') - 0.14, W_('said', 'no') - .03), (W_('ran', 'jumped') - 0.12, W_('ran', 'jumped') - .03), (W_('flew', 'clouds') - 0.12, W_('flew', 'clouds') - .03), (W_('door', 'name') - 0.14, W_('door', 'name') - .03), (W_('driver', 'me') - 0.16, W_('driver', 'me') - .03), (W_('looked', 'never') - 0.16, W_('looked', 'never') - .03), (W_('frog', 'beard') - 0.12, W_('frog', 'beard') - .03), (W_('hat', 'yet') - 0.14, W_('hat', 'yet') - .03), (W_('pull', 'whistle') - 0.14, W_('pull', 'whistle') - .03), (W_('now', 'back') - 0.14, W_('now', 'back') - .03), (W_('off', 'you') - 0.14, W_('off', 'you') - .03), (e_('you') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (W_('hook', 'future'), 1.08), (s('minute'), 0.94), (s('guy'), 0.98), (W_('guy', 'asleep'), 1.08), (s('nico'), 0.98), (s('gran'), 0.96), (W_('gran', 'soup'), 1.06), (s('teacher'), 0.96), (W_('teacher', 'test'), 1.1), (s('baker'), 0.96), (W_('baker', 'muscles'), 1.08), (s('mayor'), 0.94), (W_('mayor', 'statue'), 1.1), (s('rule'), 0.86), (W_('rule', 'driver'), 1.04), (s('wait'), 0.84), (s('empty'), 0.86), (s('nights'), 0.9), (s('said'), 0.8), (s('waved'), 0.84), (s('last'), 0.92), (s('ran'), 1.02), (W_('ran', 'jumped'), 1.1), (s('flew'), 1.0), (W_('flew', 'clouds'), 1.12), (s('wagon'), 0.82), (s('door'), 0.84), (W_('door', 'name'), 1.1), (s('driver'), 0.88), (W_('driver', 'me'), 1.12), (s('stay'), 0.8), (s('bring'), 0.94), (W_('bring', 'everybody'), 1.06), (s('looked'), 0.8), (s('frog'), 0.9), (W_('frog', 'beard'), 1.06), (s('hat'), 0.92), (s('pull'), 1.0), (W_('pull', 'whistle'), 1.12), (s('now'), 0.9), (W_('now', 'back'), 1.06), (s('you'), 0.86), (s('off'), 0.96), (W_('off', 'you'), 1.12), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

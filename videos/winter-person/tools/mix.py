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
def blizzard(d): return nrm(wind(d) * (.6 + .4 * np.sin(2 * np.pi * 1.3 * T(d) + 1)) + .35 * flt(nz(d), 1500, 6000) * (.5 + .5 * np.sin(2 * np.pi * 2.1 * T(d))))
def train(d, r=5.): 
    n = int(d * SR); x = np.zeros(n)
    for i in range(int(d * r)):
        c = nrm(flt(nz(.16), 160, 1800) * env(.16, .01, 6)) * (1. if i % 2 == 0 else .55); j = int(i / r * SR); x[j:j + len(c)] += c[:max(0, n - j)]
    return nrm(x * np.minimum(1, T(d) / .05) * np.minimum(1, (d - T(d)) / .1))
def sneeze(): return nrm(np.concatenate([ouch(.16) * .5, np.zeros(int(.05 * SR)), flt(nz(.34), 900, 7000) * env(.34, .004, 7)]))
# act 1: winter walks in
put('giant step', giant(), .0, .5); put('cold air', blizzard(1.7), .0, .13); put('ice grows', ice(), .1, .16, .4); h = W_('hook', 'person'); put('PERSON boom', splice(punch_hit(1.5, 46), gring(880, 1.5), .5), h - .02, .6); put('giant hm', growl(.5, 70), h + .35, .14)
put('he bends down', creak(), s('invite') - .02, .14, -.3); put('letter in the slot', splice(flip(), click(1500), .6), W_('invite', 'invite') - .02, .24); put('sniff', nrm(flt(nz(.22), 600, 3000) * env(.22, .08, 5)), W_('invite', 'you') + .1, .16)
put('summer bugs', nrm(flt(nz(1.4), 4200, 6200) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 14 * T(1.4))))), s('guy') + .02, .035); put('snore', snore(), s('guy') + .2, .13, -.3); h = W_('guy', 'forgot'); put('FORGOT boom', splice(boom(.9, 70), bonk(), .5), h - .02, .42); put('letter drops', flip(), W_('guy', 'letter') - .02, .2)
put('sizzle', fizzle(1.1), s('summer') - .02, .12); h = W_('summer', 'three'); [put(f'a year goes {q + 1}', click(1700 + 300 * q), h + .26 * q, .26) for q in range(3)]; put('THREE boom', splice(boom(1.0, 62), slide(700, 260, .6), .4), h - .02, .46); put('drip', drop(), h + .4, .18, .3); put('hat falls', bonk(250), W_('summer', 'years') + .24, .18)
put('leaves', wind(.7), s('nico') - .02, .13); steps('steps', 0, s('nico') + .05, s('nico') + 1.4, .3, .15); put('hello pop', pop(420), W_('nico', 'nico') - .03, .2); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .42, -.3)
# act 2: how to be good friends with winter
loop('pen', lambda k: nrm(flt(nz(.07), 2200, 7000) * env(.07, .01, 5)), s('gran') + .1, s('gran') + 1.0, .13, .1); put('soft bells', notes([784, 988, 1175], .12), W_('gran', 'dear') - .02, .13); h = W_('gran', 'gentle'); put('stamp', splice(slam(), pop(300), .4), h - .02, .28); put('sparkle', shimmer(.9), h + .18, .13)
put('choo choo', nrm(np.concatenate([horn(.22), np.zeros(int(.06 * SR)), horn(.4)])), s('train') - .02, .16, -.3); put('train', train(1.7, 6), s('train'), .2); h = W_('train', 'whole'); put('WHOLE boom', splice(punch_hit(1.2, 50), clang(.8, 260), .35), h - .02, .56); put('wagons groan', creak(), h + .22, .22)
put('paper', flip(), s('teacher') + .1, .16); put('one flake', ding(2093, .5), W_('teacher', 'one') + .05, .14); put('riser', swell(.34), W_('teacher', 'forty') - .36, .24); h = W_('teacher', 'forty'); put('FORTY boom', splice(punch_hit(1.3, 48), rumble(.8), .6), h - .02, .6); put('snow falls in', whoosh(.7, 200, 5200, .3), h - .06, .26); put('hooray', cheer(.8), h + .16, .2)
put('ta-da', notes([523, 659, 784], .07), W_('mayor', 'chair') - .04, .17); h = W_('mayor', 'kids'); put('he sits', splice(giant(1.2), squeak(.25, 0), .5), h - .02, .56); put('chair groans', creak(), h + .16, .24); put('oops', boing(), h + .34, .15)
put('wood sign', knock(), s('rule') + .02, .26); put('snow creaks', crunch(), W_('rule', 'one'), .16); h = W_('rule', 'never'); put('NEVER boom', splice(boom(1.3, 48), gring(392, 1.3), .4), h - .02, .54); put('cold breath', wind(.6), h + .2, .18)
loop('shake shake', lambda k: splice(crunch(), pop(260 + 40 * k), .3), W_('baker', 'shook') - .04, W_('baker', 'hand'), .13, .17); put('freeze', ice(), W_('baker', 'now') - .12, .36); h = W_('baker', 'cream'); put('CREAM boom', splice(boom(.9, 68), ding(1568, .8), .5), h - .02, .44); put('yum', notes([988, 1319], .08), h + .2, .16)
# act 3: no letter
put('empty box', nrm(np.concatenate([squeak(.2), np.zeros(int(.08 * SR)), click(900)])), s('nobody') + .04, .16, .3); put('dry wind', wind(1.3), s('nobody') - .02, .18); h = W_('nobody', 'nobody'); put('NOBODY thud', boom(.9, 74), h - .02, .4); put('low notes', notes([330, 262], .22), W_('nobody', 'letter') - .05, .14)
loop('brr', lambda k: nrm(np.concatenate([click(1200)] * 2)), s('said') + .02, W_('said', 'cold') + .1, .11, .07); put('cold thud', splice(boom(.6, 80), ice(), .3), W_('said', 'cold') - .02, .34)
put('leaves wait', wind(.6), s('bears') - .02, .12); put('yawn', nrm(growl(.7, 95)), W_('bears', 'bears') + .02, .22, -.3); put('a bear sighs', nrm(growl(.45, 120)), W_('bears', 'sleep') + .02, .16, .4)
put('night wind', wind(1.6), s('bell') - .02, .15); put('far train', train(1.5, 4), s('bell') + .05, .1, -.5); h = W_('bell', 'bell'); put('BELL', splice(clang(1.3, 620), boom(.9, 60), .4), h - .02, .4); put('bell again', clang(1.0, 620), h + .34, .22, -.2)
put('blizzard', blizzard(1.0), s('came') - .06, .2); put('riser 2', swell(.3), W_('came', 'anyway') - .32, .12); h = W_('came', 'anyway'); put('ANYWAY boom', splice(punch_hit(1.6, 42), growl(.8, 50), .4), h - .02, .52)
put('storm', blizzard(2.5), s('roofs') - .06, .3); put('doors gone', splice(rumble(.5), crunch(), .4), W_('roofs', 'doors') - .02, .32); put('roofs gone', splice(rumble(.6), crunch(), .4), W_('roofs', 'roofs') - .02, .38); h = W_('roofs', 'tower'); put('TOWER boom', splice(punch_hit(1.4, 46), clang(1.2, 330), .45), h - .02, .56); put('up up up', slide(180, 720, .8), W_('roofs', 'then', 1) - .02, .12)
put('storm 2', blizzard(1.7), s('yell') - .04, .2); put('squeal', squeak(.3), s('yell') + .02, .12); put('echo', wind(.5), W_('yell', 'home') + .1, .12); h = W_('yell', 'harder'); put('snow lands', splice(punch_hit(1.0, 56), splat(.5), .6), h - .02, .56); put('muffled', nrm(flt(voice(140, ((500, 1),), .3), 80, 500)) if False else pop(180), h + .26, .2)
# act 4: the house at the top
put('mountain wind', blizzard(1.7), s('climb') - .04, .28); steps('climb', 1, s('climb') + .04, S['climb']['e'], .22, .26); h = W_('climb', 'stop'); put('STOP boom', boom(1.0, 58), h - .02, .46)
put('doors of ice', splice(creak(), ice(), .5), s('house') - .06, .24); put('hall', shimmer(1.8), s('house') + .1, .13); steps('steps in the hall', 0, s('house') + .1, W_('house', 'and'), .24, .13); h = W_('house', 'whole'); put('TOWN boom', splice(boom(1.4, 52), notes([392, 523, 659, 784], .06), .5), h - .02, .46)
loop('cups', lambda k: nrm(gring(1500 + 90 * k, .4)), s('cups') + .02, s('cups') + .5, .09, .09); loop('chairs', lambda k: click(700 + 40 * k), W_('cups', 'three', 1), W_('cups', 'three', 1) + .5, .08, .13); h = W_('cups', 'nobody'); put('empty hall', boom(1.5, 50), h - .02, .4); put('slow notes', notes([523, 440, 392, 330], .24), h + .04, .16)
put('heavy step 1', giant(1.1), s('behind') + .1, .26); put('heavy step 2', giant(1.0), s('behind') + .46, .36); h = W_('behind', 'behind'); put('BEHIND boom', splice(punch_hit(1.6, 44), growl(.9, 48), .5), h - .02, .62); put('gulp', pop(190), h + .4, .2)
put('one tear', drop(), s('tears') + .1, .2); put('it freezes', gring(2093, .7), s('tears') + .32, .13); h = W_('tears', 'tears'); put('TEARS boom', splice(boom(1.6, 46), gring(523, 1.6), .5), h - .02, .52); put('flakes', tinkle(1.2, 0), h + .1, .12)
# act 5: the rule breaks
put('big breath', nrm(wind(.7)), s('cold') - .02, .16); put('sad chord', notes([294, 349, 440], .16), W_('cold', 'angry') - .1, .14); h = W_('cold', 'cold'); put('COLD thud', splice(boom(.9, 60), ice(), .3), h - .02, .38)
put('alone', notes([523, 494, 392, 330], .27), s('ever') + .02, .16); put('a drop', drop(), W_('ever', 'once') + .1, .2, .3)
steps('run', 0, s('broke') - .02, W_('broke', 'hugged') - .05, .1, .34); put('riser 3', swell(.36), W_('broke', 'hugged') - .38, .28); h = W_('broke', 'hugged'); put('HUGGED boom', splice(punch_hit(1.5, 50), notes([523, 659, 784, 1047], .05), .7), h - .02, .6); put('warm', shimmer(1.2), h + .12, .16)
put('blue 1', ice(), W_('blue', 'blue') - .04, .32); put('blue 2', ice(), W_('blue', 'blue', 1) - .04, .32, .4); loop('teeth', lambda k: click(1500), W_('blue', 'blue') + .1, S['blue']['e'] + .1, .07, .09); put('cold ribbit', ribbit(), W_('blue', 'blue', 1) + .16, .32, .4)
put('hug 2', splice(boom(.5, 70), squeak(.18), .4), W_('all', 'hugged') - .02, .32); h = W_('all', 'everybody'); put('they all run', nrm(np.concatenate([step() for _ in range(5)])), h - .42, .26); put('EVERYBODY boom', splice(punch_hit(1.4, 52), cheer(1.2), .55), h - .02, .56); put('chord', notes([392, 523, 659, 784, 1047], .06), h + .06, .2)
put('melting', nrm(fizzle(.9) + .5 * rain(.9)), s('melt') - .02, .22); loop('drips', lambda k: drop(), s('melt') + .1, S['melt']['e'], .16, .16); h = W_('melt', 'melt'); put('it slides', splice(rumble(.8), splat(.6), .6), h - .02, .34); put('swell', swell(.4), s('boy') - .44, .2)
put('snow pile', crunch(), s('boy') + .1, .2); h = W_('boy', 'boy'); put('BOY boom', splice(punch_hit(1.5, 50), shimmer(1.5), .7), h - .02, .58); put('pop out', pop(520), h - .06, .3); put('high five', splice(slam(), click(1900), .5), W_('boy', 'size') + .04, .34)
put('little steps', step(), s('chair') + .3, .16); put('hop', boing(), W_('chair', 'fits') - .12, .14); h = W_('chair', 'perfectly'); put('PERFECTLY boom', splice(boom(1.1, 62), notes([523, 659, 784, 1047], .06), .7), h - .02, .48); put('everybody cheers', cheer(1.0), h + .1, .24)
put('school bell', nrm(np.concatenate([ding(1319, .09)] * 5)), s('school') + .02, .1); put('ah... ah...', nrm(slide(260, 420, .4)), W_('school', 'sneezes') - .04, .1); h = W_('school', 'july'); put('ACHOO boom', punch_hit(1.0, 56), h - .02, .46); put('ACHOO', sneeze(), h + .18, .4); put('snow in class', whoosh(.7, 200, 5200, .3), h + .2, .24); put('laughs', cheer(.6), h + .36, .16)
# act 6: your window
h = W_('you', 'you'); put('YOU boom', boom(.9, 66), h - .02, .38); put('tap the glass', splice(click(1900), gring(1760, .4), .5), W_('you', 'window') - .02, .24); put('frost', ice(), W_('you', 'cold') - .06, .26); put('wind at the window', wind(1.4), W_('you', 'is') - .02, .14)
for q in (0, .17, .34): put(f'knock {q}', splice(knock(), gring(1320, .4), .6), s('let') - .02 + q, .44)
h = W_('let', 'in'); put('IN boom', splice(punch_hit(1.1, 48), shimmer(.9), .5), h - .02, .52); put('handle', creak(), h + .08, .16)
put('the frost melts', nrm(fizzle(.5)), s('loop') - .04, .16); put('giant step again', giant(), W_('loop', 'town') - .08, .3)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('nico', 'guy', 'mayor', 'baker', 'climb', 'behind', 'chair', 'you'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('hook', 'person') - 0.12, W_('hook', 'person') - .03), (W_('guy', 'forgot') - 0.1, W_('guy', 'forgot') - .03), (W_('summer', 'three') - 0.12, W_('summer', 'three') - .03), (W_('train', 'whole') - 0.12, W_('train', 'whole') - .03), (W_('teacher', 'forty') - 0.12, W_('teacher', 'forty') - .03), (W_('rule', 'never') - 0.12, W_('rule', 'never') - .03), (W_('came', 'anyway') - 0.16, W_('came', 'anyway') - .03), (W_('roofs', 'tower') - 0.12, W_('roofs', 'tower') - .03), (W_('behind', 'behind') - 0.16, W_('behind', 'behind') - .03), (W_('tears', 'tears') - 0.16, W_('tears', 'tears') - .03), (W_('broke', 'hugged') - 0.14, W_('broke', 'hugged') - .03), (W_('all', 'everybody') - 0.12, W_('all', 'everybody') - .03), (W_('boy', 'boy') - 0.16, W_('boy', 'boy') - .03), (W_('let', 'in') - 0.12, W_('let', 'in') - .03), (e_('let') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (W_('hook', 'person'), 1.08), (s('invite'), 0.94), (s('guy'), 1.0), (W_('summer', 'three'), 1.08), (s('nico'), 0.98), (s('gran'), 0.9), (W_('train', 'whole') - .03, 0.96), (W_('train', 'whole'), 1.08), (s('teacher'), 0.96), (W_('teacher', 'forty'), 1.1), (s('mayor'), 0.96), (s('rule'), 0.88), (W_('rule', 'never'), 1.02), (s('baker'), 0.98), (s('nobody'), 0.84), (s('said'), 0.9), (s('bears'), 0.84), (s('bell'), 0.86), (s('came'), 0.94), (W_('came', 'anyway'), 1.12), (s('roofs'), 1.0), (W_('roofs', 'tower'), 1.1), (s('yell'), 1.04), (s('climb'), 0.98), (s('house'), 0.88), (s('cups'), 0.8), (s('behind'), 0.86), (W_('behind', 'behind'), 1.12), (s('tears'), 0.82), (W_('tears', 'tears'), 1.04), (s('cold'), 0.78), (s('ever'), 0.76), (s('broke'), 0.94), (W_('broke', 'hugged'), 1.12), (s('blue'), 0.98), (s('all'), 0.96), (W_('all', 'everybody'), 1.12), (s('melt'), 0.92), (s('boy'), 0.88), (W_('boy', 'boy'), 1.12), (s('chair'), 0.9), (W_('chair', 'perfectly'), 1.08), (s('school'), 0.98), (s('you'), 0.92), (s('let'), 0.92), (W_('let', 'in'), 1.1), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

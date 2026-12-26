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
def crowd(d): return nrm(sum(voice((170 + 40 * i) * (1 + .08 * np.sin(2 * np.pi * (1.3 + .4 * i) * T(d) + i)), [(500 + 90 * i, 140, 1), (1300 + 120 * i, 220, .5)], d, .3) * (.5 + .5 * np.sin(2 * np.pi * (2.1 + .7 * i) * T(d) + 2 * i)) for i in range(6)) * np.minimum(1, T(d) / .15) * np.minimum(1, (d - T(d)) / .2))
def cork(): return nrm(pop(300) + .4 * np.pad(flt(nz(.05), 800, 6000) * env(.05, .001, 7), (0, int(.09 * SR) - int(.05 * SR))))
def sand(d, k=1.): t = T(d); return nrm(flt(nz(d), 1800, 9000) * (.7 + .3 * np.sin(2 * np.pi * 11 * t)) * np.minimum(1, t / .08) * np.minimum(1, (d - t) / .12) + .25 * flt(nz(d), 300, 1200))      # sand through a narrow neck
def tock(d, a=.25): x = np.zeros(int(d * SR)); [x.__setitem__(slice(j, j + len(c)), x[j:j + len(c)] + c[:len(x) - j]) for i in range(int(d / a)) for j, c in [(int(i * a * SR), tick(i))] if j + len(c) <= len(x)]; return x
# act 1: prices
put('market crowd', crowd(1.8), .02, .11); put('big glass runs', sand(2.2), .02, .16); put('ticking', tock(1.7), .05, .14); h = W_('hook', 'time'); put('TIME boom', splice(punch_hit(1.4, 50), gring(880, 1.4), .5), h - .02, .6); put('sand pours', sand(.7), h - .1, .3)
put('lollipop pop', pop(480), W_('candy', 'candy') - .04, .24); put('till', ding(2093, .5), W_('candy', 'minute') - .02, .2); put('bell', splice(ding(2093, .5), np.pad(ding(2093, .4), (int(.11 * SR), 0)), .9), W_('candy', 'bike') - .04, .2, .3); h = W_('candy', 'year'); put('YEAR boom', splice(boom(1.0, 66), sand(.9), .5), h - .02, .5)
put('lick', squeak(.2), s('guy') + .1, .13); put('propeller', nrm(buzz(.9, 150)), s('guy') + .35, .06); put('huh', notes([392, 330], .13), W_('guy', 'nine') - .02, .18); put('engine', nrm(buzz(1.0, 88)), s('car') - .05, .16); h = W_('car', 'car'); put('CAR boom', splice(punch_hit(1.1, 62), horn(.4), .5), h - .02, .56)
# act 2: buying and selling
put('market crowd 2', crowd(1.6), s('nico') - .02, .09); put('hello pop', pop(420), W_('nico', 'nico') - .03, .2); steps('steps', 0, s('nico') + .05, s('nico') + 1.6, .36, .1); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .4, -.3)
for q in range(4): put(f'cookie sold {q + 1}', splice(ding(1568 + 220 * q, .4), pop(400 + 60 * q), .7), s('gran') + .1 + q * .35, .17)
put('she shrinks', slide(420, 1500, .42), W_('gran', 'now') - .02, .22); h = W_('gran', 'seven'); put('SEVEN boom', splice(boom(1.0, 70), notes([659, 784, 988, 1319], .05), .8), h - .02, .52); put('giggle', cheer(.5), h + .2, .12)
put('three hours tick', tock(1.6, .2), s('teacher') + .05, .22); put('beards grow', nrm(float_(1.2, 140, 300)), W_('teacher', 'three') - .05, .16); h = W_('teacher', 'stealing'); put('STEALING boom', boom(.9, 74), h - .02, .4); put('desk slam', slam(), h + .3, .14)
steps('late steps', 0, s('mayor'), W_('mayor', 'bought') - .25, .13, .3); put('clock runs', tock(1.0, .12), s('mayor') + .05, .14); h = W_('mayor', 'bought'); put('hand on the counter', slam(), h - .02, .34); h = W_('cost', 'cost'); put('COST boom', splice(boom(.9, 72), sand(.6), .6), h - .02, .46); put('sad trombone', trom(), W_('cost', 'hour') + .06, .18)
# act 3: lucky
put('quiet glass', gring(1760, 1.2), W_('mine', 'clock') - .05, .14); h = W_('mine', 'never'); put('NEVER thud', boom(.8, 78), h - .02, .4); put('no sand at all', wind(.7), h + .1, .06)
put('ice cream pop', splice(pop(520), ding(1319, .5), .6), W_('bought', 'ice') - .04, .24); put('bell 2', splice(ding(2093, .5), np.pad(ding(2093, .4), (int(.11 * SR), 0)), .9), W_('bought', 'bike') - .04, .24, .3); h = W_('bought', 'boat'); put('BOAT boom', splice(punch_hit(1.3, 48), creak(), .2), h - .02, .46); put('ship bell', gring(1100, 1.0), h + .3, .1)
put('soft sand 1', sand(.35), W_('bought', 'ice') + .22, .1, .5); put('soft sand 2', sand(.35), W_('bought', 'bike') + .2, .1, .5); put('soft sand 3', sand(.35), W_('bought', 'boat') + .3, .1, -.5); loop('gifts land', lambda k: splice(pop(330 + 50 * k), knock(), .5), s('lucky') + .04, s('lucky') + .5, .11, .16); put('lucky chime', notes([784, 988, 1175], .11), W_('lucky', 'lucky') + .28, .16)
put('slow hop', slide(260, 420, .4), s('slow') + .12, .16); h = W_('slow', 'slow'); put('the step is too high', splice(splat(.35), boom(.5, 92), .6), h - .02, .3); put('tired ribbit', nrm(ribbit()), h + .3, .22, -.2)
put('night crickets', nrm(np.concatenate([chirp(), np.zeros(int(.2 * SR)), chirp()])), s('follow') + .1, .06, .5); put('night wind', wind(2.0), s('follow') - .02, .1); steps('following', 0, s('follow') + .1, W_('follow', 'one', 1) - .1, .33, .12)
for q in (1, 3): put(f'one hop {q}', splice(drop(), step(), .9), W_('follow', 'one', q) + .24, .32)
put('one breath', whoosh(.4, 300, 1500), W_('follow', 'rest') - .02, .14)
# act 4: the bank
h = W_('bank', 'bank'); put('great door', creak(), s('bank') - .02, .2); put('BANK boom', splice(boom(1.6, 46), gring(440, 1.6), .5), h - .02, .52); put('sand falls', sand(3.5), s('bank') + .05, .13); put('hall clock', tock(1.0, .5), s('bank') + .3, .2)
put('page', flip(), W_('book', 'big') - .05, .28); put('page 2', flip(), W_('book', 'every') - .1, .24); put('riser', swell(.6), W_('book', 'waffles') - .62, .3); h = W_('book', 'waffles'); put('WAFFLES boom', splice(punch_hit(1.6, 46), notes([196, 185], .24), .6), h - .02, .62)
for w_, f in (('ice', 1319), ('bike', 1175), ('boat', 988)): h = W_('all', w_); put(f'memory of the {w_}', splice(whoosh(.3, 400, 5200), ding(f, .6), .7), h - .1, .24); put(f'he pays for the {w_}', sand(.3), h + .02, .18)
h = W_('all', 'all'); put('ALL thud', boom(.8, 68), h - .02, .4); put('low heart', boom(.3, 58), s('left') + .05, .3); h = W_('left', 'minute'); put('MINUTE boom', splice(punch_hit(1.3, 50), glass(.6), .2), h - .02, .54); put('last grains', nrm(np.concatenate([np.concatenate([click(3200), np.zeros(int(.12 * SR))]) for _ in range(5)])), h + .2, .12); put('low heart 2', boom(.3, 58), h + .5, .28)
h = W_('take', 'take'); put('hands slam', slam(), h - .02, .36); put('hall echo', nrm(np.pad(slam(), (int(.18 * SR), 0))), h, .1); h = W_('take', 'all', 0); put('ALL boom', splice(punch_hit(1.4, 48), slam(), .6), h - .02, .56); put('slow clock', tock(1.6, .5), s('cannot') + .05, .24); put('grains in a hand', sand(1.6), s('cannot') + .1, .1); put('low notes', notes([262, 247, 220], .28), W_('cannot', 'cannot') - .05, .15)
# act 5: all the time in the world
put('wheels', nrm(whoosh(.4, 400, 5200, .8)), S['cannot']['e'] + .02, .3); h = W_('broke', 'broke'); put('BROKE crash', splice(punch_hit(1.7, 44), glass(1.2), .9), h - .02, .68); put('sand bursts', nrm(rumble(1.3) + .7 * sand(1.3)[:int(1.3 * SR)]), h + .05, .34)
put('flood', nrm(rumble(1.9) + .9 * sand(1.9)), s('sand') - .02, .3); put('screams', cheer(1.1), s('sand') + .05, .16); put('car horn', horn(.35), s('sand') + .55, .14, -.4); h = W_('sand', 'falling'); put('all of it falls', splice(boom(1.4, 46), sand(1.3), .6), h - .02, .42); put('bell far away', gring(620, 1.5), h + .2, .14)
put('one bird', chirp(), s('jump') + .02, .12, .5); put('something moves', sand(.4), W_('jump', 'green') - .16, .24); put('riser 2', swell(.4), W_('jump', 'jumped') - .42, .3); h = W_('jump', 'jumped'); put('JUMPED boom', splice(punch_hit(1.5, 50), shimmer(1.5), .45), h - .02, .5); put('big ribbit', nrm(ribbit()), h + .4, .36)
put('water', nrm(flt(nz(2.6), 200, 1700) * (.6 + .4 * np.sin(2 * np.pi * .8 * T(2.6))) * np.minimum(1, T(2.6) / .3) * np.minimum(1, (2.6 - T(2.6)) / .4)), s('half') - .02, .15); put('gulls', chirp(), s('half') + .2, .09, -.5); put('one clock', gring(988, 1.2), W_('half', 'clock') - .04, .18); put('half for me', ding(784, .8), W_('half', 'me') - .02, .24, .3); put('half for him', splice(ding(1175, .8), ribbit(), .7), W_('half', 'him') - .02, .26, -.3)
# act 6: and you
h = W_('you', 'you'); put('YOU boom', boom(.9, 66), h - .02, .42); put('sand off the screen', sand(1.9), h + .1, .2); put('till 2', splice(ding(2093, .7), click(), .5), W_('you', 'one') - .02, .24); put('thank you', notes([659, 784], .11), s('thanks') + .02, .18); put('wink', ding(2349, .4), W_('thanks', 'gave') - .06, .2); h = W_('thanks', 'waffles'); put('WAFFLES boom', splice(boom(.9, 70), boing(), .7), h - .02, .46); put('ribbit yes', ribbit(), h + .1, .34)
put('last grain', drop(), s('loop') + .15, .24)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('candy', 'teacher', 'mine', 'all', 'you', 'thanks'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('hook', 'time') - 0.12, W_('hook', 'time') - .03), (W_('candy', 'year') - 0.12, W_('candy', 'year') - .03), (W_('car', 'car') - 0.12, W_('car', 'car') - .03), (W_('gran', 'seven') - 0.12, W_('gran', 'seven') - .03), (W_('bought', 'boat') - 0.12, W_('bought', 'boat') - .03), (W_('book', 'waffles') - 0.16, W_('book', 'waffles') - .03), (W_('left', 'minute') - 0.14, W_('left', 'minute') - .03), (W_('broke', 'broke') - 0.2, W_('broke', 'broke') - .03), (W_('jump', 'jumped') - 0.16, W_('jump', 'jumped') - .03), (W_('you', 'you') - 0.12, W_('you', 'you') - .03), (e_('thanks') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (W_('candy', 'year') - .03, 0.94), (W_('candy', 'year'), 1.06), (W_('car', 'car'), 1.08), (s('nico'), 0.98), (W_('gran', 'seven') - .03, 0.9), (W_('gran', 'seven'), 1.08), (s('teacher'), 0.96), (s('cost'), 0.98), (s('mine'), 0.88), (s('bought'), 1.0), (W_('bought', 'boat'), 1.1), (s('lucky'), 0.96), (s('slow'), 0.82), (s('follow'), 0.78), (s('bank'), 0.9), (s('book'), 0.84), (W_('book', 'waffles') - .03, 0.8), (W_('book', 'waffles'), 1.12), (s('all'), 0.86), (s('left'), 0.8), (W_('left', 'minute'), 1.0), (s('take'), 0.96), (s('cannot'), 0.76), (W_('broke', 'broke') - .03, 0.8), (W_('broke', 'broke'), 1.12), (s('sand'), 1.08), (s('jump'), 0.8), (W_('jump', 'jumped') - .03, 0.82), (W_('jump', 'jumped'), 1.12), (s('half'), 0.94), (s('you'), 0.98), (W_('thanks', 'waffles'), 1.08), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

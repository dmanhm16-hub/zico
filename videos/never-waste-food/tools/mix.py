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
def drain(d=.9): t = T(d); return nrm(sweep(1500, 90, d, .7) * (1 + .35 * np.sin(2 * np.pi * 13 * t)) * env(d, .01, 2) + .6 * flt(nz(d), 300, 3200)[::-1] * np.exp(-3 * t / d))      # a colour going down the sink
def notes(fs, d=.16):                                      # a small piano; whole samples, so every spacing works
    t = T(1.1); o = np.zeros(int((1.1 + len(fs) * d) * SR) + 8)
    for i, f in enumerate(fs): c = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-k * t) for r, a, k in ((1, 1, 4), (2, .5, 6), (3, .25, 9), (4.02, .12, 12))) * np.minimum(1, t / .003); j = int(i * d * SR); o[j:j + len(c)] += c
    return nrm(o)
def giant(k=1.): return nrm(splice(boom(.7, 44 * k), crunch(), .5))
def roller(d, f=70):                                       # something huge and soft rolling over cobbles
    t = T(d); return nrm(flt(nz(d), 30, 320) * (.55 + .45 * np.sin(2 * np.pi * 6.5 * t)) * np.minimum(1, t / .06) * np.minimum(1, (d - t) / .12))
def bubbles(d):
    n = int(d * SR); x = np.zeros(n + SR); r = np.random.default_rng(4)
    for i in range(int(d * 9)): c = sweep(260 + 300 * r.random(), 700 + 500 * r.random(), .07) * env(.07, .004, 4) * (.4 + .6 * r.random()); j = int(r.random() * (n - 1)); x[j:j + len(c)] += c
    return nrm(x[:n])
def sob(): return nrm(np.concatenate([voice(f * (1 + .05 * np.sin(2 * np.pi * 9 * T(.2))) * np.linspace(1.08, .86, len(T(.2))), [(420, 150, 1), (900, 200, .4)], .2, .04) * env(.2, .02, 2.4) for f in (128, 118, 106)]))
def munch(): return nrm(np.concatenate([np.pad(crunch()[:int(.13 * SR)], (0, int(.05 * SR))) * a for a in (1, .8, .6)]))
# act 1: the food comes back
put('giant roll', roller(1.7), .0, .42); put('cobbles', crunch(), .02, .3); loop('run away', lambda k: step(), .05, 1.4, .11, .24); put('scream', cheer(.8), .1, .14, .4); h = W_('hook', 'bigger'); put('riser', swell(.3), h - .32, .24); put('BIGGER boom', splice(punch_hit(1.4, 46), splat(.5), .5), h - .02, .6); put('bun squash', boing(), h + .16, .17)
put('pea lands', drop(), s('pea') + .04, .24); put('plate', ding(1760, .5), s('pea') + .1, .14); put('fork', clang(.3, 1500), s('pea') + .42, .1); put('morning', chirp(), W_('pea', 'tomorrow') - .02, .16, .5); h = W_('pea', 'knocks'); loop('knock knock', lambda k: slam(), h - .02, h + .5, .17, .3); h = W_('pea', 'door'); put('DOOR boom', splice(punch_hit(1.0, 56), slam(), .6), h - .02, .5)
put('sizzle', fizzle(.6), W_('guy', 'hot') - .02, .16); loop('paws', lambda k: step(), s('guy') + .1, W_('guy', 'him'), .13, .2); h = W_('guy', 'him'); put('HIM boom', splice(punch_hit(1.0, 58), boing(), .4), h - .02, .52); put('bark', bark(), h + .16, .26, .3)
put('fork up', gring(1250, .7), s('nico') + .04, .12); put('hello pop', pop(420), W_('nico', 'nico') - .03, .22); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .42, -.3)
# act 2: everybody wasted something
put('tea cup', ding(2093, .4), s('gran') + .04, .13); put('meatball rolls', roller(1.6), W_('gran', 'meatball') - .1, .36, -.4); put('creak', creak(), W_('gran', 'it') - .1, .2); h = W_('gran', 'roof'); put('ROOF boom', splice(giant(.95), crunch(), .6), h - .02, .6); put('roof slides', slide(700, 240, .5), h + .12, .13, .5)
put('slurp', slide(240, 900, .45), s('teacher') + .3, .16); loop('wrap', lambda k: whoosh(.18, 400, 2600), W_('teacher', 'it') - .05, W_('teacher', 'school') - .08, .12, .15); put('stretch', squeak(.4), W_('teacher', 'tied'), .12); h = W_('teacher', 'school'); put('SCHOOL boom', splice(punch_hit(1.2, 50), boing(), .45), h - .02, .56); put('school bell', gring(988, .9), h + .14, .15)
put('spill', splat(.6), W_('mayor', 'spilled') - .02, .34); put('soup rises', drain(.8)[::-1].copy(), W_('mayor', 'soup'), .13); put('bubbles', bubbles(1.5), W_('mayor', 'soup'), .18); h = W_('mayor', 'lake'); put('LAKE boom', splice(boom(1.1, 56), splat(.7), .7), h - .02, .54); put('row', whoosh(.4, 200, 1800), h + .16, .16)
put('donut drops', giant(.85), W_('baker', 'donut') - .02, .36); put('sprinkles', tinkle(.8), W_('baker', 'donut') + .12, .13); put('cars', nrm(growl(.7, 88)), W_('baker', 'as') - .04, .14); h = W_('baker', 'tunnel'); put('TUNNEL boom', splice(punch_hit(1.1, 54), whoosh(.6, 200, 3200, .3), .5), h - .02, .52); put('horn', horn(.35), h + .2, .16, .4)
put('wood sign', knock(), s('rule') + .02, .26); h = W_('rule', 'never'); put('NEVER hit', splice(boom(.9, 58), gring(392, 1.0), .4), h - .02, .42); h = W_('rule', 'broccoli'); put('BROCCOLI boom', splice(punch_hit(1.4, 44), growl(.8, 52), .4), h - .02, .54); put('leaves', wind(.8), h + .16, .12)
# act 3: under the bed
put('yuck', bonk(260), W_('hid', 'hate') - .02, .2); put('look around', notes([330, 311], .16), W_('hid', 'so'), .1); put('drawer', splice(creak(), whoosh(.4, 200, 1600), .5), W_('hid', 'hid') - .02, .24); put('drops in', drop(), W_('hid', 'under'), .2); put('drawer shuts', slam(), W_('hid', 'bed') + .1, .3)
put('day 1', splice(boom(.5, 92), flip(), .5), s('year') - .02, .3); put('day 2', splice(boom(.6, 82), flip(), .5), W_('year', 'every') - .02, .32); loop('pages', lambda k: flip(), W_('year', 'every') + .1, W_('year', 'year') - .08, .075, .16); put('riser 2', swell(.32), W_('year', 'year') - .34, .24); h = W_('year', 'year'); put('YEAR boom', splice(punch_hit(1.2, 50), gring(1320, .8), .4), h - .02, .54)
put('morning 1', chirp(), s('closer') + .02, .18, .4); put('step 1', boom(.6, 86), s('closer') - .02, .26); h = W_('closer', 'forest'); put('step 2', splice(boom(.8, 70), wind(.6), .3), h - .12, .38); put('morning 2', chirp(), h + .16, .14, -.4); h = W_('closer', 'closer'); put('CLOSER boom', splice(boom(1.3, 54), notes([294, 262], .2), .4), h - .06, .5); put('rustle', wind(.7), h + .1, .14)
put('night', wind(1.2), s('shook') - .02, .11); put('far step', boom(1.0, 48), s('shook') + .02, .36); put('glass ring', gring(2093, .8), s('shook') + .08, .1); put('far step 2', boom(1.0, 46), s('shook') + .52, .42); put('glass ring 2', gring(2093, .8), s('shook') + .58, .12); h = W_('shook', 'shook'); put('SHOOK boom', splice(giant(.9), rumble(1.0), .6), h - .02, .52); put('ribbit 2', ribbit(), h + .3, .22, -.3)
put('earth', rumble(1.5), s('forest') - .04, .34); put('roots', crunch(), W_('forest', 'stood') - .02, .34); h = W_('forest', 'up'); put('UP boom', splice(giant(.85), whoosh(.9, 90, 1400, .5), .5), h - .02, .52); h = W_('forest', 'never'); put('NEVER boom', splice(punch_hit(1.5, 42), growl(.9, 50), .45), h - .02, .62); loop('eyes open', lambda k: pop(300 + 60 * (k % 4)), h + .06, h + .5, .08, .16)
# act 4: the king
loop('march', lambda k: stomp(1.1), s('king') - .02, W_('king', 'and') - .1, .28, .22); put('oh no', notes([392, 370, 349], .13), W_('king', 'my'), .12); put('he rises', splice(rumble(1.1), swell(1.1), .5), W_('king', 'and') - .1, .34); h = W_('king', 'crown'); put('CROWN boom', splice(punch_hit(1.8, 38), notes([262, 392, 523, 659], .05), .5), h - .02, .66); put('gold', shimmer(1.2), h + .14, .16)
loop('throw', lambda k: whoosh(.2, 400, 3200), s('fight') - .02, W_('fight', 'he') - .1, .14, .15); h = W_('fight', 'cheese'); put('cheese slap', splat(.4), h + .05, .34, -.3); h = W_('fight', 'ketchup'); put('ketchup', splice(splat(.5), squeak(.2), .3), h + .02, .36, .3); loop('splats', lambda k: splat(.3), h + .18, h + .55, .13, .2); put('lick', slide(300, 760, .3), W_('fight', 'he') + .02, .17); h = W_('fight', 'tastier'); put('TASTIER boom', splice(punch_hit(1.1, 54), tinkle(.9), .4), h - .02, .52); put('ding', ding(1568, .7), h + .1, .16)
put('mayor yells', splice(slam(), pop(260), .4), W_('eat', 'somebody') - .04, .3); h = W_('eat', 'nobody'); put('silence', boom(1.0, 60), h - .02, .4); put('cricket', nrm(np.concatenate([chirp() * .6, np.zeros(int(.12 * SR)), chirp() * .5])), h + .22, .1, .5)
steps('step back', 0, s('name') - .02, s('name') + .5, .12, .16); put('shadow', nrm(growl(1.0, 40)), s('name') + .1, .2); h = W_('name', 'nico'); put('riser 3', swell(.36), h - .38, .28); put('NICO boom', splice(giant(.72), growl(1.0, 44), .4), h + .01, .5)
put('heart', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), s('crying') + .02, .34); put('heart 2', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), s('crying') + .62, .34); put('big tear', splat(.4), W_('crying', 'but') - .02, .32, .4); h = W_('crying', 'crying'); put('CRYING boom', splice(boom(1.3, 56), notes([392, 330, 294], .18), .6), h - .02, .48); put('sob', sob(), h + .2, .24)
# act 5: one tiny bite
put('sad notes', notes([392, 349, 330, 294], .3), s('said') + .05, .14); put('sob 2', sob(), W_('said', 'every') - .02, .12, .3); put('tear', drop(), W_('said', 'night') + .1, .18); h = W_('said', 'tried'); put('TRIED thud', splice(boom(1.2, 58), notes([330, 262], .2), .5), h - .02, .38)
put('fork 2', gring(1480, .5), s('bite') + .06, .1); put('heart 3', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), W_('bite', 'one') - .02, .28); put('BITE', munch(), W_('bite', 'bite') + .12, .44)
put('chew', munch(), s('good') + .02, .26); put('riser 4', swell(.4), W_('good', 'delicious') - .42, .28); h = W_('good', 'delicious'); put('DELICIOUS boom', splice(punch_hit(1.6, 46), notes([523, 659, 784, 1047, 1319], .05), .6), h - .02, .62); put('confetti', shimmer(1.3), h + .1, .18); put('cheer', cheer(1.1), h + .2, .2)
put('he laughs', notes([523, 587, 659, 784], .09), s('small') + .05, .16); put('shrinks', slide(1100, 260, .7)[::-1].copy(), W_('small', 'big') - .02, .16); put('air out', whoosh(.8, 200, 3200, .7), W_('small', 'big'), .2); h = W_('small', 'small'); put('SMALL pop', splice(pop(620), boom(.6, 80), .5), h + .2, .36); h = W_('small', 'fork'); put('FORK boom', splice(boom(1.0, 62), ding(1760, .8), .5), h - .02, .44); put('boing', boing(), h + .1, .16)
put('ribbit 3', ribbit(), s('knew') + .34, .32, -.3); put('zoom in', whoosh(.4, 300, 3600), W_('knew', 'mouth') - .42, .2); h = W_('knew', 'mouth'); put('MOUTH boom', splice(boom(1.1, 58), notes([392, 494, 587, 784], .07), .6), h - .02, .48); put('munch', munch(), h + .3, .22, -.3)
put('plates', ding(1976, .5), s('table') + .02, .14); put('spoon', clang(.25, 1700), s('table') + .4, .08); put('push', whoosh(.3, 300, 2400), W_('table', 'hates') - .02, .16); h = W_('table', 'peas'); put('PEAS boom', splice(boom(.9, 64), pop(420), .5), h - .02, .4); loop('peas fall', lambda k: drop(), h + .05, h + .55, .085, .17)
# act 6: and you?
put('fork at you', gring(1480, .7), s('you') + .02, .14); h = W_('you', 'you', 1) if False else W_('you', 'you'); put('YOU hit', boom(.9, 66), h - .02, .36); put('plate look', ding(1568, .6), W_('you', 'plate') - .02, .16); put('hm', notes([392, 370], .18), W_('you', 'night') + .02, .12)
put('hush', wind(1.4), s('knock') - .02, .12); [put('KNOCK %d' % i, splice(slam(), knock(), .7), s('knock') + d, .4) for i, d in enumerate((.1, .4, .7))]; put('riser 5', swell(.34), W_('knock', 'door') - .36, .28); h = W_('knock', 'door'); put('DOOR boom 2', splice(punch_hit(1.6, 42), slam(), .6), h - .02, .64)
put('door opens', creak(), s('loop') - .05, .22); put('roll again', roller(.8), s('loop') + .02, .34)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('guy', 'nico', 'baker', 'mayor', 'pea', 'good', 'you', 'table'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('hook', 'bigger') - 0.12, W_('hook', 'bigger') - .03), (W_('pea', 'door') - 0.12, W_('pea', 'door') - .03), (W_('guy', 'him') - 0.12, W_('guy', 'him') - .03), (W_('gran', 'roof') - 0.1, W_('gran', 'roof') - .03), (W_('teacher', 'school') - 0.12, W_('teacher', 'school') - .03), (W_('mayor', 'lake') - 0.12, W_('mayor', 'lake') - .03), (W_('baker', 'tunnel') - 0.12, W_('baker', 'tunnel') - .03), (W_('rule', 'never') - 0.12, W_('rule', 'never') - .03), (W_('year', 'year') - 0.14, W_('year', 'year') - .03), (W_('forest', 'never') - 0.16, W_('forest', 'never') - .03), (W_('king', 'crown') - 0.16, W_('king', 'crown') - .03), (W_('fight', 'tastier') - 0.12, W_('fight', 'tastier') - .03), (W_('eat', 'nobody') - 0.16, W_('eat', 'nobody') - .03), (W_('name', 'nico') - 0.18, W_('name', 'nico') - .03), (W_('crying', 'crying') - 0.16, W_('crying', 'crying') - .03), (W_('good', 'delicious') - 0.18, W_('good', 'delicious') - .03), (W_('small', 'fork') - 0.12, W_('small', 'fork') - .03), (W_('knew', 'mouth') - 0.12, W_('knew', 'mouth') - .03), (W_('table', 'peas') - 0.12, W_('table', 'peas') - .03), (W_('knock', 'door') - 0.14, W_('knock', 'door') - .03), (e_('knock') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (W_('hook', 'bigger'), 1.08), (s('pea'), 0.94), (W_('pea', 'door'), 1.06), (s('guy'), 0.98), (W_('guy', 'him'), 1.08), (s('nico'), 0.98), (s('gran'), 0.96), (W_('gran', 'roof'), 1.08), (s('teacher'), 0.96), (W_('teacher', 'school'), 1.1), (s('mayor'), 0.94), (W_('mayor', 'lake'), 1.08), (s('baker'), 0.96), (W_('baker', 'tunnel'), 1.08), (s('rule'), 0.86), (W_('rule', 'never'), 1.04), (s('hid'), 0.86), (s('year'), 0.92), (W_('year', 'year'), 1.08), (s('closer'), 0.84), (s('shook'), 0.8), (s('forest'), 0.96), (W_('forest', 'never'), 1.12), (s('king'), 0.94), (W_('king', 'crown'), 1.12), (s('fight'), 1.02), (W_('fight', 'tastier'), 1.08), (s('eat'), 0.98), (W_('eat', 'nobody'), 0.84), (s('name'), 0.82), (W_('name', 'nico'), 1.1), (s('crying'), 0.82), (W_('crying', 'crying'), 1.0), (s('said'), 0.78), (s('bite'), 0.8), (s('good'), 0.8), (W_('good', 'delicious'), 1.12), (s('small'), 0.96), (W_('small', 'fork'), 1.08), (s('knew'), 0.9), (W_('knew', 'mouth'), 1.06), (s('table'), 0.94), (W_('table', 'peas'), 1.06), (s('you'), 0.9), (s('knock'), 0.8), (W_('knock', 'door'), 1.12), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

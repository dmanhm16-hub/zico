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
def cloth(d=.7): return nrm(whoosh(d, 160, 2400, .35) + .6 * np.pad(flap(), (0, int(d * SR) - len(flap()))))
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
def song(d=1.6, f=150):                                     # the whale sings: two slow slides with a shiver, and an echo
    t = T(d); p = f * (1 + .5 * np.sin(np.pi * t / d) + .03 * np.sin(2 * np.pi * 5.2 * t)); ph = 2 * np.pi * np.cumsum(p) / SR; x = (np.sin(ph) + .45 * np.sin(2 * ph) + .2 * np.sin(3 * ph)) * np.minimum(1, t / .12) * np.minimum(1, (d - t) / .3); y = x.copy(); j = int(.23 * SR)
    if j < len(x): y[j:] += .4 * x[:-j]
    return nrm(y)
def dreamy(fs=(784, 988, 1175, 1568), d=.07): return nrm(notes(list(fs), d))
def wave(d=1.3): t = T(d); return nrm(flt(nz(d), 180, 1500) * np.sin(np.pi * t / d) ** 2)
def paper(): return nrm(np.concatenate([flip(), flip() * .7, flip() * .9]))
# act 1: the windows are open
put('whale song 1', song(1.5, 160), .0, .36); put('night dust', tinkle(1.2), .05, .13); put('low wind', wind(1.2), .0, .14); put('net', whoosh(.3, 500, 3000), .32, .16, -.3); h = W_('hook', 'escape'); put('riser', swell(.3), h - .32, .24); put('ESCAPE boom', splice(boom(1.2, 56), whoosh(.9, 200, 3600, .35), .5), h - .02, .56); put('dreams out', dreamy(), h + .1, .2, .3); put('song up', song(.8, 230), h + .16, .16)
put('crickets', chirp(), s('window') + .04, .1, .5); put('window creak', creak(), W_('window', 'close') - .02, .24); put('knob', click(1700), W_('window', 'window'), .12); put('riser b', swell(.3), W_('window', 'out') - .34, .22); h = W_('window', 'out'); put('OUT boom', splice(whoosh(.8, 200, 4200, .4), boom(.9, 64), .5), h - .02, .48); put('out sparkle', dreamy((1047, 1319, 1568, 2093), .05), h + .08, .2, -.3); put('pops', bubbles(.7), h + .1, .16)
put('snore 1', snore(), s('guy') + .02, .2); put('quack 1', quack(), W_('guy', 'ducks') - .02, .28, -.2); put('quack 2', quack(), W_('guy', 'ducks') + .24, .2, .4); h = W_('guy', 'ducks', 1); put('duck riser', slide(1400, 500, .3), h - .34, .16); put('DUCKS boom', splice(boom(1.0, 70), boing(), .4), h - .02, .5); [put('q%d' % i, quack(), h + .1 + i * .085, .2 - i * .02, (-.5, .4, -.2, .6)[i % 4]) for i in range(5)]
put('net swish', whoosh(.25, 600, 3400), s('nico') + .02, .16); put('hello pop', pop(420), W_('nico', 'nico') - .03, .22); put('quack net', quack(), W_('nico', 'nico') + .3, .14, .4); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .42, -.3)
# act 2: what everybody dreams
put('rocking', creak(), s('gran') + .06, .16); put('snore 2', snore(), s('gran') + .02, .12); put('hero fly', whoosh(.9, 200, 3000, .6), W_('gran', 'fly') - .2, .28); put('cape', cloth(.6), W_('gran', 'fly') + .05, .2); put('hero notes', dreamy((523, 659, 784, 1047), .07), W_('gran', 'fly') + .08, .16); h = W_('gran', 'two'); put('TWO boom', splice(punch_hit(1.0, 60), dreamy((784, 1047), .05), .5), h - .02, .5); put('heart gran', pop(660), h + .26, .16)
put('paper 1', paper(), W_('teacher', 'homework') - .02, .3); put('growl', growl(.8, 74), W_('teacher', 'homework') + .05, .22); h = W_('teacher', 'chased'); put('CHASED boom', splice(giant(.95), growl(.9, 60), .5), h - .02, .54); loop('run', lambda k: step(), s('teacher') + .1, S['teacher']['e'], .1, .2); loop('paper fly', lambda k: flip(), h + .1, S['teacher']['e'], .09, .14); put('scream', cheer(.8), h + .08, .16, .3); put('giant step', stomp(1.), h + .42, .3)
put('gavel', knock(), s('mayor') + .04, .16); put('goo', nrm(np.concatenate([voice(520 * np.linspace(1, 1.2, len(T(.16))), [(700, 200, 1), (1500, 300, .5)], .16, .04) * env(.16, .02, 2), voice(600 * np.linspace(1, .8, len(T(.2))), [(700, 200, 1), (1500, 300, .5)], .2, .04) * env(.2, .02, 2)])), W_('mayor', 'baby') + .08, .2); put('pop baby', pop(700), W_('mayor', 'baby') - .1, .24); h = W_('mayor', 'won'); put('WON boom', splice(punch_hit(1.2, 52), notes([523, 659, 784, 1047], .06), .6), h - .02, .54); put('crowd', cheer(1.0), h + .04, .26); put('party', horn(.35), h + .16, .16, .4); put('confetti', pop(900), h + .02, .22)
put('riser c', swell(.5), s('whale') + .1, .2); put('sky wind', wind(1.4), s('whale') - .02, .18); put('song far', song(.7, 130), W_('whale', 'biggest') - .02, .2, -.4); h = W_('whale', 'whale'); put('WHALE boom', splice(boom(1.5, 42), song(1.5, 95), .6), h - .02, .62); put('whale stars', tinkle(1.2), h + .1, .16, .3)
put('sign', splice(slam(), knock(), .5), s('rule') - .02, .28); h = W_('rule', 'never'); put('NEVER hit', splice(boom(.9, 58), gring(392, 1.0), .4), h - .02, .42); put('quack low', quack(), W_('rule', 'dreamer') + .08, .16, .3); put('yawn', slide(420, 260, .3), W_('rule', 'his'), .08); put('riser d', swell(.34), W_('rule', 'disappear') - .38, .24); h = W_('rule', 'disappear'); put('DISAPPEAR boom', splice(boom(1.2, 52), drain(.8), .5), h - .02, .52); put('dust', tinkle(1.0, -1), h + .06, .22); put('poof', whoosh(.4, 600, 5000, .2), h, .22)
# act 3: the whale and the lighthouse
put('hush', wind(1.3), s('sleep') - .02, .1); put('secret', notes([330, 392], .16), s('sleep') + .05, .11); put('snore far', snore(), s('sleep') + .5, .08, -.5); put('snore far 2', snore(), W_('sleep', 'dream') + .1, .07, .5); h = W_('sleep', 'sleep'); put('SLEEP hit', splice(boom(1.0, 60), gring(880, 1.0), .35), h - .02, .4)
put('creep', rumble(1.2), s('name') - .02, .2); put('eye opens', splice(creak(), slide(200, 420, .4), .5), W_('name', 'looked') - .1, .2); put('eye hit', boom(.9, 52), W_('name', 'looked') - .02, .32); put('riser e', swell(.4), W_('name', 'name') - .44, .28); h = W_('name', 'name'); put('NAME boom', splice(boom(1.4, 44), song(1.2, 84), .5), h + .01, .5); put('heart', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), h + .4, .26)
put('jump', whoosh(.5, 300, 3400, .4), W_('ride', 'jumped') - .02, .32); put('hop', slide(300, 900, .3), W_('ride', 'jumped'), .14); put('land', splice(boom(.7, 74), pop(300), .3), W_('ride', 'back') - .02, .32); put('fly wind', whoosh(1.1, 150, 2600, .5), W_('ride', 'flew') - .1, .26); h = W_('ride', 'sea'); put('SEA boom', splice(boom(1.2, 50), wave(1.2), .6), h - .02, .5); put('song happy', song(1.0, 210), h + .1, .24); put('gulls', chirp(), h + .3, .1, .5)
put('waves', wave(1.4), s('light') - .02, .24, -.3); put('fog horn', nrm(growl(.9, 92)), W_('light', 'lighthouse') - .02, .2, .3); put('waves 2', wave(1.2), W_('light', 'lighthouse') + .1, .2, .3); h = W_('light', 'open'); put('OPEN chime', splice(boom(.9, 66), dreamy((784, 988, 1319), .08), .7), h - .02, .4); put('shutter', creak(), W_('light', 'window') - .02, .16)
put('soft land', boom(.4, 90), s('inside') + .42, .2); steps('tiptoe', 0, s('inside') + .5, W_('inside', 'sleeping'), .2, .1); put('boy breath', snore(), W_('inside', 'sleeping') + .05, .12, -.4); put('music box', notes([784, 659, 784, 523], .16), W_('inside', 'he') - .02, .12); h = W_('inside', 'frog'); put('FROG hit', splice(boom(.9, 62), ribbit(), .4), h - .02, .4)
# act 4: he is the dream
put('look 1', whoosh(.5, 300, 2400), s('wall') + .02, .16); loop('papers', lambda k: flip(), s('wall') + .15, W_('wall', 'they') - .06, .16, .15); put('flutter', cloth(.5), W_('wall', 'drawings'), .14); put('riser f', swell(.4), W_('wall', 'me') - .44, .28); h = W_('wall', 'me'); put('ME boom', splice(punch_hit(1.5, 46), notes([392, 370, 349], .06), .5), h - .01, .58)
put('hush 2', wind(1.4), s('twist') - .02, .12); put('slow low', nrm(growl(.9, 44)), W_('twist', 'down') - .02, .18); h = W_('twist', 'shadow'); put('SHADOW boom', splice(boom(1.3, 46), drain(.8), .4), h - .02, .5); put('heart 2', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), h + .42, .3); put('riser g', swell(.42), W_('twist', 'dream') - .46, .32); h = W_('twist', 'dream'); put('DREAM boom', splice(giant(.8), gring(523, 1.4), .45), h + .01, .64); put('dust 2', tinkle(1.3, -1), h + .1, .24)
put('sad notes', notes([392, 349, 330, 294], .3), s('mom') + .05, .13); put('breath 2', snore(), s('mom') + .6, .06, -.4); put('tear', drop(), W_('mom', 'please') - .1, .18, .3); put('sob', sob(), S['mom']['e'] - .1, .1, .3)
put('bubble', bubbles(.8), s('lose') + .05, .12); put('sad 2', notes([440, 392, 349], .26), W_('lose', 'he', 1) - .02, .13); put('tear 2', drop(), W_('lose', 'want'), .16); h = W_('lose', 'me'); put('ME soft', splice(boom(1.0, 56), notes([349, 294], .16), .5), h - .02, .36)
put('dust 3', tinkle(1.2, -1), s('hand') + .1, .16); h = W_('hand', 'disappear'); put('GONE hit', splice(boom(1.1, 50), drain(.7), .5), h - .02, .46); put('hand', cloth(.4), W_('hand', 'took') - .02, .2); put('warm', notes([523, 659, 784], .12), W_('hand', 'took') + .05, .15); put('heart 3', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), W_('hand', 'hand') - .02, .28)
# act 5: wake up
put('heart 4', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), s('wake') + .02, .26); put('whisper notes', notes([659, 784, 988], .14), W_('wake', 'wake') - .02, .15); put('dust 4', tinkle(1.0), W_('wake', 'up') + .02, .2)
put('eyes open', splice(pop(600), slide(300, 700, .2), .5), W_('gone', 'opened') + .02, .22); put('gasp', whoosh(.3, 700, 4200, .3), W_('gone', 'eyes') + .06, .16); put('riser h', swell(.4), W_('gone', 'gone') - .44, .3); h = W_('gone', 'gone'); put('GONE boom', splice(boom(1.5, 44), glass(1.0), .35), h - .01, .6); put('burst', tinkle(1.2, -1), h + .05, .26)
[put('off %d' % i, splice(boom(1.0, 56 - 6 * i), slam(), .3), W_('dark', q) + .1, .46 + .04 * i) for i, q in enumerate(('town', 'whale', 'waffles'))]; put('last ribbit', ribbit()[::-1].copy(), W_('dark', 'waffles') + .22, .14, -.3)
put('far wind', wind(1.4), s('heard') - .02, .1); put('far creak', creak(), W_('heard', 'heard') + .1, .2, .3); put('riser i', swell(.36), W_('heard', 'open') - .4, .26); h = W_('heard', 'open'); put('OPEN boom', splice(boom(1.1, 58), dreamy((659, 784, 988, 1319), .07), .7), h - .02, .5); put('light in', whoosh(.8, 300, 5000, .4), h, .2)
put('morning', chirp(), s('yell') + .02, .16, .5); put('sea calm', wave(1.4), s('yell') - .02, .18); put('shutters', slam(), s('yell') + .06, .2); put('NICO up', notes([784, 1047], .08), W_('yell', 'nico') - .02, .2); h = W_('yell', 'tonight'); put('TONIGHT hit', splice(boom(1.0, 62), notes([784, 988, 1175, 1568], .06), .6), h - .02, .44); put('gulls 2', chirp(), h + .24, .12, -.5)
put('night again', song(.7, 170), s('every') - .02, .18); put('snore 3', snore(), W_('every', 'asleep') - .1, .14); put('falls', slide(1300, 320, .5), W_('every', 'falls') - .02, .16); put('riser j', swell(.36), W_('every', 'wake') - .4, .28); h = W_('every', 'wake'); put('WAKE boom', splice(punch_hit(1.5, 48), dreamy((523, 659, 784, 1047, 1319), .05), .6), h - .02, .62); put('song big', song(1.2, 200), h + .1, .28); put('pop fr', ribbit(), h + .3, .28, -.3); put('confetti 2', pop(880), h + .04, .2)
# act 6: and you?
put('whale turns', song(.8, 120), s('you') - .02, .16); h = W_('you', 'you', 1); put('YOU hit', boom(.9, 66), W_('you', 'you') - .02, .34); put('hm', notes([392, 440], .16), W_('you', 'dream') - .02, .12); put('YOU 2', splice(boom(.9, 58), gring(988, .9), .35), W_('you', 'night') - .02, .3)
put('curtain', cloth(.6), s('here') - .02, .2); put('window 2', creak(), W_('here', 'open') - .06, .22); put('hush 3', wind(1.2), s('here') + .02, .1); put('riser k', swell(.36), W_('here', 'here') - .4, .3); h = W_('here', 'here'); put('HERE boom', splice(boom(1.4, 44), song(1.1, 110), .5), h - .01, .56); put('hi pop', pop(560), h - .16, .2); put('ribbit 4', ribbit(), h + .3, .28, -.4)
put('zoom out', whoosh(.7, 200, 4200, .6), s('loop') + .02, .32); put('song loop', song(.7, 160), s('loop') + .1, .2)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('guy', 'nico', 'gran', 'mayor', 'ride', 'inside', 'yell', 'you'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('hook', 'escape') - 0.12, W_('hook', 'escape') - .03), (W_('window', 'out') - 0.12, W_('window', 'out') - .03), (W_('gran', 'two') - 0.12, W_('gran', 'two') - .03), (W_('teacher', 'chased') - 0.1, W_('teacher', 'chased') - .03), (W_('mayor', 'won') - 0.12, W_('mayor', 'won') - .03), (W_('whale', 'whale') - 0.14, W_('whale', 'whale') - .03), (W_('rule', 'disappear') - 0.14, W_('rule', 'disappear') - .03), (W_('sleep', 'sleep') - 0.12, W_('sleep', 'sleep') - .03), (W_('name', 'name') - 0.16, W_('name', 'name') - .03), (W_('ride', 'sea') - 0.12, W_('ride', 'sea') - .03), (W_('light', 'open') - 0.12, W_('light', 'open') - .03), (W_('inside', 'frog') - 0.12, W_('inside', 'frog') - .03), (W_('wall', 'me') - 0.16, W_('wall', 'me') - .03), (W_('twist', 'shadow') - 0.14, W_('twist', 'shadow') - .03), (W_('twist', 'dream') - 0.2, W_('twist', 'dream') - .03), (W_('hand', 'disappear') - 0.14, W_('hand', 'disappear') - .03), (W_('gone', 'gone') - 0.18, W_('gone', 'gone') - .03), (W_('heard', 'open') - 0.16, W_('heard', 'open') - .03), (W_('yell', 'tonight') - 0.12, W_('yell', 'tonight') - .03), (W_('every', 'wake') - 0.16, W_('every', 'wake') - .03), (W_('here', 'here') - 0.18, W_('here', 'here') - .03), (e_('here') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (W_('hook', 'escape'), 1.08), (s('window'), 0.96), (W_('window', 'out'), 1.06), (s('guy'), 0.98), (s('nico'), 0.98), (s('gran'), 0.97), (W_('gran', 'two'), 1.08), (s('teacher'), 0.98), (W_('teacher', 'chased'), 1.08), (s('mayor'), 0.98), (W_('mayor', 'won'), 1.1), (s('whale'), 0.97), (W_('whale', 'whale'), 1.12), (s('rule'), 0.96), (W_('rule', 'disappear'), 1.08), (s('sleep'), 0.88), (s('name'), 0.88), (W_('name', 'name'), 1.08), (s('ride'), 1.02), (W_('ride', 'sea'), 1.1), (s('light'), 0.96), (s('inside'), 0.86), (s('wall'), 0.9), (W_('wall', 'me'), 1.12), (s('twist'), 0.84), (W_('twist', 'shadow'), 1.02), (W_('twist', 'dream'), 1.14), (s('mom'), 0.8), (s('lose'), 0.82), (s('hand'), 0.84), (W_('hand', 'disappear'), 1.0), (W_('hand', 'took'), 0.84), (s('wake'), 0.8), (s('gone'), 0.88), (W_('gone', 'gone'), 1.14), (s('dark'), 0.94), (s('heard'), 0.8), (W_('heard', 'open'), 1.04), (s('yell'), 1.04), (s('every'), 0.98), (W_('every', 'wake'), 1.14), (s('you'), 0.96), (s('here'), 0.9), (W_('here', 'here'), 1.12), (s('loop'), 1.0), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

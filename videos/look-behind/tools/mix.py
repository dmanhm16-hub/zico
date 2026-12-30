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
def grind(d=.45, k=1.): return nrm(splice(np.concatenate([rubble(d), np.zeros(200)]), roller(d, 60) * .8 + 0 * T(d), .6))        # stone sliding over cobbles
def shut(): return nrm(splice(whoosh(.16, 90, 900, .5), boom(.3, 48), .7))                                     # two eyelids meet
def sea(d=1.6, g=1): t = T(d); return nrm(flt(nz(d), 40, 420) * (.5 + .5 * t / d) + .35 * flt(nz(d), 500, 2600) * (t / d) ** 1.6)
def crash(d=1.7): t = T(d); return nrm(splice(boom(d, 40), nrm(flt(nz(d), 60, 1600) * np.exp(-2.2 * t)) + .5 * nrm(flt(nz(d), 1800, 9000) * np.exp(-3 * t)), .9))
def latch(): return nrm(np.concatenate([click(1300), np.zeros(int(.05 * SR)), click(900)]))
def door(d=.5, k=1.): return nrm(splice(latch(), np.pad(creak()[:int(d * SR)], (int(.06 * SR), 0)), .6))        # a latch, then old hinges
def thud(k=1.): return nrm(splice(boom(.42, 62 * k), knock(), .75))                                            # a fist on heavy wood
def three(n, ts, g=.6, k=1.): [put('%s %d' % (n, j), thud(k), t - .01, g * (1 - .06 * (2 - j))) for j, t in enumerate(ts)]
def roar(d=.9): return nrm(splice(growl(d, 74), voice(np.linspace(190, 105, len(T(d))), [(600, 260, 1), (1300, 400, .5)], d, .35) * env(d, .05, 2), .7))
def off(k=0): return nrm(splice(click(700 - 60 * k), boom(.35, 70 - 6 * k), .6))
def press(k=1.): return nrm(splice(np.concatenate([click(1100 * k), np.zeros(int(.03 * SR)), click(700 * k)]), boom(.4, 80 * k), .7))
def crowd(d): t = T(d); return nrm((flt(nz(d), 300, 1100) + .5 * flt(nz(d), 1200, 2600)) * (.65 + .35 * np.sin(2 * np.pi * 3.7 * t) * np.sin(2 * np.pi * 1.3 * t)) * np.minimum(1, t / .15) * np.minimum(1, (d - t) / .2))
def zap(d=.3): return nrm(buzz(d, 120) * np.exp(-6 * T(d)) + .5 * flt(nz(d), 2500, 9000) * np.exp(-16 * T(d)))
def beep(f=1320, n=2): return nrm(np.concatenate([np.concatenate([np.sin(2 * np.pi * f * (1 + .12 * j) * T(.07)) * np.minimum(1, (.07 - T(.07)) / .02), np.zeros(int(.045 * SR))]) for j in range(n)]))        # a copy says hello
def servo(d=.3, f=300): t = T(d); return nrm(np.sin(2 * np.pi * np.cumsum(f * (1 + .7 * np.sin(np.pi * t / d))) / SR) * np.sin(np.pi * t / d) + .2 * buzz(d, 90))
def lamp(k=1.): return nrm(splice(clang(.4, 260 * k), splice(boom(.4, 66 * k), buzz(.2, 120), .3), .8))          # one row of factory lamps
def brush(): return nrm(flt(nz(.16), 1800, 7000) * np.sin(np.pi * T(.16) / .16))
def march(k=1.): return nrm(splice(boom(.34, 56 * k), flt(nz(.12), 300, 3000) * env(.12, .002, 6), .35))        # a million shoes, one step
def write(d=.5): t = T(d); return nrm(flt(nz(d), 1500, 6500) * (.25 + .75 * np.abs(np.sin(2 * np.pi * 7 * t))) * np.minimum(1, t / .03) * np.minimum(1, (d - t) / .05))      # a pencil on paper
def page(d=.45): t = T(d); return nrm(flt(nz(d), 700, 7000) * np.sin(np.pi * t / d) ** 2 + .3 * flt(nz(d), 200, 700) * np.exp(-((t - d * .7) / .06) ** 2))
def crackle(d=.7, n=16): x = np.zeros(int(d * SR)); return nrm(sum((lambda k, c: np.concatenate([np.zeros(k), c, np.zeros(max(0, len(x) - k - len(c)))])[:len(x)])(int((j / n) ** 1.6 * (d - .1) * SR), click(1500 - 60 * j)) for j in range(n)))
def loco(n=4, dt=.12): return nrm(np.concatenate([np.concatenate([flt(nz(.09), 300, 2400) * np.exp(-26 * T(.09)), np.zeros(int((dt - .09) * SR))]) for _ in range(n)]))
# one poof for everybody who leaves: a cork, a puff of air, a bright tail; the same thing backwards when somebody comes home
def poof(k=1.): return nrm(splice(splice(pop(300 * k), boom(1.0, 74 * k), .8), splice(whoosh(.55, 700, 7000, .2), tinkle(.7), .22), .55))
def poofback(k=1.): return nrm(np.concatenate([nrm(whoosh(.16, 700, 6000, .85)) * .5, splice(splice(pop(420 * k), boom(.8, 80 * k), .8), notes([523 * k, 659 * k, 784 * k], .06), .4)]))
def tape(d=.3): t = T(d); return nrm(flt(nz(d), 1200, 8000) * (.4 + .6 * (np.sin(2 * np.pi * 55 * t) > 0)) * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .03))
def dial(d=.5): t = T(d); return nrm((np.sin(2 * np.pi * 350 * t) + np.sin(2 * np.pi * 440 * t)) * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .04))
def breath(d=.8): t = T(d); return nrm(flt(nz(d), 500, 3200) * (t / d) ** 1.6 * np.minimum(1, (d - t) / .03))
END = D['duration']
# act 1: the chase; it hops 2.3 times a second, the feet run
def hops(t0, t1, r=2.3, ph=.19, g=.4):
    k = int(np.ceil((t0 + ph) * r)); 
    while k / r - ph < t1: put('hop %.2f' % (k / r - ph), nrm(splice(boom(.45, 58), whoosh(.3, 160, 2400, .35), .22)), max(0, k / r - ph), g); k += 1
def feet(t0, t1, dt=.185, g=.13): loop('feet %.1f' % t0, lambda i: nrm(flt(nz(.07), 250, 2200) * env(.07, .002, 5)), t0, t1, dt, g)
hops(0, s('rule') - .1); feet(0, s('rule') - .1); put('NOT', splice(boom(1.0, 52), growl(.7, 58), .5), .0, .5); put('leaves', wind(2.6), .0, .16)
h = W_('horns', 'horns'); put('riser h', swell(.5), h - .5, .26); put('HORNS', splice(roar(.9), punch_hit(1., 64), .5), h - .03, .5)
put('village', gring(1175, .8), s('rule') - .04, .14); put('town', crowd(1.4), s('rule'), .07); loop('stroll', lambda i: thud(.8), s('rule') + .1, e_('rule'), .42, .16)
h = W_('never', 'never'); put('NEVER', punch_hit(.9, 78), h - .02, .4); put('hands', whoosh(.25, 300, 3000), h - .16, .22); put('rattle', nrm(flt(buzz(.7, 90), 300, 1500)), h + .1, .06)
for i, w_, p_ in (('bake', 'screamed', 1.), ('teach', 'screamed', 1.12)):
    put('turn ' + i, whoosh(.3, 300, 2600), W_(i, 'looked') - .2, .24); h = W_(i, w_); put('SCREAM ' + i, splice(nrm(voice(np.linspace(620 * p_, 820 * p_, int(.55 * SR)) * (1 + .03 * np.sin(2 * np.pi * 9 * T(.55)))[:int(.55 * SR)], [(900, 160, 1), (1500, 200, .8), (3000, 300, .4)], .55, .1) * env(.55, .02, 2.2)), punch_hit(.8, 86), .8), h - .03, .4)
put('step a', stomp(.8), s('bake') + .1, .22); h = W_('bake2', 'smiling'); put('dance', notes([659, 784, 988, 784, 988, 1319], .11), s('bake2') + .05, .17); loop('claps', lambda i: click(1700), s('bake2') + .1, e_('bake2'), .185, .12); put('conf', firework(1.), s('bake2') + .02, .16)
put('step b', stomp(.7), s('teach') + .1, .22); h = W_('teach2', 'cancelled'); put('riser c', swell(.35), h - .36, .22); put('PAPER', splice(page(.6), pop(320), .6), h - .03, .42); put('hooray', cheer(1.1), h + .06, .24); loop('sheets', lambda i: page(.3), h + .2, e_('teach2'), .16, .12)
put('turn m', whoosh(.3, 300, 2600), W_('mayor', 'looked') - .2, .22); put('nothing', drop(), W_('mayor', 'looked') + .3, .16); h = W_('mayor', 'laughed'); put('snort', boing(), h - .02, .2)
loop('ha', lambda i: nrm(voice(np.linspace(240, 170, int(.1 * SR)), [(700, 140, 1), (1200, 180, .7)], .1, .1) * env(.1, .006, 3)), h + .05, e_('mayor') - .05, .135, .15); put('falls down', splice(thud(1.3), boing(), .3), W_('mayor', 'hour') + .1, .32)
h = W_('ask', 'look'); put('cut a', whoosh(.3, 300, 2600), s('ask') - .1, .16); put('heart', boom(.4, 60), s('ask') + .35, .22); put('heart 2', boom(.4, 60), s('ask') + .75, .22); put('riser a', swell(.4), h - .4, .24); put('LOOK', splice(punch_hit(1., 70), growl(.8, 55), .5), h - .02, .44)
# act 2: it does everything he does
put('forest', wind(3.2), s('me') - .1, .14); h = W_('me', 'not') - .1
for j in range(2): put('tap %d' % j, splice(pop(300), thud(.6), .5), h + .12 + .55 * j, .3, .3)
hops(s('run') - .05, s('stop') + .3, 2.6, 0, .42); feet(s('run'), W_('stop', 'stop'), .16, .16); put('sprint', zip_(.3), s('run') - .06, .22); put('whoosh r', whoosh(.5, 250, 3800), s('run') + .1, .18); h = W_('stop', 'stop'); put('brake', squeak(.3), h - .02, .24); put('skid', whoosh(.4, 200, 2600, .3), h, .3)
h = W_('stop', 'stops'); put('BRAKE 2', splice(boom(.9, 50), squeak(.4, 0), .4), h - .02, .46); put('jelly', boing(), h + .12, .2)
put('mirror', gring(1980, .8), W_('mirror', 'mirror') - .12, .2); h = W_('hid', 'hid'); put('tiptoe', loco(3, .09), h - .3, .2); put('HID', splice(whoosh(.25, 300, 3000), pop(260), .7), h - .1, .34); put('leaf', flap(), h + .16, .12)
h = W_('ice', 'dropped'); put('fall i', slide(1100, 320, .42), h, .16); put('SPLAT', splat(), h + .42, .34); put('sad', notes([392, 370, 349], .13), h + .56, .13)
h = s('new'); put('arm', slide(200, 520, .3), h - .1, .16); put('NEW ONE', notes([659, 784, 988, 1319], .07), W_('new', 'new') - .02, .28); put('gift', shimmer(1.), W_('new', 'new') + .05, .18)
# act 3: the bridge
put('gorge', wind(5.), s('bridge') - .2, .24); put('falls', nrm(flt(nz(9.), 200, 2600)) * np.minimum(1, T(9.) / .3), s('bridge') - .1, .06); put('creak a', creak(), s('bridge') + .05, .3); put('creak b', creak(), s('bridge') + .5, .34)
h = W_('bridge', 'broke'); put('riser b', swell(.4), h - .4, .24); put('BROKE', splice(crash(1.4), splice(crunch(), punch_hit(1., 58), .8), .8), h - .02, .6); put('crackle', crackle(.7, 12), h + .1, .2)
h = W_('fell', 'fell'); put('FALL', slide(1500, 240, 1.25), h - .02, .17); put('air', whoosh(1.4, 250, 4200, .8), h, .34); put('air 2', wind(1.5), h, .3); put('hand', whoosh(.55, 120, 1400, .8), s('ground') - .85, .4)
h = s('ground') - .3; put('CAUGHT', splice(boom(1.2, 46), boing(), .35), h, .56); put('hush', wind(4.), h + .4, .12); put('q g', notes([523, 587], .14), W_('ground', 'ground') - .02, .12)
h = W_('hold', 'holding'); loop('pad', lambda i: squeak(.14, i % 2), s('hold') + .1, s('hold') + .7, .22, .08); put('fingers', nrm(flt(creak(), None, 900)), h - .1, .2); put('BREATH 1', nrm(flt(breath(1.2), None, 900)), s('hold') - .1, .26); put('low g', growl(1.3, 48), h, .3)
put('turns', whoosh(.5, 200, 2400), W_('turn', 'turned') - .12, .2)
for j in range(4): put('thump %d' % j, boom(.45, 56), s('turn') + .1 + .42 * j, .3 + .03 * j)
put('BREATH 2', nrm(flt(breath(.9), None, 1100)), e_('turn') - .02, .4); put('blink', splice(pop(180), pop(240), .8), e_('turn') + .43, .24); put('riser w', swell(.62), s('waf') - .66, .4)
# act 4: it was him
h = s('waf'); put('WAFFLES', splice(splice(boom(1.8, 40), crash(1.4), .3), notes([523, 659, 784, 1047, 1319], .06), .5), h - .02, .64); put('leaves off', splice(flap(), whoosh(.9, 400, 6000, .25), .8), h, .4); put('RIBBIT', ribbit(), h + .5, .5); put('shine', shimmer(1.6), h + .2, .22)
put('hug', notes([659, 880, 1047], .09), W_('frog', 'frog') - .02, .22); put('back', whoosh(.3, 300, 3000), W_('frog', 'he') - .16, .24)
for j, w_ in enumerate(('grows', 'when', 'scared')): put('grow %d' % j, splice(slide(200 * 1.25 ** j, 420 * 1.25 ** j, .22), pop(420 - 70 * j), .7), W_('frog', w_) - .07, .28 + .07 * j)
put('SCARED', boom(1., 52), W_('frog', 'scared') - .02, .44)
put('up', whoosh(.3, 300, 3000), s('crown') - .12, .2); put('knock', bonk(410), W_('crown', 'horns') - .02, .16); h = W_('crown', 'crown'); put('riser cr', swell(.4), h - .42, .22); put('CROWN', splice(gring(1320, 1.6), notes([784, 988, 1175, 1568], .06), .7), h - .02, .42); put('glint', shimmer(1.3), h + .06, .22)
h = s('some')
for j in range(4): put('RISE %d' % j, splice(boom(.7, 60 + 8 * j), pop(230 + 40 * j), .5), h + .1 + .13 * j, .34, -.5 + .33 * j)
put('all', cheer(1.6), h + .25, .24); put('big ribbit', ribbit(), W_('some', 'big') + .1, .24)
for i, w_, x in (('peng', 'penguin', nrm(squeak(.3))), ('dino', 'dinosaur', roar(.6))): put('cut ' + i, whoosh(.25, 300, 3000), s(i) - .14, .18); put('NAME ' + i, splice(pop(340), notes([784, 1047], .07), .7), W_(i, w_) + .03, .27); put('voice ' + i, x, W_(i, w_) + .18, .16)
h = W_('that', 'that'); put('look down', slide(700, 260, .25), h - .24, .16); put('THAT', splice(quack(), punch_hit(.6, 96), .3), h + .02, .5); put('QUACK 2', quack(), h + .42, .34, .3)
# act 5: and you
put('still', wind(2.8), s('you') - .4, .2); h = W_('you', 'you'); put('YOU', punch_hit(1., 66), h - .02, .4); h = W_('now', 'behind'); put('riser y', swell(.5), h - .52, .26); put('BEHIND YOU', splice(boom(1.3, 44), growl(1., 50), .5), h - .01, .5); put('steps y', thud(.9), W_('now', 'right') - .02, .3, .6); put('steps z', thud(.9), W_('now', 'now') - .02, .34, -.6); put('waving', splice(notes([784, 988, 1319], .07), ribbit(), .5), W_('now', 'waving') - .02, .3)
hops(s('loop') - .05, END, 2.3, .19 - END + np.floor(END * 2.3) / 2.3 + 1 / 2.3, .36); feet(s('loop'), END - .02, .185, .13); put('LOOP', whoosh(.4, 300, 3800), s('loop') - .2, .3); put('leaves l', wind(1.), s('loop') - .05, .16); put('suck l', swell(.9), END - .92, .3)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5 and k in ('horns', 'waf', 'now'): put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('never', 'some', 'crown', 'you'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for b, d in [(W_('horns','horns'),.1),(W_('never','never'),.1),(W_('bake','screamed'),.1),(W_('teach','screamed'),.1),(W_('ask','look'),.1),(W_('stop','stops'),.1),(W_('bridge','broke'),.14),(s('waf'),.2),(W_('frog','scared'),.1),(W_('crown','crown'),.1),(s('some'),.12),(W_('you','you'),.1),(W_('now','behind'),.12)]: g *= 1 - .97 * np.clip((tt - b + d) / .05, 0, 1) * np.clip((b - .02 - tt) / .02, 0, 1)
# the music leaves while he falls, and while he does not dare to turn round
for a, b, k in ((W_('fell','fell') + .12, s('ground') - .3, .9), (W_('hold','something'), s('waf') - .02, .93), (e_('that') + .02, W_('you','you') - .02, .6)): g *= 1 - k * np.clip((tt - a) / .08, 0, 1) * np.clip((b - tt) / .05, 0, 1)
g *= np.interp(tt, [0, .4, .7], [.6, .6, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1.12), (s('rule'), .98), (s('ask'), .92), (s('me'), .86), (s('run'), 1.1), (s('mirror'), .84), (s('bridge'), .96), (W_('bridge','broke'), 1.08), (s('ground') - .3, .8), (s('waf'), 1.16), (s('frog'), 1.0), (s('some'), 1.14), (s('peng'), 1.0), (s('you'), .84), (s('loop'), 1.1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

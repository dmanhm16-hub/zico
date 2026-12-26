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
# act 1: nobody asks
put('chirps', chirp(), .02, .12, -.4); put('riser', swell(.55), W_('hook', 'why') - .57, .24); put('stomp a', giant(.8), W_('hook', 'town') - .03, .3); put('WHY hit', splice(boom(1.1, 52), ding(), .5), W_('hook', 'why') - .02, .5)
put('float up', slide(260, 720, .5), W_('rain', 'gravity') + .15, .14); put('NOON bell', clang(1.0, 330), W_('rain', 'noon') - .02, .32); put('quack n', quack(), W_('rain', 'noon') + .3, .12, .4)
[put('thought %d' % j, pop(420 + 60 * (j * 3 % 5)), s('rain') + 1.36 + .1 * j, .15, -.6 + .15 * j) for j in range(8)]; put('THOUGHTS', bubbles(.5), W_('rain', 'thoughts') - .02, .26)
h = W_('rain', 'giant'); put('step g', giant(1.), h - .02, .44); put('BROCCOLI', splice(boom(1.1, 44), trom(), .4), W_('rain', 'broccoli') - .02, .48); put('step h', giant(.9), W_('rain', 'nobody', 2) + .16, .28)
put('drop shade', whoosh(.3, 300, 2600), W_('guy', 'he') - .02, .2); put('ding ask', ding(), W_('guy', 'why') - .02, .18); h = W_('guy', 'lamp'); put('LAMP on', splice(latch(), splice(boom(.9, 58), buzz(.4, 120), .3), .8), h - .03, .5); put('hum l', buzz(.5, 120), h + .1, .07)
put('hello pop', pop(420), W_('nico', 'nico') - .03, .22); put('ribbit', ribbit(), W_('nico', 'waffles') + .12, .4, -.3); put('whale far', slide(180, 90, .7), s('nico') + .5, .1, .5); h = W_('nico', 'one'); put('ONE hit', splice(boom(.8, 64), gring(784, .8), .5), h - .03, .4)
# act 2: do not
put('hand slap', splice(thud(1), cloth(.5), .4), W_('gran', 'do') - .02, .36); put('hey', hey(1), W_('gran', 'ask') + .02, .1); put('sob m', sob(), W_('gran', 'please') - .1, .24, .3); put('PLEASE', splice(boom(.9, 60), notes([330, 311], .12), .4), W_('gran', 'please') - .02, .34); [put('tear %d' % j, drop(), W_('gran', 'mayor') + .1 + j * .24, .13, .3) for j in range(3)]
put('grind s', grind(.5), W_('statue', 'shh') - .42, .28); h = W_('statue', 'shh'); put('SHH', nrm(flt(nz(.45), 2500, 9000) * np.sin(np.pi * T(.45) / .45)), h, .07); put('SHH stone', splice(boom(1.0, 48), thud(.8), .6), h - .02, .3)
put('board up', whoosh(.7, 200, 2600), W_('sign', 'above') - .2, .18); [put('knock %d' % j, knock(), W_('sign', 'one') + .16 * j, .16) for j in range(3)]; put('riser n', swell(.5), W_('sign', 'never') - .52, .22); h = W_('sign', 'never'); put('NEVER hit', splice(boom(1.4, 40), clang(.9, 150), .5), h - .03, .54); put('growl n', growl(.7, 52), h + .3, .12)
put('hush', wind(.6), s('ask'), .1); h = W_('ask', 'why'); put('riser w', swell(.6), h - .62, .28); put('ASK hit', splice(boom(1.7, 34), gring(440, 1.0), .4), h - .03, .56); put('gasp', crowd(.45), h + .26, .2)
# act 3: every rule at once
h = W_('stop', 'stopped'); put('unwind', unwind(.5), h - .34, .24); put('STOPPED', splice(boom(1.1, 46), latch(), .6), h - .02, .44); put('last tick', tick(0), W_('stop', 'clock') - .02, .34); put('tock', splice(tick(0), clang(.4, 700), .4), W_('stop', 'clock') + .2, .2); put('birds cut', chirp(), W_('stop', 'birds') - .02, .09, -.4); put('soup stop', splice(glass(.4), bubbles(.3), .6), W_('stop', 'soup') - .02, .2)
put('tension', swell(.75), W_('crack', 'cracked') - .78, .32); put('crackle', crackle(.6, 14), W_('crack', 'sky') - .05, .28); h = W_('crack', 'cracked'); put('SKY glass', splice(glass(1.3), crash(1.6), .7), h - .03, .5); put('SKY boom', boom(1.8, 32), h - .02, .56); [put('shard %d' % j, tinkle(), h + .25 + .12 * j, .16, -.6 + .4 * j) for j in range(4)]
loop('statue march', lambda k: giant(.75 + .05 * (k % 2)), s('march') - .02, W_('march', 'the', 1) - .06, .15, .32); h = W_('march', 'the', 1); loop('toy march', lambda k: splice(step(), click(1500 + 100 * (k % 3)), .5), h - .02, W_('march', 'a') - .06, .07, .22); put('TOYS horn', horn(), W_('march', 'toys') - .02, .2); h = W_('march', 'whale'); put('WHALE', splice(slide(70, 160, .9), wave(1.0), .4), W_('march', 'a') - .05, .4); put('WHALE boom', boom(1.0, 42), h - .02, .4); put('bank sway', wave(1.2), W_('march', 'bank') - .05, .22)
put('blizzard', wind(1.0), s('all') - .06, .26); put('WINTER step', splice(giant(1.), ice(), .5), W_('all', 'winter') - .03, .42); put('WHISTLE', horn(), W_('all', 'the') - .02, .26, -.3); put('chuff', loco(7, .1), W_('all', 'midnight') - .02, .26); put('TRAIN boom', boom(.9, 54), W_('all', 'train') - .02, .36); h = W_('all', 'broccoli'); loop('family', lambda k: giant(1.1 - .05 * (k % 3)), W_('all', 'the', 1) - .02, S['all']['e'] + .05, .16, .26); put('FAMILY', splice(boom(1.2, 40), trom(), .45), W_('all', 'family') - .02, .44)
h = W_('press', 'ten'); put('hall', wind(.8), s('press'), .08); put('servo t', servo(.4, 200), h, .14); put('TEN', splice(boom(1.2, 44), whoosh(.6, 150, 3000), .4), W_('press', 'thousand') - .02, .36); put('riser p', swell(.45), W_('press', 'buttons') - .47, .24); put('PRESS', splice(press(.8), thud(1.2), .7), W_('press', 'pressed') - .03, .44); h = W_('press', 'buttons'); put('BUTTONS', splice(boom(1.6, 36), firework(), .6), h - .03, .54); put('fw b', firework(), h + .3, .22, .5)
put('groan', creak(), s('grav'), .14); h = W_('grav', 'go'); put('GO up', splice(slide(200, 1500, .7), boom(1.0, 50), .8), h - .03, .44); put('float b', whoosh(.9, 200, 4200), h, .24)
[put('RULE %d' % j, x_, s('rules') + .02 + .11 * j, .22, (-.6, .6, -.3, .3, 0, .7, -.7)[j]) for j, x_ in enumerate((giant(1.), horn(), quack(), ribbit(), clang(.5, 330), trom(), thud(1.)))]; put('riser o', swell(.6), W_('rules', 'once') - .62, .3); h = W_('rules', 'once'); put('ONCE hit', splice(boom(1.8, 32), crash(1.4), .5), h - .03, .58)
# act 4: behind the door
put('storm', wind(1.2), s('door'), .18); put('ONE door', latch(), W_('door', 'move') - .02, .2); h = W_('door', 'red'); put('RED hit', splice(boom(1.0, 50), knock(), .7), h - .02, .44); steps('run', 0, W_('door', 'so') + .02, W_('door', 'ran') + .02, .09, .28); put('RAN jump', whoosh(.5, 250, 4500), W_('door', 'ran') - .06, .32); put('DOOR shut', splice(slam(), boom(.8, 54), .6), S['door']['e'] + .02, .42)
h = W_('white', 'nothing'); put('quiet', gring(880, 1.4), W_('white', 'behind') - .02, .1); put('NOTHING', splice(boom(1.6, 36), notes([392], .5), .2), h - .02, .4); put('paper', page(.5), W_('white', 'white') - .05, .26)
put('pencil a', write(.7), s('line') - .02, .2); put('LINE hit', splice(boom(.8, 62), gring(659, .7), .4), W_('line', 'one') - .02, .3); put('pencil b', write(.5), W_('line', 'in') - .02, .24); put('TOWN hit', boom(1.0, 48), W_('line', 'town') - .02, .36)
steps('run p', 0, W_('words', 'under') + .06, W_('words', 'said') - .04, .11, .2); put('pencil c', write(.8), W_('words', 'every') - .05, .16); [put('PAGE %d' % j, splice(page(.35), boom(.6, 66 - 6 * j), .8), W_('words', w_) - .05, .36, (-.3, .3, 0)[j]) for j, w_ in enumerate(('jar', 'train', 'boy'))]; put('jar cork', pop(320), W_('words', 'jar') + .1, .2); put('train toot', horn(), W_('words', 'train') + .06, .1); put('music box', notes([784, 659, 587], .13), W_('words', 'boy') + .1, .16)
put('zoom out', whoosh(1.2, 150, 2600), W_('truth', 'we') + .02, .26); put('riser s', swell(.55), W_('truth', 'story') - .57, .26); h = W_('truth', 'story'); put('STORY hit', splice(boom(2.0, 30), page(.5), .3), h - .03, .56); put('harp', notes([523, 659, 784, 1046], .09), h + .14, .15)
# act 5: somebody is telling it
loop('scribble', lambda k: write(.34), s('told') + .02, S['told']['e'], .34, .22); put('SOMEBODY', splice(boom(1.1, 44), roller(.6), .4), W_('told', 'somebody') - .02, .4); put('NOW', splice(boom(.9, 54), thud(1.), .6), W_('told', 'now') - .02, .34)
put('rib q', ribbit(), W_('frog', 'waffles') + .14, .28); h = W_('frog', 'you'); put('riser y', swell(.5), h - .5, .22); put('EYES hit', splice(boom(1.6, 36), gring(1046, 1.0), .35), h - .03, .54); put('heart', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), W_('frog', 'not') - .04, .26)
put('PARTY', splice(cheer(.9), notes([523, 659, 784], .08), .5), s('you') - .02, .16); put('MOVE', splice(boom(.7, 66), click(1300), .6), W_('you', 'move') - .02, .3); put('LEAVE', whoosh(.4, 3000, 300), W_('you', 'leave') - .1, .16); h = W_('you', 'freeze'); put('FREEZE', splice(boom(1.1, 46), ice(), .7), h - .02, .48)
put('breath', wind(.5), s('why'), .08); h = W_('why', 'answer'); put('ANSWER', notes([392, 523], .1), h - .02, .2); put('riser z', swell(.5), W_('why', 'you') - .52, .26); h = W_('why', 'you'); put('YOU hit', splice(boom(1.8, 34), trom(), .25), h - .03, .56); put('cheer y', cheer(1.0), h + .12, .22)
# act 6: again
put('rewind', nrm(slide(300, 1800, .3)[::-1]), W_('watch', 'again') - .1, .14); [put('RING %d' % j, splice(thud(1), gring(1175 + 110 * j, .4), .4), W_('watch', w_) - .04, .32, (-.3, .3, 0, .2)[j]) for j, w_ in enumerate(('looks', 'you', 'every', 'shot'))]; h = W_('watch', 'knew'); put('rib w', ribbit(), h + .22, .3); put('KNEW wink', splice(boom(1.0, 50), ding(), .8), h - .02, .4)
put('take', whoosh(.35, 300, 2800), W_('pencil', 'take') - .06, .2); put('PENCIL', splice(boom(1.0, 52), knock(), .5), W_('pencil', 'pencil') - .02, .42)
put('lean', creak(), s('next') + .05, .1); put('NEXT', splice(boom(.9, 58), notes([523, 784], .1), .5), W_('next', 'next') - .02, .34); put('wait', tick(0), W_('next', 'next') + .36, .2)
put('LAST line', write(.5), s('loop') + .02, .3); put('riser l', swell(.5), s('loop') + .12, .24); put('LOOP hit', boom(.6, 60), s('loop') + .6, .26)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('guy', 'nico', 'gran', 'sign', 'press', 'door', 'watch'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('hook', 'why') - 0.13, W_('hook', 'why') - .03), (W_('rain', 'broccoli') - 0.13, W_('rain', 'broccoli') - .03), (W_('guy', 'lamp') - 0.13, W_('guy', 'lamp') - .03), (W_('nico', 'one') - 0.13, W_('nico', 'one') - .03), (W_('gran', 'please') - 0.13, W_('gran', 'please') - .03), (W_('statue', 'shh') - 0.13, W_('statue', 'shh') - .03), (W_('sign', 'never') - 0.13, W_('sign', 'never') - .03), (W_('ask', 'why') - 0.2, W_('ask', 'why') - .03), (W_('stop', 'soup') - 0.13, W_('stop', 'soup') - .03), (W_('crack', 'cracked') - 0.2, W_('crack', 'cracked') - .03), (W_('march', 'whale') - 0.13, W_('march', 'whale') - .03), (W_('all', 'family') - 0.13, W_('all', 'family') - .03), (W_('press', 'buttons') - 0.13, W_('press', 'buttons') - .03), (W_('grav', 'go') - 0.13, W_('grav', 'go') - .03), (W_('rules', 'once') - 0.13, W_('rules', 'once') - .03), (W_('door', 'ran') - 0.13, W_('door', 'ran') - .03), (W_('white', 'nothing') - 0.13, W_('white', 'nothing') - .03), (W_('line', 'town') - 0.13, W_('line', 'town') - .03), (W_('words', 'jar') - 0.13, W_('words', 'jar') - .03), (W_('truth', 'story') - 0.2, W_('truth', 'story') - .03), (W_('told', 'now') - 0.13, W_('told', 'now') - .03), (W_('frog', 'you') - 0.2, W_('frog', 'you') - .03), (W_('you', 'freeze') - 0.13, W_('you', 'freeze') - .03), (W_('why', 'you') - 0.2, W_('why', 'you') - .03), (W_('watch', 'shot') - 0.13, W_('watch', 'shot') - .03), (W_('pencil', 'pencil') - 0.13, W_('pencil', 'pencil') - .03), (W_('next', 'next') - 0.13, W_('next', 'next') - .03), (e_('next') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (s('hook'), 0.97), (W_('hook', 'why'), 1.12), (s('rain'), 0.97), (W_('rain', 'broccoli'), 1.12), (s('guy'), 0.97), (W_('guy', 'lamp'), 1.12), (s('nico'), 0.97), (W_('nico', 'one'), 1.06), (s('gran'), 0.97), (W_('gran', 'please'), 1.1), (s('statue'), 0.93), (W_('statue', 'shh'), 1.0), (s('sign'), 0.97), (W_('sign', 'never'), 1.12), (s('ask'), 0.9), (W_('ask', 'why'), 1.14), (s('stop'), 0.93), (W_('stop', 'soup'), 1.0), (s('crack'), 0.93), (W_('crack', 'cracked'), 1.14), (s('march'), 0.99), (W_('march', 'whale'), 1.1), (s('all'), 0.99), (W_('all', 'family'), 1.12), (s('press'), 0.97), (W_('press', 'buttons'), 1.14), (s('grav'), 0.97), (W_('grav', 'go'), 1.12), (s('rules'), 1.0), (W_('rules', 'once'), 1.14), (s('door'), 0.97), (W_('door', 'ran'), 1.12), (s('white'), 0.86), (W_('white', 'nothing'), 0.92), (s('line'), 0.86), (W_('line', 'town'), 0.96), (s('words'), 0.92), (W_('words', 'jar'), 1.0), (s('truth'), 0.9), (W_('truth', 'story'), 1.12), (s('told'), 0.9), (W_('told', 'now'), 1.02), (s('frog'), 0.88), (W_('frog', 'you'), 1.08), (s('you'), 0.97), (W_('you', 'freeze'), 1.1), (s('why'), 0.9), (W_('why', 'you'), 1.14), (s('watch'), 0.97), (W_('watch', 'shot'), 1.08), (s('pencil'), 0.92), (W_('pencil', 'pencil'), 1.04), (s('next'), 0.88), (W_('next', 'next'), 1.0), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

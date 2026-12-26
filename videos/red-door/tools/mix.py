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
# act 1: every door is wrong
put('latch 0', door(.4), .0, .3); put('sea in', sea(1.6), .05, .34); put('riser', swell(.36), W_('hook', 'else') - .4, .24); put('ELSE splash', splice(boom(1.0, 56), wave(1.0), .7), W_('hook', 'else') - .02, .46); put('fish', bubbles(.9), W_('hook', 'else') + .1, .16)
put('latch 1', door(.35), s('boat') + .02, .24); put('waves', wave(1.5), W_('boat', 'you') - .1, .26); h = W_('boat', 'boat'); put('BOAT hit', splice(boom(1.0, 58), horn(.5), .2), h + .2, .24); put('gull', slide(1500, 900, .22), h + .24, .12, .5)
steps('guy run', 0, s('guy') + .05, W_('guy', 'monday') - .15, .12, .17); [put('guy door %d' % j, door(.22), s('guy') + .25 + j * .52, .2, (-.5, -.2, .2, .5)[j]) for j in range(3)]; h = W_('guy', 'monday'); put('MONDAY boing', splice(boom(.8, 70), boing(), .5), h - .02, .4); put('drip', drop(), h + .3, .16)
put('hello pop', pop(420), W_('nico', 'nico') - .03, .22); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .42, -.3); put('zoom door', whoosh(.4, 200, 2600), W_('nico', 'red') - .36, .2); h = W_('nico', 'red'); put('RED knock', thud(.95), h + .12, .5); put('RED hum', gring(220, 1.1), h, .14)
# act 2: what others found
put('oven', door(.35), W_('gran', 'opened') - .02, .26); put('snow wind', wind(1.4), W_('gran', 'oven') - .1, .24); h = W_('gran', 'penguin'); put('PENGUIN hit', splice(boom(.8, 74), quack(), .7), h - .02, .4); loop('waddle', lambda k: slide(240, 420, .08), h + .2, S['gran']['e'] + .1, .16, .12)
put('latch 2', door(.3), W_('teacher', 'opened'), .26); put('falling', slide(1300, 300, .5), W_('teacher', 'fell') - .04, .2); h = W_('teacher', 'sea'); put('SEA splash', splice(boom(1.0, 52), crash(1.1), .8), h - .02, .5)
put('lock', latch(), W_('mayor', 'locked'), .3); put('fridge open', splice(latch(), whoosh(.4, 300, 3000), .6), W_('mayor', 'lives') - .06, .26); put('fridge hum', buzz(1.0, 100), W_('mayor', 'lives') + .1, .07); h = W_('mayor', 'fridge'); put('FRIDGE hit', splice(boom(.9, 60), gring(1760, .9), .3), h - .02, .4); loop('teeth', lambda k: tick(k), h + .1, S['mayor']['e'] + .1, .1, .07)
h = W_('rule', 'never'); put('chains', nrm(np.concatenate([click(2200 + 200 * j) for j in (0, 3, 1, 4, 2)])), s('rule') + .1, .22); put('NEVER hit', splice(boom(.9, 58), gring(392, 1.0), .4), h - .02, .4); put('riser b', swell(.36), W_('rule', 'red') - .4, .22); put('RED boom', splice(stomp(1), growl(.7, 52), .3), W_('rule', 'red') - .02, .46)
# act 3: it follows
put('crickets', chirp(), s('three') + .02, .08, .5); put('night wind', wind(1.3), s('three') - .02, .12); h = W_('three', 'three'); three('KNOCK', (h - .01, h + .18, h + .37), .56)
steps('run', 0, s('follow') + .02, W_('follow', 'school') - .08, .14, .15); [put('hop %d' % j, thud(1.2), s('follow') + .1 + j * .24, .2, .3) for j in range(3)]; put('SCHOOL bell', gring(1175, .4), W_('follow', 'school') - .04, .2); put('BEACH wave', splice(boom(.5, 80), wave(.7), .8), W_('follow', 'beach') - .04, .3); put('bath', bubbles(1.0), W_('follow', 'even') - .02, .2); h = W_('follow', 'bathtub'); put('BATH knock', splice(thud(.9), wave(.7), .5), h - .02, .46)
put('hush', wind(1.4), s('nobody') - .02, .1); h = W_('nobody', 'nobody'); put('NOBODY hit', splice(boom(.9, 54), notes([330, 311], .14), .45), h - .02, .36); [put('shrug %d' % j, cloth(.5), h + .04 + j * .07, .1, (-.5, -.2, .2, .5)[j]) for j in range(4)]
put('latch 3', door(.3), W_('wrong', 'opened') - .02, .26); put('vortex', roller(.8, 90), W_('wrong', 'the') - .05, .26); h = W_('wrong', 'wrong'); put('WRONG drop', splice(boom(1.1, 46), drain(.8), .45), h - .03, .5); put('fall wind', whoosh(.6, 300, 4200, .4), h + .04, .22)
# act 4: a thousand doors
put('riser c', swell(.4), W_('hall', 'thousand') - .44, .26); h = W_('hall', 'thousand'); put('THOUSAND boom', splice(stomp(1), notes([147, 185, 220], .12), .45), h - .02, .52); [put('far door %d' % j, latch(), h + .3 + j * .13, .14, (-.6, .5, -.3, .6, -.5, .2)[j]) for j in range(6)]
put('latch 4', door(.2), s('dino') - .1, .22); h = W_('dino', 'dinosaur'); put('DINO roar', splice(roar(.8), boom(.7, 50), .5), h + .02, .5); h = W_('dino', 'volcano'); put('latch 5', door(.2), h - .12, .2); put('VOLCANO boom', splice(boom(1.1, 42), rubble(.9), .6), h - .01, .5); put('sizzle', nrm(rain(.5) * np.exp(-3 * T(.5))), h + .1, .12); put('latch 6', door(.24), W_('dino', 'the') - .08, .22); h = W_('dino', 'fridge'); put('FRIDGE ding', splice(boom(.6, 76), gring(1760, .7), .4), h - .02, .32); put('hi', pop(620), h + .14, .14)
loop('doors go by', lambda k: latch(), s('years') + .05, W_('years', 'years') - .15, .16, .12); loop('clock', lambda k: tick(k), s('years') + .05, S['years']['e'], .1, .06); h = W_('years', 'years'); put('YEARS hit', splice(boom(1.0, 52), slide(500, 240, .5), .4), h - .02, .4); put('beard', cloth(.5), h - .1, .14)
h = W_('lights', 'out'); put('lights hum', buzz(.6, 100), s('lights'), .08); put('OUT', splice(off(0), boom(1.0, 46), .6), h - .02, .46); o = W_('lights', 'one'); [put('off %d' % j, off(j + 1), o + j * .22, .4 + .03 * j, (.3, -.3, 0)[j]) for j in range(3)]
put('dark', roller(1.1, 48), s('knock') - .05, .2); put('heart', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), s('knock') + .05, .28); h = W_('knock', 'three'); three('KNOCK b', (h - .01, h + .16, h + .33), .5, .9)
put('RED low', splice(boom(1.2, 42), growl(.9, 48), .4), W_('here', 'red') - .02, .5); put('steps in', cloth(.5), W_('here', 'found') - .1, .1); h = W_('here', 'here'); put('HERE hit', splice(boom(1.0, 48), gring(311, 1.0), .35), h - .02, .44)
put('ribbit b', ribbit(), W_('back', 'waffles') + .1, .34, -.2); put('hop', splice(boing(), pop(300), .4), W_('back', 'scared') + .02, .16); h = W_('back', 'knocked'); put('FROG knock 1', splice(thud(1.3), pop(260), .5), h - .02, .44); put('FROG knock 2', splice(thud(1.3), pop(280), .5), h + .13, .44); put('FROG knock 3', splice(thud(1.2), pop(300), .5), W_('back', 'back') + .02, .5)
# act 5: home
put('hush 2', wind(1.3), s('voice') - .02, .08); put('warm hum', notes([262, 330, 392], .2), W_('voice', 'voice') - .05, .14); h = W_('voice', 'dinner'); put('DINNER chime', splice(boom(.8, 70), notes([392, 494, 587, 784], .09), .7), h - .02, .3)
put('RED opens', door(.6), W_('home', 'opened') - .02, .32); put('light', swell(.5), W_('home', 'home') - .54, .22); h = W_('home', 'home'); put('HOME chord', splice(boom(1.2, 60), notes([262, 330, 392, 523, 659], .05), .8), h - .02, .46); put('sparkle', tinkle(1.2), h + .08, .14)
put('fire', nrm(rain(1.6) * .5), s('chair') - .05, .05); put('MOM', notes([392, 494], .1), W_('chair', 'mom') - .02, .16); put('DAD', notes([330, 415], .1), W_('chair', 'dad') - .02, .16); put('EMPTY', splice(boom(.9, 54), notes([294, 277], .16), .5), W_('chair', 'empty') - .02, .32); h = W_('chair', 'name'); put('NAME chime', splice(boom(.9, 62), notes([523, 494, 392], .13), .7), h - .02, .34); put('sob', sob(), h + .22, .1)
h = W_('truth', 'hunting'); three('MOM knock', (h - .4, h - .2, h), .34, 1.1); put('riser d', swell(.42), W_('truth', 'looking') - .46, .24); h = W_('truth', 'looking'); put('LOOKING hit', splice(boom(1.2, 48), notes([262, 392, 523, 659], .06), .6), h - .02, .5); put('tear', drop(), h + .3, .16)
[put('night %d' % j, thud(1.1), W_('nights', w_) - .01, .34) for j, w_ in enumerate(('knocked', 'every', 'night'))]; loop('scratch', lambda k: whoosh(.09, 1500, 5200), W_('nights', 'for'), W_('nights', 'three') - .06, .11, .1); h = W_('nights', 'three'); put('THREE hit', splice(boom(1.2, 46), notes([220, 262, 330], .1), .5), h - .02, .46)
# act 6: somebody is knocking
put('spoon', gring(1900, .4), s('soup') + .06, .1); put('bubble pot', bubbles(1.2), s('soup') + .1, .1); h = W_('soup', 'warm'); put('WARM chord', splice(boom(.9, 66), notes([392, 494, 587, 784], .07), .8), h - .02, .24); put('ribbit c', ribbit(), h + .3, .18, .4)
put('rewind', nrm(slide(300, 1800, .3)[::-1]), W_('watch', 'again') - .1, .14); [put('RING %d' % j, splice(thud(1), gring(880 + 110 * j, .5), .4), W_('watch', w_) - .04, .34, (-.3, .3, 0)[j]) for j, w_ in enumerate(('the', 'is', 'single'))]; h = W_('watch', 'shot'); put('SHOT hit', splice(boom(.9, 58), gring(740, .8), .35), h - .02, .34); put('EVERY tick', click(1800), W_('watch', 'every') - .02, .2)
put('YOU hit', boom(.9, 66), W_('you', 'you') - .02, .34); put('doors ajar', door(.3), W_('you', 'door') - .1, .18, .4); h = W_('you', 'scares'); put('SCARES hit', splice(boom(1.0, 54), growl(.6, 58), .35), h - .02, .42)
put('hush 3', wind(1.6), s('open') - .02, .1); put('warm hum 2', notes([262, 330], .22), W_('open', 'loves') - .05, .14); h = W_('open', 'knocking'); three('LAST KNOCK', (h - .02, h + .16, h + .34), .7, .88)
put('LAST door', door(.6), s('loop') - .06, .36); put('light 2', swell(.36), s('loop') - .04, .24); put('sea loop', sea(.8), s('loop') + .26, .34)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('guy', 'nico', 'gran', 'mayor', 'dino', 'watch', 'you'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('hook', 'else') - 0.12, W_('hook', 'else') - .03), (W_('boat', 'boat') - 0.12, W_('boat', 'boat') - .03), (W_('guy', 'monday') - 0.12, W_('guy', 'monday') - .03), (W_('nico', 'red') - 0.14, W_('nico', 'red') - .03), (W_('gran', 'penguin') - 0.12, W_('gran', 'penguin') - .03), (W_('teacher', 'sea') - 0.12, W_('teacher', 'sea') - .03), (W_('mayor', 'fridge') - 0.12, W_('mayor', 'fridge') - .03), (W_('rule', 'red') - 0.12, W_('rule', 'red') - .03), (W_('three', 'three') - 0.16, W_('three', 'three') - .03), (W_('follow', 'bathtub') - 0.12, W_('follow', 'bathtub') - .03), (W_('nobody', 'nobody') - 0.14, W_('nobody', 'nobody') - .03), (W_('wrong', 'wrong') - 0.14, W_('wrong', 'wrong') - .03), (W_('hall', 'thousand') - 0.14, W_('hall', 'thousand') - .03), (W_('years', 'years') - 0.12, W_('years', 'years') - .03), (W_('lights', 'out') - 0.14, W_('lights', 'out') - .03), (W_('knock', 'three') - 0.2, W_('knock', 'three') - .03), (W_('here', 'here') - 0.14, W_('here', 'here') - .03), (W_('back', 'back') - 0.12, W_('back', 'back') - .03), (W_('voice', 'dinner') - 0.12, W_('voice', 'dinner') - .03), (W_('home', 'home') - 0.14, W_('home', 'home') - .03), (W_('chair', 'empty') - 0.12, W_('chair', 'empty') - .03), (W_('chair', 'name') - 0.14, W_('chair', 'name') - .03), (W_('truth', 'looking') - 0.16, W_('truth', 'looking') - .03), (W_('nights', 'three') - 0.14, W_('nights', 'three') - .03), (W_('soup', 'warm') - 0.12, W_('soup', 'warm') - .03), (W_('you', 'scares') - 0.14, W_('you', 'scares') - .03), (W_('open', 'knocking') - 0.18, W_('open', 'knocking') - .03), (e_('open') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (W_('hook', 'else'), 1.09), (s('boat'), 0.97), (W_('boat', 'boat'), 1.09), (s('guy'), 0.97), (W_('guy', 'monday'), 1.09), (s('nico'), 0.97), (W_('nico', 'red'), 1.09), (s('gran'), 0.97), (W_('gran', 'penguin'), 1.09), (s('teacher'), 0.97), (W_('teacher', 'sea'), 1.12), (s('mayor'), 0.97), (W_('mayor', 'fridge'), 1.09), (s('rule'), 0.97), (W_('rule', 'red'), 1.09), (s('three'), 0.88), (W_('three', 'three'), 1.09), (s('follow'), 0.97), (W_('follow', 'bathtub'), 1.09), (s('nobody'), 0.92), (W_('nobody', 'nobody'), 1.09), (s('wrong'), 0.97), (W_('wrong', 'wrong'), 1.12), (s('hall'), 0.97), (W_('hall', 'thousand'), 1.12), (s('dino'), 0.97), (W_('dino', 'volcano'), 1.14), (s('years'), 0.97), (W_('years', 'years'), 1.09), (s('lights'), 0.88), (W_('lights', 'out'), 1.09), (s('knock'), 0.84), (W_('knock', 'three'), 1.02), (s('here'), 0.97), (W_('here', 'here'), 1.12), (s('back'), 0.97), (W_('back', 'back'), 1.09), (s('voice'), 0.88), (W_('voice', 'dinner'), 1.02), (s('home'), 0.9), (W_('home', 'home'), 1.06), (s('chair'), 0.9), (W_('chair', 'name'), 1.02), (s('truth'), 0.9), (W_('truth', 'looking'), 1.12), (s('nights'), 0.9), (W_('nights', 'three'), 1.09), (s('soup'), 0.92), (W_('soup', 'warm'), 1.02), (s('watch'), 0.97), (W_('watch', 'every'), 1.09), (s('you'), 0.97), (W_('you', 'scares'), 1.09), (s('open'), 0.9), (W_('open', 'knocking'), 1.1), (s('loop'), 1.0), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

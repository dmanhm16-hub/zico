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
# act 1: everybody has one
put('beep 0', beep(1175), .02, .16); put('riser', swell(.6), W_('hook', 'copy') - .62, .26); put('COPY hit', splice(boom(1.0, 60), beep(988, 3), .5), W_('hook', 'copy') - .02, .5); [put('pop %d' % j, pop(380 + 70 * j), W_('hook', 'copy') + .1 + j * .08, .16, (-.6, .5, -.2, .3)[j]) for j in range(4)]
steps('march', 0, s('work'), W_('work', 'homework') - .3, .14, .24); put('WORK case', splice(thud(1), latch(), .6), W_('work', 'work') - .02, .26); loop('scratch', lambda k: brush(), W_('work', 'homework') - .1, W_('work', 'even') - .05, .1, .12); put('HOME ding', ding(), W_('work', 'homework') + .22, .14); h = W_('work', 'broccoli'); put('fork', clang(.3, 900), h - .3, .05); put('BROCCOLI hit', splice(boom(.9, 66), munch(), .8), h + .06, .36)
put('snore', snore(), W_('guy', 'asleep') - .1, .24, -.2); put('creak', creak(), s('guy') + .05, .08); h = W_('guy', 'married'); put('bells', notes([523, 659, 784, 1046], .1), W_('guy', 'his') + .05, .2); put('MARRIED hit', splice(boom(1.0, 62), gring(1046, 1.1), .6), h - .02, .46); put('cheer w', cheer(.9), h + .1, .2)
put('hello pop', pop(420), W_('nico', 'nico') - .03, .22); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .4, -.3); loop('sweep', lambda k: brush(), s('nico') + .05, S['nico']['e'], .35, .09); h = W_('nico', 'cleans'); put('CLEANS hit', splice(boom(.6, 80), brush(), .5), h - .02, .24)
# act 2: what they do
put('bell', clang(.7, 900), s('gran') - .02, .2); h = W_('gran', 'bear'); put('BEAR roar', splice(roar(.7), boom(.8, 52), .7), h - .03, .46); h = W_('gran', 'won'); put('WON punch', splice(punch_hit(), boom(1.2, 46), .8), h - .1, .56); put('crowd won', cheer(1.1), h + .05, .26); put('bell b', clang(.9, 900), h + .24, .2)
[put('SIX %d' % j, splice(thud(1 + .08 * j), beep(880 + 90 * j, 1), .5), W_('teacher', 'six') - .06 + j * .07, .28, (-.5, .5, -.3, .3, .6, 0)[j]) for j in range(6)]; h = W_('teacher', 'tests'); put('riser t', swell(.35), h - .36, .18); put('TESTS fall', splice(boom(.9, 58), cloth(.6), .8), h - .02, .44); [put('page %d' % j, flap(), h + .1 + j * .08, .15, (-.6, .5, -.2, .4)[j]) for j in range(4)]
put('BETTER', notes([523, 659, 784], .08), W_('mayor', 'better') - .02, .22); h = W_('mayor', 'kept'); put('KEPT hit', boom(.7, 60), h - .02, .38); put('cheer m', cheer(.8), h + .08, .15)
put('zoom ear', whoosh(.4, 300, 3600), W_('ear', 'blue') - .34, .2); h = W_('ear', 'blue'); put('BLUE on', splice(beep(1568, 2), boom(.8, 54), .8), h - .03, .4); put('EAR', gring(1568, .8), W_('ear', 'ear') - .02, .18); put('hum e', buzz(.8, 200), h, .05)
h = W_('rule', 'never'); put('NEVER hit', splice(boom(1.2, 44), growl(.7, 52), .3), h - .02, .44); [put('blip %d' % j, beep(1046 + 90 * j, 1), h - .06 + j * .13, .2, -.5 + .2 * j) for j in range(6)]
# act 3: the one that cried
put('birds', chirp(), s('morning'), .1); h = W_('morning', 'crying'); put('SOB', splice(sob(), notes([294], .2), .3), h - .04, .3); put('drip', drop(), h + .4, .16); h = W_('morning', 'robots'); put('CAN NOT', splice(boom(1.1, 46), gring(311, .9), .4), h - .02, .4); put('drip b', drop(), W_('morning', 'cry') + .06, .22)
put('door slam', splice(slam(), whoosh(.4, 200, 3000), .5), W_('ran', 'and') - .02, .4); steps('run', 0, W_('ran', 'and') + .1, S['ran']['e'] + .1, .1, .24); put('RAN hit', boom(.9, 60), W_('ran', 'ran') - .02, .32)
put('up', whoosh(.5, 300, 4000), s('chase') - .08, .26); loop('tiles', lambda k: splice(knock(), crunch(), .5), s('chase') + .05, W_('chase', 'into') - .05, .11, .2); h = W_('chase', 'neon'); put('NEON hit', splice(boom(1.0, 54), zap(.5), .6), h - .03, .44); put('horn', horn(.5), W_('chase', 'city') + .06, .13, .5)
put('hum d', buzz(1.6, 60), s('door'), .08); h = W_('door', 'factory'); put('FACTORY hit', splice(boom(1.3, 42), clang(1.0, 110), .5), h - .02, .44); h = W_('door', 'windows'); put('WINDOWS', splice(boom(1.3, 38), growl(.9, 46), .4), h - .02, .42)
# act 4: ten thousand
h = W_('me', 'me'); put('ME lamp', splice(lamp(1.), gring(523, .6), .3), h - .1, .4); put('TEN lamp', lamp(1.1), W_('me', 'ten') - .05, .4); h = W_('me', 'ten', 1); put('TEN b', splice(boom(1.4, 40), whoosh(.7, 150, 3000), .5), h - .04, .5); [put('lamp %d' % j, lamp(1.1 + .06 * j), h + .02 + j * .085, .3 - .02 * j, (-.4, .4)[j % 2]) for j in range(9)]; put('OF ME', gring(262, 1.0), W_('me', 'me', 2) - .02, .2)
loop('servo', lambda k: servo(.22, 260 + 70 * (k % 3)), s('belt') - .1, W_('belt', 'a', 2) - .1, .24, .13); put('BELT', splice(roller(.8), thud(1), .6), W_('belt', 'belt') - .02, .26); h = W_('belt', 'shoes'); put('SHOES fall', splice(boom(.8, 60), rubble(.7), .8), h - .02, .38); [put('shoe %d' % j, knock(), h + .1 + j * .07, .16, (-.5, .4, -.1, .6)[j]) for j in range(4)]
h = W_('belt', 'machine'); put('MACHINE', splice(servo(.4, 200), clang(.4, 200), .5), h - .02, .24); h = W_('belt', 'frogs'); put('FROGS hit', splice(boom(.8, 66), ribbit(), .9), h - .02, .44); [put('frog %d' % j, ribbit(), h + .12 + j * .1, .16, (-.6, .5, -.3, .3)[j]) for j in range(4)]
put('hush', wind(1.4), s('photo'), .1); put('music box', notes([784, 659, 587, 494], .2), W_('photo', 'photo') - .02, .18); h = W_('photo', 'hospital'); put('heart m', beep(988, 1), h - .1, .12); put('heart n', beep(988, 1), h + .4, .12); h = W_('photo', 'alone'); put('ALONE hit', splice(boom(1.3, 42), notes([311, 370], .1), .4), h - .02, .4)
# act 5: who is who
put('turn', cloth(.5), W_('turn', 'turned'), .2); h = W_('turn', 'no'); put('riser u', swell(.5), h - .5, .22); put('NO LIGHT', splice(boom(1.3, 44), gring(440, .9), .4), h - .03, .5)
put('hand', cloth(.5), W_('mine', 'touched') - .04, .14); put('heart', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), W_('mine', 'touched') + .3, .28); put('heart b', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), W_('mine', 'ear') + .16, .3); h = W_('mine', 'blue'); put('ZOOM blue', splice(beep(1568, 2), boom(1.5, 38), .9), h - .03, .56); put('hum m', buzz(1.0, 100), h + .1, .1)
put('NEVER', splice(boom(.9, 48), notes([262, 311], .1), .4), W_('truth', 'never') - .02, .3); h = W_('truth', 'copy'); put('riser v', swell(.6), h - .6, .28); put('TRUTH hit', splice(boom(1.7, 34), beep(784, 3), .5), h - .05, .64); [put('wave %d' % j, off(-j), h + .06 + j * .06, .2, (-.5, .5)[j % 2]) for j in range(8)]
put('box b', notes([659, 784, 659, 523], .22), s('sick') + .05, .17); put('BUILT', splice(servo(.4, 340), ding(), .5), W_('sick', 'built') - .02, .24); put('kite', wind(1.0), W_('sick', 'outside') - .1, .13); h = W_('sick', 'play'); put('PLAY', notes([523, 659, 784, 988], .07), h - .02, .28)
h = W_('off', 'turn'); put('TURN', splice(boom(.8, 50), latch(), .6), h - .02, .28); h = W_('off', 'off'); put('riser o', swell(.4), h - .42, .2); put('OFF hit', splice(boom(1.4, 38), gring(294, 1.0), .4), h - .03, .54)
put('breath', wind(.6), s('hug'), .1); h = W_('hug', 'broke'); put('BROKE snap', splice(splice(glass(.7), punch_hit(), .8), boom(1.2, 46), .8), h - .03, .56); [put('bit %d' % j, click(1600 - 160 * j), h + .24 + j * .09, .14, (-.5, .5, 0)[j]) for j in range(3)]; h = W_('hug', 'friend'); put('FRIEND chord', splice(boom(1.0, 60), notes([262, 330, 392, 523, 659], .05), .8), h - .02, .42)
# act 6: and you
h = W_('two', 'two'); put('TWO', splice(boom(.7, 72), notes([392, 523], .08), .6), h - .02, .28); h = W_('two', 'broccoli'); put('BROCCOLI b', splice(boom(.8, 66), trom(), .5), h - .02, .36); put('chew', munch(), h + .3, .2)
put('rewind', nrm(slide(300, 1800, .3)[::-1]), W_('watch', 'again') - .1, .14); [put('RING %d' % j, splice(thud(1), beep(1175 + 110 * j, 1), .5), W_('watch', w_) - .04, .32, (-.3, .3, 0, .2)[j]) for j, w_ in enumerate(('behind', 'blue', 'every', 'shot'))]
put('YOU hit', boom(.9, 66), W_('you', 'you') - .02, .34); put('tilt', servo(.5, 220), W_('you', 'touch') - .02, .18); h = W_('you', 'ear'); put('EAR b', splice(boom(1.0, 48), beep(988, 1), .4), h - .02, .38)
put('hum w', buzz(1.6, 60), s('warm') - .1, .09); h = W_('warm', 'warm'); put('WARM hit', splice(boom(1.6, 36), beep(1568, 2), .4), h - .02, .5)
put('LAST beep', beep(1175), s('loop') + .02, .24); put('riser z', swell(.3), s('loop') + .02, .2)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('guy', 'nico', 'gran', 'mayor', 'belt', 'watch', 'you'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('hook', 'copy') - 0.13, W_('hook', 'copy') - .03), (W_('work', 'broccoli') - 0.13, W_('work', 'broccoli') - .03), (W_('guy', 'married') - 0.13, W_('guy', 'married') - .03), (W_('gran', 'won') - 0.13, W_('gran', 'won') - .03), (W_('teacher', 'tests') - 0.13, W_('teacher', 'tests') - .03), (W_('mayor', 'kept') - 0.13, W_('mayor', 'kept') - .03), (W_('ear', 'blue') - 0.13, W_('ear', 'blue') - .03), (W_('rule', 'never') - 0.13, W_('rule', 'never') - .03), (W_('morning', 'robots') - 0.13, W_('morning', 'robots') - .03), (W_('ran', 'ran') - 0.13, W_('ran', 'ran') - .03), (W_('chase', 'neon') - 0.13, W_('chase', 'neon') - .03), (W_('door', 'windows') - 0.13, W_('door', 'windows') - .03), (W_('me', 'thousand') - 0.13, W_('me', 'thousand') - .03), (W_('belt', 'frogs') - 0.13, W_('belt', 'frogs') - .03), (W_('photo', 'alone') - 0.13, W_('photo', 'alone') - .03), (W_('turn', 'no') - 0.13, W_('turn', 'no') - .03), (W_('mine', 'blue') - 0.2, W_('mine', 'blue') - .03), (W_('truth', 'copy') - 0.2, W_('truth', 'copy') - .03), (W_('sick', 'play') - 0.13, W_('sick', 'play') - .03), (W_('off', 'off') - 0.13, W_('off', 'off') - .03), (W_('hug', 'friend') - 0.2, W_('hug', 'friend') - .03), (W_('two', 'broccoli') - 0.13, W_('two', 'broccoli') - .03), (W_('watch', 'shot') - 0.13, W_('watch', 'shot') - .03), (W_('you', 'ear') - 0.13, W_('you', 'ear') - .03), (W_('warm', 'warm') - 0.2, W_('warm', 'warm') - .03), (e_('warm') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (s('hook'), 0.97), (W_('hook', 'copy'), 1.09), (s('work'), 0.97), (W_('work', 'broccoli'), 1.12), (s('guy'), 0.97), (W_('guy', 'married'), 1.12), (s('nico'), 0.97), (W_('nico', 'cleans'), 1.06), (s('gran'), 0.97), (W_('gran', 'won'), 1.14), (s('teacher'), 0.97), (W_('teacher', 'tests'), 1.1), (s('mayor'), 0.97), (W_('mayor', 'kept'), 1.1), (s('ear'), 0.97), (W_('ear', 'blue'), 1.08), (s('rule'), 0.97), (W_('rule', 'never'), 1.1), (s('morning'), 0.93), (W_('morning', 'robots'), 1.12), (s('ran'), 0.97), (W_('ran', 'ran'), 1.14), (s('chase'), 0.97), (W_('chase', 'neon'), 1.12), (s('door'), 0.93), (W_('door', 'windows'), 1.02), (s('me'), 0.97), (W_('me', 'thousand'), 1.14), (s('belt'), 0.97), (W_('belt', 'frogs'), 1.12), (s('photo'), 0.86), (W_('photo', 'alone'), 0.95), (s('turn'), 0.97), (W_('turn', 'no'), 1.12), (s('mine'), 0.86), (W_('mine', 'blue'), 1.04), (s('truth'), 0.88), (W_('truth', 'copy'), 1.14), (s('sick'), 0.9), (W_('sick', 'play'), 1.04), (s('off'), 0.86), (W_('off', 'off'), 1.0), (s('hug'), 0.92), (W_('hug', 'friend'), 1.12), (s('two'), 0.97), (W_('two', 'broccoli'), 1.08), (s('watch'), 0.97), (W_('watch', 'shot'), 1.1), (s('you'), 0.97), (W_('you', 'ear'), 1.04), (s('warm'), 0.86), (W_('warm', 'warm'), 0.98), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

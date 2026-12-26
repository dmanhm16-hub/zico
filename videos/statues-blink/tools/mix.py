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
def blink(n, t, g=.3): put('blink %d' % n, shut(), t - .1, g); put('stone %d' % n, splice(grind(.42), boom(.6, 50), .55), t - .02, g * 1.15)
def achoo(): return nrm(np.concatenate([voice(np.linspace(420, 560, len(T(.12))), [(700, 200, 1), (1400, 300, .5)], .12, .3) * env(.12, .03, 1), flt(nz(.3), 900, 7000) * env(.3, .004, 5)]))
def sea(d=1.6, g=1): t = T(d); return nrm(flt(nz(d), 40, 420) * (.5 + .5 * t / d) + .35 * flt(nz(d), 500, 2600) * (t / d) ** 1.6)
def crash(d=1.7): t = T(d); return nrm(splice(boom(d, 40), nrm(flt(nz(d), 60, 1600) * np.exp(-2.2 * t)) + .5 * nrm(flt(nz(d), 1800, 9000) * np.exp(-3 * t)), .9))
# act 1: do not blink
put('stone hum', roller(1.0, 60), .0, .24); put('low wind', wind(1.2), .0, .14); put('riser', swell(.36), W_('hook', 'blink') - .4, .26); blink(1, W_('hook', 'blink') + .02, .42); put('BLINK boom', splice(stomp(1), gring(330, 1.1), .3), W_('hook', 'blink') + .04, .5); put('gasp', whoosh(.3, 700, 4200, .3), W_('hook', 'blink') + .22, .14)
blink(2, W_('closer', 'blink') + .06, .34); put('step boom', stomp(1.05), W_('closer', 'blink') + .2, .34); h = W_('closer', 'closer'); put('CLOSER hit', splice(boom(1.0, 52), growl(.7, 58), .35), h - .02, .42)
put('peg 1', click(1500), s('guy') + .05, .16, -.3); put('peg 2', click(1700), s('guy') + .2, .16, .3); put('buzz eyes', buzz(.7, 120), s('guy') + .3, .07); loop('teeth', lambda k: tick(k), W_('guy', 'not'), W_('guy', 'tuesday') - .1, .11, .08); put('stretch', squeak(.22, 1), W_('guy', 'blinked') + .1, .12); h = W_('guy', 'tuesday'); put('TUESDAY boing', splice(boom(.8, 70), boing(), .5), h - .02, .4); put('tear', drop(), h + .3, .16)
put('hello pop', pop(420), W_('nico', 'nico') - .03, .22); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .42, -.3); put('zoom frog', whoosh(.4, 300, 3000), W_('nico', 'never') - .3, .18); put('NEVER ding', splice(notes([784, 988, 1319], .07), boom(.6, 80), .4), W_('nico', 'never') - .02, .26); put('ribbit b', ribbit(), W_('nico', 'blinks') + .3, .2, .4)
# act 2: new guests
put('spoon 1', gring(1900, .4), s('gran') + .06, .1); blink(4, W_('gran', 'blinked') + .12, .34); put('sit', slam(), W_('gran', 'blinked') + .22, .26); loop('slurp', lambda k: slide(300, 800, .16), W_('gran', 'statue'), W_('gran', 'soup') - .08, .2, .1); h = W_('gran', 'soup'); put('SOUP hit', splice(boom(.9, 60), slide(240, 1100, .4), .5), h - .02, .4); put('spoon 2', gring(1500, .6), h + .2, .12)
put('sniff', whoosh(.4, 900, 4200, .8), s('teacher') + .02, .16); put('ACHOO', splice(achoo(), boom(.5, 90), .3), W_('teacher', 'sneezed') + .2, .17); blink(5, W_('teacher', 'sneezed') + .28, .22); h = W_('teacher', 'thirty'); put('THIRTY boom', splice(stomp(1), rubble(.9), .4), h + .04, .44); loop('chairs', lambda k: slam(), h + .16, S['teacher']['e'] - .1, .17, .13)
put('hm', notes([523, 659], .1), s('mayor') + .04, .05); put('shutter', nrm(np.concatenate([click(2600), np.zeros(int(.04 * SR)), click(1900)])), W_('mayor', 'selfie') + .2, .34); put('flash', whoosh(.3, 1500, 8000, .15), W_('mayor', 'selfie') + .22, .16); put('stone 5b', grind(.4), W_('mayor', 'selfie') + .3, .24); put('riser b', swell(.4), W_('mayor', 'behind') - .44, .26); h = W_('mayor', 'behind'); put('BEHIND boom', splice(stomp(1), horn(.4), .22), h - .02, .5); put('party', squeak(.22, 1), h + .3, .1)
put('sign', splice(slam(), knock(), .5), s('rule') - .02, .3); h = W_('rule', 'never'); put('NEVER hit', splice(boom(.9, 58), gring(392, 1.0), .4), h - .02, .42); put('riser c', swell(.3), W_('rule', 'eyes') - .34, .2); put('EYES hit', splice(boom(1.0, 50), shut(), .4), W_('rule', 'eyes') - .02, .42)
# act 3: the smallest one
put('crickets', chirp(), s('small') + .04, .1, .5); put('night wind', wind(1.4), s('small') - .02, .14); put('sad stone', notes([392, 349], .22), W_('small', 'statue') - .02, .12); put('curtain', cloth(.5), W_('small', 'outside') - .1, .12); h = W_('small', 'window'); put('WINDOW hit', splice(boom(1.0, 54), notes([330, 311], .14), .4), h - .02, .38)
put('heart', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), s('scared') + .02, .26); blink(6, W_('scared', 'one') - .06, .34); blink(7, W_('scared', 'closer') - .02, .4); put('CLOSER 2', splice(boom(.8, 50), growl(.5, 56), .3), W_('scared', 'closer') + .04, .42); put('scream', slide(700, 1500, .3), W_('scared', 'scared') + .1, .1); put('teeth 2', tick(1), W_('scared', 'so'), .08)
loop('brush', lambda k: whoosh(.14, 900, 4200), s('paint') + .12, W_('paint', 'mustache') - .02, .15, .09); put('giggle', notes([988, 1175, 988], .07), W_('paint', 'painted'), .12); h = W_('paint', 'mustache'); put('MUSTACHE hit', splice(boom(.8, 76), boing(), .5), h + .02, .3); put('splat', splat(.4), h + .2, .14)
put('morning', chirp(), s('bed') + .02, .16, .5); put('yawn', slide(320, 480, .3), s('bed') + .1, .08); blink(8, W_('bed', 'was') + .02, .34); put('riser d', swell(.36), W_('bed', 'bed') - .4, .26); h = W_('bed', 'bed'); put('BED boom', splice(stomp(1), creak(), .4), h - .02, .52); put('quack', quack(), h + .26, .2, .4)
put('hush', wind(1.4), s('weird') - .02, .1); put('secret', notes([330, 392, 370], .16), s('weird') + .08, .12); put('hand wave', whoosh(.25, 600, 2800), W_('weird', 'statue') - .1, .12); put('hand wave 2', whoosh(.25, 600, 2800), W_('weird', 'never'), .12); put('ME low', splice(boom(1.0, 50), notes([294], .1), .4), W_('weird', 'me') - .02, .36)
put('rise up', whoosh(.8, 200, 3200, .6), s('sea') + .02, .2); put('gulls', slide(1500, 900, .22), W_('sea', 'all') - .05, .1, .5); put('riser e', swell(.4), W_('sea', 'sea') - .44, .26); h = W_('sea', 'sea'); put('SEA boom', splice(boom(1.3, 46), wave(1.2), .6), h - .02, .52)
# act 4: where they went
put('empty wind', wind(1.5), s('gone') - .02, .16); put('leaf', cloth(.5), s('gone') + .3, .1); h = W_('gone', 'gone'); put('GONE boom', splice(boom(1.2, 48), drain(.7), .3), h - .02, .5); put('ribbit 2', ribbit(), h + .34, .16, -.4)
steps('run', 0, s('beach') + .05, W_('beach', 'beach'), .13, .16); put('shore', wave(1.4), W_('beach', 'beach') - .1, .2, .3); put('riser f', swell(.4), W_('beach', 'thousand') - .44, .24); h = W_('beach', 'thousand'); put('THOUSAND boom', splice(stomp(1), notes([196, 247, 294], .12), .4), h - .02, .5); put('chord', notes([392, 494, 587], .1), W_('beach', 'line') - .02, .12)
put('sea grows', sea(1.7), s('wave') - .02, .4); put('rumble', rumble(1.6), s('wave') + .02, .24); put('riser g', swell(.4), W_('wave', 'wave') - .44, .28); h = W_('wave', 'wave'); put('WAVE boom', splice(boom(1.2, 44), wave(1.1), .5), h - .02, .5); h = W_('wave', 'sky'); put('SKY boom', splice(boom(1.5, 38), thunder(1.2), .5), h - .02, .56)
put('warm stone', notes([262, 330, 392], .14), s('wall') + .05, .14); put('stone lock 1', knock(), W_('wall', 'building') - .1, .2, -.4); put('stone lock 2', slam(), W_('wall', 'building') + .16, .22, .4); put('riser h', swell(.44), W_('wall', 'wall') - .48, .3); h = W_('wall', 'wall'); put('WALL boom', splice(stomp(.95), notes([262, 392, 523], .06), .4), h - .02, .6)
# act 5: close your eyes
put('sea far', sea(1.7), s('hole') - .02, .22); h = W_('hole', 'hole'); put('HOLE boom', splice(boom(1.1, 48), gring(311, 1.0), .35), h - .02, .48); put('eyes pop', pop(700), W_('hole', 'looking') - .02, .22); put('eyes pop 2', pop(560), W_('hole', 'looking') + .12, .18, .4)
put('jump rock', splice(boom(.4, 90), step(), .5), s('yell') + .02, .24); put('riser i', swell(.36), W_('yell', 'close') - .4, .28); put('CLOSE hit', splice(boom(1.0, 56), shut(), .5), W_('yell', 'close') - .02, .46)
put('sea near', sea(2.4), s('town') - .02, .46); put('rumble 2', rumble(2.2), s('town') + .02, .24); [put('eyelid %d' % i, pop(300 + 40 * i), W_('town', 'closed') - .3 + i * .09, .12, (-.5, .5, -.2, .3, 0)[i]) for i in range(5)]; put('quiet hit', boom(.9, 50), W_('town', 'eyes') - .02, .32)
put('sea near 2', sea(2.4), s('still') - .02, .36); put('creak stone', grind(.4), W_('still', 'not') - .02, .14); put('heart 2', nrm(np.concatenate([boom(.28, 60), boom(.4, 52) * .8])), W_('still', 'move') + .1, .3); put('riser j', swell(.5), W_('still', 'looking') - .54, .26); h = W_('still', 'looking'); put('LOOKING hit', splice(boom(1.0, 52), gring(740, .9), .35), h - .02, .44)
put('sea top', sea(1.9), s('frog') - .02, .44); h = W_('frog', 'waffles'); put('WAFFLES hit', splice(boom(.9, 60), ribbit(), .7), h - .01, .48); put('ribbit c', ribbit(), W_('frog', 'blinks') + .16, .18, .4); put('hands', whoosh(.3, 300, 2600), W_('frog', 'covered') - .05, .24); put('clap', splice(shut(), pop(260), .5), W_('frog', 'eyes') + .08, .4)
put('CRASH', crash(1.7), W_('boom', 'boom') - .05, .8); put('crash low', boom(1.6, 36), W_('boom', 'boom') - .03, .6); put('stones hold', rubble(1.0), W_('boom', 'boom') + .06, .3); put('spray', nrm(rain(.8) * np.exp(-3 * T(.8))), W_('boom', 'boom') + .18, .16)
[put('drip %d' % i, drop(), s('dry') - .1 + i * .31, .13, (-.5, .4, -.2, .5, 0)[i]) for i in range(5)]; put('birds', chirp(), W_('dry', 'nobody') - .1, .14, .5); put('WET chime', splice(boom(.8, 72), notes([523, 659, 784, 1047], .06), .7), W_('dry', 'wet') - .02, .36); put('hooray', cheer(1.0), W_('dry', 'wet') + .1, .16)
put('calm sea', wave(1.4), s('gap') - .02, .14); put('tender', notes([392, 494, 587], .18), s('gap') + .1, .14); put('blink 9', shut(), W_('gap', 'with') - .08, .24); put('head turns', grind(.4), W_('gap', 'with') + .02, .24); h = W_('gap', 'mustache'); put('MUSTACHE 2', splice(boom(.9, 66), notes([523, 659, 784, 1047, 1319], .06), .7), h - .02, .42); put('hearts', tinkle(1.2), h + .1, .16)
# act 6: thank you
put('party 2', cheer(1.6), s('thank') + .02, .18); [put('wink %d' % i, pop(500 + 90 * i), W_('thank', 'blinks') - .02 + i * .12, .15, (-.4, .4, 0)[i]) for i in range(3)]; h = W_('thank', 'thank'); put('THANK chime', splice(boom(.9, 68), notes([659, 784, 988, 1319], .06), .7), h - .02, .38); put('confetti', tinkle(1.2, -1), h + .05, .14)
put('YOU hit', boom(.9, 66), W_('you', 'you') - .02, .34); put('riser k', swell(.36), W_('you', 'nine') - .4, .26); h = W_('you', 'nine'); put('NINE lids', shut(), h - .06, .3); put('NINE boom', splice(stomp(1), grind(.45), .4), h + .06, .48)
put('hush 3', wind(1.2), s('behind') + .02, .12); put('zoom in', whoosh(.6, 150, 2600, .7), s('behind') + .1, .18); put('riser l', swell(.4), W_('behind', 'behind') - .44, .32); h = W_('behind', 'behind'); put('BEHIND boom 2', splice(boom(1.4, 42), growl(1.0, 48), .4), h - .02, .58)
put('last lids', shut(), s('loop') + .02, .32); put('last stones', splice(grind(.42), boom(.6, 50), .5), s('loop') + .12, .32); put('hum loop', roller(.7, 60), s('loop') + .1, .16)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('guy', 'nico', 'gran', 'mayor', 'paint', 'yell', 'you'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('hook', 'blink') - 0.12, W_('hook', 'blink') - .03), (W_('closer', 'closer') - 0.1, W_('closer', 'closer') - .03), (W_('guy', 'tuesday') - 0.12, W_('guy', 'tuesday') - .03), (W_('nico', 'never') - 0.1, W_('nico', 'never') - .03), (W_('gran', 'soup') - 0.12, W_('gran', 'soup') - .03), (W_('teacher', 'thirty') - 0.14, W_('teacher', 'thirty') - .03), (W_('mayor', 'behind') - 0.12, W_('mayor', 'behind') - .03), (W_('rule', 'eyes') - 0.12, W_('rule', 'eyes') - .03), (W_('small', 'window') - 0.12, W_('small', 'window') - .03), (W_('scared', 'closer') - 0.1, W_('scared', 'closer') - .03), (W_('paint', 'mustache') - 0.12, W_('paint', 'mustache') - .03), (W_('bed', 'bed') - 0.12, W_('bed', 'bed') - .03), (W_('weird', 'me') - 0.14, W_('weird', 'me') - .03), (W_('sea', 'sea') - 0.14, W_('sea', 'sea') - .03), (W_('gone', 'gone') - 0.14, W_('gone', 'gone') - .03), (W_('beach', 'thousand') - 0.12, W_('beach', 'thousand') - .03), (W_('wave', 'sky') - 0.12, W_('wave', 'sky') - .03), (W_('wall', 'wall') - 0.16, W_('wall', 'wall') - .03), (W_('hole', 'hole') - 0.12, W_('hole', 'hole') - .03), (W_('yell', 'close') - 0.14, W_('yell', 'close') - .03), (W_('still', 'looking') - 0.16, W_('still', 'looking') - .03), (W_('dry', 'wet') - 0.12, W_('dry', 'wet') - .03), (W_('gap', 'mustache') - 0.14, W_('gap', 'mustache') - .03), (W_('thank', 'thank') - 0.12, W_('thank', 'thank') - .03), (W_('you', 'nine') - 0.14, W_('you', 'nine') - .03), (W_('behind', 'behind') - 0.18, W_('behind', 'behind') - .03), (e_('behind') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (W_('hook', 'blink'), 1.1), (s('closer'), 0.96), (W_('closer', 'closer'), 1.08), (s('guy'), 0.97), (W_('guy', 'tuesday'), 1.1), (s('nico'), 0.97), (W_('nico', 'never'), 1.04), (s('gran'), 0.96), (W_('gran', 'soup'), 1.08), (s('teacher'), 0.96), (W_('teacher', 'thirty'), 1.1), (s('mayor'), 0.97), (W_('mayor', 'behind'), 1.1), (s('rule'), 0.96), (W_('rule', 'eyes'), 1.06), (s('small'), 0.88), (W_('small', 'window'), 0.96), (s('scared'), 0.9), (W_('scared', 'closer'), 1.08), (s('paint'), 0.98), (W_('paint', 'mustache'), 1.08), (s('bed'), 0.94), (W_('bed', 'bed'), 1.12), (s('weird'), 0.82), (W_('weird', 'me'), 0.94), (s('sea'), 0.92), (W_('sea', 'sea'), 1.1), (s('gone'), 0.9), (W_('gone', 'gone'), 1.08), (s('beach'), 0.98), (W_('beach', 'thousand'), 1.08), (s('wave'), 0.98), (W_('wave', 'sky'), 1.14), (s('wall'), 0.9), (W_('wall', 'wall'), 1.14), (s('hole'), 0.96), (W_('hole', 'hole'), 1.08), (s('yell'), 1.04), (W_('yell', 'close'), 1.14), (s('town'), 0.98), (s('still'), 0.86), (W_('still', 'looking'), 1.06), (s('frog'), 1.12), (W_('frog', 'covered'), 0.98), (s('boom'), 1.16), (s('dry'), 0.84), (W_('dry', 'wet'), 1.06), (s('gap'), 0.84), (W_('gap', 'mustache'), 1.04), (s('thank'), 0.94), (W_('thank', 'thank'), 1.04), (s('you'), 0.94), (W_('you', 'nine'), 1.1), (s('behind'), 0.9), (W_('behind', 'behind'), 1.14), (s('loop'), 1.0), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

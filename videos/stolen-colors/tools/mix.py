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
# act 1: the thief
def drain(d=.9): t = T(d); return nrm(sweep(1500, 90, d, .7) * (1 + .35 * np.sin(2 * np.pi * 13 * t)) * env(d, .01, 2) + .6 * flt(nz(d), 300, 3200)[::-1] * np.exp(-3 * t / d))      # a colour going down the sink
def cloth(d=.7): return nrm(whoosh(d, 160, 2400, .35) + .6 * np.pad(flap(), (0, int(d * SR) - len(flap()))))
put('night wind', wind(1.5), .02, .12); put('tiptoe', knock(), .16, .14, -.2); put('tiptoe 2', knock(), .36, .16, .2); put('grip', creak()[:int(.4 * SR)], .5, .16); h = W_('hook', 'steals'); put('STEALS yank boom', splice(punch_hit(1.4, 50), cloth(.8), .7), h - .02, .6); loop('roof flaps', lambda k: flap(), h + .3, 2.2, .24, .2); put('shimmer', shimmer(1.1), W_('hook', 'color') - .02, .16)
put('day birds', chirp(), s('red') + .02, .1, .5); h = W_('red', 'red'); put('RED drain boom', splice(boom(1.3, 60), drain(1.0), .8), h - .02, .6); put('siren dies', siren(.7)[::1] * np.linspace(1, .1, int(.7 * SR)), h + .12, .14, .4); put('gasp', cheer(.6), W_('red', 'gone'), .12)
put('polish', squeak(.2), s('guy') + .1, .13); put('polish 2', squeak(.2, 0), s('guy') + .32, .13); put('till ding', ding(1568, .7), W_('guy', 'tomatoes') - .02, .18)
put('sign spins', whoosh(.34, 500, 4200), W_('rocks', 'he') - .1, .26); put('sign clack', knock(), W_('rocks', 'he') + .24, .3); h = W_('rocks', 'rocks'); put('ROCKS crunch boom', splice(boom(.9, 82), crunch(), .9), h - .02, .56); put('tooth', slide(700, 1500, .4), h + .08, .14, .3); put('tooth lands', ding(2093, .4), h + .5, .14, -.3)
# act 2: a week of it
put('hello pop', pop(420), W_('nico', 'nico') - .03, .2); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .4, -.3)
h = W_('green', 'green'); put('GREEN drain', splice(drain(.8), boom(.7, 74), .7), h - .03, .44); put('shocked ribbit', nrm(ribbit()), h + .3, .3, -.2); put('sad notes', notes([523, 466, 392], .26), W_('green', 'waffles') + .05, .15); put('tear', drop(), W_('green', 'not'), .2, .2); put('sniff', squeak(.18, 0), W_('green', 'well'), .1)
put('red lamp', ding(880, .5), W_('lights', 'traffic') - .02, .15); put('yellow lamp', ding(1047, .5), W_('lights', 'had') - .02, .15); put('green lamp', ding(1319, .5), W_('lights', 'three') - .02, .17); loop('they go out', lambda k: fizzle(.3), W_('lights', 'colors') + .22, W_('lights', 'colors') + .45, .09, .2)
put('engines', nrm(buzz(.8, 90)), W_('lights', 'now') - .08, .14); put('skid', nrm(flt(nz(.5), 1400, 5200) * (.6 + .4 * np.sin(2 * np.pi * 90 * T(.5))) * env(.5, .05, 2)), W_('lights', 'guesses') - .34, .2); h = W_('lights', 'guesses'); put('GUESSES boom', boom(.9, 70), h - .02, .46); put('horn', horn(.4), h + .04, .22, -.4); put('horn 2', horn(.55), h + .2, .18, .4); put('horn 3', horn(.3), h + .46, .16)
put('kitchen sizzle', rain(1.5), s('gran') + .02, .09); put('pan', clang(.5, 900), W_('gran', 'thief') - .02, .1); put('suspicious', notes([392, 370], .2), W_('gran', 'nice') + .05, .15)
loop('it rolls', lambda k: rumble(.25), s('bank') + .02, W_('bank', 'bank') - .4, .2, .16); put('colour hum', shimmer(1.1), W_('bank', 'rainbow') - .05, .15); h = W_('bank', 'bank'); put('door creak', creak(), h - .5, .12); put('BANK door slam', splice(slam(), clang(1.4, 160), .5), h - .03, .52)
put('safe opens', creak(), s('stripe') + .02, .24); put('locks', clang(.5, 520), s('stripe') + .04, .1); h = W_('stripe', 'one'); put('flop', splat(.3), h + .2, .22); put('spring', boing(), h + .1, .14); h = W_('stripe', 'stripe'); put('STRIPE sad trombone', trom(), h + .02, .2); put('stripe thud', boom(.7, 80), h - .02, .4)
# act 3: the last colour
h = W_('blue', 'blue'); put('hoodie drains', drain(.7), h - .02, .28); h = W_('blue', 'sky'); put('SKY curtain falls', splice(boom(1.6, 46), cloth(.9), .8), h - .03, .58); put('it slides', slide(1200, 120, .7), h, .16); put('empty wind', wind(1.4), W_('blue', 'empty') - .05, .16)
put('hush', wind(1.4), s('last') - .02, .08); put('low heart', boom(.3, 58), s('last') + .3, .26); put('low heart 2', boom(.3, 58), s('last') + .8, .3); h = W_('last', 'star'); put('STAR boom', splice(punch_hit(1.4, 52), shimmer(1.3), .6), h - .02, .56); put('all heads turn', whoosh(.3, 300, 2600), W_('last', 'my') - .12, .22)
put('crickets', nrm(np.concatenate([chirp(), np.zeros(int(.12 * SR)), chirp()])), s('bait') + .02, .07, .5); put('clock', tick(0), s('bait') + .15, .13); put('clock 2', tick(1), s('bait') + .55, .13); put('clock 3', tick(0), s('bait') + .95, .13); h = W_('bait', 'bait'); put('pot bonk', bonk(520), h - .02, .28); put('brave ribbit', ribbit(), h + .22, .26, -.2)
put('window creak', creak(), s('window') + .02, .24); put('curtains', whoosh(.5, 250, 2600), W_('window', 'opened') - .06, .28); put('night air', wind(1.2), W_('window', 'opened') - .05, .16); h = W_('window', 'my'); put('MY STAR boom', splice(boom(1.2, 48), shimmer(.8, 0), .5), h - .02, .52); put('gone', whoosh(.35, 400, 5200), W_('window', 'gone') - .1, .28); put('scream ribbit', nrm(ribbit()), W_('window', 'gone') + .1, .34)
steps('roof steps', 0, s('chase'), W_('chase', 'past') - .05, .12, .24); put('tiles', rubble(.5), W_('chase', 'roofs'), .14); put('clang past the clock', clang(1.1, 330), W_('chase', 'tower') - .03, .2); steps('balcony steps', 0, W_('chase', 'past'), W_('chase', 'and') - .05, .12, .22); put('owl', nrm(ghost(.5, 380)), W_('chase', 'woods') - .1, .16, .5); put('leaves', nrm(flt(nz(.9), 1800, 8000) * np.hanning(int(.9 * SR))), W_('chase', 'and'), .13); put('chase drum', boom(.4, 70), s('chase') - .02, .4); put('chase drum 2', boom(.4, 70), W_('chase', 'past') - .02, .4); put('chase drum 3', boom(.5, 60), W_('chase', 'and') - .02, .42)
put('woods wind', wind(2.4), s('house') - .02, .13); put('soft hum', nrm(float_(1.9, 180, 360)), W_('house', 'light') - .1, .2); put('crack shimmer', shimmer(1.4), W_('house', 'light') - .02, .16); steps('small steps', 0, W_('house', 'out'), S['house']['e'], .24, .14)
# act 4: the garden
put('latch', knock(), W_('door', 'opened') - .05, .24); put('door creak 2', creak(), W_('door', 'opened') - .02, .24); put('riser', swell(.7), W_('door', 'every') - .72, .34); h = W_('door', 'every'); put('EVERY COLOR boom', splice(punch_hit(1.7, 44), shimmer(1.6), .7), h - .02, .66); put('bloom', nrm(float_(1.0, 300, 900)), h + .05, .2)
put('garden birds', chirp(), s('garden') + .05, .12, .5); put('bee', nrm(buzz(1.0, 230)), s('garden') + .02, .07, -.4); put('birds 2', chirp(), s('garden') + .8, .1, -.5); put('who is that', notes([330, 311], .22), W_('garden', 'there') - .3, .16); put('brush', slither(.4), W_('garden', 'thief') - .05, .16)
put('hood', whoosh(.3, 300, 2600), s('itwas') - .02, .24); h = W_('itwas', 'grandma'); put('GRANDMA boom', splice(punch_hit(1.4, 50), splat(.5), .6), h - .02, .6); put('paint drops', splice(drop(), pop(300)), h + .35, .2, .3)
loop('flowers pop', lambda k: splice(pop(330 + 60 * (k % 5)), drop(), .5), s('friend') + .06, W_('friend', 'friend') + .1, .23, .22); put('gentle chime', notes([784, 988, 1175], .12), W_('friend', 'rose') - .05, .2)
put('sad swell', nrm(float_(1.6, 330, 290)), s('night') - .02, .16); put('sad notes 2', notes([659, 587, 523, 440], .34), W_('night', 'last') - .1, .16); put('slow heart', boom(.3, 58), W_('night', 'going') if False else s('night') + .9, .24); put('slow heart 2', boom(.3, 58), s('night') + 1.7, .28); put('closing', nrm(swell(.8)[::-1]), s('night') + 1.6, .16)
# act 5: the sun
put('quiet question', notes([440, 523], .2), W_('sun', 'sun') - .02, .14); put('star lifts', slide(520, 1500, .5), W_('sun', 'gave'), .22); put('riser 2', swell(.6), W_('sun', 'star') - .62, .3); h = W_('sun', 'star'); put('SUN rises boom', splice(punch_hit(1.7, 46), shimmer(1.6), .7), h - .02, .6)
put('warm chord', notes([523, 659, 784, 1047], .09), s('smiled') + .05, .2); put('butterfly', flip(), s('smiled') + .5, .1, .4); put('birds 3', chirp(), W_('smiled', 'flower'), .1, -.5); put('soft shimmer', shimmer(1.4), W_('smiled', 'every') - .02, .13)
put('river', nrm(flt(nz(1.7), 250, 3200) * np.minimum(1, T(1.7) / .5) * np.minimum(1, (1.7 - T(1.7)) / .4) * (.7 + .3 * np.sin(2 * np.pi * 5 * T(1.7)))), s('home') - .05, .2); loop('colours land', lambda k: ding([523, 587, 659, 784, 880, 1047][k % 6], .6), s('home') + .2, W_('home', 'home') + .1, .15, .17); h = W_('home', 'home'); put('HOME boom', boom(1.0, 66), h - .02, .46); put('town cheers', cheer(1.3), h - .1, .24)
# act 6: every day
put('square birds', chirp(), s('tell') + .02, .1, .5); put('kids laugh', cheer(.7), W_('tell', 'so') + .1, .1); put('story chime', notes([659, 784, 988], .14), W_('tell', 'so') - .02, .14)
put('red note', ding(659, .8), W_('words', 'red') - .02, .24); put('blue note', ding(784, .8), W_('words', 'blue') - .02, .24); put('wings', flip(), W_('words', 'blue') + .3, .12); put('green note', ding(988, .8), W_('words', 'green') - .02, .22); put('hop', slide(300, 700, .3), W_('words', 'frog') - .32, .2); h = W_('words', 'frog'); put('FROG lands', splice(boom(.7, 80), pop(260), .6), h - .02, .42); put('happy ribbit', ribbit(), h + .12, .4); put('laugh', cheer(.7), h + .2, .14)
put('room tone', wind(1.4), s('you') - .05, .06); put('soft pop', pop(380), W_('you', 'you') - .02, .16); put('heartbeat', boom(.3, 58), s('again') - .02, .3); h = W_('again', 'gone'); put('GONE drain boom', splice(punch_hit(1.4, 46), drain(1.0), .8), h - .02, .62); put('lonely ribbit', nrm(ribbit()), h + .42, .24, -.3)
put('loop riser', splice(whoosh(.9, 250, 6500, .97), swell(.9), .6), D['duration'] - .9, .3)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('hook', 'green', 'bait', 'words'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('hook', 'steals') - 0.12, W_('hook', 'steals') - .03), (W_('red', 'red') - 0.14, W_('red', 'red') - .03), (W_('rocks', 'rocks') - 0.12, W_('rocks', 'rocks') - .03), (W_('lights', 'guesses') - 0.12, W_('lights', 'guesses') - .03), (W_('stripe', 'stripe') - 0.12, W_('stripe', 'stripe') - .03), (W_('blue', 'sky') - 0.12, W_('blue', 'sky') - .03), (W_('last', 'star') - 0.16, W_('last', 'star') - .03), (W_('window', 'my') - 0.12, W_('window', 'my') - .03), (W_('door', 'every') - 0.16, W_('door', 'every') - .03), (W_('itwas', 'grandma') - 0.16, W_('itwas', 'grandma') - .03), (W_('sun', 'star') - 0.12, W_('sun', 'star') - .03), (W_('words', 'frog') - 0.1, W_('words', 'frog') - .03), (W_('again', 'gone') - 0.14, W_('again', 'gone') - .03), (e_('again') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; P_ = [(0, 1), (W_('red', 'red') - .03, .9), (W_('red', 'red'), 1.1), (e_('red'), 1), (W_('rocks', 'rocks'), 1.06), (s('green'), .96), (W_('green', 'waffles'), .84), (s('lights'), .95), (W_('lights', 'guesses'), 1.08), (s('gran'), .92), (W_('bank', 'bank'), 1.02), (s('stripe'), .86), (W_('stripe', 'stripe'), 1.08), (s('blue'), .9), (W_('blue', 'sky'), 1.1), (s('last') - .05, .95), (s('last'), .8), (W_('last', 'star') - .03, .8), (W_('last', 'star'), 1.1), (s('bait'), .84), (s('window'), .84), (W_('window', 'my'), 1.08), (s('chase'), 1.06), (e_('chase'), 1.04), (s('house'), .84), (W_('door', 'every') - .03, .84), (W_('door', 'every'), 1.12), (s('garden'), .92), (W_('itwas', 'grandma') - .03, .86), (W_('itwas', 'grandma'), 1.12), (s('friend'), .9), (s('night') - .03, .86), (s('night'), .78), (W_('sun', 'star') - .03, .84), (W_('sun', 'star'), 1.1), (s('smiled'), .9), (W_('home', 'home'), 1.1), (s('tell'), .95), (s('words'), .9), (W_('words', 'frog'), 1.08), (s('you'), .84), (W_('again', 'gone') - .03, .82), (W_('again', 'gone'), 1.12), (D['duration'], 1)]; assert all(a[0] < b[0] for a, b in zip(P_, P_[1:])), P_; dyn = np.interp(tt, *zip(*P_)); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

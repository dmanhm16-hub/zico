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
# act 1: the rule
h = W_('hook', 'alive'); put('ALIVE boom', splice(boom(1.2, 66), shimmer(.7), .2), h - .04, .55); put('shadows sit up', slither(.6), h + .1, .14); put('ghost ooh', ghost(.7), h + .42, .2, .3)
for i in range(4): put(f'dance clap {i + 1}', nrm(flt(nz(.08), 900, 6000) * env(.08, .001, 7)), s('copies') + .14 + i * .27, .2, .3 * (-1) ** i)
h = W_('leaves', 'leaves'); put('door creak', creak(), s('leaves') - .05, .22, .2); steps('stomps', 0, s('leaves') + .1, h - .1, .15, .3); put('DOOR SLAM boom', slam(), h - .04, .95)
h = W_('guy', 'stepped') + .06; put('stamp boom', boom(.5, 98), h, .55); put('squeak', squeak(.24), h + .03, .32); loop('hop', lambda k: pop(300 + 40 * (k % 2)), h + .5, e_('guy'), .29, .2)
steps('walk over', 0, s('moved'), s('moved') + .6, .16, .22); put('doorbell', ding(1319, .8), s('moved') + .72, .34, -.2); put('doorbell 2', ding(1047, .9), s('moved') + .92, .34, -.2)
h = W_('two', 'two'); put('TWO boom', boom(.9, 80), h - .04, .7); put('pop in', boing(), h, .3, .4); put('sob', nrm(slide(700, 380, .4)), h + .3, .16, -.4)
# act 2: people and their shadows
put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .4, -.3); put('small ribbit', ribbit(), W_('dragon', 'small') + .1, .34)
h = W_('dragon', 'dragon'); a = W_('dragon', 'but'); put('riser', swell(h - a), a, .42); put('DRAGON boom', splice(punch_hit(1.7, 50), growl(1.2), .6), h - .05, 1.); put('wings open', whoosh(.6, 140, 3000, .3), h, .5); put('dragon growl', growl(.8, 74), h + .15, .3)
put('good kid ding', ding(1568, .9), W_('teacher', 'sweet') - .05, .26); put('kid cheers', cheer(.6), W_('teacher', 'sweet'), .12, .3)
put('sneaky arm', slither(.55), s('cookies') + .1, .3); put('jar lid', clang(.4, 1500), W_('cookies', 'steals'), .12, .3); h = W_('cookies', 'cookies'); put('COOKIE crunch boom', crunch(), h - .02, .6); put('crunch 2', crunch(), h + .3, .24, .2)
put('hammock creak', creak(), s('lazy') + .1, .14, -.2); put('slurp', nrm(squeak(.4) + .5 * whoosh(.4, 500, 2600)), s('lazy') + .55, .16, .3)
loop('stamping papers', lambda k: knock(), s('mayor') + .06, e_('mayor'), .12, .2); put('MAYOR boom', boom(.8, 84), W_('mayor', 'mayor') - .04, .6)
put('chess piece', knock(), s('chess') + .5, .34, -.2); put('chess piece 2', knock(), s('chess') + 1.05, .34, .2); loop('clock ticks', tick, s('tied'), e_('tied'), .2, .2); put('dusty chime', ding(523, 1.2), W_('tied', 'forty'), .28)
put('lanterns hum', shimmer(1.2), s('lights'), .12); put('EVER boom', boom(.7, 90), W_('lights', 'ever') - .04, .42)
h = W_('dark', 'anything')
for i, q in enumerate(np.linspace(s('dark') + .4, h - .15, 5)): put(f'light flicker {i + 1}', buzz(.09, 120), q, .16)
put('ANYTHING boom', splice(boom(1.2, 58), ghost(.9, 260), .6), h - .05, .85)
# act 3: the blackout
put('crickets', nrm(np.sin(2 * np.pi * 4300 * T(1.2)) * (np.sin(2 * np.pi * 22 * T(1.2)) > 0) * (np.sin(2 * np.pi * 2.2 * T(1.2)) > 0)), s('night'), .035, .4); put('power sag', slide(300, 60, .5), W_('night', 'out') - .02, .22)
for i in range(3): q = W_('click', 'click', i); put(f'CLICK {i + 1} boom', splice(click(1700 - 250 * i), boom(.7, 92 - 14 * i), .9), q - .03, .5 + .16 * i)
put('peel off', slither(1.0), s('letgo'), .34); put('ghosts', ghost(.8, 330), s('letgo') + .35, .22, -.4); put('ghosts 2', ghost(.7, 440), s('letgo') + .6, .18, .4)
loop('climbing', lambda k: pop(210 + 34 * k), s('climbed') + .1, e_('climbed'), .14, .2); put('ink flow', slither(1.2), s('climbed'), .24)
for i in range(3): q = W_('bigger', 'bigger', i); put(f'BIGGER {i + 1} boom', boom(1.1, 78 - 15 * i), q - .04, .6 + .14 * i)
put('ground rumble', rumble(s('monster') - s('bigger') + .5), s('bigger'), .3); put('scream riser', swell(W_('monster', 'monster') - s('monster')), s('monster'), .4)
h = W_('monster', 'monster'); put('MONSTER boom', splice(punch_hit(1.1, 44), growl(.8, 55), .9), h - .05, 1.); put('eyes pop open', nrm(sum(np.pad(pop(380 + 60 * i), (int(.05 * i * SR), int(.05 * (9 - i) * SR))) for i in range(10))), h + .1, .3)
put('moon pulled', slide(1500, 240, .5), s('moon') - .02, .07, .3); h = W_('moon', 'moon'); put('MOON CHOMP boom', splice(crunch(), punch_hit(1.2, 56)), h + .06, .8)
for i in range(3): put(f'chomp {i + 1}', crunch(), h + .27 + i * .22, .34 - .07 * i)
put('gulp', slide(330, 90, .3), h + .8, .3)
for i in range(9): put(f'blink {i + 1}', pop(520 + 37 * ((i * 5) % 9)), s('really') + .05 + i * .13, .09, .7 * np.sin(i * 2.3))
put('dark wind', wind(e_('lighthouse') - s('really')), s('really'), .13); put('one light', ding(1976, 1.3), W_('onelight', 'light'), .26); put('hill whoosh', whoosh(1.0, 160, 2600, .6), s('lighthouse'), .22)
put('monster breath', growl(1.1, 50), s('past') + .05, .26); put('gulp 2', slide(300, 110, .22), s('past') + .75, .28); put('tiny ribbit', ribbit(), s('still') + .15, .3); put('eyes behind', splice(boom(.9, 58), shimmer(.5, 0), .4), W_('still', 'still') + .1, .45)
h = W_('rode', 'dragon'); put('takeoff', whoosh(.6, 120, 4200, .7), h - .45, .4); put('RIDE boom', splice(punch_hit(1.3, 56), growl(.9, 80), .5), h - .05, .9)
for i in range(4): put(f'wing flap {i + 1}', flap(), s('rode') + .05 + i * .29, .34)
# act 4: the hand
for k, q in enumerate((W_('grabbed', 'grabbed'), W_('thatguy', 'grabbed'), W_('thatguy', 'even'))): put(f'GRAB {k + 1} boom', splice(boom(.9, 74 - 6 * k), whoosh(.4, 200, 3000), .5), q - .06, .62)
put('slurp again', nrm(squeak(.35)), W_('grabbed', 'mayor') + .2, .14, .3); put('sad trombone', trom(), W_('thatguy', 'guy') + .05, .16)
put('hand falls', splice(rumble(s('stopped') - s('hand')), swell(s('stopped') - s('hand') - .05), .8), s('hand'), .5); put('STOP boom', boom(.6, 60), s('stopped') + .05, .34)
loop('heartbeat', lambda k: boom(.28, 62), s('stopped') + .2, s('waved') + .1, .34, .3)
h = W_('waved', 'waved'); put('WAVED boom', splice(boom(1.0, 70), shimmer(.9), .6), h - .04, .75); loop('wave squeak', lambda k: squeak(.18, k % 2), h + .25, e_('knew'), .29, .13); put('confused ribbit', ribbit(), W_('knew', 'knew') + .1, .24, -.3)
steps('stairs', 0, s('switch'), W_('switch', 'hit') - .1, .115, .3); h = W_('switch', 'switch'); put('jump', boing(), h - .36, .22); put('SWITCH boom', splice(clang(1.2, 330), boom(1.2, 62)), h - .04, .85); put('lamp power', charge(.6), h, .3); put('light sweeps', shimmer(1.2), h + .25, .3)
put('MONSTER BURSTS boom', splice(punch_hit(1.5, 52), rubble(1.0), .6), s('flew') + .2, .85)
for i in range(6): put(f'shadow flies {i + 1}', whoosh(.4, 400 + 90 * i, 5200), s('flew') + .35 + i * .12, .24, .8 * (-1) ** i)
for k in range(2): q = W_('gothers', 'hers', k); put(f'snap {k + 1} boom', splice(pop(300), boom(.5, 104)), q - .04, .5); put(f'happy ding {k + 1}', ding(1568 + 400 * k, .8), q + .05, .24)
put('breath out', whoosh(.7, 200, 1400, .4), s('feet') + .3, .12); h = W_('noshadow', 'no'); put('NO SHADOW boom', splice(punch_hit(1.8, 42), sweep(880, 860, 1.4) * env(1.4, .01, 3), .35), h - .05, 1.); put('circle draw', unwind(.3), h + .05, .2)
# act 5: the boy
put('door creak 2', creak(), s('door') + .25, .4); put('light spills in', shimmer(.9), s('door') + .5, .22); put('footsteps', step(), s('door') + .85, .3); put('footstep', step(), s('door') + 1.08, .3)
for i, q in enumerate((W_('boy', 'hair'), W_('boy', 'hoodie'))): put(f'snap {i + 1}', splice(click(), boom(.4, 96), .8), q - .12, .5)
put('FACE boom', splice(boom(1.1, 62), glass(.4), .15), W_('boy', 'face') - .03, .65); put('circle draw 2', unwind(.3), W_('either', 'shadow') - .06, .2); put('low tone', ghost(.9, 150), s('either') + .2, .2)
put('ink rises', splice(slither(e_('notboy') - s('notboy')), swell(e_('notboy') - s('notboy')), .5), s('notboy'), .34); h = W_('his', 'shadow'); put('riser 2', whoosh(.5, 200, 6000, .95), h - .5, .3); put('HIS SHADOW boom', splice(punch_hit(2.0, 40), shimmer(1.0, 0), .45), h - .05, 1.)
put('flashback chime', shimmer(1.0), s('yearago') - .06, .26); steps('two walk', 0, s('yearago') + .1, W_('yearago', 'stop') - .1, .2, .16); put('stop thud', boom(.5, 96), W_('yearago', 'stop') - .06, .4); put('rain', rain(s('sorry') - s('left') + .05), s('left') - .06, .22); put('lonely chime', ding(659, 1.4), s('left') + .1, .2); put('rain ribbit', ribbit(), s('left') + .38, .24, .4)
put('warm chime', shimmer(1.1), W_('sorry', 'please'), .22); h = W_('frog', 'frog'); put('FROG boom', splice(boom(.9, 84), growl(.7, 90), .4), h - .04, .7); put('proud ribbit', ribbit(), h + .3, .4, -.3)
q0, q1 = s('goback'), s('behind'); put('rewind', slide(300, 2400, .35), q0 - .3, .2)
for i in range(4): put(f'photo {i + 1}', splice(click(), boom(.35, 100), .5), q0 + i * (q1 - q0) / 4 - .05, .46); put(f'circle {i + 1}', unwind(.22), q0 + i * (q1 - q0) / 4 + .04, .14)
put('NEVER boom', boom(1.0, 66), W_('goback', 'never') - .04, .75); put('lamp dies', slide(420, 70, .6), s('behind') + .1, .22); h = W_('behind', 'behind'); put('BEHIND YOU boom', splice(boom(1.2, 52), ghost(.9, 220), .6), h - .05, .7); put('eyes open', nrm(sum(np.pad(pop(420 + 50 * i), (2160 * i, 2160 * (7 - i))) for i in range(8))), h + .02, .22)
put('last ribbit', ribbit(), W_('loop', 'nice') + .1, .24, -.3); put('loop riser', whoosh(.6, 250, 6500, .97), D['duration'] - .6, .32)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('cookies', 'mayor', 'frog'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('leaves', 'leaves') - .2, W_('leaves', 'leaves') - .04), (W_('dragon', 'dragon') - .22, W_('dragon', 'dragon') - .04), (W_('night', 'out') + .05, W_('click', 'click', 2) - .04), (e_('bigger') + .02, s('monster')), (W_('monster', 'monster') - .18, W_('monster', 'monster') - .04), (s('stopped'), W_('waved', 'waved') - .05), (W_('switch', 'switch') - .2, W_('switch', 'switch') - .04), (e_('gothers') + .1, W_('noshadow', 'no') - .04), (e_('boy') - .55, W_('boy', 'face') - .04), (W_('his', 'shadow') - .3, W_('his', 'shadow') - .04), (e_('believe'), s('goback')), (W_('behind', 'behind') - .2, W_('behind', 'behind') - .04)): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; dyn = np.interp(tt, [0, s('night') - .1, s('night'), s('bigger'), W_('monster', 'monster') - .05, W_('monster', 'monster'), s('really') - .1, s('really'), s('still'), W_('rode', 'dragon') - .05, W_('rode', 'dragon'), s('hand') - .1, s('stopped'), W_('waved', 'waved') - .05, W_('waved', 'waved'), s('feet') - .1, s('feet') + .1, W_('noshadow', 'no') - .05, W_('noshadow', 'no'), s('notboy'), W_('his', 'shadow') - .05, W_('his', 'shadow'), s('left') - .05, s('left') + .05, s('frog'), D['duration']], [1, 1, .84, .84, .9, 1.1, 1.05, .76, .8, .86, 1.1, 1, .76, .76, 1, 1, .78, .78, 1.1, .86, .82, 1.1, .9, .78, 1, 1]); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

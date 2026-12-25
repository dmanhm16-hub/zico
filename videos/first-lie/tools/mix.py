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
# act 1: the rule
h = W_('hook', 'true'); put('cow whoosh', whoosh(1.0, 140, 2600, .5), .02, .3, -.3); put('moo', cow(), .3, .2, .3); put('TRUE boom', splice(boom(1.1, 66), shimmer(.7), .25), h - .04, .55); put('crowd ooh', cheer(.7), h + .1, .1)
h = W_('first', 'first'); put('bubble strains', charge(.35), h - .36, .14); put('BUBBLE CRACK', splice(glass(.6), pop(240), .7), h, .42); put('grey thud', boom(.5, 96), h + .04, .4)
put('phone ticks', click(2400), s('guy') + .1, .14, .3); put('footsteps', step(), s('guy') + .3, .2); put('footstep', step(), s('guy') + .5, .2); put('cheery ding', ding(1319, .8), W_('asked', 'how') - .08, .2)
h = W_('fire', 'fire'); put('riser', swell(.4), h - .42, .3); put('FIRE boom', splice(boom(1.0, 74), fire(1.0), .8), h - .02, .62); put('flames', fire(s('nico') - h - .2), h + .2, .16)
put('SIX thud', boom(.5, 90), W_('six', 'six') - .04, .36); put('sweets sizzle', fizzle(.6), s('six') + .35, .12, .3)
# act 2: small lies
put('hello pop', pop(420), W_('nico', 'nico') - .03, .2); put('ribbit', ribbit(), W_('nico', 'waffles') + .1, .4, -.3)
put('party blower', nrm(slide(420, 900, .35)), s('gran') - .05, .14, .3); put('candles', fire(.8), s('gran') + .1, .07); put('clap', cheer(.6), W_('gran', 'twentynine') + .1, .1)
h = W_('flips', 'backflips'); put('skate roll', rumble(.5), s('flips') - .1, .3); put('BACKFLIP boom', splice(boom(.9, 84), whoosh(.6, 200, 4600, .4), .7), h - .04, .55)
for i in range(3): put(f'flip {i + 1}', whoosh(.3, 300 + 120 * i, 4200), h + .12 + i * .2, .26, .5 * (-1) ** i)
loop('teeth chatter', lambda k: knock(), h + .3, h + .66, .09, .13)
loop('chalk', lambda k: nrm(flt(nz(.07), 1800, 6000) * env(.07, .01, 4)), s('teacher') + .05, s('teacher') + .75, .17, .1); put('paper crinkle', nrm(flt(nz(.4), 2500, 9000) * (R.random(int(.4 * SR)) > .7) * env(.4, .05, 2)), s('teacher') + 1.0, .1, .4)
h = W_('eyes', 'now'); put('dolly rush', whoosh(.6, 160, 3600, .85), h - .8, .3); put('EYES boom', splice(boom(1.0, 62), sweep(880, 860, .7) * env(.7, .01, 4), .25), h - .3, .52); put('eyelids pop', splice(pop(430), np.pad(pop(520), (int(.07 * SR), 0))), h - .24, .34); put('paper drops', step(), h + .5, .16)
for i in range(3): put(f'door knock {i + 1}', nrm(knock() + .8 * np.pad(boom(.07, 120), (0, 0))), s('mayor') + .06 + i * .19, .4, .4)
put('chair squeak', squeak(.2), s('mayor') + .75, .12); h = W_('nothere', 'here'); put('POOF boom', splice(boom(.7, 90), whoosh(.6, 500, 7000, .15), .7), h, .5); put('sparkle', shimmer(.6, 0), h + .06, .16); put('hat lands', nrm(splice(step(), np.pad(step(), (int(.13 * SR), 0)), .5)), h + .5, .3)
steps('searching', 0, s('looking'), e_('looking'), .19, .2); put('papers flutter', flip(), s('looking') + .25, .16, -.3); put('STILL thud', boom(.5, 92), W_('looking', 'still') - .04, .34)
# the homework
put('board tap', knock(), s('boy') + .1, .18); put('gulp boy', slide(330, 120, .18), s('boy') + .62, .14)
put('clock ticks a', tick(0), s('nodog') + .05, .2); put('clock ticks b', tick(1), s('nodog') + .3, .2); put('room rumble', rumble(1.0), s('nodog') + .4, .5); put('desks rattle', nrm(rubble(.7)), s('nodog') + .55, .2)
h = s('dog'); put('DOG rips the roof boom', splice(punch_hit(1.0, 58), rubble(.9), .8), h - .02, .62); put('sniff', nrm(flt(nz(.16), 500, 3800) * env(.16, .05, 3)), h + .28, .26); put('sniff 2', nrm(flt(nz(.16), 500, 3800) * env(.16, .05, 3)), h + .46, .26)
h = W_('school', 'school'); put('SCHOOL CRUNCH boom', splice(crunch(), punch_hit(1.3, 48), .8), h - .02, .55); put('giant bark', bark(.6), h + .36, .5, .2); put('bricks fall', rubble(1.1), h + .1, .3)
put('tape lifts', unwind(.35), s('mine') + .5, .12, .2); put('kid ribbit', ribbit(), s('saving') + .75, .26, -.4); put('odd chime', ding(622, 1.2), s('saving') + .82, .15)
# act 3: the monster
put('wind', wind(3.4), s('night') - .1, .12); put('crickets', nrm(np.sin(2 * np.pi * 4300 * T(1.6)) * (np.sin(2 * np.pi * 22 * T(1.6)) > 0) * (np.sin(2 * np.pi * 2.2 * T(1.6)) > 0)), s('night'), .035, .4); put('clock bell', clang(1.8, 196), s('night') - .02, .22); steps('tiptoe', 0, s('night') + .8, e_('night'), .24, .17)
h = W_('behind', 'behind'); put('bubble strains 2', charge(.4), h - .42, .12); put('BUBBLE CRACK 2', splice(glass(.8), boom(.7, 80), .7), h, .42); put('lamps hum', buzz(.8, 118), h + .15, .08)
h = W_('was', 'was'); put('blink', slide(200, 90, .12), h - .13, .3); put('WAS boom', splice(punch_hit(1.6, 42), growl(1.1, 55), .9), h - .02, .62); put('roar', growl(.8, 70), h + .15, .45); put('kids scream', cheer(.8), h + .18, .16)
for i, (k, w) in enumerate((('bakery', 'bakery'), ('bank', 'bank'), ('bus', 'bus'))): h = W_(k, w); put(f'{w} torn off', rubble(.5), s(k), .34, .4 * (-1) ** i); put(f'{w} CHOMP boom', splice(crunch(), punch_hit(.8, 66 - 6 * i), .7), h + .07, .58)
put('coins', shimmer(.6, 0), W_('bank', 'bank') + .2, .16, .4); put('bus horn', horn(.5), s('bus') + .1, .3, -.2); loop('chewing', lambda k: crunch(), W_('bus', 'bus') + .5, W_('bus', 'pay') - .2, .27, .2); h = W_('bus', 'pay'); put('card reader beep', nrm(np.sin(2 * np.pi * 1000 * T(.09)) * env(.09, .003, 1.5)), h + .02, .26); put('declined', nrm(np.sin(2 * np.pi * 420 * T(.2)) * env(.2, .003, 1.2)), h + .2, .2); put('PAY thud', boom(.5, 88), h - .02, .4)
put('crowd shouts', cheer(1.2), W_('yelled', 'there') - .02, .2); put('all snap', whoosh(.5, 200, 5200, .7), s('yelled'), .24)
put('one cricket', nrm(np.sin(2 * np.pi * 4300 * T(.5)) * (np.sin(2 * np.pi * 26 * T(.5)) > 0) * (np.sin(2 * np.pi * 4.4 * T(.5)) > 0)), s('nothing') - .2, .06, -.3); put('BURP', nrm(growl(.55, 78)), W_('nothing', 'happened') + .3, .5)
put('glide', whoosh(1.0, 120, 1400, .6), s('used'), .2); put('LIE thud', boom(.7, 72), W_('used', 'lie') - .04, .4)
loop('heads turn', lambda k: whoosh(.16, 500, 3800), s('me') + .08, s('me') + .5, .085, .17); h = W_('me', 'me'); put('ME boom', splice(boom(1.0, 58), sweep(880, 860, .8) * env(.8, .01, 3), .3), h - .02, .52); put('small ribbit', ribbit(), h + .28, .2, -.4)
# act 4: the tower
loop('gears', lambda k: clang(.25, 300 + 90 * (k % 3)), s('climbed') - .1, s('climbed') + .62, .14, .1); steps('ladder', 0, s('climbed') - .05, s('climbed') + .62, .1, .24); put('open air', wind(2.6), s('climbed') + .62, .2); put('tower bell', clang(1.6, 220), W_('climbed', 'tower') - .02, .22, .3)
h = W_('nomon', 'no'); put('THUNDER boom', splice(thunder(1.5), boom(1.0, 56), .5), h + .02, .5); put('thunder far', thunder(1.0), h + .56, .24, -.4)
loop('heartbeat', lambda k: boom(.28, 62), s('there') - .28, s('lied') - .2, .32, .36); put('eye slides in', slither(.7), s('there') + .2, .22); put('eye blink', slide(170, 80, .16), W_('there', 'still') + .1, .3); put('breath', growl(.9, 48), s('there') + .15, .28)
h = W_('lied', 'lied'); put('tape rips', unwind(.3), h - .32, .3, .3); put('LIED boom', splice(punch_hit(1.7, 40), glass(.5), .2), h - .02, .6); put('paper flies', flip(), h + .1, .3, -.3); put('paper whoosh', whoosh(.5, 300, 4800, .4), h + .06, .28)
put('memory chime', shimmer(1.2), s('used2') - .1, .26); put('birds', nrm(np.concatenate([sweep(2600, 3600, .09) * env(.09, .01, 2), np.zeros(int(.07 * SR)), sweep(3000, 2300, .12) * env(.12, .01, 2)])), s('used2') + .6, .08, .5)
steps('kids walk up', 0, s('friends') - .05, s('friends') + .4, .16, .2); put('lunch box click', click(1900), s('didnot') - .02, .2); put('sad note', ding(523, 1.2), s('didnot') + .1, .15)
h = W_('best', 'best'); put('gold shimmer', shimmer(1.1), h - .1, .2); put('BUBBLE CRACK 3', splice(glass(.5), pop(300), .6), h + .1, .3)
h = W_('ribbit', 'ribbit'); put('dust gathers', splice(shimmer(.8), whoosh(.8, 200, 5200, .9), .7), h - .84, .24); put('RIBBIT boom', boom(.8, 78), h - .02, .4); put('real ribbit', ribbit(), h + .34, .46, -.3); put('crown lands', ding(2093, .7), h + .3, .16)
# act 5: the last lie
put('jaws open', splice(growl(1.2, 46), rumble(1.2), .5), s('mouth'), .5); put('drip', pop(700), s('mouth') + .8, .14); put('jaws creak', creak(), s('closed') + .02, .22); loop('heartbeat 2', lambda k: boom(.28, 58), s('closed') + .2, s('somebody') + .8, .36, .34); put('closing', slide(260, 60, .8), s('closed') + .2, .14); put('tiny gold hum', ding(1568, 1.6), s('somebody') + .3, .13)
h = W_('bigfrog', 'big'); put('hop on rail', boing(), s('bigfrog') - .18, .12); put('BIG boom', splice(boom(1.1, 64), shimmer(1.0), .45), h, .5); put('bubble bursts', glass(.6), h, .22)
h = W_('waffles', 'waffles'); put('WAFFLES boom', boom(.9, 76), h - .03, .5); put('gasp', nrm(whoosh(.3, 600, 4200, .7)), s('waffles') - .05, .16)
put('look at lens', squeak(.14), s('talk') + .4, .12); put('shrug', nrm(slide(300, 420, .16)), W_('talk', 'time') + .1, .12)
G = (W_('gulp', 'bigger'), W_('gulp', 'bigger', 1)); gl = W_('gulp', 'gulp')
for i, q in enumerate(G): put(f'BIGGER {i + 1} boom', splice(boom(1.1, 66 - 14 * i), slide(120, 420 - 120 * i, .3), .5), q, .5 + .08 * i); put(f'ground shakes {i + 1}', rubble(.7), q + .08, .26)
put('monster whimper', nrm(slide(520, 300, .3)), G[1] + .36, .14, .4); put('tongue', whoosh(.24, 700, 8000, .5), gl - .26, .4); put('snap back', slide(900, 160, .22), gl - .04, .24); put('GULP boom', splice(punch_hit(1.6, 40), slide(300, 70, .4), .6), gl + .16, .66); put('crowd cheers', cheer(1.0), gl + .34, .2)
put('morning birds', nrm(np.concatenate([sweep(2600, 3600, .09) * env(.09, .01, 2), np.zeros(int(.07 * SR)), sweep(3000, 2300, .12) * env(.12, .01, 2)])), s('fit') - .1, .08, .4); put('paw lands', splice(boom(.7, 70), squeak(.24, 0), .4), s('fit') + .42, .46); put('knees creak', creak(), s('fit') + .6, .14)
put('rise up', whoosh(1.0, 120, 3200, .7), s('his') - .1, .26); put('HIS thud', boom(.7, 82), W_('his', 'his') - .04, .36); put('happy chord', shimmer(.9), W_('his', 'his'), .16)
put('phone glow', ding(988, 1.0), W_('andyou', 'last') + .06, .16); put('blanket', nrm(flt(nz(.4), 400, 2600) * np.hanning(int(.4 * SR))), W_('andyou', 'last') + .2, .1); h = s('bad'); put('your bubble', pop(420), h - .02, .24); put('BAD NEWS boom', splice(boom(.8, 60), glass(.5), .35), h + .3, .5)
put('loop riser', splice(whoosh(1.0, 250, 6500, .97), swell(1.0), .6), D['duration'] - 1.0, .34)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('looking', 'behind'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('fire', 'fire') - 0.2, W_('fire', 'fire') - .04), (W_('eyes', 'now') - 0.5, W_('eyes', 'now') - .04), (s('nodog') + .1, s('dog') - .02), (W_('school', 'school') - 0.14, W_('school', 'school') - .04), (W_('behind', 'behind') - 0.16, W_('behind', 'behind') - .04), (e_('behind') + .06, W_('was', 'was') - .04), (e_('yelled') + .1, W_('nothing', 'happened')), (W_('me', 'me') - 0.24, W_('me', 'me') - .04), (s('there') - .1, W_('lied', 'lied') - .04), (s('didnot') - .06, s('best')), (W_('ribbit', 'ribbit') - 0.24, W_('ribbit', 'ribbit') - .04), (s('closed') + .3, W_('bigfrog', 'big') - .02), (gl - .5, gl + .12), (e_('andyou') - .02, s('loop'))): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; dyn = np.interp(tt, [0, s('nodog'), s('nodog') + .1, s('dog') - .03, s('dog'), s('night') - .15, s('night'), W_('was', 'was') - .05, W_('was', 'was'), e_('yelled'), s('nothing'), W_('me', 'me') - .05, W_('me', 'me'), s('there') - .1, s('there'), W_('lied', 'lied') - .05, W_('lied', 'lied'), s('used2') - .1, s('used2'), W_('ribbit', 'ribbit') - .05, W_('ribbit', 'ribbit'), s('mouth'), s('closed') + .3, W_('bigfrog', 'big') - .05, W_('bigfrog', 'big'), gl - .1, gl + .14, s('fit') - .1, s('andyou') + .6, e_('andyou'), s('loop'), D['duration']], [1, 1, 0.8, 0.8, 1.08, 1, 0.8, 0.76, 1.12, 1.04, 0.8, 0.86, 1.06, 1.0, 0.76, 0.78, 1.12, 1, 0.8, 0.8, 1.04, 1, 0.76, 0.76, 1.08, 1.08, 1.12, 1.04, 1, 0.86, 0.92, 1]); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

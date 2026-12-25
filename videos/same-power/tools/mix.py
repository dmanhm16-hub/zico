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
# act 1
put('POWER shimmer', nrm(shimmer(.9) + .7 * np.pad(boom(.9, 84), (0, int(1.7 * SR) - int(.9 * SR)))), W_('hook', 'superpower') - .04, .5); put('fire flare', fire(.6), W_('hook', 'superpower') - .02, .2, .4)
put('sign slam', nrm(boom(.5, 120) + .6 * np.pad(knock(), (0, int(.5 * SR) - int(.07 * SR)))), s('rule') - .02, .5); put('fire hands', fire(W_('off', 'off') - s('off') + .1), s('off'), .13); put('fire charge', charge(.45), W_('off', 'off') - .46, .2); put('POWERS off', nrm(fizzle(.9) + .8 * boom(.9, 70)), W_('off', 'off') - .03, .75)
put('fly-by', whoosh(.7, 300, 5200, .5), s('guy') - .15, .45, -.3); put('fly-by 2', whoosh(.6, 400, 5600, .5), s('wife') - .1, .4, .4); put('kiss chime', ding(1319, 1.1), W_('kissed', 'kissed') + .1, .2); put('kiss', pop(900), W_('kissed', 'kissed') + .5, .24)
h = W_('sky', 'sky'); put('powers fizzle', fizzle(.5), h - .02, .38); put('falling', slide(1300, 260, .5), h + .2, .24); put('CAKE splat boom', splat(.8), h + .72, .95); put('crowd ooh', cheer(.7), h + .8, .15)
# act 2
put('card pop', flip(), W_('nico', 'i') - .05, .34); put('jar squeak', squeak(), s('jar') + .02, .2); put('ribbit hop', ribbit(), s('jar') + .3 * (s('waffles') - s('jar')), .26, -.4); put('glass crack', nrm(glass(.25)[:int(.35 * SR)]), s('jar') + .476 * (s('waffles') - s('jar')) + .02, .24, .2); put('jar squeak 2', squeak(.2, 0), s('jar') + .8 * (s('waffles') - s('jar')), .16)
put('ribbit', ribbit(), W_('waffles', 'waffles') + .12, .4, -.3); L_ = s('twins') - s('shoulder')
for i, c in enumerate((0, .34, .67)): put(f'photo {i + 1}', click(), s('shoulder') + c * L_ - .03, .4)
put('vanish', nrm(shimmer(.4, 0)), s('twins') + .4, .26); steps('tiptoe', 0, s('hide'), W_('hide', 'together') - .1, .14, .2); put('BUSTED pop boom', nrm(boom(.6, 105) + .8 * np.pad(pop(420), (0, int(.6 * SR) - int(.09 * SR)))), W_('hide', 'together') - .03, .6)
for i in range(6): put(f'scoop {i + 1}', pop(300 + 55 * i), s('icecream') + .12 + i * .13, .2)
a = W_('another', 'another'); put('ice off', fizzle(.5), a, .36); put('melting', slide(620, 130, .8), a + .1, .22); put('ICE CREAM splat boom', splat(.9), a + .72, .7)
for i, q in enumerate(np.arange(s('fast'), s('nine') - .2, .476)): put(f'zoom {i + 1}', zip_(.36), q, .3, .6 * (-1) ** i)
loop('clock ticks', tick, s('nine') + .02, e_('nine') + .25, .13, .28); put('beard pop', boing(), W_('nine', 'nine') + .02, .3)
# act 3
put('sky turns', nrm(rumble(1.3)), s('red') + .35, .34); put('riser', whoosh(.8, 180, 5200, .95), W_('meteor', 'meteor') - .8, .36); put('METEOR boom', nrm(punch_hit(1.8, 50) + .4 * np.pad(thunder(1.5), (0, int(1.8 * SR) - int(1.5 * SR)))), W_('meteor', 'meteor') - .04, .95)
put('meteor roar', nrm(rumble(e_('bigger') - s('bigger') + .2) + .4 * fire(e_('bigger') - s('bigger') + .2)), s('bigger'), .36); steps('heroes run', 0, s('heroes'), e_('heroes'), .1, .26); put('fly-by heroes', whoosh(.6, 300, 5200), s('heroes') + .3, .3, .3)
for i, (x, n) in enumerate(((whoosh(.5, 400, 5600), 'ten flyers'), (ice(), 'ten ice men'), (zip_(.4), 'ten grandmas'))): q = W_('ten', 'ten', i) - .04; put(n, x, q, .32); put(n + ' stamp', boom(.45, 92 - 8 * i), q, .5)
h = W_('ohno', 'no'); put('ALL POWERS off', nrm(fizzle(1.1) + .8 * boom(1.1, 56)), h - .03, .9); put('power down', slide(520, 70, .8), h, .28); put('crowd panic', cheer(1.2), s('full'), .2); put('siren', siren(e_('full') - s('full') + .2), s('full'), .06)
# act 4
put('nervous ribbit', ribbit(), W_('scared', 'scared') - .02, .34, -.3); put('leap', boing(), W_('scared', 'jumped') - .02, .32, -.3)
for i in range(5): put(f'hop {i + 1}', boing()[:int(.3 * SR)], s('far') + i * (s('alone') - s('far')) / 5, .24 - .035 * i)
put('night wind', wind(e_('alone') - s('alone') + .3), s('alone') - .1, .12); put('jar rattle', nrm(squeak(.3)), W_('exploded', 'exploded') - .36, .16)
h = W_('exploded', 'exploded'); put('JAR EXPLODES', nrm(punch_hit(1.4, 74) + .4 * np.pad(glass(.8), (0, int(1.4 * SR) - len(glass(.8))))[:int(1.4 * SR)]), h - .04, 1.); put('glass rain', glass(.8), h + .08, .28); put('pickle bonk', knock(), h + .46, .45)
put('bus lift', whoosh(.5, 150, 2600), s('bus') + .1, .4); put('bus horn', horn(), W_('bus', 'bus') + .2, .16, .3); put('finger ding', ding(1760, .9), W_('bus', 'finger') - .02, .3); put('kids cheer', cheer(.9), W_('bus', 'finger'), .16)
h = W_('strength', 'strength'); put('STRENGTH boom', nrm(boom(1.5, 58) + .4 * np.pad(shimmer(.6), (0, int(1.5 * SR) - len(shimmer(.6))))[:int(1.5 * SR)]), h - .04, .8); put('card breaks', rubble(.7), h, .3)
put('head scratch', nrm(flt(nz(.3), 900, 5000) * np.abs(np.sin(2 * np.pi * 9 * T(.3)))), s('why') + .3, .1); put('zoom across town', whoosh(1.1, 200, 6000, .75), s('looked') - .05, .45); put('HOUSE reveal boom', punch_hit(1.6, 54), W_('house', 'house') - .04, .95); put('ribbit proud', ribbit(), W_('house', 'house') + .5, .38)
L_ = s('sides') - s('same')
for i, c in enumerate((0, .2, .4, .6)): put(f'photo again {i + 1}', nrm(click() if i < 3 else boom(.5, 80)), s('same') + c * L_ - .04, .42)
# act 5
put('meteor falls', nrm(slide(900, 160, 1.2) * .5 + rumble(1.2)), s('sides') + .25, .22); put('CATCH boom', punch_hit(1.6, 48), e_('sides') - .15, .9); put('strain', rumble(e_('apart') - s('apart') + .1), s('apart'), .34)
h = W_('threw', 'threw'); put('THROW boom', nrm(punch_hit(1.2, 60)), h - .04, .85); put('throw whoosh', whoosh(.6, 300, 7000, .3), h, .45)
for i in range(4): put(f'firework {i + 1}', firework(), h + .4 + i * .17, .62 - .11 * i, .5 * (-1) ** i)
put('crowd cheers', cheer(1.6), s('strongest') - .1, .3); put('trophy', shimmer(.9), W_('strongest', 'strongest'), .22); put('sad chime', ding(523, 1.6), W_('away', 'away'), .22); put('sad ribbit', nrm(ribbit() * 1.), W_('away', 'best'), .16, -.4)
put('hop home', boing(), s('back') + .12, .16); put('trophy drops', clang(.9, 700), s('back') + .52, .16); put('happy chime', shimmer(.9), s('back') + .5, .26); put('ribbit happy', ribbit(), W_('back', 'shoulder') + .1, .3, -.3)
loop('jar squeaks', lambda k: squeak(.17, k % 2), W_('still', 'still') + .35, e_('still'), .3, .09); put('rewind', slide(300, 2400, .4), s('check') - .32, .16); put('clue crack', nrm(glass(.25)[:int(.35 * SR)]), W_('check', 'jumps') - .3, .26); put('circle draw', unwind(.3), W_('check', 'jar') - .08, .2)
put('point', whoosh(.3, 500, 5000, .6), W_('you', 'you') - .2, .3); put('look ribbit', ribbit(), W_('who', 'next') - .05, .3, -.3); put('loop riser', whoosh(.6, 250, 6500, .97), D['duration'] - .6, .32)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5)
    elif h >= 4 and k in ('nico', 'you', 'who'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((W_('off', 'off') - .3, W_('off', 'off') - .04), (e_('kissed') + .05, W_('sky', 'sky') - .05), (W_('hide', 'together') - .28, W_('hide', 'together') - .04), (W_('meteor', 'meteor') - .3, W_('meteor', 'meteor') - .05), (e_('standing') + .04, W_('ohno', 'no') - .05), (e_('alone') + .03, W_('exploded', 'exploded') - .05), (e_('looked') + .05, W_('house', 'house') - .05), (e_('apart') + .02, W_('threw', 'threw') - .05), (e_('still') + .04, s('check') - .05)): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; dyn = np.interp(tt, [0, s('red') - .1, s('red') + .3, W_('meteor', 'meteor') - .05, W_('meteor', 'meteor'), s('scared') - .1, s('far'), s('alone'), W_('exploded', 'exploded') - .05, W_('exploded', 'exploded'), s('away') - .1, s('away') + .1, s('back') - .1, s('back')], [1, 1, .8, .76, 1.06, 1, .78, .7, .7, 1.1, 1.05, .78, .78, 1]); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

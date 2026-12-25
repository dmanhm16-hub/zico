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
DROP = {'card snap', 'growl', 'fist glow', 'hum', 'soft chime', 'dark note', 'glass tinkle', 'bed rattle', 'debris rain', 'rubble', 'mosquito lands', 'shoe sizzle', 'running away', 'fly away', 'giant breath', 'ignite boom', 'hero shimmer', 'crowd panic', 'lonely steps', 'tiny tap', 'bump sparkle', 'giant sniff', 'glow shimmer', 'crowd gasp', 'circle draw', 'leap', 'night rumble', 'moon steps', 'heart thump', 'giant charge', 'road cracks', 'lean-in hit', 'fist whoosh', 'giant winds up', 'sad slide', 'kids cheer'}  # keeps the mix clear of the voice
def put(name, x, t, g=.5, pan=0.):
    if name in DROP: return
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
# act 1
put('charge', charge(.42), W_('hook', 'one') - .46, .2); put('PUNCH boulder', punch_hit(1.0, 88), W_('hook', 'one') - .04, .8); put('rubble', rubble(1.0), W_('hook', 'one') + .1, .3)
put('card snap', flip(), s('just') - .02, .34); put('charge', charge(.35), W_('break', 'anything') - .4, .18); put('PUNCH vault', nrm(punch_hit(1.5, 95) + .55 * clang(1.5, 300)), W_('break', 'anything') - .04, .7)
put('zoom whoosh', whoosh(.55, 500, 5200, .7), s('guy') - .2, .42); put('mosquito buzz', buzz(e_('missed') - s('used') - .3), s('used') - .05, .1, .3); put('fist whoosh', whoosh(.34, 400, 5000), W_('missed', 'missed') - .2, .5); put('HOUSE boom', punch_hit(1.5, 62), W_('house', 'house') - .05, .95); put('house rubble', rubble(1.1), W_('house', 'house') + .12, .34); put('mosquito lands', pop(700), W_('house', 'house') + .52, .22, .1)
# act 2
put('fist glow', shimmer(.7), W_('nico', 'still') - .05, .2); put('hum', charge(.5), W_('glows', 'fist') - .25, .12); put('ribbit', ribbit(), W_('waffles', 'waffles') + .12, .4, -.3); put('growl', nrm(ribbit() + .4 * np.pad(purr(.24), (0, 0))[:len(ribbit())] if len(purr(.24)) >= len(ribbit()) else ribbit()), W_('angry', 'angry') - .05, .34, -.1)
put('PUNCH monday', punch_hit(.6, 118), W_('teacher', 'monday') - .03, .6); loop('blocks clack', lambda k: knock(), W_('teacher', 'monday') + .33, W_('teacher', 'monday') + .62, .07, .3); put('kids cheer', cheer(1.1), W_('mondays', 'mondays') - .02, .2)
put('PUNCH mountain', punch_hit(1.7, 54), W_('mountain', 'mountain') - .03, .85); put('rockslide', rubble(1.3), W_('mountain', 'mountain') + .15, .32); put('sad trombone', trom(), W_('next', 'next') + .1, .2)
put('running away', step(), s('five') + .3, .24); put('riser', whoosh(max(.5, s('anymore') - s('five') - .5), 200, 5500, .95), s('five') + .4, .34); put('HIGH FIVE boom', punch_hit(1.6, 50), s('anymore') - .1, .95); put('debris rain', rubble(1.0), s('anymore') + .1, .3); put('shoe sizzle', flt(nz(.7), 3000, 9000) * env(.7, .1, 2) * .5, e_('anymore') - .02, .1)
# act 3
put('soft chime', ding(1319, 1.2), W_('mitt', 'oven'), .18); put('shower', nrm(flt(nz(e_('shower') - s('shower') + .2), 1500, 9000)), s('shower') - .05, .07); put('duck squeak', nrm(sweep(900, 1700, .12) * env(.12, .01, 2)), W_('shower', 'shower') + .1, .2, .4); put('dark note', ding(262, 1.4), W_('rude', 'rude') - .02, .3)
put('night rumble', rumble(e_('shake') - W_('shake', 'ground') + .1), W_('shake', 'ground'), .24); put('bed rattle', knock(), W_('shake', 'shake'), .22)
for i in range(3): put(f'distant step {i + 1}', stomp(1 - .06 * i), W_('boom', 'boom', i) - .03, .5 + .13 * i); put('glass tinkle', ding(2637, .5), W_('boom', 'boom', i) + .05, .07 + .03 * i, .3)
put('thunder', thunder(), W_('thunder', 'thunder') - .1, .4); put('FOOT slam', stomp(.92), W_('footsteps', 'footsteps') - .01, 1.); put('road cracks', rubble(1.1), W_('footsteps', 'footsteps') + .08, .36)
# act 4
def grind(d): t = T(d); return nrm(flt(nz(d), 60, 900) * (.35 + .65 * np.abs(np.sin(2 * np.pi * 7 * t + 2 * np.sin(5 * t)))) * np.sin(np.pi * t / d) ** .6)
put('stone grind', grind(1.0), s('giant') + .1, .2); put('fist grind', grind(.8), W_('pulled', 'pulled') - .05, .22)
put('low brass', nrm(voice(np.full(int(1.3 * SR), 73.), [(300, 120, 1), (700, 160, .6), (1500, 300, .3)], 1.3) * np.minimum(1, T(1.3) / .08) * np.minimum(1, (1.3 - T(1.3)) / .4)), W_('giant', 'giant') - .05, .42); put('PAN CLANG', clang(1.6, 392), s('space') + .27, .5); put('fly away', nrm(sweep(1500, 420, .9) * env(.9, .05, 1.2)), s('space') + .5, .1, .4)
put('giant breath', nrm(flt(nz(1.0), 70, 380) * np.sin(np.pi * T(1.0) / 1.0)), s('back'), .2); put('giant fist ignites', nrm(charge(.45)), W_('too', 'too') - .45, .26); put('ignite boom', boom(1.2, 60), W_('too', 'too') - .04, .7); steps('panic running', 0, s('hero'), e_('hero'), .13, .24); put('crowd panic', cheer(.8), s('hero'), .13); put('sad slide', nrm(sweep(620, 300, .5) * env(.5, .03, 1.2)), W_('wasted', 'wasted'), .16)
for k in ('mosquito', 'monday', 'mountain'): put(k + ' stamp', boom(.45, 92), W_('three', k) - .05, .5)
put('hero shimmer', shimmer(1.0), W_('only', 'glowing') - .1, .2); put('heart thump', boom(.4, 62), W_('mine', 'mine') - .03, .5)
# act 5
put('night wind', wind(e_('knees') - s('walked')), s('walked') - .05, .09); steps('lonely steps', 0, s('walked') + .1, e_('walked'), .34, .34); loop('knees knock', lambda k: knock(), W_('knees', 'knees'), e_('knees') + .05, .085, .28); put('giant winds up', creak(), W_('pulled', 'pulled'), .26); put('giant charge', charge(1.0), s('swung') - .1, .2); put('SWING whoosh', whoosh(.5, 250, 6000, .6), W_('swung', 'swung') - .16, .7); put('tiny tap', pop(300), W_('bump', 'bump') - .3, .1)
put('bump sparkle', shimmer(1.3), W_('bump', 'bump') - .02, .3); put('BUMP boom', boom(1.4, 66), W_('bump', 'bump') - .05, .7); put('confetti pop', nrm(pop(380)), W_('bump', 'bump'), .4); put('giant sniff', nrm(flt(nz(.4), 500, 2400) * np.sin(np.pi * T(.4) / .4) ** 2), e_('fight') - .1, .12); steps('moon steps', 0, s('sixty'), W_('sixty', 'just') - .1, .27, .26); put('sorry chime', ding(1047, 1.6), W_('sixty', 'sorry'), .24)
# act 6
loop('mitt tugs', lambda k: nrm(flt(nz(.08), 900, 5000) * env(.08, .01, 4)), W_('took', 'off') - .35, e_('took') + .2, .18, .2); put('mitt pop', pop(260), s('glowing') - .25, .42); put('GLOW boom', boom(1.8, 52), W_('glowing', 'glowing') - .05, .85); put('glow shimmer', shimmer(1.2), W_('glowing', 'glowing') - .03, .28); put('crowd gasp', nrm(flt(nz(.45), 700, 3800) * np.sin(np.pi * T(.45) / .45) ** 1.5), s('never') - .02, .16)
put('PAN CLANG', clang(1.6, 392), W_('pan', 'frying') - .04, .42); put('rewind', nrm(sweep(300, 2400, .4) * env(.4, .05, 1.5)), s('first') - .3, .13); put('circle draw', nrm(unwind(.3)), W_('first', 'first') + .02, .18); put('lean-in hit', boom(.6, 85), s('check'), .4)
put('mosquito returns', buzz(max(.5, W_('screen', 'your') - W_('hold', 'mosquito') + .1), 215), W_('hold', 'mosquito') - .15, .15, -.3); put('lands on lens', nrm(knock() + .5 * np.pad(pop(200), (0, 0))[:len(knock())]), W_('screen', 'your') - .04, .5); put('leap', whoosh(max(.4, W_('no', 'no') - s('no') + .25), 250, 5500, .92), s('no') - .25, .4); put('SCREEN PUNCH', punch_hit(1.2, 70), W_('no', 'no') - .03, .95); put('glass shatter', glass(), W_('no', 'no') - .01, .5); put('loop riser', whoosh(.55, 250, 6500, .97), D['duration'] - .55, .34)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5 if k in ('house', 'anymore', 'footsteps', 'no') else .62)
    elif h >= 4 and k in ('shower', 'rude', 'mine', 'never', 'first'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .36)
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
for a, b in ((e_('missed') + .05, W_('house', 'house') - .06), (e_('five') + .05, s('anymore') - .11), (W_('rude', 'rude') - .3, W_('rude', 'rude') - .03), (e_('thunder') + .06, W_('footsteps', 'footsteps') - .03), (e_('back') + .02, s('too') - .04), (e_('only') + .04, s('mine') - .06), (e_('swung') + .04, s('nothing') - .03), (e_('nothing') + .03, W_('bump', 'bump') - .05), (e_('took') + .04, W_('glowing', 'glowing') - .05), (W_('what', 'wait') + .3, W_('what', 'what') - .05), (e_('what') + .04, s('pan') - .05), (e_('screen') + .05, W_('no', 'no') - .05)): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
g *= np.interp(tt, [0, .75, 1.0], [.5, .5, 1])      # let the first words land
bed = bed * g[:, None]; dyn = np.interp(tt, [0, s('shake') - .2, s('shake'), s('boom') - .1, W_('footsteps', 'footsteps') - .05, W_('footsteps', 'footsteps'), s('walked') - .1, s('walked'), s('pulled') - .1, s('pulled'), s('nothing') - .1, s('nothing'), W_('bump', 'bump') - .1, W_('bump', 'bump'), s('fight'), s('took') - .1, s('took'), W_('glowing', 'glowing')], [1, 1, .8, .74, .7, 1, 1, .78, .78, 1, 1, .66, .66, 1.12, .86, .86, .8, 1.1]); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

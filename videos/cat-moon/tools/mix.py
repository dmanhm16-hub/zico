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
DROP = {'swish', 'sunglasses boom', 'tiny squeak', 'hat toss', 'lamp thud', 'finger tick', 'eye blink', 'camera flash', 'heartbeat', 'soft boom', 'circle draw', 'shrink pop', 'flat pop', 'kitten stomps', 'moon yelp', 'needle clicks', 'lantern swell', 'cricket'}  # keeps density near 7.5 hits / 10 s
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
# act 1
put('sub boom', boom(), 0, .7); put('sign pop', pop(), W_('hook', 'look') - .02, .36); put('eyes pop', pop(240), W_('lookback', 'back') - .02, .4); steps('shuffling feet', 0, s('shoes'), e_('shoes'), .21, .22)
put('bonk', np.pad(boing(), (0, 9000)) * .7 + np.pad(boom(.5, 95), (0, 60000))[:len(boing()) + 9000], W_('bump', 'bump') + .08, .5); put('zoom whoosh', whoosh(.55, 500, 5200, .7), s('guy') - .2, .45); put('peek chime', ding(1319, .9), W_('follows', 'time'), .16); steps('running', 0, W_('follows', 'follows'), e_('follows') + .1, .16, .26)
# act 2
put('ribbit', ribbit(), W_('nico', 'waffles') + .3, .4, -.3); put('shop bell', ding(2349, .9), s('shop') - .02, .22, .3); put('sunglasses boom', boom(.9, 68), s('why') - .06, .5); put('sunglasses ding', ding(1976, .7), W_('why', 'why') + .12, .2)
put('swish', whoosh(.3), s('job') - .18, .3); put('hat toss', whoosh(.45, 400, 3000), W_('hat', 'covers'), .36); put('hat pop', pop(420), W_('hat', 'with') + .05, .34); put('tiny squeak', nrm(sweep(1300, 1900, .12) * env(.12, .01, 2)), W_('small', 'small'), .14); put('school bell', nrm(np.concatenate([ding(1480, .5)[:int(.09 * SR)] for _ in range(6)])), s('drawing') - .06, .18, -.3); put('cricket', nrm(np.concatenate([np.sin(2 * np.pi * 4300 * T(.03)) * np.hanning(int(.03 * SR)) * (i % 5 < 3) for i in range(12)])), e_('small') + .01, .09, .5)
# act 3
put('soft boom', boom(1.0, 58), s('gran') - .05, .42); put('wink ding', ding(2093, .7), W_('winks', 'winks') + .03, .22); put('moon wink', ding(1047, 1.4), W_('winkback', 'winks') + .05, .24); loop('needle clicks', lambda k: click(2300 + 500 * (k % 2)), s('asked'), e_('asked') + .1, .235, .15); put('hush chime', ding(1319, 1.2), W_('see', 'see'), .2)
put('ominous boom', boom(1.4, 55), s('wrong') - .05, .55); put('closer riser', whoosh(.9, 150, 2600, .93), s('closer'), .36)
for i, k in enumerate(('monday', 'wednesday')): put(k + ' slam', boom(.6, 92 - 14 * i), s(k) - .06, .5)
put('window slam', boom(.8, 60), W_('friday', 'window') - .06, .6); steps('running to mayor', 0, s('told'), s('told') + .7, .17, .28); put('lamp thud', boom(.5, 82), s('lamp') - .05, .36); put('lamp ding', ding(1760, .6), W_('lamp', 'lamp'), .18)
# act 4
put('snore', snore(), s('pretend') - .05, .4); put('eyelid creak', creak(), W_('pretend', 'pretending') - .05, .22); put('yarn sparkle', shimmer(.8), W_('saw', 'giant'), .2); loop('butt wiggle', lambda k: pop(260 + 60 * (k % 2)), W_('wiggle', 'wiggled'), e_('wiggle') + .05, .12, .2); put('ribbit', ribbit(), e_('again') + .02, .36, -.3)
put('slow-mo riser', nrm(whoosh(max(.5, s('hit') - s('swiped') - .1), 120, 2600, .93)), s('swiped') + .05, .4); h = W_('hit', 'hit') - .05; put('whack', nrm(boom(.7, 105) + .5 * np.pad(flt(nz(.12), 800, 6000) * env(.12, .001, 8), (0, int(.7 * SR) - int(.12 * SR)))), h, .7); put('moon yelp', meow(1.5, .4), h + .16, .2)
put('falling', nrm(sweep(1500, 260, .8) * env(.8, .02, 1.4)), s('fell'), .12, -.3); put('impact boom', boom(1.6, 48), s('fell') + .8 * (s('rolled') - s('fell')), .8); put('rolling rumble', rumble(e_('stopped') - s('rolled') - .3), s('rolled'), .42); put('crowd scream', cheer(.9), s('rolled') + .05, .17); put('squash', nrm(sweep(420, 90, .22) * env(.22, .004, 3) + .4 * flt(nz(.22), 200, 1500) * env(.22, .002, 6)), W_('over', 'that') - .04, .5); put('flat pop', pop(200), W_('over', 'that') + .3, .3); put('house thud', boom(.9, 58), W_('stopped', "grandmas") - .1, .6); put('lights-out thunk', boom(1.2, 46), W_('dark', 'dark') - .03, .7)
# act 5
put('night wind', wind(s('smaller') - s('found')), s('found') - .1, .08); put('ribbit', ribbit(), s('found') + .15, .34, -.3); put('finger tick', click(1800), W_('dont', 'not'), .3); put('yank', nrm(whoosh(.35, 500, 4500, .5)), W_('pulled', 'pulled') - .15, .5); put('unwinding', unwind(e_('smaller') - s('smaller') + .1), s('smaller'), .13)
for i in range(3): put('shrink pop', pop(300 + 120 * i), W_('smaller', 'smaller', i), .34)
put('inner thump', boom(.6, 64), W_('moved', 'moved') - .04, .6); put('heartbeat', boom(.35, 60), s('never') - .32, .3); put('light riser', whoosh(max(.4, s('kitten') - e_('never')), 300, 7000, .95), e_('never'), .42)
h = W_('kitten', 'kitten') - .05; put('REVEAL boom', boom(2.0, 52), h, .9); put('reveal shimmer', shimmer(1.2), h + .04, .26); put('kitten mew', mew(), h + .42, .34); put('camera flash', flt(nz(.25), 1200, 9000) * env(.25, .001, 7) * .3, s('lost') - .06, .5); put('soft boom', boom(1.0, 60), s('playing') - .05, .4); put('lantern swell', shimmer(1.6), s('waving'), .2); put('tear drop', nrm(sweep(700, 1700, .1) * env(.1, .002, 4)), W_('waving', 'way'), .2, .3); put('heart chime', ding(1047, 1.8), W_('blanket', 'blanket'), .2)
# act 6
put('small meow', meow(.8, .6, 1), e_('still') + .02, .16); h = W_('hug', 'biggest') - .05; put('HUG boom', boom(1.6, 55), h, .8); put('hug shimmer', shimmer(1.2), h, .24); put('happy mew', mew(), s('second') - .1, .26); put('needles down', click(1800), W_('second', 'ready'), .26); put('double purr', purr(e_('purr') - s('purr') + .3), s('purr') - .05, .5); put('snore', snore(), W_('purr', 'warm'), .24)
steps('kitten stomps', 0, s('still2'), e_('still2'), .3, .3); put('kitten mew', mew(), W_('still2', 'still') + .3, .22, .3); put('ears pop', pop(500), W_('ears', 'ears') + .02, .36); put('rewind', nrm(sweep(300, 2400, .4) * env(.4, .05, 1.5)), s('first') - .3, .13); put('circle draw', nrm(unwind(.3)), W_('first', 'very') + .1, .16); put('lean-in hit', boom(.6, 85), s('check'), .4); put('ribbit', ribbit(), e_('check') + .04, .36, -.3)
put('low drone', nrm(flt(nz(e_('down') - s('hold') + .3), 40, 130)), s('hold'), .22); put('sky boom', boom(1.8, 44), W_('who', 'there') - .06, .9); put('eye open', creak(), W_('who', 'there') - .02, .28); put('eye blink', click(1300), W_('who', 'there') + 1.0, .3); put('loop riser', whoosh(.7, 250, 6500, .97), D['duration'] - .7, .4)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .55 if k in ('hit', 'who') else .66)
    elif h >= 4 and k in ('hook', 'teeth', 'closer', 'wiggle', 'pulled', 'ears'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .4)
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
for a, b in ((e_('shop') + .02, s('why') - .08), (W_('winkback', 'moon') + .15, W_('winkback', 'winks') - .03), (W_('friday', 'my') - .02, W_('friday', 'window') - .05), (e_('swiped') + .02, W_('hit', 'hit') - .05), (e_('dark') + .05, s('found') - .1), (e_('dont') + .02, W_('pulled', 'pulled') - .06), (e_('moved') + .1, s('never') - .02), (e_('never') + .02, W_('kitten', 'kitten') - .05), (e_('waving') + .02, W_('know', 'how') - .05), (e_('blanket') + .05, s('still') - .08), (e_('still') + .02, W_('hug', 'biggest') - .05), (e_('hold') + .02, s('down') - .05), (e_('down') + .02, W_('who', 'there') - .05)): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
bed = bed * g[:, None]; dyn = np.interp(tt, [0, s('found') - .3, s('found'), s('smaller') - .1, s('smaller'), s('lost') - .1, s('lost'), s('still') - .1, s('still'), W_('hug', 'biggest') - .1, W_('hug', 'biggest'), s('hold') - .1, s('hold')], [1, 1, .74, .74, 1, 1, .82, .82, .82, .82, 1.12, 1.12, .8]); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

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
DROP = {'swish', 'low hit', 'gasp hit', 'blink thud', 'paw hit', 'sign pop', 'soft boom', 'run hit', 'deadpan thud', '300 hit', 'steps to door', 'found shimmer', 'camera flash', 'thread pluck', 'size house', 'size car', 'glow shimmer', 'purr', 'heave boom', 'moon chime', 'boing', 'lean-in hit', 'swish', 'ding', 'crown glint', 'cold breeze', 'door pop', 'awkward squeak', 'question chime', 'lonely chime', 'soft wind', 'heave', 'rope creak', 'needles down', 'teeth chatter', 'far sad meow', 'thread glint', 'yarn bounce', 'pole thunk', 'heart chime', 'shrink'}  # keeps density near 7 hits / 10 s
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
# act 1-2
put('sub boom', boom(), 0, .75); put('paw hit + bonk', np.pad(boing(), (0, 20000)) * .5 + np.pad(boom(.6, 90), (0, 20000))[:len(boing()) + 20000], .62, .5, .3); put('paw hit', boom(.6, 90), 1.62, .5, -.3)
h = W_('swipe1', 'morning') - .08; put('whoosh', whoosh(.45), h - .27, .55, .2); put('sunrise boom', boom(.9), h, .6)
h = W_('swipe2', 'night') - .08; put('whoosh', whoosh(.45), h - .27, .55, -.2); put('night boom', boom(.9, 62), h, .6)
put('camera flash', flt(nz(.25), 1200, 9000) * env(.25, .001, 7) * .3, s('years') - .06, .5); put('found shimmer', shimmer(.8), W_('years', 'found'), .22); put('sign pop', pop(), s('never') + .02, .42); put('ding', ding(2093, .7), W_('never', 'missed') + .05, .28)
# act 3
put('zoom whoosh', whoosh(.55, 500, 5200, .7), s('guy') - .2, .5); put('blink thud', boom(.5, 85), W_('blink', 'blinked') + .02, .45); put('calendar flip', flip(), W_('blink', 'missed') - .02, .5, .4); put('-1 day trombone', trom(), W_('blink', 'tuesday') + .3, .2)
put('swish', whoosh(.3), s('nico') - .15, .35); put('ding', ding(1760, .6), W_('nico', 'nico'), .22); put('ribbit', ribbit(), W_('nico', 'waffles') + .34, .42, -.3); put('crown glint', ding(2637, .9), W_('smart', 'smart'), .2, -.2)
# act 4
put('swish', whoosh(.3), s('mayor') - .18, .35); put('pole thunk', boom(.45, 110), W_('mayor', 'one'), .45); put('zoom-out whoosh', whoosh(.8, 250, 2600, .5), s('scratch') - .15, .45); loop('scratch scratch', lambda k: flt(nz(.12), 900, 5000) * np.hanning(int(.12 * SR)) * .35, W_('scratch', 'behind') - .05, e_('scratch') + .1, .2, .42); put('purr', purr(1.2), W_('scratch', 'behind'), .5)
put('sign pop', pop(430), s('weekend'), .4); put('gasp hit', boom(.6, 95), W_('weekend', 'nobody'), .5); put('school bell', nrm(np.concatenate([ding(1480, .5)[:int(.09 * SR)] for _ in range(6)])), s('school') - .06, .2, -.3); put('snore', snore(), s('school') + .6, .5, .2)
put('low hit', boom(.7, 70), s('class') - .02, .5); put('cricket', nrm(np.concatenate([np.sin(2 * np.pi * 4300 * T(.03)) * np.hanning(int(.03 * SR)) * (i % 5 < 3) for i in range(17)])), e_('class') + .02, .1, .5)
put('shop bell', ding(2349, .9), s('shop') - .02, .24, .3); put('swish', whoosh(.3), W_('shop', 'pajamas') - .12, .28); put('sunglasses ding', ding(1976, .7), W_('both', 'both') - .02, .24); put('low hit', boom(.6, 85), s('both') - .04, .4)
put('whoosh in', whoosh(.7, 250, 2400, .5), s('gran') - .15, .4); put('door pop', pop(360), W_('gran', 'grandma') + .1, .28); loop('needle clicks', lambda k: click(2300 + 500 * (k % 2)), s('knits'), e_('knits') + .1, .235, .15); put('swish', whoosh(.3), s('asked') - .18, .28); put('hush chime', ding(1319, 1.2), W_('surprise', 'surprise'), .22); put('cold breeze', whoosh(1.1, 200, 1400, .5), W_('winter', 'winter') - .1, .3); put('soft boom', boom(1.0, 60), W_('winter', 'coming'), .45); put('snap back pop', pop(620), s('nowinter') - .02, .36); put('awkward squeak', nrm(sweep(700, 1150, .13) * env(.13, .01, 2)), e_('nowinter') + .1, .13)
put('ominous boom', boom(1.4, 55), s('notice') - .05, .55); put('question chime', ding(1175, 1.2), W_('notice', 'strange') + .1, .2); put('shrink', nrm(sweep(900, 380, .6) * env(.6, .02, 2)), W_('smaller', 'smaller'), .13)
for i, k in enumerate(('monday', 'wednesday', 'friday')): put('strip slam', boom(.5, 95 - 12 * i), s(k) - .06, .55); put('size ' + ('house', 'car', 'orange')[i], pop(330 + 170 * i), W_(k, ('house', 'car', 'orange')[i]), .32)
loop('running steps', lambda k: step(), s('told'), s('told') + .75, .17, .3); put('swish', whoosh(.3), s('far') - .18, .3); put('deadpan thud', boom(.5, 80), W_('far', 'just') - .04, .42); put('ribbit', ribbit(), e_('far') + .08, .36, -.3)
# act 5
put('dusk boom', boom(1.4, 50), s('ready') - .05, .6); loop('butt wiggle', lambda k: pop(260 + 60 * (k % 2)), W_('wiggle', 'wiggled'), e_('wiggle') + .1, .12, .2); put('eye zoom', whoosh(.4, 500, 5000, .7), s('swiped') - .2, .45); put('slow-mo riser', nrm(whoosh(max(.5, s('missed') - W_('swiped', 'at') - .05), 120, 2600, .93)), W_('swiped', 'at'), .42)
h = s('missed') - .02; put('huge whiff', whoosh(.5, 250, 5200, .45), h - .2, .42); put('sun falling', nrm(sweep(1500, 240, .75) * env(.75, .02, 1.6)), h + .1, .11, .3); put('impact boom', boom(1.8, 50), h + .62, .85); put('sad meow', meow(.62, .75, 1), h + .8, .28)
put('blizzard', wind(e_('house') - s('nomorning') + .3), s('nomorning') - .35, .11); put('sign boom', boom(1.2, 55), s('snowed') - .05, .5); put('teeth chatter', nrm(np.concatenate([click(1500) * (.5 + .5 * R.random()) for _ in range(12)])), W_('froze', 'everyone'), .16); put('day 9 hit', boom(.7, 70), s('froze') - .04, .45); put('ice crack', ice(), s('even') - .02, .5)
put('lonely chime', ding(784, 1.6), W_('paw', 'paw'), .16); put('small sad meow', meow(.8, .6, 1), e_('paw') + .02, .16); put('tear drop', nrm(sweep(700, 1700, .1) * env(.1, .002, 4)), e_('sad') + .12, .22, .3)
put('ribbit', ribbit(), W_('pointed', 'waffles') + .1, .4, -.3); put('discovery shimmer', shimmer(1.0), s('thread'), .24); put('soft boom', boom(1.0, 58), s('thread'), .42); put('thread glint', ding(3136, 1.0), W_('thread', 'golden'), .2, .3)
loop('snow steps', lambda k: step(), s('follow'), W_('follow', 'way') + .1, .185, .28); put('jump whoosh', whoosh(.5), s('roofs') - .12, .5); put('boing', boing(), s('roofs') + .05, .2); put('run hit', boom(.5, 80), W_('roofs', 'past'), .42); put('gust', whoosh(.9, 200, 2200, .5), s('snow') - .15, .5); loop('steps to door', lambda k: step(), s('house'), s('house') + .95, .26, .3)
op = e_('house') + .22; put('heartbeat', boom(.35, 60), e_('house') + .02, .3); put('door creak', creak(), op - .05, .32, .2); put('light riser', whoosh(max(.3, s('fire') - .1 - op), 300, 7000, .95), op, .5)
h = s('fire') - .1; put('REVEAL boom', boom(2.0, 52), h, .95); put('reveal shimmer', shimmer(1.3), h + .02, .28); put('shock hit', boom(.5, 90), W_('fire', 'ball') - .04, .45); put('yarn bounce', pop(300), s('yarn') + .05, .32); put('ding', ding(1568, 1.0), W_('yarn', 'yarn') + .05, .26); put('zoom-out whoosh', whoosh(.9, 250, 2600, .5), s('all') - .1, .4); put('300 hit', boom(.9, 62), W_('all', '300') - .03, .5); put('ding', ding(1760, .8), W_('all', 'years'), .2)
put('soft wind', whoosh(1.2, 200, 1100, .5), s('window') - .1, .22); put('far sad meow', flt(meow(.9, .6, 1), 300, 2200), W_('window', 'window') + .05, .13); put('heart chime', ding(1047, 1.8), W_('cold', 'cold'), .2)
# act 6
put('heave boom', boom(.8, 70), s('town') - .04, .55); put('heave', boom(.5, 85), W_('town', 'put'), .5); put('rope creak', creak(), W_('town', 'whole'), .18); put('glow riser', nrm(whoosh(max(.5, s('wears') - .06 - s('glow') - .2), 200, 6500, .95)), s('glow') + .2, .4); put('glow shimmer', shimmer(1.4), W_('glow', 'glow') - .1, .22)
h = s('wears') - .06; put('TRIUMPH boom', boom(1.8, 55), h, .95); put('happy meow', meow(.75, .8), h + 1.45, .24, .1); put('morning pop', boom(.6, 90), W_('wakes', 'morning') - .1, .45); put('lights-out thunk', boom(.7, 62), W_('naps', 'night') - .2, .45); put('snore', snore(), W_('naps', 'night') + .1, .3)
put('crowd cheer', cheer(1.6), s('fluffy') - .05, .24); put('low hit', boom(.6, 80), s('fluffy') - .05, .45); put('+1 day ding', ding(2093, 1.0), W_('tuesday', 'tuesday') + .02, .3); put('swish', whoosh(.3), s('tuesday') - .18, .3); put('thread glint', ding(2637, .9), W_('clue', 'thread'), .22); put('soft boom', boom(.8, 68), W_('clue', 'whole'), .42); put('rewind', nrm(sweep(300, 2400, .4) * env(.4, .05, 1.5) * (1 + .5 * np.sign(np.sin(2 * np.pi * 30 * T(.4))))), s('first') - .3, .13); put('camera flash', flt(nz(.25), 1200, 9000) * env(.25, .001, 7) * .3, s('first') - .06, .45)
put('lean-in hit', boom(.6, 85), s('check'), .45); put('ribbit', ribbit(), e_('check') + .06, .4, -.3); h = s('hurry') - .06; put('night slam', boom(1.5, 50), h, .75); put('whoosh', whoosh(.5), h - .2, .5); put('needles down', click(1800), W_('finished', 'finished') + .2, .3); put('deep boom', boom(1.8, 45), s('moon') - .07, .7); put('moon chime', ding(1245, 1.8), W_('moon', 'moon') + .1, .24); put('thread pluck', nrm(sweep(330, 300, .5) * env(.5, .002, 5)), e_('moon') + .15, .25); put('loop riser', whoosh(.8, 250, 6500, .97), D['duration'] - .8, .45)
def sting(): return nrm(boom(.9, 80) + .5 * np.pad(flt(nz(.3), 1500, 7000) * env(.3, .001, 9), (0, int(.9 * SR) - int(.3 * SR))) + .25 * nrm(sum(sweep(f, f * .97, .9) * env(.9, .003, 6) for f in (311, 440, 622))))
for t0, h, k, w0 in D['punch']:                       # the voice bursts
    if h >= 5: put('twist sting', sting(), t0 - .03, .5 if k == 'missed' else .7)
    elif h >= 4 and k in ('blink', 'weekend', 'nowinter', 'wiggle', 'tuesday'): put('punch pop', nrm(np.pad(pop(300), (0, int(.4 * SR) - int(.09 * SR))) + .8 * boom(.4, 100)), t0 - .02, .42)
put('eyes pop', pop(240), W_('back', 'back') - .02, .4); put('eyes blink', click(1500), W_('back', 'back') + .72, .3)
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
for a, b in ((W_('blink', 'and') - .05, W_('blink', 'missed') - .03), (e_('class') + .02, W_('fiftytwo', 'fiftytwo') - .03), (e_('swiped') + .02, s('missed') - .04), (e_('missed') + .12, s('nomorning') - .1), (e_('house') + .02, s('fire') - .12), (e_('fire') + .02, W_('yarn', 'yarn') - .04), (e_('all') + .02, s('who') - .1), (e_('cold') + .05, s('town') - .1), (e_('glow') + .02, s('wears') - .06), (e_('moon') + .02, W_('back', 'back') - .04)): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
bed = bed * g[:, None]; dyn = np.interp(tt, [0, s('nomorning') - .3, s('nomorning'), s('follow') - .1, s('follow') + .3, s('window') - .2, s('window') + .2, s('town') - .1, s('town'), s('wears') - .1, s('wears'), s('hurry') - .1, s('hurry') + .1], [1, 1, .72, .72, 1, 1, .74, .74, .95, .95, 1.12, 1.12, .8]); vo = vo * np.interp(dyn, [.7, 1.12], [.82, 1.05]); bed = bed * dyn[:, None]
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

"""Synthesised SFX + ducked mix. usage: mix.py <project> <bed.wav> <out.wav>   (writes sfx.wav stem + cues.json too)"""
import sys, json, numpy as np, soundfile as sf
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
# --- hook
put('sub boom', boom(), .0, .75); put('paw whoosh', whoosh(.42), .42, .55, .4); put('sun bonk', boing(), .62, .3, .3); put('low hit', boom(.6, 90), .62, .5); put('paw whoosh', whoosh(.42), 1.40, .5, -.4); put('low hit', boom(.6, 90), 1.62, .5); put('sun bonk', boing(), 1.62, .24, -.3)
h = s('swipe1') + .32; put('whoosh', whoosh(.45), h - .27, .6, .2); put('boom', boom(.9), h, .65); put('sunrise shimmer', shimmer(.7), h + .03, .22)
h = s('swipe2') + .5; put('whoosh', whoosh(.45), h - .27, .6, -.2); put('boom', boom(.9, 62), h, .65); put('night chime', ding(880, 1.2), h + .12, .2)
put('camera flash', flt(nz(.25), 1200, 9000) * env(.25, .001, 7) * .3, s('years') - .06, .5); put('boom', boom(1.0, 60), s('years') - .05, .5); put('sign pop', pop(), 5.82, .4); put('ding', ding(2093, .7), wd('missed') + .05, .28); put('purr', purr(1.0), 5.95, .35)
put('zoom whoosh', whoosh(.55, 500, 5200, .7), s('guy') - .2, .5); put('pop', pop(430), s('guy') + .34, .3)
for i in range(3): put('blink flick', whoosh(.2, 900, 6500, .5), s('blink') + .3 + i * .3, .3, (-1) ** i * .5)
put('low hit', boom(.5, 85), s('blink') + .3, .45); put('calendar flip', flip(), s('tuesday') - .02, .5, .4); put('gasp hit', boom(.6, 95), s('tuesday') + .22, .5); put('-1 day buzz', trom(), wd('tuesday') + .28, .2)
put('swish', whoosh(.3), s('nico') - .15, .35); put('pop', pop(620), s('nico') + .12, .34); put('ding', ding(1760, .6), wd('nico'), .22); put('pop', pop(760), s('waffles') - .05, .3); put('quack quack', quack(), S['waffles']['e'] + .06, .5)
put('school bell', nrm(sum(ding(1480 + 0 * i, .5)[:int(.5 * SR)] * 0 for i in range(1)) + np.concatenate([ding(1480, .5)[:int(.09 * SR)] for _ in range(6)])[:int(.5 * SR)]), s('school') - .06, .2, -.3); put('snore', snore(), s('school') + .55, .5, .2); put('swish', whoosh(.3), s('never') - .2, .35); put('low hit', boom(.7, 70), s('never') + .02, .5); put('cricket', nrm(np.concatenate([np.sin(2 * np.pi * 4300 * T(.03)) * np.hanning(int(.03 * SR)) * (i % 5 < 3) for i in range(17)])), S['never']['e'] - .05, .1, .5)
for i in range(11): put('needle click', click(2300 + 500 * (i % 2)), s('knits') - .05 + i * .235, .16, (-1) ** i * .25)
put('swish', whoosh(.3), s('knits') - .22, .3); put('cat meow (far)', flt(meow(.8, .6), 300, 2600), S['winter']['e'] + .0, .16, .6)
put('ominous boom', boom(1.4, 55), s('notice') - .05, .55); put('question chime', ding(1175, 1.2), wd('something') + .1, .2)
for i in range(3): put('strip slam', pop(330 - 60 * i), s('smaller') - .06 + i * .2, .4); put('low hit', boom(.5, 95 - 12 * i), s('smaller') - .06 + i * .2, .5)
put('slow-mo riser', nrm(whoosh(1.7, 120, 2600, .93)), s('swiped') + .1, .42); put('deep pulse', boom(1.2, 48), s('swiped') - .05, .5)
h = s('missed') - .02; put('huge whiff', whoosh(.5, 250, 5200, .45), h - .2, .8); put('sun falling', nrm(sweep(1500, 240, .75) * env(.75, .02, 1.6)), h + .1, .11, .3); put('impact boom', boom(1.8, 50), h + .62, .8); put('sad meow', meow(.62, .75, 1), h + .72, .3)
put('blizzard', wind(S['house']['s'] - s('nomorning') + 1.2), s('nomorning') - .35, .15); put('boom', boom(1.4, 50), s('nomorning') - .05, .5); put('sign pop', pop(300), s('nomorning') + .3, .25)
put('teeth chatter', nrm(np.concatenate([click(1500) * (.5 + .5 * R.random()) for _ in range(12)])), s('cold') + .05, .18); put('ice crack', ice(), wd('even') - .02, .5); put('low hit', boom(.6, 80), wd('even') - .02, .5)
put('discovery shimmer', shimmer(1.0), s('saw') + .42, .26); put('soft boom', boom(1.0, 58), s('saw') + .42, .4); put('thread glint', ding(2637, 1.0), wd('thread') + .05, .2); put('thread glint', ding(3136, 1.0), wd('golden'), .2, .3); put('warm chime', ding(1319, 1.2), wd('warm') + .05, .2, -.3)
t = s('follow') - .05
while t < wd('over') - .08: put('snow step', step(), t, .3, .2 * np.sin(t * 9)); t += .185
put('jump whoosh', whoosh(.5), wd('over') - .12, .5); put('boing', boing(), wd('over') - .03, .24); put('gust', whoosh(.8, 200, 2200, .5), wd('through') - .15, .5)
for i in range(4): put('snow step', step(), wd('through') + .05 + i * .28, .32)
for i in range(4): put('snow step', step(), s('house') + i * .26, .32); 
op = S['house']['e'] + .22; put('door creak', creak(), op - .05, .32, .2); put('heartbeat', boom(.35, 60), S['house']['e'] + .02, .3); put('light riser', whoosh(.75, 300, 7000, .95), op, .5)
h = s('fire') - .1; put('REVEAL boom', boom(2.0, 52), h, .9); put('reveal shimmer', shimmer(1.3), h + .02, .3); put('swish', whoosh(.3), s('yarn') - .2, .35); put('yarn bounce', pop(300), s('yarn') + .05, .3); put('ding', ding(1568, 1.0), wd('yarn') + .05, .26); put('zoom-out whoosh', whoosh(.9, 250, 2600, .5), s('all') - .1, .4); put('boom', boom(1.2, 58), wd('whole') - .05, .5)
for i in range(6): put('needle click', click(2300 + 500 * (i % 2)), s('all') + .1 + i * .235, .13, (-1) ** i * .25)
put('awkward squeak', nrm(sweep(700, 1150, .13) * env(.13, .01, 2)), S['lookedcold']['e'] + .1, .14)
h = s('wears') - .06; put('TRIUMPH boom', boom(1.8, 55), h, .9); put('sunburst whoosh', whoosh(.7, 300, 6000, .35), h - .12, .6); put('happy meow', meow(.75, .8), h + 1.0, .26, .1); put('shimmer', shimmer(1.2), h + .1, .24)
put('crowd cheer', cheer(1.55), s('fluffy') - .05, .24); put('purr', purr(1.5), s('fluffy'), .42); put('pop', pop(), s('fluffy') + .02, .3); put('ding', ding(2093, .8), wd('fluffy'), .22)
put('swish', whoosh(.3), s('clue') - .2, .35); put('thread glint', ding(2637, .9), wd('thread', 1), .22); put('low hit', boom(.7, 75), wd('first') - .02, .45); put('ding', ding(1976, .8), wd('shot') + .05, .22)
put('lean-in pop', pop(500), s('check'), .36); put('low hit', boom(.6, 85), s('check'), .45); put('quack quack', quack(), S['check']['e'] + .05, .5)
h = s('moon') - .06; put('night slam', boom(1.5, 50), h, .75); put('whoosh', whoosh(.5), h - .2, .5); put('swish', whoosh(.3), wd('grandma', -1) - .2, .3); put('needles down', click(1800), wd('finished') + .2, .3); put('deep boom', boom(1.8, 45), wd('and', -1) - .07, .7); put('moon chime', ding(1245, 1.8), wd('moon', -1) + .1, .24); put('thread pluck', nrm(sweep(330, 300, .5) * env(.5, .002, 5)), S['moon']['e'] + .15, .25); put('loop riser', whoosh(.8, 250, 6500, .97), D['duration'] - .8, .45)
sfx = sfx[:N]
# --- room reverb on sfx
ir = np.stack([R.standard_normal(int(.7 * SR)) * np.exp(-T(.7) * 9) for _ in range(2)], 1); ir /= np.sqrt((ir ** 2).sum(0)); wet = np.stack([fftconvolve(flt(sfx[:, c], 250), ir[:, c])[:N] for c in range(2)], 1); sfx = sfx + .16 * wet
# --- voice chain
vo, r = sf.read(f'{P}/assets/audio/vo.wav'); vo = resample_poly(vo, SR // r, 1)[:N]; vo = np.pad(vo, (0, N - len(vo))); vo = flt(vo, 75) + .22 * flt(vo, 2500, 6000) - .12 * flt(vo, 180, 420)
def follow(x, a, rel):
    H = 48; e = np.sqrt(np.add.reduceat(x ** 2, np.arange(0, len(x), H)) / H); o = np.zeros_like(e); y = 0; ca, cr = np.exp(-H / SR / a), np.exp(-H / SR / rel)
    for i, v in enumerate(e): c = ca if v > y else cr; y = c * y + (1 - c) * v; o[i] = y
    return np.interp(np.arange(len(x)), np.arange(len(e)) * H, o)
e = follow(vo, .004, .09); gdb = np.minimum(0, -(20 * np.log10(e + 1e-6) + 24) * (1 - 1 / 2.6)); vo = vo * 10 ** (np.maximum(gdb, -9) / 20); vo = vo / np.sqrt((vo[np.abs(vo) > .01] ** 2).mean()) * .15
# --- bed + ducking + dramatic dips
bed, r = sf.read(BED); bed = bed[:N]; bed = np.pad(bed, ((0, N - len(bed)), (0, 0))); bed = bed / np.sqrt((bed ** 2).mean()) * .062
act = follow(vo, .03, .22); act = np.clip(act / .09, 0, 1); g = 1 - .52 * act; tt = np.arange(N) / SR
for a, b in ((S['swiped']['e'] + .02, s('missed') - .04), (S['missed']['e'] + .12, s('nomorning') - .1), (S['house']['e'] + .02, s('fire') - .12), (S['lookedcold']['e'] + .02, s('wears') - .1)): g *= 1 - .97 * np.clip((tt - a) / .1, 0, 1) * np.clip((b - tt) / .03, 0, 1)
bed = bed * g[:, None]; mix = bed + sfx * (1 - .25 * act)[:, None] * .58 + vo[:, None]
f = int(.02 * SR); mix[-f:] *= np.linspace(1, 0, f)[:, None]
import pyloudnorm as pl
m = pl.Meter(SR); x = mix
for _ in range(4):                                   # loudness -> lookahead limiter, repeat
    x = x * 10 ** ((-14.1 - m.integrated_loudness(x)) / 20); pk = np.abs(x).max(1); L = 240; from scipy.ndimage import maximum_filter1d, uniform_filter1d
    gr = np.minimum(1, .80 / np.maximum(maximum_filter1d(pk, 2 * L + 1), 1e-9)); x = x * uniform_filter1d(gr, L)[:, None]
sf.write(OUT, x, SR, subtype='PCM_16'); sf.write(OUT.replace('mix', 'sfx'), sfx * .58, SR, subtype='PCM_16')
json.dump(sorted(cues), open(f'{P}/assets/audio/cues.json', 'w'), indent=0)
rms = np.sqrt(np.add.reduceat((x.mean(1)) ** 2, np.arange(0, N, 2400)) / 2400); db = 20 * np.log10(rms + 1e-9); print(f'LUFS {m.integrated_loudness(x):.2f} peak {20*np.log10(np.abs(x).max()):.2f} RMS {20*np.log10(np.sqrt((x**2).mean())):.1f} P10 {np.percentile(db,10):.1f} DR {np.percentile(db,95)-np.percentile(db,10):.1f} cues {len(cues)} booms {sum("boom" in c[1].lower() or "hit" in c[1] or "slam" in c[1] for c in cues)}')

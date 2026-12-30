"""One song for everybody. The tunes are from composers long dead (free to use) or made up here; every sound is synthesised in this file.
song(name, seconds) -> stereo float array at 48 kHz, starting on the first beat. BPM[name] drives the dance as well."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; R = np.random.default_rng(3); PI2 = 2 * np.pi
BPM = dict(party=136, cucaracha=150, disco=122, turca=138, cancan=160, circus=150, phonk=132, opera=92, tell=168, king=140, fairy=126, band=132, swan=84, tick=120)
N_ = {k: i for i, k in enumerate('C C# D D# E F F# G G# A A# B'.split())}
def hz(n):
    if isinstance(n, (int, float)): return 440 * 2 ** ((n - 69) / 12)
    return 440 * 2 ** ((N_[n[:-1]] + 12 * (int(n[-1]) + 1) - 69) / 12)
T = lambda d: np.arange(int(d * SR)) / SR
def flt(x, lo=None, hi=None, o=2):
    s = butter(o, [lo, hi], 'band', fs=SR, output='sos') if lo and hi else butter(o, lo or hi, 'high' if lo else 'low', fs=SR, output='sos'); return sosfilt(s, x, axis=0)
nz = lambda d: R.standard_normal(int(d * SR))
def adsr(d, a, k, r=.03): t = T(d); return np.minimum(1, t / a) * np.exp(-k * t) * np.minimum(1, np.maximum(0, d - t) / r)
def add(P, k, A=6): return lambda f, d: (lambda t: sum(a * np.sin(PI2 * f * i * t) for i, a in P) * adsr(d, .004, k))(T(d))
def saw(f, t, det=(0,)): return sum(2 * ((f * 2 ** (c / 1200) * t + .37 * i) % 1) - 1 for i, c in enumerate(det)) / len(det)
sq = lambda f, t, w=.5: np.where((f * t) % 1 < w, 1., -1.)
# instruments: (frequency, seconds) -> sound
def brass(f, d): t = T(d); v = saw(f * (1 + .004 * np.sin(PI2 * 5.5 * t) * np.minimum(1, t / .2)), t, (0, 7, -6)); return flt(v, None, min(9000, 900 + f * 4)) * adsr(d, .018, 1.2)
def strings(f, d): t = T(d); return flt(saw(f * (1 + .003 * np.sin(PI2 * 5.6 * t)), t, (0, 9, -8, 4)), 120, 5200) * adsr(d, .03, .5, .05)
def pizz(f, d): return add(((1, 1), (2, .5), (3, .25), (4, .1)), 13)(f, max(d, .25))
def flute(f, d): t = T(d); return (np.sin(PI2 * f * t + .35 * np.sin(PI2 * 5.2 * t)) + .25 * np.sin(PI2 * 2 * f * t) + .05 * flt(nz(d), 1500, 7000)[:len(t)]) * adsr(d, .02, .6)
def oboe(f, d): t = T(d); p = f * (1 + .006 * np.sin(PI2 * 5 * t) * np.minimum(1, t / .3)); ph = np.cumsum(p) / SR; return sum(a * np.sin(PI2 * ph * i) for i, a in ((1, .6), (2, 1), (3, .8), (4, .45), (5, .25), (6, .12))) * adsr(d, .04, .25, .06)
def bell(f, d): return add(((1, 1), (2.76, .45), (5.4, .2), (4, .18)), 5)(f, max(d, .7))
def organ(f, d): t = T(d); return (sum(a * np.sin(PI2 * f * i * t) for i, a in ((1, 1), (2, .7), (3, .4), (4, .4), (8, .15))) * (1 + .15 * np.sin(PI2 * 6.5 * t))) * adsr(d, .008, .4)
def chip(f, d): return flt(sq(f, T(d), .25), None, 9000) * adsr(d, .002, 3) * .8
def cowbell(f, d): d = max(d, .22); t = T(d); return np.tanh(2.2 * flt(sq(f, t) + sq(f * 1.504, t), 350, 7000) * np.exp(-14 * t)) * np.minimum(1, (d - t) / .02)
def stab(f, d): return flt(saw(f, T(d), (0, 12, -12, 5, -5)), 160, 7000) * adsr(d, .004, 4)
def aah(f, d):
    t = T(d); ph = np.cumsum(f * (1 + .02 * np.sin(PI2 * 5.6 * t) * np.minimum(1, t / .12))) / SR; s = 2 * (ph % 1) - 1; return (flt(s, 600, 1050) + .8 * flt(s, 1100, 1600) + .45 * flt(s, 2500, 3400) + .3 * np.sin(PI2 * ph)) * adsr(d, .04, .2, .06)
def reed(f, d): t = T(d); return flt(sq(f, t, .32) + .5 * saw(f, t), 250, 4800) * adsr(d, .012, .7)
def wob(f, d, rate=6): t = T(d); x = np.tanh(3 * (saw(f, t, (0, 14, -14)) + .6 * sq(f / 2, t))); k = .5 - .5 * np.cos(PI2 * rate * t); return (flt(x, None, 260) * (1 - k) + flt(x, None, 3200) * k) * adsr(d, .006, .2)
def sub(f, d): t = T(d); return np.tanh(2.6 * np.sin(PI2 * np.cumsum(f * (1 + 1.4 * np.exp(-34 * t))) / SR)) * adsr(d, .003, 1.6)
def bass(f, d): t = T(d); return flt(saw(f, t, (0, 6)) + sq(f, t), None, 900) * adsr(d, .004, 3)
def tuba(f, d): t = T(d); return flt(saw(f, t), None, 620) * 1.6 * adsr(d, .012, 4)
# drums
def kick(k=1.): t = T(.32); return np.tanh(1.8 * np.sin(PI2 * np.cumsum(48 * k + 150 * np.exp(-38 * t)) / SR) * np.exp(-9 * t)) + .2 * np.pad(flt(nz(.01), 2000), (0, len(t) - 480))
def snare(): t = T(.2); return .8 * flt(nz(.2), 1200, 9000)[:len(t)] * np.exp(-20 * t) + .6 * np.sin(PI2 * 190 * t) * np.exp(-26 * t)
def clap(): t = T(.24); return flt(nz(.24), 900, 6500)[:len(t)] * (np.exp(-90 * (t % .011)) * (t < .033) + np.exp(-20 * t))
def hat(d=.05): t = T(d); return flt(nz(d), 7000)[:len(t)] * np.exp(-4 * t / d)
def crash(): t = T(1.2); return flt(nz(1.2), 4000)[:len(t)] * np.exp(-3.4 * t)
def tabor(): t = T(.22); return np.sin(PI2 * np.cumsum(120 + 90 * np.exp(-40 * t)) / SR) * np.exp(-14 * t) + .25 * flt(nz(.22), 800, 4000)[:len(t)] * np.exp(-30 * t)
class Song:
    def __init__(s, bpm, bars, bpb=4): s.b = 60 / bpm; s.n = int(bars * bpb * s.b * SR); s.L = np.zeros((s.n + 2 * SR, 2))
    def at(s, beat, x, g=1., pan=0.): i = int(beat * s.b * SR); a = (pan + 1) * np.pi / 4; x = x[:max(0, len(s.L) - i)]; s.L[i:i + len(x), 0] += x * g * np.cos(a) * 1.41; s.L[i:i + len(x), 1] += x * g * np.sin(a) * 1.41
    # 'E5:1 D5:.5 -:1' note:beats
    def line(s, ins, txt, g=1., b0=0., tr=0, leg=.95, pan=0., oct2=0.):
        b = b0
        for w in txt.split():
            n, _, d = w.partition(':'); d = float(d or .5)
            if n != '-':
                for m in n.split('+'):
                    f = hz(m) * 2 ** (tr / 12); s.at(b, ins(f, max(.06, d * s.b * leg)), g, pan)
                    if oct2: s.at(b, ins(f * 2, max(.06, d * s.b * leg)), g * oct2, -pan)
            b += d
        return b
    def every(s, step, fn, g, off=0., end=None, pan=0.):
        b = off; e = end if end is not None else s.n / SR / s.b
        while b < e - 1e-6: s.at(b, fn(), g, pan); b += step
    def out(s): x = s.L[:s.n].copy(); t = s.L[s.n:]; x[:min(len(t), s.n)] += t[:s.n] * .6; return x
def room(x, d=.5, k=.14): ir = R.standard_normal((int(d * SR), 2)) * np.exp(-T(d) * 7 / d)[:, None]; ir /= np.sqrt((ir ** 2).sum(0)); return x + k * np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in (0, 1)], 1)

def cancan():
    s = Song(BPM['cancan'], 8); m = 'D5:2 E5 G5 F#5 E5 A5:1 A5:1 A5 B5 F#5 G5 E5:1 E5:1 E5 G5 F#5 E5 D5 D6 C#6 B5 A5 G5 F#5 E5 '
    b = s.line(brass, m, .26, oct2=.25); s.line(strings, m, .16, 0, 12, pan=.4); s.line(brass, m, .26, 16, oct2=.25); s.line(strings, m, .16, 16, 12, pan=.4)
    for i in range(32): s.at(i, tuba(hz('D2' if (i // 4) % 4 in (0, 3) and i % 2 == 0 else 'A2' if i % 2 else 'E2'), .2), .5); s.line(pizz, 'F#4+A4+D5' if (i // 4) % 4 in (0, 3) else 'G4+A4+C#5', .16, i + .5)
    s.every(2, kick, .55); s.every(1, snare, .3, .5); s.every(4, crash, .2); return s.out()
def circus():
    s = Song(BPM['circus'], 8); a = 'C6 B5 A#5:.25 B5:.25 A#5:.25 A5:.25 G#5 G5 F#5 G5 '; b = 'A5 G#5 G5:.25 G#5:.25 G5:.25 F#5:.25 F5 E5 D#5 E5 '; c = 'D5 E5 F5:.25 E5:.25 D#5:.25 E5:.25 C6:.5 A5 G5:1 '; m = a + b + a + b + a + b + a + b
    s.line(organ, m, .2, oct2=.2); s.line(reed, m, .1, pan=.4); e = s.n / SR / s.b
    for i in range(int(e)): s.at(i, tuba(hz(('C2', 'G2')[i % 2] if (i // 4) % 2 == 0 else ('G2', 'C2')[i % 2]), .2), .6); s.line(organ, 'E4+G4+C5' if (i // 4) % 2 == 0 else 'F4+G4+B4', .08, i + .5, leg=.5)
    s.every(1, kick, .4); s.every(1, snare, .28, .5); s.every(4, crash, .22); return s.out()
def phonk():
    s = Song(BPM['phonk'], 4); m = 'F5:.75 F5:.75 G#5:.5 F5:.5 D#5:.5 C5:.5 D#5:.5 F5:.75 F5:.75 A#5:.5 G#5:.5 F5:.5 D#5:.5 C5:.5 '
    for k in (0, 8): s.line(cowbell, m, .42, k)
    for k in range(4):
        for b, n in ((0, 'F1'), (.75, 'F1'), (1.5, 'G#1'), (2.5, 'F1'), (3.25, 'D#1')): s.at(k * 4 + b, sub(hz(n) * 1, .42), .85)
        for b in (0, 1.5, 2.5): s.at(k * 4 + b, kick(.9), .9)
        for b in (1, 3): s.at(k * 4 + b, clap(), .7); s.at(k * 4 + b, snare(), .35)
    s.every(.25, hat, .16, pan=.3); s.every(8, crash, .3); return np.tanh(1.6 * s.out()) * .7
def opera():
    s = Song(BPM['opera'], 4); s.line(aah, 'D5:.5 C#5:.5 C5:.33 C5:.33 C5:.34 B4:.5 A#4:.5 A4:.33 A4:.33 A4:.34 G#4:.5 G4:.5 F4:.33 G4:.33 F4:.34 E4:.5 F4:.5 G4:.5 F4:.5 E4:.5 D4:1 ', .6, 0, 12, 1.0)
    s.line(aah, 'D5:.5 C#5:.5 C5:.33 C5:.33 C5:.34 B4:.5 A#4:.5 A4:.33 A4:.33 A4:.34 G#4:.5 G4:.5 F4:.33 G4:.33 F4:.34 E4:.5 F4:.5 G4:.5 F4:.5 E4:.5 D4:1 ', .6, 8, 12, 1.0)
    for i in range(8): s.line(pizz, 'D3:.75 A3:.25 F3:.5 A3:.5', .8, i * 2); s.line(strings, 'F4+A4:.4', .14, i * 2 + 1); s.at(i * 2 + .75, hat(.09), .2); s.at(i * 2 + 1, hat(.09), .25); s.at(i * 2, tabor(), .3)
    return room(s.out(), .9, .25)
def tell():
    s = Song(BPM['tell'], 8); g = 'B4:.25 B4:.25 B4:.5 B4:.25 B4:.25 B4:.5 B4:.25 B4:.25 E5:.5 F#5:.5 G#5:.5 B4:.25 B4:.25 B4:.5 B4:.25 B4:.25 E5:.5 G#5:.25 G#5:.25 F#5:.5 D#5:.5 B4:.5 '; m = g + g.replace('E5:.5 G#5:.25 G#5:.25 F#5:.5 D#5:.5 B4:.5', 'E5:.25 G#5:.25 B5:1 A5:.25 G#5:.25 F#5:.25 E5:.25')
    b = 0
    while b < 31: b = s.line(chip, m, .3, b, 12)
    for i in range(32): s.at(i, chip(hz('E2' if (i // 4) % 2 == 0 else 'B2'), .12), .4); s.at(i + .5, chip(hz('G#4' if (i // 4) % 2 == 0 else 'F#4'), .08), .16)
    s.every(1, kick, .45); s.every(.5, hat, .22, .25); s.every(2, snare, .4, 1); s.L = s.L[:]; return s.out()
def king():
    s = Song(BPM['king'], 8); a = 'B4 C#5 D5 E5 F#5 D5 F#5:1 F5 C#5 F5:1 E5 C5 E5:1 '; b = 'B4 C#5 D5 E5 F#5 D5 F#5 B5 A5 F#5 D5 F#5 A5:2 '; m = a + b
    for k in (0, 16): s.line(stab, m, .3, k, oct2=.3); s.line(brass, m, .22, k, -12)
    for k in range(16): s.at(k * 2, wob(hz(('B1', 'B1', 'A#1', 'A1')[k % 4]), 2 * s.b * .95, (8, 12, 6, 16)[k % 4] * BPM['king'] / 140 / 1.72), .36)
    s.every(4, kick, 1.0); s.every(4, kick, .8, 2.5); s.every(4, snare, .9, 2); s.every(4, clap, .6, 2); s.every(.5, hat, .2); s.every(16, crash, .5); return np.tanh(1.3 * s.out()) * .8
def fairy():
    s = Song(BPM['fairy'], 8); m = 'G6:.25 E6:.25 G6 F#6 D#6 E6 D6:.25 D6:.25 D6 C#6:.25 C#6:.25 C#6 C6:.25 C6:.25 C6 B5:.25 E6:.25 C6:.25 E6:.25 B5:1.5 '; b = 0
    while b < 30: b = s.line(bell, m, .4, b)
    s.every(1, lambda: pizz(hz('E3'), .2), .5); s.every(1, lambda: pizz(hz('B3'), .2), .35, .5); return room(s.out(), .7, .2)
def swan():
    s = Song(BPM['swan'], 6); m = 'F#5:2 B4 C#5 D5 E5 F#5:1.5 D5 F#5:1.5 D5 F#5:1.5 B4:.5 D5:.5 B4:.5 G4:.5 D5:.5 B4:3 '; s.line(oboe, m, .24, 0, 0, 1.0); s.line(strings, m, .16, 0, 12, 1.0, .3)
    for i in range(48): c = ('B3', 'D4', 'F#4', 'B4') if (i // 8) % 3 != 2 else ('G3', 'B3', 'D4', 'G4'); s.line(pizz, c[i % 4] + ':.5', .3, i * .5, 12, pan=-.4)
    for i in range(12): s.line(strings, 'B3+D4+F#4:2' if (i // 2) % 3 != 2 else 'G3+B3+D4:2', .09, i * 2); s.at(i * 2, tuba(hz('B1' if (i // 2) % 3 != 2 else 'G1'), .8), .3)
    return room(s.out(), 1.2, .3)
def turca():
    s = Song(BPM['turca'], 8); m = 'B5:.25 A5:.25 G#5:.25 A5:.25 C6:1 D6:.25 C6:.25 B5:.25 C6:.25 E6:1 F6:.25 E6:.25 D#6:.25 E6:.25 B6:.25 A6:.25 G#6:.25 A6:.25 B6:.25 A6:.25 G#6:.25 A6:.25 C7:1 '; b = 0
    while b < 31: b = s.line(bell, m, .26, b); 
    for i in range(32): s.line(pizz, 'A3:.5 C4+E4:.5', .45, i)
    s.every(1, kick, .45); s.every(1, clap, .3, .5); return s.out()
def disco():
    s = Song(BPM['disco'], 4)
    for k in range(4):
        r = ('A2', 'F2', 'G2', 'E2')[k]; c = ('C4+E4+A4', 'C4+F4+A4', 'D4+G4+B4', 'B3+E4+G#4')[k]
        for i in range(8): s.at(k * 4 + i * .5, bass(hz(r) * (2 if i % 2 else 1), .18), .6)
        for b in (.5, 1.5, 2.25, 3.5): s.line(stab, c + ':.3', .15, k * 4 + b)
        s.line(strings, ('A5:.5 G5:.5 A5:.5 C6:.5 E6:1 D6:1', 'C6:1 A5:1 F5:2', 'D6:.5 C6:.5 B5:.5 D6:.5 G6:2', 'E6:1 D6:.5 C6:.5 B5:2')[k], .16, k * 4)
    s.every(1, kick, .85); s.every(2, clap, .6, 1); s.every(1, lambda: hat(.12), .4, .5); return s.out()
def cucaracha():
    s = Song(BPM['cucaracha'], 8); m = 'C5 C5 C5 F5:1.5 A5:1 C5 C5 C5 F5:1.5 A5:1.5 -:.5 F5:1 F5 E5 E5 D5 D5 C5:1.5 -:2 '; b = 0
    while b < 30: b = s.line(brass, m, .28, b, 12, .8); 
    s.line(brass, m, .16, 0, 7, .8, .4)
    for i in range(16): s.at(i * 2, tuba(hz('F2' if (i // 2) % 2 == 0 else 'C2'), .25), .6); s.line(pizz, 'A4+C5+F5:.5', .3, i * 2 + 1); s.line(pizz, 'A4+C5+F5:.5', .25, i * 2 + 1.5)
    s.every(.5, lambda: hat(.06), .3); s.every(2, kick, .5); return s.out()
def band():
    s = Song(BPM['band'], 4); m = 'D5 E5 F5 G5 A5:1 A5 G5 F5 E5 F5 G5 E5:1 C5:1 D5 E5 F5 G5 A5:1 D6:1 C6 A5 G5 E5 D5:2 '; s.line(flute, m, .4, 0, 12, .9, .3); s.line(reed, m, .13, 0, 0, .9, -.3)
    for i in range(16): s.line(reed, 'D3+A3:1', .08, i, leg=1.); s.at(i, tabor(), .9); s.at(i + .5, tabor(), .4); (i % 2) and s.at(i + .75, tabor(), .5)
    s.every(1, lambda: hat(.14), .22); return room(s.out(), .4, .15)
def party():
    s = Song(BPM['party'], 4)
    for k in range(4):
        r = ('A2', 'F2', 'C3', 'G2')[k]; c = ('A4+C5+E5', 'A4+C5+F5', 'G4+C5+E5', 'G4+B4+D5')[k]
        for i in range(4): s.at(k * 4 + i + .5, bass(hz(r), .16), .7); s.at(k * 4 + i + .75, bass(hz(r), .1), .5)
        for b in (0, .75, 1.5, 2.5, 3.25): s.line(stab, c + ':.4', .2, k * 4 + b)
        s.line(stab, ('E6:.5 E6:.25 D6:.25 E6:.5 G6:.5 E6:.5 D6:.5 C6:1', 'A5:.5 C6:.5 F6:.5 E6:.5 C6:2', 'G6:.5 G6:.25 E6:.25 G6:.5 A6:.5 G6:.5 E6:.5 C6:1', 'D6:.5 E6:.5 D6:.5 B5:.5 G5:2')[k], .24, k * 4)
    s.every(1, kick, 1.); s.every(2, clap, .6, 1); s.every(1, lambda: hat(.1), .35, .5); s.every(8, crash, .35); return s.out()
_C = {}
def tick():                                                  # nothing plays: a clock and a heartbeat
    b = 60 / BPM['tick']; n = int(16 * b * SR); o = np.zeros((n + SR, 2))
    for i in range(32): h = hat(.04) * (.5 if i % 2 else .9); j = int(i * b / 2 * SR); o[j:j + len(h)] += h[:, None] * .5
    for i in range(16): k = kick(.8) * (.8 if i % 2 == 0 else .45); j = int(i * b * SR); o[j:j + len(k)] += k[:, None] * .6
    return o[:n]
def song(name, d):
    if name not in _C: x = globals()[name](); x = x - x.mean(0); _C[name] = x / np.sqrt((x ** 2).mean()) * .12
    x = _C[name]; n = int(d * SR); return np.tile(x, (n // len(x) + 1, 1))[:n].copy()
if __name__ == '__main__':
    import soundfile as sf, sys, time
    o = []
    for k in 'party cucaracha disco turca cancan circus phonk opera tell king fairy band swan'.split():
        t0 = time.time(); x = song(k, 5.5); print(k, 'peak %.2f' % np.abs(x).max(), '%.1fs' % (time.time() - t0)); x[-4800:] *= np.linspace(1, 0, 4800)[:, None]; o += [np.clip(x, -1, 1), np.zeros((SR // 3, 2))]
    sf.write(sys.argv[1], np.concatenate(o), SR)

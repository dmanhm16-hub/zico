"""Nhạc, tiếng động và trộn lời kể. Dùng: python nhac.py ra.wav <thư mục lời kể>"""
import sys, wave, numpy as np
from loi_ke import LOI
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.io import wavfile
SR = 44100; D = 68.0; N = int(SR * D); L = np.zeros((N + SR * 4, 2)); wet = np.zeros_like(L); g = np.random.default_rng(5)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(t, x, v=1., pan=0., rv=.25):
    i = int(t * SR); x = x[:max(0, len(L) - i)] * v; p = np.asarray(pan) if np.ndim(pan) == 0 else np.asarray(pan)[:len(x)]
    s = np.stack([x * np.sqrt((1 - p) / 2), x * np.sqrt((1 + p) / 2)], 1); L[i:i + len(x)] += s; wet[i:i + len(x)] += s * rv
T = lambda d: np.arange(int(d * SR)) / SR
def fade(x, a=.004, b=.02):
    n, m = int(a * SR), int(b * SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
def box(m, d=1.8):
    t = T(d); f = hz(m); return fade(sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * q) for k, a, q in ((1, 1, 2.6), (2, .25, 4), (3.01, .28, 7), (5.4, .13, 14))), .002)
def pizz(m, d=.5):
    t = T(d); f = hz(m); return fade(sum(np.sin(2 * np.pi * f * k * t) / k ** 1.3 * np.exp(-t * (6 + 3 * k)) for k in range(1, 8)), .003)
def pad(ms, d):
    t = T(d); e = np.minimum(1, t / .5) * np.minimum(1, (d - t) / .6)
    return e * sum(np.sin(2 * np.pi * hz(m) * (1 + c) * t + c * 900) * (1 + .3 * np.sin(2 * np.pi * .4 * t)) + .25 * np.sin(4 * np.pi * hz(m) * t) for m in ms for c in (-.002, .0022)) / len(ms)
def noise(d, lo, hi):
    return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), g.standard_normal(int(d * SR)))
def bell(v=1): t = T(.18); return fade(noise(.18, 6000, 13000) * np.exp(-t * 28)) * v
def tick(): t = T(.05); return fade(noise(.05, 2200, 6000) * np.exp(-t * 110) + .4 * np.sin(2 * np.pi * 2600 * t) * np.exp(-t * 130), .001, .01)
def thud(f=150, d=.22): t = T(d); return fade(np.sin(2 * np.pi * (f * t - f * .9 * t ** 2)) * np.exp(-t * 17) + .25 * noise(d, 150, 700) * np.exp(-t * 40), .003)
def boing(a, b, d=.28): t = T(d); return fade(np.sin(2 * np.pi * np.cumsum(np.linspace(a, b, len(t))) / SR) * np.sin(np.pi * t / d) ** 1.2, .01)

def strings(ms, d, bright=1.):
    """Dàn dây mềm."""
    t = T(d); e = np.minimum(1, t / .45) * np.minimum(1, (d - t) / .7); x = 0
    for m in ms:
        for c in (-.0035, 0, .0031):
            f = hz(m) * (1 + c); vib = .0025 * np.sin(2 * np.pi * 5.1 * t + m) * np.minimum(1, t); ph = 2 * np.pi * f * (t + np.cumsum(vib) / SR) + m * c * 1e4
            x = x + sum(np.sin(k * ph) / k ** 1.55 * bright ** (k - 1) for k in range(1, 7))
    return e * x / (3 * len(ms))
def flute(m, d):
    t = T(d); f = hz(m); v = 1 + .004 * np.sin(2 * np.pi * 5 * t) * np.clip(t * 2, 0, 1); ph = 2 * np.pi * f * np.cumsum(v) / SR
    return fade((np.sin(ph) + .22 * np.sin(2 * ph) + .06 * np.sin(3 * ph) + .03 * noise(d, 2000, 6000)) * np.minimum(1, t / .06) * np.minimum(1, (d - t) / .12), .01, .05)
def giggle(t0, m, n, v):
    for i in range(n): put(t0 + i * .115, boing(hz(m + (i % 2) * 3 - i * .4), hz(m + 4 + (i % 2) * 3 - i * .4), .085), v * (1 - .06 * i), .1, .2)
def hops(t0, L, f=150, v=.34, pan=0.):
    for a in L: put(t0 + a, thud(f), v, pan)

# ---- 0. thẻ tên: que đan ----
for i, t0 in enumerate(np.linspace(.05, 1.95, 32)): put(t0, tick(), .17, (-1) ** i * .4)
for i, m in enumerate((72, 76, 79, 84, 83, 79, 81, 84)): put(.15 + i * .25, box(m), .19, -.35 + .1 * i)
put(.1, strings((48, 55, 64), 2.4), .10); put(2.05, noise(.5, 1500, 6000) * np.sin(np.pi * T(.5) / .5) ** 2, .10, np.linspace(-.6, .6, int(.5 * SR)))
for m in (60, 72, 76, 79, 88): put(2.2, box(m, 2.4), .12)
# ---- 1-2. lạnh ----
t = T(12.6); put(3.0, noise(12.6, 230, 850) * (.55 + .45 * np.sin(t * .9) * np.sin(t * .37)) * np.minimum(1, t / 1.2) * np.clip((12.6 - t) / 3, 0, 1), .10, .5 * np.sin(t * .5), .1)
for t0, m in ((3.7, 76), (4.5, 72), (5.25, 69), (6.0, 71), (6.75, 72), (7.5, 64), (8.6, 69), (9.2, 68), (10.0, 69), (10.75, 72), (11.5, 71), (12.1, 68)): put(t0, box(m, 2.4), .16, g.uniform(-.3, .3), .5)
for t0, c, d in ((3.5, (45, 52, 60, 64), 3.3), (6.4, (41, 53, 57, 60), 3.2), (9.3, (45, 52, 57, 60), 2.0), (11.0, (40, 52, 56, 59), 2.2)): put(t0, strings(c, d, .75), .11)
for t0 in np.arange(7.7, 12.0, 1 / 12): put(t0, tick(), .022, g.uniform(-.2, .2))
t = T(.95); put(12.05, noise(.95, 600, 2600) * (t / .95) ** 2, .10); put(12.05, boing(300, 620, .95), .05)
t = T(.42); put(13.05, noise(.42, 700, 5200) * np.exp(-t * 9) + .8 * np.sin(2 * np.pi * np.cumsum(np.linspace(760, 280, len(t))) / SR) * np.exp(-t * 11), .34, 0, .35); put(13.05, thud(120), .2)
for t0, m in ((13.9, 64), (14.05, 63), (14.2, 60)): put(t0, pizz(m), .16)
# ---- 3. cuộn len lăn tới ----
B = 15.5; put(15.12, boing(420, 760, .22), .13); put(15.1, box(88, 1.2), .12)
for i in range(11):
    put(15.5 + i * .5, pizz([48, 55, 52, 55, 45, 52, 48, 52, 43, 50, 47][i]), .30, -.1); put(15.75 + i * .5, pizz([64, 67, 72, 67, 64, 60, 64, 69, 62, 65, 67][i]), .14, .25)
t = T(2.5); put(B, noise(2.5, 90, 420) * (.6 + .4 * np.sin(2 * np.pi * 5 * t * (1 - t / 6))) * np.sin(np.pi * t / 2.5) ** .6, .20, -.9 + .28 * t)
for t0, v in ((1.25, .42), (1.63, .3), (1.91, .2)): put(B + t0, thud(), v, -.45)
t = T(.9); put(B + 2.85, noise(.9, 900, 3000) * np.sin(np.pi * t / .9), .06, -.6)
for t0, d, a in ((3.85, .36, 330), (4.35, .4, 380)): put(B + t0, boing(a, a * 1.9), .16, -.4); put(B + t0 + d, thud(180), .34, -.4)
# ---- 4. làm quen ----
for t0, a in ((22.1, 420), (22.7, 470)): put(t0, boing(a, a * .7, .12), .20, -.3); put(t0 + .1, boing(a * .75, a * 1.2, .16), .12, -.3)
for i, m in enumerate((48, 52, 55, 52, 48)): put(21.0 + i * .5, pizz(m), .26, .1)
put(23.05, boing(300, 980, .4), .19, -.3); put(23.2, box(91, .8), .12); put(23.47, thud(180), .26, -.3); put(23.7, thud(85, .35), .62); put(23.7, noise(.35, 400, 2500) * np.exp(-T(.35) * 12), .10)
put(24.0, boing(260, 760, .6), .15, -.2); put(24.7, boing(520, 300, .3), .22); put(24.72, box(84, 1.4), .13)
for i, m in enumerate((67, 72, 76, 79)): put(25.0 + i * .18, pizz(m), .20, -.2 + .1 * i)
giggle(25.78, 79, 9, .11); put(25.8, strings((48, 60, 64, 67), 1.5), .09)
# ---- 5. khăn tự đan ----
put(27.45, boing(260, 720, .45), .16); t = T(4.6); put(27.5, noise(4.6, 500, 1800) * (.5 + .5 * np.sin(5 * np.pi * t / 4.5)) * np.sin(np.pi * t / 4.6), .09, .8 * np.sin(5 * np.pi * t / 4.5 - 1.2))
CH = ((48, 60, 64, 67, 72), (45, 57, 60, 64, 69), (41, 53, 57, 60, 65), (43, 55, 59, 62, 67), (45, 57, 60, 64, 69), (43, 55, 59, 65, 71))
for i in range(30):
    c = CH[i // 5]; put(27.5 + i * .165, box(c[1 + i % 4] + 12 + 12 * (i > 17), 1.2), .08 + .0025 * i, .5 * np.sin(i), .35)
for i, c in enumerate(CH): put(27.5 + i * .825, pizz(c[0], .8), .30); put(27.5 + i * .825, strings(c[:4], 1.3, .8 + .04 * i), .09 + .008 * i)
for i in range(44): put(28.6 + 3.6 * i / 43, tick(), .11, (-1) ** i * .3)
put(32.3, thud(180), .28, .4)
for i, m in enumerate((72, 76, 79, 84, 88)): put(32.5 + i * .08, box(m, 2.2), .14, -.2 + .1 * i)
put(32.45, strings((48, 60, 64, 67, 72), 1.9, 1.), .15); giggle(33.15, 76, 5, .07)
# ---- 6. nhảy múa: chủ đề ----
MEL = [(0, 79), (.5, 76), (.75, 79), (1, 84), (1.5, 83), (1.75, 81), (2, 79), (2.5, 76), (3, 77), (3.25, 79), (3.5, 83), (4, 84)]
def theme(t0, tr, v, fl=True, k=1.):
    for i, (a, m) in enumerate(MEL):
        d = (MEL[i + 1][0] - a if i + 1 < len(MEL) else 1.) * k; put(t0 + a * k, box(m + tr, 1.8), .20 * v, .15)
        if fl: put(t0 + a * k, flute(m + tr - 12, d * .96), .10 * v, -.15, .35)
theme(34, 0, 1.1)
for i, (b, c) in enumerate(((48, (60, 64, 67)), (45, (57, 60, 64)), (41, (57, 60, 65)), (43, (59, 62, 65)), (48, (60, 64, 67)))):
    put(34 + i, pizz(b, .8), .36); put(34.5 + i, pizz(b + 7, .6), .24); put(34 + i, strings((b, *c), 1.35), .10)
    for k in (.25, .75): [put(34 + i + k, pizz(m), .08, .3) for m in c]
    for k in range(4): put(34 + i + k * .25, bell(), .11 if k % 2 else .06, .35)
for a, d in ((.3, .46), (.95, .46), (1.6, .46), (2.5, .62)): put(34 + a, boing(300, 640), .10); put(34 + a + d, thud(115), .38)
hops(34, [.65 * i + .44 for i in range(7)], 190, .18, .3); put(36.48, noise(.64, 700, 3000) * np.sin(np.pi * T(.64) / .64), .10)
# ---- 7. thỏ sau gốc cây ----
t = T(5.4); put(38.9, noise(5.4, 230, 800) * np.sin(np.pi * t / 5.4), .07, .3)
for t0, c, d in ((39.0, (45, 57, 60, 64), 2.7), (41.4, (41, 53, 57, 60), 2.9)): put(t0, strings(c, d, .7), .12)
for t0, m in ((39.2, 81), (40.0, 76), (40.8, 77), (41.6, 72), (42.4, 71), (43.2, 69)): put(t0, box(m, 2.4), .14, .2, .55)
for t0 in np.arange(39.1, 43.8, 1 / 12): put(t0, tick(), .017, .3)
for a in (0, .16): put(41.2 + a, noise(.12, 1500, 5000) * np.sin(np.pi * T(.12) / .12), .09, .2)
put(42.35, box(96, 1.2), .10, .2, .7)
# ---- 8. nghĩ một nhịp ----
put(44.1, strings((45, 57, 64), 2.6, .6), .09); put(44.45, pizz(57), .22); put(45.5, box(76, 2), .13); put(46.1, box(74, 2), .12)
put(46.6, strings((41, 57, 60, 65), 1.2), .11); put(47.3, strings((43, 59, 62, 67), 1.5), .13)
for t0, m in ((46.7, 77), (47.05, 81), (47.35, 83), (47.65, 86)): put(t0, box(m, 1.8), .16)
# ---- 9. chia khăn ----
for t0 in (48.55, 49.1): put(t0, boing(380, 700, .3), .10, .5)
hops(48.5, (.5, 1.05), 170, .28, .4); put(48.95, boing(280, 700, .5), .13, -.4)
theme(50.0, 0, .85, True, 1.12)
for i, c in enumerate(((48, 60, 64, 67), (45, 57, 60, 64), (41, 53, 57, 60), (43, 55, 59, 62), (48, 55, 64, 67))):
    put(50.0 + i * 1.12, strings(c, 1.55), .12 + .01 * i); put(50.0 + i * 1.12, pizz(c[0], .8), .28); put(50.56 + i * 1.12, pizz(c[0] + 7, .6), .18)
for i in range(38): put(50.6 + 3.2 * i / 37, tick(), .09, (-1) ** i * .4)
put(53.95, thud(180), .24, .5); put(54.15, boing(330, 820, .4), .15, .3); put(54.57, thud(170), .32, .3); giggle(54.2, 84, 6, .08); giggle(54.55, 76, 5, .07)
for i, m in enumerate((72, 76, 79, 84)): put(55.0 + i * .09, box(m, 2), .12)
# ---- 10. đêm ----
t = T(9.4); put(55.8, noise(9.4, 120, 500) * np.minimum(1, t) * np.clip((9.4 - t) / 1.2, 0, 1), .045)
for _ in range(95): put(56 + 8.6 * g.random(), tick() * g.uniform(.3, 1), .10 * g.random() ** 2 + .015, g.uniform(-.25, .25))
for i, c in enumerate(((48, 55, 64, 67), (45, 52, 60, 64), (41, 53, 60, 65), (43, 55, 59, 65), (48, 55, 64, 72))): put(56 + i * 1.8, strings(c, 2.5, .72), .13)
for a, m in [(0, 67), (.9, 64), (1.35, 67), (1.8, 72), (2.7, 71), (3.15, 69), (5.4, 67), (5.85, 71), (6.3, 74), (7.2, 76), (8.1, 72)]: put(56.1 + a, box(m + 12, 2.6), .15, g.uniform(-.2, .2), .5)
put(59.15, boing(280, 900, .55), .10, .3)
for i in range(20): put(59.75 + i * .095, box([72, 74, 76, 79, 81][i % 5] + 12 * (i // 7), 1.3), .06 + .0015 * i, .5 * np.sin(i * .4), .65)
put(62.2, thud(180), .22, -.4); put(62.54, thud(190), .13, -.4)
# ---- kết ----
for i, m in enumerate((60, 67, 72, 76, 79, 84, 88)): put(65.05 + i * .08, box(m, 2.8), .14, -.3 + .1 * i, .5)
put(65.05, pizz(36, 1), .36); put(64.9, strings((48, 60, 64, 67, 72), 2.9, .9), .16); giggle(66.0, 79, 4, .05)

# ---- vang, lời kể, trộn ----
t = T(1.9); ir = np.stack([g.standard_normal(len(t)), g.standard_normal(len(t))], 1) * np.exp(-t * 3.8)[:, None]; ir = sosfilt(butter(1, 5000, fs=SR, output='sos'), ir, 0); ir /= np.sqrt((ir ** 2).sum(0))
M = (L + np.stack([fftconvolve(wet[:, k], ir[:, k])[:len(L)] for k in (0, 1)], 1) * .9)[:N]; M /= np.abs(M).max()
V = np.zeros(N)
if len(sys.argv) > 2:
    from scipy.signal import resample_poly
    for k, t0, _ in LOI:
        w = wave.open(f'{sys.argv[2]}/{k}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; x = resample_poly(x, SR, w.getframerate()); x = x / np.sqrt((x ** 2).mean())
        i = int(t0 * SR); V[i:i + len(x)] += x
    V = sosfilt(butter(2, 90, 'high', fs=SR, output='sos'), V); V += .22 * sosfilt(butter(1, 3000, 'high', fs=SR, output='sos'), V)
    env = np.convolve((np.abs(V) > .15).astype(float)[::441], np.ones(45) / 45, 'same'); duck = np.interp(np.arange(N), np.arange(len(env)) * 441, np.clip(env * 2.2, 0, 1)); M *= (1 - .58 * duck)[:, None]
    room = fftconvolve(V, ir[:, 0])[:N] * .045
    M = M + ((V + room) * .125)[:, None]
M = np.tanh(M * 1.5); M[-int(.6 * SR):] *= np.linspace(1, 0, int(.6 * SR))[:, None]; M *= .89 / np.abs(M).max()
wavfile.write(sys.argv[1], SR, (M * 32767).astype(np.int16))
print('RMS mỗi 4 giây:', [round(float(np.sqrt((M[i * SR:(i + 4) * SR] ** 2).mean())), 3) for i in range(0, 68, 4)])

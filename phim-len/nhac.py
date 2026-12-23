"""Nhạc hộp + tiếng động, tổng hợp hoàn toàn bằng numpy. Dùng: python nhac.py ra.wav"""
import sys, numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.io import wavfile
SR = 44100; D = 31.0; N = int(SR * D); L = np.zeros((N + SR * 4, 2)); wet = np.zeros_like(L); g = np.random.default_rng(5)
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

# gió
w = noise(16, 250, 900); t = T(16); put(1.8, w * (.5 + .5 * np.sin(t * .9) * np.sin(t * .37)) * np.minimum(1, t / 1.5) * np.clip((15.5 - t) / 5, 0, 1), .10, .5 * np.sin(t * .5), .1)
# thẻ chữ: kim đan lách cách + rải âm đi lên
for i, t0 in enumerate(np.linspace(.03, 1.2, 22)): put(t0, tick(), .16, (-1) ** i * .35)
for i, m in enumerate([72, 76, 79, 84, 88]): put(.15 + i * .22, box(m), .20, -.3 + .15 * i)
for m in (72, 79, 84, 91): put(1.3, box(m, 2.2), .13)
# s1-s2: lạnh, thưa, giọng thứ
for t0, m in ((2.75, 76), (3.5, 72), (4.25, 69), (5.0, 71), (5.75, 72), (6.5, 64), (7.6, 69), (8.2, 68), (8.75, 69)): put(t0, box(m, 2.4), .19, g.uniform(-.3, .3), .5)
put(2.6, pad((45, 57, 60, 64), 2.6), .05); put(5.0, pad((41, 53, 57, 60), 2.6), .05); put(7.5, pad((40, 52, 56, 59), 1.9), .045)
for t0 in np.arange(2.9, 9.1, 1 / 12):                    # run lập cập
    if t0 < 4.1 or 6.1 < t0 < 7.5 or t0 > 7.6: put(t0, tick(), .018, g.uniform(-.2, .2))
put(9.22, boing(420, 760, .22), .14); put(9.25, box(83, 1.2), .15); put(9.4, box(88, 1.2), .13)
# s3: bước nhón, cuộn len lăn tới
for i in range(11):
    b = [48, 55, 52, 55, 45, 52, 48, 52, 43, 50, 47][i]; put(11 + i * .5, pizz(b), .30, -.1); put(11.25 + i * .5, pizz([64, 67, 72, 67, 64, 60, 64, 69, 62, 65, 67][i]), .15, .25)
r = noise(2.5, 90, 420); t = T(2.5); put(11, r * (.6 + .4 * np.sin(2 * np.pi * 5 * t * (1 - t / 6))) * np.sin(np.pi * np.clip(t / 2.5, 0, 1)) ** .6, .20, -.9 + .28 * t)
for t0, v in ((12.25, .42), (12.63, .3), (12.91, .2)): put(t0, thud(), v, -.45)
for t0, d, a in ((14.75, .36, 330), (15.25, .4, 380)): put(t0, boing(a, a * 1.9), .16, -.4); put(t0 + d, thud(180), .36, -.4)
for t0, m in ((15.7, 76), (15.85, 79), (16.0, 84)): put(t0, box(m, 1.4), .15)
# s4: bay vòng, khăn tự đan
put(16.95, boing(260, 700, .4), .17, -.4)
t = T(3.3); put(17.0, noise(3.3, 500, 1800) * (.5 + .5 * np.sin(4 * np.pi * t / 3)) * np.sin(np.pi * t / 3.3), .10, .8 * np.sin(4 * np.pi * t / 3 - 1.2))
for i in range(20):
    c = [(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)][i // 5]; put(17.0 + i * .175, box(c[i % 4] + 12 + (12 if i > 9 else 0), 1.2), .10 + .003 * i, .5 * np.sin(i), .35)
for i, b in enumerate((48, 45, 41, 43)): put(17.0 + i * .875, pizz(b, .8), .32); put(17.0 + i * .875, pad([(48, 60, 64), (45, 57, 60), (41, 53, 57), (43, 55, 59)][i], 1.2), .05)
for i in range(32): put(17.9 + 2.4 * i / 31, tick(), .13, (-1) ** i * .3)
put(20.4, thud(180), .3, -.4)
for i, m in enumerate((72, 76, 79, 84)): put(20.55 + i * .08, box(m, 2), .15, -.2 + .1 * i)
for t0, m in ((21.1, 88), (21.35, 86), (21.6, 84)): put(t0, box(m, 1.4), .13)
# s5: vui, giai điệu chính
mel = [(0, 79), (.5, 76), (.75, 79), (1, 84), (1.5, 83), (1.75, 81), (2, 79), (2.5, 76), (3, 77), (3.25, 79), (3.5, 81), (4, 84), (4.5, 81), (5, 79), (5.25, 81), (5.5, 83), (6, 86), (6.5, 88), (6.75, 86), (7, 84)]
for t0, m in mel: put(22 + t0, box(m), .24, .1); put(22 + t0, box(m - 12, 1), .08, -.2)
for i, (b, c) in enumerate((((48), (60, 64, 67)), ((45), (57, 60, 64)), ((41), (57, 60, 65)), ((41), (57, 60, 65)), ((43), (59, 62, 67)), ((43), (59, 62, 65)), ((48), (60, 64, 67)))):
    put(22 + i, pizz(b, .8), .36); put(22.5 + i, pizz(b + 7, .6), .24); put(22 + i, pad((b, *c), 1.4), .05)
    for k in (.25, .75): [put(22 + i + k, pizz(m), .08, .3) for m in c]
    for k in range(4): put(22 + i + k * .25, bell(), .11 if k % 2 else .06, .35)
for t0 in (22.35, 23.05, 23.75): put(t0, boing(300, 620), .10); put(t0 + .46, thud(120), .38)
for t0 in (22, 22.7, 23.4, 24.1): put(t0 + .46, thud(190), .22, -.4)
for i in range(15): put(25.2 + i * .093, box([72, 74, 76, 79, 81][i % 5] + 12 * (i // 5), 1.1), .055 + .002 * i, .5 * np.sin(i * .42), .6)
put(27.05, thud(180), .32, .4); put(27.4, thud(190), .18, .4)
# kết
for i, m in enumerate((72, 76, 79, 84, 88, 91)): put(29.0 + i * .07, box(m, 2.4), .15, -.3 + .12 * i, .5)
put(29.0, pizz(36, 1), .4); put(28.9, pad((48, 60, 64, 67), 2), .06)
# vang
t = T(1.7); ir = np.stack([g.standard_normal(len(t)), g.standard_normal(len(t))], 1) * np.exp(-t * 4.2)[:, None]; ir = sosfilt(butter(1, 5000, fs=SR, output='sos'), ir, 0); ir /= np.sqrt((ir ** 2).sum(0))
M = L + np.stack([fftconvolve(wet[:, k], ir[:, k])[:len(L)] for k in (0, 1)], 1) * .9; M = M[:N]
M[-int(.7 * SR):] *= np.linspace(1, 0, int(.7 * SR))[:, None]; M = np.tanh(M / np.abs(M).max() * 1.35); M *= .89 / np.abs(M).max()
wavfile.write(sys.argv[1], SR, (M * 32767).astype(np.int16))
print('RMS từng giây:', [round(float(np.sqrt((M[i * SR:(i + 1) * SR] ** 2).mean())), 3) for i in range(31)])

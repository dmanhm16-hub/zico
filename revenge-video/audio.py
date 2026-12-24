"""Trộn âm thanh: python audio.py <en|vi>  ->  $WORK/<lang>.wav. Nhạc + hiệu ứng đều tổng hợp bằng numpy."""
import json, os, sys
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; R = np.random.default_rng(7)
T = lambda d: np.arange(int(d * SR)) / SR
noise = lambda d: R.uniform(-1, 1, int(d * SR))
def filt(x, lo=None, hi=None, o=2):
    if lo and hi: s = butter(o, [lo, hi], 'band', fs=SR, output='sos')
    elif lo: s = butter(o, lo, 'high', fs=SR, output='sos')
    else: s = butter(o, hi, 'low', fs=SR, output='sos')
    return sosfilt(s, x)
def env(x, a=.004, r=.02):
    n, m = max(1, int(a * SR)), max(1, int(r * SR)); x = x.copy(); x[:n] *= np.linspace(0, 1, len(x[:n])); x[-m:] *= np.linspace(1, 0, len(x[-m:])); return x
def sweep(f0, f1, d, k=1.0): t = T(d); f = f0 + (f1 - f0) * (t / d) ** k; return np.sin(2 * np.pi * np.cumsum(f) / SR)
def tone(f, d, h=(1, .4, .2)): t = T(d); return sum(a * np.sin(2 * np.pi * f * (i + 1) * t) for i, a in enumerate(h))
dec = lambda d, k: np.exp(-T(d) * k)
def put(b, x, at, g=1.0):
    i = int(at * SR); 
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(b) - i)
    if n > 0: b[i:i + n] += x[:n] * g
def seq(d, items):
    b = np.zeros(int(d * SR))
    for at, x, g in items: put(b, x, at, g)
    return b
def brass(f, d, vib=5.5):
    t = T(d); p = 2 * np.pi * f * t + .06 * f / 100 * np.sin(2 * np.pi * vib * t); return env(np.tanh(1.6 * sum(np.sin(p * k) / k for k in range(1, 9))) * np.minimum(1, t * 18), .02, .06)
def pluck(f, d=.5, br=.5):
    n = max(2, int(SR / f)); per = R.uniform(-1, 1, n); per = np.convolve(np.r_[per, per], np.ones(3) / 3, 'same')[:n]; k = int(np.ceil(d * SR / n)); h = np.fft.rfft(per); w = np.cos(np.pi * np.arange(len(h)) / n) ** (1 + br * 2); return env(np.concatenate([np.fft.irfft(h * w ** i * .994 ** i, n) for i in range(k)])[:int(d * SR)], .002, .05)
def boom(d=1.6, f=62): return env(np.tanh(2.5 * (filt(noise(d), hi=420) * 1.6 * dec(d, 3.2) + sweep(f * 1.8, f * .5, d, .5) * dec(d, 3))), .002, .2)
def whoosh(d=.45): t = T(d); return filt(noise(d), 500, 3600) * np.sin(np.pi * t / d) ** 2 * 1.3
def pop(f=420): return env(sweep(f, f * 2.6, .09) * dec(.09, 22), .002, .01)
def bell(f, d=1.2): return sum(a * np.sin(2 * np.pi * f * m * T(d)) * dec(d, k) for m, a, k in ((1, 1, 4), (2.76, .5, 7), (5.4, .25, 11)))
def thud(): return env(sweep(150, 50, .3) * dec(.3, 13) + filt(noise(.3), hi=700) * dec(.3, 24) * .7, .002, .05)
def clapn(d, n, sp): return seq(d, [(i * sp + R.uniform(0, .02), filt(noise(.06), 900, 3200) * dec(.06, 60), 1) for i in range(n)])
def crackle(d): b = filt(noise(d), 200, 900) * .16; [put(b, filt(noise(.012), 1500) * dec(.012, 280), R.uniform(0, d - .05), R.uniform(.2, .9)) for _ in range(int(d * 26))]; return env(b, .2, .4)
def splash(): t = T(1.0); return env(filt(noise(1.0), 400, 5200) * np.minimum(1, t * 60) * dec(1.0, 4.4) * 1.3 + sweep(300, 900, 1.0) * dec(1.0, 14) * .4)
def coo(): t = T(.75); f = 430 + 60 * np.sin(2 * np.pi * 2.3 * t); a = np.sin(np.pi * t / .75) ** .6 * (.65 + .35 * np.sin(2 * np.pi * 23 * t)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * a
def crickets(d=2.3): t = T(d); return np.sin(2 * np.pi * 4350 * t) * (np.sin(2 * np.pi * 34 * t) > 0) * (np.sin(2 * np.pi * 1.35 * t) > .1) * .35
def drone(d=2.2): return env(np.tanh(tone(55, d, (1, .7, .5, .4)) + tone(58.3, d, (.7, .5)) * .8) * .7, .05, .6)
def organ(ch, d): return env(sum(tone(f, d, (1, .5, .3, .25)) for f in ch) / len(ch), .05, .25)
def voicey(f0, f1, d, form=(700, 1200)): t = T(d); f = f0 + (f1 - f0) * t / d; s = 2 * ((np.cumsum(f) / SR) % 1) - 1; return env(filt(s, form[0] * .7, form[0] * 1.4) + .6 * filt(s, form[1] * .8, form[1] * 1.3), .02, .05)
F = {
 'gulp': lambda: seq(.5, [(0, env(sweep(420, 130, .13)), 1), (.17, env(sweep(180, 520, .1)), .8)]),
 'whoosh': whoosh, 'boom': boom, 'pop': pop, 'thud': thud, 'splash': splash, 'crickets': crickets, 'drone': drone,
 'slap': lambda: filt(noise(.14), 700, 5000) * dec(.14, 34) * 1.4, 'crash': lambda: seq(1.5, [(0, boom(1.2, 80), 1), (0, bell(320, 1.4), .5), (.02, filt(noise(.9), 2200) * dec(.9, 6), .5)]),
 'fire': lambda: seq(1.8, [(0, whoosh(.7), .7), (.1, crackle(1.7), 1.2)]), 'crackle': lambda: crackle(3.6), 'coo': lambda: seq(1.5, [(0, coo(), .8), (.72, coo(), .7)]),
 'trombone': lambda: seq(1.5, [(0, brass(233, .26), .5), (.28, brass(220, .26), .5), (.56, brass(196, .85, 7), .5)]), 'boing': lambda: env(np.sin(2 * np.pi * np.cumsum(180 + 170 * np.abs(np.sin(2 * np.pi * 7 * T(.7))) + 120 * T(.7)) / SR) * dec(.7, 4.5), .003),
 'slidedown': lambda: env(sweep(1500, 260, .66) * .6, .02, .03), 'coin': lambda: seq(.6, [(0, bell(988, .12), .5), (.08, bell(1319, .5), .6)]), 'ding': lambda: bell(1568, 1.0) * .6, 'tick': lambda: seq(.4, [(0, filt(noise(.12), 1500, 5000) * .5, 1), (.1, pop(700), 1)]),
 'cash': lambda: seq(.9, [(0, filt(noise(.05), 1500, 6000), .9), (.09, bell(2093, .7), .5), (.12, bell(2637, .7), .4)]), 'gasp': lambda: env(filt(noise(.4), 900, 3200) * np.linspace(.1, 1, int(.4 * SR)) ** 2, .02, .03),
 'waves': lambda: filt(noise(4), 200, 1500) * (.35 + .35 * np.sin(2 * np.pi * .4 * T(4))) * np.sin(np.pi * T(4) / 4), 'snore': lambda: seq(1.7, [(0, voicey(82, 66, .75, (380, 900)) * (.6 + .4 * np.sin(2 * np.pi * 28 * T(.75))), .9), (.95, env(sweep(700, 1250, .55), .1, .1), .22)]),
 'shh': lambda: env(filt(noise(.55), 2600, 7500), .05, .15) * .8, 'squeak': lambda: env(sweep(900, 1500, .13) + sweep(1300, 1900, .13) * .4, .01, .03) * .5, 'harp': lambda: seq(1.6, [(i * .055, pluck(f, .9), .6) for i, f in enumerate([262, 330, 392, 494, 523, 659, 784, 988, 1047])]),
 'clap': lambda: clapn(1.8, 13, .13), 'laugh': lambda: seq(1.7, [(i * .19, voicey(210 - i * 6, 165 - i * 6, .13), .5) for i in range(8)] + [(.07 + i * .21, voicey(330, 270, .12, (900, 1500)), .35) for i in range(7)]),
 'scratch': lambda: seq(.55, [(0, filt(noise(.2), 800, 4000) * np.sin(2 * np.pi * np.cumsum(np.linspace(900, 200, int(.2 * SR))) / SR), 1.3), (.2, filt(noise(.32), 500, 3000) * np.sin(2 * np.pi * np.cumsum(np.linspace(200, 1500, int(.32 * SR))) / SR), 1.3)]),
 'horn': lambda: seq(1.0, [(0, brass(196, .3), .5), (.3, brass(294, .65), .55)]), 'warhorn': lambda: seq(1.9, [(0, brass(110, 1.7, 4) + brass(165, 1.7, 4) * .7, .45)]), 'slam': lambda: seq(1.0, [(0, thud(), 1.2), (0, bell(210, .9), .7), (.12, bell(170, .7), .3)]),
 'dart': lambda: seq(.3, [(0, whoosh(.16), .6), (.15, thud(), .9)]), 'thunder': lambda: env(filt(noise(1.8), hi=240) * dec(1.8, 2) * (1 + .6 * np.sin(2 * np.pi * 9 * T(1.8))) * 3, .01, .3), 'dig': lambda: seq(1.2, [(i * .5, filt(noise(.2), 700, 4200) * dec(.2, 15), 1) for i in range(2)] + [(.25 + i * .5, thud(), .45) for i in range(2)]),
 'gavel': lambda: seq(.6, [(0, thud(), 1.1), (0, filt(noise(.05), 600, 2600) * dec(.05, 60), 1), (.2, thud(), .9), (.2, filt(noise(.05), 600, 2600) * dec(.05, 60), .8)]), 'snip': lambda: seq(.6, [(i * .16, filt(noise(.05), 2500, 8000) * dec(.05, 70), 1.1) for i in range(3)]),
 'mob': lambda: env(sum(voicey(R.uniform(120, 300), R.uniform(120, 280), 2.4, (R.uniform(400, 800), R.uniform(1000, 1700))) * (.5 + .5 * np.sin(2 * np.pi * R.uniform(1.5, 4) * T(2.4) + i)) for i in range(9)) * .22, .1, .5), 'fanfare': lambda: seq(1.6, [(0, brass(262, .16), .45), (.17, brass(330, .16), .45), (.34, brass(392, .16), .45), (.51, brass(523, .9), .5), (.51, brass(330, .9), .35)]),
 'chop': lambda: seq(.6, [(0, whoosh(.18), .9), (.15, thud(), 1.3), (.15, filt(noise(.06), 1200, 6000) * dec(.06, 50), 1)]), 'bonk': lambda: env((tone(310, .25, (1, .2, .5)) * dec(.25, 18)), .002) * .8, 'rattle': lambda: seq(1.6, [(i * .06, bell(2400 + 200 * (i % 3), .08), .22) for i in range(24)]),
 'splat': lambda: seq(.4, [(0, filt(noise(.25), 300, 1800) * dec(.25, 16), 1.4), (.03, sweep(400, 120, .2) * dec(.2, 14), .7)]), 'cannon': lambda: boom(1.1, 85), 'door': lambda: seq(.7, [(0, thud(), .8), (.2, thud(), 1), (.02, env(sweep(300, 460, .3), .05, .05), .12)]), 'sob': lambda: seq(1.5, [(i * .33, voicey(420 + 30 * i, 300, .26, (600, 1300)), .45) for i in range(4)]),
 'bells': lambda: seq(2.4, [(i * .27, bell(1760 if i % 2 else 1480, .4), .28) for i in range(8)]), 'fight': lambda: seq(1.8, [(i * .15 + R.uniform(0, .04), [thud, F['bonk'], F['slap'], F['boing']][i % 4](), .7) for i in range(11)]), 'kiss': lambda: env(sweep(700, 2300, .13, 2) * .5, .02, .01), 'razor': lambda: env(tone(120, .8, (1, .8, .6, .6, .5)) * .3 + filt(noise(.8), 3000) * .12, .04, .06), 'wind': lambda: env(filt(noise(2.6), 350, 900) * (1 + .7 * np.sin(2 * np.pi * .6 * T(2.6))) * 1.2, .3, .6),
 'hoof': lambda: seq(4.0, [(i * .105 + R.uniform(0, .03), thud(), R.uniform(.3, .6)) for i in range(36)]), 'click': lambda: filt(noise(.03), 1500, 6000) * dec(.03, 120) * 1.5, 'violin': lambda: seq(2.4, [(0, brass(659, .55, 6), .18), (.55, brass(622, .55, 6), .18), (1.1, brass(523, 1.2, 6), .18)]), 'march': lambda: seq(2.2, [(i * .28, thud(), .5) for i in range(8)]),
 'bubbles': lambda: seq(2.4, [(R.uniform(0, 2.2), pop(R.uniform(220, 700)), .4) for _ in range(22)]), 'cheer': lambda: F['mob']() * .9, 'burp': lambda: voicey(95, 70, .5, (420, 1000)) * (.6 + .4 * np.sin(2 * np.pi * 33 * T(.5))), 'static': lambda: env(filt(noise(.35), 1000) * .5, .01, .03), 'elevator': lambda: seq(1.7, [(i * .16, bell(f, .6), .22) for i, f in enumerate([523, 659, 784, 659, 880, 784, 659, 587, 523])]),
 'tweet': lambda: seq(.9, [(i * .14, env(sweep(2600, 3900, .08), .01, .02), .3) for i in range(5)]), 'match': lambda: env(filt(noise(.6), 1800, 7000) * dec(.6, 5), .02) * .9, 'flap': lambda: seq(2.0, [(i * .085, filt(noise(.06), 250, 1300) * np.sin(np.pi * T(.06) / .06), .9) for i in range(22)]), 'fuse': lambda: env(filt(noise(1.0), 3000, 9000) * (.6 + .4 * R.uniform(-1, 1, SR)), .05, .05) * .6,
 'quack': lambda: seq(.7, [(i * .22, env(filt(np.sign(np.sin(2 * np.pi * np.cumsum(np.linspace(480, 330, int(.15 * SR))) / SR)), 600, 2400), .01, .03), .8) for i in range(2)]),
 'fart': lambda: (lambda t: env(filt(np.sign(np.sin(2 * np.pi * np.cumsum(95 - 38 * t + 16 * np.sin(2 * np.pi * 5 * t) + 60 * (t > .72) * (t - .72)) / SR)) * (.65 + .35 * np.sin(2 * np.pi * 21 * t)), 90, 1500), .01, .08))(T(1.05)),
 'toot': lambda: (lambda t: env(filt(np.sign(np.sin(2 * np.pi * np.cumsum(230 + 210 * t + 20 * np.sin(2 * np.pi * 17 * t)) / SR)), 200, 2200), .01, .04))(T(.5)),
 'vine': lambda: seq(1.5, [(0, np.tanh(3 * sweep(95, 46, 1.4, .4) * dec(1.4, 3)), 1), (0, filt(noise(.1), hi=900) * dec(.1, 40), 1)]),
 'flush': lambda: env(filt(noise(2.2), 250, 2200) * (.5 + .5 * np.sin(np.pi * T(2.2) / 2.2)) + .3 * sweep(500, 140, 2.2) * np.sin(2 * np.pi * 11 * T(2.2)), .1, .7),
 'spit': lambda: seq(.6, [(0, env(filt(noise(.18), 1800, 7000), .05, .02), .9), (.2, F['splat'](), 1)]),
 'horn2': lambda: seq(1.1, [(i * .17, brass(466, .13), .5) for i in range(3)] + [(.52, brass(466, .5), .55)]),
 'choir': lambda: env(sum(voicey(f, f, 2.4, (650, 1080)) for f in (262, 330, 392, 523)) * .3, .3, .7),
 'baa': lambda: voicey(330, 285, .85, (800, 1500)) * (.5 + .5 * np.sin(2 * np.pi * 9 * T(.85))), 'moo': lambda: voicey(125, 92, 1.3, (350, 800)), 'honk': lambda: seq(.6, [(0, brass(370, .16), .6), (.22, brass(311, .24), .6)]),
 'ring': lambda: seq(1.7, [(i * .9, env(tone(1400, .65, (1, .5, .3)) * (np.sin(2 * np.pi * 21 * T(.65)) > 0), .005, .04), .5) for i in range(2)]), 'bark': lambda: seq(.6, [(i * .28, voicey(290, 150, .15, (650, 1300)), .9) for i in range(2)]),
 'lick': lambda: seq(.8, [(i * .36, filt(noise(.24), 500 + 300 * i, 2600) * np.sin(np.pi * T(.24) / .24) ** 2, 1) for i in range(2)]), 'scream': lambda: (lambda t: env(voicey(850, 1250, .9, (1100, 2300)) * (.8 + .2 * np.sin(2 * np.pi * 13 * t)), .02, .15))(T(.9)),
 'piano': lambda: seq(2.2, [(0, boom(1.3, 80), .9)] + [(R.uniform(0, .08), pluck(f, 1.9, .05), .5) for f in (131, 147, 185, 233, 277, 349, 415, 494, 622)]), 'crunch': lambda: seq(1.0, [(i * .24, filt(noise(.11), 900, 6500) * dec(.11, 28), 1) for i in range(4)]),
 'ticktock': lambda: seq(2.0, [(i * .25, filt(noise(.03), 1800 if i % 2 else 2700, 6000) * dec(.03, 130), 1) for i in range(8)]), 'arcade': lambda: seq(1.1, [(i * .07, env(np.sign(np.sin(2 * np.pi * f * T(.075))), .002, .01), .22) for i, f in enumerate([523, 659, 784, 1047, 784, 1047, 1319, 1568, 1319, 1568, 2093, 2637])]),
 'buzz': lambda: env(np.sign(np.sin(2 * np.pi * 150 * T(1.2) + 3 * np.sin(2 * np.pi * 7 * T(1.2)))) * .3, .05, .2), 'clank': lambda: seq(.9, [(0, bell(620, .8), .6), (0, bell(941, .6), .4), (0, filt(noise(.04), 2000) * dec(.04, 80), .8)]), 'alarm': lambda: seq(1.6, [(i * .2, env(np.sign(np.sin(2 * np.pi * (880 if i % 2 else 660) * T(.17))), .004, .02), .3) for i in range(8)]),
 'knock': lambda: seq(1.0, [(i * .22, thud(), .9) for i in range(3)]), 'pour': lambda: env(filt(noise(1.8), 700, 3200) * (.7 + .3 * np.sin(2 * np.pi * 11 * T(1.8))), .1, .3) * .6, 'blub': lambda: seq(1.4, [(i * .11 + R.uniform(0, .05), pop(R.uniform(160, 380)), .8) for i in range(11)]), 'hiss': lambda: env(filt(noise(.8), 3500, 10000), .08, .25) * .8,
 'ghost': lambda: (lambda t: env(np.sin(2 * np.pi * np.cumsum(420 + 170 * np.sin(2 * np.pi * .55 * t) + 9 * np.sin(2 * np.pi * 6 * t)) / SR), .2, .4) * .5)(T(1.8)), 'engine': lambda: env(filt(np.sign(np.sin(2 * np.pi * np.cumsum(np.linspace(60, 110, int(1.6 * SR))) / SR)), 60, 700), .1, .4) * .6,
}
# ---- nhạc nền: (nhịp độ, gốc, âm giai, hòa âm, nhạc cụ giai điệu, kiểu đệm)
MAJ, MIN, PEN = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 11], [0, 3, 5, 7, 10]
ST = {'main': (126, 60, MAJ, [0, 5, 3, 4], 'whistle', 2, 1), 'c': (138, 62, MAJ, [0, 3, 4, 0], 'pluck', 2, 2), 'f': (104, 57, MIN, [0, 3, 4, 0], 'organ', 2, 3), 'j': (120, 62, MIN, [0, 5, 3, 4], 'accord', 3, 4), 'g': (144, 57, PEN, [0, 0, 3, 4], 'fiddle', 2, 5), 'o': (132, 59, MIN, [0, 4, 3, 4], 'accord', 2, 6), 'spook': (116, 57, MIN, [0, 5, 3, 4], 'organ', 2, 8), 'funk': (134, 62, MAJ, [0, 0, 3, 4], 'pluck', 2, 9)}
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def music(style, d):
    bpm, root, sc, prog, inst, met, seed = ST[style]; r = np.random.default_rng(seed); bt = 60 / bpm; b = np.zeros(int((d + 2) * SR)); C = {}
    def note(k, m, dd):
        q = (k, m, round(dd, 2))
        if q not in C:
            f = hz(m); t = T(dd)
            C[q] = {'bass': lambda: pluck(f, dd, .9) * 1.2, 'uke': lambda: pluck(f, dd, .1) * .6, 'pluck': lambda: pluck(f, dd, .2), 'whistle': lambda: env(np.sin(2 * np.pi * f * t + .25 * np.sin(2 * np.pi * 5.5 * t)) * .42, .03, .05), 'organ': lambda: env(tone(f, dd, (1, .5, .0, .3)) * .3, .02, .05), 'accord': lambda: env(filt(np.tanh(tone(f, dd, (1, .7, .5, .4, .3)) + tone(f * 1.006, dd, (.7, .5, .4))) * .32, hi=3200), .03, .05), 'fiddle': lambda: env(filt(tone(f, dd, (1, .8, .6, .5, .4, .3)) * (1 + .15 * np.sin(2 * np.pi * 6 * t)) * .22, hi=3600), .03, .05)}[k]()
        return C[q]
    def deg(k): return root + 12 * (k // len(sc)) + sc[k % len(sc)]
    phr = []; k = 7 if len(sc) == 7 else 5 # câu nhạc 4 ô nhịp, lặp có biến tấu
    for v in range(3):
        p = []
        for bar in range(4):
            for s in range(met * 2):
                if r.random() < (.72 if s % 2 == 0 else .42): k = int(np.clip(k + r.choice([-2, -1, -1, 1, 1, 2]), 3, len(sc) * 2)); p.append((bar * met + s / 2, k if s else prog[bar] + len(sc)))
        phr.append(p)
    n = int(d / (bt * met * 4)) + 1; hat = filt(noise(.035), 6000) * dec(.035, 110); sn = filt(noise(.09), 900, 5000) * dec(.09, 38)
    for c in range(n):
        t0 = c * bt * met * 4
        for bar in range(4):
            g = prog[bar]; ch = [deg(g), deg(g + 2), deg(g + 4)]
            for q in range(met):
                at = t0 + (bar * met + q) * bt; put(b, note('bass', (ch[0] if q == 0 else ch[2] - 12 if ch[2] - 12 > 36 else ch[2]) - 24 + (12 if ch[0] - 24 < 36 else 0), .4), at, .75)
                for m in ch: put(b, note('uke', m, .28), at + bt / 2, .3)
                put(b, hat, at + bt / 2, .22); put(b, sn if q % 2 else hat, at, .16)
        if c % 4 != 3 or style == 'main':
            for s, m in phr[[0, 0, 1, 2][c % 4]]: put(b, note(inst, deg(m), bt * .46), t0 + s * bt, .42)
    return b[:int(d * SR)]
def main():
    here = os.environ['WORK']; lang = sys.argv[1]; E = json.load(open(f'{here}/{lang}.events.json')); N = int(E['dur'] * SR); vo, fx, mu = np.zeros(N), np.zeros(N), np.zeros(N); cues = E.get('cues'); mu2 = None
    if cues: import orchestra as O; F.update(O.SHOT) # có bảng nhạc theo cảnh: dùng dàn nhạc thật thay cho nhạc tổng hợp
    for t, k in E['voice']: put(vo, sf.read(f'{here}/voice/{lang}/{k}.wav')[0], t)
    cache, peak = {}, .42
    for t, n, v in E['sfx']:
        if n not in cache: x = F[n](); cache[n] = x / (np.abs(x).max() + 1e-9)
        put(fx, cache[n], t, v * peak)
    sty = lambda i: 'main' if i[0] in 'ie' else {'5': 'c', '4': 'f', '3': 'j', '2': 'g', '1': 'o'}[i[1]] if i[0] == 't' else i[0]
    runs = []
    if cues:
        from concurrent.futures import ThreadPoolExecutor
        mu2 = np.zeros((N + 2 * SR, 2)); C = [(t, (cues[i + 1][0] if i + 1 < len(cues) else E['dur']) - t, n, k, i + 1 < len(cues) and cues[i + 1][1] == 'cut') for i, (t, n, k) in enumerate(cues) if n != 'cut']; C = [c for c in C if c[1] > .15]
        with ThreadPoolExecutor(4) as ex:
            for (t, d, n, k, stop), x in zip(C, ex.map(lambda c: O.piece(c[2], c[1], c[3]), C)):
                tail = int((.9 if stop else .3) * SR); m = int(d * SR); x = x[:m + tail].copy(); x[m:] *= np.linspace(1, 0, len(x) - m)[:, None] ** 2; a = int(t * SR); z = min(len(mu2), a + len(x)); mu2[a:z] += x[:z - a]
        mu2 = mu2[:N]
    for i, t, d, mus in ([] if cues else E['scenes']):
        q = mus or sty(i)
        if runs and runs[-1][0] == q: runs[-1][2] = t + d
        else: runs.append([q, t, t + d])
    for s, a, z in runs: put(mu, env(music(s, z - a), .15, .25), a)
    gate = np.ones(N) # im nhạc đúng khoảnh khắc "quê độ"
    for t, n, _ in E['sfx']:
        if n in ('scratch', 'crickets', 'static', 'drone'):
            if cues: break
            end = next(a + d for _, a, d, _ in E['scenes'] if t < a + d - 1e-6); gate[int(t * SR):int(end * SR)] = 0
    k = 2400; gate = fftconvolve(gate, np.ones(k) / k, 'same').clip(0, 1)
    e = np.sqrt(fftconvolve(vo * vo, np.ones(9600) / 9600, 'same').clip(0)); duck = 1 - .5 * np.clip(e / .05, 0, 1)
    if cues: q = fftconvolve(np.clip(e / .03, 0, 1), np.ones(7200) / 7200, 'same'); duck = (1 - .72 * np.clip(q, 0, 1)); mu2 *= 1.15; mu = mu2.mean(1)
    else: mu *= .30 / (np.sqrt(np.mean(mu ** 2)) / .13)
    ir = noise(.35) * dec(.35, 16); ir /= np.sqrt((ir ** 2).sum()); mix = vo * 1.0 + fx * (1 - .25 * np.clip(e / .05, 0, 1)) + mu * gate * duck; mix += .05 * fftconvolve(vo + fx * .6, ir)[:N]
    f = int(.6 * SR); mix[-f:] *= np.linspace(1, 0, f); side = 0 if mu2 is None else (mu2[:, 0] - mu2[:, 1]) / 2 * duck; st = np.tanh(np.stack([mix + side, mix - side], 1) * 1.1); mix = st[:, 0]; sf.write(f'{here}/{lang}.wav', st * .9, SR)
    act = e > .03; print(lang, round(N / SR, 1), 's | giọng', round(20 * np.log10(np.sqrt(np.mean(vo[act] ** 2))), 1), 'dB | nhạc khi nói', round(20 * np.log10(np.sqrt(np.mean((mu * gate * duck)[act] ** 2))), 1), 'dB | hiệu ứng', round(20 * np.log10(np.sqrt(np.mean(fx ** 2))), 1), 'dB | đỉnh', round(float(np.abs(mix).max()), 2))
if __name__ == '__main__': main()

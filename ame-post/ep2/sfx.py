# Ambience levels and sound cues of episode 2, run by mix.py (rain only in one flashback)
LV = dict(); IN = set(); DUCK = .64
OUT = dict(village=.8, tree=.6, title=.4, sled=1.1, roofs=1, santa_alone=.8, santa_doubt=.6, found=.6, not_wish=.5, read_santa=.4, tree_light=.3, santa_cry=.2, melt=.3, fb_alone=.7, fb_gift=.5, letter_end=.3, board=.5, fly=1.5, dawn=.3, closing=.5, credits=.3)
FIRE = {"office_tree", "office_sleepy", "flood", "same_name", "why", "frozen", "frozen_cu", "asleep", "wake", "face", "answer", "morning"}
def curve(f):
    v = np.zeros(n)
    for s in TL["shots"]: v[int(s["t0"] * SR):int((s["t0"] + s["d"]) * SR) + 1] = f(s["id"])
    k = int(.8 * SR); return fftconvolve(np.pad(v, k, mode="edge"), np.ones(k) / k, "same")[k:-k]
_t = np.arange(n) / SR; _w = rng.standard_normal((n, 2)); _w = filt(_w, [170, 620], "band") * (.65 + .35 * np.sin(_t * .43))[:, None] + filt(_w, [800, 1700], "band") * (.22 + .2 * np.sin(_t * .29 + 1))[:, None]
fx += (_w / np.sqrt((_w ** 2).mean()) * (curve(lambda i: OUT.get(i, 0)) * .0105)[:, None]).astype(np.float32)
_f = filt(rng.standard_normal(n), 240) * 2
for _i in rng.integers(0, n - 2000, int(TL["total"] * 7)): _d = rng.integers(120, 900); _f[_i:_i + _d] += rng.standard_normal(_d) * np.exp(-np.arange(_d) / _d * 6) * rng.uniform(.3, 3) ** 1.5
_f = _f / np.sqrt((_f ** 2).mean()) * curve(lambda i: float(i in FIRE)) * .0065; fx += np.stack([_f, _f * .6], 1).astype(np.float32)
def jingle(d=.9, r=9): # hand-held sleigh bells
    x = np.zeros(int((d + .4) * SR)); k = tt(.3)
    for i in range(int(d * r)): y = sum(np.sin(2 * np.pi * q * k + rng.uniform(0, 6)) * np.exp(-k * rng.uniform(14, 30)) for q in rng.uniform(4800, 10500, 8)) / 8; a = int(i / r * SR); x[a:a + len(y)] += y * (.7 + .3 * np.sin(np.pi * i / (d * r)))
    return x
def crunch(): t = tt(.17); return filt(rng.standard_normal(len(t)) * (rng.random(len(t)) > .6), [700, 5200], "band") * np.sin(np.pi * t / .17) ** .7 * 1.2
def snowstep(a, b, per, g): [P(crunch(), a + i * per, g * rng.uniform(.7, 1.1), .15 * (-1) ** i) for i in range(int((b - a) / per))]
def snore(): t = tt(1.5); return filt(np.sign(np.sin(2 * np.pi * 34 * t)) * np.sin(2 * np.pi * 150 * t), 700) * np.sin(np.pi * t / 1.5) ** 2 * .6
def crack(): t = tt(.35); return filt(rng.standard_normal(len(t)), 2500, "high") * np.exp(-t * 26) + chime([98], d=.35)[:len(t)] * 2
def bigbell(q=62, g=.12): t = tt(5); f = 440 * 2 ** ((q - 69) / 12); return sum(np.sin(2 * np.pi * f * h * t) * a * np.exp(-t * d) for h, a, d in ((.5, .5, .6), (1, 1, .9), (1.2, .6, 1.3), (2, .6, 1.6), (2.98, .35, 2.4), (4.1, .2, 3.5))) * g
tick = lambda: filt(rng.standard_normal(int(.03 * SR)), 2500, "high") * np.exp(-tt(.03) * 200)
UP = [74, 78, 81, 86, 90, 93, 98]
P(chime([86, 90, 93], .25, 2.4), t0("village", 1), .3); P(chime([74, 78, 81, 86]), ln("tree", 0, 2.3), .5); [P(whoosh(.9), ln("tree", 1, 1.2 + i * .6), .1, -.6 + i * .3) for i in range(5)]; P(bell(), t0("tree", .6), .2)
[P(chime([86 + (i * 5) % 12], .07, .8), t0("title", .6 + i * .13), .2, -.5 + i * .16) for i in range(7)]; P(jingle(3.4, 7), t0("title", 3.4), .3); P(chime([74, 81, 86, 90, 93]), t0("title", 2), .4)
P(chime(UP), t0("office_tree", .9), .5); P(pop(), t0("office_tree", .7), .2); P(snore(), le("office_tree", 1, -.35), .3, -.2); P(snore(), ln("office_sleepy", 0, 2.6), .22, -.2)
_a, _b = ln("flood", 0, 1.1), end("same_name", -4); [P(paper(), _a + i * .16, .11 + .05 * rng.random(), rng.uniform(-.7, .7)) for i in range(int((_b - _a) / .16))]; P(whoosh(1.6, (400, 3000)), ln("flood", 0, .8), .4); P(chime(UP), ln("flood", 0, 1.1), .45)
P(paper(), ln("same_name", 1, -.7), .4); P(chime([81, 85, 88]), ln("same_name", 1, -.5), .35); [P(paper(), t0(i, .15), .3) for i in ("read_yuta", "read_tome", "read_gen")]; [P(chime([q, q + 4], .1, 1.4), t0(i, .3), .3) for i, q in (("read_yuta", 86), ("read_tome", 81), ("read_gen", 83))]
P(door(), le("frozen", 2, .1), .35, -.3); P(chime([98, 93, 97], .11, 1.8), ln("frozen", 3, 1.6), .35, -.2); P(chime([97, 100], .1, 1.4), t0("frozen_cu", .3), .3); P(crack(), t0("frozen_cu", .35), .1); P(snore(), le("frozen_cu", 1, -.4), .25, -.2)
P(bell(), t0("sled", .2), .4); snowstep(t0("sled"), end("sled"), 1 / 4.2, .2); P(whoosh(5, (500, 1600)), t0("sled", .4), .13); [P(tick(), ln("roofs", 1, -.2 + i * .5), .2) for i in range(9)]; P(bigbell(57), le("roofs", 1, .1), .3)
P(jingle(.5), t0("santa_alone", 5), .1, .4); snowstep(t0("found"), t0("found", 1.1), .2, .28); P(pop(), t0("found", .7), .16); P(paper(), ln("not_wish", 1, .6), .3)
P(paper(), t0("read_santa", 1), .3); [P(paper(), ln("read_santa", 0, 1.6 + i * .5), .2, rng.uniform(-.5, .3)) for i in range(6)]
[P(chime([UP[i % 7] + (12 if i % 3 == 0 else 0)], d=1.6), t0("tree_light", 1.7 + i * .24), .2 + .012 * i, rng.uniform(-.6, .6)) for i in range(24)]; P(chime(UP + [102], .08, 2.6), le("tree_light", 0, .2), .5); P(bigbell(62), le("tree_light", 0, .25), .3); [P(pop(), ln("tree_light", 1, -.4 + i * .35), .1) for i in range(5)]
P(chime([97, 100], .1, 1.2), ln("melt", 0, .4), .22); [P(crack(), ln("melt", 1, 1.6 + i * .7), .13, .1) for i in range(4)]; [P(drop(1000 + 160 * (i % 3)), ln("melt", 1, 2.6 + i * .42), .13) for i in range(8)]; P(chime(UP, .09, 2.4), end("melt", -1), .42)
snowstep(ln("fb_gift", 0, .2), ln("fb_gift", 0, 2.4), .5, .1); P(chime([81, 86, 90, 93], .1, 2), le("fb_gift", 0, -1), .4); P(bell(), t0("fb_open", .4), .35); P(snore(), ln("fb_open", 1, 2.8), .2)
P(paper(), t0("letter_end", .3), .3); P(chime([86, 90, 93], .2, 2.4), ln("letter_end", 0, 2.6), .4); P(jingle(.6), t0("board", .3), .25, .3); P(jingle(end("fly") - t0("fly") - .4, 8), t0("fly", .1), .3, .1); P(whoosh(2.6, (300, 2400)), t0("fly", .2), .55); P(chime(UP, .07, 2), t0("fly", .8), .35); P(whoosh(2.4, (400, 2000)), end("fly", -2.8), .35, .4)
P(door(), t0("asleep", .3), .35); P(snore(), t0("asleep", .9), .28, -.2); P(snore(), le("asleep", 0, .1), .22, -.2); [P(step(False), le("asleep", 1, -1.4 + i * .42), .22, .1) for i in range(4)]
P(whoosh(.4, (400, 1600)), t0("wake", -.25), .22); P(pop(), end("wake", -.35), .4); [P(heart(), ln("face", 0, 1.2 + i * 1.05), .42) for i in range(4)]; P(chime([74, 78, 81, 86], .16, 2.4), le("face", 1, .1), .3); P(chime([81, 85, 88, 93]), ln("answer", 1, 1.4), .32)
P(jingle(4.2, 7), t0("dawn", .4), .16, -.4); P(chime(UP, .11, 2.6), t0("dawn", 1.2), .4); [P(bigbell(q), t0("dawn", 1 + i * 1.9), .22) for i, q in enumerate((62, 57, 62))]; [P(bird(), t0("dawn", 3.4 + i * 1.8), .03, (-.5, .4)[i]) for i in range(2)]
P(paper(), t0("morning", .3), .35); P(pop(), t0("morning", .5), .2); [P(step(False), ln("morning", 0, .3 + i * .52), .09) for i in range(7)]; P(snore(), ln("morning", 2, 0), .16, -.2)
P(chime([81, 85, 88, 93], .14, 2.4), ln("epi_window", 2, 2.6), .35); P(chime(UP, .1, 2.4), ln("epi_window", 3, 1.2), .32); P(bell(), le("closing", 0, .3), .35); P(chime(UP + [102], .07, 2.2), ln("closing", 1, .1), .5); P(jingle(1.2), ln("closing", 1, .1), .3); P(jingle(4, 7), t0("credits", 4), .12)

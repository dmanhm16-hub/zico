# Extra sounds shared by the holiday episodes; exec'd inside mix.py before epN/sfx.py helpers are used
def curve(f):
    v = np.zeros(n)
    for s in TL["shots"]: v[int(s["t0"] * SR):int((s["t0"] + s["d"]) * SR) + 1] = f(s["id"])
    k = int(.8 * SR); return fftconvolve(np.pad(v, k, mode="edge"), np.ones(k) / k, "same")[k:-k]
def bed(lv, lo, hi, g, sway=.43):  # band-limited noise bed with per-shot level (wind, sea, river)
    global fx
    t = np.arange(n) / SR; w = filt(rng.standard_normal((n, 2)), [lo, hi], "band") * (.65 + .35 * np.sin(t * sway * 2))[:, None]; fx += (w / np.sqrt((w ** 2).mean()) * (curve(lambda i: lv.get(i, 0)) * g)[:, None]).astype(np.float32)
def snore(): t = tt(1.5); return filt(np.sign(np.sin(2 * np.pi * 34 * t)) * np.sin(2 * np.pi * 150 * t), 700) * np.sin(np.pi * t / 1.5) ** 2 * .6
def bigbell(q=62, g=.12, d=7): t = tt(d); f = 440 * 2 ** ((q - 69) / 12); return sum(np.sin(2 * np.pi * f * h * t) * a * np.exp(-t * e) for h, a, e in ((.5, .6, .35), (1, 1, .6), (1.2, .6, .9), (2, .6, 1.3), (2.98, .35, 2.2), (4.1, .2, 3.5))) * g
def engine(d): t = tt(d); return filt((np.sign(np.sin(2 * np.pi * 27 * t + .5 * np.sin(2 * np.pi * 3 * t))) * .5 + rng.standard_normal(len(t)) * .35), 260) * np.minimum(1, np.minimum(t / .5, (d - t) / .5))
def knock(): t = tt(.09); return (np.sin(2 * np.pi * 330 * t) + .6 * np.sin(2 * np.pi * 710 * t)) * np.exp(-t * 60)
def slide(d=.5): t = tt(d); return filt(rng.standard_normal(len(t)), [300, 1800], "band") * np.sin(np.pi * t / d) ** .5
def tickk(q=2600): t = tt(.04); return (filt(rng.standard_normal(len(t)), 2500, "high") * .6 + np.sin(2 * np.pi * q * t)) * np.exp(-t * 170)
def clack(): t = tt(.12); return np.sin(2 * np.pi * 1150 * t) * np.exp(-t * 55) + .5 * np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 80)
def bean(): t = tt(.03); return np.sin(2 * np.pi * rng.uniform(1500, 3400) * t) * np.exp(-t * 190)
def beans(a, d, g=.1, r=26): [P(bean(), a + rng.random() * d, g * rng.uniform(.4, 1), rng.uniform(-.7, .7)) for _ in range(int(d * r))]
UP = [74, 78, 81, 86, 90, 93, 98]
def titlefx(): [P(chime([86 + (i * 5) % 12], .07, .8), t0("title", .6 + i * .13), .2, -.5 + i * .16) for i in range(7)]; P(chime([74, 81, 86, 90, 93]), t0("title", 2), .4)

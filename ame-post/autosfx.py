# exec'd by an episode's sfx.py: plays the cues written in story.py. Line option "fx" sounds just before the line, "fe" right after it;
# SFX = {shot: [(seconds, name, gain?)]} adds more. "name*3" repeats.
exec(open(os.path.join(os.path.dirname(EP), "sfxkit.py")).read())
sys.path.insert(0, EP); import story as _st
def taiko(f=70): t = tt(.8); return np.sin(2 * np.pi * (f * t + 26 * (1 - np.exp(-t * 18)) / 18 * 4)) * np.exp(-t * 6) + filt(rng.standard_normal(len(t)), 900) * np.exp(-t * 40) * .6
def pluck(n=74): t = tt(.7); f = 440 * 2 ** ((n - 69) / 12); return sum(np.sin(2 * np.pi * f * k * t) / k * np.exp(-t * (5 + 3 * k)) for k in range(1, 8)) * .5
def cicada(d=3): t = tt(d); return filt(rng.standard_normal(len(t)), [3800, 6200], "band") * (.5 + .5 * np.sign(np.sin(2 * np.pi * 27 * t))) * np.sin(np.pi * t / d) ** .7
def cricket(d=2.2): t = tt(d); return np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 22 * t) > 0) * (np.sin(2 * np.pi * 1.4 * t) > -.2) * np.sin(np.pi * t / d) * .4
def whistle(d=.5): t = tt(d); return np.sin(2 * np.pi * (2300 * t) + 4 * np.sin(2 * np.pi * 26 * t)) * np.minimum(1, np.minimum(t / .02, (d - t) / .05))
def firework(): t = tt(2.6); u = np.sin(2 * np.pi * np.cumsum(500 + 900 * np.clip(t, 0, .9)) / SR) * (t < .9) * np.sin(np.pi * np.clip(t / .9, 0, 1)) * .16; b = filt(rng.standard_normal(len(t)), 500) * np.where(t > .95, np.exp(-(t - .95) * 3.2), 0) * 2.2; return u + b
def windbell(): a = chime([93, 100], .05, 2.4); b = np.pad(chime([98], .05, 2.0) * .6, (int(.4 * SR), 0))[: len(a)]; return a + np.pad(b, (0, len(a) - len(b)))
def train(d=2.4): t = tt(d); return filt(rng.standard_normal(len(t)), 700) * (.5 + .5 * np.sin(2 * np.pi * 3.2 * t)) * np.sin(np.pi * t / d) * 1.4
def clap(n=30, d=2.2): x = np.zeros(int((d + .2) * SR)); [x.__setitem__(slice(i := int(rng.random() * d * SR), i + 1400), x[i:i + 1400] + filt(rng.standard_normal(1400), [900, 4200], "band") * np.exp(-np.arange(1400) / 180) * rng.uniform(.3, 1)) for _ in range(n * 3)]; return x
FXN = {"chime": lambda: (chime(UP, .1, 2.6), .36), "up": lambda: (chime([81, 86, 90], .12, 1.8), .24), "down": lambda: (chime([78, 74, 71], .2, 2), .2), "spark": lambda: (chime([86, 90, 93, 98], .14, 2.4), .3), "big": lambda: (chime(UP + [102], .1, 3), .42), "ping": lambda: (chime([90, 93], .08, 1), .2),
 "pop": lambda: (pop(), .28), "drop": lambda: (drop(1500), .32), "paper": lambda: (paper(), .26), "heart": lambda: (heart(), .3), "whoosh": lambda: (whoosh(.6, (300, 1800)), .24), "wind": lambda: (wind(2.6), .1), "gust": lambda: (wind(3.4), .22), "bell": lambda: (bell(), .32), "gong": lambda: (bigbell(50, .12, 7), .5), "temple": lambda: (bigbell(46, .12, 8), .6),
 "door": lambda: (slide(.5), .32), "open": lambda: (door(), .5), "knock": lambda: (np.concatenate([knock(), np.zeros(int(.13 * SR)), knock()]), .3), "bird": lambda: (bird(), .1), "croak": lambda: (croak(), .16), "snore": lambda: (snore(), .14), "splash": lambda: (splash(), .22), "thunder": lambda: (thunder(4), .3), "taiko": lambda: (taiko(), .55), "clack": lambda: (clack(), .22), "pluck": lambda: (pluck(74), .26), "pluckhi": lambda: (pluck(81), .26),
 "cicada": lambda: (cicada(), .05), "cricket": lambda: (cricket(), .06), "whistle": lambda: (whistle(), .12), "firework": lambda: (firework(), .4), "windbell": lambda: (windbell(), .22), "train": lambda: (train(), .1), "clap": lambda: (clap(), .16), "engine": lambda: (engine(3), .08), "step": lambda: (step(True), .25), "tick": lambda: (tickk(2600), .2)}
def play(name, t, g=None, pan=0):
    import re; k = int((re.search(r"\*(\d+)", name) or [0, 1])[1]); gg = (re.search(r":([\d.]+)", name) or [0, ""])[1]; nm = re.match(r"[a-z]+", name)[0]  # name, name*3, name:.5, name*3:.5
    for i in range(k): x, d = FXN[nm](); P(x, t + i * (.34 if nm != "step" else .3), (g or 1) * d * (float(gg) if gg else 1), pan + (.25 * (-1) ** i if k > 1 else 0))
for _s in _st.SHOTS:
    for _i, (_w, _j, _v, _o) in enumerate(_s[3]):
        for _n in str(_o.get("fx", "")).split(): play(_n, ln(_s[0], _i, -.25))
        for _n in str(_o.get("fe", "")).split(): play(_n, le(_s[0], _i, .1))
def cues(d):
    for sid, L in d.items():
        for q in L: play(q[1], t0(sid, q[0]), *(q[2:]))
if "title" in T: titlefx()
if "closing" in T: P(bell(), le("closing", 0, .3), .35); P(chime(UP + [102], .07, 2.2), ln("closing", 1, .1), .45)

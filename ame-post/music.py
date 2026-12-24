"""Original score. One theme, re-arranged per scene; every cue is stretched to a whole number of bars."""
import sys, json, subprocess, os, random
import mido, numpy as np, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
EP = os.environ.get("EP") or os.path.dirname(os.path.abspath(__file__))   # episode folder
W = sys.argv[1]; TL = json.load(open(f"{W}/timeline.json")); os.makedirs(f"{W}/cues", exist_ok=True)
T = {s["id"]: s for s in TL["shots"]}
at = lambda i, k=0, o=0: T[i]["t0"] + o + (T[i]["lines"][k]["a"] if k is not None and T[i]["lines"] and k != 0 else 0)
line = lambda i, k: T[i]["t0"] + T[i]["lines"][k]["a"]; end = lambda i: T[i]["t0"] + T[i]["d"]
N = {n: i for i, n in enumerate("C C# D D# E F F# G G# A A# B".split())}
def p(s): return N[s[:-1]] + 12 * (int(s[-1]) + 1)
R = None
A1 = [("F#5",1.5),("E5",.5),("D5",1),("A4",1), ("E5",1.5),("D5",.5),("C#5",1),("A4",1), ("D5",1),("E5",.5),("F#5",.5),("A5",2), ("F#5",1),("E5",1),("C#5",2), ("B4",1),("D5",1),("G5",1.5),("F#5",.5), ("F#5",1.5),("E5",.5),("D5",2)]
TA = A1 + [("E5",1),("F#5",.5),("G5",.5),("B4",1),("D5",1), ("C#5",3),(R,1)]
TA2 = A1 + [("E5",1),("G5",1),("F#5",.5),("E5",.5),("C#5",1), ("D5",4)]
TB = [("B5",1.5),("A5",.5),("F#5",2), ("A5",1.5),("F#5",.5),("E5",2), ("G5",1.5),("F#5",.5),("D5",1),("B4",1), ("F#5",1),("E5",.5),("D5",.5),("A4",2), ("G5",1),("F#5",.5),("E5",.5),("B5",2), ("A5",1),("F#5",1),("C#5",2), ("B4",1),("D5",1),("G5",1),("B5",1), ("A5",3),(R,1)]
CH = {"D":"D F# A","A/C#":"C# E A","A":"A C# E","Bm":"B D F#","F#m":"F# A C#","G":"G B D","D/F#":"F# A D","Em":"E G B","F#":"F# A# C#","Asus":"A D E","Gm":"G A# D","Em7":"E G D"}
PA = "D A/C# Bm F#m G D/F# Em A".split(); PA2 = PA[:-2] + ["A", "D"]; PB = "Bm A G D/F# Em F#m G A".split()
MINOR = "Bm G Em F# Bm G Em F#".split(); PLAY = "D D G A D Bm Em A".split()
MOT = [("F#4",3),("G4",1), ("D5",3),(R,1), ("B4",2),("G4",2), ("A#4",4), ("F#4",3),("B4",1), ("D5",2),("C#5",1),("B4",1), ("G4",4), ("F#4",4)]
FUN = [("D5",.5),(R,.5),("F#5",.5),("A5",.5),(R,.5),("F#5",.5),("D5",1), (R,.5),("A4",.5),("D5",.5),("E5",.5),("F#5",1),(R,1), ("G5",.5),(R,.5),("B5",.5),("G5",.5),(R,.5),("E5",.5),("D5",1), ("C#5",.5),("E5",.5),("A5",.5),("G5",.5),("E5",1),(R,1),
       ("D5",.5),(R,.5),("F#5",.5),("A5",.5),(R,.5),("F#5",.5),("D5",1), (R,.5),("B4",.5),("D5",.5),("F#5",.5),("B5",1),(R,1), ("G5",.5),("F#5",.5),("E5",.5),("D5",.5),("B4",1),(R,1), ("C#5",.5),("E5",.5),("G5",.5),("E5",.5),("A4",1),(R,1)]
# winter carol (original)
XA = [("F#5",1),("A5",1),("G5",.5),("F#5",.5),("E5",1), ("D5",1.5),("E5",.5),("F#5",2), ("B4",1),("D5",1),("G5",1),("F#5",1), ("E5",3),(R,1), ("F#5",1),("A5",1),("B5",.5),("A5",.5),("F#5",1), ("G5",1.5),("F#5",.5),("D5",2), ("E5",1),("G5",1),("F#5",.5),("E5",.5),("C#5",1), ("D5",3),(R,1)]
XB = [("B5",1.5),("A5",.5),("G5",1),("D5",1), ("A5",1.5),("F#5",.5),("D5",2), ("G5",1),("F#5",.5),("E5",.5),("B4",2), ("C#5",1),("E5",1),("A5",2), ("B5",1),("A5",.5),("G5",.5),("D5",2), ("A5",1),("F#5",1),("C#5",2), ("E5",1),("F#5",1),("G5",1),("B5",1), ("A5",3),(R,1)]
PXA = "D Bm G A D/F# G A D".split(); PXB = "G D/F# Em A G F#m Em A".split()
# seasonal melodies (all original): spring, matsuri (pentatonic festival), summer, autumn
SPR = [("F#5",1),("G5",.5),("A5",.5),("D5",2), ("B5",1.5),("A5",.5),("G5",2), ("F#5",1),("E5",.5),("D5",.5),("F#5",2), ("E5",3),(R,1), ("D5",1),("E5",.5),("F#5",.5),("B5",2), ("A5",1),("G5",1),("D5",2), ("E5",1),("G5",1),("F#5",1),("E5",1), ("C#5",2),("E5",2)]
SPR2 = SPR[:-6] + [("E5",1),("G5",1),("F#5",.5),("E5",.5),("C#5",1), ("D5",4)]
MTS = [("A5",.5),("A5",.5),("B5",.5),("A5",.5),("F#5",1),(R,1), ("F#5",.5),("A5",.5),("F#5",.5),("E5",.5),("D5",2), ("B4",.5),("D5",.5),("E5",.5),("D5",.5),("B4",1),("D5",1), ("A4",.5),("B4",.5),("D5",1),("E5",1),(R,1), ("F#5",.5),("F#5",.5),("A5",.5),("F#5",.5),("B5",1),(R,1), ("B5",.5),("A5",.5),("F#5",.5),("E5",.5),("F#5",1),("E5",1), ("E5",.5),("F#5",.5),("A5",.5),("F#5",.5),("E5",1),("B4",1), ("D5",3),(R,1)]
SUM = [("D5",.5),("F#5",.5),("A5",1.5),("G5",.5),("F#5",1), ("E5",1.5),("C#5",.5),("A4",2), ("B4",.5),("D5",.5),("F#5",1.5),("E5",.5),("D5",1), ("G5",2),("F#5",1),("E5",1), ("F#5",.5),("A5",.5),("D5",1.5),("E5",.5),("F#5",1), ("E5",1),("A5",1),("C#5",2), ("B4",1),("D5",1),("G5",1),("F#5",1), ("E5",3),(R,1)]
AUT = [("F#5",1.5),("D5",.5),("B4",2), ("C#5",1),("A4",1),("F#4",2), ("B4",1),("D5",1),("G5",1.5),("F#5",.5), ("F#5",1),("E5",.5),("D5",.5),("A4",2), ("G4",1),("B4",1),("E5",1.5),("D5",.5), ("D5",1),("C#5",.5),("B4",.5),("F#4",2), ("G4",1),("B4",1),("D5",1),("E5",1), ("C#5",3),(R,1)]
AUT2 = [("D5",1),("E5",.5),("F#5",.5),("A5",2), ("G5",1),("F#5",.5),("E5",.5),("D5",2), ("E5",1),("G5",1),("B5",1.5),("A5",.5), ("F#5",3),(R,1), ("G5",1),("F#5",.5),("E5",.5),("B4",2), ("A4",1),("D5",1),("F#5",2), ("E5",1),("F#5",.5),("G5",.5),("C#5",2), ("D5",4)]
PS = "D G D A Bm G Em A".split(); PS2 = "D G D A Bm G Em D".split(); PM = "D D G D Bm Em A D".split(); PU = "D A Bm G D A G A".split(); PT = "Bm F#m G D Em Bm G A".split(); PT2 = "D G Em D G D A D".split()
FORM = {"spring": [(PS, SPR), (PS2, SPR2), (PB, TB), (PS2, SPR2)], "matsuri": [(PM, MTS)], "summer": [(PU, SUM), (PA2, TA2)], "autumn": [(PT, AUT), (PT2, AUT2)], "xmas": [(PXA, XA), (PXA, XA), (PXB, XB), (PXA, XA)], "xb": [(PXB, XB), (PXA, XA)], "theme": [(PA, TA), (PA2, TA2)], "full": [(PA, TA), (PA2, TA2), (PB, TB), (PA2, TA2)], "b": [(PB, TB), (PA2, TA2)], "minor": [(MINOR, MOT)], "play": [(PLAY, FUN)]}
def oct_(chord, base):  # voice a chord upward from midi `base`
    out, last = [], base
    for n in CH[chord].split():
        m = N[n] + 12 * (base // 12)
        while m < last: m += 12
        out.append(m); last = m + 1
    return out
def cue(name, t0, t1, bpm, form, layers, key=0, gain=.6, fin=.3, fout=2.0, resolve=True, seed=1):
    rnd = random.Random(seed); dur = t1 - t0; bars = max(2, round(dur * bpm / 240)); bpm = bars * 240 / dur
    seq = []; i = 0
    while len(seq) < bars:
        ch, mel = FORM[form][i % len(FORM[form])]; pos = 0; bm = [[] for _ in ch]
        for n, d in mel: bm[int(pos // 4)].append((pos % 4, n, d)); pos += d
        seq += list(zip(ch, bm)); i += 1
    seq = seq[:bars]
    if resolve: seq[-1] = ("Bm" if form == "minor" else "D", [(0, "F#4" if form == "minor" else "D5", 4)])
    mf = mido.MidiFile(ticks_per_beat=480); tr0 = mido.MidiTrack(); mf.tracks.append(tr0); tr0.append(mido.MetaMessage("set_tempo", tempo=int(60e6 / bpm)))
    for c, (kind, prog, vol, *opt) in enumerate(layers):
        if kind == "jing": continue
        o = opt[0] if opt else 0; frm, to = (opt[1] if len(opt) > 1 else (0, 1)); chn = c + (c >= 9); ev = []
        def note(b, n, d, v): 
            n += key + 12 * o; s = b + rnd.uniform(0, .018); ev.append((s, 1, n, max(1, min(127, int(v * vol * rnd.uniform(.92, 1.06)))))); ev.append((s + d, 0, n, 0))
        for k, (ch, mel) in enumerate(seq):
            if not (frm * bars <= k < to * bars): continue
            b = k * 4; last = k == bars - 1 and resolve; low = oct_(ch, 48); mid = oct_(ch, 60)
            if kind == "mel":
                for q, n, d in mel:
                    if n: note(b + q, p(n), d * .97, 88 + 8 * (q == 0))
            elif kind == "mel3":  # harmony a third-ish below inside the chord
                for q, n, d in mel:
                    if n: m = p(n); c3 = [x for z in range(36, 96, 12) for x in [N[y] + z for y in CH[ch].split()] if x < m - 2]; note(b + q, max(c3), d * .97, 70)
            elif kind == "pad":
                for n in mid: note(b, n, 4.05, 60)
            elif kind == "bass": note(b, low[0] - 12, 2 if not last else 4, 80); None if last else note(b + 2, (low[2] if k % 2 else low[0]) - 12, 1.9, 68)
            elif kind == "arp":
                if last: [note(b + j * .12, n, 3.8, 66) for j, n in enumerate(low + [low[0] + 12])]
                else: [note(b + j * .5, ([low[0], low[2], low[0] + 12, low[1] + 12, low[2] + 12, low[1] + 12, low[0] + 12, low[2]])[j], .9, 72 if j == 0 else 56 + 4 * (j % 2)) for j in range(8)]
            elif kind == "off":
                if last: [note(b, n, .5, 80) for n in mid]
                else: note(b, low[0] - 12, .4, 86); note(b + 2, low[2] - 12, .4, 78); [note(b + q, n, .3, 62) for q in (1, 3) for n in mid[:3]]
            elif kind == "ost": [note(b + j * .5, mid[[0, 2, 1, 2][j % 4]], .42, 78 if j % 2 == 0 else 60) for j in range(8 if not last else 1)]
            elif kind == "trem": [note(b + j * .25, n, .24, 50 + 14 * ((j // 8) % 2)) for j in range(16) for n in low[:2]]
            elif kind == "bell": [note(b + q, mid[j % 3] + 12, 1.5, 60) for j, q in enumerate((0, 1.5, 3) if not last else (0,))]
            elif kind == "count":  # slow counter line
                note(b, mid[1], 2, 64); note(b + 2, mid[2], 2, 60)
        tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.Message("program_change", channel=chn, program=prog)); tr.append(mido.Message("control_change", channel=chn, control=10, value=[64, 44, 84, 54, 74, 34, 94, 64][c % 8])); tr.append(mido.Message("control_change", channel=chn, control=91, value=70))
        prev = 0
        for s, on, n, v in sorted(ev, key=lambda e: (e[0], e[1])):
            tk = int(s * 480); tr.append(mido.Message("note_on" if on else "note_off", channel=chn, note=n, velocity=v, time=max(0, tk - prev))); prev = max(prev, tk)
    f = f"{W}/cues/{name}"; mf.save(f + ".mid")
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.5", "-r", "48000", "-o", "synth.reverb.active=1", "-o", "synth.reverb.room-size=0.75", "-o", "synth.reverb.level=0.6", "-F", f + ".wav", "/usr/share/sounds/sf2/FluidR3_GM.sf2", f + ".mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for kind, _, vol, *opt in layers:   # sleigh bells: synthesized, on the beat grid
        if kind != "jing": continue
        x, sr = sf.read(f + ".wav"); g = np.random.default_rng(3); k = np.arange(int(.22 * sr)) / sr; frm, to = opt[1] if len(opt) > 1 else (0, 1); peak = np.sqrt((x ** 2).mean()) * 1.1
        for j in range(int(frm * bars) * 8, int(to * bars) * 8):
            if j % 2 and j % 8 not in (3, 7): continue
            y = sum(np.sin(2 * np.pi * q * k + g.uniform(0, 6)) * np.exp(-k * g.uniform(16, 34)) for q in g.uniform(5200, 10800, 9)) / 9 * (1 if j % 4 == 0 else .6); i = int(j * .5 * 60 / bpm * sr); y = y[: max(0, len(x) - i)]
            x[i:i + len(y)] += (y * peak * vol)[:, None] * np.array([.8, 1.0])
        sf.write(f + ".wav", x, sr)
    return dict(name=name, t0=t0, t1=t1, gain=gain, fin=fin, fout=fout)
# programs: 0 piano 4 epiano 8 celesta 9 glock 10 musicbox 12 marimba 24 nylon 32 acbass 45 pizz 46 harp 48 strings 49 slowstr 42 cello 71 clarinet 73 flute 77 shaku 107 koto 11 vibes 21 accordion 13 xylo 44 tremolo 68 oboe
P = lambda *a: a
def L0(a, b): return [a, b]
# M(name, style, from, to, form=None, lead=None, key=0, gain=None): cue from a preset; from/to are shot ids or seconds
LEAD = 107; STY = {
 "open": (80, "theme", lambda l: [("mel",l,.8),("arp",46,.65),("pad",49,.5),("mel",73,.55,0,(.35,1)),("bass",32,.5,0,(.5,1)),("bell",9,.35)], .74, .8, 1.4),
 "talk": (92, "b", lambda l: [("mel",l,.65),("arp",46,.5),("mel",73,.35)], .48, .5, 1.0),
 "play": (108, "play", lambda l: [("mel",71,.7,-1),("off",45,.95),("mel",12,.45)], .48, .3, .8),
 "funny": (124, "play", lambda l: [("mel",13,.5),("off",45,1.0),("mel",71,.6,-1),("bell",9,.3)], .5, .2, .7),
 "sad": (58, "minor", lambda l: [("mel",0,.7),("pad",49,.6),("count",42,.5,0,(.4,1))], .54, .9, 1.6),
 "tender": (66, "b", lambda l: [("mel",0,.75),("arp",24,.5),("pad",49,.5,0,(.3,1)),("mel",68,.35,0,(.5,1))], .54, .8, 1.5),
 "memory": (70, "theme", lambda l: [("mel",10,.9),("pad",49,.6),("arp",46,.5)], .58, .7, 1.6),
 "walk": (104, "theme", lambda l: [("mel",73,.7),("off",45,.8),("arp",46,.55),("bass",32,.65),("mel",l,.35)], .56, .4, 1.0),
 "run": (140, "b", lambda l: [("ost",48,.85),("bass",32,.85),("mel",60,.55),("off",45,.55)], .6, .2, .9),
 "tense": (116, "minor", lambda l: [("ost",48,.8),("trem",44,.6),("bass",42,.8)], .54, .3, 1.0),
 "climax": (72, "full", lambda l: [("mel",48,.85),("pad",48,.65),("arp",46,.75),("bass",42,.7),("mel",73,.45,0,(.3,1)),("mel",0,.45,0,(0,.6))], .74, 1.0, 1.8),
 "piano": (60, "theme", lambda l: [("mel",0,.8),("arp",0,.42),("pad",49,.55,0,(.4,1)),("count",42,.45,0,(.5,1))], .56, .9, 1.8),
 "fest": (120, "matsuri", lambda l: [("mel",73,.85),("mel",l,.6),("off",45,.8),("bass",32,.7),("bell",9,.35)], .66, .4, 1.2),
 "window": (64, "theme", lambda l: [("mel",0,.8),("arp",0,.5),("pad",49,.55,0,(.35,1)),("mel",10,.45,0,(.55,1))], .6, .8, 2.0),
 "credits": (98, "full", lambda l: [("mel",73,.75),("mel",l,.6),("mel",48,.55),("arp",46,.85),("off",45,.7),("bass",32,.8),("bell",9,.35)], 1.0, .3, 2.5)}
def M(name, style, a, b, form=None, lead=None, key=0, gain=None, bpm=None):
    q, f, lay, g, fi, fo = STY[style]; ta = at(a, None, .1) if isinstance(a, str) else a; tb = end(b) + .2 if isinstance(b, str) else b
    return (name, max(0, ta), min(tb, TL["total"] - .1), bpm or q, form or f, lay(lead or LEAD), key, gain or g, fi, fo)
exec(open(f"{EP}/score.py").read())
with ThreadPoolExecutor(2) as ex: out = list(ex.map(lambda j: cue(*j), jobs))
json.dump(out, open(f"{W}/cues.json", "w")); print(len(out), "cues")

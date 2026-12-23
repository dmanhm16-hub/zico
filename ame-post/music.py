"""Original score. One theme, re-arranged per scene; every cue is stretched to a whole number of bars."""
import sys, json, subprocess, os, random
import mido
from concurrent.futures import ThreadPoolExecutor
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
FORM = {"theme": [(PA, TA), (PA2, TA2)], "full": [(PA, TA), (PA2, TA2), (PB, TB), (PA2, TA2)], "b": [(PB, TB), (PA2, TA2)], "minor": [(MINOR, MOT)], "play": [(PLAY, FUN)]}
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
    return dict(name=name, t0=t0, t1=t1, gain=gain, fin=fin, fout=fout)
# programs: 0 piano 4 epiano 8 celesta 9 glock 10 musicbox 12 marimba 24 nylon 32 acbass 45 pizz 46 harp 48 strings 49 slowstr 42 cello 71 clarinet 73 flute 77 shaku 107 koto 11 vibes 21 accordion 13 xylo 44 tremolo 68 oboe
P = lambda *a: a
jobs = [
 P("01_open", .8, at("title", None) + T["title"]["d"] - .2, 74, "theme", [("mel",10,1.0),("arp",46,.75),("pad",49,.62),("bass",32,.5,0,(.45,1)),("mel",73,.5,0,(.62,1)),("count",48,.6,0,(.5,1))], 0, .8, 1.0, 1.5),
 P("02_office", at("office_wide", None, .5), end("leaf_gag") + .6, 112, "play", [("mel",71,.8,-1),("off",45,1.0),("mel",12,.55),("bell",9,.35)], -2, .55, .2, 1.2),
 P("03_past", at("past_door", None), end("past_door") + .8, 62, "minor", [("mel",0,.8),("trem",44,.5),("pad",49,.7,-1),("bass",42,.6)], -2, .7, .8, 2),
 P("04_words", at("drop_letter", None, .3), end("office_rule") + .8, 80, "theme", [("mel",8,.8),("arp",46,.8),("pad",49,.7),("bass",32,.5),("count",48,.6,0,(.4,1))], 3, .62, .8, 1.5),
 P("05_deliver", at("town_walk", None), end("windows") + .8, 116, "full", [("mel",21,.62),("off",24,1.0),("bass",32,.7),("mel",9,.38,0,(.25,1)),("mel3",73,.45,0,(.5,1)),("ost",12,.38,0,(.12,1))], 0, .6, .3, 2),
 P("06_letter", at("last_letter", None, .4), end("office_go") + .4, 76, "b", [("mel",4,.6),("arp",0,.7),("pad",49,.7),("count",48,.45,0,(.5,1))], -4, .6, 1, 1.5),
 P("07_run", at("run_hill", None), end("run_hill") + 1.0, 132, "b", [("ost",48,.8),("mel",73,.7),("off",45,.9),("bass",32,.8),("arp",0,.6)], 0, .72, .2, 1.5),
 P("08_haru", at("haru_wait", None, .8), end("haru_talk") + .5, 72, "b", [("mel",0,.8),("arp",24,.75),("pad",49,.5,0,(.3,1)),("mel",68,.35,0,(.55,1))], -2, .6, 1, 1.5),
 P("09_storm", at("fb_storm", None), end("fb_storm") + .6, 66, "minor", [("trem",44,.6),("mel",42,.75),("pad",49,.7,-1),("bell",11,.4)], 0, .62, .8, 1.5),
 P("10_leaf", at("fb_leaf", None, .4), line("fb_bridge", 1) - .1, 72, "theme", [("mel",10,1.0),("pad",49,.7),("arp",46,.6)], 0, .72, .5, 2),
 P("11_gone", line("fb_bridge", 1) + .1, end("haru_after") - 5.2, 64, "minor", [("mel",0,.8),("pad",49,.75),("count",42,.6)], 0, .6, .4, 1.5),
 P("12_forest", end("haru_after") - 5.0, end("forest") + .4, 92, "theme", [("arp",107,.62),("mel",77,.6),("off",45,.7),("pad",49,.55),("bass",32,.5)], -2, .58, .3, 1.5),
 P("13_fade", at("fading", None, .3), line("bridge_wind", 0) + 1.0, 70, "minor", [("mel",11,.7),("pad",49,.8),("trem",44,.4)], -1, .6, .8, 1.5),
 P("14_wind", line("bridge_wind", 0) + 1.0, end("wet") - .8, 126, "minor", [("ost",48,.95),("trem",44,.8),("bass",42,.9),("bell",0,.7,-1)], -1, .74, .8, 2.2),
 P("15_leaf2", at("leaf_again", None, 2.0), end("leaf_again") + .3, 60, "theme", [("mel",10,1.0)], 0, .7, .1, 1.5),
 P("16_memory", at("memory", None), end("memory") + .6, 78, "minor", [("trem",48,.7),("mel",48,.8),("pad",49,.9,-1),("arp",0,.6),("bass",42,.8)], 0, .74, 1, 2),
 P("17_reveal", at("reveal", None, .6), end("letter_open") - .6, 66, "theme", [("mel",0,.85),("arp",0,.55),("pad",49,.6,0,(.25,1)),("count",42,.5,0,(.4,1)),("mel",10,.55,0,(.5,1))], 0, .66, .5, 1.5, False),
 P("18_rainbow", end("letter_open") - .6, end("rainbow") + 1.0, 80, "theme", [("mel",48,.95),("mel",73,.6),("arp",46,.9),("pad",48,.8),("bass",42,.85),("mel3",60,.55),("bell",9,.5)], 0, .95, .6, 1.8),
 P("19_epi", at("epi_office", None, .6), end("epi_office") + .5, 112, "play", [("mel",71,.8,-1),("off",45,1.0),("mel",12,.55),("bell",9,.35)], 0, .55, .3, 1.2),
 P("20_walk", at("epi_walk", None), end("epi_walk") + .8, 96, "theme", [("mel",73,.75),("off",24,.9),("bass",32,.6),("mel",9,.35),("pad",49,.5)], 0, .66, .4, 1.5),
 P("21_window", at("epi_window", None, .3), end("closing") - .4, 70, "theme", [("mel",0,.8),("arp",0,.5),("pad",49,.55,0,(.4,1)),("mel",10,.5,0,(.6,1))], 0, .62, .8, 2),
 P("22_credits", end("closing") - .4, TL["total"] - .1, 84, "b", [("mel",48,.8),("mel",10,.8),("arp",46,.9),("off",24,.7),("pad",48,.7),("bass",32,.8),("mel3",73,.6)], 0, 1.3, .4, 2.5),
]
with ThreadPoolExecutor(2) as ex: out = list(ex.map(lambda j: cue(*j), jobs))
json.dump(out, open(f"{W}/cues.json", "w")); print(len(out), "cues")

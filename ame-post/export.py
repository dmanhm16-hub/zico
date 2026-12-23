"""timeline.json -> output/*.srt and the chapter list for the description."""
import os, sys; EP = os.environ.get("EP") or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, EP)   # episode folder
from story import CHAPTERS as CH
import sys, json
TL = json.load(open(f"{sys.argv[1]}/timeline.json")); ts = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t // 60 % 60, t % 60, round(t % 1 * 1000) % 1000)
for lang in ("ja", "vi"):
    with open(f"{EP}/output/subtitles_{lang}.srt", "w") as f:
        n = 0
        for s in TL["shots"]:
            for l in s["lines"]: n += 1; f.write(f"{n}\n{ts(s['t0'] + l['a'])} --> {ts(s['t0'] + l['b'] + .25)}\n{l[lang]}\n\n")
T = {s["id"]: s["t0"] for s in TL["shots"]}
for i, n in CH: print("%d:%02d %s" % (T[i] // 60, T[i] % 60, n))

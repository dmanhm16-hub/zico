"""Voices + story.py -> work/timeline.json (shot times, line times, lip-sync envelopes)."""
import os, sys; EP = os.environ.get("EP") or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, EP)   # episode folder
import sys, json, numpy as np, soundfile as sf
from story import SHOTS, CAST
W = sys.argv[1]; FPS = 24; t = 0.0; out = []
q = lambda x: round(x * FPS) / FPS
for sid, lead, tail, lines in SHOTS:
    c = lead; L = []
    for i, (who, ja, vi, o) in enumerate(lines):
        a, sr = sf.read(f"{W}/voice/{sid}_{i}.wav"); d = len(a) / sr; h = sr // FPS
        e = np.array([np.sqrt((a[k:k + h] ** 2).mean()) for k in range(0, len(a), h)])
        e = np.clip((e - .02) / .17, 0, 1); e = np.convolve(np.pad(e, 1, mode="edge"), [.2, .6, .2], "valid")
        L.append(dict(who=who, name=CAST[who][0], ja=ja, vi=vi, a=round(c, 3), b=round(c + d, 3), env=[round(float(x), 2) for x in e]))
        c += d + (o.get("gap", .45) if i < len(lines) - 1 else 0)
    d = q(c + tail); out.append(dict(id=sid, t0=round(t, 4), d=d, lines=L)); t += d
json.dump(dict(fps=FPS, total=t, shots=out), open(f"{W}/timeline.json", "w"), ensure_ascii=False)
print(f"{t/60:.2f} min, {len(out)} shots, {round(t*FPS)} frames")

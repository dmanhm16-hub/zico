"""faketl.py <work> : provisional timeline.json from text lengths, to preview pictures before the voices exist."""
import os, sys, json; sys.path.insert(0, os.environ["EP"]); from story import SHOTS, CAST
W = sys.argv[1]; q = lambda x: round(x * 24) / 24; t = 0; out = []
for sid, lead, tail, lines in SHOTS:
    c = lead; L = []
    for i, (who, ja, vi, o) in enumerate(lines): d = max(.5, len(o.get("say", ja)) * .165); L.append(dict(who=who, name=CAST[who][0], ja=ja, vi=vi, a=c, b=c + d, env=[.5 * (k // 3 % 2) for k in range(int(d * 24))])); c += d + (o.get("gap", .45) if i < len(lines) - 1 else 0)
    d = q(c + tail); out.append(dict(id=sid, t0=t, d=d, lines=L)); t += d
json.dump(dict(fps=24, total=t, shots=out), open(f"{W}/timeline.json", "w"), ensure_ascii=False); print(round(t / 60, 2), "min (provisional)")

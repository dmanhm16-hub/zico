"""Split a film's frames into n ranges of about equal render cost: tools/ranges.py <film> <n>
Scenes with drawn characters cost about 1 unit a frame, convoy shots without characters about 0.5, map shots 0.06."""
import json, sys
F = json.load(open(f"src/films/{sys.argv[1]}.json")); n = int(sys.argv[2])
total = int(round(F["len"] * 30)); sh = F["shots"]
def cost(f):
    s = f / 30; i = max(j for j, x in enumerate(sh) if x["s"] <= s or j == 0); x = sh[i]
    return 0.06 if x["type"] == "map" else (0.5 if x["type"] in ("convoy", "fleet") and not x.get("troops") else 1.0)
c = [cost(f) for f in range(total)]; T = sum(c); out = []; a = 0; acc = 0
for f in range(total):
    acc += c[f]
    if acc >= T / n * (len(out) + 1) and len(out) < n - 1:
        out.append(f"{a}-{f}"); a = f + 1
out.append(f"{a}-{total - 1}")
print(" ".join(out))

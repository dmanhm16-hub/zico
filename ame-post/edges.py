"""edges.py <work> <video> : sample one frame a second and name shots whose picture border shows past the painted set (flat strip on a side)."""
import sys, json, subprocess, numpy as np
W, H = 480, 270; tl = json.load(open(sys.argv[1] + "/timeline.json")); N = 4; T = tl["total"]
def part(k):
    a = T * k / N; p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-ss", f"{a}", "-t", f"{T/N}", "-i", sys.argv[2], "-vf", f"fps=1,scale={W}:{H}:flags=area", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE); return a, p
bad = {}
for a, p in [part(k) for k in range(N)]:
    f = np.frombuffer(p.stdout.read(), np.uint8).reshape(-1, H, W, 3).astype(int)
    for i, x in enumerate(f):
        t = a + i; s = next((s["id"] for s in reversed(tl["shots"]) if s["t0"] <= t), "?")
        for name, e in (("left", x[20:200, 0]), ("right", x[20:200, -1]), ("bottom", x[-1, 40:-40]), ("top", x[0, 40:-40])):
            if np.ptp(e, axis=0).max() < 26 and e.mean() < 40: bad.setdefault((s, name), []).append(round(t))
for k, v in bad.items(): print(*k, v[:8])
print("checked", round(T), "s")

"""Keep the clearest take (by ASR score) for each re-recorded line."""
import sys, glob, re, shutil, os
W = sys.argv[1]; best = {}
def rd(f, src):
    for l in open(f):
        m = re.match(r"([\d.]+) (\w+) \w+ \| .* \| (.*)", l)
        if m: best.setdefault(m[2], []).append((float(m[1]), src, m[3]))
for i in range(4): rd(f"{W}/asr{i}.log", "voice")
for s in range(1, 7): rd(f"{W}/take_{s}.log", f"take_{s}")
os.makedirs(f"{W}/voice0", exist_ok=True)
for k, v in best.items():
    if len(v) < 2: continue
    o = v[0]; b = max(v, key=lambda z: z[0])
    if b[0] > o[0] + .02:
        if not os.path.exists(f"{W}/voice0/{k}.wav"): shutil.copy(f"{W}/voice/{k}.wav", f"{W}/voice0/{k}.wav")
        shutil.copy(f"{W}/{b[1]}/{k}.wav", f"{W}/voice/{k}.wav"); print(f"{o[0]:.2f}->{b[0]:.2f} {k} {b[1]} {b[2]}")
    else: print(f"{o[0]:.2f} keep {k} {o[2]}")

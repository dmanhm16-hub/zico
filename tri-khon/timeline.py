"""Ghép độ dài giọng đọc thành dòng thời gian chung cho hình và tiếng -> audio/timeline.json"""
import json, os, re, glob, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("script.json")); A = {k: v for f in glob.glob("audio/align.*.json") for k, v in json.load(open(f)).items()}; FPS = 30
t, scenes, lines, caps, env = 0.0, {}, {}, [], {"n": {}, "f": {}, "t": {}, "b": {}}
GLUE = {'nông dân', 'trí khôn', 'con trâu', 'con người', 'để quên', 'dây thừng', 'vằn đen', 'có vằn'}  # không ngắt giữa từ ghép
def chunks(words, lim=36):
    ph, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        if re.search(r"[,.!?]$", w): ph.append(cur); cur = []
    if cur: ph.append(cur)
    L = lambda ix: len(" ".join(words[i] for i in ix)); out = []
    for p in ph:
        n = -(-L(p) // lim); k = -(-len(p) // n)
        cut = [0]
        for i in range(k, len(p), k):
            while i > 1 and re.sub(r"[^\w ]", "", f"{words[p[i - 1]]} {words[p[i]]}".lower()) in GLUE: i -= 1
            cut.append(i)
        for q in [p[a:b] for a, b in zip(cut, cut[1:] + [len(p)])]:
            if out and L(out[-1]) + L(q) < lim and not re.search(r"[.!?]$", words[out[-1][-1]]): out[-1] = out[-1] + q
            else: out.append(q)
    return out
for s in S["scenes"]:
    s0 = t; t += s["pre"]
    for l in s["lines"]:
        x, sr = sf.read(f"audio/voice/{l['id']}.wav"); d = len(x) / sr; W = l["text"].split(); st = A[l["id"]]
        assert len(st) == len(W), l["id"]
        lines[l["id"]] = {"s": round(t, 3), "e": round(t + d, 3), "sp": l["sp"], "w": [[w, round(t + a, 3)] for w, a in zip(W, st)]}
        cs = chunks(W)
        for i, c in enumerate(cs):
            a = t + st[c[0]]; b = t + st[cs[i + 1][0]] if i + 1 < len(cs) else t + d + min(.25, l["gap"] * .6)
            caps.append({"s": round(a, 3), "e": round(b, 3), "sp": l["sp"], "w": [[W[k], round(t + st[k], 3), int(k > 0 and re.sub(r"[^\w ]", "", f"{W[k - 1]} {W[k]}".lower()) in GLUE)] for k in c]})
        f0 = int(t * FPS)
        for f in range(f0, int((t + d) * FPS) + 1):
            i = int((f / FPS - t) * sr); y = x[max(0, i - sr // 60): i + sr // 60]
            env[l["sp"]][f] = float(np.sqrt(np.mean(y ** 2))) if len(y) else 0.0
        t += d + l["gap"]
    t += s["post"]; scenes[s["id"]] = {"s": round(s0, 3), "e": round(t, 3)}
N = int(t * FPS); E = {}
for k, d in env.items():
    v = np.zeros(N + 2)
    for f, a in d.items():
        if f < N: v[f] = a
    p = np.percentile(v[v > 0], 92) if (v > 0).any() else 1
    v = np.clip((v / p - .12) * 1.15, 0, 1); v = np.convolve(v, [.2, .6, .2], "same"); E[k] = [round(float(a), 2) for a in v]
def w(id, word, k=0):
    h = [b for a, b in lines[id]["w"] if re.sub(r"[^\w]", "", a).lower() == word]; return h[k]
L = lines; sc = scenes; T0 = sc["title"]["s"]
cue = dict(stripe=w("h1", "vằn"), teeth=w("h2", "không"), t1=T0 + .3, t2=T0 + .85, t3=T0 + 1.5, wow=w("a4", "lạ"),
    fish=w("b5", "cá"), hat=w("b5", "nón"), banana=w("b5", "chuối"), leap=w("c1", "nhảy"), land=w("c1", "nhảy") + .5, idea=L["c4"]["e"] + .15,
    buf7=w("c7", "ăn"), loop1=w("d1", "một"), loop2=w("d1", "hai"), loop3=w("d1", "ba"), tight=w("d1", "chặt"), straw=w("d4", "chất"), lit=w("d4", "châm"), laugh=w("d4", "cười"),
    k1=L["d5"]["s"], k2=w("d5", "trí", 1), roll=w("e3", "lăn") - .35, bonk=L["e5"]["e"] + .3, snap=w("g1", "đứt"), bolt=w("g1", "phóng"), forest=w("g1", "vào"),
    mark=w("g2", "in"), black=w("g2", "vằn"), buf=w("k1", "còn"), p1=L["k2"]["s"], p2=w("k2", "trâu"), p3=w("k2", "nhưng"), head=w("k2", "đầu"), card=L["k3"]["e"] + .25)
json.dump({"fps": FPS, "dur": round(N / FPS, 3), "frames": N, "scenes": scenes, "lines": lines, "caps": caps, "env": E, "cue": {k: round(v, 3) for k, v in cue.items()}}, open("audio/timeline.json", "w"), ensure_ascii=False)
print("dài", round(t, 1), "giây,", N, "khung hình"); print(scenes)

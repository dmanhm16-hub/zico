"""Per-shot loudness (speech vs. bed) and ASR intelligibility of the final mix."""
import sys, json, re, difflib, numpy as np, soundfile as sf, pyopenjtalk
from scipy.signal import resample_poly
W, part = sys.argv[1], sys.argv[2]; TL = json.load(open(f"{W}/timeline.json")); x, sr = sf.read(f"{W}/mix.wav", dtype="float32"); m = x.mean(1); db = lambda a: 20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-9)
if part == "level":
    for s in TL["shots"]:
        i = int(s["t0"] * sr); seg = m[i:i + int(s["d"] * sr)]; mask = np.zeros(len(seg), bool)
        for l in s["lines"]: mask[int(l["a"] * sr):int(l["b"] * sr)] = 1
        print(f"{s['id']:12s} {s['t0']:6.1f}s speech {db(seg[mask]) if mask.any() else 0:6.1f}  bed {db(seg[~mask]):6.1f}")
else:
    from faster_whisper import WhisperModel
    M = WhisperModel(f"{W}/models/wh", device="cpu", compute_type="int8", cpu_threads=1); kana = lambda s: re.sub(r"[^ァ-ヴ]", "", pyopenjtalk.g2p(s, kana=True)); L = [(s, l) for s in TL["shots"] for l in s["lines"]]
    a, b = map(int, part.split("/"))
    for s, l in L[a::b]:
        q = resample_poly(m[int((s["t0"] + l["a"] - .15) * sr):int((s["t0"] + l["b"] + .25) * sr)], 1, 3); t = "".join(z.text for z in M.transcribe(q, language="ja", beam_size=2)[0]); r = difflib.SequenceMatcher(None, kana(l["ja"]), kana(t)).ratio()
        if r < .85: print(f"{r:.2f} {s['id']} {l['ja']} | {t}", flush=True)

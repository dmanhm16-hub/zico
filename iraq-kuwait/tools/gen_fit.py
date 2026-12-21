"""Re-voice a narration so every sentence lands exactly in the old sentence's slot (the cuts stay in sync).
usage: gen_fit.py MODELS OUT.wav VOICE SPEED SCRIPT.txt OLD_TIMINGS.json TOTAL_SECONDS"""
import sys, json, re, subprocess, tempfile, os, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
M, out, voice, speed, script, old, total = sys.argv[1:8]
k = Kokoro(f"{M}/kokoro-v1.0.onnx", f"{M}/voices-v1.0.bin")
marks = json.load(open(old)); sr = 24000
paras = [l.strip() for l in open(script) if l.strip()]
sents = [s for p in paras for s in re.split(r'(?<=[.!?])\s+', p) if s]
assert len(sents) == len(marks), (len(sents), len(marks))
y = np.zeros(int(float(total) * sr), dtype=np.float32)
def trim(a, thr=0.004):
    idx = np.where(np.abs(a) > thr)[0]
    return a[max(0, idx[0]-240): idx[-1]+2400] if len(idx) else a
for s, m in zip(sents, marks):
    lang = "en-gb" if voice.startswith("b") else "en-us"; want = m["end"] - m["start"]
    a, _ = k.create(s, voice=voice, speed=float(speed), lang=lang)
    a = trim(a.astype(np.float32)); r0 = len(a) / sr / want
    # let the voice itself speak slower or faster to fill the slot (natural), then fix the small rest with atempo
    sp = min(1.25, max(0.85, float(speed) * r0))
    if abs(sp - float(speed)) > 0.01:
        a, _ = k.create(s, voice=voice, speed=sp, lang=lang); a = trim(a.astype(np.float32))
    r = len(a) / sr / want
    if r < 1: r = max(r, 0.97)  # shorter than the slot: leave a little air rather than drag the voice
    if abs(r - 1) > 0.01:
        with tempfile.TemporaryDirectory() as d:
            sf.write(f"{d}/i.wav", a, sr)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{d}/i.wav", "-af", f"atempo={r:.4f}", f"{d}/o.wav"], check=True)
            a, _ = sf.read(f"{d}/o.wav", dtype="float32")
    i0 = int(m["start"] * sr); a = a[: max(0, len(y) - i0)]
    y[i0 : i0 + len(a)] += a
    print(f"{sp:.2f}/{r:.3f}")
sf.write(out, y, sr)

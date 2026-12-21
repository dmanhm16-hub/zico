# Re-voices the narration without moving any cut: every clause is synthesised again in a new voice and placed at the
# start time the film was cut to (public/kuwait_vo.json). A clause longer than its slot is sped up to fit (atempo).
# Then the voice is made clear and firm: high-pass, presence lift, compression, loudness to -16 LUFS.
# usage: python3 -I tools/refit_vo.py <kokoro_dir> <voice spec, e.g. am_michael:0.6,am_fenrir:0.4> <speed> <out.wav>
import sys, json, subprocess, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
kdir, spec, speed, out = sys.argv[1].rstrip("/") + "/", sys.argv[2], float(sys.argv[3]), sys.argv[4]
k = Kokoro(kdir + "kokoro-v1.0.onnx", kdir + "voices-v1.0.bin")
parts = [p.split(":") for p in spec.split(",")]
style = sum(k.get_voice_style(n) * float(w) for n, w in parts)
lang = "en-gb" if parts[0][0].startswith("b") else "en-us"
segs = json.load(open("public/kuwait_vo.json"))
SR, LEN = 24000, 59.81
buf = np.zeros(int(LEN * SR), np.float32)
def tempo(a, r):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={r:.4f}", "-f", "f32le", "-"], input=a.tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)
for i, s in enumerate(segs):
    a, _ = k.create(s["text"], voice=style, speed=speed, lang=lang)
    a = a.astype(np.float32)
    idx = np.where(np.abs(a) > 0.01)[0]
    a = a[max(0, idx[0] - 240): idx[-1] + 480]
    slot = (segs[i + 1]["t"] if i + 1 < len(segs) else LEN - 0.9) - s["t"] - 0.1
    r = len(a) / SR / slot
    if r > 1: a = tempo(a, r)
    print(f'{s["t"]:6.2f}  {len(a)/SR:5.2f}/{slot:5.2f}s  x{max(r,1):.2f}  {s["text"]}')
    i0 = int(s["t"] * SR); buf[i0:i0 + len(a)] += a[: len(buf) - i0]
tmp = out + ".raw.wav"
sf.write(tmp, buf / np.abs(buf).max() * 0.9, SR)
chain = ("highpass=f=85,equalizer=f=220:t=q:w=1:g=-2,equalizer=f=3000:t=q:w=1.2:g=4,equalizer=f=6500:t=q:w=1:g=1.5,"
         "acompressor=threshold=-20dB:ratio=4:attack=5:release=80:makeup=4,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=48000")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", chain, out], check=True)
import os
os.remove(tmp)
print("written", out)

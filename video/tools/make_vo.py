# Generates the KuwaitFilm narration with Kokoro TTS (pip install kokoro-onnx soundfile; model files from
# github.com/thewh1teagle/kokoro-onnx releases, model-files-v1.0). Each clause is synthesised alone and joined with
# set pauses, so <out>.json holds the exact start time of every clause: the cut list in KuwaitFilm.tsx comes from it.
# usage: python3 -I tools/make_vo.py bm_lewis 1.0 public/kuwait_vo <kokoro_dir>
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
K = (sys.argv[4] if len(sys.argv) > 4 else "kokoro").rstrip("/") + "/"  # holds kokoro-v1.0.onnx, voices-v1.0.bin
voice, speed, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
lines = [
 ("On August 2nd, 1990, Iraq invaded its tiny neighbour, Kuwait,", 0.12),
 ("and overran it in about two days.", 0.45),
 ("So why did it do it?", 0.75),
 ("Start with money.", 0.35),
 ("Iraq had just spent eight years at war with Iran,", 0.12),
 ("and came out of it buried in debt,", 0.08),
 ("billions of it owed to Kuwait.", 0.4),
 ("Saddam Hussein wanted that debt forgiven.", 0.25),
 ("Kuwait said no.", 0.65),
 ("Then came oil.", 0.3),
 ("Kuwait was pumping more than its OPEC quota,", 0.08),
 ("and the price of oil sank.", 0.3),
 ("Baghdad said every dollar off a barrel cost Iraq a billion a year.", 0.6),
 ("It also accused Kuwait of slant drilling into the Rumaila oil field,", 0.08),
 ("which straddles their border,", 0.08),
 ("and demanded compensation.", 0.6),
 ("Underneath it all was an old claim:", 0.2),
 ("that Kuwait had once been part of Basra province,", 0.08),
 ("split off by the British, leaving Iraq almost no coast.", 0.6),
 ("Last-minute talks in Jeddah went nowhere.", 0.35),
 ("Within two days, the tanks rolled south.", 0.0),
]
k = Kokoro(K+"kokoro-v1.0.onnx", K+"voices-v1.0.bin")
sr = 24000; lead = 0.4
buf = [np.zeros(int(lead*sr), np.float32)]; t = lead; segs = []
for text, gap in lines:
    a, sr = k.create(text, voice=voice, speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    a = a.astype(np.float32)
    # trim leading/trailing near-silence so start times are exact
    idx = np.where(np.abs(a) > 0.01)[0]
    a = a[max(0, idx[0]-240): idx[-1]+480]
    segs.append({"t": round(t, 3), "end": round(t + len(a)/sr, 3), "text": text})
    buf += [a, np.zeros(int(gap*sr), np.float32)]; t += len(a)/sr + gap
buf.append(np.zeros(int(1.2*sr), np.float32))
y = np.concatenate(buf); y = y / np.abs(y).max() * 0.89
sf.write(out + ".wav", y, sr)
json.dump(segs, open(out + ".json", "w"), indent=1)
print(voice, "total", round(len(y)/sr, 2))

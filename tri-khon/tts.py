"""Thu giọng: script.json -> audio/voice/<id>.wav (48 kHz mono), dùng VieNeu-TTS v3 Turbo trên CPU.
Mỗi câu thu nhiều lượt, chấm bằng PhoWhisper rồi giữ lượt rõ nhất.
Chạy: python tts.py [i n]   (chia việc cho n tiến trình)  |  python tts.py --only c5,k3"""
import json, sys, os, re, difflib, unicodedata, subprocess, numpy as np, soundfile as sf
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
os.makedirs("audio/voice", exist_ok=True)
S = json.load(open("script.json")); V = S["voices"]
lines = [l for s in S["scenes"] for l in s["lines"]]
if len(sys.argv) > 2 and sys.argv[1] == "--only":
    lines = [l for l in lines if l["id"] in sys.argv[2].split(",")]
elif len(sys.argv) > 2:
    lines = lines[int(sys.argv[1])::int(sys.argv[2])]
from vieneu import Vieneu
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
tts = Vieneu(); SR = 48000; TAKES = int(os.environ.get("TAKES", 4))
asr = WhisperModel(os.environ.get("ASR", "mad1999/pho-whisper-small-ct2"), device="cpu", compute_type="int8", cpu_threads=2)
norm = lambda t: re.sub(r"[^\w ]", "", unicodedata.normalize("NFC", t.lower())).split()
def score(path, text):
    x, _ = sf.read(path, dtype="float32")
    seg, _ = asr.transcribe(resample_poly(x, 1, 3).astype("float32"), language="vi", beam_size=2, without_timestamps=True)
    h = " ".join(s.text for s in seg); return difflib.SequenceMatcher(None, norm(text), norm(h)).ratio(), h
def trim(x, th=0.012, pad=0.04):
    w = 480; e = np.array([np.sqrt(np.mean(x[i:i+w]**2)) for i in range(0, len(x)-w, w)])
    k = np.where(e > th)[0]; p = int(pad*SR)
    return x[max(0, k[0]*w-p): min(len(x), (k[-1]+1)*w+p*2)]
for l in lines:
    v = V[l["sp"]]; out = f"audio/voice/{l['id']}.wav"; best = (-1, "")
    ratio = 2 ** (v["pitch"] / 12)
    for k in range(TAKES):
        x = np.asarray(tts.infer(l["text"], voice=v["voice"], temperature=[.8, .7, .9, .6, .8, .75][k % 6]), dtype=np.float32).squeeze()
        raw, tk = out + ".raw.wav", out + ".take.wav"
        sf.write(raw, trim(x), SR)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af",
            f"rubberband=pitch={ratio}:tempo={v['tempo']}:pitchq=quality,loudnorm=I=-17:TP=-2:LRA=7,aresample=48000", "-ac", "1", tk], check=True)
        r = score(tk, l["text"])
        if r[0] > best[0] + .001: best = r; os.replace(tk, out)
        else: os.remove(tk)
        os.remove(raw)
        if best[0] >= .97: break
    print(f"{l['id']:4} {best[0]:.2f} {sf.info(out).duration:5.2f}s", "" if best[0] > .93 else f"| {l['text']} => {best[1]}", flush=True)

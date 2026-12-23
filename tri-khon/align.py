"""Nghe lại giọng đọc bằng Whisper: chấm độ rõ từng câu và lấy mốc thời gian từng từ -> audio/align.json"""
import json, sys, os, re, unicodedata, difflib, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
os.chdir(os.path.dirname(os.path.abspath(__file__)))
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
# python align.py [i n]: chia việc cho n tiến trình, mỗi tiến trình ghi audio/align.<i>.json
part, parts = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, 1); A = {}
n = lambda t: re.sub(r"[^\w]", "", unicodedata.normalize("NFC", t.lower()))
for l in [l for s in json.load(open("script.json"))["scenes"] for l in s["lines"]][part::parts]:
    x, sr = sf.read(f"audio/voice/{l['id']}.wav", dtype="float32"); dur = len(x) / sr
    seg, _ = m.transcribe(resample_poly(x, 1, 3).astype("float32"), language="vi", beam_size=3, word_timestamps=True, temperature=0, max_new_tokens=90, condition_on_previous_text=False)
    hw = [w for s in seg for w in s.words]; W = l["text"].split()
    a, b = [n(w) for w in W], [n(w.word) for w in hw]; sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    st = [None] * len(W)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): st[blk.a + k] = float(hw[blk.b + k].start)
    st[0] = 0.0; pts = [(i, s) for i, s in enumerate(st) if s is not None] + [(len(W), dur - .08)]
    for (i, s), (j, e) in zip(pts, pts[1:]):
        for k in range(i + 1, j): st[k] = s + (e - s) * (k - i) / (j - i)
    for i in range(1, len(st)): st[i] = max(st[i], st[i - 1] + .03)
    A[l["id"]] = [round(s, 3) for s in st]; r = sm.ratio()
    print(f"{l['id']:4} {r:.2f}", "" if r > .93 else f"| {l['text']}  =>  {' '.join(w.word.strip() for w in hw)}", flush=True)
json.dump(A, open(f"audio/align.{part}.json", "w"))

"""Transcribe the voices back and print phonetic mismatches."""
import os, sys; EP = os.environ.get("EP") or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, EP)   # episode folder
import os, sys, difflib, re, pyopenjtalk
from faster_whisper import WhisperModel
from story import SHOTS
work, part, parts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); only=set(sys.argv[4:])
m = WhisperModel(f"{work}/models/wh", device="cpu", compute_type="int8", cpu_threads=1)
import soundfile as sf
from scipy.signal import resample_poly
load = lambda p: resample_poly(sf.read(p, dtype="float32")[0], 160, 441)
kana = lambda s: re.sub(r"[^ァ-ヴ]", "", pyopenjtalk.g2p(s, kana=True))
L = [(f"{s}_{i}", l) for s,_,_,ls in SHOTS for i,l in enumerate(ls)]
if only: L=[x for x in L if x[0] in only]
for lid,(who,ja,vi,o) in L[part::parts]:
    seg,_ = m.transcribe(load(f"{work}/{os.environ.get("OUT","voice")}/{lid}.wav"), language="ja", beam_size=3)
    t = "".join(s.text for s in seg)
    r = difflib.SequenceMatcher(None, kana(o.get("say", ja)), kana(t)).ratio()
    print(f"{r:.2f} {lid} {who} | {ja} | {t}", flush=True)

"""Synthesize every line of story.py.  usage: tts.py <work_dir> <model,model,...> [line_id ...]"""
import os, sys; EP = os.environ.get("EP") or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, EP)   # episode folder
import sys, os, json, zlib
import numpy as np, torch
if not hasattr(torch.jit, "script"):          # newest torch dropped TorchScript
    torch.jit.script = lambda f=None, *a, **k: f
import soundfile as sf
import pyopenjtalk
_rf = pyopenjtalk.run_frontend
def _run_frontend(*a, **k):                   # pyopenjtalk-plus reports "！" where SBV2 expects "、"
    r = _rf(*a, **k)
    for p in r:
        if p["pron"] == "！": p["pron"] = "、"
    return r
pyopenjtalk.run_frontend = _run_frontend
from scipy.signal import resample_poly
from fractions import Fraction
from style_bert_vits2.nlp import bert_models
from style_bert_vits2.constants import Languages
from style_bert_vits2.tts_model import TTSModel
from story import SHOTS, CAST

work = sys.argv[1]; torch.set_num_threads(int(os.environ.get("THREADS", "2")))
bert_models.load_model(Languages.JP, f"{work}/models/bert")
bert_models.load_tokenizer(Languages.JP, f"{work}/models/bert")
cache = {}
def synth(lid, who, ja, o, seed=0):
    _, m, style, w, length, semi = CAST[who]
    if m not in cache:
        d = f"{work}/models/{m}"
        cache[m] = TTSModel(model_path=__import__("pathlib").Path(f"{d}/m.safetensors"),
            config_path=__import__("pathlib").Path(f"{d}/config.json"),
            style_vec_path=__import__("pathlib").Path(f"{d}/style_vectors.npy"), device="cpu")
    st, sw = o.get("st", style), o.get("sw", w)
    if st not in cache[m].style2id: st, sw = "Neutral", w      # not every model has every mood
    # raise pitch AND formants together by resampling; pre-stretch so tempo is unchanged
    k = 2 ** (semi / 12)
    np.random.seed(0); torch.manual_seed(o.get("seed", zlib.crc32(lid.encode()) % 1000) + seed * 1000)
    sr, a = cache[m].infer(o.get("say", ja), language=Languages.JP, speaker_id=0,
        style=st, style_weight=sw,
        length=length * k / o.get("sp", 1.0), noise=.6, noise_w=.7, sdp_ratio=.2,
        split_interval=.35, line_split=False)
    a = a.astype(np.float32); a /= max(1e-6, np.abs(a).max())
    fr = Fraction(1 / k).limit_denominator(60)
    if semi: a = resample_poly(a, fr.numerator, fr.denominator)
    # trim silence
    env = np.abs(a) > .012; idx = np.where(env)[0]
    a = a[max(0, idx[0] - sr // 50): idx[-1] + sr // 12]
    rms = np.sqrt((a[np.abs(a) > .03] ** 2).mean()); a = a * (.13 / rms)
    pk = np.abs(a).max();  a = np.tanh(a) if pk > .9 else a
    return a, sr
if __name__ == "__main__":
    models, only = sys.argv[2].split(","), set(sys.argv[3:])
    OUT = f"{work}/" + os.environ.get("OUT", "voice"); SEED = int(os.environ.get("SEED", "0")); os.makedirs(OUT, exist_ok=True)
    for sid, _, _, lines in SHOTS:
        for i, (who, ja, vi, o) in enumerate(lines):
            lid = f"{sid}_{i}"
            if CAST[who][1] not in models or (only and lid not in only) or (os.environ.get("SKIP") and os.path.exists(f"{OUT}/{lid}.wav")): continue
            a, sr = synth(lid, who, ja, o, SEED); sf.write(f"{OUT}/{lid}.wav", a, sr)
            print(lid, who, round(len(a) / sr, 2), flush=True)

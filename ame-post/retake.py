"""retake.py <work> <part> <parts> [line_id ...] : re-record weak lines seed by seed until Whisper reads them back cleanly; the best take goes to voice/.
Weak = below THR in asr*.log (default .91). A line stops at GOOD (.97) or after SEEDS tries (6)."""
import os, sys, re, glob, shutil, difflib
import tts; from tts import synth, SHOTS, work, sf, resample_poly
import pyopenjtalk; from faster_whisper import WhisperModel
part, parts = int(sys.argv[2]), int(sys.argv[3]); only = sys.argv[4:]; E = lambda k, d: float(os.environ.get(k, d)); THR, GOOD, N, BASE = E("THR", .91), E("GOOD", .97), int(E("SEEDS", 6)), int(E("BASE", 1))
kana = lambda s: re.sub(r"[^ァ-ヴ]", "", pyopenjtalk.g2p(s, kana=True)); m = WhisperModel(f"{work}/models/wh", device="cpu", compute_type="int8", cpu_threads=1)
old = {}
for f in glob.glob(f"{work}/asr?.log"):
    for l in open(f):
        if q := re.match(r"([\d.]+) (\w+) ", l): old[q[2]] = float(q[1])
L = [(f"{s}_{i}", l) for s, _, _, ls in SHOTS for i, l in enumerate(ls)]; L = [x for x in L if (x[0] in only if only else old.get(x[0], 0) < THR)]
L.sort(key=lambda x: tts.CAST[x[1][0]][1]); n = -(-len(L) // parts); os.makedirs(f"{work}/voice0", exist_ok=True)
for lid, (who, ja, vi, o) in L[part * n:(part + 1) * n]:
    best = (old.get(lid, 0), None, "")
    for seed in range(BASE, BASE + N):
        a, sr = synth(lid, who, ja, o, seed); p = f"{work}/voice0/try{part}.wav"; sf.write(p, a, sr)
        t = "".join(s.text for s in m.transcribe(resample_poly(sf.read(p, dtype="float32")[0], 160, 441), language="ja", beam_size=3)[0]); r = difflib.SequenceMatcher(None, kana(o.get("say", ja)), kana(t)).ratio()
        if r > best[0] + .02:
            best = (r, seed, t)
            if not os.path.exists(f"{work}/voice0/{lid}.wav"): shutil.copy(f"{work}/voice/{lid}.wav", f"{work}/voice0/{lid}.wav")
            shutil.copy(p, f"{work}/voice/{lid}.wav")
        if r >= GOOD: break
    print(f"{old.get(lid, 0):.2f}->{best[0]:.2f} {lid} {who} seed {best[1]} | {ja} | {best[2]}", flush=True)

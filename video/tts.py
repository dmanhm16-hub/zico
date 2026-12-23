"""python tts.py <voice.onnx> <outdir>  -> one wav per script line"""
import json,sys,wave,os
from concurrent.futures import ThreadPoolExecutor
from piper import PiperVoice, SynthesisConfig
v=PiperVoice.load(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True)
cfg=SynthesisConfig(length_scale=1.18,noise_scale=0.6,noise_w_scale=0.7)
def one(a):
    i,l=a
    with wave.open(f"{out}/{i:02d}.wav","wb") as w: v.synthesize_wav(l["t"],w,syn_config=cfg)
with ThreadPoolExecutor(3) as p: list(p.map(one,enumerate(json.load(open("script.json")))))

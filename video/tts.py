"""python tts.py <voice name> <outdir>  -> one wav per script line (VieNeu-TTS v3 Turbo, Apache 2.0)"""
import json,sys,os,numpy as np,soundfile as sf
from vieneu import Vieneu
voice,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True); tts=Vieneu()
for i,l in enumerate(json.load(open("script.json"))):
    sf.write(f"{out}/{i:02d}.wav",np.asarray(tts.infer(l["t"],voice=voice)).squeeze(),48000,subtype="PCM_16")

"""tts_jobs.py jobs.json shard nshards voice : synthesise [text, path] jobs (VieNeu env)"""
import json,sys,numpy as np,soundfile as sf
from vieneu import Vieneu
t=Vieneu()
for x,p in json.load(open(sys.argv[1]))[int(sys.argv[2])::int(sys.argv[3])]: sf.write(p,np.asarray(t.infer(x,voice=sys.argv[4])).squeeze(),48000,subtype="PCM_16")

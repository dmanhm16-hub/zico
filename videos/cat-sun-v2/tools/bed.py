"""The attached track -> a bed as long as the film. usage: bed.py <words.json> <track> <out.wav>
The track is 60 s, so it steps back by whole musical phrases; each step is hidden in a silence before a twist."""
import sys, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
D = json.load(open(sys.argv[1])); S = {s['id']: s for s in D['segs']}; SR = 48000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[2], '-ar', str(SR), '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
L = x.shape[0] / SR; N = int(D['duration'] * SR); PH = 8.59                       # one phrase
cuts = [(S['swiped']['e'] + S['missed']['s']) / 2, (S['house']['e'] + S['fire']['s']) / 2]; pos, t, out = 0., 0., []
for c in cuts + [D['duration']]:
    out.append(x[int(pos * SR):int((pos + c - t) * SR)]); print(f'{t:.1f}-{c:.1f}s <- track {pos:.1f}-{pos + c - t:.1f}'); assert pos + c - t <= L; pos += c - t; t = c
    rest = D['duration'] - c; back = 0
    while pos - back * PH > PH and (pos - back * PH + rest > L) and back < 3: back += 1
    pos -= back * PH
    if rest > .01: f = int(.02 * SR); out[-1] = out[-1].copy(); out[-1][-f:] *= np.linspace(1, 0, f)[:, None]
y = np.concatenate(out)[:N]; y = np.pad(y, ((0, N - len(y)), (0, 0)))
band = sosfiltfilt(butter(1, [1100, 3200], 'band', fs=SR, output='sos'), y, axis=0); y = y - .4 * band        # room for the voice
low = sosfiltfilt(butter(2, 900, 'low', fs=SR, output='sos'), y, axis=0); t = np.arange(N) / SR              # muffled while the town is frozen
k = np.clip((t - S['nomorning']['s']) / .3, 0, 1) * np.clip((S['thread']['s'] - t) / .5, 0, 1); y = y * (1 - k[:, None]) + low * k[:, None]
sf.write(sys.argv[3], y, SR)

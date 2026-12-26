"""The attached track -> a bed as long as the film. usage: bed.py <words.json> <track> <out.wav>
The track is 60 s, so it steps back by whole musical phrases; each step is hidden in a silence before a twist."""
import sys, json, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
D = json.load(open(sys.argv[1])); S = {s['id']: s for s in D['segs']}; SR = 48000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[2], '-ar', str(SR), '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(float)
L = x.shape[0] / SR; N = int(D['duration'] * SR); PH = 8.59                       # one phrase
cuts = [(S['fell']['e'] + S['bonk']['s']) / 2]; pos, t, out = 0., 0., []
for c in cuts + [D['duration']]:
    out.append(x[int(pos * SR):int((pos + c - t) * SR)]); print(f'{t:.1f}-{c:.1f}s <- track {pos:.1f}-{pos + c - t:.1f}'); assert pos + c - t <= L; pos += c - t; t = c
    rest = D['duration'] - c; back = 0
    while pos - back * PH > PH and (pos - back * PH + rest > L) and back < 3: back += 1
    pos -= back * PH
    if rest > .01: f = int(.02 * SR); out[-1] = out[-1].copy(); out[-1][-f:] *= np.linspace(1, 0, f)[:, None]
y = np.concatenate(out)[:N]; y = np.pad(y, ((0, N - len(y)), (0, 0)))
band = sosfiltfilt(butter(1, [1100, 3200], 'band', fs=SR, output='sos'), y, axis=0); y = y - .4 * band        # room for the voice
low = sosfiltfilt(butter(2, 700, 'low', fs=SR, output='sos'), y, axis=0); t = np.arange(N) / SR              # muffled in the dark, and while everybody holds their breath
at = lambda i, w, k=0: [q for q, x in D['words'] if S[i]['s'] - .002 <= q <= S[i]['e'] and x.lower().strip('.,?!') == w][k]
for a, b in ((at('school', 'bolt'), at('school', 'school')), (S['clock']['s'], S['wentup']['s']), (at('tied', 'was'), S['grab']['s']), (S['snap']['s'], at('snap', 'snap')), (at('glass', 'behind'), S['girl']['s']), (S['knock']['s'], at('knock', 'waved')), (S['andyou']['s'], S['loop']['s'])):
    k = (np.clip((t - a) / .15, 0, 1) * np.clip((b - t) / .1, 0, 1))[:, None]; y = y * (1 - k) + low * k
sf.write(sys.argv[3], y, SR)

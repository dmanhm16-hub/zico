"""Kokoro TTS -> assets/audio/vo.wav + words.json (word-level timing via faster-whisper).
usage: voice.py <model.onnx> <voices.npz> <project dir> [voice]"""
import sys, json, re, difflib
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
model, voices, proj = sys.argv[1:4]; voice = sys.argv[4] if len(sys.argv) > 4 else 'am_puck'
lines = json.load(open(f'{proj}/tools/script.json'))
k = Kokoro(model, voices); SR = 24000
wm = WhisperModel('base.en', device='cpu', compute_type='int8', cpu_threads=4)
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
out, t, words, segs, heard = [np.zeros(int(.12*SR), np.float32)], .12, [], [], []
for L in lines:
    a, _ = k.create(L['t'], voice=voice, speed=L['sp'], lang='en-us', trim=True)
    a = np.asarray(a, np.float32).ravel()
    env = np.convolve(np.abs(a), np.ones(240)/240, 'same'); on = np.where(env > .008)[0]
    a = a[max(0, on[0]-240): min(len(a), on[-1]+1200)]
    f = np.linspace(0, 1, 120); a[:120] *= f; a[-480:] *= np.linspace(1, 0, 480)
    a *= 0.085/np.sqrt((a[np.abs(a) > .01]**2).mean())
    d = len(a)/SR
    ss, _ = wm.transcribe(resample_poly(a, 2, 3).astype(np.float32), word_timestamps=True, beam_size=5)
    hw = [w for s in ss for w in s.words]; heard.append((L['t'], ''.join(w.word for w in hw).strip()))
    sw = L['t'].split(); st = [None]*len(sw)
    sm = difflib.SequenceMatcher(a=[norm(x) for x in sw], b=[norm(w.word) for w in hw])
    for i, j, n in sm.get_matching_blocks():
        for q in range(n): st[i+q] = hw[j+q].start
    st[0] = 0.0
    ln = [max(2, len(norm(x))) for x in sw]
    i = 0
    while i < len(sw):                      # interpolate anything whisper heard differently
        if st[i] is None:
            j = i
            while j < len(sw) and st[j] is None: j += 1
            t0, t1 = st[i-1], (st[j] if j < len(sw) else d); tot = sum(ln[i-1:j]); acc = 0
            for q in range(i, j): acc += ln[q-1]; st[q] = t0+(t1-t0)*acc/tot
            i = j
        else: i += 1
    for q in range(1, len(st)): st[q] = max(st[q], st[q-1]+.06)
    for w, s in zip(sw, st): words.append([round(t+s, 3), w.strip('"')])
    segs.append(dict(id=L['id'], s=round(t, 3), e=round(t+d, 3), text=L['t']))
    out += [a, np.zeros(int(L['gap']*SR), np.float32)]; t += d+L['gap']
v = np.concatenate(out); sf.write(f'{proj}/assets/audio/vo.wav', v, SR)
json.dump(dict(duration=round(len(v)/SR, 3), segs=segs, words=words), open(f'{proj}/assets/audio/words.json', 'w'), indent=0)
n = len(words); print('dur', len(v)/SR, 'words', n, 'wpm', n/(len(v)/SR)*60)
for a, b in heard: print('OK ' if norm(a) == norm(b) else '?? ', a, '|', b)
for s in segs: print(s['id'], s['s'], s['e'])

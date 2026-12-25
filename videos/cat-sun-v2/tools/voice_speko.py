"""Speko takes (assets/audio/speko-aiden/act1..6.flac) -> vo.wav + words.json + words.js.
Voice: Speko, alibaba qwen3-tts-flash, "Aiden", one take per act, pitched up to a boy's register,
with sudden high pitch bursts on the PUNCH words.
usage: voice_speko.py <project dir> [tempo]"""
import sys, os, json, re, difflib
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
from pedalboard import time_stretch, Pedalboard, HighpassFilter, HighShelfFilter, Compressor
from scipy.signal import resample_poly
P = sys.argv[1]; TEMPO = float(sys.argv[2]) if len(sys.argv) > 2 else 1.6; SR = 24000; BASE = 4.3       # semitones
ACTS = ['hook', 'nico', 'gran', 'ready', 'pointed', 'town']
# line: {word: strength}; 5 or more is a twist (flash, speed lines, music stop). Strength sets how high the voice jumps.
HIGH = lambda h: 210 + 38 * h                             # Hz: 3 -> 324, 4 -> 362, 5 -> 400, 6 -> 438
PUNCH = dict(hook={'sun': 3}, swipe2={'night': 2}, never={'never': 4}, blink={'tuesday': 4.5}, weekend={'nobody': 4}, fiftytwo={'fiftytwo': 5}, nowinter={'never': 4},
    smaller={'smaller': 4}, friday={'orange': 4}, wiggle={'butt': 4.5}, missed={'missed': 5}, froze={'everyone': 3}, pointed={'something': 3}, thread={'warm': 3}, house={'grandmas': 4},
    yarn={'yarn': 5}, howold={'old': 4, 'grandma': 5}, town={'whole': 3}, wears={'sun': 5}, tuesday={'finally': 4}, first={'very': 4}, back={'back': 6})
SLOW = dict(missed=.74, back=.85, told=.9)                # lines that need a beat more to land
L = json.load(open(f'{P}/tools/script.json')); ids = [l['id'] for l in L]; cut = [ids.index(a) for a in ACTS] + [len(L)]
wm = WhisperModel('base.en', device='cpu', compute_type='int8', cpu_threads=4)
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
NUM = {'300': ['300'], '40': ['40']}
quiet = lambda y: np.convolve(np.abs(y), np.ones(480) / 480, 'same')
runs_of = lambda q: (lambda e: list(zip(e[::2], e[1::2])))(np.flatnonzero(np.diff(np.r_[0, q.astype(int), 0])))
fx = Pedalboard([HighpassFilter(90), HighShelfFilter(2500, 9, .7), Compressor(-22, 2.2, 4, 90)])
def pitch(y):
    o, N = [], int(.045 * SR)
    for i in range(0, len(y) - N, 160):
        w = y[i:i + N]
        if np.sqrt((w ** 2).mean()) < .03: continue
        w = (w - w.mean()) * np.hanning(N); c = np.fft.irfft(np.abs(np.fft.rfft(w, 2 * N)) ** 2)[:N]; lo, hi = SR // 420, SR // 85; k = lo + c[lo:hi].argmax()
        if c[k] / c[0] > .5: o.append(SR / k)
    return np.percentile(o, 75) if o else 180.
def hear(x):
    hw = []
    for s in wm.transcribe(resample_poly(x, 2, 3).astype(np.float32), word_timestamps=True, beam_size=5)[0]:
        for w in s.words:
            n = {'forty': '40', '52': 'fiftytwo'}.get(norm(w.word), norm(w.word))
            if n in ('hundred', '100') and hw and hw[-1][0] in ('three', '3'): hw[-1] = ['300', hw[-1][1], w.end]
            elif n == 'two' and hw and hw[-1][0] == 'fifty': hw[-1] = ['fiftytwo', hw[-1][1], w.end]
            elif n: hw.append([n, w.start, w.end])
    return hw
def load(f):
    x, r = sf.read(f); x = x.mean(1) if x.ndim > 1 else x; assert r == SR
    return x * (.085 / np.sqrt((x[np.abs(x) > .01] ** 2).mean()))
out, t, words, segs, punch = [np.zeros(int(.1 * SR))], .1, [], [], []
for a in range(6):
    x = load(f'{P}/assets/audio/speko-aiden/act{a + 1}.flac'); env = quiet(x); hw = hear(x)
    lines = L[cut[a]:cut[a + 1]]; sw = [(i, norm(w)) for i, l in enumerate(lines) for w in l['t'].split()]
    st = [None] * len(sw); en = [None] * len(sw)
    for i, j, n in difflib.SequenceMatcher(a=[w for _, w in sw], b=[h[0] for h in hw], autojunk=False).get_matching_blocks():
        for q in range(n): st[i + q], en[i + q] = hw[j + q][1:]
    print(f'act{a + 1}', f'{len(x) / SR:.1f}s', 'missed:', [sw[i][1] for i in range(len(sw)) if st[i] is None], '| extra:', [h[0] for h in hw if h[0] not in {w for _, w in sw}])
    b = [0.]
    for i in range(1, len(lines)):
        k = next(n for n, w in enumerate(sw) if w[0] == i); lo = next((en[n] for n in range(k - 1, -1, -1) if en[n]), 0) - .45; hi = next(st[n] for n in range(k, len(sw)) if st[n] is not None) + .45; mid = (lo + hi) / 2
        for th in (.006, .01, .016, .025, .04):            # quietest stretch around the line change; some takes breathe through it
            c = [(min(z - s, .5) - .8 * abs((s + z) / 2 - mid), (s + z) / 2) for s, z in ((s / SR, z / SR) for s, z in runs_of(env < th) if z - s > .05 * SR) if z > lo and s < hi and (s + z) / 2 > b[-1]]
            if c: break
        assert c, (lines[i]['t'], lo, hi); b.append(max(c)[1])
        if th > .01: print('   soft break before:', lines[i]['t'], th, round(max(c)[0], 2))
    b.append(len(x) / SR)
    for i, l in enumerate(lines):
        i0, i1 = int(b[i] * SR), int(b[i + 1] * SR); on = np.flatnonzero(env[i0:i1] > .008); o0 = i0 + max(0, on[0] - 240); y = x[o0:min(i1, i0 + on[-1] + 900)].copy(); d = len(y) / SR
        idx = [n for n, w in enumerate(sw) if w[0] == i]; tx = l['t'].split(); s = [None if st[n] is None else min(max(st[n] - o0 / SR, 0), d - .05) for n in idx]; s[0] = 0.
        alt = f"{P}/assets/audio/speko-aiden/line-{l['id']}.flac"
        if os.path.exists(alt):                            # a retake of one line
            y = load(alt); on = np.flatnonzero(quiet(y) > .008); h2 = hear(y); s = [None] * len(tx); f0 = max(0, on[0] - 240); y = y[f0:on[-1] + 900]; d = len(y) / SR
            for i2, j2, n2 in difflib.SequenceMatcher(a=[norm(w) for w in tx], b=[q[0] for q in h2], autojunk=False).get_matching_blocks():
                for q in range(n2): s[i2 + q] = min(max(h2[j2 + q][1] - f0 / SR, 0), d - .05)
            s[0] = 0.; print('   retake', l['id'], [q[0] for q in h2])
        ln = [max(2, len(norm(w))) for w in tx]; k = 0
        while k < len(s):                                  # guess any word whisper heard differently
            if s[k] is None:
                j = k
                while j < len(s) and s[j] is None: j += 1
                t0, t1 = s[k - 1], (s[j] if j < len(s) else d); tot = sum(ln[k - 1:j]); acc = 0
                for g in range(k, j): acc += ln[g - 1]; s[g] = t0 + (t1 - t0) * acc / tot
                k = j
            else: k += 1
        for z0, z1 in runs_of(quiet(y) < .006)[::-1]:      # comma pauses down to .13 s
            ex = (z1 - z0) - int(.13 * SR)
            if ex > 0 and z0 > .1 * SR and z1 < len(y) - .06 * SR:
                m = z0 + int(.065 * SR); y = np.r_[y[:m], y[m + ex:]]; s = [v - ex / SR if v * SR >= m + ex else min(v, m / SR) for v in s]
        for g in range(1, len(s)): s[g] = max(s[g], s[g - 1] + .06)
        n = len(y); tt = np.arange(n) / SR; rate = np.full(n, TEMPO * float(np.clip((n / SR) / (.062 * len(norm(l['t'])) + .1), .72, 1.35)) ** .7 * SLOW.get(l['id'], 1)); semi = np.zeros(n); gain = np.ones(n); hit = PUNCH.get(l['id'], {}); ps = []
        for g, w in enumerate(tx):
            if norm(w) in hit and not any(q[0] == norm(w) for q in ps):
                p0, p1 = s[g], s[g + 1] if g + 1 < len(s) else n / SR; h = hit[norm(w)]; e = np.clip((tt - p0 + .04) / .07, 0, 1) * np.clip((p1 + .02 - tt) / .1, 0, 1)
                up = float(np.clip(12 * np.log2(HIGH(h) / pitch(y[int(p0 * SR):int(p1 * SR)])) - BASE, 2.5, 12)); semi += up * e; gain *= 10 ** (3.2 * e / 20); rate *= 1 - .26 * e; ps.append((norm(w), g, h))
        y = (y * gain).astype(np.float32)                  # jumps first, with the vowel shapes kept so the word stays clear; then the whole line up to a boy's voice
        if ps: q = time_stretch(y, SR, stretch_factor=np.ones(n), pitch_shift_in_semitones=semi, high_quality=True, preserve_formants=True)[0]; y = np.pad(q, (0, max(0, n - len(q))))[:n].astype(np.float32)
        z = time_stretch(y, SR, stretch_factor=rate, pitch_shift_in_semitones=np.full(n, BASE), high_quality=True, use_time_domain_smoothing=True, preserve_formants=False)[0]
        warp = np.r_[0, np.cumsum(1 / rate)] / SR; warp *= len(z) / SR / warp[-1]; s = [float(warp[min(n, int(v * SR))]) for v in s]
        z = fx(z.astype(np.float32), SR).astype(float); z *= .1 / np.sqrt((z[np.abs(z) > .01] ** 2).mean()) * (1.12 if ps else 1); z[:100] *= np.linspace(0, 1, 100); z[-360:] *= np.linspace(1, 0, 360); d = len(z) / SR
        words += [[round(t + v, 3), w.strip('"')] for v, w in zip(s, tx)]; punch += [[round(t + s[g], 3), h, l['id'], w] for w, g, h in ps]
        segs.append(dict(id=l['id'], s=round(t, 3), e=round(t + d, 3), text=l['t'])); out += [z, np.zeros(int(l['gap'] * SR))]; t += d + l['gap']
v = np.concatenate(out); v *= .97 / max(.97, np.abs(v).max()); D = dict(duration=round(len(v) / SR, 3), segs=segs, words=words, punch=punch); sf.write(f'{P}/assets/audio/vo.wav', v, SR)
json.dump(D, open(f'{P}/assets/audio/words.json', 'w'), indent=0); open(f'{P}/words.js', 'w').write('// generated by tools/voice_speko.py\nexport default ' + json.dumps(D) + ';\n')
print('dur', D['duration'], 'wpm', round(len(words) / D['duration'] * 60), 'punches', len(punch)); print(' '.join(f"{s['id']}:{s['e'] - s['s']:.2f}" for s in segs))

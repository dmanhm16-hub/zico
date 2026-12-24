"""Chọn bản thu rõ nhất (chấm bằng nhận dạng giọng nói), cắt lặng, đổi cao độ theo nhân vật, chuẩn hóa âm lượng.
python post.py <en|vi> chon <phần i> <tổng phần>   -> $WORK/pick/<lang>.<i>.json
python post.py <en|vi> xuly                        -> $WORK/voice/<lang>/*.wav + $WORK/voice/<lang>.json"""
import json, os, sys, glob, re, subprocess, unicodedata
import numpy as np, soundfile as sf
from math import gcd
from difflib import SequenceMatcher
from scipy.signal import resample_poly
here = os.path.dirname(os.path.abspath(__file__)); W = os.environ['WORK']; PROJ = os.environ.get('PROJ', here); lang, mode = sys.argv[1:3]
S = json.load(open(f'{PROJ}/script.json')); V = json.load(open(f'{PROJ}/voices.json'))[lang]
L = [(f"{s['id']}.{l['id']}", l['who'], l.get('say_' + lang, l[lang])) for s in S['scenes'] for l in s['lines']]
norm = lambda t: re.sub(r'[^\w ]', '', unicodedata.normalize('NFC', t.lower())).strip()
def load(f):
    x, sr = sf.read(f, dtype='float32'); return (x if x.ndim == 1 else x.mean(1)), sr
if mode == 'chon':
    from faster_whisper import WhisperModel
    i, n = int(sys.argv[3]), int(sys.argv[4]); m = WhisperModel(f'{W}/models/whisper', device='cpu', compute_type='int8', cpu_threads=1); R = {}; old = {}
    for f in sorted(glob.glob(f'{W}/pick/{lang}.*.json')): old.update(json.load(open(f)))
    for key, who, t in L[i::n]:
        if key in old and old[key].get('t') == t and not os.environ.get('LAI'): R[key] = old[key]; continue  # câu không đổi
        c = []
        for f in sorted(glob.glob(f'{W}/raw/{lang}/{key}.?.wav')):
            x, sr = load(f); g = gcd(16000, sr); s, _ = m.transcribe(resample_poly(x, 16000 // g, sr // g).astype('float32'), language=lang, beam_size=1); h = ' '.join(k.text for k in s)
            c.append((round(SequenceMatcher(None, norm(t), norm(h)).ratio(), 3), f, h.strip(), len(x) / sr))
        c.sort(key=lambda a: -a[0]); R[key] = {'t': t, 'c': c}
    os.makedirs(f'{W}/pick', exist_ok=True); json.dump(R, open(f'{W}/pick/{lang}.{i}.new', 'w'), ensure_ascii=False)
else:
    new = glob.glob(f'{W}/pick/{lang}.*.new')
    if new:
        for f in glob.glob(f'{W}/pick/{lang}.*.json'): os.remove(f)
        for f in new: os.rename(f, f[:-3] + 'json')
    P = {}; [P.update(json.load(open(f))) for f in glob.glob(f'{W}/pick/{lang}.*.json')]
    d = f'{W}/voice/{lang}'; os.makedirs(d, exist_ok=True); M = {}
    for key, who, t in L:
        _, pitch, sp = V[who]; tempo = sp if lang == 'vi' else 1
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', P[key]['c'][0][1], '-af', f'highpass=f=70,rubberband=pitch={2 ** (pitch / 12):.4f}:tempo={tempo}:formant=shifted,aresample=48000', '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout
        x = np.frombuffer(raw, 'float32').copy(); e = np.sqrt(np.convolve(x * x, np.ones(960) / 960, 'same')); on = np.where(e > e.max() * .035)[0]
        x = x[max(0, on[0] - 1400):on[-1] + 3400]; e = np.sqrt(np.convolve(x * x, np.ones(960) / 960, 'same'))
        x *= .13 / np.sqrt(np.mean(x[e > e.max() * .1] ** 2)); x = np.tanh(x * 1.15) / 1.15
        f = 300; x[:f] *= np.linspace(0, 1, f); x[-1500:] *= np.linspace(1, 0, 1500); sf.write(f'{d}/{key}.wav', x, 48000)
        env = [float(np.sqrt(np.mean(x[k:k + 2000] ** 2))) for k in range(0, len(x), 2000)]; mx = np.percentile(env, 92)
        M[key] = {'dur': len(x) / 48000, 'env': [round(min(1, max(0, v / mx - .12)), 2) for v in env]}
    json.dump(M, open(f'{W}/voice/{lang}.json', 'w')); print(lang, len(M), 'câu', round(sum(v['dur'] for v in M.values()), 1), 'giây')

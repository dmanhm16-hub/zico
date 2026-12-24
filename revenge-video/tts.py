"""Thu thô: python tts.py <en|vi> <số lần thu> <phần i> <tổng phần>  ->  $WORK/raw/<lang>/<cảnh>.<câu>.<k>.wav"""
import json, os, sys
import soundfile as sf, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); W = os.environ['WORK']; PROJ = os.environ.get('PROJ', here)
lang, takes, i, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
V = json.load(open(f'{PROJ}/voices.json'))[lang]; S = json.load(open(f'{PROJ}/script.json'))
L = [(f"{s['id']}.{l['id']}", l['who'], l.get('say_' + lang, l[lang]), l.get('sp', 1)) for s in S['scenes'] for l in s['lines']][i::n]
only = set(os.environ.get('ONLY', '').split()); d = f'{W}/raw/{lang}'; os.makedirs(d, exist_ok=True)
if lang == 'en':
    from kokoro_onnx import Kokoro
    k = Kokoro(f'{W}/models/kokoro.onnx', f'{W}/models/voices.bin')
    gen = lambda who, t, a, sp: k.create(t, voice=V[who][0], speed=(V[who][2] + .03 * a) * sp, lang='en-gb' if V[who][0][0] == 'b' else 'en-us')
else:
    from vieneu import Vieneu
    m = Vieneu()
    gen = lambda who, t, a, sp: (np.asarray(m.infer(t, voice=V[who][0])).squeeze(), m.sample_rate)
for key, who, t, sp in L:
    if only and key not in only: continue
    side = f'{d}/{key}.txt'; tag = t if sp == 1 else f'{t} *{sp}'; same = os.path.exists(side) and open(side).read() == tag  # đổi lời thoại thì thu lại
    for a in range(takes):
        f = f'{d}/{key}.{a}.wav'
        if os.path.exists(f) and same and not only: continue
        x, sr = gen(who, t, a, sp); sf.write(f, x, sr); print(key, a, round(len(x) / sr, 2), flush=True)
    open(side, 'w').write(tag)

"""Original score -> MIDI -> FluidSynth stem. usage: music.py <words.json> <out.wav> <soundfont>"""
import sys, json, subprocess, os, random
import mido
W, OUT, SF = sys.argv[1:4]; D = json.load(open(W)); S = {s['id']: s for s in D['segs']}; random.seed(4)
ev = []; CH = dict(pizz=(0, 45), cel=(1, 8), mar=(2, 12), box=(3, 10), str=(4, 49), harp=(5, 46), bass=(6, 43), bsn=(7, 70), flute=(8, 73), horn=(10, 60), glock=(11, 9), spic=(12, 48), choir=(13, 52), trem=(14, 44), timp=(15, 47))
VOL = dict(pizz=112, cel=96, mar=92, box=104, str=74, harp=96, bass=104, bsn=84, flute=78, horn=72, glock=78, spic=84, choir=62, trem=64, timp=104)
def n(i, t, p, d, v=80):
    c = CH[i][0]; t += random.uniform(-.006, .006); ev.append((max(0, t), 1, c, p, max(1, min(127, int(v + random.uniform(-5, 5)))))); ev.append((max(0, t) + d, 0, c, p, 0))
def drum(t, p, v): ev.append((t, 1, 9, p, v)); ev.append((t + .1, 0, 9, p, 0))
CHD = {'C': (48, 64, 67, 72), 'Am': (45, 60, 64, 69), 'F': (41, 60, 65, 69), 'G': (43, 59, 62, 67), 'D7': (50, 60, 66, 69), 'Em': (40, 59, 64, 67), 'Fm': (41, 60, 65, 68), 'Dm': (38, 62, 65, 69), 'E': (40, 59, 64, 68), 'Ab': (44, 60, 63, 68), 'Bb': (46, 62, 65, 70), 'Eb': (39, 58, 63, 67)}
def groove(t0, t1, chords, bpb=4, spb=None, mel=None, full=False, v=1.0):
    beat = spb; t = t0; k = 0
    while t < t1 - .05:
        c = CHD[chords[(k // bpb) % len(chords)]]; b = k % bpb
        n('bass' if full else 'pizz', t, c[0] - (0 if full else 0) + (7 if b == 2 else 0), .3, 88 * v) if b in (0, 2) else [n('pizz', t, p, .2, 64 * v) for p in c[1:]]
        if b == 0: n('pizz', t, c[0], .3, 92 * v)
        n('mar', t + beat / 2, c[1 + k % 3], .2, 58 * v); drum(t + beat / 2, 82, int(38 * v))
        if b in (1, 3): drum(t, 76, int(34 * v))
        if full: n('glock', t, c[3] + 12, .3, 58 * v); [n('spic', t + q * beat / 2, p, .2, 62 * v) for q in (0, 1) for p in c[1:3]]
        t += beat; k += 1
    for (bt, p, d) in mel or []:
        tt = t0 + bt * beat
        if tt < t1 - .1: n('cel', tt, p, d * beat, 88 * v); n('flute' if full else 'glock', tt, p, d * beat * .8, (70 if full else 40) * v)
theme = [(0, 79, 1), (1, 76, .5), (1.5, 79, .5), (2, 84, 1), (3, 83, .5), (3.5, 79, .5), (4, 81, 1), (5, 77, .5), (5.5, 81, .5), (6, 84, 1.5), (8, 83, 1), (9, 79, .5), (9.5, 83, .5), (10, 86, 1), (11, 84, .5), (11.5, 83, .5), (12, 84, 1), (13, 79, 1), (14, 76, 2)]
theme2 = [(0, 76, .5), (.5, 77, .5), (1, 79, 1), (2, 81, .5), (2.5, 79, .5), (3, 76, 1), (4, 74, .5), (4.5, 76, .5), (5, 77, 1), (6, 81, 1), (7, 79, 1), (8, 76, .5), (8.5, 77, .5), (9, 79, 1), (10, 84, 1), (11, 81, 1), (12, 79, .5), (12.5, 77, .5), (13, 74, 1), (14, 72, 2)]
st = lambda k: S[k]['s']; en = lambda k: S[k]['e']; b = .43
sh = lambda mel, bars: [(x + bars * 4, p, d) for x, p, d in mel]
groove(.04, st('years') - .05, ['C', 'F', 'G', 'C'], 4, b, theme)
y = st('years')
for i, p in enumerate([53, 57, 60, 65, 69, 72, 77, 81]): n('harp', y + i * .055, p, 1.8, 74)
for p in (53, 60, 65, 69): n('choir', y, p, 1.3, 60)
for p in (55, 62, 67, 71): n('choir', y + 1.3, p, .9, 60)
for i, p in enumerate((81, 84, 86, 88)): n('cel', y + 1.1 + i * .24, p, .6, 80)
groove(st('never') - .06, st('blink') + .3, ['C', 'Am', 'F', 'G'], 4, b, theme[8:] and theme)
for i, p in enumerate((48, 47, 46, 45)): n('bsn', st('blink') + .45 + i * .2, p, .18, 78)
groove(st('nico') - .06, st('school') - .1, ['C', 'F', 'C', 'G', 'Am', 'F', 'D7', 'G'], 4, b, theme2 + sh(theme, 4))
groove(st('school') - .06, st('gran') - .1, ['F', 'C', 'G', 'C', 'Am', 'F', 'G', 'C'], 4, b, theme2 + sh(theme2, 4))
for i, p in enumerate((43, 42, 41)): n('bsn', st('shop') - .36 + i * .16, p, .15, 84)
g = st('gran') - .06; k = 0                               # grandma: soft music-box waltz
while g + k * .4 < st('nowinter') - .3:
    c = CHD[['F', 'C', 'Dm', 'G', 'F', 'Am', 'Dm', 'E'][(k // 3) % 8]]; t = g + k * .4
    if k % 3 == 0: n('pizz', t, c[0], .4, 78); n('box', t, c[3] + 12, .9, 82); n('str', t, c[2], 1.2, 40)
    else: n('harp', t, c[1], .5, 56); n('harp', t, c[2], .5, 52); (k % 6 == 4) and n('box', t, c[2] + 12, .5, 64)
    k += 1
groove(st('nowinter') - .06, st('notice') - .42, ['C', 'G'], 4, b, theme2[:9])
q0 = st('notice') - .1; i = 0                             # unease, pulse tightens until the mayor shrugs
while q0 + i * 1.12 < st('far') - .1:
    c = CHD[['Am', 'F', 'Dm', 'E'][i % 4]]; t = q0 + i * 1.12
    for p in c[:3]: n('str', t, p, 1.15, 54)
    for q in range(4): n('box', t + q * .28, c[1 + q % 3] + 12, .5, 68)
    n('pizz', t, c[0], .3, 80); n('pizz', t + .56, c[0] + 7, .3, 66); i += 1
for i, p in enumerate((55, 53, 52, 50, 48)): n('bsn', st('far') + .1 + i * .34, p, .26, 82); n('pizz', st('far') + .27 + i * .34, p + 12, .2, 66)
t = st('ready') - .06; k = 0                              # tip-toe
while t + k * .29 < st('swiped') - .1:
    c = CHD[['Am', 'E'][(k // 8) % 2]]; n('pizz', t + k * .29, c[0] + (0, 12, 7, 12)[k % 4], .18, 70 + k); (k % 4 == 3) and n('bsn', t + k * .29, c[0] + 12, .16, 66); k += 1
for i in range(5): n('mar', st('wiggle') + .35 + i * .16, 72 + (i % 2), .1, 92)
for p in (57, 63): n('trem', st('swiped'), p, en('swiped') - st('swiped'), 64)
w = st('nomorning'); i = 0                                # winter: almost empty
while w + i * 1.7 < st('thread') - .3:
    c = CHD[['Am', 'Fm', 'Am', 'E'][i % 4]]; t = w + i * 1.7
    for p in (c[1] - 12, c[2]): n('str', t, p, 1.8, 44)
    n('box', t, c[3] + 12, 1.2, 66); n('box', t + .85, c[2] + 12, 1.2, 56); i += 1
s0 = st('thread') + .1
for i, p in enumerate((69, 72, 76, 81, 84, 88)): n('harp', s0 + i * .06, p, 1.8, 72); n('cel', s0 + i * .06, p, 1, 56)
for p in (57, 60, 64): n('str', s0, p, st('follow') - s0, 48)
f = st('follow') - .05; e = en('house'); step = .165; k = 0
while f + k * step < e:
    u = k * step / (e - f); c = CHD[['Am', 'F', 'Dm', 'E', 'Am', 'F', 'Dm', 'E'][min(7, int(u * 8))]]; t = f + k * step
    n('spic', t, c[1 + k % 3], .13, 68 + 38 * u); n('pizz', t, c[1 + (k + 1) % 3] + 12, .12, 56 + 34 * u)
    if k % 4 == 0: n('bass', t, c[0], .3, 86 + 22 * u); n('timp', t, c[0], .4, 54 + 46 * u)
    if k % 8 == 0 and u > .4: n('horn', t, c[2], 1.2, 60 + 26 * u)
    k += 1
r = st('fire') - .1; end = st('town') - .45                # reveal
for i, p in enumerate((53, 57, 60, 65, 69, 72, 77, 81, 84, 89)): n('harp', r + i * .045, p, 2.4, 84)
pr = ['F', 'C', 'F', 'G', 'Dm', 'F', 'C', 'F']; i = 0
while r + i * 1.7 < end:
    c = CHD[pr[i % 8]]; t = r + i * 1.7; d = min(1.8, end - t)
    for p in c: n('str', t, p, d, 66 - i * 2); i < 5 and n('choir', t, p, d, 52)
    n('bass', t, c[0], d, 70); n('horn', t, c[2], d, 48); i += 1
mel = [(.5, 84), (.95, 81), (1.4, 77), (2.2, 79), (2.65, 76), (3.1, 72), (3.9, 81), (4.35, 84), (4.8, 86), (5.6, 84), (6.05, 81), (6.5, 79), (7.4, 77), (8.1, 81), (9.0, 79), (9.8, 76), (10.4, 77)]
for bt, p in mel: r + bt < end and n('cel', r + bt, p, .8, 82)
t = st('town') - .06; k = 0; L = st('glow') - .1 - t       # heave-ho march
while k * .3 < L:
    c = CHD[['C', 'F', 'G', 'G'][min(3, int(k * .3 / L * 4))]]; u = k * .3 / L; n('bass' if k % 2 == 0 else 'spic', t + k * .3, c[0] if k % 2 == 0 else c[2], .2, 78 + 24 * u); k % 2 == 0 and n('timp', t + k * .3, c[0], .3, 60 + 40 * u); n('bsn', t + k * .3, c[0] + 12, .2, 66); k += 1
t = st('glow'); L = st('wears') - .15 - t
for i, p in enumerate((55, 59, 62, 67, 71, 74)): n('str', t + i * L / 9, p, L - i * L / 9, 46 + i * 7); n('trem', t + i * L / 9, p + 12, L - i * L / 9, 34 + i * 7)
v0 = st('wears') - .06
for p in (36, 48, 55, 60, 64, 67, 72): n('horn', v0, p, 1.2, 76); n('str', v0, p, 1.6, 84)
n('timp', v0, 36, 1, 116); drum(v0, 49, 74)
groove(v0, en('check') + .15, ['C', 'F', 'G', 'C', 'Am', 'F', 'G', 'C'], 4, .42, theme + sh(theme2, 4) + sh(theme, 8), True, .92)
z = st('hurry') - .05; i = 0
while z + i * 1.35 < st('back') - .3:
    c = CHD[['Ab', 'Fm', 'Ab', 'Fm', 'G'][min(4, i)]]; t = z + i * 1.35
    for p in c[:3]: n('str', t, p, 1.4, 56)
    for q in range(5): n('box', t + q * .27, c[1 + q % 3] + 12, .8, 72 - q * 4)
    i += 1
n('bsn', st('back') + 1.0, 43, 1.0, 74)
for p in (44, 51, 57, 63): n('trem', st('back') + .75, p, 1.1, 92)   # the moon looks back
ev.sort(key=lambda x: (x[0], x[1])); mf = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mf.tracks.append(tr)
for k, (c, p) in CH.items(): tr.append(mido.Message('program_change', channel=c, program=p)); tr.append(mido.Message('control_change', channel=c, control=7, value=VOL[k])); tr.append(mido.Message('control_change', channel=c, control=91, value=58)); tr.append(mido.Message('control_change', channel=c, control=10, value={'cel': 84, 'mar': 38, 'harp': 88, 'box': 46, 'glock': 90, 'spic': 44, 'bsn': 78}.get(k, 64)))
last = 0
for t, on, c, p, v in ev: tk = round(t * 960); tr.append(mido.Message('note_on' if on else 'note_off', channel=c, note=p, velocity=v, time=tk - last)); last = tk
mid = OUT.replace('.wav', '.mid'); mf.save(mid); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', '48000', '-F', OUT, SF, mid], check=True)

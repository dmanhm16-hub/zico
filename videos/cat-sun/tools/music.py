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
b = .47
groove(.04, S['years']['s'] - .05, ['C', 'F', 'G', 'C'], 4, b, theme)
y = S['years']['s']                                   # flashback: harp + choir
for i, p in enumerate([53, 57, 60, 65, 69, 72, 77, 81]): n('harp', y + i * .055, p, 1.6, 74)
for p in (53, 60, 65, 69): n('choir', y, p, 1.1, 60)
g = S['guy']['s'] - 1.15; groove(g, S['nico']['s'] - .1, ['C', 'Am', 'D7', 'G'], 4, b, [(0, 72, .5), (.5, 76, .5), (1, 79, 1), (3, 78, .5), (3.5, 79, .5)])
for i, p in enumerate((48, 47, 46, 45)): n('bsn', S['blink']['s'] + .3 + i * .2, p, .18, 78)
groove(S['nico']['s'] - .06, S['notice']['s'] - .35, ['C', 'F', 'C', 'G', 'Am', 'F', 'D7', 'G'], 4, b, theme + [(a + 16, p - 3 if p != 84 else 81, d) for a, p, d in theme[:12]])
for i, p in enumerate((43, 42, 41)): n('bsn', S['never']['s'] + .1 + i * .24, p, .22, 86)
m = S['notice']['s'] - .2                              # unease
for i, c in enumerate(['Am', 'F', 'Dm', 'E']):
    t = m + i * 1.12
    if t > S['swiped']['e'] - .3: break
    for p in CHD[c][:3]: n('str', t, p, 1.15, 58)
    for q in range(4): n('box', t + q * .28, CHD[c][1 + q % 3] + 12, .5, 70)
n('trem', S['swiped']['s'], 57, S['swiped']['e'] - S['swiped']['s'], 62); n('trem', S['swiped']['s'], 63, S['swiped']['e'] - S['swiped']['s'], 58)
w = S['nomorning']['s']                                # winter
for i, c in enumerate(['Am', 'Fm', 'Am', 'E', 'Am']):
    t = w + i * 1.36
    if t > S['follow']['s'] - .4: break
    for p in (CHD[c][0] - 0, CHD[c][1] - 12, CHD[c][2]): n('str', t, p, 1.5, 62)
    n('bass', t, CHD[c][0] - 12 if CHD[c][0] > 43 else CHD[c][0], 1.2, 70)
    for q, k in ((0, 3), (.68, 2)): n('box', t + q, CHD[c][k] + 12, 1, 76)
s0 = S['saw']['s'] + .5
for i, p in enumerate((69, 72, 76, 81, 84, 88)): n('harp', s0 + i * .06, p, 1.5, 76); n('cel', s0 + i * .06, p, 1, 60)
f = S['follow']['s'] - .05; e = S['house']['e']; st = .165; k = 0      # chase
while f + k * st < e:
    c = CHD[['Am', 'F', 'Dm', 'E'][min(3, int((k * st) / (e - f) * 4))]]; t = f + k * st; u = k * st / (e - f)
    n('spic', t, c[1 + k % 3], .13, 74 + 34 * u); n('pizz', t, c[1 + (k + 1) % 3] + 12, .12, 60 + 30 * u)
    if k % 4 == 0: n('bass', t, c[0], .3, 90 + 20 * u); n('timp', t, c[0], .4, 60 + 40 * u)
    k += 1
r = S['fire']['s'] - .1                                 # reveal
for i, p in enumerate((53, 57, 60, 65, 69, 72, 77, 81, 84, 89)): n('harp', r + i * .045, p, 2.4, 84)
for i, (c, dur) in enumerate([('F', 1.85), ('C', 1.5), ('F', 1.15), ('G', 1.0)]):
    t = r + sum(x for x in (1.85, 1.5, 1.15)[:i])
    for p in CHD[c]: n('str', t, p, dur + .1, 72); n('choir', t, p, dur, 56)
    n('bass', t, CHD[c][0], dur, 78); n('horn', t, CHD[c][2], dur, 56)
for bt, p in ((.5, 84), (.95, 81), (1.4, 77), (1.9, 79), (2.35, 76), (2.9, 72), (3.5, 81), (3.95, 84), (4.4, 86)): n('cel', r + bt, p, .8, 84)
lc = S['lookedcold']['s']
for i, p in enumerate((72, 71, 69, 67)): n('box', lc + i * .3, p, .6, 80)
v0 = S['wears']['s'] - .06                             # triumph
for p in (36, 48, 55, 60, 64, 67, 72): n('horn', v0, p, 1.2, 76); n('str', v0, p, 1.6, 84)
n('timp', v0, 36, 1, 116); drum(v0, 49, 74)
groove(v0, S['check']['e'] + .1, ['C', 'F', 'G', 'C'], 4, .42, theme, True, .92)
z = S['moon']['s'] - .05                               # moonlit cliffhanger, leads back to C
for i, c in enumerate(['Ab', 'Fm', 'G']):
    t = z + (0, 1.3, 2.75)[i]; d = (1.3, 1.45, 1.35)[i]
    for p in CHD[c][:3]: n('str', t, p, d, 58)
    for q in range(5): n('box', t + q * .27, CHD[c][1 + q % 3] + 12, .8, 72 - q * 4)
n('bsn', z + 2.75, 43, 1.2, 70)
ev.sort(key=lambda x: (x[0], x[1])); mf = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mf.tracks.append(tr)
for k, (c, p) in CH.items(): tr.append(mido.Message('program_change', channel=c, program=p)); tr.append(mido.Message('control_change', channel=c, control=7, value=VOL[k])); tr.append(mido.Message('control_change', channel=c, control=91, value=58)); tr.append(mido.Message('control_change', channel=c, control=10, value={'cel': 84, 'mar': 38, 'harp': 88, 'box': 46, 'glock': 90, 'spic': 44, 'bsn': 78}.get(k, 64)))
last = 0
for t, on, c, p, v in ev: tk = round(t * 960); tr.append(mido.Message('note_on' if on else 'note_off', channel=c, note=p, velocity=v, time=tk - last)); last = tk
mid = OUT.replace('.wav', '.mid'); mf.save(mid); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.7', '-r', '48000', '-F', OUT, SF, mid], check=True)

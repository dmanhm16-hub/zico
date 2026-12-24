"""Dàn nhạc: chép các bản nhạc đã hết bản quyền thành nốt, chơi bằng FluidSynth + FluidR3_GM (MIT).
piece(tên, giây) -> stereo 48 kHz. Chạy thẳng file này để kiểm tra từng ô nhịp có đủ phách không."""
import os, re, subprocess, sys, tempfile
import mido, numpy as np, soundfile as sf
SR = 48000; SF2 = os.environ.get('SF2', '/usr/share/sounds/sf2/FluidR3_GM.sf2')
N0 = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def pitch(s): m = re.fullmatch(r'([A-G])([#b]?)(-?\d)', s); return N0[m[1]] + {'#': 1, 'b': -1, '': 0}[m[2]] + 12 * (int(m[3]) + 1)
def mel(s, bar=None, pick=0): # "C5/1 D5/.5 | E5" -> [(phách, [nốt], dài)]
    out, t, d = [], 0., 1.
    for bi, b in enumerate(s.split('|')):
        t0 = t
        for tok in b.split():
            n, *q = tok.split('/')
            if q: d = float(q[0])
            if n != 'R': out.append((t, [pitch(x) for x in n.split('+')], d))
            t += d
        if bar and b.strip():
            want = pick if (bi == 0 and pick) else bar
            assert abs(t - t0 - want) < 1e-6, f'ô {bi}: {t - t0} phách, cần {want}: {b}'
    return out, t
CH = {'': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 10), 'dim': (0, 3, 6), 'm7': (0, 3, 10)}
def chord(c): m = re.fullmatch(r'([A-G][#b]?)(.*)', c); r = N0[m[1][0]] + ('#' in m[1]) - ('b' in m[1]); return r, CH[m[2]]
def comp(s, bar, style, b=36, h=55): # đệm: mỗi ô "C" hoặc "C:2,G7:2"
    bass, chd, t = [], [], 0.
    for cell in s.split():
        parts = [p.split(':') for p in cell.split(',')]
        for p in parts:
            L = float(p[1]) if len(p) > 1 else bar; r, iv = chord(p[0]); root = b + (r - b) % 12; fifth = root + iv[2] - 12 if root + iv[2] - 12 >= b - 8 else root + (7 if iv[2] == 10 else iv[2])
            v = sorted(h + ((r + i) - h) % 12 for i in iv)
            if style == 'oompah':
                for k in range(int(L)): bass.append((t + k, [root if k % 2 == 0 else fifth], .45)); chd.append((t + k + .5, v, .3))
            elif style == 'gallop':
                for k in range(int(L)): bass.append((t + k, [root if k % 2 == 0 else fifth], .4)); chd += [(t + k + .5, v, .2), (t + k + .75, v, .2)]
            elif style == 'stride':
                for k in range(int(L)): (bass if k % 2 == 0 else chd).append((t + k, [root if k % 4 == 0 else fifth] if k % 2 == 0 else v, .6))
            elif style == 'waltz':
                bass.append((t, [root], .9)); chd += [(t + 1, v, .4), (t + 2, v, .4)]
            elif style == 'six':
                bass.append((t, [root], 2.8)); chd += [(t, v, L * .98)]
            elif style == 'arp3':
                n = int(L * 3); w = [v[0], v[1], v[2]]; bass.append((t, [root, root - 12], L)); chd += [(t + k / 3, [w[k % 3]], .5) for k in range(n)]
            elif style == 'hab':
                bass += [(t, [root], .6), (t + .75, [root + iv[2] if iv[2] < 10 else root + 7], .22), (t + 1, [root + 12 + iv[1] - 12], .4), (t + 1.5, [root + 7], .4)]; chd += [(t + 1, v, .3), (t + 1.5, v, .3)]
            elif style == 'stab': bass.append((t, [root], .4)); chd.append((t, v, .4))
            elif style == 'pad': bass.append((t, [root], L * .98)); chd.append((t, v, L * .98))
            elif style == 'pizz':
                for k in range(int(L)): bass.append((t + k, [root], .3)); chd.append((t + k + .5, v, .3))
            t += L
    return bass, chd, t
def shift(x, n): return [(t, [p + n for p in ps], d) for t, ps, d in x]
def drums(t, bar, kind): # kênh 10
    o = []; k = 0.
    while k < t - 1e-6:
        pos = k % bar
        if kind == 'march': o += [(k, [36 if pos % 2 == 0 else 38], .2), (k + .5, [38], .1)] + ([(k + .75, [38], .1)] if pos % 2 else [])
        elif kind == 'gallop': o += [(k, [36], .2), (k + .5, [38], .1), (k + .75, [38], .1)] + ([(k, [49], .5)] if k % (bar * 8) == 0 else [])
        elif kind == 'rag': o += [(k, [36 if pos % 2 == 0 else 37], .2), (k + .5, [42], .1)]
        elif kind == 'heart': o += [(k, [41], .2)] if pos % 2 == 0 else [(k, [45], .2)]
        elif kind == 'tick': o += [(k, [76 if pos % 2 == 0 else 77], .1)]
        elif kind == 'war': o += [(k, [41], .3), (k + bar * 2 / 9, [41], .1)] if pos == 0 else []
        k += 1
    return o
# ---- từng bản: hàm trả về (bpm hoặc hàm(phách) , [(nhạc cụ, nốt, lực)], tổng phách, phách lấy đà)
P = {}
def add(name, bpm, bar, melody, chords, style, voices, bassi, chi, drum=None, pick=0, cv=52, bv=74, h=55, b=36, reps=1, tr=0):
    m, L = mel(melody, bar, pick); bs, cd, Lc = comp(chords, bar, style, b, h); assert abs(L - pick - Lc) < 1e-6, (name, L - pick, Lc)
    tk = [(p, shift(m, o + tr), v) for p, o, v in voices] + [(bassi, shift([(t + pick, n, d) for t, n, d in bs], tr), bv), (chi, shift([(t + pick, n, d) for t, n, d in cd], tr), cv)]
    if drum: tk.append((-1, [(t + pick, n, d) for t, n, d in drums(Lc, bar, drum)], 62))
    P[name] = (bpm, tk, L, pick)
PIC, FL, OB, CL, BN, TP, TB, TU, FH, BR, VN, STR, PZ, PNO, HT, ORG, ACC, XY, GL, MB, CEL, HP, BJ, WH, CH_ = 72, 73, 68, 71, 70, 56, 57, 58, 60, 61, 40, 48, 45, 0, 3, 19, 21, 13, 9, 10, 8, 46, 105, 78, 52
add('morning', 64 * 2.4, 6, 'B4/1 G#4 F#4 E4 F#4 G#4 | B4 G#4 F#4 E4 F#4/.5 G#4 F#4 G#4 | B4/1 G#4 B4 C#5 G#4 C#5 | B4/1 G#4 F#4 E4/3', 'E E C#m E', 'six', [(FL, 12, 84), (CEL, 24, 34)], STR, STR, cv=40, bv=44)
add('swan', 74, 4, 'F#5/2 B4/.5 C#5 D5 E5 | F#5/1.5 D5/.5 F#5/1.5 D5/.5 | F#5/1.5 B4/.5 D5 B4 G4 D5 | B4/3 E5/.5 D5 | C#5/2 B4/.5 C#5 D5 E5 | F#5/1.5 D5/.5 F#5/1.5 D5/.5 | F#5/1.5 B4/.5 D5 B4 G4 D5 | B4/4', 'Bm Bm Bm:2,G:2 Bm A Bm Bm:2,G:2 Bm', 'pad', [(OB, 0, 98), (VN, 0, 62)], STR, 44, cv=58, bv=60)
K1 = 'B3/.5 C#4 D4 E4 F#4 D4 F#4/1 | F4/.5 C#4 F4/1 E4/.5 C4 E4/1 | B3/.5 C#4 D4 E4 F#4 D4 F#4 B4 | A4 F#4 D4 F#4 A4/2 |'
K2 = 'F#4/.5 G#4 A#4 B4 C#5 A#4 C#5/1 | D5/.5 A#4 D5/1 C#5/.5 A#4 C#5/1 | F#4/.5 G#4 A#4 B4 C#5 A#4 C#5/1 | D5/.5 A#4 D5/1 C#5/2'
def king(name, bpm0, bpm1, start=0, n=4):
    m, L = mel(K1 + K1 + K2 + '|' + K1, 4); bs, cd, Lc = comp('Bm Bm Bm D Bm Bm Bm D F# F# F# F# Bm Bm Bm D', 4, 'oompah', 30, 54); assert L == Lc; T = []; tot = L * n
    for r in range(n):
        lv = min(3, r + start); o = r * L; mv = lambda x, k=0: [(t + o, [p + k for p in ps], d * (.55 if lv < 2 else .8)) for t, ps, d in x]; g = 62 + lv * 16
        T += [(p, mv(m, k), g + dv) for p, k, dv in [[(PZ, -12, 14), (BN, -12, -4)], [(PZ, 0, 14), (BN, -12, 6), (OB, 0, -6)], [(STR, 0, 6), (PZ, 12, 6), (BR, -12, -6)], [(STR, 12, 4), (BR, 0, 0), (PIC, 12, -14), (XY, 12, -8)]][lv]]
        T += [(TU if lv > 1 else PZ, mv(bs), g - 2), (STR if lv > 1 else PZ, mv(cd), g - 22)]
        if lv: T.append((-1, [(t + o, q, d) for t, q, d in drums(L, 4, 'march' if lv > 1 else 'tick')], 40 + lv * 14))
    P[name] = ((lambda k: bpm0 + (bpm1 - bpm0) * min(1, k / tot) ** 1.3), T, tot, 0)
king('sneak', 104, 150); king('chase', 168, 250, 2, 6); king('mob', 92, 236, 0, 3)
CC = 'C5/2 | D5/.5 F5 E5 D5 | G5/1 G5 | G5/.5 A5 E5 F5 | D5/1 D5 | D5/.5 F5 E5 D5 | C5 C6 B5 A5 | G5 F5 E5 D5 |'
add('cancan', 158, 2, CC + 'C5/2 | D5/.5 F5 E5 D5 | G5/1 G5 | G5/.5 A5 E5 F5 | D5/1 D5 | D5/.5 F5 E5 D5 | C5 G5 D5 E5 | C5/1 C5', 'C G7 C C G7 G7 C G7 C G7 C C G7 G7 C:1,G7:1 C', 'oompah', [(STR, 0, 92), (PIC, 12, 70), (TP, 0, 70), (XY, 12, 60)], TU, BR, 'gallop', cv=56)
add('tell', 150, 2, 'B4/.25 B4 | B4/.5 B4/.25 B4 B4/.5 B4/.25 B4 | E5/.5 F#5 G#5 B4/.25 B4 | B4/.5 B4/.25 B4 B4/.5 E5/.25 G#5 | F#5/.5 D#5 B4 B4/.25 B4 | B4/.5 B4/.25 B4 B4/.5 B4/.25 B4 | E5/.5 F#5 G#5 E5/.25 G#5 | B5/1.25 A5/.25 G#5 F#5 | E5/.5 G#5 E5 R', 'E E E B7 E E B7 E', 'gallop', [(TP, 0, 96), (STR, 0, 84), (PIC, 12, 58)], TU, STR, 'gallop', pick=.5, cv=52)
VK = 'F#4/1.5 B3/.5 F#4/1 B4/3 F#4/3'
add('valkyrie', 92 * 3, 9, 'B3/1.5 F#3/.5 B3/1 D4/3 B3 | D4/1.5 B3/.5 D4/1 F#4/3 D4 | F#4/1.5 D4/.5 F#4/1 A4/3 A3 | D4/1.5 A3/.5 D4/1 F#4/6 | D4/1.5 A3/.5 D4/1 F#4/3 D4 | F#4/1.5 D4/.5 F#4/1 A4/3 F#4 | A4/1.5 F#4/.5 A4/1 C#5/3 C#4 | F#4/1.5 C#4/.5 F#4/1 A#4/6', 'Bm Bm D D D D F#m F#', 'pad', [(TB, 0, 108), (FH, 0, 100), (TP, 12, 74)], TU, STR, 'war', cv=74, bv=84)
def _v():
    b, T, L, p = P['valkyrie']; run = []
    for i in range(int(L / 3)): r, iv = chord('Bm Bm D D D D F#m F#'.split()[int(i * 3 // 9)]); base = 71 + (r - 71) % 12; s = [base, base + iv[1], base + iv[2], base + 12]; run += [(i * 3 + k * .5, [s[[0, 1, 2, 3, 2, 1][k]]], .45) for k in range(6)]
    P['valkyrie'] = (b, T + [(STR, run, 66), (PIC, run, 40)], L, p)
_v()
add('rag', 176, 4, 'D5/.5 D#5 | E5 C6/1 E5/.5 C6/1 E5/.5 C6 | C6/2.5 C6/.5 D6 D#6 | E6 C6 D6 E6/1 B5/.5 D6/1 | C6/3 D5/.5 D#5 | E5 C6/1 E5/.5 C6/1 E5/.5 C6 | C6/2.5 A5/.5 G5 F#5 | A5 C6 E6/1 D6/.5 C6 A5/1 | D6/4', 'C F C:2,G7:2 C C F D7 G7', 'stride', [(HT, 0, 96), (HT, -12, 66)], HT, HT, 'rag', pick=1, cv=62)
add('toreador', 116, 4, 'C5/1 D5/.75 C5/.25 A4/1 A4 | A4/.75 G4/.25 A4/.75 A#4/.25 A4/2 | A#4/1 G4/.75 C5/.25 A4/2 | F4/1 D4/.75 G4/.25 C4/2 | C5/1 D5/.75 C5/.25 A4/1 A4 | A4/.75 G4/.25 A4/.75 A#4/.25 A4/2 | A#4/1 G4/.75 E4/.25 F4/1 A4 | F4/2 R/2', 'F F C7:2,F:2 Dm:2,C7:2 F F C7:2,F:2 F', 'oompah', [(TP, 0, 100), (STR, 12, 66), (TB, -12, 62)], TU, STR, 'march')
add('yankee', 132, 2, 'C5/.5 C5 D5 E5 | C5 E5 D5/1 | C5/.5 C5 D5 E5 | C5/1 B4 | C5/.5 C5 D5 E5 | F5 E5 D5 C5 | B4 G4 A4 B4 | C5/1 C5 | A4/.75 B4/.25 A4/.5 G4 | A4 B4 C5/1 | G4/.75 A4/.25 G4/.5 F4 | E4/1 G4 | A4/.75 B4/.25 A4/.5 G4 | A4 B4 C5 A4 | G4 C5 B4 D5 | C5/1 C5', 'C C:1,G7:1 C C:1,G7:1 C F G7 C F F C C F F G7 C', 'oompah', [(PIC, 12, 92), (PIC, 9 - 2 + 0, 0), (TP, 0, 82), (TB, -12, 60)], TU, BR, 'march', cv=46)
add('susanna', 196, 4, 'C5/.5 D5 | E5/1 G5 G5/1.5 A5/.5 | G5/1 E5 C5/1.5 D5/.5 | E5/1 E5 D5 C5 | D5/3 C5/.5 D5 | E5/1 G5 G5/1.5 A5/.5 | G5/1 E5 C5/1.5 D5/.5 | E5/1 E5 D5 D5 | C5/4 | F5/2 F5 | A5/1 A5/2 A5/1 | G5 G5 E5 C5 | D5/3 C5/.5 D5 | E5/1 G5 G5/1.5 A5/.5 | G5/1 E5 C5/1.5 D5/.5 | E5/1 E5 D5 D5 | C5/3 C5/.5 D5', 'C C C G7 C C C:2,G7:2 C F F C G7 C C C:2,G7:2 C', 'stride', [(BJ, 0, 104), (22, 0, 66)], 32, BJ, 'rag', pick=1, cv=70)
add('plum', 100, 2, 'G6/.25 E6 | G6/.5 F#6 D#6 E6 | D6/.25 D6 D6/.5 C#6/.25 C#6 C#6/.5 | C6/.25 C6 C6/.5 B5/.25 E6 C6 E6 | B5/1.5 G6/.25 E6 | G6/.5 F#6 D#6 E6 | D6/.25 D6 D6/.5 C#6/.25 C#6 C#6/.5 | C6/.25 C6 C6/.5 B5/.25 E6 C6 E6 | B5/2', 'Em E7:1,A7:1 Am:1,Em:1 B7 Em E7:1,A7:1 Am:1,Em:1 B7', 'pizz', [(CEL, 0, 104), (GL, 0, 38)], PZ, PZ, pick=.5, cv=70, bv=84)
_m, _L = mel('R/2 | R | R | E3/.25 D3 C#3 C3 B2/1', 2); P['plum'] = (P['plum'][0], P['plum'][1] + [(BN, [(t + .5, n, d) for t, n, d in _m], 92)], P['plum'][2], .5)
F5 = 'R/.5 G4 G4 G4 | D#4/2 | D#4/2 | R/.5 F4 F4 F4 | D4/2 | D4/2 |'
_m = mel('R/.5 G4 G4 G4 | D#4/3.5 R/.5 | R/.5 F4 F4 F4 | D4/4 | R/.5 G4 G4 G4 | D#4 G#4 G#4 G#4 | G4 D#5 D#5 D#5 | C5/2 | R/.5 G4 G4 G4 | D4 G#4 G#4 G#4 | G4 F5 F5 F5 | D5/2')[0]; P['fate'] = (112, [(STR, _m, 118), (STR, shift(_m, -12), 118), (BR, shift(_m, -12), 90), (43, shift(_m, -24), 110), (CL, _m, 70), (47, [(2, [36], 1.5), (8, [38], 2)], 110)], 28, 0)
add('dutch', 168, 3, 'G5/1 A5/.5 G5 F5/1 | E5 C5 C5 | D5 G4 G4 | E5 C5 C5 | G5/1 A5/.5 G5 F5/1 | E5 C5 C5 | D5 G4 G4 | C5/2 R/1 | D5/1 G4 G4 | E5 C5 C5 | D5 G4 G4 | E5 C5 C5 | G5/1 A5/.5 G5 F5/1 | E5 C5 C5 | D5 G4 G4 | C5/2 R/1', 'C C G7 C C C G7 C G7 C G7 C C C G7 C', 'waltz', [(ACC, 0, 92), (CL, 0, 60), (GL, 12, 34)], TU, ACC, cv=56)
add('moon', 56, 4, 'R/4 | R | R | R/3 G#4/.75 G#4/.25 | G#4/3 G#4/.75 G#4/.25 | G#4/2 A4 | G#4/2 F#4/1 B4 | E4/4', 'C#m C#m A:2,F#m:2 G#7:2,C#m:1,G#7:1 C#m G#7:2,F#m:2 E:2,B7:2 E', 'arp3', [(PNO, 0, 78)], PNO, PNO, cv=46, bv=50, h=56)
_m = mel('A5/.25 G5/.25 A5/2.5 R/.5 G5/.25 F5 E5 D5 C#5/.75 D5/2.5 R/1 A4/.25 G4 A4/2.5 R/.5 E4/.5 F4 C#4 D4/2.5 R/1')[0]; P['toccata'] = (92, [(ORG, _m, 110), (ORG, shift(_m, 12), 90), (ORG, shift(_m, -12), 90)], 18, 0)
add('ode', 132, 4, 'E5/1 E5 F5 G5 | G5 F5 E5 D5 | C5 C5 D5 E5 | E5/1.5 D5/.5 D5/2 | E5/1 E5 F5 G5 | G5 F5 E5 D5 | C5 C5 D5 E5 | D5/1.5 C5/.5 C5/2', 'C C C C:1,G7:3 C C C G7:2,C:2', 'stride', [(WH, 12, 88)], 32, 24, cv=40, bv=60)
add('funeral', 58, 4, 'A#3/1 A#3/.75 A#3/.25 A#3/2 | A#3/1 A#3/.75 A#3/.25 A#3/2 | A#3/1 A#3/.75 A#3/.25 A#3/1 C#4/.75 C4/.25 | C4/.75 A#3/.25 A#3/.75 A3/.25 A#3/2', 'A#m:1,F#:1,A#m:1,F#:1 A#m:1,F#:1,A#m:1,F#:1 A#m:1,F#:1,A#m:1,F#:1 A#m:1,F#:1,A#m:2', 'pad', [(TB, 0, 96), (TU, -12, 84), (FH, 0, 70), (BR, 0, 40)], 47, 43, 'heart', cv=60, bv=70, h=43)
add('bully', 84, 2, 'D3/.5 C#3 C3 B2 | A#2 A2 R/1 | D3/.5 C#3 C3 B2 | A#2 A2 R/1 | D3/.5 F3 A3 G#3 | G3 F3 E3 D3 | C#3 E3 A2 C#3 | D3/1.5 R/.5', 'Dm Dm Dm Dm Dm Gm A7 Dm', 'hab', [(TU, 0, 112), (66, 12, 78)], PZ, PZ, 'tick', cv=66, bv=80)
add('duel', 108, 4, 'E5/1.5 A5/.5 G5/.5 E5 D5/1 | E5/4 | E5/1.5 A5/.5 C6/.5 B5 A5/1 | B5/4 | D5/1.5 G5/.5 F5/.5 D5 C5/1 | D5/4 | E5/1 C5 B4 G#4 | A4/4', 'Am Am F E7 G G E7 Am', 'gallop', [(WH, 0, 104), (14, -12, 40)], 32, 25, cv=74, bv=84)
add('dies', 76, 4, 'F3/1 E3 F3 D3 | E3 C3 D3 D3 | F3 F3 G3 E3 | D3 C3 E3 F3 | E3 D3 D3/2', 'Dm C:2,Dm:2 Dm:2,C:2 A7:2,F:2 A7:1,Dm:3', 'pad', [(TB, 0, 86), (BN, 0, 80), (CH_, 12, 70)], 43, CH_, cv=48, bv=70)
add('musicbox', 132, 3, 'E6/.5 D#6 | E6 D#6 E6 B5 D6 C6 | A5/1.5 C5/.5 E5 A5 | B5/1.5 E5/.5 G#5 B5 | C6/1.5 E5/.5 E6 D#6 | E6 D#6 E6 B5 D6 C6 | A5/1.5 C5/.5 E5 A5 | B5/1.5 E5/.5 C6 B5 | A5/3', 'Am Am E7 Am Am Am E7 Am', 'waltz', [(MB, 0, 104)], MB, MB, pick=1, cv=50, bv=60, b=57, h=64)
add('danube', 176, 3, 'D4/1 | D4 F#4 A4 | A4 F#5+A5 F#5+A5 | R D5+F#5 D5+F#5 | R R D4 | D4 F#4 A4 | A4 F#5+A5 F#5+A5 | R E5+G5 E5+G5 | R R C#4 | C#4 E4 B4 | B4 G5+B5 G5+B5 | R E5+G5 E5+G5 | R R C#4 | C#4 E4 B4 | B4 G5+B5 G5+B5 | R D5+F#5 D5+F#5 | R/3', 'D D D D D D A7 A7 A7 A7 A7 A7 A7 A7 D D', 'waltz', [(STR, 0, 92), (FH, 0, 64), (CEL, 12, 30)], 43, STR, pick=1, cv=54)
add('lullaby', 84, 3, 'E5/.5 E5 | G5/2 E5/.5 E5 | G5/2 E5/.5 G5 | C6/1 B5/1.5 A5/.5 | A5/1 G5 D5/.5 E5 | F5/1 D5 D5/.5 E5 | F5/2 D5/.5 F5 | B5/.5 A5 G5/1 B5 | C6/2 R/1', 'C C C G7 G7 G7 G7 C', 'waltz', [(MB, 0, 100), (CEL, 0, 50)], PZ, HP, pick=1, cv=52, bv=56)
add('twinkle', 120, 4, 'C6/1 C6 G6 G6 | A6 A6 G6/2 | F6/1 F6 E6 E6 | D6 D6 C6/2 | G6/1 G6 F6 F6 | E6 E6 D6/2 | G6/1 G6 F6 F6 | E6 E6 D6/2', 'C F:2,C:2 F:2,C:2 G7:2,C:2 C:2,F:2 C:2,G7:2 C:2,F:2 C:2,G7:2', 'pad', [(CEL, 0, 104), (GL, 0, 44)], STR, STR, cv=46, bv=40)
add('cucaracha', 200, 4, 'C5/.5 C5 C5 | F5/1.5 A5/1 C5/.5 C5 C5 | F5/1.5 A5/2.5 | F5/.5 F5 E5 E5 D5 D5 C5/1 | R/2.5 C5/.5 C5 C5 | E5/1.5 G5/1 C5/.5 C5 C5 | E5/1.5 G5/2.5 | C6/.5 D6 C6 A#5 A5 G5 F5/1 | R/4', 'F F F C7 C7 C7 C7 F', 'stride', [(TP, 0, 100), (TP, -5, 0), (ACC, 0, 72), (12, 12, 52)], 32, 24, 'rag', pick=1.5, cv=70)
add('green', 138, 3, 'A4/1 | C5/2 D5/1 | E5/1.5 F5/.5 E5/1 | D5/2 B4/1 | G4/1.5 A4/.5 B4/1 | C5/2 A4/1 | A4/1.5 G#4/.5 A4/1 | B4/2 G#4/1 | E4/2 A4/1 | C5/2 D5/1 | E5/1.5 F5/.5 E5/1 | D5/2 B4/1 | G4/1.5 A4/.5 B4/1 | C5/1.5 B4/.5 A4/1 | G#4/1.5 F#4/.5 G#4/1 | A4/3 | A4/2 R/1', 'Am Am G G Am Am E7 E7 Am Am G G Am E7 Am Am', 'waltz', [(FL, 12, 90), (109, 0, 58)], HP, HP, pick=1, cv=60, bv=62)
def midi(name, secs, f, once=False, tempo=1):
    bpm, tk, L, pick = P[name]; fn = (lambda k: bpm(k) * tempo) if callable(bpm) else (lambda k: bpm * tempo); m = mido.MidiFile(ticks_per_beat=480); r = np.random.default_rng(3)
    step, tm, k = .25, [0.], 0.
    while tm[-1] < secs + 3 and k < 6000: tm.append(tm[-1] + step * 60 / fn(k if callable(bpm) else 0)); k += step
    at = lambda b: np.interp(b, np.arange(len(tm)) * step, tm); end = 1 if once else 999; use = {}; body = L - pick
    for prog, notes, vel in tk:
        if vel <= 0: continue
        tr = mido.MidiTrack(); m.tracks.append(tr); c = 9 if prog < 0 else use.setdefault(prog, len(use) + (len(use) >= 9)); ev = []
        if prog >= 0:
            tr.append(mido.Message('program_change', channel=c, program=prog, time=0)); tr.append(mido.Message('control_change', channel=c, control=10, value=[64, 40, 88, 52, 76, 30, 98][c % 7], time=0)); tr.append(mido.Message('control_change', channel=c, control=91, value=52, time=0))
        for rep in range(end):
            o = rep * body; 
            if at(o) >= secs or o > len(tm) * step - 1: break
            for t, ps, d in notes:
                a = at(t + o) + r.uniform(0, .007); z = min(secs, at(t + o + d * .94))
                if a >= secs: continue
                acc = 8 if abs((t - pick) % 2) < 1e-6 else 0
                for p in ps: v = int(np.clip(vel + acc + r.integers(-5, 6), 12, 127)); ev += [(a, 1, p, v), (max(z, a + .04), 0, p, 0)]
        ev.sort(key=lambda e: (e[0], e[1])); last = 0
        for a, on, p, v in ev: tk_ = int(round(a * 960)); tr.append(mido.Message('note_on' if on else 'note_off', channel=c, note=int(np.clip(p, 0, 127)), velocity=v, time=max(0, tk_ - last))); last = max(last, tk_)
    m.save(f)
def fluid(f, gain=.55):
    w = f[:-4] + '.wav'; subprocess.run(['fluidsynth', '-ni', '-q', '-g', str(gain), '-r', str(SR), '-o', 'synth.polyphony=512', '-F', w, SF2, f], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); x = sf.read(w)[0]; os.remove(w); return x
def piece(name, secs, tempo=1, once=False):
    with tempfile.TemporaryDirectory() as d: f = f'{d}/a.mid'; midi(name, secs, f, once, tempo); x = fluid(f)
    n = int((secs + 1.5) * SR); x = np.pad(x[:n], ((0, max(0, n - len(x))), (0, 0))); act = np.abs(x).max(1) > .003; lv = np.sqrt(np.mean(x[act] ** 2)) if act.any() else 1; return x * .1 / lv
def shot(prog, notes, secs, vel=110, bpm=120): # hiệu ứng ngắn bằng nhạc cụ thật; notes như mel()
    m = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); m.tracks.append(tr); c = 9 if prog < 0 else 0; ev = []
    if prog >= 0: tr.append(mido.Message('program_change', channel=0, program=prog, time=0))
    for t, ps, d in (mel(notes)[0] if isinstance(notes, str) else notes):
        for p in ps: ev += [(t * 60 / bpm, 1, p), ((t + d) * 60 / bpm, 0, p)]
    ev.sort(); last = 0
    for a, on, p in ev: k = int(a * 960); tr.append(mido.Message('note_on' if on else 'note_off', channel=c, note=p, velocity=vel if on else 0, time=k - last)); last = k
    with tempfile.TemporaryDirectory() as d: f = f'{d}/s.mid'; m.save(f); x = fluid(f, .8).mean(1)
    n = int(secs * SR); x = np.pad(x[:n], (0, max(0, n - len(x)))); x[-2400:] *= np.linspace(1, 0, 2400); return x
SHOT = {
 'trombone': lambda: shot(57, 'A#3/.55 A3/.55 G#3/.55 G3/2.2', 2.2), 'fanfare': lambda: shot(61, 'C4+E4+G4/.33 C4+E4+G4/.33 C4+E4+G4/.34 E4+G4+C5/2', 1.9), 'horn': lambda: shot(60, 'G3/.6 D4/1.6', 1.4), 'warhorn': lambda: shot(58, 'A1+E2/3', 1.9),
 'harp': lambda: shot(46, 'C4/.11 E4 G4 B4 C5 E5 G5 B5 C6 E6 G6/1', 1.8), 'violin': lambda: shot(40, 'E5/1 D#5/1 C5/2.4', 2.4), 'piano': lambda: shot(0, 'C2+C#2+F#2+G2+B2+C3+D3+G#3+A#3+C#4+F4+B4+C5+F#5/3', 2.4, 127), 'choir': lambda: shot(52, 'C4+E4+G4+C5/4', 2.5), 'ding': lambda: shot(9, 'G6/2', 1.2), 'bells': lambda: shot(14, 'C5/.5 G4 C5 G4 C5/2', 2.4),
 'hit': lambda: shot(55, 'C3+C4/1', 1.2, 120), 'timp': lambda: shot(47, [(i * .11, [40], .1) for i in range(13)] + [(1.45, [36], 1.5)], 1.7, 118), 'crash': lambda: shot(-1, [(0, [49, 36], 2), (0, [57], 2)], 1.8, 120), 'rimshot': lambda: shot(-1, [(0, [38], .2), (.3, [38], .2), (.9, [49, 36], 1.5)], 1.7, 112), 'roll': lambda: shot(-1, [(i * .09, [38], .08) for i in range(26)], 1.4, 70), 'clap': lambda: shot(126, 'C4/5', 2.4), 'violins': lambda: shot(44, 'C6+C#6+F#6/2.4', 1.5, 120), 'birds': lambda: shot(123, 'C5/4', 2.0), 'gliss': lambda: shot(13, 'C5/.08 D5 E5 F5 G5 A5 B5 C6 D6 E6 F6 G6/.6', .9), 'clarinet': lambda: shot(71, 'C4/.5 B3 A#3 A3/1.8', 1.7), 'bassoon': lambda: shot(70, 'C3/.25 C3 G2/1', 1.0),
}
if __name__ == '__main__':
    for n, (b, tk, L, p) in P.items(): print(n, 'dài', L, 'phách,', len(tk), 'bè')
    if len(sys.argv) > 1:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(4) as ex:
            for n, x in zip(P, ex.map(lambda n: piece(n, 14), P)): sf.write(f'{sys.argv[1]}/{n}.wav', x, SR); print(n, x.shape, round(float(np.abs(x).max()), 2))

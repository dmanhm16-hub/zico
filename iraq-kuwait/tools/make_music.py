"""Synthesize a quiet, dark underscore for the Iraq-Kuwait explainer (no samples, no licences).

usage: python3 tools/make_music.py out/music.wav
D minor. A soft pad changes chord with the story's sections, a low drone holds underneath, a heartbeat pulse
enters with the accusation and tightens toward the invasion, one low hit lands on the INVADE stamp, then it fades.
Times are seconds into the narration (see src/kuwait/KuwaitFilm.tsx).
"""
import sys
import wave

import numpy as np

SR = 48000
LEN = 62.1
N = int(SR * LEN)
t = np.arange(N) / SR


def hz(m):  # midi note to frequency
    return 440.0 * 2 ** ((m - 69) / 12)


# chord timeline: (start, midi notes)
D, F, A, Bb, G, C, Cs, E = 62, 65, 69, 58, 55, 60, 61, 64
CHORDS = [
    (0.0, [D - 12, F, A, D]),  # Dm: Saddam has a problem
    (8.1, [Bb - 12, D, F, Bb]),  # Bb: in debt
    (14.55, [G - 12, Bb, D, G]),  # Gm: the demand, refused
    (18.75, [D - 12, F, A, D]),  # Dm: the oil
    (23.4, [Bb - 12, D, F, A]),  # Bbmaj7: the price falls
    (29.0, [G - 12, Bb, D, F]),  # Gm7: Iraq's pocket
    (33.2, [D - 12, F, A, C]),  # Dm7: more charges
    (37.6, [Bb - 12, D, F, Bb]),  # Bb: Rumaila
    (43.42, [A - 12, Cs, E, A]),  # A: the old claim (dominant, unresolved)
    (48.0, [D - 12, F, A, D]),  # Dm: troops mass
    (52.9, [Bb - 12, D, F, A]),  # Bbmaj7: the order
    (55.65, [D - 12, F, A, D]),  # Dm: invasion
]
XF = 1.6  # crossfade between chords, seconds


def env_for(i):
    s = CHORDS[i][0]
    e = CHORDS[i + 1][0] if i + 1 < len(CHORDS) else LEN + 1
    up = np.clip((t - s + XF / 2) / XF, 0, 1)
    down = np.clip((e - t + XF / 2) / XF, 0, 1)
    return np.minimum(up, down) ** 1.5


def pad_voice(f, phase_seed):
    # a soft, slightly detuned tone: a few odd and even harmonics, falling off fast, with slow vibrato
    out = np.zeros(N)
    rng = np.random.default_rng(phase_seed)
    for det in (-0.12, 0.0, 0.13):
        ff = f * 2 ** (det / 12)
        vib = 1 + 0.0025 * np.sin(2 * np.pi * (0.17 + 0.05 * det) * t + rng.uniform(0, 6.28))
        ph = 2 * np.pi * np.cumsum(ff * vib) / SR + rng.uniform(0, 6.28)
        for h, a in ((1, 1.0), (2, 0.32), (3, 0.14), (4, 0.06), (5, 0.03)):
            out += a * np.sin(h * ph)
    return out / 3


pad = np.zeros(N)
for i, (_, notes) in enumerate(CHORDS):
    e = env_for(i)
    for j, m in enumerate(notes):
        pad += e * pad_voice(hz(m), i * 10 + j) * (0.9 if j == 0 else 0.55)
# breathe: a slow swell so the bed never sits flat
pad *= 0.8 + 0.2 * np.sin(2 * np.pi * t / 7.3) ** 2

# low drone on D, always there, swelling in the last act
drone = (np.sin(2 * np.pi * hz(38) * t) + 0.5 * np.sin(2 * np.pi * hz(50) * t + 1.3)) * (0.55 + 0.45 * np.clip((t - 43) / 12, 0, 1))


# heartbeat: a soft low thump, enters with the accusation, doubles under the build-up, stops at the hit
def thump(at, gain):
    out = np.zeros(N)
    i0 = int(at * SR)
    L = int(0.45 * SR)
    if i0 >= N:
        return out
    tt = np.arange(min(L, N - i0)) / SR
    f = 46 + 40 * np.exp(-tt * 28)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9) * gain
    out[i0 : i0 + len(s)] = s
    return out


beat = np.zeros(N)
x = 33.3
while x < 48.0:  # one beat a second, lub-dub
    beat += thump(x, 0.7) + thump(x + 0.24, 0.45)
    x += 1.0
x = 48.0
while x < 55.5:  # quickening, and louder toward the order
    g = 0.6 + 0.6 * (x - 48) / 7.5
    beat += thump(x, g) + thump(x + 0.2, g * 0.6)
    x += 0.75 if x < 52.9 else 0.5

# the hit on INVADE: a deep boom with a dark cluster ringing out
hit = np.zeros(N)
i0 = int(55.65 * SR)
tt = np.arange(N - i0) / SR
f = 38 + 60 * np.exp(-tt * 14)
hit[i0:] = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 1.6) * 1.4
for m in (D - 24, A - 24, D - 12, F):
    hit[i0:] += 0.12 * np.sin(2 * np.pi * hz(m) * tt) * np.exp(-tt * 0.9)

# high glints on chord tones every few seconds, very quiet
glint = np.zeros(N)
rng = np.random.default_rng(7)
for k, at in enumerate(np.arange(2.0, 54.0, 3.7)):
    i = max(j for j, c in enumerate(CHORDS) if c[0] <= at)
    m = CHORDS[i][1][1 + k % 3] + 24
    i0 = int(at * SR)
    tt = np.arange(int(2.5 * SR)) / SR
    s = np.sin(2 * np.pi * hz(m) * tt) * np.exp(-tt * 1.8) * (1 - np.exp(-tt * 200))
    glint[i0 : i0 + len(s)] += s[: N - i0] * 0.18

mix = 0.22 * pad + 0.32 * drone + 0.5 * beat + 0.55 * hit + glint
# fade in, fade out
mix *= np.clip(t / 2.5, 0, 1) * np.clip((LEN - t) / 3.5, 0, 1)
# gentle low-pass so nothing is bright (one-pole)
y = np.empty_like(mix)
a = np.exp(-2 * np.pi * 2600 / SR)
acc = 0.0
for i in range(0, N, 4800):  # block-wise for speed: vectorised one-pole via lfilter-like recursion
    blk = mix[i : i + 4800]
    out = np.empty_like(blk)
    for j, v in enumerate(blk):
        acc = (1 - a) * v + a * acc
        out[j] = acc
    y[i : i + 4800] = out
y /= np.max(np.abs(y)) + 1e-9
y *= 0.89
# stereo: pad and glints spread by a short delay on the right channel
d = int(0.011 * SR)
right = np.concatenate([np.zeros(d), y[:-d]]) * 0.5 + y * 0.5
stereo = np.stack([y, right], axis=1)
pcm = (np.clip(stereo, -1, 1) * 32767).astype("<i2")
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
print("music", LEN, "s")

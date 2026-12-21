"""Music + effects + narration for a JSON-defined film (src/films/<film>.json).

usage: python3 tools/film_audio.py <film> <video_in> <video_out> [music_gain_db]

Narration: public/films/<film>.mp3. Effects are placed from the shot list itself: a whoosh into every cut,
typewriter ticks as each lower third types on, a boom on every stamp and red map strip, a pop as each map
label lands. The music is synthesized here (no samples): a dark D-minor pad whose chords move through the
film, a low drone, a heartbeat that enters at music.beat and quickens toward music.hit, one low hit there,
then a quieter resolution to the end. It is ducked under the voice (the narration is the sidechain key).
"""
import json
import subprocess
import sys
import wave

import numpy as np

film, video_in, video_out = sys.argv[1], sys.argv[2], sys.argv[3]
music_db = float(sys.argv[4]) if len(sys.argv) > 4 else -4.0
F = json.load(open(f"src/films/{film}.json"))
LEN = F["len"]
SHOTS = F["shots"]
import os
VO = os.environ.get("VO", f"public/films/{film}.mp3")
OUT = f"out/{film}"

# ------------------------------------------------------------------ cues from the shot list
ev = []
E = lambda k, t: ev.append((k, max(0.0, t)))
stamps = []
for sh in SHOTS:
    s = sh["s"]
    if s > 0:
        E("wh", s - 0.6)
    for lt in sh.get("lts", []):
        for i in range(6):
            E("tick", s + lt[2] + 0.45 + i * 0.075)
    if sh.get("stamp"):
        E("boom", s + sh["stamp"]["at"])
        stamps.append(s + sh["stamp"]["at"])
    for st in sh.get("strips", []):
        if st.get("red"):
            E("boom", s + st["at"])
            stamps.append(s + st["at"])
        else:
            E("pop", s + st["at"])
    for q in sh.get("pins", []) + sh.get("tags", []):
        E("pop", s + q["at"])
    for b in sh.get("blasts", []):
        E("pop", s + b["at"])
M = F.get("music", {})
HIT = M.get("hit", stamps[len(stamps) // 2] if stamps else LEN * 0.75)
BEAT = M.get("beat", HIT * 0.55)

# ------------------------------------------------------------------ music
SR = 48000
N = int(SR * LEN)
t = np.arange(N) / SR
hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
D, Fn, A, Bb, G, C, Cs, E_ = 62, 65, 69, 58, 55, 60, 61, 64
BEFORE = [[D - 12, Fn, A, D], [Bb - 12, D, Fn, Bb], [G - 12, Bb, D, G], [D - 12, Fn, A, D], [Bb - 12, D, Fn, A], [G - 12, Bb, D, Fn], [D - 12, Fn, A, C], [Bb - 12, D, Fn, Bb], [A - 12, Cs, E_, A]]
AFTER = [[D - 12, Fn, A, D], [Bb - 12, D, Fn, A], [G - 12, Bb, D, G], [D - 12, Fn, A, D]]
step = HIT / len(BEFORE)
CHORDS = [(i * step, c) for i, c in enumerate(BEFORE)]
rest = max(1.0, LEN - HIT)
CHORDS += [(HIT + i * rest / len(AFTER), c) for i, c in enumerate(AFTER)]
XF = 1.6


def env_for(i):
    s = CHORDS[i][0]
    e = CHORDS[i + 1][0] if i + 1 < len(CHORDS) else LEN + 1
    return np.minimum(np.clip((t - s + XF / 2) / XF, 0, 1), np.clip((e - t + XF / 2) / XF, 0, 1)) ** 1.5


def pad_voice(f, seed):
    out = np.zeros(N)
    rng = np.random.default_rng(seed)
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
pad *= 0.8 + 0.2 * np.sin(2 * np.pi * t / 7.3) ** 2
swell = np.clip((t - (HIT - 12)) / 12, 0, 1) * np.clip(1 - (t - HIT - 2) / 6, 0.4, 1)
drone = (np.sin(2 * np.pi * hz(38) * t) + 0.5 * np.sin(2 * np.pi * hz(50) * t + 1.3)) * (0.55 + 0.45 * swell)


def thump(at, gain):
    out = np.zeros(N)
    i0 = int(at * SR)
    if i0 >= N:
        return out
    tt = np.arange(min(int(0.45 * SR), N - i0)) / SR
    f = 46 + 40 * np.exp(-tt * 28)
    out[i0 : i0 + len(tt)] = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9) * gain
    return out


beat = np.zeros(N)
x = BEAT
q = BEAT + (HIT - BEAT) * 0.6
while x < HIT - 0.15:
    if x < q:
        beat += thump(x, 0.7) + thump(x + 0.24, 0.45)
        x += 1.0
    else:
        g = 0.6 + 0.6 * (x - q) / max(0.1, HIT - q)
        beat += thump(x, g) + thump(x + 0.2, g * 0.6)
        x += 0.75 if x < HIT - 2.5 else 0.5
hit = np.zeros(N)
i0 = int(HIT * SR)
tt = np.arange(N - i0) / SR
f = 38 + 60 * np.exp(-tt * 14)
hit[i0:] = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 1.6) * 1.4
for m in (D - 24, A - 24, D - 12, Fn):
    hit[i0:] += 0.12 * np.sin(2 * np.pi * hz(m) * tt) * np.exp(-tt * 0.9)
glint = np.zeros(N)
for k, at in enumerate(np.arange(2.0, LEN - 4, 3.7)):
    i = max(j for j, c in enumerate(CHORDS) if c[0] <= at)
    m = CHORDS[i][1][1 + k % 3] + 24
    j0 = int(at * SR)
    tt = np.arange(int(2.5 * SR)) / SR
    s = np.sin(2 * np.pi * hz(m) * tt) * np.exp(-tt * 1.8) * (1 - np.exp(-tt * 200))
    glint[j0 : j0 + len(s)] += s[: N - j0] * 0.18
mix = 0.22 * pad + 0.32 * drone + 0.5 * beat + 0.55 * hit + glint
mix *= np.clip(t / 2.5, 0, 1) * np.clip((LEN - t) / 3.5, 0, 1)
y = np.empty_like(mix)
a = np.exp(-2 * np.pi * 2600 / SR)
acc = 0.0
for i, v in enumerate(mix.tolist()):
    acc = (1 - a) * v + a * acc
    y[i] = acc
y /= np.max(np.abs(y)) + 1e-9
y *= 0.89
d = int(0.011 * SR)
right = np.concatenate([np.zeros(d), y[:-d]]) * 0.5 + y * 0.5
pcm = (np.clip(np.stack([y, right], axis=1), -1, 1) * 32767).astype("<i2")
raw = f"{OUT}/music_raw.wav"
with wave.open(raw, "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(pcm.tobytes())
music = f"{OUT}/music.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", "aecho=0.8:0.7:90|170|260:0.32|0.22|0.14,highpass=f=30", music], check=True)

# ------------------------------------------------------------------ mix
SFX = {"wh": "out/sfx/whoosh.n.wav", "boom": "out/sfx/boom.n.wav", "tick": "out/sfx/tick.n.wav", "pop": "out/sfx/pop.n.wav"}
GAIN = {"wh": -15, "boom": -11, "tick": -17, "pop": -15}
inputs, fc, labels = [], [], []
for n, (k, at) in enumerate(ev, start=1):
    inputs += ["-i", SFX[k]]
    ms = int(at * 1000)
    fc.append(f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=pad_dur=0.2,volume={GAIN[k]}dB,adelay={ms}|{ms}[s{n}]")
    labels.append(f"[s{n}]")
vi = len(ev) + 1
mi = vi + 1
graph = ";".join(
    fc
    + [
        f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0[sfx]",
        "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][key]",
        f"[{mi}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={music_db}dB[m]",
        "[m][key]sidechaincompress=threshold=0.05:ratio=2:attack=40:release=600:knee=4[duck]",
        "[v][sfx][duck]amix=inputs=3:normalize=0,alimiter=limit=0.89[a]",
    ]
)
subprocess.run(
    ["ffmpeg", "-y", "-loglevel", "error", "-i", VO, *inputs, "-i", video_in, "-i", music, "-filter_complex", graph,
     "-map", f"{vi}:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(LEN), "-movflags", "+faststart", video_out],
    check=True,
)
print("events", len(ev), "hit", round(HIT, 2), "beat", round(BEAT, 2))

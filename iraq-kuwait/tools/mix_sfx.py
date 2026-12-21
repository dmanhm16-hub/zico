"""Mix synthesized effects under the narration (a bash/Python port of tools/mix_sfx.ps1).

usage: python3 tools/mix_sfx.py <video_in> <video_out> [<music.wav> <music_gain_db>]
Writes out/sfx_stem.wav (effects alone) and muxes narration + effects (+ music, ducked under the voice) onto the
video (video stream copied).
Event times are seconds into the narration; they follow the cuts and overlays in src/kuwait/KuwaitFilm.tsx.
"""
import subprocess
import sys

LEN = 62.1
SFX = {"wh": "out/sfx/whoosh.n.wav", "boom": "out/sfx/boom.n.wav", "tick": "out/sfx/tick.n.wav", "pop": "out/sfx/pop.n.wav"}
GAIN = {"wh": -15, "boom": -11, "tick": -17, "pop": -15}  # dB, so effect peaks sit about 8 dB under the voice
DUR = {"wh": 0.9, "boom": 1.8, "tick": 0.035, "pop": 0.12}

ev = []
E = lambda k, t: ev.append((k, max(0.0, t)))

# a soft whoosh ending on each cut
for c in [4.62, 8.1, 14.55, 18.75, 23.4, 33.2, 37.6, 43.42, 48.0, 52.9, 57.78]:
    E("wh", c - 0.6)
# booms on the stamps and the last strip
for t in [46.215, 55.65, 59.67]:
    E("boom", t)
# typewriter ticks while each lower third types on (from at + 0.45 s)
for at in [0.25, 2.3, 8.35, 10.95, 14.85, 17.15, 20.75, 24.8, 29.4, 33.5, 35.55, 43.72, 48.3, 51.35, 53.2]:
    for i in range(6):
        E("tick", at + 0.45 + i * 0.075)
# the chart drawing down
for i in range(11):
    E("tick", 25.05 + i * 0.35)
# pops when map labels land
for t in [4.75, 5.82, 6.09, 37.75, 38.51, 41.69, 58.34, 60.0]:
    E("pop", t)

inputs, fc, labels = [], [], []
for n, (k, t) in enumerate(ev, start=1):
    inputs += ["-i", SFX[k]]
    ms = int(t * 1000)
    fc.append(f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,apad=pad_dur=0.2,volume={GAIN[k]}dB,adelay={ms}|{ms}[s{n}]")
    labels.append(f"[s{n}]")
mix = f"{''.join(labels)}amix=inputs={len(labels)}:normalize=0"

video_in, video_out = sys.argv[1], sys.argv[2]
music = sys.argv[3] if len(sys.argv) > 3 else None
music_db = float(sys.argv[4]) if len(sys.argv) > 4 else -4.0
stem_graph = ";".join(fc + [f"{mix},atrim=0:{LEN}[a]"])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "public/narration.mp3", *inputs, "-filter_complex", stem_graph, "-map", "[a]", "-t", str(LEN), "out/sfx_stem.wav"], check=True)
vi = len(ev) + 1  # index of the video input
if music:
    mi = vi + 1
    # the music dips a few dB whenever the voice speaks (the narration is the sidechain key)
    tail = [
        f"{mix}[sfx]",
        "[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][key]",
        f"[{mi}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={music_db}dB[m]",
        "[m][key]sidechaincompress=threshold=0.05:ratio=2:attack=40:release=600:knee=4[duck]",
        "[v][sfx][duck]amix=inputs=3:normalize=0,alimiter=limit=0.89[a]",
    ]
    extra = ["-i", music]
else:
    tail = [
        f"{mix}[sfx]",
        "[0:a]aformat=sample_rates=48000:channel_layouts=stereo[v]",
        "[v][sfx]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]",
    ]
    extra = []
full_graph = ";".join(fc + tail)
subprocess.run(
    ["ffmpeg", "-y", "-loglevel", "error", "-i", "public/narration.mp3", *inputs, "-i", video_in, *extra, "-filter_complex", full_graph,
     "-map", f"{vi}:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(LEN), "-movflags", "+faststart", video_out],
    check=True,
)
print("events", len(ev))

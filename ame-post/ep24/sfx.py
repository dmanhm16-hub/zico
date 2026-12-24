# Ambience of episode 24, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: 0 for k in T}; LV.update(office=.45, arrive=.45, letter_cu=.2, hall=.4, scale=.25, why=.35, leave=.35, rin=.35, rin2=.35, rin3=.3, start=.35, drops=.55, search=.6, drops2=.7, hum=.35, teacher=.35, teacher2=.35, ticket=.35, alone_t=.3, night=.3, shower=.55, rush=.7, door=.2, sing=.15, epi_office=.35, epi_window=.2, closing=.4)
IN = {"office", "arrive", "hall", "scale", "why", "leave", "rin", "rin2", "rin3", "start", "teacher", "teacher2", "ticket", "alone_t", "door", "sing", "epi_office", "epi_window"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
def pno(q, d=2.6, v=92, prog=0):  # a real piano note
    import mido, subprocess, tempfile, soundfile as _sf
    mf = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.Message("program_change", program=prog)); tr.append(mido.Message("note_on", note=q, velocity=v, time=10)); tr.append(mido.Message("note_off", note=q, time=int(d * 960)))
    with tempfile.TemporaryDirectory() as D:
        mf.save(D + "/a.mid"); subprocess.run(["fluidsynth", "-ni", "-q", "-g", "1.0", "-r", str(SR), "-F", D + "/a.wav", "/usr/share/sounds/sf2/FluidR3_GM.sf2", D + "/a.mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); y, _ = _sf.read(D + "/a.wav")
    y = y.mean(1)[: int((d + 1.2) * SR)]; return y / max(1e-6, np.abs(y).max())
b0 = T["scale"]["lines"][0]["b"] + T["scale"]["t0"]
for i, q in enumerate([60, 62, 64, 65, 67]): P(pno(q, .7), b0 + .45 + i * .4, .4)
for u in (2.6, 3.25): P(clack(), b0 + u, .3); P(knock(), b0 + u, .16)
P(pno(69, 2.2), T["fb_teach"]["t0"] + T["fb_teach"]["lines"][0]["b"] - 1.4, .3)
for s_, i_, q in (("drops", 1, 72), ("drops", 2, 76)): P(pno(q, .8, prog=12), T[s_]["t0"] + T[s_]["lines"][i_]["b"] + .1, .34)
P(pno(69, 4.5, 104), T["la"]["t0"] + .9, .62); P(pno(81, 3.5, 60), T["la"]["t0"] + 1.0, .12)
P(pno(69, 3.5), T["after"]["t0"] + T["after"]["lines"][1]["b"] - 2.2, .36)
bed({"title": .5, "village": .8, "sunny": 1.1, "wings": .5, "stage": .5, "crowd": .6, "stuck": .2, "join": .6, "clap": .8, "meet": .3, "after": .6, "epi_window": .3, "credits": .5}, 170, 820, .010)
cues({"stage": [(.2, "step*4:.4")], "drops": [(.6, "drop*3:.5")], "rush": [(.1, "step*8:.6")], "join": [(.2, "clap:.4")], "all": [(T["all"]["d"] - 1.2, "clap:.5")], "clap": [(.2, "clap*3:.9"), (2.4, "clap*2:.7")], "after": [(.4, "bird:.4")], "epi_window": [(9, "bird:.4")], "credits": [(3, "bird:.5")]})

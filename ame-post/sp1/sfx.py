# Ambience of special 1, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: .5 for k in T}; LV.update(village=.8, title=.6, kei=.7, kei_try=.6, fb_valley=.7, fb_swim=.9, fb_fever=.95, fb_adults=.85, fb_quiet=.7, fb_build=.4, fade=.3, ten_steps=.25, hello=.12, closing=.5)
for k in "fb_meet fb_wake fb_town yuta two play plaque epi_window credits".split(): LV[k] = 0
IN = {"office", "silence", "tiny", "sender", "wait_poko", "fb_hollow", "fb_rain", "fb_first", "office2", "go", "epi_office"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
bed(dict(fb_valley=.8, fb_shout=.6, fb_stones=.9, fb_rule=.9, fb_swim=2.4, fb_arrive=.8, fb_read=.7, fb_many=1.1, fb_fever=1.6, fb_adults=1.2, fb_quiet=1.2, fb_build=1, fb_meet=.8, fb_wake=.7, play=.5, plaque=.7), 300, 1700, .011)
cues({"village": [(.8, "chime")], "fb_swim": [(5.2, "splash"), (7, "splash:.8"), (9, "splash:.7")], "fb_fever": [(.2, "thunder", .6)], "fb_adults": [(.3, "thunder", .45)], "fb_build": [(1.2, "clack*5"), (3.4, "clack*4")], "fb_meet": [(.4, "bird"), (4.6, "bird")], "fb_town": [(.6, "bird"), (2, "gong", .5)], "yuta": [(.3, "bird")], "two": [(1, "bird")], "park": [(.3, "step*4")], "epi_office": [(.4, "pop"), (.7, "spark")], "plaque": [(.6, "bird")], "credits": [(2, "bird"), (8, "bird"), (13, "bird")]})

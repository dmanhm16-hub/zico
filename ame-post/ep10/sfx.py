# Ambience of episode 10, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: .5 for k in T}; LV.update({k: 0 for k in ("fb_ball", "fb_noise", "fb_more", "fb_last", "seasons", "fb_swing", "fb_carve", "girl", "play", "epi_window", "credits")}); LV.update(office=.4, letter=.4, ask=.4, title=.4, fb_cry=.55, laugh=.25, thanks=.15, epi_office=.3, closing=.4, peel2=.3, write=.3, board_cu=.2)
IN = {"office", "letter", "ask", "epi_office"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
bed(dict(fb_ball=.5, fb_noise=.4, fb_more=.7, fb_last=.8, seasons=.9, fb_swing=.5, girl=.5, play=.5, epi_window=.4, credits=.4), 220, 900, .006)
cues({"arrive": [(.8, "clack", .4)], "fb_ball": [(.6, "bird"), (1.4, "taiko", .4)], "fb_noise": [(.4, "clap")], "fb_last": [(1, "cricket"), (4, "cricket")], "seasons": [(.4, "bird"), (2.4, "cicada")], "fb_swing": [(.4, "cicada"), (3, "cicada")], "fb_carve": [(.5, "clack"), (1.1, "clack"), (1.7, "clack"), (3, "cricket")], "write": [(.5, "paper")], "girl": [(.4, "bird"), (2, "bird")], "play": [(2, "bird"), (5, "bird")], "epi_window": [(.8, "bird"), (12, "chime", .5)], "credits": [(2, "bird"), (6, "bird"), (12, "bird")]})

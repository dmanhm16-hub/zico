# Ambience of episode 8, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: 0 for k in T}; LV.update(letter=.4, explain=.4, who=.4, poko_come=.25, fade=.2, epi_office=.3, closing=.15)
IN = {"letter", "explain", "who", "epi_office"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
bed(dict(ship=1.3, ship2=1.1, ship3=1.1, edge=.8, yoru=.7, hiru=.7, yui_step=.7, fade=.7, sorry=.6, sorry2=.5, yoru_cry=.6, thanks=.6, thanks2=.6, handover=.6, half=.7, town2=.9, title=.6, credits=.5), 140, 700, .012)
bed(dict(night=.7, stars=.6, bus=.5, rider=.5, wave=.5, epi_window=.5, fb_bye=.4), 220, 900, .007)
cues({"village": [(.6, "chime")], "town1": [(.4, "bird"), (1.6, "bird"), (3, "bird"), (4.6, "bird")], "town3": [(.4, "bird"), (2.4, "bird")], "town2": [(.3, "splash:.5")], "fb_hate": [(4.6, "heart")], "ship": [(4.5, "splash"), (7, "splash:.7")], "ship3": [(2, "splash:.6")], "thanks": [(1.2, "ping"), (2, "ping"), (2.8, "ping")], "night": [(.8, "cricket"), (3.4, "cricket")], "stars": [(3.5, "cricket")], "bus": [(3.5, "cricket")], "rider": [(1, "engine")], "wave": [(.2, "engine"), (2.6, "engine:.6")], "morning": [(1.6, "bird"), (4, "bird")], "epi_window": [(.4, "engine"), (3, "cricket"), (10, "cricket"), (15, "cricket")], "credits": [(2, "cricket"), (8, "cricket"), (13, "cricket")]})

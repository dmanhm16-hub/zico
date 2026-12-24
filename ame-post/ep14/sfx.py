# Ambience of episode 14, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: 0 for k in T}; LV.update(title=.4, essay=.35, kei_tell=.35, kei_sad=.4, kei_lunch=.35, letter=.35, letter_cu=.25, kon=.35, ky_tell=.35, kei_go=.35, station=.45, train_meet=.45, train_tell=.4, train_face=.3, path=.6, frog=.5, hear=.45, see=.4, realize=.35, hands=.3, watch=.6, bad=1, bad2=1, run=1, train_run=1, brake=.8, riders=.55, shout=.5, riders2=.35, fix=.15, epi_office=.35, closing=.35)
IN = {"essay", "kei_tell", "kei_sad", "kei_lunch", "letter", "kon", "ky_tell", "kei_go", "fb_sleep", "fb_door", "home", "essay2", "epi_office"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
bed(dict(train_run=1.6, brake=.8, bad=.7, run=.8, **{"pass": 1.0}), 150, 700, .01)
cues({"see": [(1.2, "ping:.7"), (3.3, "ping:.7")], "watch": [(3.4, "ping:.5")], "train_face": [(4.5, "engine:.5")], "fix": [(3.5, "clack:.5"), (5.2, "clack:.5"), (7, "bird:.6")], "pass": [(2.5, "train")], "walk_home": [(1.5, "bird"), (6, "bird"), (12, "bird")], "home": [(1, "bird:.6")], "credits": [(1, "train:.6"), (7, "bird"), (12, "bird")]})

# Ambience of episode 12, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: 0 for k in T}; LV.update(village=.25, title=.5, office=.4, letter=.4, letter_cu=.3, ask=.4, tome=.3, koi=.25, koi2=.25, tome_tell=.25, fb_rain=.5, fb_grow=.45, fb_leave=.4, box=.25, silent=.25, decide=.25, kids=.45, mike=.4, try1=.4, try2=.4, try3=.45, patch=.35, kashiwa=.4, wind_idea=.35, send=.45, city=.55, climb=.4, top=.25, ken_come=.18, ken_letter=.15, son=.1, epi_office=.3, closing=.4)
IN = {"office", "letter", "letter_cu", "ask", "tome", "koi", "koi2", "tome_tell", "box", "silent", "decide", "epi_office"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
bed(dict(top=.5, ken_come=.4, wind=1.2, fly=1.3, fly2=1.2, sky=1.2, cheer=.7, epi_window=.6, credits=.7), 240, 1000, .009)
cues({"village": [(1, "bird"), (2.8, "bird")], "fly": [(2, "bird"), (4, "bird")], "sky": [(1, "bird")], "cheer": [(.6, "bird"), (4, "bird")], "mochi": [(.5, "bird")], "climb": [(3, "step*6")], "credits": [(2, "bird"), (6, "bird"), (12, "bird")]})

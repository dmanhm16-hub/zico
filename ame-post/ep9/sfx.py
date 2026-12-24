# Ambience of episode 9, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: 0 for k in T}; LV.update(rain=.4, letter=.4, matu=.4, station=.45, meet=.4, story1=.25, story2=.35, story3=.3, half=.35, tell=.35, stand=.4, run=.55, epi_office=.3, closing=.4)
IN = {"rain", "matu", "epi_office"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
bed(dict(village=.5, sign=.5, fb_shop=.5, fb_candy=.4, fb_eat=.4, fb_gone=.8, closing_shop=.5, call=.5, look=.4, know=.4, pay=.4, crowd=.7, epi_window=.4, credits=.4), 220, 900, .006)
cues({"village": [(1, "bird"), (2.6, "bird"), (5, "bird")], "shop": [(.2, "windbell")], "ume": [(1.4, "pop")], "sign": [(1, "bird")], "ledger_cu": [(.3, "paper")], "fb_shop": [(.5, "windbell"), (3, "bird")], "fb_gone": [(2.4, "wind", .6)], "station": [(.6, "bell", .5)], "call": [(.1, "step"), (.35, "step"), (.6, "step")], "closing_shop": [(1, "windbell", .7)], "last_line": [(2.4, "paper")], "yay": [(2.6, "windbell")], "crowd": [(.3, "clap")], "epi_window": [(.6, "bird"), (9, "windbell"), (15, "chime", .5)], "credits": [(3, "windbell"), (10, "windbell")]})

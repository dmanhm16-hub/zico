# Ambience of episode 20, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: 0 for k in T}; LV.update(village=.8, office=.5, found=.45, found2=.4, ky_name=.4, mukashi=.4, shi=.4, promise=.4, home=.35, home2=.35, tome=.6, ume=.6, gen=.6, many=.6, street=.2, zu=.2, meaning=.4, town=.35, epi_office=.35, closing=.4)
IN = {"office", "found", "found2", "ky_name", "mukashi", "shi", "promise", "home", "home2", "epi_office"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
bed({"title": .5, "gen": .9, "fb_mother": .5, "fb_friend": .5, "bench": .5, "fb_bench": .5, "whole": .5, "hurry": .5, "shout": .4, "ask_hy": .4, "fade": .7, "dont": .4, "epi_window": .5, "credits": .4}, 170, 820, .010)
cues({"office": [(.3, "paper*3:.5")], "home": [(.1, "step*3:.6")], "tome": [(.3, "door:.6")], "fb_mother": [(.6, "cricket:.5"), (5, "cricket:.5")], "fb_friend": [(3, "cicada:.3")], "fade": [(1, "cricket:.5"), (6, "cricket:.5")], "card": [(.1, "door:.5")], "rewrite": [(5.5, "paper:.4")], "town": [(1.5, "bell:.3")], "epi_window": [(2, "bird:.6"), (8, "cricket:.5")], "credits": [(2, "cricket:.4"), (9, "bird:.6"), (14, "cricket:.4")]})

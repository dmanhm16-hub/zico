# Ambience of episode 13, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: 0 for k in T}; LV.update(village=.5, fling=.5, title=.5, office=.4, knock=.55, who=.4, explain=.4, hit=.35, whose=.4, fb_egg=.25, fb_phone=.25, fb_yell=.25, feel=.35, quest=.4, town=.45, mike=.4, hide=.5, baka=.4, baka2=.4, fb_storm=.5, advice=.4, park=.5, sit=.6, tell=.45, crack=.35, yuta_see=.4, still=.35, go=.4, shop=.3, find=.55, ask=.4, why=.35, jar=.3, cry=.35, love=.2, ma_word=.1, epi_office=.3, closing=.4)
IN = {"office", "who", "explain", "hit", "whose", "fb_egg", "fb_phone", "fb_yell", "feel", "quest", "shop", "epi_office"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
bed(dict(fb_storm=1.2, hug=.6, credits=.5), 240, 1000, .008)
cues({"fling": [(1.5, "splash")], "town": [(.8, "pop:.4"), (2, "pop:.4"), (5, "ping:.4"), (7.5, "ping:.4")], "mike": [(.8, "pop:.5"), (2, "pop:.5")], "bloom": [(4.5, "spark")], "hug": [(3, "bird"), (5, "bird")], "credits": [(2, "bird"), (6, "bird"), (12, "bird")]})

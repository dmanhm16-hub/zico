# Ambience of special 2, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: .5 for k in T}; LV.update(village=.8, title=.6, run=.8, weak=.3, water=.12, ha_look=.05, knock=.15, open=.15, faces=.08, closing=.5, fb_birth=.4, fb_listen=.12)
for k in "fb_crown fb_clap fb_say yuta_say crown jar_light rainbow party mama_home cake sota_smile epi_window credits".split(): LV[k] = 0
IN = {"office", "rain_in", "read", "why", "jar", "sota", "memo", "sota2", "one_more", "late", "ky_ok", "knock", "fb_birth", "epi_office", "epi_crown"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
cues({"village": [(.8, "chime")], "title": [(1.4, "pop"), (2.6, "pop"), (3.8, "pop")], "rain_in": [(2.6, "ping"), (3.6, "ping"), (4.6, "ping")], "read": [(.2, "paper")], "fb_crown": [(.4, "clap")], "fb_say": [(.3, "cricket"), (4, "cricket")], "ha_look": [(2, "step*8", .6)], "crown": [(6.2, "spark")], "rainbow": [(.4, "bird"), (3, "bird"), (6, "bird")], "party": [(.4, "bird"), (7, "bird")], "cake": [(.5, "spark", .6)], "fb_listen": [(3.4, "heart")], "epi_window": [(2, "wind")], "credits": [(2, "bird"), (8, "bird"), (13, "bird")]})

# Ambience of episode 15, run by mix.py; one-shot cues are in story.py (fx / fe)
LV = {k: 0 for k in T}; LV.update(village=.7, sasa=.5, aoi=.5, ky_river=.45, aoi_tell=.45, aoi_scared=.55, letters=.4, letter_h=.2, letter_o=.2, same=.35, grow=.6, climb=.4, town_up=.6, wet=.7, station=.5, natsu=.4, silence=.5, aoi_say=.35, natsu_say=.3, hug=.25, curtain=.2, tanzaku=.1, epi_office=.35, closing=.4)
IN = {"letters", "same", "epi_office"}; DUCK = .6
exec(open(os.path.join(os.path.dirname(EP), "autosfx.py")).read())
bed(dict(climb=1.2, roar=2.0, practice=.6, ushi=.6, hk_tell=.5, kasa_come=1.4, relief=.8, relief2=.6, boat=1.2, cross=2.0, ori_meet=.7, ori_read=.5, ori_ask=.5, idea=.7, bridge=1.1, slide=1.0), 200, 900, .012)
cues({"above": [(1.2, "spark:.6"), (4, "spark:.6")], "cross": [(1.6, "splash:.6"), (3.6, "splash:.6")], "wet": [(1, "up:.4")], "face": [(2, "spark:.6"), (4.5, "spark:.6")], "fall": [(1.5, "spark:.5"), (3, "pop:.4"), (4, "pop:.4")], "secret2": [(6.5, "spark*2")], "credits": [(2, "cricket"), (7, "cricket"), (12, "cricket")]})

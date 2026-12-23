# Ambience levels and sound cues of episode 1, run by mix.py
LV = dict(village=1.1, tree=1, title=.8, office_wide=.32, leaf_gag=.3, past_door=1.5, drop_letter=.35, office_rule=.3, town_walk=.9, tome=.32, mike=.32, windows=.7, last_letter=.75, office_back=.24, office_go=.2, run_hill=.85, haru_wait=.8, haru_talk=.6, fb_storm=1.6, fb_leaf=1.2, fb_bridge=1.35, haru_after=.55, forest=.6, fading=.32, bridge_wind=.7, wet=.9, leaf_again=.75, memory=1.4, reveal=.45, letter_open=.22, rainbow=0, epi_office=0, epi_walk=.55, epi_window=.6, closing=.35, credits=0)
IN = {"office_wide", "leaf_gag", "office_rule", "tome", "mike", "office_back", "office_go", "epi_window"}
P(chime([74, 78, 81, 86]), ln("tree", 0, 2.7), .5); [P(whoosh(.9), ln("tree", 1, .2 + i * .6), .12, -.6 + i * .3) for i in range(5)]
[P(drop(700 + 90 * i), t0("title", 1.1 + i * .17), .16, -.5 + i * .16) for i in range(7)]; P(chime([74, 81, 86, 90, 93]), t0("title", 2.5), .45)
L2 = T["office_wide"]["lines"][2]; ld = L2["b"] - L2["a"]; P(pop(), ln("office_wide", 2, ld * .72), .22); P(chime([81, 86, 90]), ln("office_wide", 2, ld * .74), .3)
P(pop(), le("leaf_gag", 1, -1.05), .3); P(whoosh(.3, (400, 1400)), le("leaf_gag", 1, -.95), .35)
P(thunder(), t0("past_door", 1.25), .5); P(thunder(), t0("past_door", 7.5), .38); P(door(), le("past_door", 0, -1.5), .5)
[P(chime([q], g=.1, d=2.4), ln("drop_letter", 1, o), .6, pn) for q, o, pn in ((86, .1, -.4), (90, 1.2, .4), (93, 2.4, 0))]; [P(drop(900 + 500 * rng.random()), ln("drop_letter", 2, 2 + i * .23), .07, rng.uniform(-.7, .7)) for i in range(14)]; P(chime([74, 78, 81, 85, 86, 90]), ln("drop_letter", 2, 4), .4); [P(paper(), ln("drop_letter", 2, 4.4 + i * .5), .09, rng.uniform(-.6, .6)) for i in range(5)]
steps(le("office_rule", 2, -.7), end("office_rule"), .24, .3, False); P(bell(), end("office_rule", -.35), .5)
steps(t0("town_walk"), end("town_walk"), 1 / 1.55 / 2, .16); P(bell(), t0("tome", .1), .35); P(paper(), ln("tome", 0, -.6), .3); P(chime([81, 85, 88]), ln("tome", 1, -.3), .35)
P(paper(), ln("mike", 1, -.7), .3); P(pop(), ln("mike", 2, -.1), .25); [P(chime([74 + q], g=.09, d=1.4), t0("windows", 1.2 + i * .55), .5, rng.uniform(-.7, .7)) for i, q in enumerate((0, 4, 7, 12, 16, 19, 24, 12, 19, 24))]
P(paper(), t0("last_letter", .4), .3); [P(heart(), le("last_letter", 2, -2.2 + i * 1.1), .55) for i in range(2)]; P(chime([79, 83, 86]), le("last_letter", 2, -2.4), .28)
[P(heart(), ln("office_back", 1, -.2 + i * 1.1), .4) for i in range(3)]; steps(ln("office_go", 2, .15), end("office_go", .3), .2, .3, False); P(bell(), end("office_go", -.25), .5)
steps(t0("run_hill"), end("run_hill"), 1 / 5.4, .17); [P(splash(.6), t0("run_hill", .62 + i * 2.02), .16) for i in range(5) if .62 + i * 2.02 < T["run_hill"]["d"]]
steps(ln("haru_wait", 1, -2), ln("haru_wait", 1, -.3), .3, .2); P(pop(), ln("haru_wait", 2, -.05), .16); P(paper(), ln("haru_talk", 1, -.2), .22)
P(thunder(), t0("fb_storm", .85), .34); P(thunder(), ln("fb_storm", 1, -.4), .24); P(wind(end("fb_storm") - t0("fb_storm")), t0("fb_storm"), .09); P(whoosh(.7, (400, 1600)), ln("fb_leaf", 0, .7), .3); P(chime([74, 78, 81]), ln("fb_leaf", 0, 1.6), .3)
[P(heart(), ln("haru_after", 1, .6 + i * 1.05), .5) for i in range(5)]; steps(t0("forest"), ln("forest", 3), .345, .14); [P(drop(1500 - 90 * i, .7), t0("fading", .8 + i * .62), .09, .2) for i in range(6)]
P(wind(6.5), le("bridge_wind", 0, -3.2), .34); P(whoosh(1.5, (400, 1500)), ln("bridge_wind", 1, -.9), .7, .3); steps(t0("bridge_wind"), le("bridge_wind", 0, -2.5), .36, .13, False); steps(le("wet", 0, -2.4), le("wet", 0, -1.4), .2, .22, False)
P(whoosh(.8, (400, 1700)), t0("leaf_again", .55), .45); P(heart(), ln("leaf_again", 1, .9), .38); P(heart(), ln("leaf_again", 1, 1.9), .42)
P(whoosh(1.8, (300, 3000)), ln("memory", 1, -1.6), .5); P(thunder(), ln("memory", 1, -.1), .4); P(thunder(), ln("memory", 2, .2), .3); P(splash(1.6, 1.4), ln("memory", 2, 3.2), .45); P(filt(wind(4), 900), ln("memory", 2, 3.4), .35)
[P(chime([q], d=2.2), ln("letter_open", 0, 2.1 + i * .75), .55) for i, q in enumerate((86, 90, 93))]; P(chime([74, 78, 81, 86, 90, 93, 98]), ln("letter_open", 1, -.8), .5)
P(drop(980, .9), ln("rainbow", 0, 1.9), .4); P(chime([74, 78, 81, 86, 90, 93, 98, 102], .09, 2.4), t0("rainbow", 3.5), .45); [P(bird(), t0("rainbow", 4.6 + i * 1.7), .035, (-.6, .5, .1, -.3)[i]) for i in range(4)]
[P(bird(), t0("epi_office", 1 + i * 3.4), .018, (.5, .3)[i % 2]) for i in range(5)]; P(bell(), t0("epi_office", .3), .45); steps(t0("epi_office", .4), ln("epi_office", 0, .1), .2, .22, False); [P(croak(), le("epi_office", 3, .1 + i * .4), .09) for i in range(2)]
steps(t0("epi_walk"), end("epi_walk"), .435, .13); [P(drop(1300), ln("epi_window", 1, 1.7 + i * .33), .16) for i in range(3)]; P(chime([81, 85, 88]), ln("epi_window", 3, 1.3), .3); P(door(), le("closing", 0, -.4), .3); P(bell(), le("closing", 0, .3), .35)

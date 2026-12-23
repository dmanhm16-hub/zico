# Ambience levels and sound cues of episode 6, run by mix.py
LV = dict(village=.8, kitchen=.5, title=.6, office_pink=.5, tick=.35, oremo=.3, shop=.45, setsu=.4, talk=.4, hands=.35, cannot=.4, arrive=.4, fb_tower=.8, fb_ha=.35, fb_laugh=.55, fb_years=.25, half=.35, regret=.4, not_late=.4, search=1, where=.85, run2=1, tower=.8, wait_se=.7, comes=.65, say_it=.5, strike=.35, remember=.3, umbrella=.35, walk_home=.3, forget=.12, closing=.4)
IN = {"kitchen", "office_pink", "tick", "oremo", "shop", "setsu", "talk", "hands", "cannot", "arrive", "fb_ha", "fb_years", "half", "regret", "not_late", "forget"}; DUCK = .62
exec(open(os.path.join(os.path.dirname(EP), "sfxkit.py")).read())
bed(dict(tower_day=.5, epi_window=.25, closing=.3, credits=.25), 220, 700, .008)
def ticks(a, b, g, p=.5, pan=0):
    t = a; i = 0
    while t < b - .1: P(tickk(2600 if i % 2 else 2050), t, g, pan); t += p; i += 1
P(chime(UP, .14, 2.6), t0("village", .8), .3); P(chime([86, 90, 93, 98], .12, 2), ln("village", 1, .4), .22); [P(pop(), t0("kitchen", .4 + i * .7), .1, -.1) for i in range(5)]; P(pop(), ln("kitchen", 1, -.2), .25); titlefx()
P(paper(), t0("office_pink", .5), .3, .3); P(paper(), t0("office_pink", 1.9), .25, .4); [P(heart(), ln("office_pink", 0, 2 + i * 1.0), .22) for i in range(2)]; P(chime([81, 86, 90], .1, 1.4), ln("office_pink", 1, 1.2), .25)
ticks(ln("tick", 0, -1), end("tick"), .4, pan=.2); ticks(t0("oremo"), end("oremo"), .3); P(paper(), ln("oremo", 1, -.5), .4); [P(paper(), ln("oremo", 1, 1 + i * .5), .12) for i in range(3)]
for s, g in (("shop", .34), ("setsu", .16), ("talk", .14), ("hands", .2), ("cannot", .22), ("arrive", .16), ("half", .14), ("regret", .16), ("not_late", .2), ("forget", .12), ("tomorrow", .12), ("everyday", .16)): ticks(t0(s), end(s), g, pan=.3)
P(door(), t0("arrive", .05), .4, .5); P(chime([93, 98], .07, 1), t0("arrive", .15), .25, .5); steps(t0("arrive", .1), t0("arrive", 1), .22, .3, False)
P(bigbell(), t0("fb_tower", .3), .28); steps(ln("fb_tower", 0, 1), le("fb_tower", 0, .2), .3, .25, True); [P(heart(), ln("fb_tower", 1, .4 + i * .9), .3) for i in range(3)]; P(chime([74, 70], .2, .8), le("fb_tower", 2, .1), .22); P(pop(), ln("fb_ha", 0, -.1), .3); P(chime([81, 86, 90, 93], .12, 2), ln("fb_laugh", 1, -.3), .28)
[P(chime([86, 90], .08, 1), ln("fb_years", 0, .2 + i * 1.1), .16) for i in range(4)]; P(whoosh(1.0, (300, 1500)), ln("fb_years", 3, -1.2), .2); P(heart(), ln("half", 3, .3), .3); P(heart(), ln("half", 3, 1.5), .3)
P(whoosh(.4, (300, 1800)), ln("not_late", 2, -.4), .3, .5); P(door(), ln("not_late", 2, -.3), .35, .6); steps(t0("search"), end("search"), .2, .3, True); steps(t0("run2"), end("run2"), .19, .32, True)
P(bigbell(), t0("tower", .6), .16); steps(t0("wait_se", 0), t0("wait_se", .8), .26, .3, True); P(whoosh(.6, (300, 1400)), ln("comes", 1, .4), .2); [P(heart(), ln("say_it", 1, -1.6 + i * 1.05), .32) for i in range(2)]; P(chime(UP, .1, 2.8), le("say_it", 1, .1), .35)
[P(bigbell(), ln("strike", 0, .5 + i * 2.2), .62 - i * .14) for i in range(3)]; P(chime(UP + [102], .1, 3), ln("strike", 0, .8), .35); ticks(ln("strike", 0, .7), end("umbrella"), .1, .5, .2)
[P(heart(), ln("remember", 3, .4 + i * 1.1), .3) for i in range(2)]; P(chime([86, 90, 93, 98], .1, 2.4), ln("remember", 3, 1), .32); P(whoosh(.5, (400, 2000)), t0("umbrella", .1), .22); steps(t0("walk_home"), end("walk_home"), .5, .14, True); P(chime([90, 93, 98], .1, 1.6), ln("walk_home", 3, -.2), .28)
P(chime([81, 78, 74], .2, 1.8), ln("forget", 0, 1), .2); P(paper(), ln("forget", 2, -.5), .3); [P(bigbell(), ln("tower_day", 1, .4 + i * 2.4), .4 - i * .1) for i in range(2)]; P(pop(), ln("everyday", 2, .3), .2)
[P(heart(), ln("everyday", 2, .8 + i * 1.0), .25) for i in range(2)]; P(pop(), le("epi_office", 0, .2), .35); P(chime([74, 78], .1, .8), le("epi_office", 0, .3), .2); ticks(t0("epi_window", .6), end("epi_window"), .14, 1.0); P(chime([81, 85, 88, 93], .14, 2.4), ln("epi_window", 2, .4), .35)
P(bell(), le("closing", 0, .3), .35); P(chime(UP + [102], .07, 2.2), ln("closing", 1, .1), .5)

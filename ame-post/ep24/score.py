# Cue sheet of episode 24, run by music.py (presets: see STY there). The song of the concert is the series theme;
# "hole" = the theme without the note A (la), "only" = nothing but the A: the piano plays one, the people sing the other.
isA = lambda n: bool(n) and n[0] == "A" and n[1] != "#"
FORM["hole"] = [(PA, [(R if isA(n) else n, d) for n, d in TA]), (PA2, [(R if isA(n) else n, d) for n, d in TA2])]
FORM["only"] = [(PA, [(n if isA(n) else R, d) for n, d in TA]), (PA2, [(n if isA(n) else R, d) for n, d in TA2])]
STY["pianohole"] = (72, "hole", lambda l: [("mel",0,1.1),("bass",0,.42)], .8, .1, 1.0)
STY["voice1"] = (72, "only", lambda l: [("mel",53,1.25)], .8, .1, .8)
STY["voices"] = (72, "only", lambda l: [("mel",52,1.25),("mel3",52,.9),("mel",53,.8,-1)], .95, .1, 1.2)
STY["hallband"] = (72, "hole", lambda l: [("mel",0,1.0),("arp",46,.45),("pad",49,.6,0,(.25,1)),("bass",42,.6,0,(.25,1)),("mel",48,.5,0,(.5,1))], .8, .1, 1.6)
STY["hum"] = (72, "theme", lambda l: [("mel",53,1.2)], .7, .2, 1.0)
jobs = [M("01", "open", .6, end("title") - .2, lead=11), M("02", "funny", "office", "arrive"), M("03", "sad", "letter_cu", "letter_cu", form="autumn"), M("04", "tender", "hall", "hall", form="b"), M("05", "sad", "why", "why"), M("06", "memory", "fb_teach", "fb_alone"), M("07", "piano", "lonely", "leave", key=2, form="autumn"), M("08", "talk", "rin", "rin2"), M("09", "tender", "rin3", "rin3", form="spring"), M("10", "play", "start", "start"), M("11", "funny", "drops", "search"), M("12", "sad", "drops2", "drops2", key=-2),
 M("13", "hum", T["hum"]["t0"] + T["hum"]["lines"][0]["b"] - .3, "hum"), M("14", "tender", "teacher", "ticket", form="autumn"), M("15", "piano", "alone_t", "alone_t"), M("16", "sad", "night", "night", key=2), M("17", "walk", "sunny", "sunny"), M("18", "tender", "wings", "wings", form="b", key=2),
 M("19", "pianohole", "play1", "play1"), M("20", "run", "shower", "rush"), M("21", "voice1", T["door"]["t0"] + T["door"]["lines"][0]["b"] - 1.4, "door"), M("22", "pianohole", "play2", "play2"), M("23", "voice1", "play2", "play2"), M("24", "hallband", "all", "all"), M("25", "voices", "all", "all"),
 M("26", "window", line("la", 0) + .2, "la"), M("27", "fest", "clap", "clap"), M("28", "piano", "meet", "meet", key=2), M("29", "tender", "why2", "after", form="spring"),
 M("30", "funny", "epi_office", "epi_office"), M("31", "window", "epi_window", end("closing") - 1.6), M("32", "credits", end("closing") - 1.6, TL["total"] - .1)]

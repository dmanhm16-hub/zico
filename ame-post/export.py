"""timeline.json -> output/*.srt and the chapter list for the description."""
import sys, json
TL = json.load(open(f"{sys.argv[1]}/timeline.json")); ts = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t // 60 % 60, t % 60, round(t % 1 * 1000) % 1000)
for lang in ("ja", "vi"):
    with open(f"output/subtitles_{lang}.srt", "w") as f:
        n = 0
        for s in TL["shots"]:
            for l in s["lines"]: n += 1; f.write(f"{n}\n{ts(s['t0'] + l['a'])} --> {ts(s['t0'] + l['b'] + .25)}\n{l[lang]}\n\n")
CH = [("village", "雨の日だけの郵便局"), ("office_wide", "ポコの、はじめての配達"), ("town_walk", "言葉は、あかりみたい"), ("last_letter", "宛名のない手紙"), ("haru_wait", "丘の上のハル"), ("fb_storm", "一年前の、嵐の日"), ("forest", "たぬきの子をさがして"), ("leaf_again", "葉っぱのかさ"), ("rainbow", "雨あがり"), ("epi_office", "エピローグ")]
T = {s["id"]: s["t0"] for s in TL["shots"]}
for i, n in CH: print("%d:%02d %s" % (T[i] // 60, T[i] % 60, n))

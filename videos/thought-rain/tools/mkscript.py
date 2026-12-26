"""The approved lines -> tools/script.json. id | act | gap | hits | line"""
import json, os
T = '''hook|1|.16|think:4.5|In this town, it rains whatever you think!
piano|1|.3|pianos:5|So please, do not think about pianos!
guy|1|.2||See that guy? He thought about pianos.
hat|1|.34|wears:4|Now he wears one!
nico|2|.14||My name is Nico, and this is my frog, Waffles.
dry|2|.26||Nothing ever rains on Waffles. Everybody says frogs do not think.
gran|2|.24|everywhere:4.5|Grandma thinks about pancakes. So breakfast is at seven, everywhere!
test|2|.24|answers:4|Our teacher gave us a surprise test. It rained the answers!
mirror|2|.1||And the mayor only thinks about himself.
mayors|2|.2|mayors:5.5|So on Mondays, it rains mayors!
umbrella|2|.34||We have very strong umbrellas.
morning|3|.42||Then one morning, I looked outside.
me|3|.34|me:6|It was raining me!
million|3|.24|million:5|One thousand of me. Two thousand. A million!
soup|3|.24|soup:3|The streets were full. The school was full. I was in the soup!
yelled|3|.14||Everybody yelled, "Nico! Stop thinking about yourself!"
lunch|3|.2|lunch:4.5|But I was thinking about lunch!
sandwich|3|.36||See? One sandwich.
who|4|.3||So who was thinking about me?
goodbye|4|.24||And then I saw it. Every little me was waving goodbye.
cloud|4|.2||I followed the rain to the biggest cloud in the sky.
frog|4|.36|frog:5|And under it, there was one tiny frog!
suitcase|4|.36||Waffles was sitting on my suitcase.
camp|5|.18||I was leaving for camp that day.
two|5|.26||It was only two days. But I never told him that.
forever|5|.36|forever:4|He thought I was leaving forever.
hug|5|.36||So I hugged him, and I thought really, really hard.
frogs|5|.34|frogs:6|And it rained frogs!
together|5|.34||Now we go to camp together.
andyou|6|.24|elephant:4|And you? Whatever you do, do not think about an elephant!
late|6|.34|up:4.5|Too late. Look up!
loop|6|.05||Because in this town...'''
L = []
for l in T.split('\n'):
    i, a, g, h, t = l.split('|'); d = dict(id=i, act=int(a), t=t, gap=round(float(g) * .84, 3), hit={k: float(v) for k, v in (x.split(':') for x in h.split(',') if x)})
    if i in ('forever', 'hug', 'suitcase', 'two', 'goodbye'): d['slow'] = .88
    if i in ('late', 'andyou', 'soup'): d['slow'] = .85 if i != 'late' else .72
    L.append(d)
json.dump(L, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.json'), 'w'), indent=1); print(len(L), 'lines', sum(len(l['t'].split()) for l in L), 'words')
for a in range(1, 7): print(a, ' '.join(l['t'] for l in L if l['act'] == a))

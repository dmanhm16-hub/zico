"""The approved lines -> tools/script.json. id | act | gap | hits | line"""
import json, os
T = '''hook|1|.14|alive:4.5|In this town, your shadow is alive!
copies|1|.12||It copies you all day long.
leaves|1|.3|leaves:4.5|But if you are mean to it, it leaves!
guy|1|.12||See that guy? He stepped on his shadow.
moved|1|.3||So his shadow moved in with the neighbor.
two|1|.36|two:5|Now the neighbor has two!
nico|2|.12||My name is Nico, and this is my frog, Waffles.
dragon|2|.36|dragon:5.5|Waffles is very small. But his shadow is a dragon!
teacher|2|.1||Our teacher is very sweet.
cookies|2|.24|cookies:4|But her shadow steals cookies!
lazy|2|.1||Our mayor hates working.
mayor|2|.24|mayor:4|So now his shadow is the mayor!
chess|2|.12||Grandma plays chess with her shadow.
tied|2|.2|forty:3.5|They have been tied for forty years.
lights|2|.14|ever:3.5|And we never, ever turn off the lights.
dark|2|.34|anything:4.5|Because in the dark, shadows can do anything!
night|3|.2||Then one night, every light went out.
click|3|.18||Click. Click. Click.
letgo|3|.12||And all the shadows let go.
climbed|3|.12||They climbed on top of each other.
bigger|3|.16|bigger:3.5|Bigger. And bigger. And bigger!
monster|3|.3|monster:5.5|Until they were one giant shadow monster!
moon|3|.36|moon:5|And it ate the moon!
really|3|.16||Now it was really, really dark.
onelight|3|.1||Only one light was left.
lighthouse|3|.14||The old lighthouse, on top of the hill.
past|3|.2||But who could get past that thing?
still|3|.26||Only Waffles still had his shadow.
rode|3|.36|dragon:5.5|So we rode the dragon!
grabbed|4|.1||The monster grabbed the mayor.
thatguy|4|.22|guy:4|It grabbed my teacher. It even grabbed that guy!
hand|4|.16||Then its giant hand came down on me.
stopped|4|.42||And it stopped.
waved|4|.22|waved:5.5|It did not grab me. It waved!
knew|4|.2||Like it knew me.
switch|4|.24|switch:4.5|I ran up the stairs, and I hit the switch!
flew|4|.1||Every shadow flew back home.
gothers|4|.16||The teacher got hers. Grandma got hers.
feet|4|.4||Then I looked down at my feet.
noshadow|4|.42|no:6|I had no shadow!
door|5|.2||And then somebody opened the door.
boy|5|.22|face:4.5|It was a boy. He had my hair. My hoodie. My face!
either|5|.2||And he had no shadow either.
notboy|5|.4||Because I was not a boy.
his|5|.4|shadow:6|I was his shadow!
yearago|5|.14||One year ago, he told me to stop following him.
left|5|.24||So I left.
sorry|5|.16||He said, "I am sorry. Please come home."
frog|5|.26|frog:4.5|I said, "Only if the frog comes too!"
believe|5|.1||You do not believe me?
goback|5|.3|never:5|Go back and look. I never had a shadow!
behind|5|.2||And now, look behind you.
loop|5|.05||Be nice to it. Because in this town...'''
L = []
for l in T.split('\n'):
    i, a, g, h, t = l.split('|'); d = dict(id=i, act=int(a), t=t, gap=float(g), hit={k: float(v) for k, v in (x.split(':') for x in h.split(',') if x)})
    if i in ('stopped', 'behind', 'left', 'notboy'): d['slow'] = .86
    L.append(d)
json.dump(L, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.json'), 'w'), indent=1); print(len(L), 'lines')

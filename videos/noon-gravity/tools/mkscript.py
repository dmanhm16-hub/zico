"""The approved lines -> tools/script.json. id | act | gap | hits | line"""
import json, os
T = '''hook|1|.16|off:4.5|In this town, gravity turns off at noon!
minute|1|.2|lot:3.5|Only for one minute. But one minute is a lot!
guy|1|.14||See that guy? He forgot to hold on.
tuesday|1|.32|tuesday:5|That was Tuesday!
nico|2|.14||My name is Nico, and this is my frog, Waffles.
rope|2|.26||Waffles always wears a tiny rope. I never asked why.
gran|2|.28|mouth:4.5|Grandma does not cook lunch. She just opens her mouth!
desk|2|.12||Our teacher bolted every desk to the floor.
school|2|.34|school:5.5|But she forgot to bolt the school!
mayor|2|.1||The mayor glued himself to a statue.
statue|2|.3|is:4.5|Now he is the statue!
snow|3|.3|july:4|And after every noon, it snows. Even in July!
clock|3|.24||Then one day, the clock said twelve.
wentup|3|.36|three:4.5|We went up. One minute. Two minutes. Three!
notback|3|.4|not:5.5|Gravity did not come back!
flying|3|.24||Everybody was flying away!
tied|4|.2|rope:4|But not Waffles. His rope was tied to the clock tower!
grab|4|.06||So I grabbed the frog. Grandma grabbed me.
whole|4|.24|whole:4.5|And the whole town grabbed Grandma!
snap|4|.5|snap:6|Then the rope went, snap!
fell|5|.3||I fell up. Past the birds. Past the clouds.
bonk|5|.34|bonk:6|And then, bonk! I hit the sky!
glass|5|.46|eye:5.5|The sky was glass! And behind it was a giant eye!
girl|5|.24|shaking:4|It was a little girl. She was shaking us!
mean|5|.3||She was not mean. She just wanted to see it snow.
knock|6|.24||So I knocked on the sky. And I waved.
waved|6|.36|back:4.5|She waved back!
gently|6|.32||Then she put us down, very, very gently.
hello|6|.34||Now, at noon, she just says hello.
andyou|6|.22||And you? Do you have a snow globe at home?
listen|6|.24|knocking:5|Listen. Somebody is knocking!
loop|6|.05||Because in this town...'''
L = []
for l in T.split('\n'):
    i, a, g, h, t = l.split('|'); d = dict(id=i, act=int(a), t=t, gap=float(g), hit={k: float(v) for k, v in (x.split(':') for x in h.split(',') if x)})
    if i in ('mean', 'gently', 'knock', 'fell'): d['slow'] = .88
    L.append(d)
json.dump(L, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.json'), 'w'), indent=1); print(len(L), 'lines', sum(len(l['t'].split()) for l in L), 'words')
for a in range(1, 7): print(a, ' '.join(l['t'] for l in L if l['act'] == a))

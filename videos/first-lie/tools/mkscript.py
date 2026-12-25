"""The approved lines -> tools/script.json. id | act | gap | hits | line"""
import json, os
T = '''hook|1|.14|true:4.5|In this town, lies come true!
first|1|.2||But only your first one.
guy|1|.06||See that guy?
asked|1|.1||Somebody asked him, "How are you?"
fire|1|.36|fire:5|He said, "I am on fire!"
six|1|.26|six:3.5|That was six years ago.
nico|2|.14||My name is Nico, and this is my frog, Waffles.
gran|2|.1||Grandma said, "I am twenty-nine!"
flips|2|.26|backflips:4.5|Now she does backflips!
teacher|2|.14||Our teacher said, "I have eyes in the back of my head."
eyes|2|.26|now:4.5|She does now!
mayor|2|.08||The mayor did not want to work.
nothere|2|.2||So he yelled, "I am not here!"
looking|2|.24|still:4|We are still looking for him!
boy|2|.14||And one boy said, "My dog ate my homework."
nodog|2|.36||He did not have a dog.
dog|2|.1||Now he does!
school|2|.34|school:5.5|It also ate the school!
mine|2|.12||Me? I still have mine.
saving|2|.28||I am saving it for something big.
night|3|.12||Then one night, a girl wanted to scare her brother.
behind|3|.5|behind:4|She said, "There is a monster behind you!"
was|3|.34|was:6|There was!
bakery|3|.06||It ate the bakery.
bank|3|.08||It ate the bank.
bus|3|.26|pay:4.5|It ate a bus, and it did not even pay!
yelled|3|.3||Everybody yelled, "There is no monster!"
nothing|3|.3||Nothing happened.
used|3|.16||They had all used their lie.
me|3|.34|me:5|Then everybody looked at me!
climbed|4|.12||So I climbed the clock tower.
nomon|4|.4|no:4.5|I yelled, "There is no monster!"
there|4|.34||And it was still there.
lied|4|.42|lied:6|Because I lied to you!
used2|4|.16||I used mine on my first day here.
friends|4|.2||The kids asked me, "Do you have any friends?"
didnot|4|.24||I did not.
best|4|.2||But I said, "Yes. I have a best friend."
ribbit|4|.4|ribbit:5|And then I heard, ribbit!
mouth|5|.14||The monster opened its mouth.
closed|5|.3||I closed my eyes.
somebody|5|.2||And then somebody said,
bigfrog|5|.34||"I am a very big frog!"
waffles|5|.12|waffles:5|It was Waffles!
talk|5|.24|talk:4.5|He could talk the whole time!
gulp|5|.46|gulp:6|Bigger. Bigger. And then, gulp!
fit|5|.12||Now he does not fit on my shoulder.
his|5|.34|his:3.5|So I sit on his.
andyou|5|.2||And you? Last night, you said, "Just one more video."
bad|5|.18||Bad news.
loop|5|.05|true:4.5|It came true! Because in this town...'''
L = []
for l in T.split('\n'):
    i, a, g, h, t = l.split('|'); d = dict(id=i, act=int(a), t=t, gap=float(g), hit={k: float(v) for k, v in (x.split(':') for x in h.split(',') if x)})
    if i in ('nothing', 'didnot', 'closed', 'there', 'his'): d['slow'] = .88
    if i == 'bigfrog': d.update(base=-4, slow=1.0)   # Waffles has his own, very deep voice
    L.append(d)
json.dump(L, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.json'), 'w'), indent=1); print(len(L), 'lines')

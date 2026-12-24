import json,os
M={
'1-oshogatsu':dict(acc='kagami',music='オリジナル',end='今年も、よろしくお願いします！',title=dict(top='初詣も、お年玉も、おせちも。',l1='お正月の、',l2='本当の話',c='#ff4458'),
 thumb=dict(bg='s03',shade='70,6,20',top='1000年の伝統…じゃない!?',lines=[['初詣は',350,230,'#ffffff'],['鉄道会社が',610,218,'#ffd84a'],['広めた!?',880,270,'#ff3348']],mood='shock')),
'2-jikan':dict(acc='watch',music='「大きな古時計」原曲（H. C. ワーク, 1876）を編曲 ほかオリジナル',end='長い1年に、なりますように',title=dict(top='あなたの1年は、どこへ消えた？',l1='なぜ1年は、',l2='早くなるのか',c='#2f6bff',glow='#6ce9ff'),
 thumb=dict(bg='t01',tf=[-1.35,1.35,2590,-120],cs=.62,cx=1590,shade='6,10,60',top='10秒チャレンジつき！',lines=[['なぜ1年は',350,230,'#ffffff'],['どんどん',610,270,'#6ce9ff'],['早くなる？',880,250,'#ffd84a']],mood='shock')),
'3-yume':dict(acc='cap',music='ブラームスの子守歌（1868）を編曲 ほかオリジナル',end='今夜も、いい夢を',title=dict(top='なぜ見る？ なぜ忘れる？',l1='あなたの夢の、',l2='正体',c='#8a5cff',glow='#b78cff'),
 thumb=dict(bg='d11',tf=[-1.75,1.75,3440,-130],cs=.36,cx=1740,shade='30,8,80',top='世界の研究でわかった',lines=[['夢の中の人と',350,210,'#ffffff'],['会話',620,340,'#ffd84a'],['できた!?',900,230,'#ff6b9a']],mood='shock')),
'4-mikkabouzu':dict(acc='band',music='グリーグ「朝」（1875）を編曲 ほかオリジナル',end='4日目に、また会いましょう！',title=dict(top='意志が弱いから、じゃない。',l1='三日坊主の、',l2='科学',c='#ff7a1a',glow='#ffab4a'),
 thumb=dict(bg='m17',shade='80,30,4',top='意志が弱いから…じゃない！',lines=[['三日坊主',360,300,'#ffffff'],['10回で',630,240,'#ffd84a'],['勝てる！',890,280,'#ff5a2a']],mood='happy')),
'5-neko':dict(acc='cat',music='「ねこふんじゃった」（作者不詳）を編曲 ほかオリジナル',end='今夜、ゆっくりまばたきを',title=dict(top='名前も、足音も、あなたのことも。',l1='ネコは、',l2='ぜんぶ知っている',c='#ff8a1e',glow='#ffab4a'),
 thumb=dict(bg='n02',tf=[-1.5,1.5,2330,-290],cx=1740,cs=.36,w=1090,shade='50,24,4',top='78匹で調べた結果…',lines=[['ネコは名前を',350,210,'#ffffff'],['わかってて',610,250,'#ffd84a'],['無視してた',880,250,'#ff4458']],mood='shock')),
'6-omisoka':dict(acc='soba',music='ベートーヴェン「歓喜の歌」（1824）を編曲 ほかオリジナル',end='よいお年を！',title=dict(top='借金取りも、紅白も、第九も。',l1='大みそかの、',l2='本当の話',c='#ff4458',glow='#ffb84a'),
 thumb=dict(bg='o06',shade='8,8,50',top='今夜は、早く寝ないで…',lines=[['大みそか',360,300,'#ffffff'],['寝たら',630,240,'#ffd84a'],['白髪!?',890,290,'#ff3348']],mood='shock')),
}
for k,v in M.items():
  if os.path.isdir(k):json.dump(v,open(k+'/meta.json','w'),ensure_ascii=False,indent=1)

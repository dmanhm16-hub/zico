import json,os
M={
'1-oshogatsu':dict(acc='kagami',music='オリジナル',end='今年も、よろしくお願いします！',title=dict(top='初詣も、お年玉も、おせちも。',l1='お正月の、',l2='本当の話',c='#ff4458'),
 thumb=dict(bg='s03',shade='70,6,20',top='1000年の伝統…じゃない!?',lines=[['初詣は',350,230,'#ffffff'],['鉄道会社が',610,218,'#ffd84a'],['広めた!?',880,270,'#ff3348']],mood='shock')),
'2-jikan':dict(acc='watch',music='「大きな古時計」原曲（H. C. ワーク, 1876）を編曲 ほかオリジナル',end='長い1年に、なりますように',title=dict(top='あなたの1年は、どこへ消えた？',l1='なぜ1年は、',l2='早くなるのか',c='#2f6bff',glow='#6ce9ff'),
 thumb=dict(bg='t01',tf=[-1.35,1.35,2590,-120],cs=.62,cx=1590,shade='6,10,60',top='10秒チャレンジつき！',lines=[['なぜ1年は',350,230,'#ffffff'],['どんどん',610,270,'#6ce9ff'],['早くなる？',880,250,'#ffd84a']],mood='shock')),
'3-yume':dict(acc='cap',music='ブラームスの子守歌（1868）を編曲 ほかオリジナル',end='今夜も、いい夢を',title=dict(top='なぜ見る？ なぜ忘れる？',l1='あなたの夢の、',l2='正体',c='#8a5cff',glow='#b78cff'),
 thumb=dict(bg='d11',tf=[-1.75,1.75,3440,-130],cs=.36,cx=1740,shade='30,8,80',top='世界の研究でわかった',lines=[['夢の中の人と',350,210,'#ffffff'],['会話',620,340,'#ffd84a'],['できた!?',900,230,'#ff6b9a']],mood='shock')),
'4-mikkabouzu':dict(acc='band0',music='グリーグ「朝」（1875）を編曲 ほかオリジナル',end='4日目に、また会いましょう！',title=dict(top='意志が弱いから、じゃない。',l1='三日坊主の、',l2='科学',c='#ff7a1a',glow='#ffab4a'),
 thumb=dict(bg='m17',shade='80,30,4',top='意志が弱いから…じゃない！',lines=[['三日坊主',360,300,'#ffffff'],['10回で',630,240,'#ffd84a'],['勝てる！',890,280,'#ff5a2a']],mood='happy')),
'5-neko':dict(acc='cat',music='「ねこふんじゃった」（作者不詳）を編曲 ほかオリジナル',end='今夜、ゆっくりまばたきを',title=dict(top='名前も、足音も、あなたのことも。',l1='ネコは、',l2='ぜんぶ知っている',c='#ff8a1e',glow='#ffab4a'),
 thumb=dict(bg='n02',tf=[-1.5,1.5,2330,-290],cx=1740,cs=.36,w=1090,shade='50,24,4',top='78匹で調べた結果…',lines=[['ネコは名前を',350,210,'#ffffff'],['わかってて',610,250,'#ffd84a'],['無視してた',880,250,'#ff4458']],mood='shock')),
'6-omisoka':dict(acc='soba',music='ベートーヴェン「歓喜の歌」（1824）を編曲 ほかオリジナル',end='よいお年を！',title=dict(top='借金取りも、紅白も、第九も。',l1='大みそかの、',l2='本当の話',c='#ff4458',glow='#ffb84a'),
 thumb=dict(bg='o06',shade='8,8,50',top='今夜は、早く寝ないで…',lines=[['大みそか',360,300,'#ffffff'],['寝たら',630,240,'#ffd84a'],['白髪!?',890,290,'#ff3348']],mood='shock')),
'7-seijin':dict(acc='flower',music='「蛍の光」（スコットランド民謡）を編曲 ほかオリジナル',end='今日から、少しだけ大人！',title=dict(top='11歳？ 18歳？ 32歳？',l1='「大人」は、',l2='いつから？',c='#ff4a76',glow='#ffb84a'),
 thumb=dict(bg='b01',shade='70,10,40',top='脳が大人になるのは…',lines=[['昔は11歳', 350, 230, '#ffffff'], ['今は18歳', 610, 240, '#ffd84a'], ['脳は32歳!?', 890, 240, '#ff3348']],mood='shock')),
'8-setsubun':dict(acc='oni',music='オリジナル',end='福は内！ 鬼も内！',title=dict(top='角も、パンツも、理由があった。',l1='節分の、',l2='本当の話',c='#ff4458',glow='#ff9d2e'),
 thumb=dict(bg='e02',shade='60,6,6',top='追い出したあと…',lines=[['その鬼、', 350, 240, '#ffffff'], ['どこへ', 610, 320, '#ffd84a'], ['行く？', 890, 310, '#ff3348']],mood='shock')),
'9-shukujitsu':dict(acc='flag',music='オリジナル',end='次の祝日が、待ち遠しい！',title=dict(top='16日ぜんぶ、言えますか？',l1='祝日の、',l2='本当の名前',c='#ff4458',glow='#6ce9ff'),
 thumb=dict(bg='h03',shade='14,14,60',top='1年に16日の正体',lines=[['その祝日、', 350, 230, '#ffffff'], ['別の名前が', 610, 230, '#ffd84a'], ['あった!?', 890, 290, '#ff3348']],mood='shock')),
'10-valentine':dict(acc='heart',music='オリジナル',end='だれかに、ありがとうを',title=dict(top='チョコも、マシュマロも、誤解だらけ。',l1='バレンタインの、',l2='本当の話',c='#ff4a76',glow='#ff9db5'),
 thumb=dict(bg='c12',shade='90,10,50',top='「きらい」じゃなかった！',lines=[['マシュマロの', 350, 210, '#ffffff'], ['本当の', 610, 280, '#ffd84a'], ['意味', 890, 330, '#ff6b9a']],mood='shock')),
'11-hinamatsuri':dict(acc='hina',music='「さくらさくら」（日本古謡）を編曲 ほかオリジナル',end='みんな、すこやかに！',title=dict(top='あの歌、じつは間違っている。',l1='ひな祭りの、',l2='本当の話',c='#ff5a8a',glow='#ffd84a'),
 thumb=dict(bg='p03',shade='90,8,40',top='あの歌には…',lines=[['おひなさま', 350, 240, '#ffffff'], ['じつは', 610, 280, '#ffd84a'], ['間違い!?', 890, 280, '#ff3348']],mood='shock')),
'12-ohanami':dict(acc='sakura',music='ヴィヴァルディ「春」（1725）「さくらさくら」（日本古謡）を編曲 ほかオリジナル',end='また来年、桜の下で',title=dict(top='梅から桜へ。東京から、海の向こうへ。',l1='お花見の、',l2='本当の話',c='#ff6b9a',glow='#ffc3d8'),
 thumb=dict(bg='k06',shade='90,20,60',top='日本じゅうの桜は…',lines=[['ソメイヨシノ', 350, 210, '#ffffff'], ['ぜんぶ', 610, 290, '#ffd84a'], ['同じ木!?', 890, 280, '#ff3348']],mood='shock')),
}
for k,v in M.items():
  if os.path.isdir(k):json.dump(v,open(k+'/meta.json','w'),ensure_ascii=False,indent=1)

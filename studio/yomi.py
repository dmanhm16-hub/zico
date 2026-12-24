# So cách đọc của VOICEVOX với từ điển Sudachi: python3 yomi.py 7-seijin 8-setsubun (pip install sudachipy sudachidict_core)
import sys,re,os,difflib
from sudachipy import dictionary
T=dictionary.Dictionary().create()
def hira(s):return ''.join(chr(ord(c)+96) if 'ぁ'<=c<='ゖ' else c for c in s)
V={}
for r,row in zip('アイウエオ',('アカガサザタダナハバパマヤラワァャ','イキギシジチヂニヒビピミリィ','ウクグスズツヅヌフブプムユルゥュヴ','エケゲセゼテデネヘベペメレェ','オコゴソゾトドノホボポモヨロヲォョ')):
    for c in row:V[c]=r
def norm(s):
    s=hira(s);s=re.sub(r"[^ァ-ヴー]",'',s).replace('ヲ','オ').replace('ヅ','ズ').replace('ヂ','ジ');o=''
    for c in s:
        if c=='ー' and o:c=V.get(o[-1],'')
        if o and ((c=='ウ' and V.get(o[-1])=='オ')):c='オ'
        if o and c=='イ' and V.get(o[-1])=='エ':c='エ'
        o+=c
    return o
for e in sys.argv[1:]:
    print('##',e);d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'ep',e)
    import json
    K=open(d+'/build/kana.txt').read().split('\n');n=0
    L=[l.split('|') for l in open(d+'/script.txt').read().split('\n') if re.match(r'^[ZMN]\|',l)]
    for i,l in enumerate(L):
        rd=l[3] or re.sub(r'[{}]|\\n','',l[2]);k=K[2*i+1]
        ms=T.tokenize(re.sub(r'[「」]','',rd));a=''
        for m in ms:
            r=m.reading_form()
            if m.surface() in('は','へ') and m.part_of_speech()[0]=='助詞':r={'は':'ワ','へ':'エ'}[m.surface()]
            if m.surface()=='では':r='デワ'
            if m.surface()=='には':r='ニワ'
            a+=r if r and re.search('[ァ-ヴ]',r) else m.surface()
        a=norm(a);b=norm(k)
        if a!=b:
            sm=difflib.SequenceMatcher(None,a,b,False);D=[f"{a[max(0,x-2):y+2]}→{b[max(0,u-2):v+2]}" for t,x,y,u,v in sm.get_opcodes() if t!='equal']
            D=[q for q in D if len(set(q.split('→')))>1]
            print(i+1,rd.replace('。','')[:46],'|',' , '.join(D));n+=1
    print(n,'/',len(L))

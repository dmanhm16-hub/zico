# ghim38.py cũ.giong.json : đổi giọng mà GIỮ độ dài cảnh và giây bắt đầu từng câu như bản cũ (hình, nhạc khỏi lệch)
import json,subprocess,sys
F='scenes/ngon-den-nhay-ba-cai'; O=json.load(open(sys.argv[1])); L=json.load(open(F+'.loi.json'))
chay=lambda:subprocess.run(['python3','giong_vai.py','ngon-den-nhay-ba-cai'],check=True,capture_output=True)
for l,o in zip(L,O): l['dur']=o['dur']
json.dump(L,open(F+'.loi.json','w'),ensure_ascii=False); chay(); J=json.load(open(F+'.giong.json'))
for n,(l,o,j) in enumerate(zip(L,O,J),1):
    k=0
    for i,(r,a,b) in enumerate(zip(l['loi'],o['loi'],j['loi'])):
        s=a['a']+.03
        if i==0: l['truoc']=round(s,3); k=s
        else: g=s-k; r[6]=round(max(.06,g),3); k+=r[6]; (g<.06) and print('canh',n,'cau',i,'phai lui',round(.06-g,2))
        k+=b['het']-b['a']-.03
    if l['loi'] and o['dur']-k<.25: print('canh',n,'sat cuoi canh:',round(o['dur']-k,2))
json.dump(L,open(F+'.loi.json','w'),ensure_ascii=False); chay(); J=json.load(open(F+'.giong.json'))
print('canh co giong doi:',','.join(str(i+1) for i,j in enumerate(J) if any(r['v'] in('UT2','SG2','CH2') for r in j['loi'])))
print('lech bat dau lon nhat',max((abs(a['a']-b['a']),i+1) for i,(x,y) in enumerate(zip(O,J)) for a,b in zip(x['loi'],y['loi'])),'lech dai',sum(abs(a['dur']-b['dur']) for a,b in zip(O,J)))
for j in J:   # phim tra miệng, tên phụ đề theo 'UT','SG','CH'
    for r in j['loi']: r['v']={'UT2':'UT','SG2':'SG','CH2':'CH'}.get(r['v'],r['v'])
json.dump(J,open(F+'.giong.json','w'),ensure_ascii=False)

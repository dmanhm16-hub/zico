import re
class KB:
    def __init__(s): s.P=[]
    def p(s,t,a): s.P.append(('#',t,a))
    def c(s,mn,h,m,g,L=(),im=.2): s.P.append((mn,h,m,g,list(L),im))
    def am(s,x): return len(re.findall(r"[A-Za-zÀ-ỹ]+",re.sub(r'\((thầm|nhẹ|vọng)\)','',x)))
    def ds(s,i):
        mn,_,_,_,L,im=i; n=sum(s.am(l) for _,l in L); ng=sum(l.count('…') for _,l in L)
        return round(max(mn,n/4.5+.22*ng+.2*max(0,len(L)-1)+im*1.1),1)
    def ghi(s,dau,ra):
        t=0;n=0;b=[]
        for i in s.P:
            if i[0]=='#': b.append(f"\n### {i[1]}\n*Ánh sáng: {i[2]}*\n\n| Cảnh | Giây | Hình và diễn xuất | Máy quay | Tiếng động | Lời |\n|---|---|---|---|---|---|"); print('==',i[1],round(t,1)); continue
            n+=1; _,h,m,g,L,_=i; q=int(t+.05); l=' / '.join(f'**{v}:** "{x}"' for v,x in L) or '(không lời)'
            b.append(f"| {n} | {q//60}:{q%60:02d} | {h} | {m} | {g} | {l} |"); t+=s.ds(i)
            if s.ds(i)>4.3: print('  dai',n,s.ds(i))
        Q=[i for i in s.P if i[0]!='#']; print(n,'canh',round(t,1),'giay,',sum(s.am(l) for i in Q for _,l in i[4]),'tu,',sum(len(l) for i in Q for _,l in i[4]),'ky tu')
        open(ra,'w').write(dau.replace('{N}',str(n)).replace('{D}',f"{int(t)//60} phút {int(t)%60:02d} giây")+'\n## Kịch bản từng cảnh\n'+'\n'.join(b)+'\n')
K,T,S,B,V,I,M,N,H='Người kể','Tèo','Ông Sáu','Bà Tư','Con vịt','Bi','Mận','Na','Anh Hai'

# tên hoa dùng mà chưa khai báo trong cảnh phim
import re,sys
s=open('/home/user/zico/studio/scenes/bo-cau-an-loi.js').read(); t=re.sub(r"'(?:\\.|[^'\\])*'|\"[^\"]*\"|//[^\n]*|/\*.*?\*/",'""',s,flags=re.S)
use=set(re.findall(r"(?<![\w.$])([A-Za-z_][\w$]*)\(",t)); miss=[u for u in use if len(u)>1 and not re.search(r"(?:const|let|function|,|\{|import|as|\()\s*"+re.escape(u)+r"\s*(?:=|\(|,|\}|:|\))",t)]
print(sorted(miss))

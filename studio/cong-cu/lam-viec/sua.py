def sua(f,ps):
    s=open(f).read()
    for a,b in ps:
        assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    open(f,'w').write(s)

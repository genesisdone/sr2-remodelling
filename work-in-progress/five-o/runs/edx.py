"ed.ed(file,[(old,new)..]): exact, each once, keeps the file's own line ends."
def ed(f,R):
 b=open(f,encoding='utf8',newline='').read();cr='\r\n' in b;s=b.replace('\r\n','\n')
 for a,c in R:
  assert s.count(a)==1,(a[:160],s.count(a));s=s.replace(a,c)
 open(f,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if cr else s)

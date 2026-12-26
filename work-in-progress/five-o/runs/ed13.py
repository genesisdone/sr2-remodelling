V="@MODELS@/Vehicles/"
def ed(f,*R):
 s=open(V+f,encoding='utf8',newline='').read();cr='\r\n' in s;s=s.replace('\r\n','\n')
 for a,b in R:
  assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
 if cr:s=s.replace('\n','\r\n')
 open(V+f,'w',encoding='utf8',newline='').write(s)
def cut(f,a,b,new):
 s=open(V+f,encoding='utf8',newline='').read();cr='\r\n' in s;s=s.replace('\r\n','\n');i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
 if cr:s=s.replace('\n','\r\n')
 open(V+f,'w',encoding='utf8',newline='').write(s)

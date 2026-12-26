"clashsum.py : short form of the last clash run (cl.txt), one line per kind of pair."
import re,collections
L=open("@TEMP@/cl.txt",encoding='utf8').read().splitlines();print(L[0]);D=collections.OrderedDict()
for l in L[1:]:
  m=re.match(r'CLASH (\S+) \((\w+)\) / (\S+) \((\w+)\) ([\d.]+) mm deep at (.*)',l)
  if not m:print(l);continue
  k=(re.sub(r'\d+(_hex)?$','#',m[1]),re.sub(r'\d+(_hex)?$','#',m[3]));D.setdefault(k,[]).append((float(m[5]),m[6]))
for k,v in D.items():print(k[0],'/',k[1],len(v),max(v)[0],max(v)[1])

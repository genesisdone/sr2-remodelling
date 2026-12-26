import sys,json;from pathlib import Path
sys.path.insert(0,str(Path.home()/'.codex/skills/remaster-game-prop/scripts'))
import listed_check as L,fit_check as F,numpy as np
for q in sys.argv[1:]:
 d=Path(q)
 try:
  G,fit,S,_=L.model(d)
  if not G:print(d.parent.name,'| no level 0');continue
  T,N=G[:2];r=L.judge(T,N,fit,S);C=[x.split(':')[0] for x in r if 'room to move' in x];rows=[]
  for k in C:
   A=T[N==k];a=np.linalg.norm(np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]),axis=1);rows.append(dict(name=k,at=(A[a.argmax()].mean(0)/1000).tolist(),gap=.15))
  m=F.moves(T/1000,rows) if rows else []
  print(d.parent.name,'| skipped',len(r),'| controls',len(C),'| without room',len(m),'|',' ; '.join(x[:70] for x in m[:4]),'| other:',' ; '.join(x[:60] for x in r if 'room to move' not in x)[:260])
 except Exception as e:print(d.parent.name,'| ERR',repr(e)[:120])

"""python idle.py NAME [lod] : triangles that do nothing, by piece, and which piece moves the outline at levels 1-3"""
import sys,re,runpy,numpy as np;from pathlib import Path;from collections import Counter,defaultdict
n=sys.argv[1];D=[np.load(f'@TEMP@/chk/{n}_{l}.npz') for l in range(4)]
g=np.random.default_rng(1).standard_normal((600,3));g/=np.linalg.norm(g,axis=1)[:,None];P=[d['T'].reshape(-1,3) for d in D];size=np.linalg.norm(np.ptp(P[0],axis=0));N=[np.repeat(d['N'].astype(str),3) for d in D]
for l in(1,2,3):
 c=Counter();W={}
 for d in g:
  a=P[0]@d;b=P[l]@d;e=(a.max()-b.max())/size*100;k=N[0][a.argmax()] if e>0 else N[l][b.argmax()]
  if abs(e)>abs(W.get(k,0)):W[k]=round(float(e),2)
 print('outline',l,sorted(W.items(),key=lambda q:-abs(q[1]))[:8])

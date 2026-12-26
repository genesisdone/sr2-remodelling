"ragall.py MODEL ... : ragged walls and mangled round edges piece by piece in the dumped shape"
import sys,re;sys.path.insert(0,'@TOOL@/checks');import numpy as np,round_check as r
for m in sys.argv[1:]:
 z=np.load(f'@TEMP@/chk/{m}_0.npz',allow_pickle=True);T,N=z['T'],z['N'];k=1 if np.ptp(T.reshape(-1,3),0).max()>10 else 1000;print(m)
 for n in np.unique(N):
  t=T[N==n];V=t.reshape(-1,3);F=np.arange(len(V)).reshape(-1,3)
  if len(F)<8:continue
  try:
   a,_=r.ragged(V,F,k);b,_=r.study(V,F,k)
  except Exception as e:print(n,'ERR',e);continue
  if a or b:print(' ',n,len(F),'| walls',[(round(q[0],1),round(q[3]),round(q[1],2)) for q in a],'| edges',[(round(q[0],1),q[3][:44]) for q in b][:3])

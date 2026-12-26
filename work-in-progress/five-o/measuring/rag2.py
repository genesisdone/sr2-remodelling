import sys;sys.path.insert(0,'@TOOL@/checks');import numpy as np,round_check as r
r.DEBUG=1
for p in sys.argv[1:]:
 if p.endswith('npz'):z=np.load(p);V,F,mm=z['V0'].astype(float),z['F0'],1.
 else:V,F,_,_=r.load(p);mm=1000.
 print(p.split('/')[-1]);import io,contextlib;b=io.StringIO()
 with contextlib.redirect_stdout(b):W=r.walls(V,F,mm)
 for l,q in zip(b.getvalue().splitlines(),W):
  if q[1]>.15:print(l,'loose',round(q[1],2),np.round(q[2],3).tolist())

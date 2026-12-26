import sys,time;sys.path.insert(0,'@TOOL@/checks');import numpy as np,round_check as r
for p in sys.argv[1:]:
 z=np.load(p)
 for l in(0,1):
  t=time.time();W=r.walls(z[f'V{l}'].astype(float),z[f'F{l}'],1.);print(p.split('/')[-2][:7],p.split('/')[-1],'L',l,[(round(q[0],1),round(q[3]),round(q[1],2)) for q in sorted(W,key=lambda q:-q[0]*q[3])][:9],round(time.time()-t,1),'s')

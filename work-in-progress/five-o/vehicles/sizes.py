"""python sizes.py NAME pattern...  : real size (mm) of every piece whose name fits, straight from the dump (dump.sh NAME first)"""
import sys,fnmatch,numpy as np
z=np.load(f'@TEMP@/chk/{sys.argv[1]}_0.npz',allow_pickle=True);N=np.array([str(n) for n in z['N']]);T=z['T'];k=1000 if np.ptp(T)<20 else 1
for p in sys.argv[2:]:
 for n in sorted(set(N)):
  if fnmatch.fnmatchcase(n,p):t=T[N==n].reshape(-1,3)*k;print(sys.argv[1],n,'x y z',np.ptp(t,0).round(1),'middle',((t.max(0)+t.min(0))/2).round(1))

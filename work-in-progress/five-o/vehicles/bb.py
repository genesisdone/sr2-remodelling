"bb.py MODEL pattern.. : size and place of pieces (mm) in the last shape dump"
import sys,numpy as np,fnmatch
d=np.load(f'@TEMP@/chk/{sys.argv[1]}_0.npz');T,N=d['T']*1000,d['N']
for n in np.unique(N):
 if any(fnmatch.fnmatch(n,p) for p in sys.argv[2:]):t=T[N==n];print(n,t.min((0,1)).round().astype(int).tolist(),t.max((0,1)).round().astype(int).tolist())

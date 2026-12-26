"""python poles.py NAME level: pieces with a long corner fan of more than 16 triangles (reads the exported file, the pieces from the last step3 shape)"""
import sys,numpy as np,glob
sys.path.insert(0,r'@TOOL@/checks');import topology_check as t
from collections import Counter,defaultdict
n,l=sys.argv[1:];g=glob.glob(f'@TEMP@/pre/{n}/**/*LOD{l}.glb',recursive=True)[0]
V,F,M,_=t.load(g);size=np.ptp(V,0).max();K=np.round(V/(size*2e-6)).astype(np.int64);at=defaultdict(set)
for i,f in enumerate(F):
 for v in f:at[tuple(K[v])].add(i)
d=np.load(f'@TEMP@/chk/{n}_{l}.npz');P=d['T'].reshape(-1,3);N=np.repeat(d['N'].astype(str),3)
for v,q in at.items():
 if len(q)>16:
  T=V[F[list(q)]];r=max(np.linalg.norm(T-np.roll(T,1,1),axis=2).ravel())
  if r>.05*size:p=np.array(v)*size*2e-6;p=np.array([p[0],-p[2],p[1]]);s=np.linalg.norm(P-p,axis=1);print(len(q),(p*1000).round(),Counter(N[s<s.min()+1e-4]).most_common(2))

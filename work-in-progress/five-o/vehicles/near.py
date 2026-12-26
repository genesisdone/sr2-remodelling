"""python near.py NAME x y z r [level] : pieces with a triangle that comes within r mm of the point."""
import sys,numpy as np
n=sys.argv[1];p=np.array(list(map(float,sys.argv[2:5])));r=float(sys.argv[5]);l=sys.argv[6] if len(sys.argv)>6 else '0'
z=np.load(f"@TEMP@/chk/{n}_{l}.npz",allow_pickle=True);N=z['N'].astype(str);T=z['T']*1000
w=np.random.default_rng(1).dirichlet((1,1,1),60);o={}
for q in np.unique(N):
 t=T[N==q];t=t[((t.max(1)>p-r)&(t.min(1)<p+r)).all(1)]
 if len(t):
  P=np.einsum('ij,kjl->kil',w,t).reshape(-1,3);d=np.linalg.norm(P-p,axis=1);i=d.argmin()
  if d[i]<r:o[q]=(round(float(d[i]),1),P[i].round(1).tolist())
for q,v in sorted(o.items(),key=lambda x:x[1][0]):print(q,*v)

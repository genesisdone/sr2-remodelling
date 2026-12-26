import sys,glob,numpy as np
from pathlib import Path
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
for p in sys.argv[1:] or sorted(glob.glob('cast/*.npz')):
    z=np.load(p);o=[]
    for l in range(4):
        if f'V{l}' not in z:continue
        V,F=z[f'V{l}'].astype(float),z[f'F{l}'];k=np.round(V*50).astype(int);_,i=np.unique(k,axis=0,return_inverse=True);i=i.reshape(-1);G=i[F]
        n,c=connected_components(coo_matrix((np.ones(2*len(G)),(np.r_[G[:,0],G[:,1]],np.r_[G[:,1],G[:,2]])),(i.max()+1,)*2),False)
        t=np.bincount(c[G[:,0]],minlength=n);t=t[t>0]
        if len(t)>1:
            q=[(int(t[j]),) for j in range(len(t))];C=c[G[:,0]];s=[]
            for u in np.unique(C):
                P=V[F[C==u]].reshape(-1,3);s.append((len(P)//3,round(float(np.ptp(P,0).max()),1),P.mean(0).round(0).astype(int).tolist()))
            s.sort(key=lambda x:-x[1]);o.append((l,s[1:4],len(s)))
    if o:print(Path(p).stem,o)

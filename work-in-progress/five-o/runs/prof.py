import sys;sys.path.insert(0,'.')
import numpy as np,time
from scipy.spatial import cKDTree
d=np.load('cast/v8manifold.npz');V,F=d['V0'].astype(float),d['F0'];T0=V[F];X=d['V1'].astype(float)[d['F1']].mean(1);P=np.concatenate([T0.mean(1),T0[:,0],T0[:,1],T0[:,2]])
for bt,w in((True,1),(False,1),(False,8)):
 t=time.time();tr=cKDTree(P,balanced_tree=bt);tr.query(X,k=24,workers=w);print(bt,w,round(time.time()-t,2))
R=d['R'];own=d['C0'];t=time.time();[(V[np.unique(F[own==k])]@R[k].T).min(0) for k in range(len(R))];print('lo',round(time.time()-t,2));t=time.time();np.savez_compressed("@SHEETS@/x.npz",**dict(d));print('save',round(time.time()-t,2))
from castlib import charts;t=time.time();charts(V,F,small=160.);print('charts',round(time.time()-t,2))

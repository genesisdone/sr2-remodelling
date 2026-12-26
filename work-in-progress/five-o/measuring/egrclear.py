import json,numpy as np,glob
from scipy.spatial import cKDTree
R=json.load(open('@MODELS@/Vehicles/returnpipe.json'));o=np.array(R['tip'])
P=np.vstack([R['first'],R['sleeve'],R['last']]);t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];k=np.r_[True,np.diff(t)>1e-6];P=P[k];t=t[k]
u=np.arange(0,t[-1],4.);Q=np.stack([np.interp(u,t,P[:,i]) for i in range(3)],1);S=np.array(R['sleeve']);ns=len(R['first']);r=np.where((np.min(np.linalg.norm(Q[:,None]-S[None],axis=2),1)<9),14.4,7.2)
X=[];N=[]
for m in('V8Engine','V8Block','AutoGearbox','V8Drive','V8Intake'):
 d=np.load(f'@TEMP@/chk/{m}_0.npz');T=d['T']*1000;K=d['N'].astype(str);g=~np.char.startswith(K,'return')&~np.char.startswith(K,'canister');T=T[g];K=K[g]
 c=T.mean(1);s=(abs(c[:,0]+230)<190)&(c[:,1]<170)&(c[:,1]>-260);T=T[s];K=K[s];n=np.random.default_rng(0).dirichlet((1,1,1),12);n=np.vstack([n,np.eye(3)]);X.append(np.einsum('kj,tjc->tkc',n,T).reshape(-1,3));N+=[m+':'+k for k in K for _ in n]
X=np.vstack(X);N=np.array(N);tr=cKDTree(X)
for a in(0,3,6):
 for dy in(10,12,14):
  c,s=np.cos(np.radians(a)),np.sin(np.radians(a));q=Q-o;q=np.stack([q[:,0]*c+q[:,2]*s,q[:,1],-q[:,0]*s+q[:,2]*c],1)+o+[0,dy,0]
  d,i=tr.query(q[8:]);g=d-r[8:];w=np.argsort(g)[:1];e=q[-1]
  U=[n for n in np.unique(N[i]) if g[N[i]==n].min()<3];print(a,dy,{n:float(g[N[i]==n].min().round(1)) for n in U})

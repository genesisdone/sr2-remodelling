import numpy as np,glob,collections,sys
for f in sorted(glob.glob('cast/*.npz')):
 d=np.load(f);o=[]
 for k in range(4):
  V,F=np.round(d[f'V{k}'].astype(float),2),d[f'F{k}'];u,i=np.unique(V,axis=0,return_inverse=True);F=i.reshape(-1)[F];F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,2]!=F[:,0])]
  c=collections.Counter(map(tuple,np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1)));T=u[F];w=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1)
  h=np.unique(F,return_counts=True)[1];L=max(np.linalg.norm(T-np.roll(T,1,1),axis=2).max(),1);o.append((len(F),sum(n==1 for n in c.values()),sum(n>2 for n in c.values())))
 print(f[5:-4],o,round(float(d['V0'].max(0).max()-0),0))

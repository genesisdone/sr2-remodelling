import numpy as np,json,sys,fnmatch
from collections import defaultdict
VH="@MODELS@/Vehicles/"
def measure(T):
 T=np.asarray(T,float);n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);a=np.linalg.norm(n,axis=1)/2;k=a>1e-12;T,n,a=T[k],n[k]/a[k,None]/2,a[k]
 if len(T)<4:return dict(curved=0,box=1,dirs=0,ext=1,n=len(T))
 q=np.round(T.reshape(-1,3)*2e4).astype(int);_,i=np.unique(q,axis=0,return_inverse=True);F=i.reshape(-1,3)
 E=defaultdict(list)
 for j,f in enumerate(F):
  for x in range(3):E[tuple(sorted((f[x],f[(x+1)%3])))].append(j)
 c=np.zeros(len(T))
 for v in E.values():
  if len(v)==2:
   d=np.degrees(np.arccos(np.clip(n[v[0]]@n[v[1]],-1,1)))
   if 1.5<d<40:c[v[0]]+=1;c[v[1]]+=1
 A=a.sum();curved=a[c>0].sum()/A
 # directions holding the surface: how many 12-degree cones cover 90 %
 rest=np.ones(len(T),bool);cones=0;cov=0;first=[]
 while cov<.9*A and cones<200:
  r=np.flatnonzero(rest);j=r[np.argsort(-a[r])[:60]];s=[(a[rest&(n@n[x]>.978)].sum(),x) for x in j];b,x=max(s);rest&=~(n@n[x]>.978);cov+=b;cones+=1;first.append(b/A)
 # straight extrusion: one axis with every normal along or across it
 C=(n*a[:,None]).T@n;w,V=np.linalg.eigh(C);ext=max(a[(abs(n@V[:,z])<.06)|(abs(n@V[:,z])>.998)].sum()/A for z in range(3))
 return dict(curved=round(curved,2),box=round(sum(first[:6]),2),dirs=cones,ext=round(ext,2),n=len(T))
if __name__=='__main__':
 for m in sys.argv[1:]:
  z=np.load(f'@TEMP@/chk/{m}_0.npz');N=z['N'].astype(str);J=json.load(open(VH+m+'/R1/drawings.json',encoding='utf8'))
  for p in J['parts']:
   if not p.get('pieces'):continue
   k=np.array([any(fnmatch.fnmatchcase(x,y) for y in p['pieces']) for x in N])
   if k.any():
    r=measure(z['T'][k]);print(f"{m:12}{p['part'][:34]:35}",*(f'{a}={b}' for a,b in r.items()))

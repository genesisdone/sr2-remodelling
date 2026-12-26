"""python openwho.py NAME LOD x,y,z ... : which triangle shows its inside near a point (mm)? Looks from fourteen sides, prints piece, place and view."""
import sys,itertools,numpy as np
d=np.load(f'@TEMP@/chk/{sys.argv[1]}_{sys.argv[2]}.npz');T=d['T']*1000;N=d['N'].astype(str);e1,e2=T[:,1]-T[:,0],T[:,2]-T[:,0];nn=np.cross(e1,e2)
D=[np.array(q,float) for q in itertools.product((-1,0,1),repeat=3) if abs(np.array(q)).sum() in(1,3)]
rng=np.random.default_rng(1)
for a in sys.argv[3:]:
 c=np.array([float(q) for q in a.split(',')]);F={}
 for v in D:
  v=v/np.linalg.norm(v)
  for o in c+rng.normal(size=(60,3))*9:
   h=np.cross(-v,e2);q=(e1*h).sum(1);g=np.abs(q)>1e-9;s=o+v*3000-T[:,0];qq=np.where(g,q,1);u=(s*h).sum(1)/qq;w=np.cross(s,e1);x=(w@-v)/qq;t=(w*e2).sum(1)/qq;k=np.flatnonzero(g&(u>=0)&(x>=0)&(u+x<=1)&(t>0))
   if len(k):
    i=k[t[k].argmin()];p=o+v*(3000-t[i])
    if nn[i]@v<0 and np.linalg.norm(p-c)<60:F.setdefault((N[i],tuple(np.round(v,1).tolist())),[]).append(p.round(1).tolist())
 print(a,[(k,len(p),p[0]) for k,p in sorted(F.items(),key=lambda z:-len(z[1]))][:4])

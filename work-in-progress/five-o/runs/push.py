import sys,json;from pathlib import Path
sys.path.insert(0,str(Path.home()/'.codex/skills/remaster-game-prop/scripts'))
import listed_check as L,match_check as M,numpy as np
for q in ('Electrosurgery','XrayViewer','BedTrapeze','IVMonitor','IVStand','CompactScale','WardPhone','Gurney','OxygenTrolley','EmergencyLight','Centrifuge','LightSwitch','UtilityCart'):
 T,N=L.model(f'Ward/{q}/R1')[0][:2];out=[]
 for k in sorted({n for n in N if n and L.falls(n,'moving') and any(w in n for w in('button','key','rocker'))}):
  A=T[N==k];X=np.cross(A[:,1]-A[:,0],A[:,2]-A[:,0]);best=(0,0,0)
  for a in range(3):
   for s in(1,-1):
    f=np.zeros(3);f[a]=s
    if (X@f)[X@f>0].sum()<.2*np.linalg.norm(X,axis=1).sum():continue
    try:r=M.slot(T,N,k,[n for n in set(N) if n and n!=k],f,1.)
    except Exception:r=None
    if r and r[2]>best[2]:best=r
  out.append(f'{k} {100*best[2]:.0f}%')
 print(q,', '.join(out)[:420])

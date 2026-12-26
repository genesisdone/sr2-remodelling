# shots.py OUT.jpg name:camx,camy,camz[:ux,uy,uz] ... : castings by themselves, level 0 smooth
import sys,numpy as np,cv2,os
sys.path.insert(0,'.')
from castlib import shot
O=[]
for i,a in enumerate(sys.argv[2:]):
 n,c,*u=a.split(':');lv='0'
 if '@' in n:n,lv=n.split('@')
 z=np.load(f'cast/{n}.npz');V,F=z['V'+lv].astype(float),z['F'+lv];m=(V.min(0)+V.max(0))/2;d=np.array([float(x) for x in c.split(',')]);d/=np.linalg.norm(d);r=np.linalg.norm(V.max(0)-V.min(0))
 o=f'@SHEETS@/_s{i}.png';shot([(V,F,'#b8b8b4')],o,m+d*r*2.6,m,1500,(900,900),up=[float(x) for x in u[0].split(',')] if u else (0,0,1));O.append(cv2.imread(o))
k=2 if len(O)<5 else 3
while len(O)%k:O.append(np.full_like(O[0],255))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(O[i:i+k]) for i in range(0,len(O),k)]),[1,88])

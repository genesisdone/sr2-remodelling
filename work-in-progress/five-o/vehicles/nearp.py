"""python nearp.py NAME x y z [r]: pieces near a point (mm) at each level"""
import sys,numpy as np
p=np.array([float(x) for x in sys.argv[2:5]])/1000
for l in range(4):
 D=np.load(f'@TEMP@/chk/{sys.argv[1]}_{l}.npz');T=D['T'];N=D['N'].astype(str);d=np.linalg.norm(np.maximum(0,np.maximum(T.min(1)-p,p-T.max(1))),axis=1);o=[]
 for i in np.argsort(d,kind='stable'):
  if N[i] not in [a for a,_ in o]:o.append((N[i],round(float(d[i])*1000,1)))
  if len(o)>5:break
 print(l,o)

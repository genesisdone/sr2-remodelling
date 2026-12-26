"""python fars.py NAME: the far check's faults of the painted model, each with the pieces nearest to it at LOD0 and at its own level"""
import re,sys,numpy as np
n=sys.argv[1];D=[np.load(f'@TEMP@/chk/{n}_{l}.npz') for l in range(4)]
def near(l,p):
 T,N=D[l]['T'],D[l]['N'].astype(str);d=np.linalg.norm(np.maximum(0,np.maximum(T.min(1)-p,p-T.max(1))),axis=1);o=[]
 for i in np.argsort(d,kind='stable'):
  if N[i] not in o:o.append(N[i])
  if len(o)>2:break
 return '/'.join(o)
for L in open(f'{n}/R1/checks/far.txt',encoding='utf8'):
 m=re.search(r'LOD(\d) (.*?)(?: LOD0.*?)?: (\d+) mm2 at \(([^)]+)\) mm, seen from the (.*)',L)
 if m:p=np.array([float(q) for q in m[4].split(',')])/1000;print(m[1],m[2][:26].ljust(26),m[3].rjust(5),p*1000//1,m[5][:12],'| 0:',near(0,p),'|',m[1]+':',near(int(m[1]),p))

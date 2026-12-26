"""python ../../who.py : names the piece behind every fault pre.sh printed (run in MODEL/R1 after cf.sh and pre.sh)."""
import re,os,numpy as np
from collections import Counter,defaultdict
n=os.path.basename(os.path.dirname(os.getcwd()));D=[np.load(f'@TEMP@/chk/{n}_{l}.npz') for l in range(4)]
C=[(d['T'].mean(1),d['T'],d['N']) for d in D]
def near(l,p,k=1):
 c,T,N=C[l];p=np.array(p);lo=T.min(1);hi=T.max(1);d=np.linalg.norm(np.maximum(0,np.maximum(lo-p,p-hi)),axis=1)+1e-3*np.linalg.norm(c-p,axis=1);o=[]
 for i in np.argsort(d):
  if N[i] not in o:o.append(str(N[i]))
  if len(o)>=k:break
 return '/'.join(o)
F=defaultdict(list);seen=[]
for L in open('proof/pre.txt',encoding='utf8'):
 m=re.search(r'near \[([^\]]+)\]: ([\d.]+) mm',L)
 if m:
  x,y,z=map(float,m[1].split(','));F[re.sub(r'\d+','#',near(0,(x,-z,y)))].append((float(m[2]),near(0,(x,-z,y),2)));continue
 m=re.search(r'LOD(\d).*?(floating|open surface|outline|\d+% ).*?(?:at )\(([-\d., ]+)\) mm',L)
 if m:print(m[1],m[2],near(int(m[1]),[float(v)/1000 for v in m[3].split(',')],3),re.sub(r'\s+',' ',L.strip())[:110]);continue
 if re.search('LOD|TOPO|READY|stretch|outline',L):print(L.strip()[:400])
print('--- coarse curves');[print(k,len(v),max(v)) for k,v in sorted(F.items(),key=lambda q:-max(q[1])[0])]

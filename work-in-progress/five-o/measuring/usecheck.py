import sys,json;sys.path[:0]=[sys.argv[1],'.']
import numpy as np,full_check as F,partuse
m=sys.argv[2];J=json.load(open(m+'/R1/drawings.json',encoding='utf8'));partuse.add(m,J['parts'])
z=np.load(f'@TEMP@/chk/{m}_0.npz',allow_pickle=True);G,W,_,g=F.judge(J,z['T']*1000.,z['N'].astype(object))
for n,o in [('whole',W),*G.items()]:
 for a,t in o:print(m,a,n,'|',t[:230])
 if any('held' in t for a,t in o):print('      touches',g.get(n))

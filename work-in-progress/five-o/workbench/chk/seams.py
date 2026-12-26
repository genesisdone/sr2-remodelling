"seams.py NAME LOD PART : open borders of a part in the shape dump"
import sys,numpy as np,collections
d=np.load(f'@TEMP@/chk/{sys.argv[1]}_{sys.argv[2]}.npz');T=d['T'][d['N']==sys.argv[3]]*1000
k,i=np.unique(T.reshape(-1,3).round(2),axis=0,return_inverse=True);t=i.reshape(-1,3);E=collections.Counter()
for a in t:
    for x,y in((0,1),(1,2),(2,0)):E[(a[x],a[y])]+=1
o=[(a,b) for (a,b),n in E.items() if not E.get((b,a))];print(len(t),'tris',len(o),'open or wrong-way edges')
for a,b in o[:int(sys.argv[4]) if len(sys.argv)>4 else 14]:print(k[a].round(1),k[b].round(1))

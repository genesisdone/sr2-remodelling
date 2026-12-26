"""python stretch.py NAME [limit] : pieces wearing stretched texture on the near level (area mm2, mean factor), hidden faces included"""
import sys,numpy as np
n=sys.argv[1];K=float(sys.argv[2]) if len(sys.argv)>2 else 2.5
d=np.load(f'@TEMP@/chk/{n}_0.npz');T=d['T']*1000;U=d['uv'];N=d['N'].astype(str)
a,b=T[:,1]-T[:,0],T[:,2]-T[:,0];l=np.maximum(np.linalg.norm(a,axis=1),1e-9);x=a/l[:,None];c=np.cross(a,b);A=np.linalg.norm(c,axis=1)/2;ok=A>1e-3;h=2*A/l;p=(b*x).sum(1)
E=np.zeros((len(T),2,2));E[:,0,0]=l;E[:,1,0]=p;E[:,1,1]=np.maximum(h,1e-9);s=np.linalg.svd(np.linalg.solve(E,np.stack([U[:,1]-U[:,0],U[:,2]-U[:,0]],1)),compute_uv=False);f=s[:,0]/np.maximum(s[:,1],1e-12)
for k in sorted(set(N),key=lambda k:-A[(N==k)&ok&(f>K)].sum())[:12]:
 m=(N==k)&ok&(f>K)
 if m.any():i=np.argmax(A*m);print(k,round(A[m].sum()),'mm2 factor',round(float(np.average(np.minimum(f[m],99),weights=A[m])),1),'biggest at',T[i].mean(0).round().tolist())

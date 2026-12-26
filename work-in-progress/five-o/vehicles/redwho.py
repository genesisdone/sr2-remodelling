"""python redwho.py NAME ["ex ey ez ax ay az" ...]: which pieces show their back side (red in the grey pictures) to cameras at e looking at a, metres of the model. Without cameras: eight round the car, four below."""
import sys,numpy as np
from collections import Counter
n=sys.argv[1];D=np.load(f'@TEMP@/chk/{n}_0.npz');N=D['N'].astype(str);T=D['T'].astype(float)
cams=[[float(x) for x in q.split()] for q in sys.argv[2:]] or [[3.6*np.sin(a),4.2*np.cos(a),1.7,0,.6*np.cos(a),.7] for a in np.arange(8)*np.pi/4+.35]+[[2.2*x,3.2*y,-2.4,0,.4*y,.3] for x in(1,-1) for y in(1,-1)]
W=700;C=Counter();P={}
for q in cams:
 e,a=np.array(q[:3]),np.array(q[3:]);d=a-e;d/=np.linalg.norm(d);r=np.cross(d,[0,0,1]);r/=np.linalg.norm(r);u=np.cross(r,d);L=T-e;z=L@d;X=(L@r)/z;Y=(L@u)/z;ok=(z>.05).all(1);S=W/1.3;px=X*S+W/2;py=Y*S+W/2
 G=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);back=(G*(T.mean(1)-e)).sum(1)>0;Z=np.full((W,W),9e9);I=np.full((W,W),-1)
 for i in np.nonzero(ok)[0]:
  x0,x1=max(0,int(px[i].min())),min(W-1,int(px[i].max())+1);y0,y1=max(0,int(py[i].min())),min(W-1,int(py[i].max())+1)
  if x1<x0 or y1<y0:continue
  xs,ys=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5);(a0,b0),(a1,b1),(a2,b2)=zip(px[i],py[i]);t=(b1-b2)*(a0-a2)+(a2-a1)*(b0-b2)
  if abs(t)<1e-9:continue
  l0=((b1-b2)*(xs-a2)+(a2-a1)*(ys-b2))/t;l1=((b2-b0)*(xs-a2)+(a0-a2)*(ys-b2))/t;l2=1-l0-l1;m=(l0>=0)&(l1>=0)&(l2>=0)
  if not m.any():continue
  w=1/(l0/z[i,0]+l1/z[i,1]+l2/z[i,2]);s=Z[y0:y1+1,x0:x1+1];m&=w<s;s[m]=w[m];I[y0:y1+1,x0:x1+1][m]=i
 v=I[I>=0];v=v[back[v]]
 for i,c in zip(*np.unique(v,return_counts=True)):C[N[i]]+=c;P.setdefault(N[i],[]).append((c,T[i].mean(0)))
for q,c in C.most_common(int(40)):
 if c>8:w=np.array([a for a,_ in P[q]]);print(f'{q:28s}{c:6d}',(np.array([b for _,b in P[q]])*w[:,None]).sum(0)/w.sum()*1000//1)

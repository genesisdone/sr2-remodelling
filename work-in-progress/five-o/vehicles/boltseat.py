"""python boltseat.py NAME : does every bolt and nut of the near level sit whole on its surface, clear of everything beside it, with room for a wrench above it?
Reads art/stamps.json (place, axis, half width of every fastener) and the triangles cf.sh wrote. Heights in mm above the bolt's seat."""
import sys,json,re,numpy as np
n=sys.argv[1];d=np.load(f'@TEMP@/chk/{n}_0.npz');T=d['T']*1000;N=d['N'];S=json.load(open(f'{n}/R1/art/stamps.json'));e1,e2=T[:,1]-T[:,0],T[:,2]-T[:,0];lo,hi=T.min(1),T.max(1)
try:ok=json.load(open(f'{n}/R1/fit.json',encoding='utf8')).get('seated',{})
except Exception:ok={}
def hits(P,z,m):
 "heights (along z, over P) at which the line through each P meets the triangles m"
 a,b,o=e1[m],e2[m],T[m,0];h=np.cross(z,b);q=(a*h).sum(1);g=np.abs(q)>1e-9;a,b,o,h,q=a[g],b[g],o[g],h[g],q[g];w=N[m][g];R=[]
 for p in P:
  s=p-o;u=(s*h).sum(1)/q;c=np.cross(s,a);v=(c@z)/q;k=(u>=-1e-4)&(v>=-1e-4)&(u+v<=1.0001);t=(b*c).sum(1)/q;R.append(list(zip(t[k],w[k])))
 return R
bad=0
for s in S:
 o,z,x,r=np.array(s['o'],float),np.array(s['z'],float),np.array(s['x'],float),s['r'];y=np.cross(z,x);nm=s['name'];own=np.array([q==nm or (q.startswith(nm+'_') ) for q in N]);R=r/np.cos(np.pi/6);H=6.;W=R
 v=T[own].reshape(-1,3)
 if len(v):
  l=v-o;H=max((l@z).max(),1);rad=np.hypot(l@x,l@y);W=rad.max()
 near=~own&(np.abs((lo+hi)/2-o)-(hi-lo)/2<70).all(1);a=np.linspace(0,2*np.pi,25)[:-1]+.05
 def ring(f):return [o+f*(np.cos(q)*x+np.sin(q)*y) for q in a]
 F={}
 seat=hits(ring(W*.96),z,near);head=hits(ring(R*.97),z,near);room=hits(ring(r*1.35),z,near)
 out=sum(not any(-2.2<=t<=1.2 for t,_ in h) for h in seat)
 if out:F['hangs over']=(out/24,[w for h in seat for t,w in h if -40<t<-2.2])
 cut=[w for h in seat for t,w in h if 1.2<t<=2.4]+[w for h in head for t,w in h if 1.2<t<=H-.2]
 if cut:F['cut into']=(len(cut)/24,cut)
 c=[w for h in room for t,w in h if H<t<H+18]
 if len(c)>6:F['no room above']=(len(c)/24,c)
 if F:
  q=[[(t,w) for t,w in h if -45<t<30] for h in seat];g=[tuple(sorted({(round(float(t),1),str(w)) for t,w in h})) for h in q];print('   ',nm,'heights round the rim:',' | '.join(' '.join(f'{t}:{w}' for t,w in h) or '-' for h in g[::6]))
 for k,(f,w) in F.items():
  key=re.sub(r'\d+$','',nm)
  if ok.get(key,ok.get(nm)) and k in str(ok.get(key,ok.get(nm))):continue
  bad+=1;u,cn=np.unique(w,return_counts=True) if len(w) else ([],[]);print(f'{nm:16s} {k:14s} {f*100:4.0f}%  at {np.round(o).astype(int).tolist()}  {", ".join(str(q) for q in np.array(u)[np.argsort(-np.array(cn))][:3]) if len(w) else "nothing below"}')
print(n,len(S),'fasteners,',bad,'faults')

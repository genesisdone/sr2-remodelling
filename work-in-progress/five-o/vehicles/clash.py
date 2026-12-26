"""clash.py [NAME...] : where parts of models that are bolted together run through each other. Near-level shapes of the last step3/quick run, all in the engine's own axes.
Every pair of pieces from two models: points of one lying inside the other, and how deep. Allowed ones stand in clash.json {"pieceA|pieceB": why} (patterns); anything else deeper than 2 mm is printed."""
import sys,json,fnmatch,numpy as np
from scipy.spatial import cKDTree
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D='@TEMP@/chk/';names=sys.argv[1:] or['V8Block','V8Engine','V8Intake','V8Drive','AutoGearbox'];OK=json.loads(Path('clash.json').read_text(encoding='utf8')) if Path('clash.json').exists() else {}
def pieces(n):
 d=np.load(f'{D}{n}_0.npz');T,N=d['T']*1000.,d['N'];return{q:T[N==q] for q in np.unique(N)}
M={n:pieces(n) for n in names}
def sample(T,step=2.5):
 P=[]
 for t in T:
  k=int(min(40,max(1,np.ceil(max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]))/step))));i,j=np.meshgrid(range(k+1),range(k+1));w=i+j<=k;a,b=i[w]/k,j[w]/k;P.append(t[0]+a[:,None]*(t[1]-t[0])+b[:,None]*(t[2]-t[0]))
 return np.concatenate(P)
def inside(P,T):
 "Winding number: works for shapes that are not quite closed too."
 r=np.zeros(len(P))
 for i in range(0,len(P),400):
  a,b,c=(T[None,:,k]-P[i:i+400,None] for k in range(3));la,lb,lc=(np.linalg.norm(x,axis=2) for x in(a,b,c));num=(a*np.cross(b,c)).sum(2);den=la*lb*lc+(a*b).sum(2)*lc+(b*c).sum(2)*la+(c*a).sum(2)*lb;r[i:i+400]=2*np.arctan2(num,den).sum(1)/(4*np.pi)
 return np.abs(r)>.5
def deep(P,T):
 lo,hi=P.min(0)-30,P.max(0)+30;t=T[((T.max(1)>lo)&(T.min(1)<hi)).all(1)];return cKDTree(sample(t if len(t) else T,1.5 if len(t)<400 else 2.5)).query(P)[0]
def big(P,T):
 "Large closed castings: depth of the points inside, off vtk's distance tree instead of the winding number."
 import pyvista as pv
 m=pv.PolyData(T.reshape(-1,3),np.c_[np.full(len(T),3),np.arange(len(T)*3).reshape(-1,3)].ravel()).clean(tolerance=1e-7);return pv.PolyData(P).compute_implicit_distance(m)['implicit_distance']
def pair(a):
 A,p,B,q=a;TA,TB=M[A][p],M[B][q];best=(0,None)
 for X,Y in((TA,TB),(TB,TA)):
  lo,hi=Y.min((0,1)),Y.max((0,1));t=X[((X.max(1)>lo)&(X.min(1)<hi)).all(1)]
  if not len(t):continue
  P=sample(t);P=P[((P>lo+.5)&(P<hi-.5)).all(1)]
  if len(P)>4000:P=P[::len(P)//4000+1]
  if not len(P):continue
  if len(Y)>1500:
   d=-big(P,Y);w=np.flatnonzero(d>1.5)
   if len(w):w=w[np.argsort(-d[w])][:400];d[np.setdiff1d(np.flatnonzero(d>1.5),w)]=0;k=inside(P[w],Y);d[w[~k]]=0 # its sign fails near sharp edges; the winding number decides
   i=d.argmax()
   if d[i]>0:best=max(best,(float(d[i]),P[i].round().astype(int).tolist()),key=lambda x:x[0])
   continue
  P=P[inside(P,Y)]
  if len(P):d=deep(P,Y);i=d.argmax();best=max(best,(float(d[i]),P[i].round().astype(int).tolist()),key=lambda x:x[0])
 return(best[0],A,p,B,q,best[1])
J=[]
for i,A in enumerate(names):
 for B in names[i+1:]:
  a={p:(t.min((0,1)),t.max((0,1))) for p,t in M[A].items()};b={p:(t.min((0,1)),t.max((0,1))) for p,t in M[B].items()}
  J+=[(A,p,B,q) for p,(l,h) in a.items() for q,(m_,k) in b.items() if (np.minimum(h,k)-np.maximum(l,m_)>1.5).all()]
ok=lambda p,q:any(fnmatch.fnmatch(p,x) and fnmatch.fnmatch(q,y) or fnmatch.fnmatch(q,x) and fnmatch.fnmatch(p,y) for x,y in(k.split('|') for k in OK))
import os,subprocess
S=os.environ.get('CLASH_PART')
if S: # one of eight equal shares, started by the run below
 print(json.dumps([r for r in map(pair,J[int(S)::8]) if r[0]>2]));sys.exit()
Q=[subprocess.Popen([sys.executable,__file__,*names],env={**os.environ,'CLASH_PART':str(i),'OMP_NUM_THREADS':'1'},stdout=subprocess.PIPE,text=True) for i in range(8)]
R=[r for q in Q for r in json.loads(q.communicate()[0].splitlines()[-1])]
bad=[r for r in sorted(R,key=lambda r:-r[0]) if not ok(r[2],r[4])]
print(f'{len(J)} pairs near each other, {len(R)} run into each other more than 2 mm, {len(R)-len(bad)} of them meant that way')
for d,A,p,B,q,at in bad:print(f'CLASH {p} ({A}) / {q} ({B}) {d:.1f} mm deep at {at}')
sys.exit(bool(bad))

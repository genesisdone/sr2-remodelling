"""python why.py : for the holes the check still finds: which op made them and why even() left it"""
import sys,numpy as np;V='@MODELS@/Vehicles/';sys.path[:0]=[V,V+'cast','@TOOL@/checks'];import os;os.chdir(V)
import castlib as K,round_check as RC,importlib
n,mod,fn,*a=sys.argv[1:];sys.argv=['x'];C=getattr(importlib.import_module(mod),fn)(*map(eval,a))
z=np.load('cast/'+n+'.npz');bad,_=RC.study(z['V0'].astype(float),z['F0'],1.);off=C.lo-K.A(*[x[0] for x in C.ax])
h,b,_=K.even(C);done=[q for g in h for q in g]+list(b)
for r,boss,c,w in bad:
 print('**',round(2*r,1),c.round(1),w[:60]);best=[]
 for i,(add,p,k) in enumerate(C.ops):
  bb=p[1];lo,hi=bb[0]+off-3,bb[1]+off+3
  if ((c>lo)&(c<hi)).all():best.append((np.prod(hi-lo),i,add,p))
 for _,i,add,p in sorted(best,key=lambda q:q[0])[:4]:
  s=f'   op {i} '+('add' if add else 'cut')+' '+(f'cyl r {p.bar[2]:.1f} {p.bar[3]:.1f}' if hasattr(p,'bar') else 'size '+str((p[1][1]-p[1][0]).round(0)))
  if hasattr(p,'bar'):
   A,B,R,R2,e=p.bar;A,B=A+off,B+off;s+=' DONE' if any(np.allclose(q[0],A) and np.allclose(q[1],B) for q in done) else '';w_=K.unit(B-A);L=np.linalg.norm(B-A);u=K.unit(np.cross(w_,(1,0,0) if abs(w_[0])<.8 else (0,1,0)));v=np.cross(w_,u);t=np.linspace(0,2*np.pi,24,endpoint=False);ring=np.cos(t)[:,None]*u+np.sin(t)[:,None]*v;h_=np.linspace(0,1,9);X=(A+np.outer(h_,B-A))[:,None]+(R+(R2-R)*h_)[:,None,None]*ring;s+=' wall '+str((np.abs(C.at(X))<.55*C.h).mean(1).round(1).tolist())
  print(s)

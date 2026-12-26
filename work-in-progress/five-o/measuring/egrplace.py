import numpy as np
from egrsolve import *
z=np.load(O+'egrshape.npz');P0=z['P']
def fit(P,seed=0):
 best=None
 for t in range(4):
  rng=np.random.default_rng(t+seed);x=[P.ravel()]
  for n in K:
   # camera alone first
   b=None
   for q in range(7):
    v0=np.r_[Ro.random(random_state=q+7*t).as_rotvec(),0,0,.33];C=curve(P)
    f=least_squares(lambda v:np.concatenate([near(W[n],cam(C,v))[0].ravel(),3*(cam(C,v)[0]-W[n][0]),3*(cam(C,v)[-1]-W[n][-1])]),v0,loss='soft_l1',f_scale=10,max_nfev=25)
    if b is None or f.cost<b.cost:b=f
   x.append(b.x)
  f=least_squares(res,np.concatenate(x),loss='soft_l1',f_scale=4,max_nfev=80,x_scale='jac')
  if best is None or f.cost<best.cost:best=f
 return best
for nm,P in(('as solved',P0),('mirror image',P0*[1,1,-1])):
 f=fit(P);print(nm,round(f.cost,1),flush=True)

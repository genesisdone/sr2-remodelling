import numpy as np
from egrsolve import *
import egrsolve
P0=np.load(O+'egrshape.npz')['P'];N=np.zeros(3)
def start(P,seed):
 "Cameras alone first, many starts, all points matched by their share of the length so that the ends cannot swap."
 C=curve(P);X=[]
 for n in K:
  w=W[n];d=np.r_[0,np.linalg.norm(np.diff(w,axis=0),axis=1).cumsum()];b=None
  for q in range(24):
   v0=np.r_[Ro.random(random_state=seed*100+q).as_rotvec(),0,0,.42];g=lambda v:np.concatenate([near(w,cam(C,v))[0].ravel(),3*(cam(C,v)[0]-w[0]),3*(cam(C,v)[-1]-w[-1])])
   f=least_squares(g,v0,loss='soft_l1',f_scale=15,max_nfev=18)
   if b is None or f.cost<b.cost:b=f
  X.append(b.x)
 return np.concatenate([P.ravel()]+X)
for nm,P in(('solved',P0),('mirror',P0*[1,1,-1])):
 b=None
 for s in range(2):
  f=least_squares(res,start(P,s),loss='soft_l1',f_scale=4,max_nfev=120,x_scale='jac')
  if b is None or f.cost<b.cost:b=f
 x=b.x;Q=x[:3*NP].reshape(NP,3);print(nm,'cost',round(b.cost,1));np.savez(O+f'egr_{nm}.npz',P=Q)
 for k,n in enumerate(K):
  v=x[3*NP+6*k:][:6];R=Ro.from_rotvec(v[:3]);e=R.apply(Q[-1]-Q[-2]);t=R.apply(Q[0]-Q[1]);C=R.apply(curve(Q)-curve(Q).mean(0));print('  ',n,'nut opening towards camera',round(e[2]/np.linalg.norm(e),2),'| collar opening towards camera',round(t[2]/np.linalg.norm(t),2),'| depth collar leg',C[8:20,2].mean().round(),'leg after the bend',C[36:48,2].mean().round())

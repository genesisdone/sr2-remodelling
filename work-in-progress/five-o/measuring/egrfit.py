"Return pipe on the engine: the shape off the photos, bent by a few millimetres at most, clear of everything and ending on the down pipe."
import numpy as np
from scipy.spatial import cKDTree
from egrturn import *
from egrsolve import curve,res
z=np.load(O+'egrshape_8.npz') if (O:='@SHEETS@/') else 0;X0=z['x']
M=[np.load(f'@TEMP@/chk/{n}_0.npz') for n in('V8Engine','V8Block','AutoGearbox','V8Drive','V8Intake')]
N=np.concatenate([m['N'].astype(str) for m in M]);T=np.concatenate([m['T']*1000 for m in M]);k=np.array([not n.startswith(('return','loom','gdip','gloom','canister')) for n in N]);N=N[k];T=T[k]
W=[(a/6,b/6,(6-a-b)/6) for a in range(7) for b in range(7-a)];S=np.concatenate([np.einsum('j,njk->nk',np.array(w),T) for w in W]);Q=np.tile(N,len(W));t=cKDTree(S)
def place(v):
 from scipy.spatial.transform import Rotation as Ro
 Pd=P+v[4:].reshape(-1,3);w=placed(Pd,v[0]*10);return Ro.from_rotvec([v[1]*.1,0,v[2]*.1]).apply(w-A)+A+np.array([0,v[3]*10,0])
def axis(z_):return np.array([np.interp(z_,[-142,-60,53],[-268,-262,-254]),np.interp(z_,[-142,-60,53],[0,-18,-17])]) # down pipe: straight down off the flange, then to the rear
def cost(v):
 w=place(v);c=curve(w);r,i=t.query(c);e=w[-1]-w[-2];e/=np.linalg.norm(e);h=w[-1]+e*40;a=axis(h[2]);x=X0.copy();x[:3*len(P)]=(P+v[4:].reshape(-1,3)).ravel()
 return np.concatenate([np.maximum(0,17-r[14:])*2,(h[:2]-a)*.5,[max(0,abs(h[2]+72)-35)*.5],v[1:3]*4,[v[3]*2],res(x)*.12])
if __name__=='__main__':
 b=None
 for d in(10.8,11.4,12.):
  v=np.r_[d,0,0,0,np.zeros(3*len(P))];f=least_squares(cost,v,loss='soft_l1',f_scale=4,max_nfev=30,diff_step=1e-3) if 0 else __import__('scipy.optimize',fromlist=['x']).least_squares(cost,v,max_nfev=25,diff_step=2e-2,x_scale=np.r_[1,1,1,1,np.full(3*len(P),6.)]);v=f.x;w=place(v);c=curve(w);r,i=t.query(c);j=r[14:].argmin()+14
  print('start',d,'cost',round(f.cost,1),'turn',round(v[0]*10,1),'tilt',np.degrees(v[1:3]*.1).round(1),'shift',round(v[3]*10,1),'joints moved',np.abs(v[4:]).max().round(1),'closest',r[j].round(1),Q[i[j]],'end',w[-1].round())
  if b is None or f.cost<b[0]:b=(f.cost,w,v)
 print(b[1].round(1).tolist());np.savez(O+'egrplaced.npz',W=b[1])

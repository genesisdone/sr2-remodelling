"solves the four large photos of the exhaust return valve together: cameras and the true places of its marked points; scale from the thread of its M8 bolt pitch 44"
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
P0=dict(barrel=(-96,34,-36),exit0=(-70.2,22,-6.6),exit1=(-70.2,-22,-6.6),tip0=(-48,22,-6.6),tip1=(-48,-22,-6.6),head0=(-94,22,-6.6),head1=(-94,-22,-6.6),nip0=(-86,-39,54),nip1=(-92.5,-38.4,38),plug=(-168,-8,48),capend=(-82.5,53.6,50.5),foot=(-121,5,-13.2),hoseend=(-141.4,5.6,-3),lid0=(-109.3,-19.4,55.6),lid1=(-142.7,-19.4,55.6),lid2=(-142.7,20,55.6),lid3=(-109.3,20,55.6),rimt=(-147.7,-2,21.5),rimb=(-62.3,-2,21.5),rimn=(-105,-44.7,21.5),rimp=(-105,40.7,21.5))
V=dict(side=dict(barrel=(922,592),exit0=(716,724),tip0=(710,833),head0=(728,550),plug=(330,75),capend=(295,752),foot=(738,385),hoseend=(690,255),rimt=(555,190),rimb=(528,778)),
below=dict(barrel=(352,772),exit1=(632,552),tip1=(752,630),exit0=(557,692),tip0=(676,780),head1=(510,462),nip0=(842,212),nip1=(765,237),foot=(408,462),hoseend=(325,362),plug=(428,122)),
front=dict(barrel=(896,768),nip0=(617,65),nip1=(650,115),head1=(806,392),tip1=(1008,282),foot=(716,558),hoseend=(548,600),plug=(228,422)),
top=dict(nip0=(378,97),nip1=(428,92),plug=(1015,335),lid0=(560,250),lid1=(808,250),lid2=(808,545),lid3=(568,550),capend=(370,797)))
F=dict(side=((-.36,.93,0),(-.93,-.36,0)),below=((.45,.0,-.85),(-.5,0,-.1)),front=((-.55,.1,-.8),(.3,-.9,-.1)),top=((0,0,1),(0,-1,0)))
K=list(P0);X0=np.array([P0[k] for k in K],float);C0=np.array([-105,0,10.])
def cam(front,up):
 w=np.array(front,float);w/=np.linalg.norm(w);v=np.array(up,float);v-=w*(v@w);v/=np.linalg.norm(v);return np.stack([np.cross(v,w),v,w])
W={'barrel':1.}
def proj(c,X):
 R=Ro.from_rotvec(c[:3]).as_matrix();q=(X-C0)@R.T;s=np.exp(c[3]);d=700*np.exp(c[6]);k=s/(1-q[:,2]/d);return np.stack([c[4]+k*q[:,0],c[5]-k*q[:,1]],1)
N=list(V);u0=[]
rng=np.random.default_rng(1)
for n in N:
 I=[K.index(k) for k in V[n] if not k.startswith('rim')];q0=np.array([v for k,v in V[n].items() if not k.startswith('rim')],float);best=None
 for t in range(24):
  R0=Ro.from_matrix(cam(*F[n])) if t==0 else Ro.random(random_state=t);c0=np.r_[R0.as_rotvec(),np.log(6.),600,450,0.]
  r=least_squares(lambda c:np.r_[((proj(c,X0[I])-q0)/8).ravel(),(c[6])/.3,(c[3]-1.8)/.3,*((Ro.from_rotvec(c[:3]).as_matrix()[2]-[-.36,.93,0])/.05 if n=='side' else ())],c0,loss='soft_l1')
  if best is None or r.cost<best.cost:best=r
 print('start',n,round(best.cost,2),{k:float(np.hypot(*d).round(0)) for k,d in zip([K[i] for i in I],proj(best.x,X0[I])-q0)});u0+=[*best.x]
def res(u):
 X=u[:3*len(K)].reshape(-1,3);r=[(X-X0).ravel()/SP]
 for i,n in enumerate(N):
  c=u[3*len(K)+7*i:][:7];I=[K.index(k) for k in V[n]];q=proj(c,X[I]);w=np.array([.35 if k.startswith('rim') else 1. for k in V[n]])[:,None];r+=[((q-np.array(list(V[n].values())))*w/5.).ravel(),[c[6]/.2]]
 g=lambda k:X[K.index(k)]
 cs=u[3*len(K):][:3];r+=[(Ro.from_rotvec(cs).as_matrix()[2]-[-.36,.93,0])/.03]
 sp=u[3*len(K)+3];r+=[[(sp-np.log(6.55))/.02]]
 b=[(g('exit0')-g('exit1'))[:1],[(g('lid0')-g(q))[2] for q in('lid1','lid2','lid3')],[(g('rimt')-g('rimb'))[2]]]+[(g(a)-g(b_))[1:] for a,b_ in(('tip0','exit0'),('tip1','exit1'),('head0','exit0'),('head1','exit1'))]+[[(g('exit0')-X0[1])[0]],(g('exit0')-X0[1])[1:]]
 r+=[np.concatenate([np.ravel(q) for q in b])/.2];return np.concatenate(r)
u=np.r_[X0.ravel(),u0]
for SP in(1.,3.,6.,12.,25.):u=least_squares(res,u,loss='soft_l1' if SP<9 else 'soft_l1').x
X=u[:3*len(K)].reshape(-1,3)
for i,n in enumerate(N):
 c=u[3*len(K)+7*i:][:7];q=proj(c,X[[K.index(k) for k in V[n]]]);R=Ro.from_rotvec(c[:3]).as_matrix();print(n,'px/mm %.2f dist %.0f'%(np.exp(c[3]),700*np.exp(c[6])),'front',R[2].round(3),'up',R[1].round(3),{k:float(np.hypot(*(a-b)).round(1)) for k,a,b in zip(V[n],q,V[n].values())})
for k,a,b in zip(K,X,X0):print(f'{k:8}',b,'->',a.round(1))
np.savez('valvesolve.npz',u=u,K=K,X=X)

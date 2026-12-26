import json,numpy as np
from scipy.optimize import least_squares
P=json.load(open('mfpts.json'))
T={'A':dict(Tp3=(911,202),Tp2=(927,358),Tp1=(946,525),Tp0=(967.4,703),Tm3=(137,180),Tm2=(128,338.4),Tm1=(117.6,505.4),Tm0=(107,685.6),Wp3=(876,174.5),Wp2=(892,326),Wp1=(909,490),Wp0=(928.6,663),Wm3=(161,246),Wm2=(154,406),Wm1=(144,575)),
'B':dict(Tm3=(134.7,208.6),Tm2=(121.9,319.7),Tm1=(103.6,438.9),Tm0=(87,564.7),Tp3=(628.3,185),Tp2=(626.4,295),Tp1=(625.7,412),Tp0=(625.7,535.7),Wp3=(614,162.5),Wp2=(611.7,270.7),Wp1=(610.6,385.6),Wp0=(609.3,507),Wm3=(152.9,251),Wm2=(138,365.6),Wm1=(123,483),Wm0=(106,610)),
'C':dict(Tp0=(415.7,177.9),Tp1=(420.4,292.9),Tp2=(426,414.3),Tp3=(431,541.1),Tm0=(905.3,164),Tm1=(923.6,276.7),Tm2=(940.7,395.7),Tm3=(960,520.3),Wp0=(433.8,222),Wp1=(438.6,337.9),Wp2=(444.4,461),Wp3=(450.3,587.9),Wm0=(879.4,140),Wm1=(896,252),Wm2=(914,368.6),Wm3=(932,490))}
for v in T:P[v].update(T[v])
free=sorted({n for v in P for n in P[v] if n[0] in 'BMRL'});vi='ABC';cx={'A':(512,531),'B':(676,362),'C':(373,372)}
def pts(q):
 xt,xw,yw,zt,zw,dy,dz=q[:7];o={} # y from the middle of the bank; the two banks are shifted by dy
 for j in range(4):
  y=(j-1.5)*100;o[f'Tp{j}']=(xt,y+dy/2,zt);o[f'Tm{j}']=(-xt,y-dy/2,zt);o[f'Wp{j}']=(xw,y+dy/2+yw,zw);o[f'Wm{j}']=(-xw,y-dy/2-yw,zw)
 for k,n in enumerate(free):o[n]=q[7+3*k:10+3*k]
 return o
from scipy.spatial.transform import Rotation as Ro
nq=7+3*len(free)
def proj(c,X,v):Y=Ro.from_rotvec(c[:3]).apply(X)+c[3:6];return Y[:,:2]/Y[:,2:]*c[6]+np.array(cx[v])+c[7:9]
def res(q,full=False):
 o=pts(q);r=[];D={}
 for k,v in enumerate(vi):
  n=list(P[v]);w=np.array([.45 if a[0]=='W' else 1 for a in n]);d=proj(q[nq+9*k:nq+9*k+9],np.array([o[a] for a in n]),v)-np.array([P[v][a] for a in n]);D[v]=dict(zip(n,d.round(1).tolist()));r.append((d*w[:,None]).ravel());r.append(q[nq+9*k+7:nq+9*k+9]/60)
 r.append([q[6]*1.]);r=np.concatenate(r);return (r,D,o) if full else r
def cam(front,f):
 # camera in front of (or behind) the part looking down at it
 d=1500 if f>2500 else 900;C=np.array([0,-d*.6 if front else d*.6,d*.8]);z=-C/np.linalg.norm(C);x=np.array([1. if front else -1.,0,0]);y=np.cross(z,x);R=np.stack([x,y,z]);return np.r_[Ro.from_matrix(R).as_rotvec(),-R@C,f,0,0]
best=None
for fA in(2000,3500):
 q0=np.r_[190,176,17,20,18,0,0,np.tile([0,0,50],len(free)).astype(float),cam(1,fA),cam(1,fA*.68),cam(0,fA*.68)]
 s=least_squares(res,q0,loss='soft_l1',f_scale=2.,max_nfev=600,x_scale='jac');print(fA,s.cost,s.nfev);best=s if best is None or s.cost<best.cost else best
r,D,o=res(best.x,True);np.save('mfq.npy',best.x)
print('tower x %.1f well x %.1f well behind tower %.1f z %.1f %.1f shift %.1f'%tuple(best.x[:6]));zt=best.x[3]
for n in free:print(n,np.round(np.array(o[n])-[0,0,zt],1),[v for v in vi if n in P[v]])
for k,v in enumerate(vi):print(v,'f',best.x[nq+9*k+6:nq+9*k+9].round(),'off',{n:d for n,d in D[v].items() if np.hypot(*d)>2.5})

import numpy as np
from scipy.optimize import least_squares
Q=dict(h1=[(238,106),(258,113),(160,231),(598,565)],h2=[(353,74),(383,194),(289,324),(763,543)],nib=[(278,61),(312,127),(178,285),0],cL=[(212,150),(213,117),(163,186),(588,606)],b1=[(253,134),(252,144),(201,225),0],b2=[(300,113),(306,178),(247,265),0],
nR=[(331,93),(343,182),(276,297),(738,556)],lob=[(376,60),(412,203),(320,325),(797,545)],tl=[(240,72),(240,100),(130,238),(575,545)],
tab=[(268,152),(283,270),(331,207),(750,590)],nu=[(233,176),0,(305,170),(716,603)],nl=[(235,192),0,(320,160),(718,612)],jl=[(155,185),(198,150),(203,128),(605,612)],
ft=[(265,197),(262,292),(370,175),(758,605)],d1=[(174,244),(160,237),(287,93),(657,650)],d2=[(215,221),(211,262),(325,134),(712,632)],fl=[(158,262),(127,223),(262,67),(622,677)],
K2=[(280,205),(266,275),0,(768,635)],K3=[(258,305),(169,138),0,(655,742)],K1=[(220,328),(120,112),0,(600,752)],
Bt=[(218,268),(140,90),(180,118),0],eh=[(142,241),0,(200,83),0],et=[(122,228),0,(180,95),0],eb=[(120,268),(97,212),(245,43),0],s0=[(160,272),0,(213,80),0],s1=[(193,290),0,0,0])
N=list(Q);P1={'h1','h2','nib','cL','b1','b2','nR','lob','tl'};P2={'tab','nu','nl','jl','ft','d1','d2','fl'};L=67.
def rot(r):
 t=np.linalg.norm(r)+1e-12;k=r/t;K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
M1=np.array([n in P1 for n in N]);M2=np.array([n in P2 for n in N]);HAS=np.array([[bool(Q[n][j]) for n in N] for j in range(4)]);OBS=np.array([[Q[n][j] or (0,0) for n in N] for j in range(4)],float);I={n:i for i,n in enumerate(N)};PA=[I[a] for a in('eh','et','eb','s0','s1','Bt')]
def unpack(p):
 X=p[:3*len(N)].reshape(-1,3).copy();C=p[3*len(N):3*len(N)+28].reshape(4,7);pl=p[-3:]
 X[M1,2]=0;X[M2,2]=pl[0]+pl[1]*X[M2,1]/50+pl[2]*X[M2,0]/50;X[0]=0;X[1]=(L,0,0);return X,C,pl
def proj(X,c):
 Y=X@rot(c[:3]).T;w=c[3]/(1+Y[:,2]*c[6]/1000);return np.stack([Y[:,0]*w+c[4],Y[:,1]*w+c[5]],1)
def cr(a,b):return np.array([a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]])
def res(p):
 X,C,pl=unpack(p);r=[((proj(X,C[j])-OBS[j])[HAS[j]]*(.8 if j==3 else 1)).ravel() for j in range(4)];f=X[I['fl']];n=cr(X[I['K1']]-f,X[I['Bt']]-X[I['K1']]);n=n/(np.linalg.norm(n)+1e-9)
 return np.concatenate(r+[C[:,6]*.6,.02*X[:,2],(X[PA]-f)@n])
def start(seed):
 rng=np.random.default_rng(seed);X=np.zeros((len(N),3));best=None
 for i,n in enumerate(N):
  a=np.array(Q[n][3] or Q[n][0],float);X[i,:2]=((a-(598,565))/2.5 if Q[n][3] else (a-(238,106))/1.8);X[i,2]=0 if n in P1 else 10 if n in P2 else -25
 for t in range(5):
  C=np.array([[*rng.normal(0,.9,3),1.8,238,106,0],[*rng.normal(0,.9,3),2.2,258,113,0],[*rng.normal(0,.6,3),2.4,160,231,0],[*rng.normal(0,.5,3),2.5,598,565,0]],float);a=rng.uniform(0,3.14);C[2,:3]=3.1*np.cos(a),3.1*np.sin(a),0
  r=least_squares(res,np.concatenate([X.ravel(),C.ravel(),[10,0,0]]),loss='soft_l1',f_scale=3,max_nfev=70)
  if best is None or r.cost<best.cost:best=r
 return best.cost,best.x
if __name__=='__main__':
 import multiprocessing as mp
 with mp.Pool(10) as p:R=sorted(p.map(start,range(30)),key=lambda q:q[0])
 print([round(q[0],1) for q in R[:12]]);r=least_squares(res,R[0][1],loss='soft_l1',f_scale=3,max_nfev=300);X,C,pl=unpack(r.x);print('cost',r.cost,'plane',pl.round(2));print(C.round(2))
 for i,n in enumerate(N):print(n,X[i].round(1),[tuple((proj(X,C[j])[i]-OBS[j][i]).round(0).astype(int).tolist()) if HAS[j][i] else None for j in range(4)])
 np.savez('brfit.npz',X=X,N=N,C=C)

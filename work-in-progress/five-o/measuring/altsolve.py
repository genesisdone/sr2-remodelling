import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
P=[((88.2,-197.9,26.2),(581.5,389),1),((161.7,-217.2,26.2),(766.5,456),1),((90.4,-171.7,27),(598,347),.5),((60,-152.4,54.3),(532,243),1)]
cu=np.array([126.3,-206.3,26.]);t=np.linspace(0,2*np.pi,72,endpoint=False);rim=np.c_[cu[0]+27.6*np.cos(t),cu[1]+27.6*np.sin(t),0*t+26];ext=np.array([600,744,365.5,479.])
def pr(c,X):Y=Ro.from_rotvec(c[:3]).apply(X)+c[3:6];return Y[:,:2]/Y[:,2:]*c[6]+[512,384]
def res(c):
 X=np.array([p[0] for p in P]);w=np.array([p[2] for p in P]);d=(pr(c,X)-np.array([p[1] for p in P]))*w[:,None];q=pr(c,rim);e=np.array([q[:,0].min(),q[:,0].max(),q[:,1].min(),q[:,1].max()])-ext;return np.r_[d.ravel(),e*.7]
B=[]
for f in(900,1300,1700):
 for dx in(-250,0,250):
  for h in(300,500):
   C=np.array([60+dx,-206-h*1.0,26+h]);z=unit=(np.array([60,-210,20])-C);z=z/np.linalg.norm(z);x=np.cross(z,[0,0,-1.]);x=-x if x[0]<0 else x;x/=np.linalg.norm(x);y=np.cross(z,x);R=np.stack([x,y,z]);s=least_squares(res,np.r_[Ro.from_matrix(R).as_rotvec(),-R@C,f],x_scale='jac',max_nfev=400);B.append((s.cost,s.x))
B.sort(key=lambda q:q[0])
def ray(c,p):R=Ro.from_rotvec(c[:3]).as_matrix();C=-R.T@c[3:6];d=R.T@np.array([(p[0]-512)/c[6],(p[1]-384)/c[6],1.]);return C,d/np.linalg.norm(d)
def on(c,p,i,w):C,d=ray(c,p);return C+d*(w-C[i])/d[i]
for cost,c in B[:4]:
 C,_=ray(c,(512,384));print('cost %.2f f %.0f camera'%(cost,c[6]),C.round(),res(c).round(1))
 for n,p in(('nut of pulley',(244,656)),('rim front of pulley centre',(243,652)),('alternator pump-side hook bolt',(459,712))):q=on(c,p,0,0. if 'pulley' in n else 55.);print(' ',n,'engine x y z',(q+[0,-239.5,308]).round(1))
 for z in(50,60,70,80,95):print('   ear bolt driver at z',z+308,(on(c,(500,412),2,z)+[0,-239.5,308]).round(1),'ear pass',(on(c,(45,440),2,z)+[0,-239.5,308]).round(1))
np.save('altcam.npy',B[0][1])

"Dipstick tube 3W7Z-6754-EA: its line in space off Ford's four pictures, the engine photo (dipcam.npy) and the hole in the block."
import numpy as np,cv2,sys
from scipy.optimize import least_squares
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation as Ro
from dipray import pr
from egrsolve import near
L=dict(v1=[(68,367),(125,348),(190,328),(250,300),(300,288),(370,287),(440,297),(510,312),(570,328),(615,342),(680,358),(750,376)],
 v2=[(948,222),(1015,223),(1080,219),(1140,217),(1205,228),(1260,250),(1320,283),(1375,316),(1410,335),(1460,362),(1515,396)],
 v3=[(803,967),(725,950),(685,940),(650,915),(600,895),(560,883),(515,880),(470,885),(420,905),(370,922),(310,930),(250,930),(190,935),(130,943),(60,945),(13,947)],
 v4=[(840,835),(935,833),(1060,829),(1165,826),(1205,845),(1290,872),(1370,915),(1430,955),(1480,988),(1560,1040),(1625,1075)])
EYE=dict(v1=(617,318),v2=(1415,317),v3=(172,914),v4=(1485,965));CLIP=dict(v1=(615,342),v2=(1406,335),v3=(176,934),v4=(1470,985))
W={k:np.array(v,float) for k,v in L.items()};M={k:v.mean(0) for k,v in W.items()}
ENG=np.array([(912,405),(913,455),(917,503),(928,555),(952,612),(1005,668)],float);ENG2=np.array([(1103,800),(1112,850),(1097,910),(1077,960)],float)
H=np.array([153,-174,-37.]);EB=np.array([313,-254,158.]);NK=9;T=np.linspace(0,1,NK);U=np.linspace(0,1,90)
from scipy.spatial import cKDTree
from dipray import mesh
def cloud():
 S=np.concatenate([mesh('V8Engine','(head0|manifold0|cover0|coverlip0|manshield)$'),mesh('V8Block','(block|mountbody0|plug.)$')]);S=S[(S.max(1)[:,0]>100)&(S.min(1)[:,1]<-60)&(S.max(1)[:,1]>-400)];n=np.cross(S[:,1]-S[:,0],S[:,2]-S[:,0]);a=np.linalg.norm(n,axis=1)/2;k=a>1e-6;S,n,a=S[k],n[k]/a[k,None]/2,a[k]
 g=np.random.default_rng(0);i=np.repeat(np.arange(len(a)),np.maximum(1,(a/9).astype(int)));u=g.random((len(i),2));f=u.sum(1)>1;u[f]=1-u[f];p=S[i,0]+(S[i,1]-S[i,0])*u[:,:1]+(S[i,2]-S[i,0])*u[:,1:];return cKDTree(p),p,n[i]
KD,KP,KN=cloud()
def clear(C):
 d,i=KD.query(C,k=4);v=((C[:,None]-KP[i])*KN[i]).sum(2);e=np.where((v>0).mean(1)>=.5,1,-1);return e*d[:,0]
def curve(P):return CubicSpline(T,P,bc_type='natural')(U)
def cam(C,v,c0):
 Q=Ro.from_rotvec(v[:3]).apply(C-c0);s=np.exp(v[5])/(1-Q[:,2]/1500.);return np.stack([Q[:,0]*s+v[3],-Q[:,1]*s+v[4]],1)
def unpack(x):return x[:3*NK].reshape(NK,3),x[3*NK],x[3*NK+1:3*NK+4],x[3*NK+4:]
def res(x):
 P,uc,E,V=unpack(x);C=curve(P);c0=C.mean(0);cl=np.array([np.interp(uc,U,C[:,k]) for k in range(3)]);r=[]
 for i,n in enumerate(W):
  v=V[6*i:6*i+6];q=cam(C,v,c0);w=W[n]-M[n];r+=[near(w,q)[0].ravel(),near(q[::4],w)[0].ravel(),2*(q[0]-w[0]),2*(q[-1]-w[-1])];e=cam(np.array([E,cl]),v,c0);r+=[1.5*(e[0]-EYE[n]+M[n]),1.5*(e[1]-CLIP[n]+M[n]),[60*(v[5]-V[5]-np.log(dict(v1=1.,v2=.82,v3=1.03,v4=1.)[n]))]]
 q=pr(C);lo=int(.5*len(q));r+=[.6*near(ENG,q[lo:])[0].ravel(),.6*near(ENG2,q[:lo+10])[0].ravel(),.6*(pr(cl)[0]-(917,503)),.6*(q[-1]-(912,405)),1.5*(near(H[None,1:],C[9:13,1:])[0].ravel()),1.5*(near(H[None,[0,2]],C[9:13][:,[0,2]])[0].ravel()),4*(E-EB)]
 q=clear(C[16:]);r+=[1.5*np.minimum(q-9,0)];d=np.linalg.norm(np.diff(P,axis=0),axis=1);r+=[.5*(d-d.mean()),.12*np.diff(P,3,axis=0).ravel()];return np.concatenate([np.ravel(a) for a in r])
if __name__=='__main__':
 P1=np.array([(135,-168,-80),(155,-176,-32),(178,-165,12),(192,-158,40),(212,-185,75),(240,-225,115),(285,-255,140),(312,-276,165),(335,-280,215)],float)
 best=None;rng=np.random.default_rng(int(sys.argv[1]))
 for t in range(int(sys.argv[2])):
  P0=P1+rng.normal(0,8,P1.shape);C=curve(P0);c0=C.mean(0);cl=C[70];X=[P0.ravel(),[.8],EB];s=0
  for n in W:
   w=W[n]-M[n];b=None
   def g(v):q=cam(C,v,c0);e=cam(np.array([EB,cl]),v,c0);return np.concatenate([near(w,q)[0].ravel(),near(q[::5],w)[0].ravel(),2*(q[0]-w[0]),2*(q[-1]-w[-1]),2*(e[0]-EYE[n]+M[n])])
   for k in range(10):
    f=least_squares(g,np.r_[Ro.random(random_state=1000*int(sys.argv[1])+100*t+k).as_rotvec(),0,0,.8],loss='soft_l1',f_scale=15,max_nfev=25)
    if b is None or f.cost<b.cost:b=f
   X.append(b.x)
  f=least_squares(res,np.concatenate(X),loss='soft_l1',f_scale=6,max_nfev=60,x_scale='jac');print(t,round(f.cost,1),end=' | ',flush=True)
  if best is None or f.cost<best.cost:best=f
 f=least_squares(res,best.x,loss='soft_l1',f_scale=4,max_nfev=200,x_scale='jac');P,uc,E,V=unpack(f.x);C=curve(P);print('\ncost',f.cost,'clip at',uc);np.savez(f'dipshape_{sys.argv[1]}.npz',x=f.x,P=P,C=C,E=E,uc=uc,cost=f.cost)
 print(P.round(0),'length',np.linalg.norm(np.diff(C,axis=0),axis=1).sum().round(1),'eye',E.round(0),'mm/px',np.exp(-V[5::6]).round(3))

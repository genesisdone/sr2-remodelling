import numpy as np,sys
from scipy.optimize import least_squares as LS
from scipy.spatial.transform import Rotation as R
z=np.load('chk/AutoGearbox_0.npz',allow_pickle=True);N=z['N'].astype(str);t=z['T']*1000
G=[((2,53,-195),(617,490),(601,468),1.5),((140,214.5,-253),(541,416),(690,514),3),((-140,214.5,-253),(725,421),(517,516),3),((0,408,-279),(652,335),None,3),((80,492,-257),(605,271),None,2)]
X=np.array([g[0] for g in G],float)
# mirrored pairs: driver side, passenger side, in picture 1 and 2; start (x,y,z)
S={'stud':((650,205),(702,206),(618,698),(578,698),(34.4,580,-140)),'lens':((477,628),(716,630),(758,331),(443,322),(230,-300,-200)),'ball':((222,643),(940,650),(1108,325),(125,295),(700,-300,-230)),'bush':((336,422),(873,434),(882,500),(347,482),(460,120,-160)),'beamhole':((343,117),(985,160),None,None,(450,640,-150))}
K=list(S);a=np.linspace(0,2*np.pi,72,endpoint=False)
def proj(c,Y):
 r=R.from_rotvec(c[1:4]).as_matrix();v=(Y-c[4:7]*1000)@r.T;return np.stack([605.5+c[0]*1000*v[:,0]/v[:,2],454+c[0]*1000*v[:,1]/v[:,2]],1)
def tyre(c,s,y,zz):return proj(c,np.concatenate([np.stack([0*a+x,y+r*np.cos(a),zz+r*np.sin(a)],1) for x,r in((s*703,330),(s*805,338),(s*907,330))]))
def res(q):
 c1,c2,Yw,Zw=q[:7],q[7:14],q[14]*1000,q[15]*1000;P=q[17:].reshape(-1,3)*1000;e=[]
 p1,p2=proj(c1,X),proj(c2,X)
 for i,g in enumerate(G):
  e+=list((p1[i]-g[1])/g[3])
  if g[2]:e+=list((p2[i]-g[2])/g[3])
 for i,k in enumerate(K):
  x,y,zz=P[i];off=q[16]*100
  if k=='stud':x=34.4;off=0
  Y=np.array([[x+off,y,zz],[-x+off,y,zz]]);u=proj(c1,Y);v=proj(c2,Y);w=2 if k in('stud','lens') else 4
  e+=list(((u[0]-S[k][0])/w))+list(((u[1]-S[k][1])/w))
  if S[k][2]:e+=list(((v[0]-S[k][2])/w))+list(((v[1]-S[k][3])/w))
 e.append((P[0][2]+140)/6);e.append(q[16]*100/8)
 L=tyre(c1,1,Yw,Zw);Q=tyre(c1,-1,Yw,Zw);e+=list(np.array([L[:,1].max()-817,Q[:,1].max()-803,Q[:,0].max()-1162,L[:,0].max()-205,Q[:,0].min()-885])/6)
 L=tyre(c2,1,Yw,Zw);Q=tyre(c2,-1,Yw,Zw);e+=list(np.array([Q[:,1].max()-512,L[:,1].max()-548,Q[:,0].max()-170,L[:,0].min()-1068])/6)
 e+=[(c1[0]-c2[0])/.05] if FS else []
 return np.array(e)
b1=np.diag([-1,-1,1.]);b2=np.diag([1,1,1.]) # picture 2: right = +x, down = +y
P0=np.array([S[k][4] for k in K],float).ravel()/1000
for FS in(0,1):
 best=None
 for f in(1.0,1.4):
  for t1 in(-.3,0,.3):
   for t2 in(-.3,0,.3):
    q0=np.r_[f,(R.from_euler('x',t1)*R.from_matrix(b1)).as_rotvec(),0,.3,-1.7,f,(R.from_euler('x',t2)*R.from_matrix(b2)).as_rotvec(),0,.2,-1.7,-.3,-.18,0,P0]
    try:s=LS(res,q0,max_nfev=150,loss='soft_l1')
    except Exception:continue
    if best is None or s.cost<best.cost:best=s
 q=best.x;print('same f' if FS else 'free f','cost %.1f f %.3f %.3f wheel y %.0f z %.0f off %.0f'%(best.cost,q[0],q[7],q[14]*1000,q[15]*1000,q[16]*100),'cams',(q[4:7]*1000).round(),(q[11:14]*1000).round())
 for k,p in zip(K,q[17:].reshape(-1,3)*1000):print('  ',k,p.round(),'from wheel line:',round(p[1]-q[14]*1000))
 J=best.jac;C=np.linalg.pinv(J.T@J)*2*best.cost/max(1,J.shape[0]-J.shape[1]);print('  spread wheel y %.0f mm, stud y %.0f mm'%(np.sqrt(C[14,14])*1000,np.sqrt(C[18,18])*1000))
 np.save('under2.npy',q)

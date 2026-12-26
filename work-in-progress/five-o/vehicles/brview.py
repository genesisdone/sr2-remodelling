"""python brview.py : the bracket straight from the dump, seen from the same three sides as its shop photos (cameras of brfit.npz)"""
import numpy as np,cv2 as cv
T='@TEMP@/';z=np.load(T+'chk/AutoGearbox_0.npz',allow_pickle=True);N=np.array([str(n) for n in z['N']]);k=np.isin(N,['cableplate','cablelip']);t=z['T'][k]*1000
b=lambda a,c,d:np.array([d,82+a,-118+c],float);o=b(-29,-3,202);u=lambda v:v/np.linalg.norm(v);ex=u(np.array([0,67,8.]));ey=u(np.array([0,8,-67.]));ez=np.array([-1.,0,0]);L=np.stack([(t-o)@ex,(t-o)@ey,(t-o)@ez],-1)
q=np.load(T+'brfit.npz',allow_pickle=True);C=q['C'];S='@PHOTOS@/single/'
def rot(r):
 a=np.linalg.norm(r);k=r/a;K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
R=[]
for j,f in enumerate(('shop_f4az7b229a_1.png','shop_f4az7b229a_2.png','shop_f4az7b229a_3.png','gear_bracket_mounted.png')):
 i=cv.imread(S+f);c=C[j];M=rot(c[:3]);Y=L@M.T;w=c[3]/(1+Y[...,2]*c[6]/1000);P=np.stack([Y[...,0]*w+c[4],Y[...,1]*w+c[5]],-1);s=2
 if j==3:P-=(540,460)
 h,W=i.shape[:2];o_=np.full((h*s,W*s,3),255,np.uint8);n=np.cross(Y[:,1]-Y[:,0],Y[:,2]-Y[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9
 for a in np.argsort(-Y[:,:,2].mean(1)):
  g=70+130*abs(n[a]@u(np.array([.4,-.6,-.7])));cv.fillConvexPoly(o_,np.int32(P[a]*s),(g,g,g) if n[a,2]<0 or 1 else (0,0,255));cv.polylines(o_,[np.int32(P[a]*s)],True,(g*.8,)*3,1)
 i2=cv.resize(i,None,fx=s,fy=s,interpolation=cv.INTER_CUBIC);r=np.hstack([i2,o_]);r=cv.resize(r,(1000,int(r.shape[0]*1000/r.shape[1])));R.append(r)
m=max(r.shape[0] for r in R);R=[np.vstack([r,np.full((m-r.shape[0],1000,3),255,np.uint8)]) for r in R];cv.imwrite(T+'c.jpg',np.vstack([np.hstack(R[:2]),np.hstack(R[2:])]))

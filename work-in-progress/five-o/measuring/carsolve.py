"camera of head_in_car.png from points of the head that are already known"
from pl import *
S1='@PHOTOS@/single/'
K={(142.2,37.8,33):(993,330),(142.2,-37.8,33):(1030,418),(191.3,1.4,-2.6):(1118,447),(136,-100,20):(1030,518),(54.5,-50.4,-40):(777,596),(11.2,-43,31):(687,370),(35,-48.6,34.6):(742,408),(-34.6,-52,20):(545,455),(-91.4,-34,-7):(410,462),(-9,-60,-39):(613,590),(-32.6,-60,-24.8):(560,560),(143.4,-100,-29):(1034,652),(117,-46.5,41.5):(935,345)}
P3=np.array(list(K),float);P2=np.array(list(K.values()),float)
def proj(c,X):q=Ro.from_rotvec(c[:3]).apply(np.atleast_2d(np.asarray(X,float)))+c[3:6];return q[:,:2]/q[:,2:]*c[6]+A2+c[7:9]
A2=np.array([600,450.])
def f(c):e=(proj(c,P3)-P2);return np.r_[e.ravel(),(np.log(max(c[6],50)/1700))*20,c[7]/8,c[8]/8]
R=look((.0,-.8,.6),(0,.6,.8));C=np.array([10,-330,240.]);x0=np.r_[Ro.from_matrix(R).as_rotvec(),-R@C,1700,0,0]
b=least_squares(f,x0,loss='soft_l1',f_scale=4,x_scale='jac',max_nfev=400);np.save('carcam.npy',b.x)
if __name__=='__main__':
 for k,v,e in zip(K,P2,proj(b.x,P3)-P2):print(k,v,e.round(1))
 R=Ro.from_rotvec(b.x[:3]).as_matrix();print('f',b.x[6:].round(),'C',(-R.T@b.x[3:6]).round())
def cray(p):
 c=b.x;R=Ro.from_rotvec(c[:3]).as_matrix();d=R.T@np.r_[(np.array(p,float)-A2-c[7:9])/c[6],1];return -R.T@c[3:6],d/np.linalg.norm(d)
def con(p,a,q):o,d=cray(p);return (o+d*(q-o[a])/d[a]).round(1)

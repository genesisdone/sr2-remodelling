"camera of manifold_in_car.png (engine coordinates)"
from plsolve import *
A2=np.array([600,450.])
K={(0,-243.2,375.5):(413,222),(0,-175.8,375.5):(528,232),(-42.7,-209.5,375.5):(463,168),(42.7,-209.5,375.5):(478,285),(54.5,-259.9,376):(408,288),(54.5,-159.1,376):(557,302),(120.5,-112.7,375):(643,396),(148.5,-399.4,358):(172,450),(88.2,-437.4,342):(75,355),(161.7,-456.7,342):(45,487),(-149.7,-371.3,358):(190,20)}
P3=np.array(list(K),float);P2=np.array(list(K.values()),float)
def proj(c,X):q=Ro.from_rotvec(c[:3]).apply(np.atleast_2d(np.asarray(X,float)))+c[3:6];return q[:,:2]/q[:,2:]*c[6]+A2+c[7:9]
def f(c):e=(proj(c,P3)-P2);return np.r_[e.ravel(),(np.log(max(c[6],50)/1500))*15,c[7]/8,c[8]/8]
b=None
for d,u in(((.5,.1,.85),(-1,0,.3)),((.2,0,1),(-1,0,.1)),((.6,.2,.7),(-1,.2,.4))):
 R=look(d,u);C=np.array([80,-150,300.])+np.array(d)*700;x0=np.r_[Ro.from_matrix(R).as_rotvec(),-R@C,1500,0,0];s=least_squares(f,x0,loss='soft_l1',f_scale=4,x_scale='jac',max_nfev=400)
 if b is None or s.cost<b.cost:b=s
def cray(p):
 c=b.x;R=Ro.from_rotvec(c[:3]).as_matrix();d=R.T@np.r_[(np.array(p,float)-A2-c[7:9])/c[6],1];return -R.T@c[3:6],d/np.linalg.norm(d)
def con(p,a,q):o,d=cray(p);return (o+d*(q-o[a])/d[a]).round(1)
if __name__=='__main__':
 for k,v,e in zip(K,P2,proj(b.x,P3)-P2):print(k,v,e.round(1))
 R=Ro.from_rotvec(b.x[:3]).as_matrix();print('f',b.x[6:].round(),'C',(-R.T@b.x[3:6]).round(),b.cost)
 n=lambda x,y:((700+x)/2.1333,(560+y)/2.1333)
 for z in(355,370,385,400):print(z,'bolt',con(n(652,378),2,z),'L top',con(n(272,283),2,z),'L low',con(n(400,490),2,z),'R up',con(n(790,315),2,z),'bend',con(n(860,400),2,z))
 print('rail edge',con(n(500,480),2,350))
 for q in((157,-134,298),(157,-5,298),(150,-134,385)):print(q,(proj(b.x,q)*2.1333-[700,560]).round())

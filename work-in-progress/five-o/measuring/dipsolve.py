import numpy as np,cv2
from scipy.optimize import least_squares
from scipy.ndimage import distance_transform_edt
X=np.array([(282,-393,139),(282,-293,139),(282,-193,139),(282,-93,139),(137,-337,-41),(137,-141,-41),(137,-33,-41),(290,-420,-48),(160,-277,66),(152,-73,58),(334,-447,190),(334,-332,190),(334,-232,190),(334,-131,190)],float)
x=np.array([(672,632),(884,632),(1095,632),(1298,628),(765,1003),(1125,988),(1320,985),(617,965),(890,792),(1262,800),(535,415),(797,415),(1002,413),(1215,408)],float)
W=np.array([0.]*4+[1.]*6+[1.]*4)[:,None]
def cam(p):R,_=cv2.Rodrigues(p[:3]);return R,p[3:6],p[6]
def pr(p,X):R,t,f=cam(p);q=X@R.T+t;return q[:,:2]/q[:,2:]*f+(846,660)
# looks along -x: photo right = +y, down = -z, depth = -x
R0=np.array([[0,1,0],[0,0,-1],[-1,0,0]],float);p0=np.r_[cv2.Rodrigues(R0)[0].ravel(),220,120,2000,3600.]
b=None
for f in(1500,2500,4000,7000):
    p=p0.copy();p[6]=f;p[5]=f/2.1+300;r=least_squares(lambda q:((pr(q,X)-x)*W).ravel(),p,loss='soft_l1',f_scale=6,x_scale=np.r_[.1,.1,.1,50,50,300,500.])
    if b is None or r.cost<b.cost:b=r
P=b.x;print('f',P[6],'t',P[3:6]);print(np.c_[x,(pr(P,X)-x).round(1)])
if __name__=='__main__':
    np.save('dipcam.npy',P)
    z=np.load('@TEMP@/chk/V8Block_0.npz');N=z['N'].astype(str);T=z['T']*1000
    B=T[N=='block'].reshape(-1,3);s=B[(abs(B[:,1]+172)<22)&(B[:,2]<30)&(B[:,2]>-90)&(B[:,0]>60)];print('block near hole',s.round(0)[::3])
    R,t,f=cam(P);print('camera at',(-R.T@t).round(0))
    ray=lambda u:unit(R.T@np.array([(u[0]-846)/f,(u[1]-660)/f,1.]));unit=lambda v:v/np.linalg.norm(v);c=-R.T@t
    for n,u,X0 in(('hole',(1072,975),150),('hole',(1072,975),165),('clip',(915,500),300),('clip',(915,500),320),('eye bolt',(968,545),290),('ring',(912,385),330),('ring',(912,385),350)):
        d=ray(u);print(n,X0,(c+d*(X0-c[0])/d[0]).round(0))

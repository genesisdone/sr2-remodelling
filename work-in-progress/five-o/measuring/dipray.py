import numpy as np,cv2,sys
P=np.load('dipcam.npy');R,_=cv2.Rodrigues(P[:3]);t=P[3:6];f=P[6];c=-R.T@t
def ray(u):d=R.T@np.array([(u[0]-846)/f,(u[1]-660)/f,1.]);return d/np.linalg.norm(d)
def pr(X):q=np.atleast_2d(X)@R.T+t;return q[:,:2]/q[:,2:]*f+(846,660)
def mesh(m,pat):
    import re;z=np.load(f'@TEMP@/chk/{m}_0.npz');N=z['N'].astype(str);return z['T'][[bool(re.match(pat,n)) for n in N]]*1000
def hit(T,o,d):
    a,b,e=T[:,0],T[:,1]-T[:,0],T[:,2]-T[:,0];h=np.cross(d,e);k=(b*h).sum(1);k=np.where(abs(k)<1e-9,1e-9,k);s=o-a;u=(s*h).sum(1)/k;q=np.cross(s,b);v=(q@d)/k;w=(e*q).sum(1)/k;g=(u>=0)&(v>=0)&(u+v<=1)&(w>0);return None if not g.any() else o+d*w[g].min()
if __name__=='__main__':
    H=mesh('V8Engine','head0');print('nuts upper',pr([(286,-393,139)]).round(),'lower',pr([(244,-363,97)]).round(),'cover bolts on',pr([(334,-332,190)]).round())
    for u in((968,545),(960,495),(700,588),(672,632),(915,500)):print(u,[None if (r:=hit(mesh('V8Engine',k),c,ray(u))) is None else r.round(0) for k in('head0','cover0|coverlip0','manifold0')])

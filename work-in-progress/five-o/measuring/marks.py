import numpy as np,pyvista as pv
from pl import *
d=np.load('@TEMP@/chk/V8Intake_0.npz');T=d['T']*1000-np.array([0,-209.5,431.]);K=d['N'].astype(str)
def me(n):
 g=T[K==n].reshape(-1,3);return pv.PolyData(g,np.c_[np.full(len(g)//3,3),np.arange(len(g)).reshape(-1,3)].ravel())
M={n:me(n) for n in('intakehead','throttle','canister')}
def hit(v,x,y,n):
 C,D=ray(v,(x,y));p,i=M[n].ray_trace(C,C+D*5000);return p[0].round(1).tolist() if len(p) else None
if __name__=='__main__':
 
 for t,v,x,y,n in(('UBCI','4611',760,500,'intakehead'),('UBCI left','4611',742,500,'intakehead'),('oval left','4611',571,512,'intakehead'),('oval right','4611',634,506,'intakehead'),('CAST','4611',664,475,'intakehead'),('round','4611',820,508,'intakehead'),('thr oval','4611',1056,341,'throttle'),('thr oval top','4611',1056,308,'throttle'),('label up','4611',891,255,'intakehead'),('label down','4611',895,380,'intakehead'),('can label mid','4611',131,335,'canister'),('can up','4611',178,277,'canister'),('can low','4611',166,398,'canister'),('C39','4611',243,434,'canister')):print(t,hit(v,x,y,n))

"Return pipe: its shape in space off four photos (two of Ford's, two of 1A Auto's). A chain of straights with round bends, four cameras."
import numpy as np,cv2,json
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
S='@PHOTOS@/single/';O='@SHEETS@/'
L=dict(
 egr_ford_a=[(862,400),(838,365),(820,345),(760,335),(700,315),(640,275),(605,230),(580,208),(540,215),(480,250),(400,305),(330,350),(270,405),(215,465),(160,500),(110,520),(60,556),(36,583)],
 egr_ford_b=[(34,558),(50,515),(70,480),(110,425),(150,370),(190,315),(245,290),(300,310),(360,342),(420,355),(500,362),(580,380),(650,405),(720,430),(800,430),(840,437),(862,465),(857,512)],
 egr_tube=[(35,520),(65,490),(100,450),(145,405),(200,350),(265,315),(320,350),(380,395),(450,410),(530,425),(600,445),(680,475),(750,495),(800,485),(840,505),(856,535),(855,585)],
 egr_tube_b=[(62,363),(45,395),(48,425),(58,460),(65,505),(120,460),(180,430),(240,428),(320,442),(420,460),(520,475),(620,490),(720,510),(770,525),(810,532),(845,510),(860,473)])
SC=dict(egr_ford_a=.665,egr_ford_b=.665,egr_tube=.655,egr_tube_b=.655) # mm a pixel: 14.3 mm pipe, off the published nuts (27 and 25.4 mm)
K=list(L);W={k:np.array(v,float)-450 for k,v in L.items()}
NP=9 # collar tip, bend right behind the collar, tip, bend near the collar, big bend, offset 1, offset 2, end of straight, elbow, nut end
RAD=[40,40,30,45,45,60,40]
def curve(P,n=14):
 o=[P[0]]
 for j in range(1,len(P)-1):
  a,b=P[j-1]-P[j],P[j+1]-P[j];la,lb=np.linalg.norm(a),np.linalg.norm(b);a,b=a/la,b/lb;c=np.clip(a@b,-1,1);h=np.arccos(c)/2;t=min(RAD[j-1]/max(np.tan(h),1e-3),.48*la,.48*lb);p,q=P[j]+a*t,P[j]+b*t;s=np.linspace(0,1,7)[:,None]
  o.extend((1-s)**2*p+2*s*(1-s)*(P[j]*.9+.05*(p+q))+s*s*q)
 o.append(P[-1]);o=np.array(o);d=np.r_[0,np.linalg.norm(np.diff(o,axis=0),axis=1).cumsum()];t=np.linspace(0,d[-1],110);return np.stack([np.interp(t,d,o[:,k]) for k in range(3)],1)
def cam(C,v):
 Q=Ro.from_rotvec(v[:3]).apply(C-C.mean(0));s=np.exp(v[5])/(1-Q[:,2]/1400.);return np.stack([Q[:,0]*s+v[3],-Q[:,1]*s+v[4]],1)
def near(a,B):
 u,w=B[:-1],B[1:]-B[:-1];t=np.clip(((a[:,None]-u)*w).sum(2)/np.maximum((w*w).sum(1),1e-9),0,1);D=a[:,None]-u-t[...,None]*w;i=(D**2).sum(2).argmin(1);r=np.arange(len(a));return D[r,i],i+t[r,i]
def res(x,full=False):
 P=x[:3*NP].reshape(NP,3);C=curve(P);r=[]
 for k,n in enumerate(K):
  v=x[3*NP+6*k:][:6];q=cam(C,v);w=W[n];d,i=near(w,q);r+=[d.ravel(),near(q[::3],w)[0].ravel(),3*(q[0]-w[0]),3*(q[-1]-w[-1]),np.minimum(np.diff(i),0)*2,[60*(v[5]-np.log(1/SC[n]))]]
  # which way the ends look and which leg passes in front, as anybody can see it on the photos
  R=Ro.from_rotvec(v[:3]);e=R.apply(P[-1]-P[-2]);e=e[2]/np.linalg.norm(e);t=R.apply(P[0]-P[1]);t=t[2]/np.linalg.norm(t)
  if n=='egr_ford_a':r+=[[80*max(0,.55-e),80*max(0,.05-t)]]
  if n=='egr_ford_b':r+=[[80*max(0,.1-t)]]
  if n=='egr_tube_b':Q=R.apply(C)[:,2];r+=[[80*max(0,e),.5*max(0,30+Q[8:20].mean()-Q[36:48].mean())]]
 r.append([.25*(np.linalg.norm(P[1]-P[0])-58)])
 return np.concatenate([np.ravel(t) for t in r])
if __name__=='__main__':
 best=None
 import sys
 def run(t):
  rng=np.random.default_rng(t);P0=np.load(O+'egrshape0.npz')['P']+rng.normal(0,12 if t else 0,(NP,3));C=curve(P0);X=[P0.ravel()]
  for n in K:
   w=W[n];b=None
   def g(v):
    q=cam(C,v);R=Ro.from_rotvec(v[:3]);e=R.apply(P0[-1]-P0[-2]);e=e[2]/np.linalg.norm(e);h=[]
    if n=='egr_ford_a':h=[200*max(0,.55-e)]
    if n=='egr_tube_b':h=[200*max(0,e)]
    return np.concatenate([near(w,q)[0].ravel(),near(q[::5],w)[0].ravel(),3*(q[0]-w[0]),3*(q[-1]-w[-1]),h])
   for q in range(16):
    f=least_squares(g,np.r_[Ro.random(random_state=100*t+q).as_rotvec(),0,0,.42],loss='soft_l1',f_scale=15,max_nfev=20)
    if b is None or f.cost<b.cost:b=f
   X.append(b.x)
  return least_squares(res,np.concatenate(X),loss='soft_l1',f_scale=6,max_nfev=60,x_scale='jac')
 from concurrent.futures import ProcessPoolExecutor
 for t in range(int(sys.argv[1]),int(sys.argv[2])):
  f=run(t);print(t,round(f.cost,1),end=' | ',flush=True)
  if best is None or f.cost<best.cost:best=f
 f=least_squares(res,best.x,loss='soft_l1',f_scale=4,max_nfev=150,x_scale='jac');x=f.x;P=x[:3*NP].reshape(NP,3);C=curve(P);print('\ncost',f.cost);o=[]
 for k,n in enumerate(K):
  v=x[3*NP+6*k:][:6];q=cam(C,v)+450;i=cv2.imread(S+n+'.png');s=900/i.shape[1];i=cv2.resize(i,None,fx=s,fy=s);cv2.polylines(i,[np.int32(q)],0,(0,0,255),2);print(n,'mm a pixel',round(np.exp(-v[5]),3),'off',np.abs(near(W[n],q-450)[0]).mean().round(1));o.append(i[130:680])
 cv2.imwrite(O+'lists/egr'+sys.argv[1]+'.jpg',np.vstack([np.hstack(o[:2]),np.hstack(o[2:])]));np.savez(O+'egrshape_'+sys.argv[1]+'.npz',P=P,C=C,cost=f.cost,x=x)
 d=np.diff(P,axis=0);l=np.linalg.norm(d,axis=1);u=d/l[:,None];print('straights',l.round());print('bends',np.degrees(np.arccos(np.clip((u[:-1]*u[1:]).sum(1),-1,1))).round());print('ends apart',np.linalg.norm(P[-1]-P[0]).round())

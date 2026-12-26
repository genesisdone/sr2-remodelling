import numpy as np,cv2
from scipy.optimize import least_squares
from pl import *
d=np.load('@TEMP@/chk/V8Intake_0.npz');T=d['T']*1000-np.array([0,-209.5,431.]);K=d['N'].astype(str);t=T[K=='throttle'].reshape(-1,3)
sz_={'4647':(1199,655),'4649':(1199,751),'4633':(975,899)}
for k,v in sz_.items():W[k]=v
xs=np.sort(t[:,0]);print('throttle x',xs[0],xs[-1]);XF=xs[0];XM=xs[-1];q=t[np.abs(t[:,0]-XM)<1.5];RM=np.hypot(q[:,1],q[:,2]).max();q=t[(np.hypot(abs(t[:,1])-37.8,abs(t[:,2])-33)<9)];xf2=np.unique(q[:,0].round(1));print('flange near holes x',xf2[:12],'mouth r',RM)
XB=XF+float(__import__('os').environ.get('TH','12'))
H={'4647':{(37.8,33):(358,104),(-37.8,33):(788,99),(37.8,-33):(353,445),(-37.8,-33):(793,451)},'4649':{(-37.8,-33):(421,583),(37.8,-33):(861,588)},'4633':{(-37.8,33):(517,630),(-37.8,-33):(691,618)}}
C={'4649':(XM,RM,[(450,215),(520,110),(662,67),(800,97),(883,208)]),'4633':(XM,RM,[(495,455),(594,378),(693,455),(594,527)]),'4647':(XF,33.5,[(394,278),(767,278),(580,113),(580,443)])}
F={'pinend':{'4647':(1161,490),'4649':(56,562),'4611':(977,731),'4713':(985,677),'4617':(966,104),'4633':(703,745)},
'pinbase':{'4647':(1127,490),'4649':(88,560),'4611':(975,712),'4713':(982,652),'4633':(701,725)},
'grom':{'4647':(1140,173),'4649':(57,328),'4611':(954,625),'4713':(962,540),'4633':(551,768)},
'S2h':{'4649':(72,262),'4611':(961,588),'4713':(968,498)},'S2l':{'4649':(88,345),'4611':(921,602),'4713':(926,515)},
'S1l':{'4611':(879,543),'4713':(881,474)},'S1h':{'4611':(920,535)},
'dot':{'4647':(1063,335),'4611':(888,662),'4713':(892,600),'4633':(663,751)},
'rib':{'4611':(942,682),'4713':(950,623)},
'tipF':{'4611':(842,689),'4713':(848,636),'4617':(836,166),'4649':(152,697)},
'tipB':{'4649':(210,697)},
'Jend':{'4611':(869,580),'4713':(868,522),'4617':(850,260),'4647':(907,285)},'Jroot':{'4611':(889,608),'4713':(886,551),'4617':(863,221)},
'boss':{'4611':(1021,612),'4713':(1029,541)},'hook':{'4611':(1043,593),'4713':(1050,532),'4617':(1031,250),'4649':(281,375)},
'topfold':{'4649':(320,240),'4633':(508,672)},'topup':{'4649':(228,183)},
'boxR':{'4649':(92,605)}}
fr=list(sz_);nm=[k for k in F if len(F[k])>1];n=len(nm)
def cam(x,v):return CAM[v] if v in CAM else x[3*n+9*fr.index(v):][:9]
an=np.linspace(0,2*np.pi,73)
V_=list(dict.fromkeys(v for k in nm for v in F[k]));V_+=[v for v in fr if v not in V_]
B={v:([nm.index(k) for k in nm if v in F[k]],np.array([F[k][v] for k in nm if v in F[k]],float)) for v in V_}
def res(x,full=False):
 r=[];L={};X=x[:3*n].reshape(-1,3)
 for v in V_:
  I,p=B[v];c=cam(x,v);E=pr(c,X[I],v)-p;r.append(E.ravel()/2)
  if full:L.update({(nm[i],v):round(float(np.hypot(*e)),1) for i,e in zip(I,E)})
  if v in fr:
   h=list(H[v].items());E=pr(c,np.array([[XF if v=='4647' else XB,y,z] for (y,z),_ in h]),v)-np.array([p for _,p in h],float);r.append(E.ravel()/1.5)
   a,rr,P=C[v];g=pr(c,np.c_[np.full(73,a),rr*np.cos(an),rr*np.sin(an)],v);e=np.hypot(*np.moveaxis(g[None]-np.array(P,float)[:,None],2,0)).min(1);r.append(e/2);r.append([c[7]/40,c[8]/40,(c[6]-4500)/1500])
   if full:L.update({(v,k):round(float(np.hypot(*q)),1) for (k,_),q in zip(h,E)});L[v,'rim']=e.round(1).tolist()
 return L if full else np.concatenate(r)
def rot(fwd,up):
 f_=np.array(fwd,float);f_/=np.linalg.norm(f_);rt=np.cross(f_,up);rt/=np.linalg.norm(rt);dn=np.cross(f_,rt);return np.array([rt,dn,f_])
G={'4647':((.88,0,.47),(0,0,1),5.6,(XF,0,0),(577,275)),'4649':((-1,0,.45),(0,0,1),5.8,(XB,0,-33),(641,585)),'4633':((-1,.25,0),(0,1,0),2.6,(XM,0,0),(594,453))}
x0=[]
for k in nm:
 o={v:p for v,p in F[k].items() if v in CAM};x0+=list(tri(o)[0]) if len(o)>1 else [130,-75,0]
for v in fr:
 fw,up,sc,X,p=G[v];R=rot(fw,up);f0=4500;D=f0/sc;t_=np.array([(p[0]-W[v][0]/2)/f0*D,(p[1]-W[v][1]/2)/f0*D,D])-R@np.array(X,float);x0+=[*Ro.from_matrix(R).as_rotvec(),*t_,f0,0,0]
s=least_squares(res,x0,x_scale='jac',loss='soft_l1',max_nfev=120);x=s.x
L=res(x,True)
for i,k in enumerate(nm):print(k,x[3*i:3*i+3].round(1),{v:e for (a,v),e in L.items() if a==k})
print({k:e for k,e in L.items() if k[0] in fr});print('cost',s.cost.round(1),{v:cam(x,v)[6:].round(0).tolist() for v in fr});np.savez('levcam.npz',x=x,**{v:cam(x,v) for v in fr})

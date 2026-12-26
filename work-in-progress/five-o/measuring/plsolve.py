"intake head group: 10 photos, one set of points. Scale: foot holes 109 x 100.8 (the manifold's bushes, solved before)"
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
S='@PHOTOS@/single/plenum_'
W={'4713':(1200,742),'4712':(1200,741),'4613':(1200,795),'4611':(1200,832),'4617':(1200,889),'4635':(1095,900),'4638':(1055,900),'4640':(1028,900),'4644':(1200,889),'4631':(1200,867)}
P={ # name:{photo:px}
'foot-+':0,}
P={
'fA':{'4713':(325,580),'4611':(337,614),'4644':(318,719),'4617':(311,222),'4638':(825,478),'4640':(262,862)}, # -x front
'fB':{'4713':(677,578),'4611':(683,619),'4644':(318,137),'4617':(671,222),'4638':(775,774),'4640':(235,622)}, # +x front
'fC':{'4712':(854,550),'4613':(872,556),'4635':(926,767),'4644':(867,719),'4617':(291,529),'4638':(222,476),'4640':(717,861),'4631':(400,695)}, # -x rear
'fD':{'4635':(210,765),'4644':(861,137),'4617':(659,529),'4638':(207,775),'4640':(718,621)},
'b++':{'4713':(993,190),'4712':(177,333),'4611':(965,243),'4613':(267,411)},
'b-+':{'4713':(1018,370),'4712':(180,157),'4611':(975,437),'4613':(272,210)},
'h--':{'4640':(280,345)},'h+-':{'4640':(655,344)},'h-+':{'4640':(287,69)},'h++':{'4640':(656,68)},
'rim':{'4713':(1131,359),'4712':(51,324),'4613':(131,369),'4611':(1123,412),'4617':(1116,455)},
'can':{'4713':(183,283),'4712':(1054,254),'4613':(992,290),'4611':(214,329)},
'nut':{'4712':(1001,494),'4613':(988,494),'4617':(179,497)},
'pipe':{'4713':(175,198),'4611':(216,238)},
'stud':{'4713':(619,338),'4712':(577,87),'4613':(603,144),'4611':(625,412),'4635':(278,27)},
'earA':{'4713':(540,392),'4712':(647,167),'4613':(674,205),'4611':(545,456),'4631':(125,140)},
'earB':{'4713':(387,393),'4712':(797,168),'4613':(816,202),'4611':(396,453),'4631':(337,153)},
'bent':{'4713':(480,55),'4712':(710,513),'4613':(727,593),'4611':(505,85),'4635':(694,308),'4644':(1136,535)},
'root':{'4713':(606,148),'4712':(577,378),'4613':(606,452),'4611':(625,193),'4635':(373,248),'4644':(872,340)},
'big':{'4712':(801,480),'4613':(816,530),'4611':(410,188),'4713':(386,158),'4635':(838,399),'4644':(975,665),'4631':(273,637),'4638':(76,180)},
'hose':{'4713':(399,665),'4644':(27,632)},
'small':{'4713':(474,625),'4644':(180,492),'4638':(945,523)},
'eye':{'4712':(281,656),'4613':(344,688),'4617':(883,680),'4640':(947,458)},
'iac':{'4712':(688,671),'4613':(716,717),'4617':(481,845)},
'ibolt':{'4712':(729,483),'4613':(750,525),'4713':(457,150)},
'ibolt2':{'4617':(434,643)},
'pad1':{'4635':(675,414),'4631':(180,580)},'pad2':{'4635':(677,761),'4631':(199,742)},
'padO':{'4635':(760,590),'4631':(248,668)},
'scr1':{'4712':(215,487),'4613':(270,563),'4617':(945,735)},'scr2':{'4712':(218,571),'4613':(281,620),'4617':(947,690)},
'pin':{'4713':(985,665),'4611':(974,720),'4617':(965,112)},
'e1':{'4638':(391,185)},'e2':{'4638':(651,185)},'eO':{'4638':(521,185),'4631':(488,420)},
}
for k in('b++','b-+','rim','can','nut','pipe','scr1','scr2','pin'):[P[k].pop(v,None) for v in('4712','4713')]
P.update({'taA':{'4613':(603,183),'4611':(625,458),'4712':(577,130),'4713':(618,392)}, # washer under the nut of the stud
'capC':{'4613':(691,502),'4712':(661,452),'4713':(522,162),'4611':(536,196)}, # face of the black cap
'canM':{'4712':(445,575),'4613':(498,612)}, # far end of the idle valve's can, middle
'rimT':{'4611':(1128,295),'4613':(128,254)},'rimB':{'4617':(1113,336),'4611':(1118,531)}})
del P['rimT'],P['rimB']
# unknown: foot top z, flange hole half, flange x, everything else free
F0_=('fA','fB','fC','fD')
names=[k for k in P if k not in F0_ and k not in('h--','h+-','h-+','h++') and k not in('b++','b-+','e1','e2')];ph=list(W);nn=len(names)
def pts(q):
 zt,zb,yh,zh,xb,xf,ex,ez,ew=q[:9];X={k:q[9+3*i:12+3*i] for i,k in enumerate(names)}
 X.update({'b++':(xb,yh,zh),'b-+':(xb,-yh,zh),'e1':(ex,ew,ez),'e2':(ex,-ew,ez)})
 for a in '-+':
  for b in '-+':X['h'+a+b]=(xf,yh*(1 if a=='+' else -1),zh*(1 if b=='+' else -1))
 return X,zt,zb
F0={'fA':(-54.5,-50.4),'fB':(54.5,-50.4),'fC':(-54.5,50.4),'fD':(54.5,50.4)}
LOW={'4617','4638','4640','4644'} # photos that see the lower face of the foot
def look(d,up):
 z=-np.array(d,float)/np.linalg.norm(d);x=np.cross(z,up);x/=np.linalg.norm(x);y=np.cross(z,x);return np.array([x,y,z])
IN={'4713':((.1,-.62,.78),(0,.78,.62)),'4712':((.0,.62,.78),(0,-.78,.62)),'4613':((0,.55,.83),(0,-.8,.5)),'4611':((0,-.5,.86),(0,.8,.5)),'4617':((0,0,-1),(0,-1,0)),'4635':((.1,.95,.3),(0,0,1)),'4638':((-.65,0,-.75),(-1,0,.6)),'4640':((.65,0,-.75),(.6,0,1)),'4644':((0,0,-1),(1,0,0)),'4631':((-.2,.6,.77),(0,-.6,.6))}
def cam0(v):
 d,u=IN[v];R=look(d,u);f=4500.;D=f/3.2 if v not in('4644','4635','4638','4640') else f/5.3
 C=np.array(d,float)/np.linalg.norm(d)*D;C=C+[20,0,-10];return np.r_[Ro.from_matrix(R).as_rotvec(),-R@C,f,0,0]
def pr(c,X,v):
 q=Ro.from_rotvec(c[:3]).apply(np.atleast_2d(np.array(X,float)))+c[3:6];return q[:,:2]/q[:,2:]*c[6]+np.array(W[v])/2+c[7:9]
z0=[-60,-73,41,41,146,125,-70,-4,32];X0=dict(rim=(212,0,0),can=(-108,0,40),nut=(-108,20,-45),pipe=(-108,-20,48),stud=(42,-35,60),earA=(14,-30,45),earB=(-38,-30,45),bent=(-10,95,30),root=(38,45,36),big=(-40,55,26),hose=(-40,-110,-10),small=(-10,-85,-20),eye=(120,113,-65),iac=(-6,118,-6),ibolt=(-17,52,20),ibolt2=(-17,52,-40),pad1=(-17,44,24),pad2=(-17,44,-36),padO=(-35,44,-6),scr1=(150,60,20),scr2=(150,60,-20),pin=(165,-115,-15),taA=(42,-35,40),capC=(12,40,40),canM=(50,95,-6),eO=(-70,0,-4))
q0=np.r_[z0,np.concatenate([X0[k] for k in names])];nq=len(q0)
x0=np.r_[q0,np.concatenate([cam0(v) for v in ph])]
pairs=[(k,v,p) for k in P for v,p in P[k].items()]
def res(x,full=False):
 X,zt,zb=pts(x[:nq]);r=[];lab=[]
 for v in ph:
  c=x[nq+9*ph.index(v):nq+9*ph.index(v)+9];ks=[(k,p) for k,w,p in pairs if w==v]
  if not ks:continue
  A=[(*F0[k],zb if v in LOW else zt) if k in F0 else X[k] for k,_ in ks];e=pr(c,A,v)-np.array([p for _,p in ks]);r.append(e.ravel());lab+=[(k,v,*q) for (k,_),q in zip(ks,e)]
 if full:return lab
 reg=(x[:nq]-q0)/60;c=x[nq:].reshape(-1,9);g=np.r_[np.log(np.maximum(c[:,6],50)/4500)*3,c[:,7]/40,c[:,8]/40];return np.r_[np.concatenate(r),reg,g]
def run():
 s=least_squares(res,x0,loss='soft_l1',f_scale=6,x_scale='jac',max_nfev=150);return least_squares(res,s.x,loss='soft_l1',f_scale=2.5,x_scale='jac',max_nfev=150)
if __name__=='__main__':
 b=run();np.savez('plsolve.npz',x=b.x);X,zt,zb=pts(b.x[:nq]);print('cost',b.cost,'zt,zb,yh,zh,xb,xf,ex,ez,ew',b.x[:9].round(1))
 for k in names:print(k,np.round(X[k],1),end=' | ')
 print();L=res(b.x,True);E=np.array([np.hypot(*l[2:]) for l in L]);print('median px',np.median(E))
 for l,e in sorted(zip(L,E),key=lambda t:-t[1])[:22]:print(l[0],l[1],np.round(l[2:],1),end=' ; ')
 print()
 for v in ph:
  c=b.x[nq+9*ph.index(v):][:9];R=Ro.from_rotvec(c[:3]).as_matrix();C=-R.T@c[3:6];print(v,'f',round(c[6]),'pp',c[7:9].round(),'dir',(C/np.linalg.norm(C)).round(2),'dist',round(np.linalg.norm(C)),'px/mm',round(c[6]/np.linalg.norm(C),2))

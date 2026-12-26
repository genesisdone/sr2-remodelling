"""photofit.py: the same points seen in several photos -> their places in millimetres. Each photo gets its own pinhole camera; points with a published place hold the scale."""
import os
os.environ["OMP_NUM_THREADS"]="2"
import numpy as np,json,sys
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
N=None
# known: (x,y,z); None = to be found. The seven holes that match the block, seen at the back of their bosses in the side views.
K=dict(T1d=(67,N,220),T1p=(-67,N,220),E1d=(207,N,75),E1p=(-191,N,76),E2d=(217,N,9),E3d=(194,N,-72),E3p=(-192,N,-67),
 fT1d=(67,0,220),fT1p=(-67,0,220),fE1d=(207,0,75),fE1p=(-191,0,76),fE2d=(217,0,9),fE3d=(194,0,-72),fE3p=(-192,0,-67),fS1=(-201.7,0,43.9),fS2=(-250.7,0,-2),fS3=(-218.7,0,-57.5),fB1=(119,0,-166),fB2=(-119,0,-166),axr=(0,N,0),axe=(0,603,0),axf=(0,N,0))
G=dict(tabd=(235,25,75),tabp=(-235,25,60),b1=(185,60,-110),b2=(170,120,-110),ftd=(170,170,-125),sp0=(165,215,-70),hA=(130,360,25),hB=(130,340,0),bB=(130,340,-25),oss=(130,470,-10),rtd=(120,500,50),rtp=(-120,500,50),
 shift=(150,320,-115),P1=(160,300,-110),P2=(160,355,-110),P3=(160,410,-115),P5=(150,470,-110),r6=(160,500,-128),r1=(165,280,-128),r4=(165,430,-128),
 c1=(-120,400,60),c2=(-120,370,60),hH=(-135,370,0),eye=(-125,290,45),co1=(-165,230,-40),co2=(-165,230,-65),riv=(-125,300,-10),dip=(-165,210,-110),plug=(-160,440,-90),t1=(-165,340,-115),t2=(-165,320,-115),t3=(-165,290,-115),t4=(-160,500,-110),q1=(-165,500,-128),q2=(-165,430,-128),q3=(-165,350,-128),q4=(-160,270,-128),
 stud=(20,530,130),R1d=(100,558,98),R1p=(-100,558,98),L1=(120,558,-35),L2=(-120,558,-35),B1=(80,558,-110),B2=(-30,558,-110),h1=(70,540,-128),h2=(-70,540,-128),f1=(100,180,-128),f2=(50,180,-128),f3=(-50,180,-128),f4=(-120,180,-128),r2=(165,360,-128),r3=(165,240,-128),insp=(2,60,-190),swp=(-250,20,-10),crd=(140,560,-141),crp=(-140,560,-141),tcd=(110,558,110),tcp=(-110,558,110))
O=dict(
CL=(638,582,dict(crd=(564,448),tcd=(584,280),T1d=(136,105),T1p=(174,103),E1d=(86,274),E2d=(83,344),E3d=(100,400),tabd=(52,265),b1=(114,425),b2=(172,423),ftd=(227,437),sp0=(262,403),hA=(422,310),hB=(393,337),bB=(390,362),oss=(512,350),shift=(363,446),P1=(328,445),P2=(396,440),P3=(457,454),r4=(474,449),P5=(518,445),r6=(542,436),r1=(314,442))),
CU=(638,465,dict(crd=(590,425),tcd=(637,255),T1d=(128,38),T1p=(170,17),E1d=(78,252),E2d=(79,324),E3d=(98,375),tabd=(43,245),b1=(114,397),b2=(177,396),ftd=(234,404),sp0=(273,374),hA=(453,281),hB=(417,309),bB=(411,333),oss=(547,319),rtd=(578,273),shift=(379,420),P1=(344,418),P2=(415,417),P3=(480,434),r4=(497,428),P5=(546,429),r6=(567,414),r1=(325,413),stud=(610,205))),
CT=(638,584,dict(crd=(560,440),T1d=(83,150),T1p=(118,99),E1d=(67,352),E2d=(76,410),E3d=(95,450),tabd=(38,350),ftd=(223,462),sp0=(255,430),hA=(410,326),oss=(504,355),rtd=(523,307),rtp=(507,220),P1=(323,465),P2=(390,457),P3=(449,461),r4=(468,455),P5=(506,452),r6=(538,437),r1=(311,461),stud=(558,242))),
GL=(960,530,dict(T1d=(73,171),T1p=(117,35),tabd=(66,447),ftd=(323,455),hA=(535,344),oss=(650,365),rtd=(678,319),rtp=(661,152),r6=(682,422),stud=(725,232))),
CR=(638,455,dict(crp=(55,398),tcp=(13,252),T1p=(525,53),T1d=(479,15),E1p=(554,280),tabp=(588,328),rtp=(63,269),c1=(140,228),c2=(171,226),hH=(180,290),eye=(268,248),co1=(327,332),co2=(332,354),riv=(261,306),dip=(353,391),plug=(127,377),t1=(229,408),t2=(250,406),t4=(80,378),q1=(71,391),q2=(135,413),q3=(214,416),q4=(296,417),stud=(51,185))),
GR=(950,560,dict(T1p=(774,41),T1d=(690,36),tabp=(893,233),rtp=(348,271),c1=(433,221),c2=(467,217),hH=(496,283),eye=(580,227),dip=(665,398),t1=(551,434),t2=(571,431),t3=(609,420),t4=(341,441),stud=(262,210))),
RU=(444,591,dict(crp=(121,48),tcp=(292,49),E1p=(245,494),E3p=(149,461),T1p=(369,460),T1d=(376,406),tabp=(216,522),rtp=(272,104),c1=(296,189),c2=(294,217),hH=(242,224),eye=(268,300),co1=(201,335),co2=(175,325),riv=(215,280),dip=(138,337),plug=(153,146),t1=(125,244),t2=(126,263),t3=(128,293),t4=(147,85),q1=(131,72),q2=(116,153),q3=(115,229),q4=(116,296),stud=(327,73))),
RR=(422,561,dict(crd=(72,379),crp=(350,379),tcd=(115,172),tcp=(302,174),axe=(210,273),R1d=(127,193),R1p=(291,191),L1=(102,302),L2=(306,303),B1=(137,365),B2=(230,365),stud=(187,157),T1d=(178,113),T1p=(243,111))),
UN=(539,591,dict(crd=(117,73),crp=(455,73),h1=(215,86),h2=(338,86),r6=(120,109),q1=(447,105),r4=(105,211),q2=(467,211),r2=(119,304),q3=(453,305),r3=(132,381),q4=(437,385),f1=(180,440),f2=(233,441),f3=(328,442),f4=(400,440),fB1=(181,555),fB2=(375,557),insp=(281,562))),
F1=(583,591,dict(axf=(322,215),fT1d=(420,82),fT1p=(252,80),fE1d=(562,257),fE1p=(121,248),fE2d=(564,326),fE3d=(524,401),fE3p=(132,391),fS1=(109,285),fS2=(63,329),fS3=(103,383),fB1=(438,483),fB2=(211,476))),
F2=(444,591,dict(axf=(224,264),fT1d=(289,107),fT1p=(168,106),fE1d=(402,239),fE1p=(65,237),fE2d=(409,294),fE3d=(385,358),fE3p=(72,358),fS1=(56,267),fS2=(18,305),fS3=(49,351),fB1=(320,431),fB2=(135,432))))
def look(c,t,up):
 z=np.subtract(t,c);z=z/np.linalg.norm(z);x=np.cross(z,up);x/=np.linalg.norm(x);return np.stack([x,np.cross(z,x),z])
I=dict(CL=((1700,200,350),(0,300,0),(0,0,1)),CU=((1500,150,700),(0,300,0),(0,0,1)),CT=((1300,100,1000),(0,300,0),(0,0,1)),GL=((1000,150,1400),(0,330,0),(0,0,1)),CR=((-1500,100,600),(0,300,0),(0,0,1)),GR=((-1600,500,500),(0,330,0),(0,0,1)),RU=((-1300,150,150),(0,300,0),(0,1,0)),RR=((0,1900,200),(0,300,0),(0,0,1)),UN=((0,400,-1600),(0,330,0),(0,1,0)),F1=((0,-1000,250),(0,100,0),(0,0,1)),F2=((0,-1200,200),(0,100,0),(0,0,1)))
def run(drop=(),quiet=False):
 names=[];x0=[];sl={}
 for n in sorted({n for c in O for n in O[c][2]}):
  k=K.get(n)
  if k is None:sl[n]=len(x0);x0+=list(G[n])
  elif N in k:sl[n]=len(x0);x0.append(35. if n not in('axe','axf') else 560.)
 HO=['T1d','T1p','E1d','E1p','E2d','E3d','E3p','S1','S2','S3','B1','B2'];gv=len(x0);x0+=[0.]*(2*len(HO));cs=[c for c in O if c not in drop];cam={}
 for c in cs:
  e,t,up=I[c];R=look(e,t,np.array(up,float));w,h,_=O[c];d=np.linalg.norm(np.subtract(t,e));span=560 if c in('CL','CU','CT','GL','CR','GR') else 470;f=d*w*.85/span/(1 if c not in('RR',) else 1.9);cam[c]=len(x0);x0+=[*Ro.from_matrix(R).as_rotvec(),*(-R@np.array(e,float)),np.log(f),w/2,h/2]
 x0=np.array(x0,float);xi=x0.copy()
 def P(n,x):
  k=K.get(n)
  if k is None:return x[sl[n]:sl[n]+3]
  b=n[1:] if n[0]=='f' else n;q=x[gv+2*HO.index(b):gv+2*HO.index(b)+2] if b in HO and (n[0]=='f' or n in K) else (0,0);return np.array([k[0]+q[0],x[sl[n]] if k[1] is N else k[1],k[2]+q[1]],float)
 def proj(c,X,x):
  q=x[cam[c]:cam[c]+9];p=Ro.from_rotvec(q[:3]).apply(X)+q[3:6];return np.exp(q[6])*p[:,:2]/p[:,2:]+q[7:9]
 rail=['crd','crp','r6','q1','r4','q2','r2','q3','r3','q4','f1','f2','f3','f4','h1','h2']
 def res(x,det=False):
  r=[];D={}
  for c in cs:
   ns=list(O[c][2]);e=(proj(c,np.array([P(n,x) for n in ns]),x)-np.array([O[c][2][n] for n in ns]))/(1.5*O[c][0]/600);D[c]=dict(zip(ns,np.linalg.norm(e,axis=1)));r.append(e.ravel())
   q=x[cam[c]:cam[c]+9];r.append((q[7:9]-np.array(O[c][:2])/2)/60);r.append([(q[6]-xi[cam[c]+6])/1.2])
  z=np.array([P(n,x)[2] for n in rail if n in sl]);r.append((z-z.mean())/1.);r.append([(x[sl['T1d']]-x[sl['T1p']])/2]);r.append([(x[sl[n]]-v)/3 for n,v in (('E1d',27),('E1p',27),('E2d',27),('E3d',25),('E3p',22),('T1d',36),('T1p',36)) if n in sl])
  y=np.array([P(n,x)[1] for n in('R1d','R1p','L1','L2','B1','B2','tcd','tcp','crd','crp')]);r.append((y-558.8)/1.);r.append([(P(n,x)[1]-v)/3 for n,v in(('f2',196),('f3',196),('h1',549),('h2',549)) if n in sl])
  r.append(x[gv:gv+2*len(HO)]/2.)
  for n in sl:
   if K.get(n) is None:r.append((P(n,x)-np.array(G[n]))/120)
  return D if det else np.concatenate(r)
 s=least_squares(res,x0,loss='linear',max_nfev=60,x_scale='jac');s=least_squares(res,s.x,loss='soft_l1',f_scale=1.5,max_nfev=300,x_scale='jac');D=res(s.x,True)
 if not quiet:
  print('cost',round(s.cost,1),s.nfev)
  for c in cs:e=np.array(list(D[c].values()));print(c,'mean off',round(float(e.mean()),2),'f',round(float(np.exp(s.x[cam[c]+6]))),'worst',[(n,round(float(D[c][n]),1)) for n in sorted(D[c],key=lambda n:-D[c][n])[:3]],'camera',(-Ro.from_rotvec(s.x[cam[c]:cam[c]+3]).as_matrix().T@s.x[cam[c]+3:cam[c]+6]).round(0))
 print('give',dict(zip(HO,s.x[gv:gv+2*len(HO)].reshape(-1,2).round(1).tolist())))
 return {n:P(n,s.x).round(1).tolist() for n in sl},{c:s.x[cam[c]:cam[c]+9].tolist() for c in cs}
if __name__=='__main__':
 if len(sys.argv)>1:
  Q,C=run(tuple(sys.argv[1].split(',')),True);print(sys.argv[1],{n:[round(q) for q in Q[n]] for n in('R1d','B1','crd','q3','r2','hA','hB','c1','plug','dip','stud','f2') if n in Q});sys.exit()
 Q,C=run()
 for n in Q:print(n,Q[n],end='; ')
 json.dump(dict(points=Q,cams=C),open('@SHEETS@/casefit.json','w'))

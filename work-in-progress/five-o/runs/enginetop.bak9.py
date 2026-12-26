"""Upper half of the V8, read off 60 large photos of a taken-apart 2000 police car engine (idmsvcs.com/2vmod: airintakeplenum, intakemanifold/replace): cast intake head with throttle body, idle valve and
exhaust return valve, black ribbed valve covers, coils beside them, orange injectors, open-ribbed alternator, bare rusty manifolds. Used by drivetrain.engine()."""
MY=-172.;AXZ=475. # middle of the intake mouth along the engine, height of the barrel's axis
CYL=lambda s,j:(-388 if s>0 else -396)+j*100. # cylinders 100 mm apart (published bore spacing); the ports lie on their middles
RUN=lambda s,j:CYL(s,j)+s*22. # inlet pipes and injectors behind (driver side) or ahead of the cylinder, the coils on its other side
COIL=lambda s,j:CYL(s,j)-s*22.
CK,CA,CB_=1.22,-292.,27. # the cover's photo in true size: its bolts then stand as far apart as in engineside.png (100 mm)
cb=lambda a,b,c:(CA+(a+247)*CK,CB_+(b-19)*CK,333+(c-333)*CK) # a point of the cover as first read off the photo
T_=lambda x,y,z:A(x,MY+y,AXZ+z)
YZ=lambda x,y=0,z=0:Fr(T_(x,y,z),(0,1,0),(0,0,1)) # plane across the barrel, c = towards the throttle mouth
CBOLT=[(a_,80,0) for a_ in(-55,-137,-220,-302,-396,-458)]+[(a_,-43,1) for a_ in(-36,-117,-258,-360,-462)] # read off camcover_top.png and camcover.png: six bolts along the exhaust side, five along the inlet side
def cover(s,n):
 """Black composite cam cover after camcover_top.png (.393 mm a pixel): grooved flat top, a square-shouldered hump over the cam wheel in front, a low block beside it, and a pocket cut into the sloping side for every bolt."""
 f=bf(s,CA,CB_,333);L=ring(456*CK,138*CK,19,4)
 with part(f'coverlip{n}'):plate('p','blackcomp',L,9,f,b=1.5)
 r_=14.5;P=[p for p in CBOLT] if lod<2 else [];A0=[-473,-469,-463,-455,-428,-421,-418,-417,-383,-381,-31,-25,-21] if lod<2 else [-472,-464,-424,-416,-28,-21]
 for a_,b_,i_ in P:A0+=[a_+r_*k for k in ((-1.02,-.98,-.74,-.38,0,.38,.74,.98,1.02) if lod<1 else (-1.02,-.8,0,.8,1.02))]
 A0=sorted(a_ for a_ in set(np.round(A0,2)) if -473<=a_<=-21);rows=[];QS=[]
 for a_ in A0:
  hump=np.interp(a_,(-424,-417),(1,0));e=np.interp(a_,(-473,-469,-463,-31,-25,-21),(.80,.93,1,1,.95,.84));block=1 if -418.<a_<-382. and lod<2 else 0
  xo,co=62+8*hump,48+34*hump;xi,ci=-14-14*hump-20*block*(1-hump),62+22*hump-12*block*(1-hump);top=lambda x:np.interp(x,(-40,xi,44,xo,90),(ci,ci,62+26*hump,co,co)) # corners of the top
  def side(base,x1,c1,sg,own):
   b0=base
   for u,v,k in P:
    if k==own and abs(a_-u)<r_*.995:b0=min(b0,sg*v-0*sg-np.sqrt(r_*r_-(a_-u)**2)) if sg>0 else min(b0,-v-np.sqrt(r_*r_-(a_-u)**2))
   b0=max(b0,sg*x1-6);h=np.interp(b0,(sg*x1-6,sg*x1,base),(c1+2,c1,4));return b0*sg,h
  bo,ho=side(83.,xo,co,1,0);bi,hi=side(45.,xi,ci,-1,1);xi_=max(xi,bi);xo_=min(xo,bo);ci_=max(ci,hi) if bi>xi else ci;t=1-(1-e)*1.
  Q=[(bi,-6),(bi,hi*.5),(bi,hi),(max(bi,-45+(xi+45)*.5),np.interp(max(bi,-45+(xi+45)*.5),(-45,xi,xi+6),(4,ci,ci+2))),((xi_-.8,ci-5) if bi<=xi-.8 else (bi+.1,hi)),(xi_+1.5,ci-1.2),(xi_+6,ci),(xi_+14,62+26*hump if hump>0 else (62 if not block else ci)),(30,62+26*hump),(41,62+26*hump),(48,top(48)),(xo_-6,top(xo_-6)),(xo_-1,co-1.5),*[(min(xo+(83.-xo)*k,bo),np.interp(min(xo+(83.-xo)*k,bo),(xo-6,xo,83.),(co+2,co,4))) for k in(.12,.55)],(bo,ho),(bo,ho*.5),(bo,-6)]
  q=np.array(Q,float);q[:,1]=np.where(q[:,1]>0,q[:,1]*t,q[:,1]);rows.append(B(s,*cb(np.full(len(q),float(a_)),q[:,0],340+q[:,1])));QS.append(q)
 R_=np.array(rows);G_=np.array(QS);R_=np.concatenate([R_,R_[:,:1]],1);G_=np.concatenate([G_,G_[:,:1]],1);far_=np.ptp(G_[...,0],axis=1);G0=G_[far_>far_.max()-20].mean(0);x_=np.concatenate([[0],np.linalg.norm(np.diff(G0,axis=0),axis=1).cumsum()]);fl=np.stack([np.broadcast_to(x_,R_.shape[:2]),np.broadcast_to(np.array(A0)[:,None],R_.shape[:2])],-1)
 with zipped((.2,.5,.8,1.)[lod]),part(f'cover{n}'): # the picture lies as on the plain outline: the bolt pockets do not pull it together
  _,c=sheet('w','blackcomp',R_[:,:-1],M0,(.35,.9,.7,.7)[lod],'u',1.,((40,13),(20,9),(7,8),(6,7))[lod],flat=fl[:,:-1]) # open below, where it lies in its lip
  for nm,e in(('a',0),('b',-1)):poly(nm,'blackcomp',R_[e][c],G_[e][c]*CK)
 for j,(a_,b_,i_) in enumerate(CBOLT):
  x,y=-s*(a_+247)*CK,(b_-19)*CK
  if lod<3:disc(f'coverpad{n}{j}','blackcomp',f(x,y,2),[(11,-1),(10,16),(0,16)],f.z,(8,6,4,4)[lod],upto=1,share='coverpad',tol=.8)
  bolt(f'cbolt{n}{j}',f.at(x,y,18 if lod<2 else 10),8,7,True,'boltzinc',0,20)
 if s>0 and lod<3:
  g=bf(s,-368,15,420);disc('fillneck','blackcomp',g.o,[(26,-45),(25,-8),(24.5,19),(23,21),(0,21)],g.z,24,upto=2)
 for j in range(4):coil(s,n,j)
def coilframe(s,j):
 "Frame of a coil: its plug socket points to -y. One and the same part on both sides: towards the middle on the driver side, outwards on the passenger side (intake_bare.jpg), there turned 30 degrees back to clear the cover."
 g=bf(s,COIL(s,j),-73,352);q=0. if s>0 else radians(150);f=Fr(g.o,g.x*cos(q)+g.y*sin(q),g.y*cos(q)-g.x*sin(q));k=radians(27 if s>0 else 54);return f,unit(f.z*sin(k)-f.y*cos(k))
def drop(r,p,r2,n):
 "Outline of a round body of radius r drawn out to a small rounded nose r2 at the point p."
 p=A(p[0],p[1]);d=np.linalg.norm(p);a=np.arctan2(p[1],p[0]);w=np.arccos((r-r2)/d);u=np.linspace(a+w,a+2*pi-w,n);v=np.linspace(a-w,a+w,max(2,int(n/2.5)));return np.concatenate([np.stack([r*np.cos(u),r*np.sin(u)],1),p+np.stack([r2*np.cos(v),r2*np.sin(v)],1)])
def coil(s,n,j):
 "After coil_on.png and ignition_coil1.png (3W7Z-12029-AA): round can cast full of resin with a rim, drawn out to a nose where the plug socket leaves it, a flat ear with the hold-down screw beside it, a narrower neck down into the spark plug well."
 f,d=coilframe(s,j);L=loopz(drop(20.5,(1.5,-24.),5.,(12,10,7,6)[lod]));R=[(1,-15),(1,21),(.95,22),(.89,20.4)] if lod<1 else [(1,-15),(1,21),(.93,22)] if lod<2 else [(1,-15),(1,22)]
 lofted(f'coil{n}{j}','plastic',[f(L[:,0]*k,L[:,1]*k,0*L[:,0]+c) for k,c in R],None,.2,((5,20),(3,10),(2,6),(2,5))[lod],1.2)
 if lod<3:
  q=L[:-1]*(.892 if lod<1 else .925)
  with part(f'coiltop{n}{j}',2,face=f.z):poly('t','coilresin' if j in(1,2) else 'coillabel',f(q[:,0],q[:,1],0*q[:,0]+(20.55,22.3,22.6)[lod]),q,dens=1.6)
 if lod<3:disc(f'coilneck{n}{j}','rubber',f(0,0,0),[(0,-58),(12.4,-58),(12.4,-28),(16,-14)] if lod<2 else [(0,-58),(13.5,-58),(13.5,-14)],f.z,10 if lod<2 else 4,upto=2,tol=.9)
 if lod<3:slab(f'coilear{n}{j}','plastic',loopz(drop(17.,(33.,11.),7.8,(9,7,5)[lod])),9,f.at(0,0,-14),b=1. if lod<1 else 0,upto=2,tol=(.3,.8,1.)[lod])
 bolt(f'coilbolt{n}{j}',f.at(33,11,-5),7,6,True,'boltzinc',0,12);y=np.cross(d,f.x)
 socket(f'coilsocket{n}{j}','plastic',Fr(f(0,-13,10),f.x,y),19,15,44,2.4,11)
def harness(s,n):
 "Plug on every coil and the short wire from it to the loom."
 for j in range(4):
  f,d=coilframe(s,j);e=f(0,-13,10)+d*(44 if lod<3 else 18);box(f'coilplug{n}{j}','plasticgrey',e-d*9,21.6,17.6,17 if lod<3 else 24,3,x=f.x,y=np.cross(d,f.x),n=1,upto=3)
  g=bf(s,COIL(s,j),-73,352);l_=lambda fw,ou,c:g(s*fw,ou,c)
  tube(f'coilwire{n}{j}','cableblack',[e+d*5,e+d*14]+([l_(18,-72,46),l_(35,-46,46),l_(41,-8,45),l_(41,26,40)] if s>0 else [l_(-44,40,62),l_(-46,8,56),l_(-42,-24,34),l_(-40,-38,14)]),3.6,n=6 if lod<2 else 4,k=14 if lod<2 else 7,upto=2,lean=.5)
def ironmanifold(s,n):
 "Bare cast manifold: four short branches that swell into one log and drop to the flange at the back."
 p=path([B(s,a,b,c) for a,b,c in((CYL(s,0)-30,112,238),(CYL(s,0),122,236),(CYL(s,1),126,232),(CYL(s,2),128,228),(CYL(s,3)-12,130,221),(-76,131,221),(-61,132,217.5),(-49,133,208),(-42.5,134,195),(-42,134,181))],36);t=np.linspace(0,1,36);y=p[:,1];w=1.04+.13*np.exp(-((y[:,None]-CYL(s,0)-100*np.arange(4))/26)**2).sum(1)-(.32*np.exp(-t*30) if lod>1 else 0*t)
 k=[thin(p[:,None],TOL[lod]*.5),] ;i=np.unique(np.concatenate([k[0],[int(np.abs(y-v).argmin()) for v in ([CYL(s,0)-24]+[CYL(s,0)+33.4*i_ for i_ in range(10)] if lod<1 else [CYL(s,0)+50*i_ for i_ in range(7)] if lod<2 else (CYL(s,0),CYL(s,2)) if lod<3 else (CYL(s,2),))],[0,35]])).astype(int)
 u_=unit(p[0]-p[1]);e_=((8,.95),(15.3,.81),(21,.59),(24.7,.31)) if lod<1 else ((14,.8),(23,.4)) if lod<2 else ();pi_=np.concatenate([[p[0]+u_*d for d,_ in e_[::-1]],p[i]]) if e_ else p[i];wi=np.r_[[k for _,k in e_[::-1]],w[i]] # the front end is closed by a rounded dome (exhaust_manifold1.png)
 with part(f'manifold{n}'):along('t','ironrust',circle(27*(1,1.04,1.1,1.15)[lod],n=18 if lod<1 else 12),pi_,(0,0,1),True,scale=lambda a,q:np.array(q)*wi[a],least=(len(pi_),(16,8,6,5)[lod]),tol=(.22,.8,.8,.8)[lod],dens=.9)
 for j in (range(4),range(4),range(4),(1,))[lod]:
  a=CYL(s,j);q=ring(52,40,18,6 if lod<1 else 2);e_=p[int(np.abs(y-a-6).argmin())];e_=((e_-bank(s).o)@bank(s).z);R=[Fr(B(s,a+d_,b,c),B(s,1,0,0)-B(s,0,0,0),B(s,0,0,1)-B(s,0,0,0)) for d_,b,c in((0,84,262),(0,96,260),(5,110,.5*(e_+262)),(8,124,e_+2))]
  P_=np.array([r_(q[:,0]*k_,q[:,1]*h_,0) for r_,k_,h_ in zip(R,(1,1.02,1.34,1.75),(1,.98,.98,1.1))]);x_=np.concatenate([[0],np.linalg.norm(np.diff(P_[1],axis=0),axis=1).cumsum()]);y_=np.concatenate([0*x_[None],np.linalg.norm(np.diff(P_,axis=0),axis=2).cumsum(0)]) # every line of the bend keeps its own length, so the short inner side is not squeezed
  with part(f'stub{n}{j}',3,share='stub' if lod<3 else None):sheet('w','ironrust',P_,M0,1,'u',.9,((4,16),(3,7),(2,5),(2,5))[lod],flat=np.stack([np.broadcast_to(x_,y_.shape),y_],-1))
  g=R[0];g=g if g.z@(B(s,0,1,0)-B(s,0,0,0))>0 else Fr(g.o,-g.x,g.y);L=rounded([(-49,-13),(-32,-17),(-20,-27),(20,-27),(32,-17),(49,-13),(49,13),(32,17),(20,27),(-20,27),(-32,17),(-49,13)],[8,7,7,7,7,8,8,7,7,7,7,8],2 if lod<1 else 1)
  if lod>2:continue
  with part(f'stubplate{n}{j}',1,share='stubplate'):plate('p','ironrust',L,9,g,b=0)
  for i_,e in enumerate((-38,38)):bolt(f'stubnut{n}{j}{i_}',g.at(e,0,9),13,8,False,'boltrust',0,14,True)
 e=B(s,-42,134,182);g=Fr(e+A(0,0,-12),(1,0,0),(0,1,.35)) # exhaust_manifold1.png, _2.png: thick two-bolt block, a round collar with the open mouth below it
 slab(f'manflange{n}','ironrust',rounded([(-52,-14),(-24,-37),(24,-37),(52,-14),(52,14),(24,37),(-24,37),(-52,14)],[10,20,20,10,10,20,20,10],3 if lod<1 else 1),24,g.at(0,0,-2),b=2.5 if lod<1 else 0,upto=2)
 if lod<3:disc(f'mancollar{n}','ironrust',g(0,0,0),[(37,0),(36,4),(33,9.5),(28,9.5),(27,2)] if lod<2 else [(31,0),(31,9.5),(0,9.5)],-g.z,32,upto=2,tol=(.4,1,1,1)[lod]);disc(f'manmouth{n}','pipemouth',g(0,0,0),[(0,1),(27,1),(27,2.8),(0,2.8)] if lod<2 else [(0,5),(27,5),(27,9.9),(0,9.9)],-g.z,16,upto=2)
def intakehead():
 "Cast barrel lying across the engine: foot on the manifold, domed end with the exhaust return valve, throttle body towards the driver's side."
 L=np.array([1.1,1])*rounded([(-65,-57),(-38,-57),(-30,-46),(30,-46),(38,-57),(65,-57),(65,-33),(52,-23),(52,23),(65,33),(65,57),(38,57),(30,46),(-30,46),(-38,57),(-65,57),(-65,33),(-52,23),(-52,-23),(-65,-33)],[11,11,9,9,11,11,11,9,9,11,11,11,9,9,11,11,11,9,9,11],4 if lod<1 else 2);f=Fr((0,MY,0))
 q=ring(104,92,30,10 if lod<1 else 5);lofted('mouth','plasticmatt',[f(q[:,0]*a,q[:,1]*a,z) for a,z in((1.06,334),(1.,386))],None,(.3,1,1,1)[lod],((2,36),(2,8),(2,8),(2,8))[lod]);slab('mouthplate','plasticmatt',L*1.02,14 if lod<3 else 18,Fr((0,MY,386)),b=1.5);slab('mouthseal','sealred',inset(L,-.6),2.5,Fr((0,MY,400)),b=0,upto=2)
 slab('foot','castalu',L,13 if lod<3 else 24,Fr((0,MY,402.5)),b=2)
 for j,(x,y) in enumerate(((-61,-45),(61,-45),(61,45),(-61,45))):bolt(f'elbowbolt{j}',Fr((x,MY+y,415.5)),8,7,True,'boltzinc',0)
 t=np.linspace(0,2*pi,49);c,s=np.cos(t),np.sin(t);c[np.abs(c)<1e-9]=0;R=[]
 for x in(118,84,74,66,58,50,42,34,26,12,0,-10,-20,-28,-35,-40,-44,-46):
  u=np.clip((76-x)/50,0,1);u=u*u*(3-2*u);d=1 if x>0 else np.sqrt(1-(x/56)**2);v=np.maximum(-s,0);y=(42+5*v*u)*np.sign(c)*np.abs(c)**(1-.62*u*(s<0))*(.72+.28*d);z=np.where(s>=0,42*s*d,-(42*v*(1-u)+61*v**(1-.25*u)*u));R.append(T_(x,0,0)+np.stack([0*t,y,z],1))
 lofted('barrel','castalu',R,None,(1.1,.7,.6,.6)[lod],((13,21),(9,17),(5,9),(4,9))[lod],caps=(False,True))
 # flange, throttle body with cooling-fin rings, brass plate on its shaft
 S=ring(104,104,15,4);slab('headflange','castalu',S,12,YZ(114),b=2,tol=(1.,.5,.3,.4)[lod]);slab('headarm','castalu',rounded([(34,-50),(56,-52),(112,-66),(122,-56),(114,-45),(62,-22),(40,-8)],[4,6,9,9,9,10,4],3),9,YZ(115.5),b=1.5,tol=(1.,1.,.4,.3)[lod])
 slab('throttleplate','throttlealu',S,15.5,YZ(125),b=2,tol=(1.,.5,.3,.4)[lod]);o=T_(140.5,0,0)
 fin=[(46,-3),(46,3),(41,5)] # the same outline at every level, the five fins are rings of their own
 for j in range(5):
  with part(f'throttlefin{j}',2):turn('p','throttlealu',[(40,8+j*7.),(46,9.5+j*7.),(46,11.5+j*7.),(40,12.5+j*7.)],Fr(o,(0,1,0),(0,0,1)),32,tol=(1.3,.75,.8,.5)[lod])
 disc('throttle','throttlealu',o,fin+[(41,42),(41,66),(43.5,68),(43.5,72),(37,72),(36.5,69),(36.5,24),(0,24)],(1,0,0),32,tol=(1.3,.75,.5,.5)[lod]);disc('butterfly','brassplate',o+A(24.2,0,0),[(36,-1),(36,1),(0,1)],(1,0,0),32,upto=1)
 if lod<3:tube('flapshaft','plugsteel',[o+A(26,-36,0),o+A(26,36,0)],4,n=8,k=2,soft=False,caps=False,upto=0)
 for j,(y,z) in enumerate(((-41,-41),(41,-41),(41,41),(-41,41))):bolt(f'throttlebolt{j}',YZ(140.5,y,z),8,7,True,'boltyellow',0)
 slab('flangelabel','label',ring(60,11.5,1.,1),1.4 if lod<2 else 5.4,Fr(T_(133.8,0,(51,50.6,47)[lod] if lod<3 else 47),(0,1,0),(-1,0,0)),b=0,upto=2)
 # position sensor behind, lever, cam and spring in front
 throttlesensor()
 disc('leverboss','throttlealu',T_(162,-40,0),[(0,0),(15,0),(15,14),(12,16),(0,16)],(0,-1,0),18)
 if lod<2:tube('leverspring','springblue',[T_(162+12.5*cos(a),-52-1.35*a,12.5*sin(a)) for a in np.linspace(0,9*pi,64)],1.7,n=5,k=64,upto=0,right=(0,1,0),lean=.8)
 else:disc('leverspring','springblue',T_(162,-51,0),[(0,0),(13.5,0),(13.5,38),(0,38)],(0,-1,0),12,upto=3)
 fr=lambda y:Fr(T_(162,y,0),(1,0,0),(0,0,1))
 slab('levercam','plastic',rounded([(-38,-14),(-20,-52),(8,-56),(18,-20),(14,14),(-12,18),(-34,10)],[9,10,8,14,12,12,10],3),(6,6,8,10)[lod],fr(-90),b=1.2,tol=(1.,1.,.3,.3)[lod]);slab('leverarm','bracketgold',rounded([(-12,-10),(10,-12),(34,24),(30,46),(18,48),(14,28),(-14,10)],[6,6,8,5,5,6,7],2),3 if lod<2 else 7,fr(-86) if lod<3 else fr(-82),b=0);bolt('levernut',Fr(T_(162,-96,0),(1,0,0),(0,0,1)),13,7,False,'boltyellow',0,6)
 # exhaust return valve: neck, oval flange, iron body, black canister
 disc('returnneck','castalu',T_(-40,0,-4),[(21,0),(21,22),(0,22)],(-1,0,0),20);e=rounded([(-42,-9),(-14,-21),(14,-21),(42,-9),(42,9),(14,21),(-14,21),(-42,9)],[9,14,14,9,9,14,14,9],6 if lod<1 else 3);slab('returnflange','castalu',e,8,Fr(T_(-60,0,-4),(0,-1,0),(0,0,1)),b=1,upto=2);slab('returnbody','castiron',e*.99,14,Fr(T_(-68,0,-4),(0,-1,0),(0,0,1)),b=2)
 for j,y in enumerate((-32,32)):bolt(f'returnbolt{j}',Fr(T_(-82,y,-4),(0,-1,0),(0,0,1)),10,7,True,'boltyellow',0)
 c=T_(-108,0,0);disc('returnstem','castiron',c,[(0,-40),(18,-40),(18,-26),(21,-24),(21,2),(26,4),(26,12),(0,12)],(0,0,1),20,tol=.8);box('returnbridge','castiron',T_(-90,0,-20),32,30,30,5,edge=2,upto=2)
 disc('canister','canister',c,[(0,8),(24,8),(44,14),(47,16),(47,21),(45,23),(42,29),(31,32),(29,37),(13,38),(11,42),(0,42)] if lod<2 else [(0,8),(28,8),(47,17),(46,23),(30,33),(13,38),(0,40)],(0,0,1),32,tol=(.4,1.2,.3,.25)[lod]);tube('canisterpipe','plugsteel',[c+A(-14,6,18 if lod<2 else 24),c+A(-15,7,52)],3.2,n=8,k=2,upto=3)
 bolt('returnnut',Fr(c+A(0,0,-40),(1,0,0),(0,-1,0)),32,17,False,'boltrust',0,10);tube('returnpipe','ironrust',[c+A(0,0,-50),c+A(-3,14,-84),(-158,-92,372),(-214,-14,316),(-262,8,226),(-288,-14,124),(-272,-44,72)],10.5,n=8,k=22,right=(0,1,0))
 # idle valve behind the barrel
 box('idlepad','castalu',T_(2,26,-45),56,34,78,10,edge=2);h=rounded([(-26,-18),(-12,-41),(12,-41),(26,-18),(26,18),(12,41),(-12,41),(-26,18)],[6]*8,2);slab('idleflange','castalu',h,7,Fr(T_(2,43,-6),(-1,0,0),(0,0,1)),b=1);box('idlebody','castalu',T_(0,64,-22),40,34,32,7,edge=3)
 disc('idlemotor','brightsteel',T_(18,64,-6),[(0,0),(15.5,0),(15.5,8),(14.2,9),(14.2,12),(15.5,13),(15.5,56),(13,59),(0,59)],(1,0,0),24,upto=2);box('idleplug','plastic',T_(83,64,-15),26,17,19,3,edge=1,n=1,upto=2);disc('idlenipple','castalu',T_(-6,78,-2),[(0,0),(9.5,0),(9.5,18),(11,20),(11,22),(9,24),(9,31),(0,31)],(-.1,1,.15),16)
 for j,x in enumerate((-30,30)):bolt(f'idlebolt{j}',Fr(T_(2,50,-6+x),(-1,0,0),(0,0,1)),8,7,True,'boltyellow',0)
 tube('idlepipe','brightsteel',[T_(38,34 if lod<3 else 26,44 if lod<3 else 30),T_(38,37,60),T_(38,52,64),T_(37,63,52),T_(30,65,38),T_(16,64,36),T_(0,64,36),T_(-16,59,35),T_(-30,45,30)],6.1,n=10,k=24,upto=3,right=(.5,.6,.62))
 if lod<3:disc('idlecap','plastic',T_(15,32,26),[(0,0),(9.4,0),(9.4,20),(7.6,22),(0,22)],unit(A(0,.5,.87)),14,upto=2) # black cap on the spare port
 # screw bosses on top, hose ports in front, black cable bracket
 box('tabbar','castalu',T_(-38,10,12),22,84,34.6,9,edge=1.5,n=3 if lod<1 else 2)
 for j,(x,y,d) in enumerate(((-38,-14,30),(14,-10,44))):box(f'headtab{j}','castalu',T_(x,y+(6 if j else 0),18),21,d,28.8,10,edge=1.5,n=4 if lod<1 else 2,upto=2)
 disc('tubeneck','castalu',T_(38,34,10),[(15,0),(11,26),(10,40),(0,40)],(0,0,1),16,upto=2)
 box('studboss','castalu',T_(42,-14,20),24,22,25,4,edge=1.5,upto=2);bolt('bracketstud',Fr(T_(42,-14,45)),13,6,True,'boltyellow',0);tube('studthread','boltyellow',[T_(42,-14,50),T_(42,-14,72)],3.4,n=8,k=2,soft=False,upto=1)
 box('portblock','castalu',T_(-33,-16,-22),22,66,46,6,edge=2,upto=2);disc('portbig','brightsteel',T_(-33,-46,2),[(9,0),(9,22),(0,22)],(0,-1,0),14,upto=1);disc('portsmall','brightsteel',T_(-8,-38,-14),[(6.5,0),(6.5,30),(7.5,32),(0,34)],(0,-1,0),12,upto=1)
 cablebracket()
def bayhoses():
 "Hoses and cables that start on the engine and end on the body: drawn by the engine bay model (engine coordinates), so that no engine part ends in the air."
 for j,(dy,dz) in enumerate(((-93,-34),(-93,20))):
  tube(f'throttlecable{j}','cableblack',[T_(74,dy+4,dz+10),T_(10,dy+2,dz+8+j*10),T_(-80,dy+8,26+j*14),T_(-160,dy+48,18+j*10),T_(-196,dy+130,-16)],4.2,n=6,k=20,upto=2);tube(f'cablewire{j}','brightsteel',[T_(74,dy+4,dz+10),T_(146,dy+2,dz+4)],1.6,n=5,k=2,soft=False,upto=1)
  disc(f'cableferrule{j}','brightsteel',T_(98,dy+3.4,dz+8),[(0,0),(7,0),(7,8),(5,9),(5,30),(0,30)],(-1,.02,.05),12,upto=1)
 tube('brakehose','hose',[T_(-33,-60,2),T_(-31,-86,4),T_(-8,-112,2),T_(60,-118,-14),T_(150,-92,-40),(206,-190,414),(226,-96,398)],12,n=10,k=22);tube('vachose','hose',[T_(-8,-62,-14),T_(-9,-84,-20),T_(-40,-108,-34),T_(-112,-108,-44),(-158,-226,408),(-176,-150,390)],8.5,n=8,k=16,upto=2)
 tube('altwire','cablered',[(-30,-450,372),(-60,-440,398),(-112,-410,410),(-158,-330,396)],7,n=8,k=12)
 tube('pcvhose','hose',[B(1,-120,8,390),B(1,-122,8,420),(262,-140,352),(222,-172,404),(214,-206,440),(228,-226,462)],12,n=10,k=18)

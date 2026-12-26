"""Upper half of the V8, read off 60 large photos of a taken-apart 2000 police car engine (idmsvcs.com/2vmod: airintakeplenum, intakemanifold/replace): cast intake head with throttle body, idle valve and
exhaust return valve, black ribbed valve covers, coils beside them, orange injectors, open-ribbed alternator, bare rusty manifolds. Used by drivetrain.engine()."""
MY=-172.;AXZ=475. # middle of the intake mouth along the engine, height of the barrel's axis
COIL=lambda s,j:(-432 if s>0 else -396)+j*106. # coils stand between the injectors of their bank
T_=lambda x,y,z:A(x,MY+y,AXZ+z)
YZ=lambda x,y=0,z=0:Fr(T_(x,y,z),(0,1,0),(0,0,1)) # plane across the barrel, c = towards the throttle mouth
def cover(s,n):
 "Black composite valve cover: a tall drum over the cam wheel in front, a long ribbed box behind it, bolts in pads round the rim."
 f=bf(s,-247,19,333);L=ring(456,138,16,4)
 with part(f'coverlip{n}'):plate('p','blackcomp',L,9,f,b=1.5)
 lo=rounded([(-41,-3),(63,-3),(60,34),(42,57),(-26,57),(-38,30)],[1.5,1.5,13,14,14,14],7)
 hi=rounded([(-42,-3),(65,-3),(62,60),(36,96),(-20,96),(-40,60)],[1.5,1.5,24,30,30,24],7);mid=A(15,0)
 rows=[]
 for a,k,z in((-475,1,.80),(-473,1,.90),(-468,1,.965),(-460,1,1),(-404,1,1),(-396,.93,1),(-386,.6,1),(-376,.16,1),(-368,0,1),(-200,0,1),(-34,0,1),(-27,0,.965),(-23,0,.9),(-21,0,.8)):
  q=lo*(1-k)+hi*k;q=np.stack([mid[0]+(q[:,0]-mid[0])*z,np.where(q[:,1]>0,q[:,1]*z,q[:,1])],1);rows.append(np.stack([*q.T],1));rows[-1]=B(s,np.full(len(q),float(a)),q[:,0],333+q[:,1])
 lofted(f'cover{n}','blackcomp',rows,None,(.3,.8,.5,.4)[lod],((14,30),(8,11),(5,7),(4,6))[lod])
 I_=(-379,-273,-167,-61) if s>0 else (-343,-237,-131,-36);P=[(-s*(a+247),b-19) for a,b in [(a_,79) for a_ in(-458,-352,-247,-142,-36)]+[(a_,-54) for a_ in I_]+[(-466,b_) for b_ in ()]]
 for j,(x,y) in enumerate(P):
  if lod<2:disc(f'coverpad{n}{j}','blackcomp',f(x,y,2),[(11,-6),(10,16),(0,16)],f.z,12,upto=1,share='coverpad',tol=1.)
  bolt(f'cbolt{n}{j}',f.at(x,y,18 if lod<2 else 9),8,7,True,'boltzinc',0,20)
 for j in range(4):
  g=bf(s,COIL(s,j),-73,352)
  with part(f'coil{n}{j}',share='coil'):
   q=ring(34,27,9,4 if lod<1 else 2);T=[(1,-38),(1,16),(.93,20),(.72,22)];r=np.array([g(q[:,0]*w,q[:,1]*w,h_) for w,h_ in T]);_,c=sheet('w','plastic',r,M0,1,'u',1.2,((3,16),(3,5),(3,5),(2,5))[lod],even=True);poly('t','plastic',r[-1][c[:-1]],q[c[:-1]]*.72,dens=1.2);poly('b','plastic',r[0][c[:-1]],q[c[:-1]],dens=.5)
  bolt(f'coilbolt{n}{j}',g.at(-s*23,2,-10),7,6,False,'boltzinc',0,12)
  if lod<2:box(f'coilear{n}{j}','plastic',g(-s*20,2,-19),18,16,9,5,x=g.x,y=g.y,n=2,low=False,upto=1)
def harness(s,n):
 "Plug on every coil and the short wire from it to the loom."
 for j in range(4):
  g=bf(s,COIL(s,j),-73,352)
  box(f'coilplug{n}{j}','plasticgrey',g(s*25,-2,-2),20,18,15,3,x=g.x,y=g.y,n=1,upto=1)
  w=g(s*37,-2,6);tube(f'coilwire{n}{j}','cableblack',[g(s*30,-2,6),w,(s*186,w[1]+s*0+9,330),(s*173,w[1]+22,328)],3.6,n=5,k=6,upto=1)
def ironmanifold(s,n):
 "Bare cast manifold: four short branches that swell into one log and drop to the flange at the back."
 p=path([B(s,a,b,c) for a,b,c in((-452,138,258),(-428,150,258),(-316,157,254),(-204,160,248),(-104,158,238),(-52,148,210),(-20,134,182))],36);t=np.linspace(0,1,36);y=p[:,1];w=1+.13*np.exp(-((y[:,None]+428-112*np.arange(4))/26)**2).sum(1)-.32*np.exp(-t*30)
 k=[thin(p[:,None],TOL[lod]*.5),] ;i=np.unique(np.concatenate([k[0],[int(np.abs(y-v).argmin()) for v in ((-452,-428,-400,-372,-344,-316,-288,-260,-232,-204,-176,-148,-120,-92) if lod<1 else (-428,-372,-316,-260,-204,-148,-92) if lod<2 else (-428,-204) if lod<3 else (-204,))],[0,35]])).astype(int)
 with part(f'manifold{n}'):along('t','ironrust',circle(27*(1,1.04,1.1,1.15)[lod],n=20 if lod<1 else 12),p[i],(0,0,1),True,scale=lambda a,q:np.array(q)*w[i][a],least=(len(i),(20,8,6,5)[lod]),tol=(.3,.8,.8,.8)[lod],dens=.9)
 for j in (range(4),range(4),(0,3),(1,))[lod]:
  a=-428+j*112;q=ring(52,40,18,6 if lod<1 else 2);e_=p[int(np.abs(y-a-6).argmin())];e_=((e_-bank(s).o)@bank(s).z);R=[Fr(B(s,a+d_,b,c),B(s,1,0,0)-B(s,0,0,0),B(s,0,0,1)-B(s,0,0,0)) for d_,b,c in((0,84,262),(0,98,262),(6,144,e_))]
  with part(f'stub{n}{j}',3,share='stub' if lod<2 else None):sheet('w','ironrust',np.array([r_(q[:,0]*k_,q[:,1]*k_,0) for r_,k_ in zip(R,(1,.98,1.1))]),M0,1,'u',.9,((3,24),(3,7),(2,5),(2,5))[lod],even=True)
  g=R[0];g=g if g.z@(B(s,0,1,0)-B(s,0,0,0))>0 else Fr(g.o,-g.x,g.y);L=rounded([(-46,-13),(-30,-17),(-20,-27),(20,-27),(30,-17),(46,-13),(46,13),(30,17),(20,27),(-20,27),(-30,17),(-46,13)],[9,8,8,8,8,9,9,8,8,8,8,9],4 if lod<1 else 1)
  if lod>1:continue
  with part(f'stubplate{n}{j}',1,share='stubplate'):plate('p','ironrust',L,9,g,b=0)
  for i_,e in enumerate((-35,35)):bolt(f'stubnut{n}{j}{i_}',g.at(e,0,9),13,8,False,'boltrust',0,14,True)
 e=B(s,-20,134,182);slab(f'manflange{n}','ironrust',rounded([(-52,-8),(-16,-34),(16,-34),(52,-8),(52,8),(16,34),(-16,34),(-52,8)],[8,16,16,8,8,16,16,8],3),12,Fr(e+A(0,0,-12),(1,0,0),(0,1,.35)),b=2)
def intakehead():
 "Cast barrel lying across the engine: foot on the manifold, domed end with the exhaust return valve, throttle body towards the driver's side."
 L=np.array([1.1,1])*rounded([(-65,-57),(-38,-57),(-30,-46),(30,-46),(38,-57),(65,-57),(65,-33),(52,-23),(52,23),(65,33),(65,57),(38,57),(30,46),(-30,46),(-38,57),(-65,57),(-65,33),(-52,23),(-52,-23),(-65,-33)],[11,11,9,9,11,11,11,9,9,11,11,11,9,9,11,11,11,9,9,11],4 if lod<1 else 2);f=Fr((0,MY,0))
 q=ring(104,92,30,10 if lod<1 else 5);lofted('mouth','plasticmatt',[f(q[:,0]*a,q[:,1]*a,z) for a,z in((1.06,334),(1.,386))],None,(.3,1,1,1)[lod],((2,36),(2,8),(2,8),(2,8))[lod]);slab('mouthplate','plasticmatt',L*1.02,14 if lod<3 else 18,Fr((0,MY,386)),b=1.5);slab('mouthseal','sealred',inset(L,-.6),2.5,Fr((0,MY,400)),b=0,upto=2)
 slab('foot','castalu',L,13 if lod<3 else 24,Fr((0,MY,402.5)),b=2)
 for j,(x,y) in enumerate(((-61,-45),(61,-45),(61,45),(-61,45))):bolt(f'elbowbolt{j}',Fr((x,MY+y,415.5)),8,7,True,'boltzinc',0)
 t=np.linspace(0,2*pi,49);c,s=np.cos(t),np.sin(t);c[np.abs(c)<1e-9]=0;R=[]
 for x in(118,84,74,66,58,50,42,34,26,12,0,-10,-20,-28,-35,-40,-44,-46):
  u=np.clip((76-x)/50,0,1);u=u*u*(3-2*u);d=1 if x>0 else np.sqrt(1-(x/56)**2);v=np.maximum(-s,0);y=(42+5*v*u)*np.sign(c)*np.abs(c)**(1-.62*u*(s<0))*(.72+.28*d);z=np.where(s>=0,42*s*d,-(42*v*(1-u)+61*v**(1-.25*u)*u));R.append(T_(x,0,0)+np.stack([0*t,y,z],1))
 lofted('barrel','castalu',R,None,(1.1,.7,.6,.6)[lod],((13,21),(7,13),(5,9),(3,7))[lod],caps=(False,True))
 # flange, throttle body with cooling-fin rings, brass plate on its shaft
 S=ring(104,104,15,4);slab('headflange','castalu',S,12,YZ(114),b=2);slab('headarm','castalu',rounded([(34,-50),(56,-52),(112,-66),(122,-56),(114,-45),(62,-22),(40,-8)],[4,6,9,9,9,10,4],3),9,YZ(115.5),b=1.5,upto=2)
 slab('throttleplate','throttlealu',S,15.5,YZ(125),b=2);o=T_(140.5,0,0)
 fin=[(46,-3),(46,3)]+[q for j in range(5) for q in((41,5+j*7.),(41,8+j*7.),(46,9.5+j*7.),(46,11.5+j*7.))] if lod<1 else [(46,-3),(46,40)]
 disc('throttle','throttlealu',o,fin+[(41.5,42),(41.5,66),(43.5,68),(43.5,72),(37,72),(36.5,69),(36.5,24),(0,24)],(1,0,0),32,tol=(1.3,.75,.5,.5)[lod]);disc('butterfly','brassplate',o+A(24.2,0,0),[(36,-1),(36,1),(0,1)],(1,0,0),32,upto=1)
 if lod<1:tube('flapshaft','plugsteel',[o+A(26,-36,0),o+A(26,36,0)],4,n=8,k=2,soft=False,caps=False,upto=0)
 for j,(y,z) in enumerate(((-41,-41),(41,-41),(41,41),(-41,41))):bolt(f'throttlebolt{j}',YZ(140.5,y,z),8,7,True,'boltyellow',0)
 slab('flangelabel','label',ring(60,11.5,1.,1),1.4,Fr(T_(133.8,0,51),(0,1,0),(-1,0,0)),b=0,upto=2)
 # position sensor behind, lever, cam and spring in front
 box('sensorboss','throttlealu',T_(160,38,-33),30,20,66,8,edge=1.5,upto=2);disc('sensor','plastic',T_(160,47,0),[(16,0),(16,17),(13,20),(0,20)],(0,1,0),24);slab('sensorplate','plastic',ring(26,66,12,4),6,Fr(T_(160,46,0),(-1,0,0),(0,0,1)),b=1,upto=2);box('sensorplug','plastic',T_(186,58,-10),32,17,20,3,edge=1,n=1,upto=2)
 for j,z in enumerate((-26,26)):bolt(f'sensorbolt{j}',Fr(T_(160-0,52,z),(1,0,0),(0,0,-1)),7,5,False,'boltzinc',0,8)
 disc('leverboss','throttlealu',T_(162,-40,0),[(0,0),(15,0),(15,14),(12,16),(0,16)],(0,-1,0),18)
 if lod<1:tube('leverspring','springblue',[T_(162+12.5*cos(a),-52-1.35*a,12.5*sin(a)) for a in np.linspace(0,9*pi,64)],1.7,n=5,k=64,upto=0,right=(0,1,0),lean=.8)
 else:disc('leverspring','springblue',T_(162,-51,0),[(13.5,0),(13.5,38),(0,38)],(0,-1,0),12,upto=2)
 fr=lambda y:Fr(T_(162,y,0),(1,0,0),(0,0,1))
 slab('levercam','plastic',rounded([(-38,-14),(-20,-52),(8,-56),(18,-20),(14,14),(-12,18),(-34,10)],[9,10,8,14,12,12,10],3),6,fr(-90),b=1.2);slab('leverarm','bracketgold',rounded([(-12,-10),(10,-12),(34,24),(30,46),(18,48),(14,28),(-14,10)],[6,6,8,5,5,6,7],2),3,fr(-86),b=0,upto=2);bolt('levernut',Fr(T_(162,-96,0),(1,0,0),(0,0,1)),13,7,False,'boltyellow',0,6)
 # exhaust return valve: neck, oval flange, iron body, black canister
 disc('returnneck','castalu',T_(-40,0,-4),[(21,0),(21,22),(0,22)],(-1,0,0),20);e=rounded([(-42,-9),(-14,-21),(14,-21),(42,-9),(42,9),(14,21),(-14,21),(-42,9)],[9,14,14,9,9,14,14,9],6 if lod<1 else 3);slab('returnflange','castalu',e,8,Fr(T_(-60,0,-4),(0,-1,0),(0,0,1)),b=1,upto=2);slab('returnbody','castiron',e*.99,14,Fr(T_(-68,0,-4),(0,-1,0),(0,0,1)),b=2)
 for j,y in enumerate((-32,32)):bolt(f'returnbolt{j}',Fr(T_(-82,y,-4),(0,-1,0),(0,0,1)),10,7,True,'boltyellow',0)
 c=T_(-108,0,0);disc('returnstem','castiron',c,[(0,-40),(18,-40),(18,-26),(21,-24),(21,2),(26,4),(26,12),(0,12)],(0,0,1),20,tol=.8);box('returnbridge','castiron',T_(-90,0,-20),32,30,30,5,edge=2,upto=2)
 disc('canister','canister',c,[(0,8),(24,8),(44,14),(47,16),(47,21),(45,23),(42,29),(31,32),(29,37),(13,38),(11,42),(0,42)],(0,0,1),32,tol=1.2);tube('canisterpipe','plugsteel',[c+A(-14,6,28),c+A(-15,7,52)],3.2,n=8,k=2,upto=1)
 bolt('returnnut',Fr(c+A(0,0,-40),(1,0,0),(0,-1,0)),32,17,False,'boltrust',0,10);tube('returnpipe','ironrust',[c+A(0,0,-50),c+A(-3,14,-84),(-158,-92,372),(-214,-14,316),(-262,8,226),(-288,-14,124),(-272,-44,72)],10.5,n=8,k=22,right=(0,1,0))
 # idle valve behind the barrel
 box('idlepad','castalu',T_(2,26,-45),56,34,78,10,edge=2,upto=2);h=rounded([(-26,-18),(-12,-41),(12,-41),(26,-18),(26,18),(12,41),(-12,41),(-26,18)],[6]*8,2);slab('idleflange','castalu',h,7,Fr(T_(2,43,-6),(-1,0,0),(0,0,1)),b=1,upto=2);box('idlebody','castalu',T_(0,64,-22),40,34,32,7,edge=3,upto=2)
 disc('idlemotor','brightsteel',T_(18,64,-6),[(0,0),(15.5,0),(15.5,8),(14.2,9),(14.2,12),(15.5,13),(15.5,56),(13,59),(0,59)],(1,0,0),24,upto=2);box('idleplug','plastic',T_(83,64,-15),26,17,19,3,edge=1,n=1,upto=2);disc('idlenipple','castalu',T_(-6,78,-2),[(0,0),(9.5,0),(9.5,18),(11,20),(11,22),(9,24),(9,34),(0,34)],(-.1,1,.15),16,upto=2)
 for j,x in enumerate((-30,30)):bolt(f'idlebolt{j}',Fr(T_(2,50,-6+x),(-1,0,0),(0,0,1)),8,7,True,'boltyellow',0)
 tube('idlepipe','brightsteel',[T_(38,34,44),T_(38,36,64),T_(32,54,74),T_(4,84,58),T_(-12,92,30)],6.1,n=8,k=16,upto=2,right=(1,0,0))
 # screw bosses on top, hose ports in front, black cable bracket
 box('tabbar','castalu',T_(-38,10,12),22,84,34.6,9,edge=1.5,n=3 if lod<1 else 2)
 for j,(x,y,d) in enumerate(((-38,-14,30),(14,-10,44))):box(f'headtab{j}','castalu',T_(x,y+(6 if j else 0),18),21,d,28.8,10,edge=1.5,n=4 if lod<1 else 2,upto=2)
 disc('tubeneck','castalu',T_(38,34,10),[(15,0),(11,26),(10,40),(0,40)],(0,0,1),16,upto=2)
 box('studboss','castalu',T_(42,-14,20),24,22,25,4,edge=1.5,upto=2);bolt('bracketstud',Fr(T_(42,-14,45)),13,6,True,'boltyellow',0);tube('studthread','boltyellow',[T_(42,-14,50),T_(42,-14,72)],3.4,n=8,k=2,soft=False,upto=1)
 box('portblock','castalu',T_(-33,-16,-22),22,66,46,6,edge=2,upto=2);disc('portbig','brightsteel',T_(-33,-46,2),[(9,0),(9,22),(0,22)],(0,-1,0),14,upto=1);disc('portsmall','brightsteel',T_(-8,-38,-14),[(6.5,0),(6.5,30),(7.5,32),(0,34)],(0,-1,0),12,upto=1)
 b=ring(76,3.2,1.5,2);P=[T_(-12,4,48.4),T_(-12,-26,48.4),T_(-12,-52,44),T_(-10,-74,12),T_(-8,-86,-40),T_(-8,-90,-66)]
 with part('cablebracket',2):along('r','bracketblack',b*[1,1],np.array(P),(1,0,0),True,least=(6,4),tol=.7)
 for j in range(2):bolt(f'bracketbolt{j}',Fr(T_((-38,14)[j],-12,50)),8,6,True,'boltyellow',0,8)
def alternator():
 "Case of two ribbed shells round a copper-wound core: sixteen fingers in front with the windings behind them."
 a=A(0,-576,332);n=16
 if lod<1:
  disc('alternator','altcase',a,[(0,2),(24,2),(30,9),(43,9),(43,15),(0,15)],(0,1,0),40);disc('altring','altcase',a,[(63,26),(68,21),(72,24),(72,46),(63,46),(63,26)],(0,1,0),40,upto=0)
  for j in range(n):
   t=2*pi*j/n;r=A(cos(t),0,sin(t));y=A(0,1,0);w=A(-sin(t),0,cos(t))
   with part(f'altfin{j}',0,share='altfin'):along('r','altcase',np.array([(-4,-3),(4,-3),(4,3),(-4,3),(-4,-3)],float),path([a+r*q+y*h for q,h in((40,12),(54,12.6),(62,15.5),(67,22),(68,30))],9),w,True,least=(8,5),tol=.5)
  disc('altcopper','copper',a,[(24,16),(58,18),(61,24),(61,44),(0,44)],(0,1,0),40,upto=0)
 else:disc('alternator','altcase',a,[(0,2),(24,2),(30,9),(56,9.5),(66,16),(72,26),(72,47),(0,47)],(0,1,0),40,tol=(1,.7,.6,.7)[lod])
 disc('altcore','laminate',a+A(0,45,0),[(0,-1),(70,-1),(70,31),(0,31)],(0,1,0),40,upto=2);disc('altrear','altcase',a,[(0,74 if lod<3 else 44),(70,74 if lod<3 else 44),(72,76),(72,96),(70,100),(62,108),(0,108)],(0,1,0),40,tol=(1,.7,.6,.7)[lod])
 box('altreg','plastic',(-34,-461,316),52,34,40,4,edge=2,upto=2);disc('altboot','cablered',(-30,-470,364),[(0,0),(11,0),(12,10),(8,22),(0,24)],(0,.6,1),12,upto=2)
def bayhoses():
 "Hoses and cables that start on the engine and end on the body: drawn by the engine bay model (engine coordinates), so that no engine part ends in the air."
 for j,(dy,dz) in enumerate(((-93,-34),(-93,20))):
  tube(f'throttlecable{j}','cableblack',[T_(74,dy+4,dz+10),T_(10,dy+2,dz+8+j*10),T_(-80,dy+8,26+j*14),T_(-160,dy+48,18+j*10),T_(-196,dy+130,-16)],4.2,n=6,k=20,upto=2);tube(f'cablewire{j}','brightsteel',[T_(74,dy+4,dz+10),T_(146,dy+2,dz+4)],1.6,n=5,k=2,soft=False,upto=1)
  disc(f'cableferrule{j}','brightsteel',T_(98,dy+3.4,dz+8),[(0,0),(7,0),(7,8),(5,9),(5,30),(0,30)],(-1,.02,.05),12,upto=1)
 tube('brakehose','hose',[T_(-33,-60,2),T_(-31,-86,4),T_(-8,-112,2),T_(60,-118,-14),T_(150,-92,-40),(206,-190,414),(226,-96,398)],12,n=10,k=22);tube('vachose','hose',[T_(-8,-62,-14),T_(-9,-84,-20),T_(-40,-108,-34),T_(-112,-108,-44),(-158,-226,408),(-176,-150,390)],8.5,n=8,k=16,upto=2)
 tube('altwire','cablered',[(-30,-450,372),(-60,-440,398),(-112,-410,410),(-158,-330,396)],7,n=8,k=12)
 tube('pcvhose','hose',[B(1,-120,8,390),B(1,-122,8,420),(262,-140,352),(222,-172,404),(214,-206,440),(228,-226,462)],12,n=10,k=18)

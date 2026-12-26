"""What hangs on the V8, each part shaped after photos of that part alone (five-o-photos/single): alternator, water pump and pulley, crank damper, steering pump, compressor, starter, oil cap, engine mounts.
Frames: c = forward (-y) for everything on the belt. Used by drivetrain.fittings()."""
_n=lambda a,b,c:(a,b,c,c)[lod]
unitrows=lambda q:q/np.maximum(np.linalg.norm(q,axis=-1,keepdims=True),1e-9)
FW_=lambda x,y,z:Fr(A(x,y,z),(1,0,0),(0,0,1))
def solid(name,kind,f,rows,upto=3,least=(2,6),tol=.6,face=None,dens=1.,share=None,caps=(True,True)):
 "Closed body from outlines (x,y) at heights c of one frame: rows = [(outline,c),...]."
 lofted(name,kind,[f(q[:,0],q[:,1],0*q[:,0]+c) for q,c in rows],None,tol,least,dens,upto,caps,share)
def lug(name,kind,f,r,h,n=14,upto=1,lead=2.,shut=False):
 "Round boss with a softened rim, standing on z=0 of its frame."
 disc(name,kind,f.o,([(0,-lead)] if shut else [])+[(r,-lead),(r,h-1.2),(r-1.2,h),(0,h)],f.z,n,upto=upto)
def alternator():
 """After alternator0-2.png: front shell whose fingers bend over the edge into a flat face full of round holes round a ribbed hub; plain band; laminated core; rear shell with straight slots; two ears below with an arch between, one long foot on top;
 rear cover with the bearing dome, the regulator on four screws, its plug, and the red boot over the battery post."""
 f=FW_(0,-616,332);R=75.;N=28
 if lod<3:
  pr=[(54,-8.5),(58.6,-8.8),(63,-10),(67.2,-12.3),(70.6,-15.6),(73.1,-20),(74.5,-25),(75,-31),(75,-38)] if lod<1 else [(54,-8.5),(66,-11),(75,-28),(75,-38)] if lod<2 else [(54,-8.5),(75,-20),(75,-38)]
  P=np.array(pr);t_=unitrows(np.gradient(P,axis=0));nr=np.stack([-t_[:,1],t_[:,0]],1)
  wide=[(pi/2,.42),(-.88,.24),(-pi+.88,.24)];K=[(v,.30*2*pi/N) for v in 2*pi*(np.arange(N)+.5)/N if all(abs(np.angle(np.exp(1j*(v-c))))>h_+.03 for c,h_ in wide)]+[(c-h_*(1-e),h_/2) for c,h_ in wide for e in(.5,1.5)]
  for j,(a,hw_) in enumerate(K):
   u=f.x*cos(a)+f.y*sin(a);w=np.cross(f.z,u);hw=lambda r,q=hw_:q*r
   with part(f'altfin{j}',1,share='altfin' if hw_<.11 else 'altweb',face=unit(u+f.z*.6)):
    G=np.array([[f.o+u*(r+q*n_[0])+f.z*(c+q*n_[1])+w*(e*hw(r)) for e,q in((-1,(-5.,-5.,-11.)[lod]),(-1,0.),(1,0.),(1,(-5.,-5.,-11.)[lod]))] for (r,c),n_ in zip(P,nr)]);sheet('r','altcase',G,M0,.2,'u',1.,(len(P),4),rows=range(len(P)),cols=range(4))
  disc('altcopper','copper',f.o,[(50,-12),(54.4,-12.6),(58.4,-14),(62.4,-16.4),(65.7,-19.6),(68.2,-23.6),(69.6,-28),(70,-33),(70,-46)],f.z,48,upto=1,tol=.8) if lod<2 else disc('altcopper','copper',f.o,[(0,-8.8),(20,-11.5),(55,-11.5),(72.,-22),(72.,-40),(0,-40)],f.z,48,tol=.3)
  # flat face with its holes in six fields between the spokes, and the raised hub
  a=np.linspace(0,2*pi,(37,19,13)[lod]);o=55.5*np.stack([np.cos(a),np.sin(a)],1);H=[]
  if lod<2:
   for i in range(6):
    m=pi/6+i*pi/3
    for r,q,k in((47.5,4.3,(-.27,0,.27)),(36.5,3.9,(-.17,.17)),(26.8,3.,(0,))):
     for d in k:h=np.linspace(0,2*pi,9);H.append(np.stack([r*cos(m+d)+q*np.cos(h),r*sin(m+d)+q*np.sin(h)],1))
  with part('alternator',1,face=f.z):
   poly('face','altcase',f(o[:-1,0],o[:-1,1],-5.5),o[:-1],[(f(h[:-1,0],h[:-1,1],-5.5),h[:-1]) for h in H],M0,'u',1.3);sheet('rim','altcase',np.array([f(o[:,0]*k,o[:,1]*k,c) for k,c in((1.,-13.),(1.012,-7.),(1.,-5.5))]),M0,.2,'u',1.,(3,8),cols=range(len(o)),even=True)
  if lod<2:disc('altdark','plasticdark',f.o,[(54,-9.5),(20,-9.5),(0,-9.2)],f.z,24,upto=0)
  disc('althub','altcase',f.o,[(21,-7),(20,-3.5),(16,-1.5),(12,-1.5),(12,2),(0,2)],f.z,20,upto=1)
  disc('altband','altcase',f.o,[(68,-37),(75.4,-37.5),(75.4,-90),(68,-90.5)],f.z,40,upto=1,tol=.7)
 else:disc('alternator','altcase',f.o,[(75,-92),(75,-26),(66,-11),(55,-5.5),(0,-5.5)],f.z,28,tol=(1,1,.8,.8)[lod])
 if lod<3:
  disc('altwind','wound',f.o,[(69.5,-88),(69.5,-114)],f.z,24,upto=1);M=20
  for j in range(M):
   a=2*pi*(j+.5)/M;u=f.x*cos(a)+f.y*sin(a);w=np.cross(f.z,u);e_=.31*2*pi*R/M
   with part(f'altbar{j}',1,share='altbar',face=u):sheet('r','altcase',np.array([[f.o+u*(R+q)+f.z*c+w*(e*e_) for e,q in((-1,-6.),(-1,0.),(1,0.),(1,-6.))] for c in(-90.,-111.)]),M0,.2,'u',1.,(2,4),rows=(0,1),cols=range(4))
 b=Fr(f.o-f.z*139,-f.x,f.y);disc('altrear','altcase',f.o,[(0,139),(64,139),(71,136),(73.6,131),(74.4,(109 if lod<2 else 84)),*([(0,84)] if lod>1 else [])][::-1] if lod>1 else [(68.5,109),(74.4,109),(74.2,126),(73.6,129.6),(72.3,132.8),(70.2,135.5),(67.5,137.5),(64.4,138.6),(61,139),(0,139)],-f.z,40,tol=(.7,.7,.8,.9)[lod])
 if lod<3:
  disc('altdome','altcase',b.at(0,0,0).o,[(18,-2),(17.4,6),(13,11),(5,13),(0,13)],b.z,18,upto=2);q=rounded(np.array([(3,16),(26,9),(36,-18),(56,-26),(66,2),(60,26),(46,49),(6,54)],float),[4,6,5,8,8,60,18,6],7 if lod<1 else 1);g=b.at(0,0,0);solid('altreg','plasticgrey',g,[(q,-6),(q,7),(inset(q,1.5) if lod<1 else q*.98,8.5)],2)
 if lod<3:
  box('altplug','plasticdark',g(49,3,4),18,26,9.5,3,x=g.x,y=g.y,n=1,upto=1);w=ring(26,30,4,2);solid('altregcap','plasticgrey',g.at(32,33,8),[(w,-1),(w,2.4),(w*.93,3.4)],1)
  for j,(x,y) in enumerate(((11,49),(-7,22),(33,-16),(57,-19))):lug(f'altregboss{j}','altcase',g.at(x,y,0),5.5,9.,10,1,shut=True);bolt(f'altregscrew{j}',g.at(x,y,9.),7,4,False,'boltzinc',0,8)
  q=ring(17,32,8,3);solid('altcap','altcase',b.at(-31,-50,0,-.25),[(q,-6),(q,6),(q*.9,8)],1);lug('altlobe4','altcase',b.at(-34,6,0),8.,7.,12,1,shut=True)
 p=b.at(17,-52,0);disc('altboot','bootred',p.o,[(0,-6),(17,-6),(16.5,12),(0,17)] if lod>2 else [(0,-6),(17,-6),(17,8),(15,13),(9,16),(0,17)],p.z,18,upto=3,tol=(1.,1.,.8,.25)[lod])
 if lod<3:
  tube('altspout','bootred',[p(3,-4,8),p(14,-17,9),p(30,-36,11)],8.,n=8,k=5,upto=3);disc('altspoutring','bootred',p(19,-23,9.7),[(8,-3),(9.6,-2),(9.6,2),(8,3)],unit(p(30,-36,11)-p(14,-17,9)),10,upto=0);disc('altpost','brass',p(30,-36,11),[(3,-2),(3,9),(0,9)],unit(p(30,-36,11)-p(14,-17,9)),8,upto=2)
 # four long screws through both shells, heads in lobes of the rear cover
 for j in range(4 if lod<3 else 0):a=.62+j*pi/2;g=b.at(74*cos(a),74*sin(a),-1.);lug(f'altlobe{j}','altcase',g.at(0,0,-28),9.,28.,10,1,shut=True);bolt(f'altlong{j}',g.at(0,0,0),8,6,False,'boltzinc',0,10)
 # ears with the arch between them, their bolts, and the foot on top with its strap back to the intake manifold
 for s,n in((1,0),(-1,1)):
  L=rounded(np.array([(26*s,-66),(38*s,-52),(64*s,-28),(73*s,-34),(77*s,-62),(66*s,-78),(50*s,-76)],float)[::-1 if s>0 else 1],[4,6,8,8,14,14,8][::-1 if s>0 else 1],5 if lod<1 else 3);L=L if (L[:-1,0]*L[1:,1]-L[1:,0]*L[:-1,1]).sum()>0 else L[::-1]
  slab(f'altear{n}','altcase',L,20,f.at(0,0,-36),b=1.5,tol=(1.,1.,.4,.8)[lod]);bolt(f'altbolt{n}',f.at(63.5*s,-62,-16),10,9,True,'boltzinc',0);tube(f'altleg{n}','castalu',[f(63.5*s,-62,-33),f(63.5*s,-62,-86)],11,n=10,k=2,upto=2,soft=False)
 L=rounded([(-24,58),(24,58),(18,104),(16,126),(-16,126),(-18,104)],[2,2,16,15,15,16],4);slab('altfoot','altcase',L,26,f.at(0,0,-54),b=2)
 if lod<3:
  bolt('altfootbolt',Fr(f(0,110,-28),(1,0,0),(0,0,1)),10,8,True,'boltzinc',0,20)
def waterpump():
 """After water_pump2.png (5W7Z-8501-AA, the short pump of 2001 and later) and PICT1161; turned as newpump1-2 show it on the engine: a round base whose rim stands above a sunk ring, four tall bolt bosses that are NOT evenly spread
 (gaps 85, 103, 108, 64 degrees, measured from the front and from the back), a neck with one thin rib to every boss and three more between, the boss with its pressed-in cup plug upper left, a turned flange with four threaded holes, black cap over the shaft end."""
 f=FW_(10,-551,177);H=[radians(q) for q in(90,193,301,365)];rl=9.5
 def edge(a):
  r=59.
  for h in H:
   d=abs((a-h+pi)%(2*pi)-pi);r=max(r,64*cos(d)+(rl**2-(64*sin(d))**2)**.5 if d<.146 else 59+4.6*max(0,1-(d-.14)/.17)**1.5)
  return r
 th=sorted([2*pi*k/30 for k in range(30)]+[h+d for h in H for d in(-.36,-.24,-.15,-.11,-.05,0,.05,.11,.15,.24,.36)]) if lod<1 else sorted([2*pi*k/20 for k in range(20)]+[h+d for h in H for d in(-.38,-.15,-.08,.08,.15,.38)]) if lod<2 else sorted([2*pi*k/12+.1 for k in range(12)]+[h+d for h in H for d in((-.1,.1) if lod<3 else (0,))])
 th=[q%(2*pi) for q in th];th=sorted(th);th=[q for i,q in enumerate(th) if not i or q-th[i-1]>.03];L=np.array([(edge(q)*cos(q),edge(q)*sin(q)) for q in th]);c=np.linspace(0,2*pi,(33,17,9,7)[lod])
 slab('pumpplate','castalu',loopz(L),7,f.at(0,0,-1),b=1.3,holes=[np.stack([48*np.cos(c),48*np.sin(c)],1)] if lod<2 else [],tol=(.3,.5,.8,1.2)[lod],upto=3)
 disc('pump','castalu',f.o,[(0,-17),(7.5,-17),(7.5,-9),(26,-9),(27,-13.5),(45,-13.5),(46,-12),(54,-12),(54,-9.5),(51.6,-9.5),(51.6,-5.5),(54,-5.5),(54,-.5),(48.6,-.5),(48.6,2),(37,2),(33,4),(26,38),(22.5,50),(22.5,59.5),(0,59.5)],f.z,28,upto=3,tol=(1,.9,1.2,1.6)[lod])
 disc('pumpseal','rubber',f.o,[(51.6,-9.2),(54.7,-8.8),(54.7,-6.2),(51.6,-5.8)],f.z,24,upto=1)
 # flange with its threaded holes, cap on the shaft end
 c=np.linspace(0,2*pi,(37,21,13,9)[lod]);h=np.linspace(0,2*pi,9)
 slab('pumpflange','castalu',np.stack([36.95*np.cos(c),36.95*np.sin(c)],1),6.4,f.at(0,0,58.6),b=.8,holes=[np.stack([31*cos(a)+4*np.cos(h),31*sin(a)+4*np.sin(h)],1) for a in [.8+j*pi/2 for j in range(4)]] if lod<1 else [],tol=(.3,.5,.8,1.2)[lod],upto=3)
 disc('pumpnose','rubber',f.o,[(0,64),(18,64),(18,67.4),(17.5,67.8),(17.5,74),(16.4,75),(0,75)],f.z,24,upto=2)
 for j,a in enumerate(H):
  g=f.at(64*cos(a),64*sin(a),0);lug(f'pumplug{j}','castalu',g,rl,22,14 if lod<2 else 6,2,lead=2,shut=True);bolt(f'lugbolt{j}',g.at(0,0,22),13,8,True,'boltzinc',0,20)
 # ribs: long ones run into the bolt bosses, short ones down to the rim
 for j,(a,far) in enumerate([(h,1) for h in H]+[(radians(q),0) for q in(118,164,247)]):
  u=f.x*cos(a)+f.y*sin(a);w=np.cross(u,f.z);q=[(20,58),(30.5,58),(57,20),(57,1.5),(29,1.5)] if far else [(20,58),(30.5,58),(52,8),(52,1.5),(29,1.5)]
  slab(f'pumprib{j}','castalu',loopz(np.array(q,float)[::-1]),4.4,Fr(f.o-w*2.2,u,f.z),b=1.1,upto=2,share='pumprib' if far else 'pumpribs')
 a=radians(141);g=f.at(43.5*cos(a),43.5*sin(a),0);disc('pumpboss','castalu',g.o,[(0,0),(16,0),(16,22.6),(14.6,24),(11.6,24),(10.9,23.2),(10.9,19.6),(0,19.6)],f.z,20,upto=2,tol=.7)
 disc('pumpcup','boltzinc',g.o,[(0,19.4),(11.2,19.4),(11.2,22.6),(10,22.6),(9.3,20.6),(0,20.6)],f.z,18,upto=1,tol=.7)
def waterpulley(r=70,Y=-616):
 "After shop_3w7z8509aa_1 and enginefront.png (140 mm across, measured between the damper of 179 mm, the steering pulley of 143 mm and the idler of 81.5 mm in the same picture): a pressed cup open to the front, its floor on the pump's flange, the wall curving up to a rolled lip."
 f=FW_(10,Y,177);disc('waterpulley','pulleygloss',f.o,[(40,.2),(66,-.2),(70,.5),(69.6,2.6),(67,3.2),(67,22),(70,23.6),(68.6,26.6),(66,26),(63,17),(55,7.5),(45,3.2),(18.5,3.2),(18.5,.2),(40,.2)],f.z,36,tol=(.2,.6,1.2,.8)[lod])
 for j in range(4):a=.8+j*pi/2;bolt(f'pumpbolt{j}',f.at(31*cos(a),31*sin(a),3.2),10,6,False,'boltzinc',0)
def crankdamper(r=89.5,Y=-616):
 """1W7Z-6312-AA after shop_1w7z6312aa_1 (from the engine side), _2 (front), _3: 179 mm across, belt face 167 mm, ring 46.8 wide, 59.1 over all, nose 47.65 (Dayco PB1516N). The belt runs at the back; the heavy smooth ring stands in front of it,
 three webs with long round-ended openings between them, a black collar and the bright hub whose nose goes into the seal of the timing cover."""
 f=FW_(0,Y,0);g=83.5;F_=46.3
 if lod>2:disc('crankpulley','pulley',f.o,[(0,-12.8),(23.8,-12.8),(23.8,-.5),(g,-.5),(g,24.5),(r,25.5),(r,F_),(66,F_),(62,22),(0,22)],f.z,24,tol=.5);return bolt('crankpulley_n',f.at(0,0,22),18,9,True,'boltzinc',0)
 G=[q for j in range(6) for q in ((g,3.1+3.56*j),(g-2.7,4.88+3.56*j))]+[(g,24.4)] if lod<1 else []
 with part('crankpulley'):turn('p','pulley',[(62,-.5),(g+.6,-.5),*G,(r,25.4),(r,F_-1.4),(r-1.4,F_),(74,F_),(71,F_-3.2),(62,20),(62,-.5)] if lod<2 else [(62,-.5),(g,-.5),(g,25.4),(r,25.4),(r,F_),(68,F_),(62,20),(62,-.5)],f,36,tol=(1.,.7,.25,.5)[lod])
 with part('crankpulley_core',2):turn('p','pulley',[(0,2),(38,2),(38,18),(36,20),(27,21),(26,24),(0,24)] if lod<1 else [(0,2),(38,2),(38,18),(27,21),(26,24),(0,24)] if lod<2 else [(0,2),(38,2),(38,19),(26,24),(0,24)],f,22,tol=.6)
 with part('crankpulley_hub',2):turn('p','plugsteel',[(0,-6),(15.9,-6),(15.9,-12.8),(23.8,-12.8),(23.8,-3),(33,-3),(33,3)] if lod<2 else [(0,-12.8),(23.8,-12.8),(23.8,-3),(33,-3),(33,3),(0,3)],f,22,tol=.6)
 for j in range(3):
  a=pi/2+2*pi*j/3+.5;u=f.x*cos(a)+f.y*sin(a);w=np.cross(f.z,u);n=_n(6,4,2);pr=[(36.,.62),(41.,.42),(48.,.27),(56.,.24),(63.5,.42)] if lod<2 else [(36.,.6),(48.,.27),(63.5,.4)]
  Q=[(q*cos(-t),q*sin(-t)) for q,t in pr]+[(q*cos(t),q*sin(t)) for q,t in pr[::-1]]+([(36.,0.)] if lod<2 else []);slab(f'crankpulley_arm{j}','pulley',np.array(Q),13,Fr(f.o+f.z*4,u,w),b=1.2 if lod<1 else 0,upto=2,share='crankarm',tol=.2)
 bolt('crankpulley_n',f.at(0,0,24),18,9,True,'boltzinc',0)
def steeringpump():
 "After power_steering_pump1.png: black cast block, round cover with a square key boss, three ears with holes, the wide return neck leaning up, the plated pressure fitting with its nut."
 x,z=212,18;f=Fr(A(x,-524,z),(-1,0,0),(0,0,1)) # c = back
 disc('steershaft','plugsteel',(x,-616,z),[(20,4),(20,10),(12,12),(12,34)],(0,1,0),16,upto=2)
 q=rounded([(-44,-40),(30,-46),(46,-24),(46,26),(22,46),(-34,44),(-48,20)],[14,16,16,16,14,14,14],4 if lod<1 else 2);solid('steerpump','blackcast',f,[(q*.55,-66),(q*.62,-62),(q*.98,-56),(q,-53),(q,-6),(q*.97,-3)] if lod<2 else [(q*.62,-64),(q,-55),(q,-3)],3,tol=(.6,1,1.4,2)[lod])
 if lod<3:disc('steercover','blackcast',f.o,[(29,-4),(29,3),(27,4),(25,1),(12,1),(11,1),(0,1)],f.z,24,upto=2)
 if 1:
  if lod<3:box('steerkey','blackcast',f(0,0,3.5),16,16,6,1.5,x=f.x,y=f.y,n=1,upto=2)
  for j,(a,b,k) in enumerate(((-52,-30,0),(-54,30,0),(48,-34,0))):lug(f'steerlug{j}','blackcast',f.at(a*(.92 if lod<2 else .74),b*(.92 if lod<2 else .74),-44 if lod<2 else -55),9.5,42 if lod<2 else 53,12,3,shut=True);bolt(f'steerbolt{j}',f.at(a*(.92 if lod<2 else .74),b*(.92 if lod<2 else .74),-2),10,7,True,'boltzinc',0,20)
 tube('steerneck','blackcast',[f(6,34,-34),f(8,52,-34),f(24,72,-26),f(44,84,-22)],11.5,n=10,k=7,upto=3)
 g=f.at(-22,44,-30);t=Fr(g.o,f.z,unit(np.cross(f.y,f.z)));t=t if t.z@f.y>0 else Fr(t.o,t.x,-t.y);disc('steerfit','goldzinc',t.o,[(0,-9),(15,-9),(15,5),(11.2,6),(11.2,14),(0,14)],t.z,14);nut('steernut',t(0,0,14),t.z,18,11,'goldzinc')
 box('steerbracket','castalu',(182,-556,44),76,54,22,8,edge=3)
def compressor():
 "After a_c_compressor2.png: stepped cast body with a ring of small screws at the joint, four through bosses for the long bolts, port block on top, seven-groove pulley with the clutch plate on three rubber feet."
 x,z=-232,-16;f=Fr(A(x,-616,z),(-1,0,0),(0,0,1))
 disc('compressor','castalu',f.o,[(30,4),(44,5),(47,10),(47,34),(53,36),(53,52),(50,54),(50,152),(48,158),(40,168),(0,170)],f.z,30,tol=(.8,.9,.8,.9)[lod])
 for j in range(6 if lod<3 else 0):a=np.deg2rad((0,38,142,180,218,322)[j]);g=f.at(52*cos(a),52*sin(a),36);lug(f'compboss{j}','castalu',Fr(g.o,g.x,-g.y).at(0,0,-16),6.5,18,10,1,shut=True);bolt(f'compscrew{j}',Fr(g.o,g.x,-g.y).at(0,0,2),8,5,False,'boltzinc',0,10)
 for j,(y,c) in enumerate(((-578,36),(-510,36),(-578,-68),(-510,-68))):
  disc(f'complug{j}','castalu',(-278,y,c),[(0,0),(10,0),(11,1.5),(11,98),(0,98)],(1,0,0),(14,8,5,5)[lod]);box(f'compweb{j}','castalu',(-232,y,c-(14 if c>0 else -4)),56,13,14 if c>0 else 12,3,n=1,upto=1)
  bolt(f'compbolt{j}',Fr((-278,y,c),(0,-1,0),(0,0,1)),10,8,True,'boltzinc',0)
 box('compport','castalu',(-233,-508,32),44,40,26,5,edge=2)
 for j,e in enumerate((-11,11)):disc(f'compneck{j}','brightsteel',(-233+e,-508,58),[(8.5,-2),(8.5,3),(6,4),(6,16),(0,16)],(0,0,1),10,upto=3)
 p_=FW_(x,-616,z);disc('acpulley','pulley',p_.o,[(0,-6),(24,-6),(24,0),(52,0),(53,.8),(53,2),(50,2.8),(50,23.2),(53,24),(53,25.4),(52,26),(46,26),(43,17),(27,17),(24,24),(0,24)] if lod<3 else [(0,-6),(24,-6),(24,0),(51,0),(51,26),(0,26)],p_.z,40,tol=(.4,.7,1.,.6)[lod]);g=FW_(x,-642,z)

 disc('compcoil','plasticdark',f.o,[(46,-1),(51,0),(51,14),(46,15)],f.z,30,upto=2,tol=.8)
 disc('clutch','plugsteel',g.o,[(0,-3),(48,-3),(48,3),(45,4.5),(20,4.5),(17,8),(0,8)],g.z,28,tol=(.8,.8,.5,.4)[lod])
 for j in range(3 if lod<3 else 0):a=j*2*pi/3+.5;disc(f'clutchfoot{j}','rubber',g(33*cos(a),33*sin(a),4.),[(9,-1),(9,2.5),(7,3.5),(0,3.5)] if lod<1 else [(9,-7),(9,3.4),(8.8,3.5),(0,3.5)],g.z,12,upto=0,share='clutchfoot')
 disc('clutchshaft','plugsteel',g.o,[(0,-14),(9,-14),(9,-2),(0,-2)],g.z,12,upto=3)
 bolt('acpulley_n',g.at(0,0,8),10,6,True,'boltzinc',0)
def hull(L):
 "Outline round a cloud of points, counter-clockwise."
 L=sorted(set(map(tuple,np.round(L,4))));o=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 def half(P):
  h=[]
  for p in P:
   while len(h)>1 and o(h[-2],h[-1],p)<=0:h.pop()
   h.append(p)
  return h[:-1]
 return np.array(half(L)+half(L[::-1]))
def starter():
 """6W1T-11000-AA after the workshop manual's three drawings of it in its place (A0050107, A0050109, A0050127) and the full-size photos full_starter, full_solenoid (on the engine) and full_starter2007 (on the ground). The drum is 78 mm across (manual); every other
 length is that photo's, .244 mm a pixel: 62 mm of cast housing, 101 of steel drum, thin end plate with a bearing cup, 48 of cone into the bell. The solenoid lies against it, outboard and below, 65 mm from axis to axis, under a red rubber boot."""
 f=FW_(-192,0,-34);tl=(.7,.8,.8,.6)[lod];t=radians(-135);u=f.x*cos(t)+f.y*sin(t);v=np.cross(f.z,u);s_=Fr(f.o+u*65,u,v) # u = from the motor to the solenoid
 disc('starternose','castalu',f.o,[(0,-48),(10.4,-48),(10.4,-40),(29,-14),(32,-2),(0,-2)] if lod<3 else [(0,-48),(10.4,-48),(32,-2),(0,-2)],f.z,24,tol=tl)
 for j in range(6 if lod<1 else 0):
  a=.2+j*pi/3;w_=f.x*cos(a)+f.y*sin(a);n_=np.cross(f.z,w_);q=np.array([(13,-38),(29,-14),(31,-1),(36,-1),(36,-8),(17,-38)],float);X=lambda e:np.array([f.o+w_*r+f.z*c+n_*e for r,c in q])
  with part(f'starterrib{j}',0,share='starterrib'):poly('a','castalu',X(1.6),q);poly('b','castalu',X(-1.6)[::-1],q[::-1]);sheet('e','castalu',np.array([np.r_[X(-1.6),X(-1.6)[:1]],np.r_[X(1.6),X(1.6)[:1]]]),M0,.2,'u',1.,(2,len(q)+1),rows=(0,1),cols=range(len(q)+1))
 # housing: flange with three lobes against the bell, round barrel, and the long pad that carries the solenoid's front end
 EA=(radians(100),radians(185),radians(300));a=np.linspace(0,2*pi,(91,41,25,9)[lod])[:-1];dd=lambda c:np.angle(np.exp(1j*(a-c)));q=40.5+sum(21*np.exp(-(dd(c)/.27)**2) for c in EA)
 slab('starterflange','castalu',loopz(np.stack([q*np.cos(a),q*np.sin(a)],1)),5,f.at(0,0,0),b=1.2 if lod<2 else 0,tol=(1.,1.,.3,1.)[lod])
 disc('starterhouse','castalu',f.o,[(38,3),(39.4,6),(39.4,61),(0,61)] if lod<3 else [(39.4,3),(39.4,61),(0,61)],f.z,28,tol=tl)
 for j,c in enumerate(EA if lod<3 else ()):
  g=f.at(51*cos(c),51*sin(c),0,np.degrees(c));lug(f'starterlobe{j}','castalu',g.at(0,0,4),9.5,20,8 if lod<2 else 5,2,shut=True);bolt(f'starterbolt{j}',g.at(0,0,24),10,8,True,'boltzinc',0)
 # solenoid seat: cast block round the front of the can with its rounded tip, the lever pin's boss across it
 g=Fr(s_(-6,0,0),u,v)
 if lod<3:
  slab('starterseat','castalu',loopz(rounded([(-30,-17),(14,-22),(27,-14),(27,14),(14,22),(-30,17)],[4,9,12,12,9,4],(4,2,1)[lod])),38,g.at(0,0,6),b=2.5 if lod<1 else 1.5 if lod<2 else 0,upto=2);disc('startertip','castalu',s_(3,0,8),[(13,0),(12,-5),(8,-8.4),(0,-9.4)][::-1],f.z,16,upto=1,tol=.8)
  disc('starterpin','castalu',s_(8,0,24)-v*15,[(9.4,0),(9.4,8.6),(8.8,9.4),(0,9.4)],-v,16,upto=2,tol=.7);disc('starterpincap','rubber',s_(8,0,24)-v*24.2,[(6,0),(5.6,3),(3,4),(3,9.8),(0,9.8)],-v,10,upto=0,tol=1)
 # drum, seam, end plate with four screws and the bright bearing cup
 disc('starter','galv',f.o,[(39,61.6),(39,163)],f.z,28,tol=tl);disc('starterseam','plasticdark',f.o,[(39.1,60.7),(39.1,61.9)],f.z,28,upto=1,tol=tl)
 disc('startercap','galv',f.o,[(38.6,162.6),(40.4,162.6),(40.4,165.6),(0,165.6)],f.z,28,tol=tl);disc('startercup','brightsteel',f.o,[(11.4,165),(10.6,167),(10.6,174),(9,176),(0,176)] if lod<2 else [(10.6,165),(10.6,176),(0,176)],f.z,18,upto=2,tol=tl)
 for j,c in enumerate((-15,75,165,262) if lod<3 else ()):c=radians(c);bolt(f'starterlong{j}',f.at(32*cos(c),32*sin(c),165.6),8,5,False,'boltzinc',0,8)
 # solenoid: zinc can, black stepped cap, boot over both studs, strap to the motor's own terminal
 disc('solenoid','galv',s_.o,[(0,43),(22,43),(25.4,45.4),(25.4,105),(24.4,106),(0,106)] if lod<3 else [(0,43),(25.4,43),(25.4,106),(0,106)],s_.z,24,tol=tl)
 disc('solcap','plastic',s_.o,[(24.2,105),(24.2,115),(22,115.6),(21.6,124.4),(0,124.4)] if lod<2 else [(24.2,105),(24.2,124),(0,124)],s_.z,22,upto=3,tol=.8)
 if lod<3:
  b_=np.linspace(0,2*pi,25);L=[(x+r*cos(c),y+r*sin(c)) for x,y,r in((11,-4,12.5),(-11,5,10.5)) for c in b_];H=hull(L)
  slab('solboot','rubberred',loopz(H[::1 if lod<1 else 2]),21,s_.at(0,0,122),b=3.4 if lod<1 else 2.5 if lod<2 else 0,upto=2,tol=.2 if lod<1 else .4);slab('solbootlow','rubberred',loopz(rounded([(-24,-9),(26,-15),(26,8),(-24,14)],[8]*4,(4,2,1)[lod])),9,s_.at(0,0,119),b=1.6 if lod<2 else 0,upto=2)
  tube('solstrap','braid',[s_(-14,8,126),s_(-24,10,140),s_(-31,9,150),s_(-37,6,158),s_(-40,3,166)],4.4,n=6,k=8,upto=1);box('soltab','plasticdark',f(26*cos(t),26*sin(t),167),16,14,3,2,x=u,y=v,n=1,upto=1)
 # cable: black sleeve out of the boot, brown cable round under the drum, corrugated sleeve forward along the sump
 P=[A(-234,-131,-87),A(-216,-134,-91),A(-196,-140,-91),A(-181,-154,-91)]
 tube('startsleeve','rubber',P[:3],8.4,n=10 if lod<1 else 8,k=5,upto=2);tube('startwire','cablered',[P[1],P[2],P[3],A(-178,-174,-88),A(-175,-196,-86)],6.4,n=(7,6,4,4)[lod],k=(6,5,4,3)[lod],upto=3,tol=(1.,1.,.6,.3)[lod])
 tube('startloom','loom',[A(-177,-190,-91),A(-174,-212,-82),A(-172,-262,-78),A(-172,-330,-76)],9.4,n=8,k=8,upto=2);tube('starttap','cableyellow',[P[1]+A(0,-7,0),P[2]+A(-6,-26,-2),P[3]+A(-14,-32,-2),A(-181,-192,-91)],2.2,n=5,k=6,upto=0)
def oilcap(f):
 "After oil_filler_cap0.png: thick round cap with a wing on either side: two shallow bites leave four corners to grip."
 t=lambda a,b,n:np.linspace(a,b,n);k=_n(13,5,3);W=[]
 for s in(0,pi):W+=[(39*cos(v+s),39*sin(v+s)) for v in t(-.92,.92,k)]+[(34*cos(v+s),34*sin(v+s)) for v in t(1.10,pi-1.10,_n(7,3,2))]
 q=loopz(np.array(W));solid('oilcap','capblack',f,[(q*.96,-1),(q,1),(q,13),(q*.975,15.5),(q*.93,17)] if lod<2 else [(q,-1),(q*.96,17)],3,tol=(.3,.6,1.,1.4)[lod],dens=1.6);disc('oilcapneck','capblack',f.o,[(20,-24),(20,1)],f.z,16 if lod<3 else 8,upto=3)
def enginemount(s,n):
 """After engine_mount0-1.png (3W1Z-6038-BA, about 1.2 mm a pixel): long plate flat on the frame with two rivets and the stud pointing down through it, rubber between it and the pressed box with its round dent;
 against the block a tab on top with one bolt between two rivets, a broad leg in front with two bolts, a curved arm behind with one."""
 X=s*216;Z=-104;k=4 if lod<1 else 2;U=(0,s*1.,0);g=Fr((s*169,-322,0),U,(0,0,1));S=lambda P:rounded(P,[9]*len(P),k)[::1]
 box(f'mountplate{n}','castiron',(s*(160 if lod<2 else 166),-326,-10),18 if lod<2 else 44,196,124,6,edge=2,n=2 if lod<3 else 1)
 slab(f'mountside{n}','frame',rounded([(-13,-66),(13,-66),(24,-44),(24,44),(13,66),(-13,66),(-24,44),(-24,-44)],[13,13,16,16,13,13,16,16],k),5,Fr((X-s*32,-322,Z+3),(1,0,0),(0,1,0)),b=1.2)
 q=rounded([(-46,-49),(46,-49),(46,49),(-46,49)],[8]*4,k);solid(f'mountface{n}','frame',Fr((X,-322,Z),(1,0,0),(0,1,0)),[(q*.95,-3),(q,-.5),(q,21)] if lod<2 else [(q,-3),(q,21)],3,tol=(.3,.6,1.,1.4)[lod]) # shop_3w1z6038ba_1-4: a pressed tray with the stud in its middle, its rim folded back round the rubber; the long plate with the two rivets sits at its edge on the block's side
 for j,e in enumerate((-52,52)):disc(f'mountrivet{n}{j}','frame',(X-s*32,-322+e,Z+8),[(9,-1),(8.4,2.8),(0,4)] if lod<2 else [(9,-1),(9,3.4),(0,3.4)],(0,0,1),8 if lod<2 else 5,upto=1)
 box(f'mountrubber{n}','rubber',(X,-322,Z+10),82,88,22,8,edge=0,n=2 if lod<2 else 1,upto=3)
 # pressed box: rounded edges, dent on the outer side, bead at the foot
 q=rounded([(-46,-40),(46,-40),(46,48),(-46,48)],[13]*4,k);h=Fr((X,-322,-46),U,(0,0,1));solid(f'mountshell{n}','frame',h,[(q,-47),(q,18),(q*.965,27),(q*.88,31)] if lod<2 else [(q,-47),(q*.93,30)],3,tol=(.4,.8,1.4,2)[lod])
 if lod<3:w=ring(46,28,9,3);solid(f'mountdent{n}','frame',h.at(0,6,30),[(w,-1),(w*.92,3.5),(w*.8,4.5)],1);box(f'mountbead{n}','frame',h(0,-36,30),92,9,7,3,x=h.x,y=h.y,n=1,upto=1)
 def flat(nm,P,r,up=2):
  P=np.array(P,float)*[s,1];P=P if (P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]).sum()>0 else P[::-1];slab(nm,'frame',rounded(P,[r]*len(P),k),8 if 'foot' in nm else 6,g.at(0,0,-2) if 'foot' in nm else g,b=1.2,upto=up)
 flat(f'mounttab{n}',[(-44,-4),(44,-4),(44,38),(-44,38)],9);flat(f'mountfoot{n}',[(-40,-90),(-40,-30),(-60,40),(-102,40),(-102,-62),(-86,-70)],8,3);flat(f'mountarm{n}',[(40,-70),(54,-66),(66,-8),(92,26),(84,48),(62,44),(40,4)],8,3)
 for j,(a,b) in enumerate(((0,24),(-84,24),(-84,-44),(74,32))):bolt(f'mountfootbolt{n}{j}',g.at(a*s,b,6),13,9,True,'boltzinc',0,16)
 for j,e in enumerate((-28,28) if lod<3 else ()):disc(f'mountrivet{n}{j+2}','frame',g(e,24,6),[(8,-1),(7.4,2.5),(0,3.6)] if lod<2 else [(8,-1),(8,3),(0,3)],g.z,8 if lod<2 else 5,upto=1)
 disc(f'mountstud{n}','boltzinc',(X,-322,Z),[(0,-8),(6,-8),(6,9.5),(13,9.5),(13,12.5),(6,12.5),(6,45),(0,45)] if lod<2 else [(8,-4),(13,9),(13,12.5),(6.4,12.5),(6.4,45),(0,45)] if lod<3 else [(0,-8),(6.4,-8),(6.4,45),(0,45)],(0,0,-1),(12,10,5,5)[lod],upto=3,tol=(1,.6,.3,.25)[lod]);nut(f'mountnut{n}',(X,-322,Z-12),(0,0,-1),18,11,'boltzinc',deep=0) if lod<3 else None
def timingcover():
 """After the front photos (parts/timing.jpg second picture, single/timing_cover0-2.png): one shallow V-shaped shell standing on a lower rim, round bolt bosses in the rim, a deep notch for the water pump, webs from the seal to the corners, seat for the crank sensor below."""
 q=[(118,-60),(150,-30),(150,40),(224,118),(236,146),(237,180),(262,184),(262,222),(208,263),(166,286),(108,196),(76.95,126.3),(28.7,95)];Q=np.array(q+[(-a,b) for a,b in q[::-1]],float);r_=[26,26,26,26,24,11,12.6,13,26,26,26,97,97,97,97,26,26,26,13,12.6,11,24,26,26,26,26];K_=4 if lod<1 else 2;Q0=Q;Q=rounded(Q,r_,K_);f=Fr((0,-484,0),(1,0,0),(0,0,1))
 g_=(Q[:-1,0]*Q[1:,1]-Q[1:,0]*Q[:-1,1]).sum()>0;Q=Q if g_ else Q[::-1]
 Q1=Q0.copy();m_=len(Q1)-1
 for k_,(a_,b_) in {5:(228,184),6:(228,208),7:(226,246)}.items():Q1[k_]=a_,b_;Q1[m_-k_]=-a_,b_ # the ear for the corner bolt stays low: the shell stands behind it
 def i(d):o=inset(np.concatenate([Q1,Q1[:1]])[::1 if g_ else -1],d)[:-1];return rounded(o,[v+d if v==97 else max(2.,v-d) if v>12 else v for v in (r_ if g_ else r_[:1]+r_[:0:-1])],K_)
 q_=np.concatenate([Q0,Q0[:1]]);q_=q_ if g_ else q_[::-1]
 R=[(Q,0),(Q,11),(i(12),11.5),(i(14),76),(i(18),80)] if lod<1 else [(Q,0),(Q,11),(i(12),11.5),(i(15),80)] if lod<2 else [(q_,0),(inset(q_,11.),80)]
 lofted('timing','castalu',[f(q_[:,0],q_[:,1],0*q_[:,0]+c) for q_,c in R],None,(.4,.8,.8,1.2)[lod],None if 0 else ((len(R),40),(len(R),24),(2,20),(2,16))[lod],1.)
 if lod>2:return
 disc('sealseat','castalu',(0,-540,0),[(0,0),(62,0),(62,24),(57,30),(54,58),(0,58)],(0,-1,0),30,upto=2,tol=(.7,1,1,1)[lod]) # round seat of the seal, part of the casting
 P=i(3.5);s_=np.r_[0,np.linalg.norm(np.diff(P,axis=0),axis=1).cumsum()];N=18
 for j,t in enumerate((np.arange(N)+.5)/N*s_[-1]):
  t+={0:17,1:34,4:30,10:-20,13:-44,14:-20,15:-32}.get(j,0) # clear of the thermostat's ear and of the compressor's boss
  x,z=np.interp(t,s_,P[:,0]),np.interp(t,s_,P[:,1])
  if j in(3,11):x,z=(250 if j<9 else -250),203 # middle of the ear
  if z<-46 or abs(x)<12:continue # the pump's flange covers the middle of the notch; the lower rim is held by the bolts of the sump
  lug(f'tlug{j}','castalu',f.at(x,z,0),10,66,(4,4,3,3)[lod],1,lead=-8 if lod<2 else -1,shut=lod<2);bolt(f'tbolt{j}',f.at(x,z,66),13,8,False,'boltzinc',0,14)
 for s,n in((1,0),(-1,1)):
  for k,(a,b) in enumerate((((40,36),(104,104) if s>0 else (80,79)),((52,-6),(116,-26)),((96,150),(168,232)))):
   a=A(s*a[0],-564,a[1]);b=A(s*b[0],-564,b[1]);u=unit(b-a);box(f'tweb{n}{k}','castalu',(a+b)/2+A(0,1.5,0),float(np.linalg.norm(b-a)),5,9 if (n,k)!=(1,0) else 5,1.5,x=u,y=np.cross((0,-1,0),u),n=1,upto=1)
RAIL=-81. # joint face of the oil pan under the crank: 81, 84 and 81 mm on longblock_rear, longblock_front and block_right.png
PANY=[-251,-247,-224,-207,-104,-56,-48,-4,13,31,43,55,71,152,216,236,247,251];PAND=[6,14,32,42,64,66,73,74,80,102,131,149,159,163,163,154,132,7]
def _soft(y,d,n=2):
 for _ in range(n):p=np.stack([y,d],1).astype(float);q=np.concatenate([p[:2],*[[.75*a+.25*b,.25*a+.75*b] for a,b in zip(p[1:-2],p[2:-1])],p[-2:]]);q=q[np.r_[True,np.linalg.norm(np.diff(q,axis=0),axis=1)>.5]];y,d=q.T
 return y,d
PANZ=lambda y:-np.interp(y,PANY,PAND)
def oilpan():
 "After oil_pan0-1.png and the side photo in parts/oilpan.jpg: black pressing with a sloping front, a shallow middle and the deep sump behind, on a flange with a tab for every bolt."
 Y_,D0=_soft(PANY,PAND);S_=np.stack([Y_,D0],1)[:,None];K=thin(S_,(.45,1.2,5.,6.)[lod]);K=np.array(sorted({0,1,len(Y_)-2,len(Y_)-1,*map(int,K)}));R=[] # the slopes run into each other softly
 n=(4,2,1,1)[lod]
 for i in K:
  y,D_=Y_[i],D0[i];w=117.5-(6 if i in(0,len(Y_)-1) else 0);q=rounded([(-w,-3),(w,-3),(w-11-8*min(1,D_/140),-D_),(-w+11+8*min(1,D_/140),-D_)],[.1,.1]+[min(22,D_*.42)]*2,n);R.append(np.stack([q[:,0],0*q[:,0]+y-272,q[:,1]+RAIL],1))
 R=np.array(R);a,b,c,d=n,2*n+1,2*n+2,3*n+3;mid=R[:,b];run=np.concatenate([[0],np.linalg.norm(np.diff(mid[:,1:],axis=0),axis=1).cumsum()]);fl=lambda P,k:np.stack([P[...,1] if k else np.broadcast_to(run[:,None],P.shape[:2]),P[...,k]],-1)
 with part('pan'): # walls and floor each keep their own flat piece of the picture, whatever the depth
  def side(P): # upright wall seen flat, the round corner under it unrolled
   q=P if abs(P[0,0,2]-P[0,1,2])>abs(P[0,-1,2]-P[0,-2,2]) else P[:,::-1];e_=np.linalg.norm(np.diff(q[:,1:],axis=1),axis=2).cumsum(1);v=np.concatenate([q[:,:2,2],q[:,1:2,2]-e_],1);v=v if q is P else v[:,::-1];return np.stack([P[...,1],v],-1)
  for nm,I,k in(('r',range(a,b+1),2),('f',(b,c),0),('l',range(c,d+1),2),('o',(d,a),0)):P=R[:,list(I)];sheet(nm,'panblack',P,M0,.1,'u',1.,(len(K),len(I)),flat=side(P) if k else fl(P,k),rows=range(len(K)),cols=range(len(I)))
  for nm,e in(('a',0),('b',-1)):P=R[e][a:d+1];poly(nm,'panblack',P,P[:,[0,2]])
 slab('panflange','panblack',ring(263 if lod<2 else 271,524 if lod<2 else 532,18,3 if lod<2 else 1),6,Fr((0,-272,RAIL-6),(1,0,0),(0,1,0)),b=1,upto=3)
def pandetail():
 "Pressed ridges across the shallow part of the pan."
 for j,(y,w,t) in enumerate(((-238,186,13),(-318,186,13)) if lod<3 else ()):
  z=RAIL+PANZ(y+272);box(f'panrib{j}','panblack',(0,y,z-.5),w,t,9,4,edge=2,n=1,upto=1)
def enginesensors():
 """After shop_1w7z6c315ab_1-4 and shop_1w7z6b288ab_1-4, whole, with the barrel that goes into the engine: flat ear with a metal bush across the barrel. The crank sensor's arm runs off on the other side of the ear and bends up by 36 degrees to its plug,
 the cam sensor's plug carries on straight out. One bolt each and the car's own connector with its two wires pushed on."""
 for n,o,x,r,W in(('cranksensor',(-112,-564,-14),(.55,0,.835),5.6,[(-158,-612,-42),(-168,-606,-10),(-164,-590,24),(-161,-574,50),(-162,-570,90),(-170,-572,118),(-194,-574,146),(-204,-576,214),(-208,-577,246),(-198,-576,280),(-172,-542,306),(-171,-462,326)]),('camsensor',(226,-560,196),(.8,0,-.6),8.3,[(234,-636,218),(224,-632,248),(226,-608,288),(238,-552,318),(244,-452,308)])):
  k=n=='cranksensor';K=.93 if k else .8;f=Fr(A(*o),x,np.cross((0,-1,0),x))
  disc(n,'plastic',f.o,[(a*K,b*K) for a,b in (([(0,-42),(5.4,-42),(5.4,-14),(6.4,-13),(6.4,11),(4.6,14.2),(0,14.2)] if k else [(0,-25),(r,-25),(r,-3),(r-1.2,-2),(r+.6,0),(r+.6,7.5),(r-.4,12),(0,12)]) if lod<2 else [(0,-4),(r+1,-4),(r+1,12),(0,12)])],f.z,14,upto=3)
  slab(n+'ear','plastic',K*rounded([(-2,-r-1.4),(5,-r-1.8),(30.2 if k else 28.4,-9.9),(30.2 if k else 28.4,9.9),(5,r+1.8),(-2,r+1.4)],[1,4,9.8,9.8,4,1],(4,3,3,1)[lod]),6.5*K,f.at(0,0,0),b=.8,upto=1);disc(n+'bush','boltzinc',f(19*K,0,6.2*K),[(6.4*K,-1),(6.4*K,.8),(0,.8)],f.z,14,upto=1);bolt(n+'bolt',f.at(19*K,0,6.2*K+.8),8,5,False,'boltzinc',0)
  if k:d=unit(-f.x*cos(.63)+f.z*sin(.63));p=f(0,0,8*K);q=p-f.x*21*K;tube(n+'neck','plastic',[p,p-f.x*15*K,q,q+d*8*K],6.1*K,n=8,k=6,upto=3);g=Fr(q+d*5,f.y,np.cross(d,f.y))
  else:d=f.z;p=f(0,0,10*K);q=p+d*4*K;tube(n+'neck','plastic',[p,q],7.9*K,n=8,k=2,upto=3);g=Fr(q-d*1,f.y,np.cross(d,f.y))
  g=g if g.z@d>0 else Fr(g.o,-g.x,g.y);socket(n+'plug','plastic',g,*(K*v for v in ((17,14,19,3,9) if not k else (15,13,19,3,9))),2 if k else 3);box(n+'connector','plasticgrey',g(0,0,10*K),*(K*v for v in ((14.4,11.4,20,2) if not k else (12.4,10.4,20,2))),x=g.x,y=g.y,n=1,upto=3,low=True);e=g(0,0,29*K)
  tube(n+'wire','loom',[e-d*(9 if lod>2 else 3),e+d*4,*[A(*v) for v in W[(2 if k else 1) if lod>2 else 0:]]],(3.4,3.4,3.7,4.6)[lod],n=(6,6,4,4)[lod],k=12,upto=3,tol=(1.,1.,1.,.08)[lod],right=(.6,.6,-.5) if k else (1,0,0))
def flexplate():
 "After flywheel0.png (4W7Z-6375-AA): pressed plate with a wide pressed step that bends in round one hole, small raised ring round the hub, ten round holes, two slots (painted), six bolts on a 68 mm circle, 14.23 in across the teeth, converter bolts on 11.375 in, toothed ring gear on the rim."
 Y0=(-2,-2,-4,-4)[lod];f=Fr((0,Y0,0),(1,0,0),(0,0,-1)) # c = back
 if lod>1:
  a=np.linspace(0,2*pi,13);c=np.stack([np.cos(a),np.sin(a)],1);z=lambda k,h:f(c[:,0]*k,c[:,1]*k,0*a+h) # the same faces as near by, with fewer corners
  with part('flexplate'):
   poly('p','flexplate',z(163.5,12)[:-1],c[:-1]*163.5,[(z(122,12)[:-1][::-1],c[:-1][::-1]*122)],M0,'u',.9);sheet('i','flexplate',np.array([z(122,12),z(50,18.4)]),M0,.1,'u',.9,(2,13),rows=(0,1),cols=range(13),even=True);sheet('o','flexplate',np.array([z(180.75,-2),z(163.5,12)]),M0,.1,'u',.9,(2,13),rows=(0,1),cols=range(13),even=True)
   poly('h','flexplate',z(50,18.4)[:-1],c[:-1]*50,[],M0,'u',.9);poly('b','flexplate',z(180.75,-2)[:-1][::-1],c[:-1][::-1]*180.75,[],M0,'u',.4)
  return
 a=np.linspace(0,2*pi,(45,25)[lod]);a=a if lod else np.unique(np.concatenate([a[np.abs(a-3*pi/2)>.5],3*pi/2+np.linspace(-.5,.5,11)]));c=np.stack([np.cos(a),np.sin(a)],1);H=[];n_=np.exp(-(np.angle(np.exp(1j*(a-3*pi/2)))/.25)**2);S=122-25*np.minimum(1,1.25*n_) # the wide pressed step runs in round one of the holes
 for r,q,v in [(144.45,6.8,pi/4+j*pi/2) for j in range(4)]+[(122,5.6,3*pi/2),(142,5.4,.02),(143,5.4,pi/2),(142,5.4,pi)]+[(143,3.6,3*pi/2+.36),(145,3.6,.62*pi)]*(lod<1):h=np.linspace(0,2*pi,(10 if q>6 else 9 if q>5.5 else 9 if q>5 else 8 if q>4 else 6) if lod<1 else 6);H.append(np.stack([r*cos(v)+q*np.cos(h),r*sin(v)+q*np.sin(h)],1))
 with part('flexplate'):
  z=lambda k,h:f(c[:,0]*k,c[:,1]*k,0*a+h);o=c*163.5;i=c*S[:,None]
  poly('p','flexplate',z(163.5,12)[:-1],o[:-1],[(z(S,12)[:-1][::-1],i[:-1][::-1])]+[(f(h[:-1,0],h[:-1,1],12),h[:-1]) for h in H],M0,'u',.9)
  sheet('i','flexplate',np.array([z(S,12),z(S-7,16),z(57,17.6),z(50,18.4)]),M0,.2,'u',.9,(4,8),rows=range(4),cols=range(len(a)),even=True)
  sheet('o','flexplate',np.array([z(180.75,-2),z(180.75,12.5),z(168.5,14),z(163.5,12)]),M0,.2,'u',.9,(4,8),rows=range(4),cols=range(len(a)),even=True)
  poly('h','flexplate',z(50,18.4)[:-1],c[:-1]*50,[],M0,'u',.9)
  poly('b','flexplate',z(180.75,-2)[:-1][::-1],c[:-1][::-1]*180.75,[(f(h[:-1,0],h[:-1,1],-2)[::-1],h[:-1][::-1]) for h in H],M0,'u',.4)
  for k_,h in enumerate(H):sheet(f'w{k_}','flexplate',np.array([f(h[:,0],h[:,1],12),f(h[:,0],h[:,1],-2)]),M0,.1,'u',.6,(2,len(h)),rows=(0,1),cols=range(len(h)))
def tensioner():
 """After tensioner2_front/back/back2/side.png (2W7Z-6B209-AA, the 2000-2011 kind; .518 mm a pixel off the 76 mm pulley): cast drum on the timing cover, held by one long bolt through a toothed sleeve in a black dial; in front of the pulley a flat arm with
 crossed ribs, a square hole for the wrench over the pulley's axle and a fan-shaped tail with two pockets. Its place on the cover is read off enginefront.png, the way the arm points off the 2000-2009 belt drawing."""
 H=(-114.,60.);W_=np.deg2rad(115-174.3);R_=np.array([[cos(W_),-sin(W_)],[sin(W_),cos(W_)]]);f=FW_(H[0],-616,H[1]);k=4 if lod<1 else 2 if lod<2 else 1
 sm=lambda q,n:[tuple(z) for z in path(np.array(q,float),n)] # smooth curve through points read off the photo
 E=lambda q:(np.array(q,float)-[285.5,109])*[.518,-.518]@R_.T
 def L_(q,r,n=k):
  q=E(q);q=q if (q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1]).sum()>0 else q[::-1];return rounded(q,[r]*len(q),n)
 a=np.linspace(0,2*pi,(49,25,15,11)[lod])
 disc('tensionhub','castalu',f.o,[(0,-51.2),(16,-51),(36,-51),(38,-48),(38,-14),(35.5,-12),(35.5,-4),(0,-4)],f.z,40,upto=3,tol=(.5,.7,.7,.6)[lod])
 if lod<3:disc('tensionband','creamband',f.o,[(34,-11.8),(37.2,-11.8),(37.2,-4.2),(34,-4.2)],f.z,40,upto=1,tol=.7);g=E([(280,38)])[0];u=unit(f.x*g[0]+f.y*g[1]);box('tensionclip','plasticdark',f(g[0],g[1],16),19,8,12,2,x=np.cross(f.z,u),y=u,n=1,upto=1)
 disc('tensioncollar','castalu',f.o,[(0,-7.5),(16,-4.5),(39,-4.5),(39.6,-3),(39.6,26.5),(0,26.5)],f.z,40,upto=2,tol=(.5,.7,.7,.6)[lod])
 O=[(250,36),(280,38),(310,47),(318,44),(343,64),(347,85),(351,105),(349,128),(338,150),(322,168),(300,181),(282,186),(268,186),(240,174),(210,163),(165,146),(137,132),(120,128),(106,122),(98,128),(95,140),(88,160),(80,172),(74,177),(55,167),(38,148),(26,128),(20,108),(19,90),(22,72),(28,57),(34,56),(60,63),(75,71),(84,65),(97,55),(115,51),(133,55),(143,51),(156,51),(210,41)]
 if lod<1:O=O[:3]+sm(O[3:11],17)+sm(O[11:17],9)[1:]+O[17:23]+sm(O[23:30],13)+O[30:]
 O2=O
 O=O if lod<2 else O[:1]+O[1::2] if lod<3 else [(250,36),(318,44),(351,105),(322,168),(268,186),(137,132),(98,128),(74,177),(20,108),(28,57),(75,68),(115,51)]
 o=L_(O,4 if lod<1 else 2 if lod<2 else 0,3 if lod<1 else 1) if lod<2 else (lambda q:np.concatenate([q,q[:1]]))(E(O) if (lambda q:(q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1]).sum())(E(O))>0 else E(O)[::-1])
 big=[([(158,58),(224,46),(229,52),(178,87),(160,68)],2),([(223,69),(186,96),(214,126),(219,126),(217,92)],2),([(150,121),(178,102),(222,147),(218,152),(152,126)],2)]
 tail=[([(28,80),(42,76),(47,70),(64,77),(65,108),(34,118),(30,112)],2),([(38,122),(66,113),(85,133),(83,150),(66,153),(60,158),(52,152),(37,132)],2),([(71,83),(80,78),(93,76),(95,88),(90,97),(76,100),(72,96)],2),([(79,110),(84,104),(92,104),(96,112),(90,121),(82,119)],1.6)]
 if lod<3:
  # floor behind the ribs; on it the ribbed frame with the rim of the dial, the lower round boss with the square hole, and the fan-shaped tail
  n2=2 if lod<1 else 1;
  if lod<2:slab('tensionweb','castalu',o,3,f.at(0,0,26),b=0,upto=1)
  k0=next(i for i,q in enumerate(O2) if tuple(q)==(143,51));k1=max(i for i,q in enumerate(O2) if q[0]>140 and q[1]>140);F_=O2[k0:]+O2[:k1+1]+[(131,130),(129,121),(134,114),(143,113),(168,94),(150,73),(141,69),(135,63),(136,54)]
  slab('tensionarm','castalu',L_(F_,2,n2),9 if lod<2 else 12,f.at(0,0,28.9 if lod<2 else 26),b=(1.,1.,0)[lod],holes=[L_(q,r,n2) for q,r in big]+[31.4*np.stack([np.cos(a),np.sin(a)],1)] if lod<2 else [],tol=(.12,1.,.6)[lod])
  slab('tensionmid','castalu',L_([(99,57),(107,53.5),(115,52),(125,53),(135,56),(150,74),(166,94),(144,113),(132,128),(120,127),(107,121),(100,120)],5,3 if lod<1 else 1),5 if lod<2 else 8,f.at(0,0,28.9 if lod<2 else 26),b=.8 if lod<2 else 0,holes=[L_([(107,79),(127,81),(125,101),(105,99)],.5,1)] if lod<2 else [],upto=2,tol=(.3,1.,.6)[lod])
  slab('tensiontail','castalu',L_([(28,57),(34,56),(60,63),(75,71),(84,65),(97,57),(102,60),(102,121),(98,128),(95,140),(88,160),(80,172)]+(sm([(74,177),(55,167),(38,148),(26,128),(20,108),(19,90),(22,72)],13) if lod<1 else [(74,177),(55,167),(38,148),(26,128),(20,108),(19,90),(22,72)]),2,n2),7.5 if lod<2 else 10.4,f.at(0,0,28.9 if lod<2 else 26),b=.8 if lod<2 else 0,holes=[L_(q,r,n2) for q,r in tail] if lod<2 else [],upto=2,tol=(.2,1.,.6)[lod])
  for j,(x,y,r) in enumerate(((144,61,3.6),(137,122,4.),(232,155,3.4))):c=E([(x,y)])[0];disc(f'tensionpad{j}','castalu',f(c[0],c[1],37),[(r,0),(r,1.5),(r-.6,2),(0,2)] if lod<2 else [(r,0),(r,2),(0,2)],f.z,14,upto=2)
  c=E([(115,91)])[0];disc('tensionaxle','boltzinc',f(c[0],c[1],28),[(4.6,0),(4.6,1.5),(3,1.6),(3,3.4),(2.4,4.),(0,4.)] if lod<2 else [(4.6,0),(4.6,6.6),(0,6.6)],f.z,12,upto=2)
  # engine side of the drum: raised plate with five sunk fields round the hole of the long bolt, and the pin that finds its place in the cover
  if lod<1:
   b=Fr(f(0,0,-50.05),-f.x,f.y);H=[];sec=lambda m,w,r0,r1:np.array([(r0*cos(t),r0*sin(t)) for t in np.linspace(m-w*1.05,m+w*1.05,4)]+[(r1*cos(t),r1*sin(t)) for t in np.linspace(m+w,m-w,6)])
   for q in range(5):H.append(loop_in(sec(.35+q*2*pi/5,.44,19.5,31.5),2.4,0.,2))
   slab('tensionback','castalu',35*np.stack([np.cos(a),np.sin(a)],1),2,b,b=.6,holes=H,upto=0);disc('tensionpin','castalu',b(27*cos(5.0),27*sin(5.0),1.6),[(5,0),(5,5),(4.2,6),(0,6)],b.z,16,upto=0)
 else:slab('tensionarm','castalu',o,12,f.at(0,0,26),b=0)
 disc('tensiondial','plasticdark',f.o,[(31,30),(31,36.4),(30.2,37),(0,37)] if lod<2 else [(31,37),(31,38.8),(0,38.8)],f.z,40,upto=2,tol=(.5,.7,.7,.7)[lod])
 b_=np.linspace(0,2*pi,(49,17,9,9)[lod]);r_=9.1+.8*np.cos(8*b_) if lod<1 else 9.6+0*b_;c_=np.linspace(0,2*pi,13);slab('tensionsleeve','castalu',np.stack([r_*np.cos(b_),r_*np.sin(b_)],1),3.4 if lod<2 else 5,f.at(0,0,35.6),b=.4 if lod<1 else 0,holes=[np.stack([5.6*np.cos(c_),5.6*np.sin(c_)],1)] if lod<1 else [],tol=.1 if lod<1 else 1.,upto=1);bolt('tensionbolt0',f.at(0,0,39 if lod<2 else 38.8),13,8,True,'boltyellow',0,20)
 # pulley behind the arm: open cup towards the engine, orange seal round its bearing, bolt from behind
 c=E([(115,92)])[0];p=f.at(c[0],c[1],0);disc('tensioner','plastic',p.o,[(0,14.6),(15,15),(34.4,15),(35.2,-3.8),(36.5,-4.8),(37.6,-4.4),(38,-3.4),(38,24.2),(37.4,25.3),(34.4,25.7),(32.4,21),(23,19),(0,19)] if lod<3 else [(0,-4.8),(38,-4.8),(38,25.7),(0,25.7)],p.z,48,tol=(.2,.7,.45,.3)[lod])
 disc('tensionboss','castalu',p.o,[(20.5,18),(20.5,26.5),(0,26.5)],p.z,24,upto=1)
 q=Fr(p(0,0,15),-p.x,p.y)
 if lod<3:disc('tensionrace','brightsteel',q.o,[(20,-1),(20,5),(18.4,5.6),(18.2,5),(0,5)],q.z,24,upto=1);disc('tensionseal','orangeseal',q.o,[(18,4),(18,5.4),(0,5.4)] if lod<1 else [(18.6,4),(18.6,7),(0,7)] if lod<2 else [(18.6,6.2),(18.6,6.6),(0,7.4)],q.z,24,upto=1);disc('tensioncore','brightsteel',q.o,[(11.6,4),(11.6,6.4),(11,7),(0,7)] if lod<1 else [(11,4),(11,8.2),(10.8,8.4),(0,8.4)] if lod<2 else [(11,7.2),(11,7.6),(10.8,7.8),(0,8.6)],q.z,18,upto=1);bolt('tensionerbolt',q.at(0,0,7),13,6,False,'boltzinc',0,8)
def blockside():
 "After engineblock.png and engineside.png: row of side bolts low on the block, their pads, three sealing discs and two raised pads on each head above the exhaust."
 if lod>2:return
 for s,n in((1,0),(-1,1)):
  z=B(s,0,1,0)-B(s,0,0,0)
  for j,a in enumerate(((-385,-278,-191) if s>0 else (-191,-93,-278)) if lod<3 else ()):disc(f'headdisc{n}{j}','plugsteel',B(s,a,88.2,306),[(12,-4),(12,1.5),(9.6,.6),(0,.6)],z,12,upto=0)
  for j,a in enumerate((-40,-440)):g=Fr(B(s,a,90,300),B(s,1,0,0)-B(s,0,0,0),B(s,0,0,1)-B(s,0,0,0));g=g if g.z@z>0 else Fr(g.o,-g.x,g.y);slab(f'headpad{n}{j}','headalu',ring(32,38,5,1),5,g.at(0,0,-3),b=1 if lod<1 else 0,upto=1)
  for j,a in enumerate((-318,-232,-148) if lod<2 else ()):g=Fr(B(s,a,87.2,309),B(s,1,0,0)-B(s,0,0,0),B(s,0,0,1)-B(s,0,0,0));g=g if g.z@z>0 else Fr(g.o,-g.x,g.y);box(f'headrib{n}{j}','headalu',g(0,0,0),9,34,3.4,.8,x=g.x,y=g.y,n=1,upto=1) # head_right: upright ribs between the manifold's branches

def oilswitch():
 "After oil_pressure_switch0/1/2.png: plated hexagon with a collar screwed into the filter adapter, white plastic body with a flat on one side and an open plug mouth."
 d=unit(A(.05,-1,0));f=Fr((163,-499,-36),unit(np.cross((0,0,1),d)),np.cross(d,unit(np.cross((0,0,1),d))));h=lambda r:np.stack([r*np.cos(np.arange(6)*pi/3),r*np.sin(np.arange(6)*pi/3)],1)
 if lod<3:slab('oilsensor','galv',loopz(h(13.)),9,f.at(0,0,1),b=1. if lod<1 else 0,upto=2)
 if lod<3:disc('oilsensorring','galv',f(0,0,10),[(0,-1),(11.4,-1),(11.4,1.6),(10.4,2.4),(0,2.4)],f.z,16,upto=2)
 socket('oilsensorbody','plasticwhite',f.at(0,0,11),16,14.6,31,3.6,14)
 if lod<3:box('oilsensorkey','plasticwhite',f(0,-7.4,28),8.5,4.4,12.5,.6,x=f.x,y=f.y,n=1,upto=2)

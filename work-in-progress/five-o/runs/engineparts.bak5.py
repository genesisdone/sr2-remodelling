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
 f=FW_(0,-576,332);R=75.;N=(28,16)[min(lod,1)]
 if lod<2:
  pr=[(54,-8.5),(63,-10),(70.5,-15.5),(74.4,-25),(75,-38)] if lod<1 else [(54,-8.5),(66,-11),(75,-28),(75,-38)]
  P=np.array(pr);t_=unitrows(np.gradient(P,axis=0));nr=np.stack([-t_[:,1],t_[:,0]],1)
  wide=[(pi/2,.42),(-.88,.24),(-pi+.88,.24)];K=[(v,.30*2*pi/N) for v in 2*pi*(np.arange(N)+.5)/N if all(abs(np.angle(np.exp(1j*(v-c))))>h_+.03 for c,h_ in wide)]+[(c-h_*(1-e),h_/2) for c,h_ in wide for e in(.5,1.5)]
  for j,(a,hw_) in enumerate(K):
   u=f.x*cos(a)+f.y*sin(a);w=np.cross(f.z,u);hw=lambda r,q=hw_:q*r
   with part(f'altfin{j}',1,share='altfin' if hw_<.11 else 'altweb',face=unit(u+f.z*.6)):
    G=np.array([[f.o+u*(r+q*n_[0])+f.z*(c+q*n_[1])+w*(e*hw(r)) for e,q in((-1,-5.),(-1,0.),(1,0.),(1,-5.))] for (r,c),n_ in zip(P,nr)]);sheet('r','altcase',G,M0,.2,'u',1.,(len(P),4),rows=range(len(P)),cols=range(4))
  disc('altcopper','copper',f.o,[(50,-12),(58,-14),(65.5,-19.5),(69.6,-28),(70,-46)],f.z,28,upto=1,tol=.8)
  # flat face with its holes in six fields between the spokes, and the raised hub
  a=np.linspace(0,2*pi,(37,19)[lod]);o=55.5*np.stack([np.cos(a),np.sin(a)],1);H=[]
  if lod<1:
   for i in range(6):
    m=pi/6+i*pi/3
    for r,q,k in((47.5,4.3,(-.27,0,.27)),(36.5,3.9,(-.17,.17)),(26.8,3.,(0,))):
     for d in k:h=np.linspace(0,2*pi,9);H.append(np.stack([r*cos(m+d)+q*np.cos(h),r*sin(m+d)+q*np.sin(h)],1))
  with part('alternator',1,face=f.z):
   poly('face','altcase',f(o[:-1,0],o[:-1,1],-5.5),o[:-1],[(f(h[:-1,0],h[:-1,1],-5.5),h[:-1]) for h in H],M0,'u',1.3);sheet('rim','altcase',np.array([f(o[:,0]*k,o[:,1]*k,c) for k,c in((1.,-13.),(1.012,-7.),(1.,-5.5))]),M0,.2,'u',1.,(3,8),cols=range(len(o)),even=True)
  if lod<1:disc('altdark','plasticdark',f.o,[(54,-9.5),(0,-9.5)],f.z,24,upto=0)
  disc('althub','altcase',f.o,[(21,-7),(20,-3.5),(16,-1.5),(12,-1.5),(12,2),(0,2)],f.z,20,upto=1)
  disc('altband','altcase',f.o,[(68,-37),(75.4,-37.5),(75.4,-90),(68,-90.5)],f.z,40,upto=1,tol=.7)
 else:disc('alternator','altcase',f.o,[(75,-92),(75,-26),(66,-11),(55,-5.5),(0,-5.5)],f.z,28,tol=(1,1,.8,.8)[lod])
 if lod<2:
  disc('altwind','wound',f.o,[(69.5,-88),(69.5,-114)],f.z,24,upto=1);M=(20,12)[lod]
  for j in range(M):
   a=2*pi*(j+.5)/M;u=f.x*cos(a)+f.y*sin(a);w=np.cross(f.z,u);e_=.31*2*pi*R/M
   with part(f'altbar{j}',1,share='altbar',face=u):sheet('r','altcase',np.array([[f.o+u*(R+q)+f.z*c+w*(e*e_) for e,q in((-1,-6.),(-1,0.),(1,0.),(1,-6.))] for c in(-90.,-111.)]),M0,.2,'u',1.,(2,4),rows=(0,1),cols=range(4))
 b=Fr(f.o-f.z*139,-f.x,f.y);disc('altrear','altcase',f.o,[(0,139),(64,139),(71,136),(73.6,131),(74.4,(109 if lod<2 else 84)),*([(0,84)] if lod>1 else [])][::-1] if lod>1 else [(68.5,109),(74.4,109),(73.6,131),(71,136),(64,139),(0,139)],-f.z,40,tol=(.7,.7,.8,.9)[lod])
 if lod<3:
  disc('altdome','altcase',b.at(0,0,0).o,[(18,-2),(17.4,6),(13,11),(5,13),(0,13)],b.z,18,upto=2);q=rounded(np.array([(3,16),(26,9),(36,-18),(56,-26),(66,2),(62,34),(50,53),(6,54)],float),[4,6,5,8,8,10,8,6],3 if lod<1 else 1);g=b.at(0,0,0);solid('altreg','plasticgrey',g,[(q,-6),(q,7),(inset(q,1.5) if lod<1 else q*.98,8.5)],2)
 if lod<2:
  box('altplug','plasticdark',g(49,-4,4),20,34,9.5,3,x=g.x,y=g.y,n=1,upto=1);w=ring(26,30,4,2);solid('altregcap','plasticgrey',g.at(32,33,8),[(w,-1),(w,2.4),(w*.93,3.4)],1)
  for j,(x,y) in enumerate(((11,49),(-7,22),(36,-14),(57,-19))):lug(f'altregboss{j}','altcase',g.at(x,y,0),5.5,9.,10,1,shut=True);bolt(f'altregscrew{j}',g.at(x,y,9.),7,4,False,'boltzinc',0,8)
  q=ring(17,32,8,3);solid('altcap','altcase',b.at(-31,-50,0,-.25),[(q,-6),(q,6),(q*.9,8)],1);lug('altstud','altcase',b.at(-34,6,0),8.,7.,12,1,shut=True)
 p=b.at(17,-52,0);disc('altboot','bootred',p.o,[(0,-6),(17,-6),(17,8),(15,13),(9,16),(0,17)],p.z,18,upto=2)
 if lod<2:
  tube('altspout','bootred',[p(3,-4,8),p(14,-17,9),p(30,-36,11)],8.,n=8,k=5,upto=1);disc('altspoutring','bootred',p(19,-23,9.7),[(8,-3),(9.6,-2),(9.6,2),(8,3)],unit(p(30,-36,11)-p(14,-17,9)),10,upto=0);disc('altpost','brass',p(30,-36,11),[(3,-2),(3,9),(0,9)],unit(p(30,-36,11)-p(14,-17,9)),8,upto=0)
 # four long screws through both shells, heads in lobes of the rear cover
 for j in range(4 if lod<2 else 0):a=.62+j*pi/2;g=b.at(74*cos(a),74*sin(a),-1.);lug(f'altlobe{j}','altcase',g.at(0,0,-28),9.,28.,10,1,shut=True);bolt(f'altlong{j}',g.at(0,0,0),8,6,False,'boltzinc',0,10)
 # ears with the arch between them, their bolts, and the foot on top with its strap back to the intake manifold
 for s,n in((1,0),(-1,1)):
  L=rounded(np.array([(26*s,-66),(38*s,-52),(64*s,-28),(73*s,-34),(77*s,-62),(66*s,-78),(50*s,-76)],float)[::-1 if s>0 else 1],[4,6,8,8,14,14,8][::-1 if s>0 else 1],3);L=L if (L[:-1,0]*L[1:,1]-L[1:,0]*L[:-1,1]).sum()>0 else L[::-1]
  slab(f'altear{n}','altcase',L,20,f.at(0,0,-36),b=1.5);bolt(f'altbolt{n}',f.at(63.5*s,-62,-16),10,9,True,'boltzinc',0);tube(f'altleg{n}','castalu',[f(63.5*s,-62,-33),f(63.5*s,-62,-86)],11,n=10,k=2,upto=2,soft=False)
 L=rounded([(-24,58),(24,58),(18,104),(16,126),(-16,126),(-18,104)],[2,2,16,15,15,16],4);slab('altfoot','altcase',L,26,f.at(0,0,-54),b=2)
 if lod<3:
  bolt('altfootbolt',Fr(f(0,110,-28),(1,0,0),(0,0,1)),10,8,True,'boltzinc',0,20)
def waterpump():
 "After water_pump1-2.png: cone with upright ribs from the round base to the shaft flange, four tall bolt bosses at the base, black seal nose through the pulley."
 f=FW_(4,-524,168);disc('pump','castalu',f.o,[(0,-62),(58,-62),(58,-4),(60,-4),(60,5),(55,8),(48,11),(27,42),(27,46),(40,46.5),(40,52),(0,52)] if lod<2 else [(0,-62),(58,-62),(58,6),(27,42),(27,56),(0,56)],f.z,28,upto=3,tol=(1,.9,.9,.9)[lod])
 disc('pumpnose','rubber',f.o,[(0,44),(17,44),(17,62),(15.5,64),(0,64)],f.z,18,upto=2)
 for j in range(4 if lod<2 else 0):
  a=j*pi/2;g=f.at(64*cos(a),64*sin(a),0);lug(f'pumplug{j}','castalu',g,10.5,21,14,1,lead=44,shut=True);bolt(f'lugbolt{j}',g.at(0,0,21),13,8,True,'boltzinc',0,20)
  for i,d in enumerate((-.42,.42)):
   u=f.x*cos(a+d+pi/4*0)+f.y*sin(a+d);w=np.cross(f.z,u)
   with part(f'pumprib{j}{i}',1,share='pumprib'):
    q=np.array([(25,44),(29,44),(57,11),(57,4),(25,4)],float);X=lambda e:np.array([f.o+u*r+f.z*c+w*e for r,c in q])
    poly('a','castalu',X(2.),q[:,::1]*[1,1]);poly('b','castalu',X(-2.)[::-1],q[::-1]);sheet('e','castalu',np.array([X(-2.)[1:4],X(2.)[1:4]]),M0,.2,'u',1.,(2,3),rows=(0,1),cols=range(3))
def waterpulley(r=58,Y=-576):
 "After water_pump_pulley2.png: a pressed cup, its rounded web in front on the pump's flange, belt face behind it, a rolled lip at both rims."
 f=FW_(4,Y,168);disc('waterpulley','pulleygloss',f.o,([(18.5,1.8),(42,1.8),(46,.4),(50,-3)] if 0 else [])+[(41,1),(44,23),(55,21),(55,1),(59.4,.4),(58,3),(58,22.),(56,25.4),(48,27.2),(41,26.),(36,3.2),(18.5,3.2),(18.5,.2),(38,.2),(41,1)] if lod<2 else [(0,-1),(58,-1),(58,22),(50,27),(41,25),(36,3.2),(0,3.2)],f.z,32,tol=(.7,.6,.6,.5)[lod])
 for j in range(4):a=.8+j*pi/2;bolt(f'pumpbolt{j}',f.at(27.5*cos(a),27.5*sin(a),3.2),10,6,False,'boltzinc',0)
def crankdamper(r=82,Y=-576):
 "After harmonic_balancer2.png: heavy rim, belt face in front and smooth ring behind with the rubber between, three broad webs, long bright hub that runs back to the seal."
 f=FW_(0,Y,0);tl=(.8,.5,.5,.5)[lod]
 if lod>2:disc('crankpulley','pulley',f.o,[(0,-56),(27,-56),(27,-14),(r,-14),(r,28),(54,28),(50,8),(0,8)],f.z,24,tol=.5);return bolt('crankpulley_n',f.at(0,0,20),18,9,True,'boltzinc',0)
 with part('crankpulley'):turn('p','pulley',[(54,-15),(r-2,-15),(r-.5,-13.5),(r-.5,-2.),(r-4,-1.),(r-4,1.),(r,2.),(r,27),(r-1.5,28),(56,28),(54,26),(54,-15)] if lod<1 else [(54,-15),(r,-15),(r,28),(54,28),(54,-15)],f,48,tol=tl)
 with part('crankpulley_hub',2):turn('p','plugsteel',[(27,-50),(27,-16),(29,-16),(29,14),(27,17),(0,17)],f,28,tol=.8)
 for j in range(3):
  a=pi/2+2*pi*j/3;u=f.x*cos(a)+f.y*sin(a);w=np.cross(f.z,u);n=_n(6,4,2);R=[]
  t0=np.linspace(-.78,.78,n);t1=np.linspace(-.36,.36,n);pt=lambda r_,t,c:np.array([f.o+u*r_*cos(q)+w*r_*sin(q)+f.z*c for q in t])
  I=np.concatenate([pt(28.,t0,0),pt(55.,t1,0)[::-1]]);q2=np.concatenate([np.stack([28*np.cos(t0),28*np.sin(t0)],1),np.stack([55*np.cos(t1),55*np.sin(t1)],1)[::-1]])
  with part(f'crankpulley_arm{j}',2,share='crankarm'):
   L=np.concatenate([I,I[:1]]);lo,hi=L-f.z*8,L+f.z*10;sheet('e','pulley',np.array([lo,hi]),M0,.2,'u',1.,(2,6),cols=range(len(L)),rows=(0,1));poly('t','pulley',hi[:-1],q2);poly('b','pulley',lo[:-1][::-1],q2[::-1])
 bolt('crankpulley_n',f.at(0,0,17),18,9,True,'boltzinc',0)
def steeringpump():
 "After power_steering_pump1.png: black cast block, round cover with a square key boss, three ears with holes, the wide return neck leaning up, the plated pressure fitting with its nut."
 x,z=212,18;f=Fr(A(x,-484,z),(-1,0,0),(0,0,1)) # c = back
 disc('steershaft','plugsteel',(x,-576,z),[(20,4),(20,10),(12,12),(12,34)],(0,1,0),16,upto=2)
 q=rounded([(-44,-40),(30,-46),(46,-24),(46,26),(22,46),(-34,44),(-48,20)],[14,16,16,16,14,14,14],4 if lod<1 else 2);solid('steerpump','blackcast',f,[(q*.55,-66),(q*.62,-62),(q*.98,-56),(q,-53),(q,-6),(q*.97,-3)] if lod<2 else [(q*.7,-62),(q,-54),(q,-3)],3,tol=(.6,1,1.4,2)[lod])
 if lod<3:disc('steercover','blackcast',f.o,[(29,-4),(29,3),(27,4),(25,1),(12,1),(11,1),(0,1)],f.z,24,upto=2)
 if lod<2:
  box('steerkey','blackcast',f(0,0,3.5),16,16,6,1.5,x=f.x,y=f.y,n=1,upto=1)
  for j,(a,b,k) in enumerate(((-52,-30,0),(-54,30,0),(48,-34,0))):lug(f'steerlug{j}','blackcast',f.at(a*.95,b*.95,-44),9.5,42,12,3,shut=True);bolt(f'steerbolt{j}',f.at(a*.95,b*.95,-2),10,7,True,'boltzinc',0,20)
 tube('steerneck','blackcast',[f(6,34,-34),f(8,52,-34),f(24,72,-26),f(44,84,-22)],11.5,n=10,k=7,upto=2)
 g=f.at(-22,44,-30);t=Fr(g.o,f.z,unit(np.cross(f.y,f.z)));t=t if t.z@f.y>0 else Fr(t.o,t.x,-t.y);disc('steerfit','goldzinc',t.o,[(0,-9),(15,-9),(15,5),(9,6),(9,14),(0,14)],t.z,14,upto=2);nut('steernut',t(0,0,14),t.z,18,11,'goldzinc') if lod<2 else None
 box('steerbracket','castalu',(182,-516,44),76,54,22,8,edge=3,upto=2)
def compressor():
 "After a_c_compressor2.png: stepped cast body with a ring of small screws at the joint, four through bosses for the long bolts, port block on top, seven-groove pulley with the clutch plate on three rubber feet."
 x,z=-206,14;f=Fr(A(x,-576,z),(-1,0,0),(0,0,1))
 disc('compressor','castalu',f.o,[(30,4),(44,5),(47,10),(47,34),(53,36),(53,52),(50,54),(50,152),(48,158),(40,168),(0,170)] if lod<3 else [(48,4),(52,50),(48,160),(0,168)],f.z,30,tol=(.8,.9,.9,.9)[lod])
 for j in range(6 if lod<2 else 0):a=j*pi/3+.3;g=f.at(52*cos(a),52*sin(a),36);lug(f'compboss{j}','castalu',Fr(g.o,g.x,-g.y).at(0,0,-16),6.5,18,10,1,shut=True);bolt(f'compscrew{j}',Fr(g.o,g.x,-g.y).at(0,0,2),8,5,False,'boltzinc',0,10)
 for j,(y,c) in enumerate(((-538,66),(-470,66),(-538,-38),(-470,-38))):
  if lod<3 or j in(0,3):disc(f'complug{j}','castalu',(-252,y,c),[(0,0),(10,0),(11,1.5),(11,98),(0,98)],(1,0,0),14 if lod<1 else 8);box(f'compweb{j}','castalu',(-206,y,c-(14 if c>0 else -4)),56,13,14 if c>0 else 12,3,n=1,upto=1)
  bolt(f'compbolt{j}',Fr((-252,y,c),(0,-1,0),(0,0,1)),10,8,True,'boltzinc',0)
 if lod<3:box('compport','castalu',(-212,-466,62),44,40,26,5,edge=2,upto=2)
 for j,e in enumerate((-11,11) if lod<2 else ()):disc(f'compneck{j}','brightsteel',(-212+e,-466,88),[(8.5,-2),(8.5,3),(6,4),(6,16),(0,16)],(0,0,1),10,upto=1)
 pulley('acpulley',x,z,58,-576,26,24);g=FW_(x,-602,z)

 disc('compcoil','plasticdark',f.o,[(50,-1),(55,0),(55,14),(48,15)],f.z,30,upto=2,tol=.8)
 disc('clutch','plugsteel',g.o,[(48,-3),(48,3),(45,4.5),(20,4.5),(17,8),(0,8)],g.z,28,tol=(.8,.8,.5,.4)[lod])
 for j in range(3 if lod<1 else 0):a=j*2*pi/3+.5;disc(f'clutchfoot{j}','rubber',g(33*cos(a),33*sin(a),4.),[(9,-1),(9,2.5),(7,3.5),(0,3.5)],g.z,12,upto=0,share='clutchfoot')
 bolt('acpulley_n',g.at(0,0,8),10,6,True,'boltzinc',0)
def starter():
 "After starter1-2.png: pale cast nose with ribs running to the bearing at its tip, two bolt ears, black motor with a grey end cap and two long screws, bright solenoid with a black cap and two copper studs, braided strap down to the motor."
 f=FW_(-192,-14,-34);s_=FW_(-206,-60,22);tl=(.7,.8,.8,.6)[lod]
 disc('starternose','castalu',f.o,[(0,-30),(7,-30),(9,-28),(9,-17),(15,-13),(27,6),(33,14),(38,30),(38,62),(40,64),(40,68),(0,68)] if lod<3 else [(0,-26),(10,-16),(28,6),(40,30),(40,66),(0,66)],f.z,24,tol=tl)
 for j in range(7 if lod<1 else 0):
  a=-.4+j*pi/3.5;u=f.x*cos(a)+f.y*sin(a);w=np.cross(f.z,u);q=np.array([(14,-12),(26,6),(32,14),(36,26),(39,26),(37,10),(30,2),(16,-16)],float);X=lambda e:np.array([f.o+u*r+f.z*c+w*e for r,c in q])
  with part(f'starterrib{j}',0,share='starterrib'):poly('a','castalu',X(1.6),q);poly('b','castalu',X(-1.6)[::-1],q[::-1]);sheet('e','castalu',np.array([np.r_[X(-1.6),X(-1.6)[:1]],np.r_[X(1.6),X(1.6)[:1]]]),M0,.2,'u',1.,(2,9),rows=(0,1),cols=range(9))
 disc('starter','tankblack',f.o,[(37.5,64),(37.5,152)],f.z,26,tol=tl);disc('startercap','castalu',f.o,[(39,150),(39,162),(35,167),(12,168),(11,172),(0,172)],f.z,24,tol=tl,upto=3)
 for j,a in enumerate((.35,pi+.35) if lod<2 else ()):g=f.at(41*cos(a),41*sin(a),166);tube(f'starterrod{j}','boltzinc',[f(41*cos(a),41*sin(a),64),f(41*cos(a),41*sin(a),165)],2.6,n=6,k=2,upto=1,soft=False);lug(f'starterear2{j}','castalu',g.at(0,0,-10),7,10,10,1);bolt(f'starterlong{j}',g,8,5,False,'boltzinc',0,8)
 disc('solenoid','galv',s_.o,[(0,-8 if lod>1 else 0),(22,-8 if lod>1 else 0),(26,4),(26,74),(24,77),(0,77)],s_.z,22,tol=tl);disc('solcap','plastic',s_.o,[(0,70),(24,70),(24,90),(20,96),(0,96)],s_.z,20,upto=2,tol=.8)
 for j,(x,y) in enumerate(((-9,7),(9,-3)) if lod<2 else ()):g=s_.at(x,y,96);disc(f'solstud{j}','copper',g.o,[(3.4,-2),(3.4,13),(0,13)],g.z,8,upto=1);nut(f'solnut{j}',g(0,0,1.),g.z,13,6,'brass')
 if lod<2:tube('solstrap','copper',[s_(9,-3,104),s_(10,-14,104),s_(12,-26,96),s_(14,-36,88)],3.2,n=6,k=6,upto=1)
 # flange: round the nose, with a lobe for each bolt
 a=np.linspace(0,2*pi,(61,33,17,9)[lod])[:-1];w=.38;dd=lambda c:np.angle(np.exp(1j*(a-c)));EA=(w,w+pi,w+4.05);q=40.5+sum(22*np.exp(-(dd(c)/.27)**2) for c in EA);slab('starterflange','castalu',loopz(np.stack([q*np.cos(a),q*np.sin(a)],1)),16,f.at(0,0,14),b=1.5)
 for j,c in enumerate(EA):bolt(f'starterbolt{j}',f.at(51*cos(c),51*sin(c),30),10,8,True,'boltzinc',0)
 tube('startwire','cablered',[s_(-9,7,104),s_(-14,14,112),s_(-10,18,150),s_(8,24,200),s_(16,60,250)],7,n=6,k=10,upto=2)
def oilcap(f):
 "After oil_filler_cap0.png: thick round cap with a wing on either side: two shallow bites leave four corners to grip."
 t=lambda a,b,n:np.linspace(a,b,n);k=_n(9,5,3);W=[]
 for s in(0,pi):W+=[(39*cos(v+s),39*sin(v+s)) for v in t(-.92,.92,k)]+[(34*cos(v+s),34*sin(v+s)) for v in t(1.10,pi-1.10,_n(5,3,2))]
 q=loopz(np.array(W));solid('oilcap','capblack',f,[(q*.96,-1),(q,1),(q,13),(q*.975,15.5),(q*.93,17)] if lod<2 else [(q,-1),(q*.96,17)],3,tol=(.3,.6,1.,1.4)[lod],dens=1.6);disc('oilcapneck','capblack',f.o,[(20,-24),(20,1)],f.z,16 if lod<3 else 8,upto=3)
def enginemount(s,n):
 """After engine_mount0-1.png (3W1Z-6038-BA, about 1.2 mm a pixel): long plate flat on the frame with two rivets and the stud pointing down through it, rubber between it and the pressed box with its round dent;
 against the block a tab on top with one bolt between two rivets, a broad leg in front with two bolts, a curved arm behind with one."""
 X=s*216;Z=-104;k=4 if lod<1 else 2;U=(0,s*1.,0);g=Fr((s*169,-322,0),U,(0,0,1));S=lambda P:rounded(P,[9]*len(P),k)[::1]
 box(f'mountplate{n}','castiron',(s*(160 if lod<2 else 166),-326,-10),18 if lod<2 else 44,196,124,6,edge=2,n=2 if lod<3 else 1)
 slab(f'mountside{n}','frame',rounded([(-24,-65),(24,-65),(28,-40),(28,40),(24,65),(-24,65),(-28,40),(-28,-40)],[18,18,20,20,18,18,20,20],k),6,Fr((X,-322,Z),(1,0,0),(0,1,0)),b=1.5)
 for j,e in enumerate((-52,52)):disc(f'mountrivet{n}{j}','frame',(X,-322+e,Z+6),[(9,-1),(9,2),(6,4),(0,4)],(0,0,1),12,upto=1)
 box(f'mountrubber{n}','rubber',(X,-322,Z+13),54,88,40,8,edge=0,n=2 if lod<2 else 1,upto=3)
 # pressed box: rounded edges, dent on the outer side, bead at the foot
 q=rounded([(-46,-40),(46,-40),(46,48),(-46,48)],[13]*4,k+1);h=Fr((X,-322,-46),U,(0,0,1));solid(f'mountshell{n}','frame',h,[(q,-47),(q,18),(q*.965,27),(q*.88,31)] if lod<2 else [(q,-47),(q*.93,30)],3,tol=(.4,.8,1.4,2)[lod])
 if lod<2:w=ring(46,28,9,3);solid(f'mountdent{n}','frame',h.at(0,6,30),[(w,-1),(w*.92,3.5),(w*.8,4.5)],1);box(f'mountbead{n}','frame',h(0,-36,30),92,9,7,3,x=h.x,y=h.y,n=1,upto=1)
 def flat(nm,P,r,up=2):
  P=np.array(P,float)*[s,1];P=P if (P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]).sum()>0 else P[::-1];slab(nm,'frame',rounded(P,[r]*len(P),k),6,g,b=1.2,upto=up)
 flat(f'mounttab{n}',[(-44,-4),(44,-4),(44,38),(-44,38)],9);flat(f'mountfoot{n}',[(-40,-90),(-40,-30),(-60,40),(-102,40),(-102,-62),(-86,-70)],8,3);flat(f'mountarm{n}',[(40,-70),(54,-66),(66,-8),(92,26),(84,48),(62,44),(40,4)],8,3)
 for j,(a,b) in enumerate(((0,24),(-84,24),(-84,-44),(74,32))):bolt(f'mountfootbolt{n}{j}',g.at(a*s,b,6),13,9,True,'boltzinc',0,16)
 for j,e in enumerate((-28,28) if lod<2 else ()):disc(f'mountrivet{n}{j+2}','frame',g(e,24,6),[(8,-1),(8,2),(5,3.6),(0,3.6)],g.z,12,upto=1)
 disc(f'mountstud{n}','boltzinc',(X,-322,Z),[(0,-8),(6,-8),(6,9.5),(13,9.5),(13,12.5),(6,12.5),(6,44),(5,46),(0,46)],(0,0,-1),12,upto=2);nut(f'mountnut{n}',(X,-322,Z-12),(0,0,-1),18,11,'boltzinc',deep=0) if lod<2 else None
def timingcover():
 """After the front photos (parts/timing.jpg second picture, single/timing_cover0-2.png): one shallow V-shaped shell standing on a lower rim, round bolt bosses in the rim, a deep notch for the water pump, webs from the seal to the corners, seat for the crank sensor below."""
 q=[(118,-60),(150,-30),(150,40),(224,118),(236,150),(226,204),(290,268),(262,318),(196,336),(150,292),(108,196),(70,118),(40,98)];Q=np.array(q+[(-a,b) for a,b in q[::-1]],float);Q=rounded(Q,[26,26,26,26,26,40,40,40,40,26,26,26,18,18,26,26,26,40,40,40,40,26,26,26,26,26],3 if lod<1 else 2);f=Fr((0,-484,0),(1,0,0),(0,0,1))
 Q=Q if (Q[:-1,0]*Q[1:,1]-Q[1:,0]*Q[:-1,1]).sum()>0 else Q[::-1];i=lambda d:inset(Q,d)
 R=[(Q,0),(Q,11),(i(12),11.5),(i(14),36),(i(18),40)] if lod<1 else [(Q,0),(Q,11),(i(12),11.5),(i(15),40)] if lod<2 else [(Q,0),(i(12),40)]
 lofted('timing','castalu',[f(q_[:,0],q_[:,1],0*q_[:,0]+c) for q_,c in R],None,(.4,.8,1.2,2)[lod],None if 0 else ((len(R),40),(len(R),24),(2,16),(2,10))[lod],1.)
 if lod>1:return
 P=i(8);s_=np.r_[0,np.linalg.norm(np.diff(P,axis=0),axis=1).cumsum()];N=18
 for j,t in enumerate((np.arange(N)+.5)/N*s_[-1]):
  x,z=np.interp(t,s_,P[:,0]),np.interp(t,s_,P[:,1])
  lug(f'tlug{j}','castalu',f.at(x,z,0),10,30,8,1,lead=-8);bolt(f'tbolt{j}',f.at(x,z,30),13,8,False,'boltzinc',0,14)
 for s,n in((1,0),(-1,1)):
  for k,(a,b) in enumerate((((40,36),(104,104)),((52,-6),(116,-26)),((96,150),(170,248)))):
   a=A(s*a[0],-524,a[1]);b=A(s*b[0],-524,b[1]);u=unit(b-a);box(f'tweb{n}{k}','castalu',(a+b)/2+A(0,1.5,0),float(np.linalg.norm(b-a)),5,9,1.5,x=u,y=np.cross((0,-1,0),u),n=1,upto=1)
PANY=[-235,-231,-200,-177,-141,-91,-83,-40,-22,-4,8,20,36,120,195,219,231,235];PAND=[6,14,32,42,64,66,73,74,78,96,122,138,146,150,150,142,122,7]
PANZ=lambda y:-np.interp(y,PANY,PAND)
def oilpan():
 "After oil_pan0-1.png and the side photo in parts/oilpan.jpg: black pressing with a sloping front, a shallow middle and the deep sump behind, on a flange with a tab for every bolt."
 K=(range(18),(0,1,3,4,6,8,10,12,14,16,17),(0,1,4,6,8,11,13,16,17),(0,1,4,8,11,13,16,17))[lod];R=[]
 n=(3,2,1,1)[lod]
 for i in K:
  y,D_=PANY[i],PAND[i];w=128-(6 if i in(0,17) else 0);q=rounded([(-w,-3),(w,-3),(w-11-8*min(1,D_/140),-D_),(-w+11+8*min(1,D_/140),-D_)],[.1,.1]+[min(22,D_*.42)]*2,n);R.append(np.stack([q[:,0],0*q[:,0]+y-249,q[:,1]-58],1))
 R=np.array(R);a,b,c,d=n+1,2*n+2,2*n+3,3*n+4;mid=R[:,b];run=np.concatenate([[0],np.linalg.norm(np.diff(mid[:,1:],axis=0),axis=1).cumsum()]);fl=lambda P,k:np.stack([P[...,1] if k else np.broadcast_to(run[:,None],P.shape[:2]),P[...,k]],-1)
 with part('pan'): # walls and floor each keep their own flat piece of the picture, whatever the depth
  for nm,I,k in(('r',range(a,b+1),2),('f',(b,c),0),('l',range(c,d+1),2),('o',(d,a),0)):P=R[:,list(I)];sheet(nm,'panblack',P,M0,.1,'u',1.,(len(K),len(I)),flat=fl(P,k),rows=range(len(K)),cols=range(len(I)))
  for nm,e in(('a',0),('b',-1)):P=R[e][a:d+1];poly(nm,'panblack',P,P[:,[0,2]])
 slab('panflange','panblack',ring(284 if lod<2 else 292,468 if lod<2 else 476,18,3 if lod<2 else 1),6,Fr((0,-249,-64),(1,0,0),(0,1,0)),b=1,upto=3)
def pandetail(L):
 if lod<2:
  l=inset(np.asarray(L,float),1.5);p=path(l,17,False)[:-1]
  for j,(a,b) in enumerate(p):disc(f'pantab{j}','panblack',(a,b-249,-64),[(0,0),(9.5,0),(9.5,5.5),(0,5.5)],(0,0,1),8,upto=1,share='pantab')
 "Oil pan: the pressed ridge across the shallow part, the step before the sump, the dent beside the drain plug, a tab under every bolt."
 for j,(y,w,t) in enumerate(((-250,186,13),(-330,186,13)) if lod<2 else ()):
  z=-58+PANZ(y+249);box(f'panrib{j}','panblack',(0,y,z-.5),w,t,9,4,edge=2,n=2 if lod<1 else 1,upto=1)
def enginesensors():
 """After crankshaft_position_sensor0, camshaft_position_sensor0, oil_pressure_switch0: crank sensor beside the damper on the timing cover, cam sensor on the front of the driver's head. Each a round stem in its hole, one ear with a bolt, a flat plug housing at an angle."""
 for n,o,x in(('cranksensor',(-112,-524,-14),(-.6,0,-.8)),('camsensor',(222,-524,214),(.8,0,-.6))):
  f=Fr(A(*o),x,np.cross((0,-1,0),x));disc(n,'plastic',f.o,[(11.5,-2),(11.5,10),(9,13),(0,13)],f.z,14,upto=2)
  if lod<2:slab(n+'ear','plastic',rounded([(0,-9),(17,-9),(27,-5),(27,5),(17,9),(0,9)],[1,4,5,5,4,1],2),6,f.at(0,0,-.5),b=.8,upto=1);bolt(n+'bolt',f.at(19,0,5.5),8,5,True,'boltzinc',0);g=f.at(-3,0,9,pi);box(n+'plug','plastic',g(14,0,6),34,15,13,2,x=unit(g.x+g.z*.45),y=g.y,n=1,upto=1)
def flexplate():
 "After flywheel0.png (4W7Z-6375-AA): pressed plate with a raised ring round the hub, ten round holes, six bolts on a 68 mm circle, toothed ring gear on the rim."
 Y0=(-2,-2,-4,-4)[lod];f=Fr((0,Y0,0),(1,0,0),(0,0,-1)) # c = back
 if lod>1:return disc('flexplate','flexplate',f.o,[(0,30),(48,30),(56,12),(178,12),(178,2),(0,-5)] if lod<3 else [(0,12),(178,12),(178,-5),(0,-5)],(0,1,0),64,tol=(1.1,.75,.3,.17)[lod])
 a=np.linspace(0,2*pi,(49,25)[lod]);c=np.stack([np.cos(a),np.sin(a)],1);H=[]
 for r,q,A_ in((130,6.5,(.3,1.35,2.4,3.44,4.49,5.54)),(112,4.5,(.85,2.9,4.0,6.0)))*(lod<1):
  for v in A_:h=np.linspace(0,2*pi,9);H.append(np.stack([r*cos(v)+q*np.cos(h),r*sin(v)+q*np.sin(h)],1))
 with part('flexplate'):
  z=lambda k,h:f(c[:,0]*k,c[:,1]*k,0*a+h);o=c*150;i=c*98
  poly('p','flexplate',z(150,12)[:-1],o[:-1],[(z(98,12)[:-1][::-1],i[:-1][::-1])]+[(f(h[:-1,0],h[:-1,1],12),h[:-1]) for h in H],M0,'u',.9)
  sheet('i','flexplate',np.array([z(98,12),z(92,17),z(62,17),z(56,24),z(50,30),z(0,30)]),M0,.2,'u',.9,(6,8),rows=range(6),cols=range(len(a)),even=True)
  sheet('o','flexplate',np.array([z(178,-2),z(178,12.5),z(171,14),z(169,12.4),z(150,12)]),M0,.2,'u',.9,(5,8),rows=range(5),cols=range(len(a)),even=True)
  poly('b','flexplate',z(178,-2)[:-1][::-1],c[:-1][::-1]*178,[],M0,'u',.4)
def tensioner():
 """After tensioner.png (.7 mm a pixel): cast drum with a star of ribs in its dark dial, three ears bolted to the timing cover, a flat tapered arm down to the pulley's shaft. The arm runs behind the pulley."""
 H=A(-70,-526,204);f=FW_(*H);k=4 if lod<1 else 2;d=A(-52,-92);l=float(np.linalg.norm(d));u=d/l;w=A(-u[1],u[0])
 disc('tensionhub','castalu',f.o,[(0,-3),(39,-3),(39,24),(43,26),(43,35),(40,37),(31,37),(30,33),(0,33)] if lod<2 else [(0,-3),(42,-3),(42,36),(0,36)],f.z,28,upto=3,tol=(.8,.7,.7,.6)[lod])
 if lod<2:
  disc('tensiondial','plasticdark',f.o,[(30.4,30),(30.4,34.4),(0,34.4)],f.z,20,upto=1);disc('tensionaxle','castalu',f.o,[(8,33),(8,38),(6.5,39.5),(0,39.5)],f.z,12,upto=1)
  for j in range(6 if lod<1 else 0):a=j*pi/3;v=f.x*cos(a)+f.y*sin(a);box(f'tensionstar{j}','plasticdark',f.o+v*18+f.z*36,20,4,4,1,x=v,y=np.cross(f.z,v),n=1,upto=0)
 for j,a in enumerate((.35,2.3,3.7)):
  c=A(cos(a),sin(a))*53;slab(f'tensionear{j}','castalu',rounded([(-32,-15) if lod<2 else (-40,-15),(8,-13),(13,0),(8,13),(-32,15) if lod<2 else (-40,15)],[1,9,8,9,1],k),12,f.at(c[0]*(1-.12*(lod>0)),c[1]*(1-.12*(lod>0)),-2+2.5*(lod>0),a),b=1.5,upto=2);bolt(f'tensionbolt{j}',f.at(c[0],c[1],10),10,8,True,'boltzinc',0,20)
 a1=np.linspace(.42*pi,1.58*pi,(9,5,4,4)[lod]);a2=np.linspace(-.42*pi,.42*pi,(7,4,3,3)[lod]);P=[u*(cos(t)*41)+w*sin(t)*41 for t in a1]+[u*(l+cos(t)*19)+w*sin(t)*19 for t in a2];P=np.array(P);P=P if (P[:,0]*np.roll(P[:,1],-1)-np.roll(P[:,0],-1)*P[:,1]).sum()>0 else P[::-1]
 if lod<3:slab('tensionarm','castalu',loopz(P),11,f.at(0,0,37-11+11.5),b=2 if lod<1 else 0,upto=2)
 disc('tensionpost','castalu',f(d[0],d[1],0),[(13,40),(13,51),(0,51)],f.z,14,upto=1)
def blockside():
 "After engineblock.png and engineside.png: row of side bolts low on the block, their pads, three sealing discs and two raised pads on each head above the exhaust."
 if lod>1:return
 for s,n in((1,0),(-1,1)):
  for j in range(5):g=Fr((s*152.5,-430+j*92,-34),(0,s*1.,0),(0,0,1));lug(f'sidepad{n}{j}','blockiron',g,11,6,10,1);bolt(f'sidebolt{n}{j}',g.at(0,0,6),13,8,True,'boltzinc',0,20)
  z=B(s,0,1,0)-B(s,0,0,0)
  for j,a in enumerate((-372,-260,-148) if lod<1 else ()):disc(f'headdisc{n}{j}','plugsteel',B(s,a,86,310),[(12,-4),(12,1.5),(10,1.5),(9,-.5),(0,-.5)],z,16,upto=0)
  for j,a in enumerate((-62,-452)):g=Fr(B(s,a,90,300),B(s,1,0,0)-B(s,0,0,0),B(s,0,0,1)-B(s,0,0,0));g=g if g.z@z>0 else Fr(g.o,-g.x,g.y);slab(f'headpad{n}{j}','headalu',ring(32,38,6,2),5,g,b=1,upto=1)

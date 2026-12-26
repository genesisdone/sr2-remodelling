"""Second pass over what the belt drives, each part after close photos of the right year: the 200 A police alternator with its bracket and heat shield, idler pulley, steering pump, compressor details.
Loaded after engineparts.py and replaces its first versions."""
def arc_(r,a0,a1,n):t=np.linspace(a0,a1,n);return [(r*cos(q),r*sin(q)) for q in t]
def ccw(q):q=np.array(q,float);return q if (q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1]).sum()>0 else q[::-1]
def strip(name,kind,f,a,rows,w,deep,twist=0.,share=None,mat=None):
 "Fin that follows a turned shape: rows = (r,c) along its crest, w wide, its sides running `deep` into the shape below."
 P=np.array(rows,float);t_=unitrows(np.gradient(P,axis=0));nr=np.stack([-t_[:,1],t_[:,0]],1);nr=nr*(1 if nr[len(P)//2,0]>0 else -1);G=[]
 for i,((r,c),q) in enumerate(zip(P,nr)):
  b=a+twist*(r-P[0,0]);u=f.x*cos(b)+f.y*sin(b);v=np.cross(f.z,u);G.append([f.o+u*(r-deep*q[0]*k)+f.z*(c-deep*q[1]*k)+v*(e*w/2) for e,k in((-1,1),(-1,0),(1,0),(1,1))])
 G=np.array(G);n_=np.cross(G[1,2]-G[1,1],G[1,1]-G[0,1]);m_=G[1,1]-G[1,0]
 if n_@m_<0:G=G[:,::-1]
 with part(name,1,share=share):
  sheet('r',kind,G,mat or M0,.2,'u',1.,(len(P),4),rows=range(len(P)),cols=range(4))
def screwx(name,f,r=5.5,h=4.):
 "Pan head screw with a real cross recess."
 if lod<1:
  k=r*.62;e=r*.17;X=[(k,-e),(k,e),(e,e),(e,k),(-e,k),(-e,e),(-k,e),(-k,-e),(-e,-e),(-e,-k),(e,-k),(e,-e)];a=np.linspace(0,2*pi,15);slab(name,'boltzinc',np.stack([r*np.cos(a),r*np.sin(a)],1),h,f,b=.9,holes=[np.array(X+X[:1])],upto=1)
 else:a=np.linspace(0,2*pi,9 if lod<2 else 6);slab(name,'boltzinc',np.stack([r*np.cos(a),r*np.sin(a)],1),h,f,b=0,upto=1)
def alternator():
 """After alternator200_front, _side, _back, _plug, _ears (4W7Z-10346-AA, the 190/200 A police alternator of 2004-2010): six-groove pulley with a smooth lip and a splined seat for its tool; flat face ring on four spokes over a dark fan, slanted slats
 round the shoulder; bare laminated core between the shells with four long screws; rear shell with slots all round, close-set fins running over its edge on one half, smooth regulator field with a grille on the other, black boot with a threaded post on top.
 Two blocks above for the bracket, two open hooks below that hang on long bolts in front of the engine block."""
 f=FW_(0,-616,332);b=Fr(f(0,0,-100),-f.x,f.y);D_=np.deg2rad
 # pulley
 G=[];[G.extend([(31,2.2+3.5*j),(28.4,3.5+3.5*j),(28.4,4.2+3.5*j),(31,5.4+3.5*j)]) for j in range(6)]
 disc('altpulley','brightsteel',f.o,[(0,-5),(22,-5),(24,-2),(31,-1.4),*G,(31,24),(31,31.4),(29.6,32.6),(25.5,32.6),(24.6,31),(24.6,27),(15.6,26.4),(15.6,28.4),(10.4,28.4),(9.2,27),(9.2,18),(0,18)],f.z,40,tol=(.35,.7,.7,.4)[lod])
 if lod<1:slab('altspline','plugsteel',np.array([((9.1 if j%2 else 7.4)*cos(j*pi/10),(9.1 if j%2 else 7.4)*sin(j*pi/10)) for j in range(21)]),1.2,f.at(0,0,18),b=0,upto=0) if 0 else None;disc('altbearing','sealring',f.at(0,0,0).o,[(15.4,26.2),(24.4,26.2),(24.4,27.8),(15.4,27.8)][::1]+[(15.4,26.2)],f.z,28,upto=1) if 0 else None
 if lod>2: # farthest away: front as one cap, the rear shell and its end wall the same as near by, so each keeps its own picture
  disc('alternator','altcase',f.o,[(0,-102),(69.4,-102),(72,-99),(72,-26),(66,-13),(53,-5.5),(0,-5.5)],f.z,28,tol=.9);disc('altshell','altcase',b.o,[(0,2),(69.5,2),(69.5,25),(67.4,29.4),(64,30.4),(0,30.4)],b.z,28,tol=.9)
  c=np.linspace(0,2*pi,9);slab('altrear','altcase',64*np.stack([np.cos(c),np.sin(c)],1),3.4,b.at(0,0,31),b=0,tol=.3)
 else:
  # front shell: ring, spokes with a hole each, thin vanes, dark fan behind, slanted slats round the shoulder, lobes with their screws
  with part('alternator',2):turn('p','altcase',[(40,-14),(54,-14),(54,-7),(52.6,-5.5),(41,-5.5),(40,-6.5),(40,-14)] if lod<2 else [(40,-14),(54,-14),(53.4,-5.5),(40,-5.5),(40,-14)],f,48,tol=(.35,.8,.8,1)[lod])
  disc('altdark','plasticdark',f.o,[(0,-34),(68.5,-34),(68.5,-27),(66,-20),(61,-15.8),(52,-13.8),(20,-13),(0,-12.4)] if lod<2 else [(0,-34),(68,-34),(68,-26),(61,-15.5),(20,-13),(0,-12)],f.z,32,upto=1,tol=.8)
  for j in range(4):
   a=j*pi/2;u=f.x*cos(a)+f.y*sin(a);r_=Fr(f.o,u,np.cross(f.z,u));h=np.linspace(0,2*pi,(13,9,7)[lod])
   slab(f'altspoke{j}','altcase',np.array([(21,-7.5),(42,-7.5),(42,7.5),(21,7.5),(21,-7.5)],float),7.5,r_.at(0,0,-13.2),b=.9 if lod<1 else 0,holes=[np.stack([32+3.8*np.cos(h),3.8*np.sin(h)],1)] if lod<2 else [],upto=1,share='altspoke')
   L=rounded([(50,-8.5),(66,-8.5),(77,-7),(77,7),(66,8.5),(50,8.5)],[1,3,6,6,3,1],3 if lod<1 else 1);solid(f'altlobe{j}','altcase',r_.at(0,0,-34),[(L,0),(L,22),(L*[.985,.94],26.5)] if lod<1 else [(L,0),(L,26)],1,share='altlobe');screwx(f'altlong{j}',r_.at(69.5,0,-7.6 if lod<1 else -8.2))
   for k in range(3):
    c=a+pi/2*(k+1)/4;v=f.x*cos(c)+f.y*sin(c);box(f'altvane{j}{k}','altcase',f(32*cos(c),32*sin(c),-13.4),19,2.2,4.6,.4,x=v,y=np.cross(f.z,v),n=1,upto=1,low=False)
   for k in range(6):strip(f'altfin{j}{k}','altcase',f,a+.24+.158*k+.05,[(53,-7.2),(60,-9.4),(66,-13.6),(70.4,-19.4),(72,-27),(72,-31)] if lod<1 else [(53,-7.2),(66,-13.6),(72,-27),(72,-31)] if lod<2 else [(53,-7.2),(68,-15.6),(72,-31)],4.4,(5,5,6)[lod],-.011,'altfin')
  with part('altband',2):turn('p','altcase',[(66,-35.2),(72.6,-35.2),(72.6,-27.5),(66,-27.5),(66,-35.2)],f,48,tol=(.45,.9,1.,1)[lod])
  # laminated core with its ridges, the long screws beside it
  a=np.linspace(0,2*pi,(97,29,15)[lod]);r=66+(.9*np.where((np.arange(97)//2)%2,1,-1) if lod<1 else 0);slab('altcore','lamina',np.stack([r*np.cos(a),r*np.sin(a)],1),40,f.at(0,0,-75),b=0,upto=2,tol=.02 if lod<1 else .6)
  for j in range(4):c=j*pi/2;tube(f'altrod{j}','plugsteel',[f(69.4*cos(c),69.4*sin(c),-35),f(69.4*cos(c),69.4*sin(c),-73)],2.7,n=8,k=2,upto=1,soft=False)
  # rear shell: band, slots with the winding behind, wall, end plate with windows
  with part('altrearband',2):turn('p','altcase',[(66,-28),(72.6,-28),(72.6,-20),(66,-20),(66,-28)],b,48,tol=(.45,.9,1.,1)[lod])
  disc('altwind','wound',b.o,[(0,-26),(64.5,-26),(64.5,3),(0,3)],b.z,28,upto=1,tol=.8)
  disc('altshell','altcase',b.o,[(0,2),(69.5,2),(69.5,25),(67.4,29.4),(64,30.4),(0,30.4)] if lod<2 else [(0,2),(69.5,2),(69.5,26),(64,30.4),(0,30.4)],b.z,40,upto=2,tol=(.5,.9,.9,1)[lod])
  sec=lambda m,w,r0,r1,n0=3,n1=5:loopz(rounded(ccw([(r0*cos(q),r0*sin(q)) for q in np.linspace(m-w,m+w,n0)]+[(r1*cos(q),r1*sin(q)) for q in np.linspace(m+w,m-w,n1)]),[1.6]+[0]*(n0-2)+[1.6]*2+[0]*(n1-2)+[1.6],2 if lod<1 else 1)[:-1]) if 0 else np.array([(r0*cos(q),r0*sin(q)) for q in np.linspace(m-w,m+w,n0)]+[(r1*cos(q),r1*sin(q)) for q in np.linspace(m+w,m-w,n1)]+[(r0*cos(m-w),r0*sin(m-w))])
  W=[sec(D_(m),.155,36,52) for m in(122,148,172,231,250,270,292,314)] if lod<2 else [];S_=[sec(D_(22.5+45*j),.27,25,30) for j in range(8)] if lod<1 else [sec(D_(22.5+45*j),.27,24.6,30.4,2,2) for j in range(8)] if lod<2 else []
  c=np.linspace(0,2*pi,(49,25,15)[lod]);disc('altpit','plasticdark',b.o,[(0,29),(56,29),(56,32),(0,32)],b.z,20,upto=1);slab('altrear','altcase',64*np.stack([np.cos(c),np.sin(c)],1),4 if lod<2 else 3.4,b.at(0,0,30.6 if lod<2 else 31),b=.8 if lod<1 else 0,holes=W+S_,upto=2,tol=(.1,.6,.8)[lod])
  for j,m in enumerate(np.linspace(112,304,27)):strip(f'altrib{j}','altcase',b,D_(m),[(72.4,-21),(72.4,24),(71,29.6),(66,34.4),(60,36.6),(54.4,36.7),(52.8,34.2)] if lod<1 else [(72.4,-21),(72.2,25),(66,34.6),(54.5,36.7),(52.6,34)] if lod<2 else [(72.4,-21),(71.8,27),(56,36.6),(52,34)],3.2,(5,5,6)[lod],0,'altrib')
  for j,m in enumerate(np.linspace(-49,105,18)):strip(f'altbar{j}','altcase',b,D_(m),[(72.4,-21),(72.4,1),(69,4.2)] if lod<2 or j%2 else [(72.4,-21),(72.4,2.6)],3.6,6,0,'altbar')
  # smooth field with the grille of the regulator, screw seats
  A_=arc_(67.5,D_(-52),D_(108),(20,9,5)[lod])+arc_(33,D_(108),D_(-52),(9,5,3)[lod]);A_=np.array(A_+A_[:1]);g=b.at(45,10,34.4,.16);Q=np.array([(-6.5,-17.5),(6.5,-17.5),(6.5,17.5),(-6.5,17.5),(-6.5,-17.5)]);d=b.at(45,10,0,.16);H_=(np.array([d(*q,0) for q in Q])-b.o)@np.stack([b.x,b.y],1)
  slab('altreg','altcase',A_,4.4,b.at(0,0,34),b=1. if lod<1 else 0,holes=[H_] if lod<2 else [],upto=2,tol=(.2,.7,.9)[lod]);
  with part('altregwall',2):pass
  box('altregpit','plasticdark',g(0,0,-.2),13.6,35.6,.8,.5,x=g.x,y=g.y,n=1,upto=1,low=False)
  for j in range(10):box(f'altgrille{j}','brightsteel',g(0,-15.3+3.4*j,.2 if lod<2 else 1.4),12.8,1.7,3.6,.3,x=g.x,y=g.y,n=1,upto=1,low=False)
  for j,(x,y) in enumerate(((-46,-40),(50,-40),(36,38))):lug(f'altseat{j}','altcase',b.at(x,y,30),9.2,10.4,14 if lod<2 else 4,1,shut=True);screwx(f'altseatscrew{j}',b.at(x,y,40.3),4.6,3)
  for j in range(4):c=j*pi/2;lug(f'altback{j}','altcase',b.at(69*cos(c),69*sin(c),-29),8.4,30,12,1,shut=True,lead=0)
  # plug seat, open to the top
  g=Fr(b(13,40,40),b.x,-b.z if 0 else np.cross(b.y,b.x));g=Fr(b(13,38,30.5),b.x,np.cross(b.y,b.x));socket('altplug','plasticdark',g,27,20,31,4,14);
  if 1:box('altplugkey','plasticdark',g(0,0,17),15,5,10,1,x=g.x,y=g.y,n=1,upto=0);[tube(f'altpin{j}','brass',[g(e,5.4,16.5),g(e,5.4,25)],.9 if lod<1 else 1.2,n=(5,4,3)[lod],k=2,upto=2,soft=False) for j,e in enumerate((-6,0,6))]
 # black boot over the battery post: cap, square arm, cup, threaded stud
 p=b.at(-22,54,31);disc('altboot','rubber',p.o,[(0,-3),(16.4,-3),(16.4,18),(15,20.6),(0,21)] if lod<3 else [(0,-3),(16.4,-3),(16.4,20),(0,20)],p.z,20,upto=3,tol=(.6,.8,.8,.4)[lod]);box('altspout','rubber',p(0,6,10.5) ,23,18,24 if lod<3 else 38,5,x=p.x,y=-p.z,n=2 if lod<2 else 1)
 if lod<3:disc('altcup','rubber',p(0,28,10.5),[(0,-2),(11,-2),(11,3),(14.6,6),(14.6,9),(13,10.5),(13,17),(15,19),(15,22),(0,22)] if lod<2 else [(0,-2),(11,-2),(14.6,7),(14.6,22),(0,22)],p.y,18,upto=2,tol=.7);tube('altpost','boltzinc',[p(0,48,10.5),p(0,64,10.5)],4.1,n=8,k=2,upto=2,soft=False)
 # blocks for the bracket, hooks for the long bolts, the web between them
 for s,n in((1,0),(-1,1)):
  L=ccw([(s*x,y) for x,y in((54,55),(79,55),(79,31),(73,9),(66,-6),(60,8),(52,30))]);slab(f'altear{n}','altcase',rounded(L,[2,3,5,8,5,4,8] if (L[0]==(s*54,55)).all() else [8,4,5,8,5,3,2],3 if lod<1 else 1),40,f.at(0,0,-64),b=1.5 if lod<2 else 0,tol=(.2,.8,.8,1.)[lod])
  h=np.linspace(0,pi,(9,7,3,3)[lod]);L=ccw([(s*x,y) for x,y in[(22,-62),(30,-70),(34.6,-80),(35.6,-90.5),(41.2,-90.5)]+[(47-5.9*cos(q),-78+5.9*sin(q)) for q in h]+[(52.8,-90.5),(58.4,-90.5),(59.4,-79),(56.4,-66),(56,-44),(44,-50)]]);slab(f'altfoot{n}','altcase',loopz(L),18,f.at(0,0,-42),b=1. if lod<1 else 0,tol=(.12,.6,.6,.6)[lod])
  bolt(f'altbolt{n}',f.at(s*47,-78,-24),13,8,True,'boltzinc',0,1.);disc(f'altshank{n}','plugsteel',f(s*47,-78,-24),[(0,-20),(5,-20),(5,-.4),(9.2,-.4),(9.2,.4),(0,.4)],f.z,12,upto=2)
 if lod<3:slab('altarch','altcase',loopz(np.array([(46*cos(a),-5.5+68.5*sin(a)) if 0 else (68.5*cos(a),-5.5+68.5*sin(a)) for a in np.linspace(-pi/2-.76,-pi/2+.76,(15,7,5)[lod])]+[(47,-50),(-47,-50)])),12.7,f.at(0,0,-36),b=1 if lod<1 else 0,tol=(.3,.8,.8)[lod],upto=2)
def altbracket():
 "After alternator_plate.png (hole spacing 135 and 114 mm) and enginebay_front.jpg: two flat arms with a finger each lie on the blocks of the alternator, two bolts go down into the posts of the water pipe, behind them the pressed heat shield rises over the first inlet pipes."
 z=387.2;f=Fr((0,0,z),(1,0,0),(0,1,0));H=lambda x,y,r:np.stack([x+r*np.cos(np.linspace(0,2*pi,13)),y+r*np.sin(np.linspace(0,2*pi,13))],1)
 for s,n in((1,0),(-1,1)):
  L=ccw([(s*x,y) for x,y in((63.5,-603),(70.5,-603),(71.5,-577),(82,-566),(82,-556),(73,-546),(70,-520),(70,-452),(42,-452),(44,-470),(56,-484),(57,-540),(54,-556),(56,-570),(63,-577))]);slab(f'altarm{n}','bracketblack',rounded(L,[3 if lod<1 else 1.5]*len(L),2 if lod<1 else 1),2.6 if lod<2 else 5,f if lod<2 else f.at(0,0,-.6),b=.5 if lod<1 else 0,holes=[H(s*63,-503,3.6),H(s*63,-523,3.6)] if lod<1 else [],tol=(.15,.7,.8,1.)[lod])
  bolt(f'altearbolt{n}',Fr((s*67.5,-561,z+2.6),(1,0,0),(0,1,0)),13,8,True,'boltyellow',0,18);bolt(f'altpostbolt{n}',Fr((s*56,-459,z+2.6),(1,0,0),(0,1,0)),10,7,True,'boltyellow',0,18)
 P=np.array([(-456,z+1.3),(-449,z+4),(-444,z+14),(-436,z+29),(-420,z+39),(-400,z+40),(-384,z+32),(-377,z+20)]);S=np.array([(0,y,q) for y,q in P])
 with part('altshield'):along('r','bracketblack',ring(120,2.4 if lod<2 else 4,.9 if lod<1 else .3,1),path(S,17),(1,0,0),True,least=((14,4),(8,4),(5,4),(4,4))[lod],tol=(.25,.8,1.,1.)[lod])
 if lod<3:
  for s,n in((1,0),(-1,1)):box(f'altshieldrib{n}','bracketblack',(s*36,-411,z+39.4),5,30,3.2,1.5,edge=.8,n=1,upto=1)
def idler():
 "After idlerpulley.png and enginebay_front.jpg: black moulded wheel with a rolled rim, a sunk ring, a raised ring, red seal round the bright bearing ring, one bolt."
 f=FW_(-156,-616,226)
 disc('idler','plastic',f.o,[(0,0),(37,0),(37,23),(36,24.4),(34.4,24),(33.6,21.6),(26.6,20.6),(25.4,22.8),(21.6,22.8),(20,19),(15.6,17.4),(14.4,17.4),(0,17.4)],f.z,48,tol=(.35,.8,.6,.3)[lod])
 if lod<3:disc('idlerseal','sealred',f.o,[(14.2,16.8),(14.2,18.6),(0,18.6)] if lod<1 else [(15.4,16.8),(15.4,19.6),(0,19.6)] if lod<2 else [(15.4,24.2),(15.4,24.6),(0,25.4)],f.z,20,upto=1);disc('idlerrace','brightsteel',f.o,[(11.4,17),(11.4,20),(10.8,20.6),(0,20.6)] if lod<1 else [(10.6,17),(10.6,20.8),(10.4,21),(0,21)] if lod<2 else [(10.6,25.4),(10.6,25.8),(10.4,26),(0,27)],f.z,20,upto=1)
 bolt('idler_n',f.at(0,0,20.4 if lod<3 else 19.6),13,8,True,'boltyellow',0)
def steeringpump():
 """After power_steering_pump0-1.png (3W1Z-3A674, .38 mm a unit): black cast body round the pump, sunk round cover with its key boss behind, two pairs of split barrels for the bolts that go sideways into the engine, valve housing across the outer side,
 tall six-sided fitting with the ridged hose neck pointing up. Drawn with the photo's up side facing away from the engine."""
 f=Fr(A(212,-530,18),(0,0,1),(1,0,0)) # c = back
 disc('steershaft','plugsteel',(212,-616,18),[(20,4),(20,10),(12,12),(12,34)],(0,1,0),16,upto=2)
 Q=rounded([(-27.9,-22.4),(0,-35.4),(27.9,-22.4),(37.6,14),(38,50),(8,50),(-8,33),(-26,24),(-35.4,5)],[33,33,33,5,6,6,8,12,10],5 if lod<1 else 3 if lod<2 else 1);solid('steerpump','blackcast',f,[(Q*.6,-66),(Q*.66,-62),(Q*.97,-57),(Q,-54),(Q,-9),(Q*.97,-6)] if lod<2 else [(Q*.6,-66),(Q,-56),(Q,-6)],3,tol=(.35,.8,1.2,1.6)[lod])
 if lod<3:
  with part('steerrim',2):turn('p','blackcast',[(27.4,-10),(33,-10),(33,-1),(32,0),(28.4,0),(27.4,-1),(27.4,-10)] if lod<2 else [(27.4,-10),(33,-10),(33,0),(27.4,0),(27.4,-10)],f,36,tol=(.4,.8,.9)[lod])
  disc('steercover','blackcast',f.o,[(0,-8),(27,-8),(27,-4.6),(25.4,-3.8),(23,-4.6),(0,-4.6)] if lod<2 else [(0,-8),(27,-8),(27,-4.4),(0,-4.4)],f.z,28,upto=2,tol=.6);slab('steerkey','blackcast',rounded([(-11,-7),(6,-10),(12,0),(6,10),(-11,7)],[2]*5,2 if lod<1 else 1),3.4,f.at(0,0,-5),b=.8 if lod<1 else 0,upto=1)
  disc('steerplug','blackcast',f(22,38,-7),[(0,0),(9.4,0),(9.4,2.6),(8,3.6),(5,3.6),(4.6,1.6),(0,1.6)] if lod<2 else [(0,0),(9.4,0),(9.4,3),(0,3)],f.z,18,upto=1)
 # valve housing across, its two end plugs
 disc('steervalve','blackcast',f(-24,41,-34),[(0,0),(9.5,0),(9.5,5),(14,6),(14,52),(12,54),(12,57),(9,58),(9,62),(0,62)],f.x,20,tol=(.5,.8,1.,.6)[lod])
 for j,(x,y,c) in enumerate(((-39,0,-20),((49,49,44,42)[lod],-14,-20),(-39,0,-50),((49,49,44,42)[lod],-14,-50))):
  g=Fr(f(x,y-27 if x<0 else y-22,c),f.x,np.cross(f.y,f.x));l=54 if x<0 else 45
  disc(f'steerbarrel{j}','blackcast',g.o,[(0,-9),(10,-9),(10,l*.42),(9,l*.46),(9,l*.54),(10,l*.58),(10,l-1),(9,l),(0,l)] if lod<1 else [(0,-9),(10,-9),(10,l),(0,l)],g.z,14,tol=(.5,.8,.8,.6)[lod],upto=3)
  if x>0:box(f'steerweb{j}','blackcast',(200,g.o[1],44),28,12,19,2,x=(1,0,0),y=(0,1,0),edge=1 if lod<1 else 0,n=1,low=True)
  bolt(f'steerbolt{j}',g.at(0,0,l),13,8,True,'boltzinc',0,16)
  if j<2:box(f'steerfoot{j}','castalu',(183,-566,f(min(x,41.5),y,c)[2]),24,70,24,4,x=(0,0,1),y=(0,1,0),edge=1 if lod<1 else 0,n=2 if lod<1 else 1)
 g=Fr(f(26,48,-34),f.x,np.cross(f.y,f.x));bolt('steernut',g,21,43,False,'blackcast',0,10,True)
 tube('steerneck','blackcast',[f(22,46,-34),f(34,70,-34),f(66,79,-34)],9.5,n=5,k=3,upto=3) if lod>2 else disc('steerneck','blackcast',f(35,78,-34),[(0,-8),(8.4,-8),(8.4,12),(10,14),(10,17),(8.6,19),(8.6,27),(10,29),(10,31),(8,33),(5.6,33),(5.6,27),(0,27)] if lod<2 else [(0,-20),(9,-20),(9.6,32),(0,32)],f.x,18,upto=2,tol=(.4,.7,.7,.5)[lod])
def compressorextra():
 "What a_c_compressor2.png shows besides the barrel: squared joint flange with corner bosses, rim at the rear cover, side rib along the barrel, wire plug of the clutch coil."
 f=Fr(A(-227,-616,14),(-1,0,0),(0,0,1));f=Fr(f.o,(1,0,0),(0,0,1)) if 0 else f
 L=ring(103,103,30,6 if lod<1 else 2 if lod<2 else 1);slab('compflange','castalu',L,13,f.at(0,0,37),b=1.4 if lod<1 else 0,tol=(.25,.8,.9,1.)[lod])
 with part('compband',2):turn('p','castalu',[(47,146),(53.6,146),(54.6,147.4),(54.6,157),(53.4,158.6),(47,158.6),(47,146)] if lod<2 else [(47,146),(54.4,146),(54.4,158),(47,158),(47,146)],f,36,tol=(.4,.8,.9,1.)[lod])
 if lod<3:
  for j,a in enumerate((2.6,3.7)):u=f.x*cos(a)+f.y*sin(a);box(f'comprib{j}','castalu',f(48*cos(a),48*sin(a),98),94,10,6.4,2,x=f.z,y=np.cross(u,f.z),edge=.8 if lod<1 else 0,n=1,upto=2)
  a=-.9;u=f.x*cos(a)+f.y*sin(a);g=Fr(f(50*cos(a),50*sin(a),9),np.cross(u,f.z),f.z);g=g if g.z@u>0 else Fr(g.o,-g.x,g.y);box('compcoilplug','plasticdark',g(0,0,-4),17,13,22,2.5,x=g.x,y=g.y,edge=1 if lod<1 else 0,n=1,upto=2)

"""V8 engine, four-speed automatic gearbox and drive shaft: three swappable assemblies. Origin = middle of the crankshaft in the joint face between engine and gearbox; front -y, driver's side +x, up +z.
Read from: 2003-07 parts drawings (page 7 of the file: engine covers, timing cover, crank pulley, oil pan, gearbox pan, mounts, air cleaner; page 2: belt, pulleys, water pump; page 8: manifolds, alternator; page 9: starter)
and photos w2_15, w2_16, w2_17 of a used police car's engine bay. Cylinder spacing 100 mm, deck 227 mm, banks at 90 degrees."""
exec((D/'../../carlib.py').read_text(encoding='utf8'))
S2=sqrt2=2**-.5
exec((D/'../../enginetop.py').read_text(encoding='utf8'))
exec((D/'../../engineparts.py').read_text(encoding='utf8'))
exec((D/'../../beltparts.py').read_text(encoding='utf8'))
exec((D/'../../intakeparts.py').read_text(encoding='utf8'))
PULLEYNUT=dict(crankpulley=18,idler=13,tensioner=13,acpulley=10) # head widths, see fasteners.py
def bank(s,y=0.,c=0.):
 "Frame on one cylinder bank: a runs back along the engine, c climbs the cylinder axis, b points outward (exhaust side)."
 u=A(s*S2,0,S2);o=A(0,y,0)+u*c;return Fr(o,(0,-s*1.,0),(s*S2,0,-S2))
def B(s,a,b,c):f=bank(s);return f(-s*np.asarray(a,float),b,c)
def bf(s,a,b,c):f=bank(s);return Fr(f(-s*a,b,c),f.x,f.y)
def extr(name,kind,L,y0,y1,e=3.,dens=1.,tol=1.,mat=None,upto=3):
 "Section L (x, z) carried from y0 to y1 with softened ends."
 L=np.asarray(L,float);I=inset(L,e);r=lambda q,y:np.stack([q[:,0],0*q[:,0]+y,q[:,1]],1)
 lofted(name,kind,[r(I,y0),r(L,y0+e),r(L,y1-e),r(I,y1)] if lod<(1 if len(L)<12 else 2) else [r(L,y0),r(L,y1)],mat,tol,(4 if lod<(1 if len(L)<12 else 2) else 2,6),dens,upto)
def pulley(name,x,z,r,y,w=24.,hub=22.,kind='pulley',grooves=False,spokes=0,plain=False):
 "Solid, or an open wheel: grooved rim, hub, and arms with gaps between them (crank and steering pump, from the photos)."
 f=Fr((x,y,z),(1,0,0),(0,0,1)) # c = -y (forward)
 if spokes and lod==3:disc(name,kind,f.o,[(0,-6),(hub,-6),(hub,0),(r,0),(r,w),(0,w)],(0,-1,0),24,tol=.2)
 elif spokes:
  with part(name):turn('p',kind,[(r-13,0),(r,0),(r,w),(r-10,w),(r-13,w-3),(r-13,0)],f,48,tol=(.9,.5,.3,.2)[lod])
  with part(name+'_hub'):turn('p',kind,[(hub,-6),(hub,w-4),(hub-3,w),(0,w)],f,24,tol=.9)
  for j in range(spokes):
    a=.5+2*pi*j/spokes;d=A(cos(a),0,sin(a));n=A(-sin(a),0,cos(a))
    with part(f'{name}_arm{j}'):plate('p',kind,np.array([(hub-2,-hub*.62),(r-11,-hub*.42),(r-11,hub*.42),(hub-2,hub*.62),(hub-2,-hub*.62)][::-1],float)*[1,1],8 if lod<2 else 11,Fr(f.o+A(0,-w*.3,0),d,-n) if 0 else Fr(f.o+A(0,-w*.3,0),d,n),b=1.5)
 else:
  with part(name):turn('p',kind,[(0,-6),(hub,-6),(hub,0),(r,0),(r,w),(r-6,w),(hub+2,w-5),(0,w-5)] if plain else [(0,-6),(hub,-6),(hub,0),(r,0),(r,w),(r-6,w),(r-9,w-9),(hub+3,w-9),(hub,w),(0,w)],f,48,tol=(1.,.9,1. if name=='acpulley' else .6,.22)[lod])
 if name not in('waterpulley','steerpulley','acpulley'):bolt(name+'_n',f.at(0,0,w-5*plain),PULLEYNUT.get(name,13),9,True,'boltzinc',0)
def engine():
 # block: V with skirts, cast ribs, bell flange, side plugs
 h=[(152,-58),(154,8),(176,66),(214,107),(210,112),(110,212),(104,214),(44,136)];L=np.array(h+[(-a,b) for a,b in h[::-1]]);extr('block','blockiron',loopz(L),-484,-14,4,tol=1.2)
 q=[(152,-58),(196,-60),(200,20),(212,86),(170,150),(112,206),(60,226)];Q=np.array(q+[(-a,b) for a,b in q[::-1]]);F0=rounded(Q,[12]*len(Q),3);extr('blockflange','blockiron',F0,-16,0,2,tol=(1,1,.5,.4)[lod])
 flexplate()
 for j in range(6 if lod<3 else 0):a=j*pi/3;bolt(f'flexbolt{j}',Fr((34*cos(a),16.4,34*sin(a)),(1,0,0),(0,0,-1)),13,7,False,'boltzinc',0,8,True)
 # what carries the alternator (intake_bare.jpg): a beam across the front of the block between the banks, with two long bosses the lower bolts screw into
 extr('valleywall','blockiron',rounded([(-50,94),(50,94),(104,196),(100,208),(-100,208),(-104,196)],[14,14,10,5,5,10],4 if lod<1 else 2),-482,-462,1.5,tol=.5);extr('altbeam','blockiron',loopz([(-64,200),(64,200),(64,262),(34,262),(30,252),(-30,252),(-34,262),(-64,262)]),-498,-466,2.,tol=1.)
 for s,n in((1,0),(-1,1)):lug(f'altboss{n}','blockiron',FW_(s*47,-497,254),12,76.6,16 if lod<2 else 7,3,lead=8 if lod<3 else 20,shut=True)
 for s,n in((1,0),(-1,1)):
  for j in range(5):extr(f'webb{n}{j}','blockiron',loopz([(s*150,-18),(s*163,-12),(s*184,62),(s*152,44)][::s]),*((-476,-464),(-377,-365),(-277,-265),(-177,-165),(-77,-65))[j],0.,upto=1) # engineblock_left.png: a rib at every wall between two cylinders
  for j in range(3 if lod<3 else 0):disc(f'plug{n}{j}','plugsteel',(s*165,-321+j*100,37),[(22,-6),(21.5,2),(19,.4),(0,.4)],unit(A(s*58,0,-22)),16,upto=1) # one per cylinder, 100 mm apart
 # heads, covers with their bolts, coils, filler
  # the intake face lies flat under the whole gasket of the manifold; four ports are sunk into it, open when the manifold is off
  u_=np.array([-.268,.963]);c0=np.array([-75.,52.]);top_,bot=c0+31*u_,c0-31*u_;K=[(-84,0),(88,0),(88,96),(98,100),(98,106),(-60,106),tuple(top_),tuple(bot)];H=rounded(K,[2,2,6,3,2,8,.01,.01],3 if lod<1 else 1)[:-1];H=H[np.linalg.norm(H-np.roll(H,1,0),axis=1)>.05]
  a_=int(np.linalg.norm(H-top_,axis=1).argmin());b_=int(np.linalg.norm(H-bot,axis=1).argmin());H=np.roll(H,-b_,0);a_=(a_-b_)%len(H);H=H[:a_+1] if a_>1 else np.concatenate([H[1:],H[:1]]);ff=np.linalg.norm(H[0]-bot)<9;H[0],H[-1]=(bot,top_) if ff else (top_,bot);fr2=lambda y,q:bf(s,y,0,227)(q[:,0]*0,q[:,0],q[:,1]);R=np.array([fr2(y,H) for y in(-478,-16)])
  with part(f'head{n}'):
   _,k=sheet('w','headalu',R,M0,(.3,1,1,1)[lod],'u',1.,((2,24),(2,8),(2,8),(2,7))[lod],even=True)
   for nm,q in(('a',R[0]),('b',R[1])):poly(nm,'headalu',q[k],H[k],dens=.8)
   P_=lambda y,q,d:np.array([bf(s,yy,0,227)(np.array([0.]),*[np.array([v]) for v in c0+u_*qq+np.array([.963,.268])*d])[0] for yy,qq in zip(y,q)]);w=np.array([(-478,-31),(-16,-31),(-16,31),(-478,31)],float);HO=[]
   for j in range(4 if lod<2 else 0):
    g=ring(41,35,(15,11)[lod],(3,1)[lod])*[s,1];g=np.concatenate([g[1:-1],g[1:2]]) if lod else g;y0=RUN(s,j);sheet(f'port{j}','pipemouth',np.array([P_(y0+g[:,0]*e,g[:,1]*e,d) for e,d in((1,0.),(.86,28.))]),M0,.3,'u',1.,(2,8),rows=range(2),cols=range(len(g)),even=True)
    poly(f'portfloor{j}','pipemouth',P_(y0+g[:-1,0]*.86,g[:-1,1]*.86,28.),g[:-1]*.86);HO.append((P_(y0+g[:-1,0],g[:-1,1],0.),np.stack([y0+g[:-1,0],g[:-1,1]],1)))
   poly('face','headalu',P_(w[:,0],w[:,1],0.),w,HO)
  cover(s,n)
 # timing cover: V outline, raised chain cases, bolts, seal, water neck
 timingcover();enginesensors();blockside()
 if lod<3:disc('pumpseat','blockiron',(10,-484,177),[(0,-4),(62,-4),(62,58),(54,66),(0,66)],(0,-1,0),20,upto=2) # the block reaches forward under the water pump
 disc('seal','rubber',(0,-597.5,0),[(50,-2),(50,8.4),(46,11.8),(36.4,9),(34,4),(0,4)],(0,-1,0),28,tol=(1,.8,.7,1)[lod],upto=2)
 # crankcase breather
 g=bf(1,-252,15,420);disc('grommet','rubber',g.o,[(17.5,-3),(17.5,3),(15,5),(0,5)],g.z,20,upto=2);disc('breather','blackcomp',g.o,[(13,4),(13,9),(9,11),(9,15),(0,16)],g.z,14,upto=2);d=unit(A(0,-1,.06));d=g.x*d[0]+g.y*d[1]+g.z*d[2];disc('breatherarm','blackcomp',g(0,16,11.6),[(0,-1),(3.4,0),(6,2.6),(6.8,6),(6.8,35),(0,35)] if lod<2 else [(5,0),(6.8,6),(6.8,35),(0,35)],d,12 if lod<1 else 8,upto=2,tol=.4);disc('breatherlip','blackcomp',g(0,16,11.6)+d*34,[(7.4,0),(7.4,3),(5.6,9),(4.4,9),(4.1,5),(0,5)] if lod<2 else [(7.2,0),(5.6,9),(0,9)],d,12 if lod<1 else 8,upto=2,tol=.4)
 if lod<3:
  disc('breathermouth','pipemouth',g(0,16,11.6)+d*(39.4 if lod<2 else 43.2),[(0,-1),(4.4,-1),(4.4,.3),(0,.3)],d,10,upto=2)
  for i,(w,h) in enumerate(((10.2,12.6),(14.2,8.6))):
   for e in(-1,1):t=np.linspace(-1.12,1.12,7 if lod<1 else 4);tube(f'breatherrib{i}{e}','blackcomp',[g(e*(4+(w-4)*cos(q/1.12*1.35)),-1+13*sin(q),h-1.6*(q/1.12)**2) for q in t],1.2 if lod<2 else 1.5,n=4 if lod<2 else 3,k=len(t),upto=2,soft=False,tol=.25 if lod<1 else .9)
 f=bf(1,-368,15,420);oilcap(Fr(f.o+f.z*21,f.x,f.y))
 b_=lambda a,b,c:B(1,a,b,c);h=b_(-243,120,360);tube('diptube','plugsteel',[(150,-262,-30),(183.5,-262,24),b_(-246,91,190),b_(-245,94,262),b_(-244,104,306),h],5,n=6,k=14,right=(0,1,0)) # stands outside the cover, between two branches of the manifold (engineside_left.png)
 w=b_(-243,126,380);tube('diphandle','capyellow',[h,h*.5+w*.5,w+A(0,-5.6,4),w+A(0,0,9.5),w+A(0,5.6,4),h*.45+w*.55],3.,n=6,k=16,right=(1,0,0),least=(2,4),lean=.5)
 if lod<3:slab('dipclip','galv',rounded([(-8,-14),(8,-14),(8,14),(-8,14)],[3]*4,2),2,Fr(b_(-246,97,292),(0,1,0),unit(b_(0,0,1)-b_(0,0,0))),b=0,upto=1);box('dipcliparm','galv',b_(-246,82,280),12,2,21,.5,x=(0,1,0),y=unit(b_(0,0,1)-b_(0,0,0)),n=1,upto=1)
 # oil pan: shallow front, deep sump behind, drain plug, bolts
 L=ring(269,528,20,3);f=Fr((0,-284,-58))
 oilpan()
 ring_bolts('panbolt',Fr((0,-284,-64),(1,0,0),(0,-1,0)),L*[1,-1],16,10,6,z=.6,inn=1.5,deep=4. if lod<2 else 12.);disc('drainseal','rubber',(106.7,-112,-150),[(13,-16 if lod>1 else -4),(13,3),(0,3)],(1,0,0),20,upto=2);nut('drainplug',A(109.7,-112,-150),(1,0,0),16,9,'boltzinc',True)
 pandetail(L)
def fittings():
 "What is bolted to the block: exhaust, mounts, crank damper, filter, starter."
 for s,n in((1,0),(-1,1)):
  with group('Exhaust'):ironmanifold(s,n)
  with group('Mounts'):enginemount(s,n)
 crankdamper()
 # thermostat neck, water crossover, filler, oil filter, dipstick
 disc('oilfilter','filter',(161,-483,-20),[(0,0),(36,0),(38,4),(38,84),(33,94),(14,97),(0,97)],(.66,-.3,-.69),24,dens=1.4);box('filterbase','castalu',(134,-460,-24),76,76,60,14,edge=4);tube('filterpipe','castalu',[(150,-440,24),(186,-430,40),(232,-440,52),(268,-470,50)],20,n=12,k=7);oilswitch()
 # starter on the passenger side
 with group('Starter'):starter()
TP=(-151.5,141.5,38,-1) # the tensioner's pulley on its arm
def beltdrive():
 "Everything the belt turns, each accessory a part of its own, all in the plane y = -590."
 Y=-616;P=[(0,0,83.5,1),(200,30,71.5,1),(0,332,30.5,1),(-174,246,38,1),(-232,-16,50,1),TP,(10,177,67,-1)] # places off enginefront.png by the published sizes of damper, steering pulley and idler; the compressor, hidden there, where the belt of 2304 mm (Gates K060908) closes; the 2000-2009 run (00fsmbeltroute): ribs on crank, steering pump, alternator, idler and compressor, back on tensioner and water pump
 with group('Belt'):
  idler()
  l=wrap(P,(.13,.24,.52,.62)[lod])
  with part('belt'):along('b','belt',np.array([(-10.5,-2.3),(10.5,-2.3),(10.5,2.3),(-10.5,2.3),(-10.5,-2.3)]),np.array([(a,Y-13,b) for a,b in l]),(0,1,0),False,least=(len(l),5),tol=.95,dens=.9)
  tensioner();disc('idlerpost','castalu',(-174,-566,246),[(0,0),(24,0),(18,30),(14,48.2),(0,48.2)],(0,-1,0),12)
 with group('WaterPump'):waterpulley();waterpump()
 with group('Alternator'):alternator();altbracket()
 with group('SteeringPump'):pulley('steerpulley',200,30,71.5,Y,24,20,spokes=5);steeringpump()
 with group('Compressor'):compressor();compressorextra()
def intake():
 "Everything that comes off with the intake manifold: runners, throttle side, fuel rails, injectors, water crossover, wiring."
 for s,n in((1,0),(-1,1)):
  # fuel rail and injectors
  fuelrail(s,n)
  for j in range(4):
   a=RUN(s,j);d=unit(A(-s*.06,0,-1));o=A(s*142,a,328)
   disc(f'injector{n}{j}','plasticmatt',o,[(0,13),(5.7,13),(5.7,23),(6.6,24),(6.6,49),(7.9,50),(7.9,55),(6.1,56),(6.1,68),(0,68)] if lod<2 else [(0,13),(6.4,13),(7.2,68),(0,68)],d,12 if lod<2 else 5,upto=2,share='injector',tol=1.8);e=unit(A(s*.77,0,0)-d*.64);box(f'injplug{n}{j}','plasticmatt',o+d*40+e*3,11,13,17,2,x=np.cross((0,1,0),e),y=A(0,1,0),n=1,upto=1) # shop_5w7z9f593aa_2 (2005 on): slim black body with a clip collar low down, bright steel end, the plug seat leans up out of it
   if lod<3:box(f'injsocket{n}{j}','plasticgrey',o+d*43+e*17,16,19,17,2,x=np.cross((0,1,0),e),y=A(0,1,0),n=1,upto=1);tube(f'injwire{n}{j}','cableblack',[o+d*43+e*33,o+d*43+e*42+A(0,5,0),(s*180,a+14,322)],3.2,n=6,k=6,upto=1,lean=2.)
   # the two banks' runners lie side by side over the top, half a step apart
   # intake runner: black plastic tube from the far side of the plenum, over the top, into the head
   p=[(-s*84,a,268),(-s*80,a,322),(-s*44,a,366),(s*18,a,384),(s*72,a,362),(s*102,a,318),(s*116,a,284),(s*136,a,257)];
   with part(f'runner{n}{j}'):along('r','plasticmatt',circle(23.5*(1,1.03,1.07,1.07)[lod],n=18 if lod<1 else 12),lean_path(p,20,lean=.5),(0,1,0),True,least=((16,18),(11,12),(5,6),(5,6))[lod],tol=(.48,.6,1.7,1.4)[lod])
   if j<3:slab(f'runweb{n}{j}','plasticmatt',np.array([(0,0),(56,0),(56,14),(40,18),(16,18),(0,14),(0,0)],float),6,Fr((s*80,a+21.5,330),(0,1,0),(-s*.45,0,1)),b=1,upto=1)
 # scalloped foot of the manifold: a collar at every port, five long bolts a side with brass-lined bosses between them, injector sockets above (intake_runners.png)
 for s,n in((1,0),(-1,1)):
  c_=unit(B(s,0,-.963,-.268)-B(s,0,0,0))
  for j in range(5 if lod<3 else 0):
   g=Fr(A(s*133,min(max(RUN(s,j)-50-s*12,-452),-28),258),(0,1,0),np.cross((0,0,1),(0,1,0)));lug(f'runlug{n}{j}','plasticmatt',g,10,40,12 if lod<2 else 5,1,lead=16,shut=True);bolt(f'runbolt{n}{j}',g.at(0,0,40),10,8,True,'boltyellow',0)
  for j in range(4 if lod<3 else 0):o=A(s*142,RUN(s,j),262);disc(f'injcup{n}{j}','plasticmatt',o,[(0,-14),(16,-14),(16,4),(13,8),(0,8)],(0,0,1),14 if lod<1 else 10 if lod<2 else 5,upto=1)
 # plenum between the banks with its lumps, flange plates on the heads, the raised mouth for the throttle casting
 q=ring(190,410,25,4);f=Fr((0,-246,0));lofted('plenum','plasticmatt',[f(q[:,0]*a,q[:,1]*b,z) for a,b,z in((.8,.96,196),(1,1,230),(1,1,329),(.92,.963,339))],None,1.,(4,8))
 for s,n in((1,0),(-1,1)):c_=unit(B(s,0,-.963,-.268)-B(s,0,0,0));slab(f'port{n}','plasticmatt',ring(448,58,12,3),12,Fr(B(s,-243,-75,279),(0,s*1.,0),np.cross(c_,(0,s*1.,0))),b=2,tol=(1.,1.,.35,.5)[lod])
 crossover();pressuresensor();manifoldribs()
 intakehead()
 # wiring: looms with a branch to every coil
 for s,n in((1,0),(-1,1)):
  harness(s,n);tube(f'loom{n}','loom',[(0,-26,352),(s*60,-24,352),(s*126,-26,346)]+([(192,-30,331),(237,-60,310),(243,-120,309),(243,-300,309),(243,-424,309)] if s>0 else [(-168,-60,334),(-171,-190,330),(-172,-300,330),(-171,-400,330),(-171,-424,332)]),(13.5 if s>0 else 12),n=8,k=18,right=(0,0,1) if 0 else (0,.2,1))
 for s,n in((1,0),(-1,1)):box(f'loomplug{n}','plastic',(238,-433,297) if s>0 else (-171,-440,316),26 if s>0 else 30,36,28 if s>0 else 32,5,edge=2,n=2)
 box('mainplug','plasticgrey',(0,-26,330),66,34,46,6,edge=2.5)
 tube('railhose','rubber',[(142,-48,335),(136,-14,348),(90,-6,366),(-90,-6,366),(-138,-30,348),(-142,-100,335)],7,n=6,k=13,least=(2,5))
def model():
 n=CFG['name']
 if n=='V8Drive':return beltdrive()
 with group('Intake' if n=='V8Intake' else 'Engine'):
  if n=='V8Intake':intake()
  else:
   engine()
   with on('Fittings'):fittings()

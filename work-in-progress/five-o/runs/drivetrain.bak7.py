"""V8 engine, four-speed automatic gearbox and drive shaft: three swappable assemblies. Origin = middle of the crankshaft in the joint face between engine and gearbox; front -y, driver's side +x, up +z.
Read from: 2003-07 parts drawings (page 7 of the file: engine covers, timing cover, crank pulley, oil pan, gearbox pan, mounts, air cleaner; page 2: belt, pulleys, water pump; page 8: manifolds, alternator; page 9: starter)
and photos w2_15, w2_16, w2_17 of a used police car's engine bay. Cylinder spacing 100 mm, deck 227 mm, banks at 90 degrees."""
exec((D/'../../carlib.py').read_text(encoding='utf8'))
S2=sqrt2=2**-.5
exec((D/'../../enginetop.py').read_text(encoding='utf8'))
exec((D/'../../engineparts.py').read_text(encoding='utf8'))
PULLEYNUT=dict(crankpulley=18,idler=13,tensioner=13,altpulley=24,acpulley=10) # head widths, see fasteners.py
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
  with part(name):turn('p',kind,[(0,-6),(hub,-6),(hub,0),(r,0),(r,w),(r-6,w),(hub+2,w-5),(0,w-5)] if plain else [(0,-6),(hub,-6),(hub,0),(r,0),(r,w),(r-6,w),(r-9,w-9),(hub+3,w-9),(hub,w),(0,w)],f,48,tol=(1.,.9,.6,.22)[lod])
 if name not in('waterpulley','steerpulley','acpulley'):bolt(name+'_n',f.at(0,0,w-5*plain),PULLEYNUT.get(name,13),9,True,'boltzinc',0)
def engine():
 # block: V with skirts, cast ribs, bell flange, side plugs
 h=[(152,-58),(154,8),(176,66),(214,107),(210,112),(110,212),(104,214),(44,136)];L=np.array(h+[(-a,b) for a,b in h[::-1]]);extr('block','blockiron',loopz(L),-484,-14,4,tol=1.2)
 q=[(152,-58),(196,-60),(200,20),(212,86),(170,150),(112,206),(60,226)];Q=np.array(q+[(-a,b) for a,b in q[::-1]]);F0=rounded(Q,[12]*len(Q),3);extr('blockflange','blockiron',F0,-16,0,2,tol=(1,1,.5,.4)[lod])
 flexplate()
 for j in range(6 if lod<3 else 0):a=j*pi/3;bolt(f'flexbolt{j}',Fr((34*cos(a),28,34*sin(a)),(1,0,0),(0,0,-1)),13,7,False,'boltzinc',0,8,True)
 for s,n in((1,0),(-1,1)):
  for j in range(5):extr(f'webb{n}{j}','blockiron',loopz([(s*150,-18),(s*163,-12),(s*184,62),(s*152,44)][::s]),*((-476,-464),(-377,-365),(-277,-265),(-177,-165),(-77,-65))[j],0.,upto=1) # engineblock_left.png: a rib at every wall between two cylinders
  for j in range(3 if lod<3 else 0):disc(f'plug{n}{j}','plugsteel',(s*165,-321+j*100,37),[(0,-6),(22,-6),(22,1.6),(20,2),(19,.4),(0,.4)],unit(A(s*58,0,-22)),20,upto=1) # one per cylinder, 100 mm apart
 # heads, covers with their bolts, coils, filler
  H=rounded([(-84,0),(88,0),(88,84),(70,106),(-66,106),(-80,70),(-70,34)],[2,2,14,14,14,14,14],6 if lod<1 else 1);R=[bf(s,y,0,227)(H[:,0]*0,H[:,0],H[:,1]) for y in(-478,-16)];lofted(f'head{n}','headalu',R,None,(.3,1,1,1)[lod],((2,24),(2,8),(2,8),(2,7))[lod],1.)
  # intake ports, open when the manifold is off
  for j in range(4 if lod<3 else 0):c_=unit(B(s,0,-.963,-.268)-B(s,0,0,0));slab(f'headport{n}{j}','pipemouth',ring(44,38,16,3 if lod<1 else 2),1.2,Fr(B(s,-414+j*106+s*26,-75,279),(0,s*1.,0),np.cross(c_,(0,s*1.,0))),b=0,upto=1)
  cover(s,n)
 # timing cover: V outline, raised chain cases, bolts, seal, water neck
 timingcover();enginesensors();blockside()
 disc('seal','rubber',(0,-524,0),[(50,-2),(50,7),(49.2,9.4),(47.4,11.2),(45,12),(42,11.8),(39,10.9),(36.4,9),(34.8,6.6),(34,4),(0,4)],(0,-1,0),36,tol=(1,.8,.7,1)[lod],upto=2)
 # crankcase breather
 g=bf(1,-214,9,404);disc('grommet','rubber',g.o,[(17.5,-3),(17.5,3),(15,5),(0,5)],g.z,20,upto=2);disc('breather','blackcomp',g.o,[(13,4),(13,9),(9,11),(9,15),(0,16)],g.z,14,upto=2);tube('breatherarm','blackcomp',[g(0,0,12),g(-2,-9,13),g(-5,-26,13)],6.5,n=9,k=5,upto=2)
 f=bf(1,-309,9,404);oilcap(Fr(f.o+f.z*19,f.x,f.y))
 b_=lambda a,b,c:B(1,a,b,c);h=b_(-250,103,366);tube('diptube','plugsteel',[(150,-262,-30),(183.5,-262,24),b_(-260,91,190),b_(-260,94,240),b_(-257,97,300),h],5,n=6,k=14,right=(0,1,0)) # stands outside the cover, between two branches of the manifold (engineside_left.png)
 w=b_(-250,103,380);tube('diphandle','capyellow',[h,h*.5+w*.5,w+A(0,-5.6,4),w+A(0,0,9.5),w+A(0,5.6,4),h*.45+w*.55],3.,n=6,k=16,right=(1,0,0),least=(2,4),lean=.5)
 if lod<3:slab('dipclip','galv',rounded([(-8,-14),(8,-14),(8,14),(-8,14)],[3]*4,2),2,Fr(b_(-257,90,300),(0,1,0),unit(b_(0,0,1)-b_(0,0,0))),b=0,upto=1);box('dipcliparm','galv',b_(-257,70,290),12,2,21,.5,x=(0,1,0),y=unit(b_(0,0,1)-b_(0,0,0)),n=1,upto=1)
 # oil pan: shallow front, deep sump behind, drain plug, bolts
 L=ring(290,470,20,3);f=Fr((0,-249,-58))
 oilpan()
 ring_bolts('panbolt',Fr((0,-249,-64),(1,0,0),(0,-1,0)),L*[1,-1],16,10,6,z=.6,inn=1.5,deep=4. if lod<2 else 12.);disc('drainseal','rubber',(115.7,-112,-150),[(0,-16 if lod>1 else -4),(13,-16 if lod>1 else -4),(13,3),(0,3)],(1,0,0),20,upto=2);nut('drainplug',A(118.7,-112,-150),(1,0,0),16,9,'boltzinc',True)
 pandetail(L)
def fittings():
 "What is bolted to the block: exhaust, mounts, crank damper, filter, starter."
 for s,n in((1,0),(-1,1)):
  with group('Exhaust'):ironmanifold(s,n)
  with group('Mounts'):enginemount(s,n)
 crankdamper(82,-576)
 # thermostat neck, water crossover, filler, oil filter, dipstick
 disc('oilfilter','filter',(150,-470,-20),[(0,0),(36,0),(38,4),(38,84),(33,94),(14,97),(0,97)],(.62,-.25,-.75),24,dens=1.4);box('filterbase','castalu',(130,-456,-24),74,72,60,14,edge=4);tube('filterpipe','castalu',[(150,-440,24),(186,-430,40),(232,-440,52),(268,-470,50)],20,n=12,k=9);disc('oilsensor','brass',(150,-410,-6),[(0,0),(10,0),(10,12),(7,14),(7,34),(0,34)],(.8,.5,.2),6,upto=2)
 # starter on the passenger side
 with group('Starter'):starter()
def beltdrive():
 "Everything the belt turns, each accessory a part of its own, all in the plane y = -590."
 Y=-576;P=[(0,0,82,1),(212,18,68,1),(0,332,31,1),(-156,226,37,1),(-206,14,58,1),(-150.7,138.8,37,-1),(4,168,58,-1)] # the 2000-2009 run (00fsmbeltroute): ribs on crank, steering pump, alternator, idler and compressor, back on tensioner and water pump
 with group('Belt'):
  pulley('idler',-156,226,37,Y,24,14,'plastic',False,0,True)
  l=wrap(P,(.13,.3,.45,.62)[lod])
  with part('belt'):along('b','belt',np.array([(-10.5,-2.3),(10.5,-2.3),(10.5,2.3),(-10.5,2.3),(-10.5,-2.3)]),np.array([(a,Y-13,b) for a,b in l]),(0,1,0),False,least=(len(l),5),tol=.95,dens=.9)
  tensioner();disc('idlerpost','castalu',(-156,-526,226),[(0,0),(24,0),(18,30),(14,50),(0,50)],(0,-1,0),12)
 with group('WaterPump'):waterpulley(58,Y);waterpump()
 with group('Alternator'):pulley('altpulley',0,332,31,Y,26,13,plain=True);alternator()
 with group('SteeringPump'):pulley('steerpulley',212,18,68,Y,24,20,spokes=5);steeringpump()
 with group('Compressor'):compressor()
def intake():
 "Everything that comes off with the intake manifold: runners, throttle side, fuel rails, injectors, water crossover, wiring."
 for s,n in((1,0),(-1,1)):
  # fuel rail and injectors
  box(f'rail{n}','brightsteel',(s*142,(-229 if s>0 else -281),326),17,372,17,5,edge=2,n=2)
  for j in range(4):
   a=-414+j*106+s*26;d=unit(A(-s*.06,0,-1));o=A(s*142,a,328)
   disc(f'injector{n}{j}','injorange',o,[(7,0),(10,10),(12,26),(12,48),(8,52),(8,66),(0,66)],d,12,upto=2,share='injector',tol=1.8);box(f'injplug{n}{j}','injorange',o+d*36+A(s*13,0,0),18,17,15,2,n=1,upto=1)
   if lod<3:box(f'injsocket{n}{j}','plasticgrey',o+d*37+A(s*27,0,0),16,19,17,2,n=1,upto=1);tube(f'injwire{n}{j}','cableblack',[o+d*28+A(s*34,0,0),(s*(170 if 0 else 176),a+12,320)],3.2,n=5,k=4,upto=1)
   # the two banks' runners lie side by side over the top, half a step apart
   # intake runner: black plastic tube from the far side of the plenum, over the top, into the head
   p=[(-s*84,a,268),(-s*80,a,322),(-s*44,a,366),(s*18,a,384),(s*72,a,362),(s*102,a,318),(s*116,a,284),(s*136,a,257)];
   with part(f'runner{n}{j}'):along('r','plasticmatt',circle(23.5*(1,1.03,1.07,1.07)[lod],n=18 if lod<1 else 12),lean_path(p,20,lean=.5),(0,1,0),True,least=((16,18),(13,13),(7,6),(6,6))[lod],tol=(.3,.5,1.2,1.4)[lod])
   if j<3:slab(f'runweb{n}{j}','plasticmatt',np.array([(0,0),(56,0),(56,14),(40,18),(16,18),(0,14),(0,0)],float),6,Fr((s*80,a+24.5,330),(0,1,0),(-s*.45,0,1)),b=1,upto=1)
 # scalloped foot of the manifold: a collar at every port, five long bolts a side with brass-lined bosses between them, injector sockets above (intake_runners.png)
 for s,n in((1,0),(-1,1)):
  c_=unit(B(s,0,-.963,-.268)-B(s,0,0,0))
  for j in range(5 if lod<3 else 0):
   g=Fr(A(s*150,min(max(-467+s*26+j*106,-466 if s<0 else -434),-30),258),(0,1,0),np.cross((0,0,1),(0,1,0)));lug(f'runlug{n}{j}','plasticmatt',g,11,40,12 if lod<2 else 5,1,lead=16,shut=True);bolt(f'runbolt{n}{j}',g.at(0,0,40),10,8,True,'boltyellow',0)
  for j in range(4 if lod<3 else 0):o=A(s*142,-414+j*106+s*26,262);disc(f'injcup{n}{j}','plasticmatt',o,[(0,-14),(16,-14),(16,4),(13,8),(0,8)],(0,0,1),14 if lod<1 else 10 if lod<2 else 7,upto=1)
 # plenum between the banks with its lumps, flange plates on the heads, the raised mouth for the throttle casting
 q=ring(190,410,25,4);f=Fr((0,-246,0));lofted('plenum','plasticmatt',[f(q[:,0]*a,q[:,1]*b,z) for a,b,z in((.8,.96,196),(1,1,230),(1,1,329),(.92,.963,339))],None,1.,(4,8))
 for s,n in((1,0),(-1,1)):c_=unit(B(s,0,-.963,-.268)-B(s,0,0,0));slab(f'port{n}','plasticmatt',ring(448,58,12,3),12,Fr(B(s,-247,-75,279),(0,s*1.,0),np.cross(c_,(0,s*1.,0))),b=2,tol=(1.,1.,.35,.5)[lod])
 # cast water crossover across the front, thermostat housing on the driver's end
 with part('crossover'):along('r','castalu',ring(30,34,6,2),path([(-146,-456,262),(-126,-468,272),(-92,-484,304),(-48,-492,326),(20,-494,330),(62,-492,318),(100,-490,290),(140,-488,272)],17),(0,1,0),True,least=((6,7),(5,5),(4,4),(3,4))[lod],tol=.9)
 disc('crossend','castalu',(-146,-446,232),[(0,-2.6),(14,0),(30,0),(32,4),(32,26),(24,34),(0,36)],(0,0,1),18);disc('thermohouse','castalu',(140,-490,244),[(0,0),(29,0),(31,4),(31,66),(0,66)],(0,0,1),24);slab('thermoflange','castalu',rounded([(-26,-22),(-12,-46),(12,-46),(26,-22),(26,22),(12,46),(-12,46),(-26,22)],[14,12,12,14,14,12,12,14],8 if lod<1 else 3),10,Fr((140,-490,308)),b=1.5,tol=(1.,1.,.35,.5)[lod])
 for j,x in enumerate((-46,46)):disc(f'crosspost{j}','castalu',(x,-492,318),[(11,0),(11,38),(9.5,40),(4,40),(4,34),(0,34)],(0,0,1),14,upto=1)
 for j,(x,y,z,d) in enumerate(((-180,-446,262,(-1,.0,0)),(-146,-478,250,(0,-1,0)))):lug(f'crosslug{j}','castalu',Fr(A(x,y,z)-A(*d)*22,(0,0,1),np.cross(d,(0,0,1))),12,24,12,3,lead=8,shut=True);bolt(f'crossbolt{j}',Fr(A(x,y,z)+A(*d)*2,(0,0,1),np.cross(d,(0,0,1))),10,8,True,'boltzinc',0)
 intakehead()
 # wiring: looms with a branch to every coil
 for s,n in((1,0),(-1,1)):
  harness(s,n);tube(f'loom{n}','loom',[(0,-26,352),(s*60,-24,352),(s*126,-26,346),(s*168,-60,334),(s*171,-190,330),(s*172,-300,330),(s*171,-400,330),(s*171,-438,332)],(13.5 if s>0 else 12),n=8,k=18,right=(0,0,1) if 0 else (0,.2,1))
 for s,n in((1,0),(-1,1)):box(f'loomplug{n}','plastic',(s*171,-457,316),30,36,32,5,edge=2,n=2)
 box('mainplug','plasticgrey',(0,-26,330),66,34,46,6,edge=2.5)
 tube('railhose','rubber',[(142,-48,335),(136,-14,348),(90,-6,366),(-90,-6,366),(-138,-30,348),(-142,-100,335)],7,n=6,k=13,least=(2,5));disc('regulator','brightsteel',(-142,-458,335),[(0,0),(16,0),(18,6),(18,26),(8,34),(0,34)] if lod<2 else [(0,0),(18,2),(18,27),(9,34),(0,34)],(0,-1,.0),16)
 tube('neck','pipemouth',[(140,-490,314),(142,-494,346),(156,-516,370),(184,-552,378)],21,n=12,k=10);bolt('neckbolt0',Fr((140,-523,318)),10,8,True,'boltzinc',0);bolt('neckbolt1',Fr((140,-457,318)),10,8,True,'boltzinc',0)
def model():
 n=CFG['name']
 if n=='V8Drive':return beltdrive()
 with group('Intake' if n=='V8Intake' else 'Engine'):
  if n=='V8Intake':intake()
  else:
   engine()
   with on('Fittings'):fittings()

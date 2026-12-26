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
 # heads, covers with their bolts, coils, filler
 for s,n in((1,0),(-1,1)):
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
 disc('seal','rubber',(0,-597.5,0),[(50,-2),(50,11),(42,11),(39,4),(0,4)],(0,-1,0),28,tol=(.7,.8,.7,1)[lod],upto=2)
 # crankcase breather
 # full_breather.png (PICT8734) and camcover_top.png: 46 mm across (92 pixels where the cover bolts, one bore apart, are 200), three steps up to the round pipe that lies across it, thick open end towards the intake
 g=bf(1,-252,15,420);d=unit(-g.y+g.z*.12);disc('grommet','rubber',g.o,[(24,-3),(24,1),(22.8,2.2),(0,2.2)] if lod<2 else [(24,-3),(24,2),(0,2)],g.z,24,upto=2,tol=.8);disc('breather','blackcomp',g.o,[(21,2),(21,4),(17.5,6.4),(13.8,9),(13.6,10.6),(0,12)] if lod<1 else [(21,2),(17.4,7),(13.6,10.6),(0,12)] if lod<2 else [(21,2),(12,11),(0,12)],g.z,24,upto=2,tol=.8)
 disc('breatherarm','blackcomp',g(0,20.5,5.6),[(0,-2),(6.4,-.6),(8.4,2),(8.4,40),(0,40)] if lod<2 else [(8.4,0),(8.4,40),(0,40)],d,14,upto=2,tol=.8);disc('breatherlip','blackcomp',g(0,20.5,5.6)+d*39,[(8.4,0),(12,2.4),(11,10.6),(6.8,10.6),(6.6,3.6)] if lod<2 else [(12,0),(11,10.6),(0,10.6)],d,14,upto=2,tol=.8)
 if lod<3:disc('breathermouth','pipemouth',g(0,20.5,5.6)+d*(43.4 if lod<2 else 49.8),[(0,-1),(6.7,-1),(6.7,.3),(0,.3)],d,10,upto=2)
 f=bf(1,-368,15,420);oilcap(Fr(f.o+f.z*21,f.x,f.y))
 b_=lambda a,b,c:B(1,a,b,c);h=b_(-243,120,360);tube('diptube','plugsteel',[(150,-262,-30),(183.5,-262,24),b_(-246,91,190),b_(-245,94,262),b_(-244,104,306),h],5,n=6,k=14,right=(0,1,0)) # stands outside the cover, between two branches of the manifold (engineside_left.png)
 w=b_(-243,126,380);tube('diphandle','capyellow',[h,h*.5+w*.5,w+A(0,-5.6,4),w+A(0,0,9.5),w+A(0,5.6,4),h*.45+w*.55] if lod else [h,h*.5+w*.5,*[w+A(0,-7*sin(t),3.4-7*cos(t)) for t in np.radians([25,70,115,155,205,245,290,335])],h*.45+w*.55],2.6,n=6,k=16,right=(1,0,0),least=(2,4),lean=.5)
 if lod<3:slab('dipclip','galv',rounded([(-8,-14),(8,-14),(8,14),(-8,14)],[3]*4,2),2,Fr(b_(-246,97,292),(0,1,0),unit(b_(0,0,1)-b_(0,0,0))),b=0,upto=1);box('dipcliparm','galv',b_(-246,82,280),12,2,21,.5,x=(0,1,0),y=unit(b_(0,0,1)-b_(0,0,0)),n=1,upto=1)
def lowerend():
 """The iron block and what hangs below and behind it. Block and seal carrier are castings of castlib (cast/v8block.py, cast/v8sealplate.py), read off square-on photos of the bare police engine."""
 castpart('block','blockiron','v8block')
 for j,(s,x,y,z) in enumerate(((1,158.3,-276.6,65.4),(1,149.7,-175.8,56.9),(1,150.1,-73.1,57.5),(-1,-161.1,-95.1,68.4),(-1,-150.6,-196.6,57.8),(-1,-162.,-299.,69.1))):n=unit(A(s,0,-1));disc(f'plug{j}','plugsteel',A(x,y,z)-n*2.6,[(18.4,-1),(18.4,3.4),(17,3.4),(15.6,.8),(0,.4)] if lod<2 else [(18.4,-1),(18.4,2),(0,2)],n,24,upto=2,tol=.7)
 for j,(x,z) in enumerate(((120,118.1),(-119.4,119.4))):disc(f'rearplug{j}','plugsteel',(x,-6,z),[(18.4,-1),(18.4,3.4),(17,3.4),(15.6,.8),(0,.4)] if lod<2 else [(18.4,-1),(18.4,2),(0,2)],(0,1,0),24,upto=1,tol=.7)
 for j,(x,y,z) in enumerate(((135.2,-446.6,-40.6),(135.2,-337.2,-40.6),(135.2,-238.2,-40.6),(135.2,-141.2,-40.6),(-135.5,-25.6,-39.1),(-135.5,-136.3,-39.1),(-135.5,-237.2,-39.1),(-135.5,-336.8,-39.1),(-135.5,-445.5,-39.1))):s=np.sign(x);bolt(f'sidebolt{j}',Fr((x,y,z),(0,s,0),(0,0,1)),13,8,True,'boltzinc',0,10)
 castpart('sealplate','castalu','v8sealplate')
 for j,(x,y) in enumerate(((527,412),(636,421),(407,525),(755,545),(399,708),(748,695)) if lod<3 else ()):bolt(f'sealbolt{j}',Fr(((575-x)/1.6,-2.6,(602-y)/1.6),(1,0,0),(0,0,-1)),8,6,True,'boltyellow',0,6)
 disc('rearseal','rubber',(0,-6,0),[(55.4,0),(55.4,3.4),(50,3.8),(47.6,2),(47,2)] if lod<2 else [(55.4,0),(55.4,3.4),(47,3)],(0,1,0),32,upto=2,tol=.7);disc('crankend','brightsteel',(0,-8,0),[(47,0),(47,21),(46,22),(0,22)],(0,1,0),32,upto=2,tol=.7)

 flexplate()
 for j in range(6 if lod<3 else 0):a=j*pi/3;bolt(f'flexbolt{j}',Fr((34*cos(a),16.4,34*sin(a)),(1,0,0),(0,0,-1)),13,7,False,'boltzinc',0,8,True)
 # oil pan: shallow front, deep sump behind, drain plug, bolts
 oilpan()
 PB=[(s*128,y) for s in(1,-1) for y in(-424,-322,-224,-125,-43)]+[(s*x,y) for s in(1,-1) for x,y in((105,-514),(57,-522),(51,-11))] # sixteen bolts where longblock_under.png and the side photos have them
 for j,(x,y) in enumerate(PB):bolt(f'panbolt{j}',Fr((x,y,RAIL-6.2),(1,0,0),(0,-1,0)),10,6,False,'boltzinc',0,4. if lod<2 else 12.);disc(f'pantab{j}','panblack',(x,y,RAIL-6),[(0,-.5),(9.5,-.5),(9.5,5.5)],(0,0,1),(10,6,4)[min(lod,2)],upto=1,share='pantab') if lod<3 else None
 disc('drainseal','rubber',(106.7,-100,-173),[(13,-16 if lod>1 else -4),(13,3),(0,3)],(1,0,0),20,upto=2);nut('drainplug',A(109.7,-100,-173),(1,0,0),16,9,'boltzinc',True)
 pandetail()
def fittings():
 "What is bolted to the block: mounts, crank damper, filter, starter."
 for s,n in((1,0),(-1,1)):
  with group('Mounts'):enginemount(s,n)
 crankdamper()
 # thermostat neck, water crossover, filler, oil filter, dipstick
 # 2005 workshop manual, exploded drawing items 20-26: adapter bolted to the side of the block, filter pointing out to the driver side and a little down (seen so on the 2008 car, PICT9142), water neck above it facing forward, pressure switch below facing forward, block with the two oil cooler hoses on the inside; can 3.668 in wide, 3.836 in high (RockAuto 13771905)
 d=unit(A(.94,-.06,-.32));o=A(188,-476,-22);disc('oilfilter','filter',o,[(0,0),(45,0),(46.6,1.2),(46.6,3),(45.6,4.2),(45.6,84),(41.5,92),(20,97.4),(0,97.4)],d,24,dens=1.4);disc('filterhead','castalu',o,[(0,-34),(25,-34),(31,-14),(38,-9),(38,-.5),(0,-.5)],d,20,upto=2,tol=(.7,1,1,1)[lod])
 box('filterbase','castalu',(150,-468,-54),50,66,78,12,edge=4);tube('filterpipe','castalu',[(158,-460,22),(200,-464,46),(240,-474,52),(262,-494,51),(268,-512,50)],19,n=(12,10,8,6)[lod],k=(5,4,3,2)[lod]);disc('filterneck','castalu',(268,-511,50),[(19,0),(19,7),(21.4,10),(19.4,15),(16,15),(15.6,3),(0,3)] if lod<2 else [(19,0),(20,15),(0,15)],unit(A(.18,-1,-.03)),16,upto=2)
 if lod<3:
  slab('coolerblock','castalu',ring(56,30,13,3 if lod<1 else 2),22,Fr(A(156,-497,-70),(1,0,0),(0,0,1)),b=2. if lod<1 else 0,upto=2)
  for j,x in enumerate((142,170)):disc(f'coolerend{j}','galv',(x,-518,-70),[(10,0),(12.5,3),(11.4,16),(12.5,30),(0,30)] if lod<1 else [(12.5,0),(12.5,30),(0,30)],(0,-1,0),12,upto=2)
 oilswitch()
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
   a=RUN(s,j);d=unit(A(-s*.06,0,-1));o=A(s*142,a,334.7) # o = top end of the injector; every figure below off Bosch's drawing of the EV 14 long body (data sheet EV 14, page 4): 77.45 long, collar 13.2, body 11.9, lower collar 15.2, steel 13.15, plug on 45 degrees at 38.7 from the top, 28.1 out
   disc(f'injector{n}{j}','plasticmatt',o,[(0,10),(6.6,10),(6.6,21.8),(5.95,22),(5.95,49.3),(7.6,49.6),(7.6,58.5),(6.58,58.7),(6.58,66),(0,66)] if lod<2 else [(0,12),(6.6,12),(7,66),(0,66)],d,12 if lod<2 else 5,upto=2,share='injector',tol=1.8);e=unit(A(s,0,0)-d);box(f'injplug{n}{j}','plasticmatt',o+d*38.7+e*3,11,12.5,17,2,x=np.cross((0,1,0),e),y=A(0,1,0),n=1,upto=1)
   if lod<3:box(f'injsocket{n}{j}','plasticgrey',o+d*38.7+e*18.5,16,19,17,2,x=np.cross((0,1,0),e),y=A(0,1,0),n=1,upto=1);tube(f'injwire{n}{j}','cableblack',[o+d*38.7+e*34,o+d*38.7+e*43+A(0,5,0),(s*182,a+14,322)],3.2,n=6,k=6,upto=1,lean=2.)
   # the two banks' runners lie side by side over the top, half a step apart
   # intake runner: black plastic tube from the far side of the plenum, over the top, into the head
   p=[(-s*84,a,268),(-s*80,a,322),(-s*44,a,366),(s*18,a,384),(s*72,a,362),(s*102,a,318),(s*116,a,284),(s*136,a,257)];
   with part(f'runner{n}{j}'):along('r','plasticmatt',circle(23.5*(1,1.03,1.07,1.07)[lod],n=18 if lod<1 else 12),lean_path(p,20,lean=.5),(0,1,0),True,least=((16,17),(11,12),(5,6),(5,6))[lod],tol=(.55,.6,1.7,1.4)[lod])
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
 tube('railhose','rubber',[(142,-48,354),(136,-14,362),(90,-6,372),(-90,-6,372),(-138,-30,362),(-142,-100,354)],7,n=6,k=11,least=(2,5) if lod!=2 else (7,5),tol=1. if lod!=2 else .5)
def model():
 n=CFG['name']
 if n=='V8Drive':return beltdrive()
 with group({'V8Intake':'Intake','V8Block':'Block'}.get(n,'Engine')):
  if n=='V8Intake':intake()
  elif n=='V8Block':
   lowerend()
   with on('Fittings'):fittings()
  else:
   engine()
   with on('Fittings'):
    for s,m_ in((1,0),(-1,1)):
     with group('Exhaust'):ironmanifold(s,m_)

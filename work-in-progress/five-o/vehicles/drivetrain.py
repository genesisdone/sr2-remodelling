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
import re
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
def covered(a,s):
 "The cam cover as read off its own photo, brought onto the edge of the real casting: 134 over the gasket, 15 mm off the middle of the bank, a little wider and flatter."
 f=bank(s);R=np.stack([f.x,f.y,f.z]);W=lambda q:np.array([q[0]-s*27.,(q[1]-27)*1.07+15,361+(q[2]-333)*.81])
 for n,i,j in parts[a:]:
  P=(np.array(V[i:j])-f.o)@R.T
  if n.startswith('coil'):continue
  if re.match(r'cover(lip)?\d$',n):P=np.array([W(q) for q in P])
  else:o=np.array([P[:,0].mean(),P[:,1].mean(),P[:,2].min()]);P=P+(W(o)-o)
  V[i:j]=(f.o+P@R).tolist()
def engine():
 # heads, covers with their bolts, coils, filler
 for s,n in((1,0),(-1,1)):
  # one casting for both sides (cast/v8head.py), turned round on the passenger's bank
  castpart(f'head{n}','headalu','v8head',place=(lambda P:np.stack([(P[:,0]+P[:,2]+227)*S2,P[:,1],(P[:,2]+227-P[:,0])*S2],1)) if s>0 else (lambda P:np.stack([-(P[:,0]+P[:,2]+227)*S2,-479-P[:,1],(P[:,2]+227-P[:,0])*S2],1)))
  a=len(parts)
  cover(s,n);covered(a,s)
 # timing cover: V outline, raised chain cases, bolts, seal, water neck
 castpart('timing','castalu','v8cover')
 for j,(x,y,_,k) in enumerate(((275,163,24,1),(392,272,20,0),(479,406,18,0),(583,487,17,0),(860,160,21,1),(752,274,20,0),(733,402,20,0),(1078,372,22,1),(968,483,21,1),(797,599,16,0),(766,745,19,1),(120,370,24,1),(175,487,19,0),(355,601,14,0),(378,742,19,1)) if lod<3 else ()): # the same pixels of longblock_front.png as in cast/v8cover.py
  o=A(-1.2+(x-569)*.61407,-539. if k else -535.,102.6-(y-483)*.61407);bolt(f'tbolt{j}',FW_(*o),10 if not k else 13,8,True,'boltzinc',0,10)
  t_=6 if j==10 else 0
  if k and lod<2:disc(f'tstud{j}','boltzinc',o+A(0,-8,0),[(0,-1),(4,-1),(4,13-t_),(3.2,14-t_),(0,14-t_)] if lod<1 else [(4,-1),(4,14-t_),(0,14-t_)],(0,-1,0),12 if lod<1 else 6,upto=1)
 enginesensors()
 disc('seal','rubber',(0,-536,0),[(32.5,-1),(32.5,8),(30,8.6),(27,6),(24.6,6),(24.3,-.6),(0,-.6)],(0,-1,0),28,tol=(.7,.8,.7,1)[lod],upto=2)
 # crankcase breather
 # full_breather.png (PICT8734) and camcover_top.png: 46 mm across (92 pixels where the cover bolts, one bore apart, are 200), three steps up to the round pipe that lies across it, thick open end towards the intake
 a_=len(parts);g=bf(1,-252,15,420);d=unit(-g.y+g.z*.12);disc('grommet','rubber',g.o,[(24,-3),(24,1),(22.8,2.2),(0,2.2)] if lod<2 else [(24,-3),(24,2),(0,2)],g.z,24,upto=2,tol=.8);disc('breather','blackcomp',g.o,[(21,1.5),(21,3),(20.24,4.84),(18.4,5.6),(14.6,8.4),(13.7,10.4),(0,12)] if lod<1 else [(21,2),(17.4,7),(13.6,10.6),(0,12)] if lod<2 else [(21,2),(12,11),(0,12)],g.z,24,upto=2,tol=.3 if lod<1 else .8)
 disc('breatherarm','blackcomp',g(0,20.5,5.6),[(0,-2),(6.4,-.6),(8.4,2),(8.4,40),(0,40)] if lod<2 else [(8.4,0),(8.4,40),(0,40)],d,14,upto=2,tol=.8);disc('breatherlip','blackcomp',g(0,20.5,5.6)+d*39,[(8.4,0),(12,2.4),(11,10.6),(6.8,10.6),(6.6,3.6)] if lod<2 else [(12,0),(11,10.6),(0,10.6)],d,14,upto=2,tol=.8)
 if lod<3:disc('breathermouth','pipemouth',g(0,20.5,5.6)+d*(43.4 if lod<2 else 49.8),[(0,-1),(6.7,-1),(6.7,.3),(0,.3)],d,10,upto=2)
 f=bf(1,-368,15,420);oilcap(Fr(f.o+f.z*21,f.x,f.y));q=B(1,-368+27.,(15-27)*1.07+15,361+(420-333)*.81)-B(1,-368,15,420)
 for n,i,j in parts[a_:]:V[i:j]=(np.array(V[i:j])+q).tolist()
 q=json.loads((D/'../../dippath.json').read_text());b,h=A(*q['bead']),A(*q['mouth'][1]);u=unit(b-A(*q['tip']));d=unit(h-A(*q['mouth'][0])) # line of the tube in space: hole in the block, behind the manifold, boss on the head, past the cam cover (engineside_left.png, shop_3w7z6754ea_1..4)
 tube('diptube','plugsteel',q['path'],4.9,n=8,k=18,right=(0,1,0))
 disc('dipfoot','plugsteel',b,[(0,-44),(3.3,-44),(3.3,-22),(4.9,-16),(4.9,-1.6),(6.9,-1.2),(6.9,.9),(4.9,1.3)],u,12,upto=1) # narrow end, sealed in the hole, bead that stops it
 if lod<1:[disc(f'dipseal{i}','sealred',b-u*(6+7*i),[(4.9,-1.2),(5.7,-.6),(5.7,.6),(4.9,1.2)],u,12,upto=0) for i in(0,1)]
 disc('dipmouth','plugsteel',h,[(4.9,-24),(6.3,-20),(6.3,-1.2),(6.9,-.6),(6.9,.6),(5,.6),(4.6,-6),(0,-6)],d,12,upto=2)
 w=h+d*22;v=unit(np.cross(d,np.cross((0,1,0),d)));R_=lambda t:w-d*9.5*cos(t)+v*8.5*sin(t)
 disc('dipcork','capyellow',h,[(0,-4),(4.4,-4),(4.4,1.2),(6.2,1.4),(6.2,4.6),(3.6,6),(3,13),(0,13)],d,12,upto=2) # plug of the stick, its ring for a finger
 tube('diphandle','capyellow',[R_(t) for t in np.radians([10,55,100,145,190,235,280,325,350])] if lod<2 else [R_(t) for t in np.radians([10,100,190,280,350])],2.4,n=8,k=18,right=unit(np.cross(d,v)),least=(3,4),lean=.4,caps=False)
 g=A(2**-.5,0,-2**-.5);e=A(*q['eye']);e=e+g*(108.9-e@g);c_=A(*q['sleeve'][1]);x=c_-e;x=unit(x-g*(x@g));y=np.cross(g,x);l=np.linalg.norm(c_-e) # eye on a sleeve pressed round the tube, bolted on the head's boss
 tube('dipcliparm','plugsteel',q['sleeve'],6.3,n=10,k=3,upto=2,right=(0,1,0))
 if lod<3:
  a_=np.linspace(-pi/2,pi/2,(9,7,5)[lod])+pi;o_=np.linspace(0,2*pi,(13,9,7)[lod]);slab('dipclip','plugsteel',loopz([(9.5*cos(t),9.5*sin(t)) for t in a_]+[(l-2,-8),(l-2,8)][::1]),2.6,Fr(e,x,y),b=.6 if lod<1 else 0,holes=[np.stack([3.6*np.cos(o_),5*np.sin(o_)],1)] if lod<2 else [],upto=2)
  bolt('dipbolt',Fr(e+g*2.6,x,y),8,5.5,True,'boltzinc',2,12)
def lowerend():
 """The iron block and what hangs below and behind it. Block and seal carrier are castings of castlib (cast/v8block.py, cast/v8sealplate.py), read off square-on photos of the bare police engine."""
 castpart('block','blockiron','v8block')
 for j,(s,x,y,z) in enumerate(((1,158.3,-276.6,65.4),(1,149.7,-175.8,56.9),(1,150.1,-73.1,57.5),(-1,-161.1,-95.1,68.4),(-1,-150.6,-196.6,57.8),(-1,-162.,-299.,69.1))):n=unit(A(s,0,-1));disc(f'plug{j}','plugsteel',A(x,y,z)-n*2.6,[(19.15,-1),(19.15,3.4),(17.8,3.4),(16.4,.8),(0,.4)] if lod<2 else [(19.15,-1),(19.15,2),(0,2)],n,24,upto=2,tol=.7)
 for j,(x,z) in enumerate(((120,118.1),(-119.4,119.4))):disc(f'rearplug{j}','plugsteel',(x,-6,z),[(19.15,-1),(19.15,3.4),(17.8,3.4),(16.4,.8),(0,.4)] if lod<2 else [(19.15,-1),(19.15,2),(0,2)],(0,1,0),24,upto=1,tol=.7)
 for j,(x,y,z) in enumerate(((135.2,-446.6,-40.6),(135.2,-337.2,-40.6),(135.2,-238.2,-40.6),(135.2,-141.2,-40.6),(-135.5,-25.6,-39.1),(-135.5,-136.3,-39.1),(-135.5,-237.2,-39.1),(-135.5,-336.8,-39.1),(-135.5,-445.5,-39.1))):s=np.sign(x);bolt(f'sidebolt{j}',Fr((x,y,z),(0,s,0),(0,0,1)),13,8,True,'boltzinc',0,10)
 castpart('sealplate','castalu','v8sealplate')
 for j,(x,y) in enumerate(((527,412),(636,421),(407,525),(755,545),(399,708),(748,695)) if lod<3 else ()):bolt(f'sealbolt{j}',Fr(((575-x)/1.6,-2.6,(602-y)/1.6),(1,0,0),(0,0,-1)),8,6,True,'boltyellow',0,6)
 disc('rearseal','rubber',(0,-6,0),[(53.97,0),(53.97,3.4),(49.6,3.8),(47.6,2),(47,2)] if lod<2 else [(53.97,0),(53.97,3.4),(47,3)],(0,1,0),32,upto=2,tol=.7);disc('crankend','brightsteel',(0,-8,0),[(47,0),(47,21),(46,22),(0,22)],(0,1,0),32,upto=2,tol=.7)

 flexplate()
 for j in range(6 if lod<3 else 0):a=radians(47.5+60*j);bolt(f'flexbolt{j}',Fr((39.5*cos(a),16.4,39.5*sin(a)),(1,0,0),(0,0,-1)),13,7,False,'boltzinc',0,8,True)
 # oil pan: shallow front, deep sump behind, drain plug, bolts
 oilpan()
 PB=[(s*128,y) for s in(1,-1) for y in(-424,-322,-224,-125,-43)]+[(s*x,y) for s in(1,-1) for x,y in((105,-514),(57,-522),(51,-11))] # sixteen bolts where longblock_under.png and the side photos have them
 for j,(x,y) in enumerate(PB):bolt(f'panbolt{j}',Fr((x,y,RAIL-6.2),(1,0,0),(0,-1,0)),10,6,False,'boltzinc',0,4. if lod<2 else 12.)
 disc('drainseal','rubber',(93.5,-100,-219),[(13,-16 if lod>1 else -4),(13,3),(0,3)],(1,0,0),20,upto=2);nut('drainplug',A(96.5,-100,-219),(1,0,0),16,9,'boltzinc',True)
 # pandetail() is in the casting now
def fittings():
 "What is bolted to the block: mounts, crank damper, filter, starter."
 for s,n in((1,0),(-1,1)):
  with group('Mounts'):enginemount(s,n)
 crankdamper()
 # thermostat neck, water crossover, filler, oil filter, dipstick
 # 2005 workshop manual, exploded drawing items 20-26: adapter bolted to the side of the block, filter pointing out to the driver side and a little down (seen so on the 2008 car, PICT9142), water neck above it facing forward, pressure switch below facing forward, block with the two oil cooler hoses on the inside; can 3.668 in wide, 3.836 in high (RockAuto 13771905)
 # can behind the steering pump on the round seat of the adapter, which is a casting on the black milled face of the block (cast/v8side.py)
 castpart('filterbase','castalu','v8adapter')
 d=unit(A(.94,-.03,-.34));o=A(196,-417,-14);disc('oilfilter','filter',o,[(0,.6),(45,.6),(46.6,1.8),(46.6,3.4),(45.6,4.6),(45.6,83),(45,87),(42.9,90.6),(39.6,93),(20,97.4),(0,97.4)],d,24,dens=1.4)
 if lod<3:
  for j,(y,z) in enumerate(((-462.7,70.5),(-397.5,47.3),(-454.1,45.1),(-442.6,-12.2))):bolt(f'filterbolt{j}',Fr((177,y,z),(0,1,0),(0,0,1)),10,8,True,'boltzinc',0)
  for j,x in enumerate((173,193)):disc(f'coolerend{j}','galv',(x,-466,-57),[(7.4,0),(7.4,2.6),(9.4,3),(9.4,9),(8.4,11),(8.4,22),(9.6,24),(8.4,30),(0,30)] if lod<1 else [(7.4,0),(9.4,3),(9.4,30),(0,30)],(0,-1,0),14,upto=2)
 oilswitch()
 # starter on the passenger side
 with group('Starter'):starter()
TP=(-122.9,173.9,38,-1) # the tensioner's pulley on its arm
BELT=66.6
def slim(a,k,names,o):
 "The round shells of the alternator are 153 mm over the fins (side photo by its published length of 209 mm), its ears and blocks reach the published 180."
 for n,i,j in parts[a:]:
  if n=='alternator' or n.startswith(names):
   P=np.array(V[i:j]);c=P.mean(0);e=np.array((o[0],0,o[1]));m=np.array((k,1,k));V[i:j]=[tuple(x) for x in ((P+(c-e)*(m-1)) if 'screw' in n else e+(P-e)*m)]
def grow(a,k,o,d,keep=()):
 "Scales the pieces built since `a` about o and moves them by d; bolts and screws keep their real size and only move with their hole."
 o,k,d=A(*o),np.array(k,float),A(*d)
 for n,i,j in parts[a:]:
  P=np.array(V[i:j]);c=P.mean(0)
  if n.startswith(tuple(keep) or ('?',)):Q=P
  elif 'bolt' in n or 'screw' in n or 'long' in n:Q=P+(c-o)*(k-1)
  else:Q=o+(P-o)*k
  V[i:j]=(Q+d).tolist()
def beltdrive():
 "Everything the belt turns, each accessory a part of its own, all in the plane y = -590."
 Y=-616;P=[(0,0,83.5,1),(192.5,16.5,71.5,1),(0,337,30.5,1),(-160,254,38,1),(-225,-7,50,1),TP,(22,170.6,67,-1)] # places off enginefront.png by the published sizes of damper, steering pulley and idler; the compressor, hidden there, where the belt of 2304 mm (Gates K060908) closes; the 2000-2009 run (00fsmbeltroute): ribs on crank, steering pump, alternator, idler and compressor, back on tensioner and water pump
 with group('Belt'):
  idler()
  l=wrap(P,(.17,.24,.52,.62)[lod])
  with part('belt'):along('b','belt',np.array([(-10.5,-2.3),(10.5,-2.3),(10.5,2.3),(-10.5,2.3),(-10.5,-2.3)]),np.array([(a,Y-13,b) for a,b in l]),(0,1,0),False,least=(len(l),5),tol=.95,dens=.9)
  tensioner();disc('idlerpost','castalu',(-160,-610.6,254),[(0,2.6),(13,2.6),(13,3.8),(0,3.8)],(0,-1,0),12)
 with group('WaterPump'):waterpulley();waterpump()
 with group('Alternator'):
  # body 1.17 times what it was: beside its published 61 mm pulley the side photo shows it that much bigger, its hooks then stand 110 mm apart as the two holes in the front of the block do (longblock_front.png); axis 91 mm over those holes
  a=len(parts);alternator();grow(a,(1.17,)*3,(0,-611,332),(0,0,5),('altpulley',));shorten(a);altbody(BELT);altbracket(BELT)
 with group('SteeringPump'):pulley('steerpulley',192.5,16.5,71.5,Y,24,20,spokes=5);steeringpump()
 with group('Compressor'):a=len(parts);compressor();compressorextra();grow(a,(1,1,1),(0,0,0),(7,0,9)) # set where the belt of 2304 mm closes
RAILAT=lambda s:A(s*33.5,s*13,13.5) # rail, injectors and pressure sensor were drawn over x 142; the wells of the real foot are at 175.5, half an inch behind the port, and the rail's tabs lie on brass bushes 356.5 above the crank (cast/v8intake.py)
def intake():
 "Everything that comes off with the intake manifold: runners, throttle side, fuel rails, injectors, water crossover, wiring."
 for s,n in((1,0),(-1,1)):
  # fuel rail and injectors
  a_=len(parts);fuelrail(s,n)
  for j in range(4):
   a=RUN(s,j);d=A(0,0,-1.);o=A(s*142,a,334.7) # o = top end of the injector; every figure below off Bosch's drawing of the EV 14 long body (data sheet EV 14, page 4): 77.45 long, collar 13.2, body 11.9, lower collar 15.2, steel 13.15, plug on 45 degrees at 38.7 from the top, 28.1 out
   disc(f'injector{n}{j}','plasticmatt',o,[(0,10),(5.6,10),(6.6,11.4),(6.6,21.6),(5.95,22.4),(5.95,48.6),(7.6,50),(7.6,58),(6.58,59),(6.58,66),(0,66)] if lod<1 else [(0,10),(5.8,10),(6.6,12),(6.6,22),(5.95,23),(5.95,48.6),(7.6,51),(7.4,66),(0,66)] if lod<2 else [(0,12),(6.6,12),(7,66),(0,66)],d,(10,8,5,5)[lod],upto=2,share='injector',tol=.4 if lod<1 else 1.8);e=unit(A(s,0,0)-d);box(f'injplug{n}{j}','plasticmatt',o+d*38.7+e*3,11,12.5,17,0,x=np.cross((0,1,0),e),y=A(0,1,0),n=1,upto=1)
   # plug off Ford's own repair kit (injplug_side/_front/_rear.png, .089 mm a pixel by its 2.4 mm wire): housing 18.7 x 16 x 13.4, block of two wire barrels, blue seals, orange wedge on either side, two wires
   X_=np.cross((0,1,0),e);C_=o+d*38.7+e*10
   if lod<3:
    R_=[(ring(w,h,r,2 if lod<1 else 1),c) for w,h,r,c in(((15.6,18.3,3.2,0),(16,18.7,3.4,12.6),(15,17.8,3.2,13.4),(5.4,10.6,2.5,13.4),(5.4,10.6,2.5,21.4)) if lod<1 else ((16,18.7,4,0),(16,18.7,4,13.4),(5.4,10.6,2.5,13.4),(5.4,10.6,2.5,21.4)))] if lod<2 else [(np.array([(-w,-h),(w,-h),(w,h),(-w,h),(-w,-h)],float)/2,c) for w,h,c in((15.4,18.2,0),(15.4,18.2,13.4),(5.4,10.6,21.4))]
    lofted(f'injsocket{n}{j}','plasticgrey',[C_+q[:,:1]*X_+q[:,1:]*A(0,1,0)+c*e for q,c in R_],None,.3,(2,6),1.,1,caps=(False,True))
   if lod<1:
    lofted(f'injseal{n}{j}','sealblue',[C_+q[:,:1]*X_+q[:,1:]*A(0,1,0)+c*e for q,c in((ring(4.6,9.8,2.2,2),21.2),(ring(4.6,9.8,2.2,2),23.6))],None,.3,(2,6),1.,0,caps=(False,True))
    for k in(-1,1):lofted(f'injlock{n}{j}{"ab"[k>0]}','plasticorange',[C_+q[:,:1]*X_+(q[:,1:]+k*6.7)*A(0,1,0)+c*e for q,c in((np.array([(-1.1,-1.1),(1.1,-1.1),(1.1,1.1),(-1.1,1.1),(-1.1,-1.1)]),13.2),(np.array([(-1.1,-1.1),(1.1,-1.1),(1.1,1.1),(-1.1,1.1),(-1.1,-1.1)])*.05,16.6))],None,.3,(2,4),1.,0,caps=(False,False))
   if lod<3:
    for k in((-1,1) if lod<1 else (0,)):tube(f'injwire{n}{j}{"ab"[k>0]}','cableblack',[o+d*38.7+e*33+A(0,k*2.6,0),o+d*38.7+e*41+A(0,k*2.2,0),(s*196,a-s*4+k*1.5,346),(s*209,a-s*9+k*1.3,322)],1.25 if lod<1 else 2.,n=(4,3,3,4)[lod],k=(3,2,2,2)[lod],upto=1,lean=(1.,6.,6.,6.)[lod],caps=False)
  for n_,i,j_ in parts[a_:]:V[i:j_]=(np.array(V[i:j_])+RAILAT(s)).tolist()
 # the moulded body: box, eight pipes, the scalloped feet with injector sockets and bolt bosses (cast/v8intake.py)
 castpart('intakebody','plasticmatt','v8manifold')
 for s,n in((1,0),(-1,1)):
  for j,(x,y) in enumerate(([(156.3,-334.1),(156.3,-232.9),(156.8,-134.8),(156.8,-5.4)] if s>0 else [(-156.7,-346.5),(-156.7,-246.5),(-156.7,-145.6),(-159.9,-19.8)]) if lod<3 else ()):bolt(f'runbolt{n}{j}',Fr((x,y,296.6),(1,0,0),(0,1,0)),10,8,True,'boltyellow',0)
 a_=len(parts);pressuresensor()
 for n,i,j in parts[a_:]:V[i:j]=(np.array(V[i:j])+RAILAT(-1)).tolist()
 crossover();postbushes()
 intakehead()
 # wiring: looms with a branch to every coil
 for s,n in((1,0),(-1,1)):
  harness(s,n);tube(f'loom{n}','loom',[(0,17,356),(s*60,17,356 if s>0 else 362),(s*126,14,356 if s>0 else 371)]+([(200,-6,352),(238,-50,336),(243,-120,333),(243,-300,333),(249,-424,333)] if s>0 else [(-186,-1,371),(-234,-6,352),(-254,-46,336),(-248,-120,333),(-243,-300,333),(-243,-424,333)]),(13.5 if s>0 else 12.5),n=(8,5,5,5)[lod],k=11,right=(0,.2,1),caps=False,lean=(3.4,7.5,2.,2.)[lod])
 for s,n in((1,0),(-1,1)):box(f'loomplug{n}','plastic',(252 if s>0 else -239,-438,334),26,36,28,5,edge=2,n=2)
 box('mainplug','plasticgrey',(0,19,334),66,34,46,6,edge=2.5)
 tube('railhose','rubber',[(164,-78,359),(152,-60,368),(140,2,378),(100,17,380),(-104,17,380),(-146,-20,378),(-156,-84,367),(-165,-100,359)],7,n=6,k=11,least=(2,5) if lod!=2 else (7,5),tol=1.5 if lod!=2 else .5,lean=(1.5,2.,None,None)[lod])
def model():
 n=CFG['name']
 if n=='V8Drive': # drawn round a belt plane at y -616; the hub of the pump stands 65.4 mm off the block (Airtex AW4128, hub height), whose front face is at -484: everything goes back by 66.6
  beltdrive()
  for q in V:q[1]+=BELT
  for g in GROUPS.values():g['at'][1]+=BELT
  return (D/'art/groups.json').write_text(json.dumps(GROUPS,indent=0)) if not lod else None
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

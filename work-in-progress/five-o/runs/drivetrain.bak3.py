"""V8 engine, four-speed automatic gearbox and drive shaft: three swappable assemblies. Origin = middle of the crankshaft in the joint face between engine and gearbox; front -y, driver's side +x, up +z.
Read from: 2003-07 parts drawings (page 7 of the file: engine covers, timing cover, crank pulley, oil pan, gearbox pan, mounts, air cleaner; page 2: belt, pulleys, water pump; page 8: manifolds, alternator; page 9: starter)
and photos w2_15, w2_16, w2_17 of a used police car's engine bay. Cylinder spacing 100 mm, deck 227 mm, banks at 90 degrees."""
exec((D/'../../carlib.py').read_text(encoding='utf8'))
S2=sqrt2=2**-.5
exec((D/'../../enginetop.py').read_text(encoding='utf8'))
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
    with part(f'{name}_arm{j}'):plate('p',kind,np.array([(hub-2,-hub*.62),(r-11,-hub*.42),(r-11,hub*.42),(hub-2,hub*.62),(hub-2,-hub*.62)][::-1],float)*[1,1],8,Fr(f.o+A(0,-w*.3,0),d,-n) if 0 else Fr(f.o+A(0,-w*.3,0),d,n),b=1.5)
 else:
  with part(name):turn('p',kind,[(0,-6),(hub,-6),(hub,0),(r,0),(r,w),(r-6,w),(hub+2,w-5),(0,w-5)] if plain else [(0,-6),(hub,-6),(hub,0),(r,0),(r,w),(r-6,w),(r-9,w-9),(hub+3,w-9),(hub,w),(0,w)],f,48,tol=(1.,.9,.6,.22)[lod])
 if name not in('waterpulley','steerpulley','acpulley'):bolt(name+'_n',f.at(0,0,w-5*plain),PULLEYNUT.get(name,13),9,True,'boltzinc',0)
def engine():
 # block: V with skirts, cast ribs, bell flange, side plugs
 h=[(152,-58),(152,30),(172,58),(214,107),(210,112),(110,212),(104,214),(44,136)];L=np.array(h+[(-a,b) for a,b in h[::-1]]);extr('block','castalu',loopz(L),-484,-14,4,tol=1.2)
 q=[(152,-58),(196,-60),(200,20),(212,86),(170,150),(112,206),(60,226)];Q=np.array(q+[(-a,b) for a,b in q[::-1]]);F0=rounded(Q,[12]*len(Q),3);extr('blockflange','castalu',F0,-16,0,2,tol=(1,1,.5,.4)[lod])
 disc('flexplate','flexplate',(0,(-2,-2,-4,-4)[lod],0),[(0,30),(40,30),(48,12),(178,12),(178,2),(0,-5)] if lod<3 else [(0,12),(178,12),(178,-5),(0,-5)],(0,1,0),64,tol=(1.1,.75,.3,.17)[lod])
 for j in range(6 if lod<2 else 0):a=j*pi/3;bolt(f'flexbolt{j}',Fr((25*cos(a),28,25*sin(a)),(1,0,0),(0,0,-1)),13,7,False,'boltzinc',0,8,True)
 for s,n in((1,0),(-1,1)):
  for j in range(5):extr(f'webb{n}{j}','castalu',loopz([(s*150,-52),(s*166,-44),(s*182,58),(s*152,44)][::s]),-478+j*112-(0 if j else -2),-466+j*112,0.,upto=1)
  for j in range(3 if lod<1 else 0):disc(f'plug{n}{j}','plugsteel',B(s,-410+j*150,75,150)+A(s*0,0,0),[(22,-10),(22,2),(0,2)],B(s,0,1,0),20,upto=1)
 # heads, covers with their bolts, coils, filler
  H=rounded([(-84,0),(88,0),(88,84),(70,106),(-66,106),(-80,70),(-70,34)],[2,2,14,14,14,14,14],6 if lod<1 else 1);R=[bf(s,y,0,227)(H[:,0]*0,H[:,0],H[:,1]) for y in(-478,-16)];lofted(f'head{n}','castalu',R,None,(.3,1,1,1)[lod],((2,30),(2,8),(2,8),(2,7))[lod],1.)
  # intake ports, open when the manifold is off
  for j in range(4 if lod<2 else 0):c_=unit(B(s,0,-.963,-.268)-B(s,0,0,0));slab(f'headport{n}{j}','pipemouth',ring(44,38,16,5),1.2,Fr(B(s,-414+j*106+s*26,-75,279),(0,s*1.,0),np.cross(c_,(0,s*1.,0))),b=0,upto=1)
  cover(s,n)
 # timing cover: V outline, raised chain cases, bolts, seal, water neck
 q=[(118,-60),(150,-30),(150,40),(224,118),(236,150),(226,204),(290,268),(262,318),(196,336),(150,300),(112,250),(60,190),(40,176)];Q=np.array(q+[(-a,b) for a,b in q[::-1]],float);Q=rounded(Q,[14,14,14,14,14,40,40,40,50,14,14,14,10,10,14,14,14,50,40,40,40,14,14,14,14,14],5);extr('timing','castalu',Q,-524,-484,3,tol=(1,1,.6,.3)[lod])
 f=Fr((0,-524,0),(1,0,0),(0,0,1))
 for s,n in((1,0),(-1,1)):c=path([(s*30,30),(s*108,150),(s*204,262)],3);d_=unit(c[2]-c[0]);w=A(-d_[1],d_[0]);l=np.array([c[0]-w*38,c[2]-w*46,c[2]+d_*30,c[2]+w*46,c[0]+w*38]);l=l if (l[0,0]*l[1,1]-l[1,0]*l[0,1])*1>0 else l[::-1];l=rounded(l,[22,30,40,30,22],4);l=l if (l[:-1,0]*l[1:,1]-l[1:,0]*l[:-1,1]).sum()>0 else l[::-1];i=inset(l,9);lofted(f'case{n}','castalu',[f(l[:,0],l[:,1],-3),f(l[:,0],l[:,1],16),f(i[:,0],i[:,1],24)],None,1.,(3,7))
 for j,(x,z) in enumerate([(e*x,z) for x,z in((100,-50),(140,-12),(140,26),(226,158),(256,284),(200,314)) for e in(1,-1)]+[(97,212),(-97,212),(48,170)]):bolt(f'tbolt{j}',f.at(x,z,-.4),13,8,False,'boltzinc',0,14)
 disc('seal','rubber',(0,-524,0),[(50,-2),(50,8),(46,12),(36,10),(34,4),(0,4)],(0,-1,0),24,tol=(1,.8,.3,1)[lod],upto=2)
 # crankcase breather
 disc('grommet','rubber',B(1,-120,8,386),[(0,0),(22,0),(21,6),(15,9),(0,9)],B(1,0,0,1)-B(1,0,0,0),18,upto=2);disc('breather','brightsteel',B(1,-120,8,392),[(0,0),(9,0),(9,16),(10.5,18),(9,20),(9,26),(0,26)],B(1,0,.2,1)-B(1,0,0,0),14,upto=2)
 f=bf(1,-300,22,386);disc('fillneck','castmag',f.o,[(0,-6),(27,-6),(27,18),(0,18)],f.z,20,upto=2);disc('oilcap','capblack',f.o+f.z*18,[(0,-24),(20,-24),(20,0),(36,0),(37,3),(37,13),(35,16),(33,17),(0,17)],f.z,32,tol=.8,dens=1.6)
 tube('diptube','plugsteel',[(150,-200,-40),(176,-206,40),(236,-210,170),(262,-200,330),(256,-196,396)],5,n=6,k=16,right=(0,1,0));tube('diphandle','capyellow',[(256,-196,392),(255,-195,414),(247,-180,430),(255,-160,436),(263,-178,430),(258,-192,414)],3.5,n=6,k=16,right=(1,0,0),least=(2,4),lean=.5)
 # oil pan: shallow front, deep sump behind, drain plug, bolts
 L=ring(290,470,20,3);f=Fr((0,-249,-58))
 with part('pan'):
  dz=lambda y:np.interp(y,[-235,-60,20,190,235],[-46,-52,-128,-134,-128]);R=[]
  for d,t in((0,0),(0,-6),(17,-6.5),(19,-20),(22,-1),(34,-1.0001),(46,-1.02)):
   l=ring(290-2*d,470-2*d,20-.3*d,3);z=np.full(len(l),float(t)) if t in(0,-6,-6.5,-20) else dz(l[:,1])*{-1:.86,-1.0001:.97,-1.02:1.}[t];R.append(f(l[:,0],l[:,1],z))
  l=ring(198,378,4,3)
  for w in(.5,0.):R.append(f(l[:,0]*w,l[:,1],dz(l[:,1])))
  R=np.array(R);u_=np.linalg.norm(np.diff(R,axis=1),axis=2).mean(0);v_=np.linalg.norm(np.diff(R,axis=0),axis=2);sheet('w','panblack',R,M0,1.,'u',1.,((7,7,6,5)[lod],(10,10,8,5)[lod]),flat=np.stack([np.tile(np.r_[0,u_.cumsum()],(len(R),1)),np.r_[np.zeros((1,R.shape[1])),v_.cumsum(0)]],-1))
 ring_bolts('panbolt',Fr((0,-249,-64),(1,0,0),(0,-1,0)),L*[1,-1],16,10,6,z=.2,inn=8,deep=4.);disc('drainseal','rubber',(122.6,-60,-150),[(13,-4),(13,3),(0,3)],(1,0,0),20,upto=2);nut('drainplug',A(125.6,-60,-150),(1,0,0),16,9,'boltzinc',True)
 for j in range(3):box(f'panrib{j}','panblack',(-70+j*70,-160,-191),11,120,14,3,upto=1)
def fittings():
 "What is bolted to the block: exhaust, mounts, belt drive with everything it turns, filter, starter."
 for s,n in((1,0),(-1,1)):
  ironmanifold(s,n)
  # engine mount: domed pressed shell on three legs, rubber block below, stud on top
  box(f'mountplate{n}','castiron',(s*160,-330,-34),16 if lod<2 else 24,150,96,6,edge=2,n=2 if lod<3 else 1);X=s*216;q=ring(116,104,22,7 if lod<1 else 4);f=Fr((X,-322,-34))
  lofted(f'mountshell{n}','frame',[f(q[:,0]*a,q[:,1]*a,z) for a,z in((1.16,-6),(1.16,0),(1,4),(.97,34),(.86,50),(.7,56))],None,(.35,1,1,1)[lod],((6,28),(4,8),(4,6),(3,5))[lod]);box(f'mountpad{n}','frame',(X,-322,22),62,56,6,8,edge=1.5,upto=2)
  for j,(x,y,x1,y1) in enumerate(((X-s*30,-270,s*170,-214),(X-s*22,-380,s*166,-404),(X+s*20,-322,X+s*92,-322))):d=unit(A(x1-x,y1-y,0));box(f'mountleg{n}{j}','frame',(x1*.62+x*.38,y1*.62+y*.38,-42),float(np.hypot(x1-x,y1-y))*.9,34,7,6,x=d,y=(-d[1],d[0],0),n=1,upto=2);nut(f'mountlegnut{n}{j}',(x1*.8+x*.2,y1*.8+y*.2,-35),(0,0,1),18,9,'boltzinc',deep=6)
  disc(f'mountrubber{n}','rubber',(X,-322,-92),[(50,0),(43,22),(43,36),(50,58)],(0,0,1),32,tol=(.4,2,2,2)[lod]);slab(f'mountfoot{n}','frame',ring(130,96,14,3),8,Fr((X,-322,-98)),b=1.5);disc(f'mountstud{n}','boltzinc',(X,-322,24),[(15,-3),(15,4),(6,5),(6,37),(0,37)],(0,0,1),10,upto=2)
 # accessories and belt, all in the plane y = -590
 Y=-576;P=[(0,0,82,1),(4,168,58,-1),(212,18,68,1),(0,332,31,1),(-156,226,37,1),(-206,14,58,1),(-122,112,37,-1)]
 pulley('crankpulley',0,0,82,Y,28,24,spokes=3);pulley('steerpulley',212,18,68,Y,24,20,spokes=5);pulley('idler',-156,226,37,Y,24,14,'plastic',False,0,True);pulley('altpulley',0,332,31,Y,26,13,plain=True);pulley('tensioner',-122,112,37,Y,24,14,'plastic',False,0,True);pulley('acpulley',-206,14,58,Y,26,24);pulley('waterpulley',4,168,58,Y,24,24,'pulley',False)
 l=wrap(P,(.21,.42,.8,2.1)[lod])
 with part('belt'):along('b','belt',np.array([(-10.5,-2.3),(10.5,-2.3),(10.5,2.3),(-10.5,2.3),(-10.5,-2.3)]),np.array([(a,Y-13,b) for a,b in l]),(0,1,0),False,least=(len(l),5),tol=.95,dens=.9)
 disc('pump','castalu',(4,-524,168),[(0,-4),(66,-4),(66,10),(58,18),(40,30),(30,44),(22,46),(22,52),(0,52)],(0,-1,0),24,upto=2)
 for j in range(4):a=.8+j*pi/2;bolt(f'pumpbolt{j}',Fr((4+13.5*cos(a),-600,168+13.5*sin(a)),(1,0,0),(0,0,1)),10,7,False,'boltzinc',0)
 # alternator on top: ribbed case, windings behind the slots, bracket
 alternator()
 for s,n in((1,0),(-1,1)):box(f'altear{n}','castalu',(s*76,-530,292),34,40,50,6,edge=3,n=2 if lod<3 else 1);bolt(f'altbolt{n}',Fr((s*76,-552,318),(1,0,0),(0,0,1)),10,9,True,'boltzinc',0)
 for s,n in((1,0),(-1,1)):tube(f'altleg{n}','castalu',[(s*78,-530,300),(s*112,-512,256),(s*150,-492,226)],14,n=8,k=6,upto=2,right=(0,1,0))
 # steering pump, compressor, tensioner arm, idler post
 disc('steerpump','castalu',(212,-576,18),[(0,4),(22,4),(22,16),(46,16),(46,88),(42,92),(0,92)],(0,1,0),20);box('steerbracket','castalu',(186,-520,46),92,60,24,8,edge=3,upto=2)
 disc('compressor','castalu',(-206,-576,14),[(0,4),(50,4),(54,10),(54,40),(62,44),(62,128),(58,132),(58,158),(50,170),(0,170)] if lod<3 else [(0,4),(62,4),(62,170),(0,170)],(0,1,0),28,tol=(1,1,.5,.7)[lod]);disc('clutch','plugsteel',(-206,-602,14),[(0,-6),(46,-6),(46,5),(20,7),(18,12),(0,12)],(0,-1,0),24,tol=(1,.8,.3,.4)[lod]);bolt('acpulley_n',Fr((-206,-614,14),(1,0,0),(0,0,1)),10,8,True,'boltzinc',0)
 for j,(y,z) in enumerate(((-540,58),(-476,58),(-540,-46),(-476,-46))):
  if lod<3 or j in(0,3):box(f'complug{j}','castalu',(-206,y,z-11),112,22,22,8,edge=2,n=2 if lod<2 else 1)
  bolt(f'compbolt{j}',Fr((-262,y,z),(0,-1,0),(0,0,1)),10,8,True,'boltzinc',0)
 tube('tensionarm','castalu',[(-122,-560,112),(-96,-552,140),(-72,-548,196)],17,n=8,k=4,caps=True,upto=2);disc('tensionhub','castalu',(-70,-526,204),[(0,-6),(34,-6),(34,22),(28,32),(0,32)],(0,-1,0),20,upto=2);disc('idlerpost','castalu',(-156,-526,226),[(24,0),(18,30),(14,50),(0,50)],(0,-1,0),12)
 # thermostat neck, water crossover, filler, oil filter, dipstick
 disc('oilfilter','filter',(150,-470,-20),[(0,0),(36,0),(38,4),(38,84),(33,94),(14,97),(0,97)],(.62,-.25,-.75),24,dens=1.4);box('filterbase','castalu',(130,-456,-24),74,72,60,14,edge=4);tube('filterpipe','castalu',[(150,-440,24),(186,-430,40),(232,-440,52),(268,-470,50)],20,n=12,k=9);disc('oilsensor','brass',(150,-410,-6),[(0,0),(10,0),(10,12),(7,14),(7,34),(0,34)],(.8,.5,.2),6,upto=2)
 # starter on the passenger side
 disc('starternose','castalu',(-192,-14,-34),[(0,-10),(27,-10),(27,10),(38,30),(38,56),(41,58),(41,66),(0,66)],(0,-1,0),24);disc('starter','tankblack',(-192,-78,-34),[(0,0),(37,0),(37,96),(34,102),(20,104),(0,104)],(0,-1,0),24);disc('solenoid','galv',(-206,-60,22),[(0,0),(25,0),(27,4),(27,78),(0,78)],(0,-1,0),20);disc('solcap','plastic',(-206,-138,22),[(26,0),(26,12),(20,18),(0,18)],(0,-1,0),20,upto=2)
 for j,e in enumerate((-1,1)):q_=A(-192,-34,-34)+e*46*A(.93,0,.37);box(f'starterear{j}','castalu',q_+A(0,14,0),44,26,18,8,x=(.93,0,.37),y=(-.37,0,.93),upto=2);bolt(f'starterbolt{j}',Fr(q_+e*8*A(.93,0,.37)+A(0,-4,0),(1,0,0),(0,0,1)),10,8,True,'boltzinc',0)
 tube('startwire','cablered',[(-212,-156,24),(-224,-178,36),(-208,-240,60),(-190,-300,110)],7,n=6,k=10,upto=2)
def intake():
 "Everything that comes off with the intake manifold: runners, throttle side, fuel rails, injectors, water crossover, wiring."
 for s,n in((1,0),(-1,1)):
  # fuel rail and injectors
  box(f'rail{n}','brightsteel',(s*142,(-229 if s>0 else -281),326),17,372,17,5,edge=2,n=2)
  for j in range(4):
   a=-414+j*106+s*26;d=unit(A(-s*.06,0,-1));o=A(s*142,a,328)
   disc(f'injector{n}{j}','injorange',o,[(7,0),(10,10),(12,26),(12,48),(8,52),(8,66),(0,66)],d,12,upto=2,share='injector',tol=1.8);box(f'injplug{n}{j}','injorange',o+d*36+A(s*13,0,0),18,17,15,2,n=1,upto=1)
   if lod<2:box(f'injsocket{n}{j}','plasticgrey',o+d*37+A(s*27,0,0),16,19,17,2,n=1,upto=1);tube(f'injwire{n}{j}','cableblack',[o+d*28+A(s*34,0,0),(s*(170 if 0 else 176),a+12,320)],3.2,n=5,k=4,upto=1)
   # the two banks' runners lie side by side over the top, half a step apart
   # intake runner: black plastic tube from the far side of the plenum, over the top, into the head
   p=[(-s*84,a,268),(-s*80,a,322),(-s*44,a,366),(s*18,a,384),(s*72,a,362),(s*102,a,318),(s*116,a,284),(s*136,a,257)];
   with part(f'runner{n}{j}'):along('r','plasticmatt',ring(48,40,11,6 if lod<1 else 3),lean_path(p,20,lean=.8),(0,1,0),True,least=((14,24),(5,7),(4,5),(3,4))[lod],tol=(.3,1.6,1.6,1.6)[lod])
   if j<3:slab(f'runweb{n}{j}','plasticmatt',np.array([(0,0),(56,0),(56,14),(40,18),(16,18),(0,14),(0,0)],float),6,Fr((s*80,a+24.5,330),(0,1,0),(-s*.45,0,1)),b=1,upto=1)
 # plenum between the banks with its lumps, flange plates on the heads, the raised mouth for the throttle casting
 q=ring(190,410,25,4);f=Fr((0,-246,0));lofted('plenum','plasticmatt',[f(q[:,0]*a,q[:,1]*b,z) for a,b,z in((.8,.96,196),(1,1,230),(1,1,329),(.92,.963,339))],None,1.,(4,8))
 for s,n in((1,0),(-1,1)):c_=unit(B(s,0,-.963,-.268)-B(s,0,0,0));slab(f'port{n}','plasticmatt',ring(448,58,12,3),12,Fr(B(s,-247,-75,279),(0,s*1.,0),np.cross(c_,(0,s*1.,0))),b=2)
 # cast water crossover across the front, thermostat housing on the driver's end
 with part('crossover'):along('r','castalu',ring(30,34,6,2),path([(-146,-456,262),(-122,-468,252),(-84,-476,240),(0,-478,236),(84,-478,240),(118,-482,254),(140,-488,268)],15),(0,1,0),True,least=((6,7),(5,5),(4,4),(3,4))[lod],tol=.9)
 disc('crossend','castalu',(-146,-446,232),[(0,0),(30,0),(32,4),(32,26),(24,34),(0,36)],(0,0,1),18,upto=2);disc('thermohouse','castalu',(140,-490,244),[(0,0),(29,0),(31,4),(31,66),(0,66)],(0,0,1),24);slab('thermoflange','castalu',rounded([(-26,-22),(-12,-46),(12,-46),(26,-22),(26,22),(12,46),(-12,46),(-26,22)],[14,12,12,14,14,12,12,14],4),10,Fr((140,-490,308)),b=1.5)
 for j,(x,z) in enumerate(((-52,236.5),(52,237))):bolt(f'crossbolt{j}',Fr((x,-493,z),(1,0,0),(0,0,1)),10,8,True,'boltzinc',0)
 intakehead()
 # wiring: looms with a branch to every coil
 for s,n in((1,0),(-1,1)):
  harness(s,n);tube(f'loom{n}','loom',[(0,-26,352),(s*60,-24,352),(s*126,-26,346),(s*168,-60,334),(s*171,-190,330),(s*172,-300,330),(s*171,-400,330),(s*171,-438,332)],(13.5 if s>0 else 12),n=8,k=18,right=(0,0,1) if 0 else (0,.2,1))
 for s,n in((1,0),(-1,1)):box(f'loomplug{n}','plastic',(s*171,-452,316),30,36,32,5,edge=2,n=2,upto=2)
 box('mainplug','plasticgrey',(0,-26,330),66,34,46,6,edge=2.5)
 tube('railhose','rubber',[(142,-48,335),(136,-14,348),(90,-6,366),(-90,-6,366),(-138,-30,348),(-142,-100,335)],7,n=6,k=13,least=(2,5));disc('regulator','brightsteel',(-142,-458,335),[(0,0),(16,0),(18,6),(18,26),(8,34),(0,34)],(0,-1,.0),16,upto=2)
 tube('neck','pipemouth',[(140,-490,314),(142,-494,346),(156,-516,370),(184,-552,378)],21,n=12,k=10);bolt('neckbolt0',Fr((140,-523,318)),10,8,True,'boltzinc',0);bolt('neckbolt1',Fr((140,-457,318)),10,8,True,'boltzinc',0)
def model():
 top=CFG['name']=='V8Intake'
 with group('Intake' if top else 'Engine'):
  if top:intake()
  else:
   engine()
   with on('Fittings'):fittings()

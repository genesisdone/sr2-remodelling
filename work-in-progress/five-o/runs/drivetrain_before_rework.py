"""V8 engine, four-speed automatic gearbox and drive shaft: three swappable assemblies. Origin = middle of the crankshaft in the joint face between engine and gearbox; front -y, driver's side +x, up +z.
Read from: 2003-07 parts drawings (page 7 of the file: engine covers, timing cover, crank pulley, oil pan, gearbox pan, mounts, air cleaner; page 2: belt, pulleys, water pump; page 8: manifolds, alternator; page 9: starter)
and photos w2_15, w2_16, w2_17 of a used police car's engine bay. Cylinder spacing 100 mm, deck 227 mm, banks at 90 degrees."""
exec((D/'../../carlib.py').read_text(encoding='utf8'))
S2=sqrt2=2**-.5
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
 if name not in('waterpulley','steerpulley'):bolt(name+'_n',f.at(0,0,w-5*plain),PULLEYNUT.get(name,13),9,True,'boltzinc',0)
def engine():
 # block: V with skirts, cast ribs, bell flange, side plugs
 h=[(152,-58),(152,30),(172,58),(214,107),(210,112),(110,212),(104,214),(44,136)];L=np.array(h+[(-a,b) for a,b in h[::-1]]);extr('block','castalu',loopz(L),-484,-14,4,tol=1.2)
 q=[(152,-58),(196,-60),(200,20),(212,86),(170,150),(112,206),(60,226)];Q=np.array(q+[(-a,b) for a,b in q[::-1]]);F0=rounded(Q,[12]*len(Q),3);extr('blockflange','castalu',F0,-16,0,2,tol=(1,1,.5,.4)[lod])
 disc('flexplate','flexplate',(0,(-2,-2,-4,-4)[lod],0),[(0,30),(36,30),(44,12),(178,12),(178,2),(0,-5)] if lod<3 else [(0,12),(178,12),(178,-5),(0,-5)],(0,1,0),64,tol=(1.1,.75,.3,.17)[lod])
 for j in range(6 if lod<2 else 0):a=j*pi/3;bolt(f'flexbolt{j}',Fr((28*cos(a),26,28*sin(a)),(1,0,0),(0,0,-1)),13,7,False,'boltzinc',0,8,True)
 for s,n in((1,0),(-1,1)):
  for j in range(5):extr(f'webb{n}{j}','castalu',loopz([(s*150,-52),(s*166,-44),(s*182,58),(s*152,44)][::s]),-478+j*112-(0 if j else -2),-466+j*112,0.,upto=1)
  for j in range(3 if lod<1 else 0):disc(f'plug{n}{j}','plugsteel',B(s,-410+j*150,75,150)+A(s*0,0,0),[(22,-10),(22,2),(0,2)],B(s,0,1,0),20,upto=1)
 # heads, covers with their bolts, coils, filler
  H=np.array([(-84,0),(88,0),(88,84),(70,106),(-66,106),(-80,70),(-70,34)]);R=[bf(s,y,0,227)(H[:,0]*0,H[:,0],H[:,1]) for y in(-478,-16)];lofted(f'head{n}','castalu',[np.concatenate([r,r[:1]]) for r in R],None,1.,(2,8),1.)
  L=ring(456,150,16,4);f=bf(s,-247,0,333);z=lambda x,y:0
  with part(f'covergasket{n}',upto=2):plate('p','castmag',L,9,f,b=1.5)
  lofted(f'cover{n}','castmag',[f(q[:,0],q[:,1],z) for q,z in((ring(432-2*d,132-2*d,34-.45*d,5),z) for d,z in((0,6 if lod<3 else 0),(2,34),(5,43),(10,50.5),(18,56),(28,59)))],None,(1,1,.6,.3)[lod],((5,20),(4,9),(3,9),(2,5))[lod])
  for i,(x,w) in enumerate(((-108,186),(102,198))):q=ring(w,42,8,2);lofted(f'coverpad{n}{i}','castmag',[f(x+e[:,0],-9+e[:,1],z) for e,z in((q,52),(q,65),(ring(w-5,37,5.5,2),68))],None,1.,(3,6),upto=2)
  ring_bolts(f'cbolt{n}',f,L,13,8,7,z=9,inn=5)
  for j in range(4):
   g=bf(s,-428+j*112,-8,390);
   with part(f'coil{n}{j}',share='coil'):
    q=ring(38,30,6,2);T=[(1,-16),(1,24),(.9,30)];r=np.array([g(q[:,0]*w,q[:,1]*w,h_) for w,h_ in T]);_,c=sheet('w','plastic',r,M0,1,'u',1.2,((3,3,3,2)[lod],5),even=True);poly('t','plastic',r[-1][c[:-1]],q[c[:-1]]*.9,dens=1.2)
   box(f'coilplug{n}{j}','plasticgrey',g(-s*0+0,s*0-26,8),20,24,14,3,x=g.x,y=g.y,n=1,low=lod<2,upto=1);bolt(f'coilbolt{n}{j}',g.at(0,24,4),7,6,False,'boltzinc',0,26)
  # exhaust manifold: four stubs into a log, flange, heat shield
  p=[B(s,a,96+b,262+c) for a,b,c in((-440,20,0),(-160,38,-10),(-62,44,-40),(-14,34,-86))];tube(f'manifold{n}','ironrust',p,25,n=12,dens=.8,lean=.36)
  for j in range(4 if lod<2 else 0):
   a=-428+j*112;tube(f'stub{n}{j}','ironrust',[B(s,a,82,262),B(s,a+24,128,256)],19,n=10,k=3,dens=.8,soft=False,upto=2);g=Fr(B(s,a,84,262),B(s,1,0,0)-B(s,0,0,0),B(s,0,0,1)-B(s,0,0,0));g=g if g.z@(B(s,0,1,0)-B(s,0,0,0))>0 else Fr(g.o,-g.x,g.y)
   if lod<1:
    with part(f'stubplate{n}{j}',1):plate('p','ironrust',ring(84,46,11,1),9,g,b=0)
   for i,e in enumerate((-32,32) if lod<2 else ()):bolt(f'stubnut{n}{j}{i}',g.at(e,0,9),13,8,False,'boltrust',0,14,True)
  e=B(s,-14,34+96,262-86);slab(f'manflange{n}','ironrust',np.array([(-52,0),(-40,-18),(0,-34),(40,-18),(52,0),(40,18),(0,34),(-40,18),(-52,0)],float),12,Fr(e+A(0,0,-10),(1,0,0),(0,1,.35)),b=2)
  t=np.linspace(0,1,17);w=np.linspace(0,1,13);U,V=np.meshgrid(t,w);sh=B(s,-470+400*U,100+68*np.sin(V*2.5)*(1+.04*np.sin(U*25)),332-120*V+3*np.sin(U*18))
  o_=nrm(sh);o_=o_*np.sign((o_@A(s*1.,0,-.5)).mean())*(.7,1.4,3,5)[lod];Q=np.concatenate([sh+o_,(sh-o_)[::-1],(sh+o_)[:1]]).transpose(1,0,2);c=[range(13),(0,3,6,9,12),(0,4,8,12),(0,4,8,12)][lod];c=[*c,*(25-i for i in c[::-1]),26]
  with part(f'shield{n}'):
   sheet('s','shield',Q,M0,1.,'u',.9,rows=((0,3,5,8,11,13,16),(0,4,8,12,16),(0,8,16),(0,8,16))[lod],cols=c)
   for e_ in(0,-1):sheet(f'e{e_+1}','shield',np.stack([Q[e_][:13],Q[e_][13:26][::-1]]),M0,1.,'u',.5,rows=(0,1),cols=c[:len(c)//2],flat=np.stack(np.meshgrid(np.linspace(0,150,13),(0,3.)),-1))
  # engine mount: domed pressed shell on three legs, rubber block below, stud on top
  box(f'mountplate{n}','castiron',(s*160,-330,-34),16 if lod<2 else 24,150,96,6,edge=2,n=2 if lod<3 else 1);X=s*216;q=ring(116,104,22,4);f=Fr((X,-322,-34))
  lofted(f'mountshell{n}','frame',[f(q[:,0]*a,q[:,1]*a,z) for a,z in((1.16,-6),(1.16,0),(1,4),(.97,34),(.86,50),(.7,56))],None,1.,((4,8),(4,8),(4,6),(3,5))[lod]);box(f'mountpad{n}','frame',(X,-322,22),62,56,6,8,edge=1.5,upto=2)
  for j,(x,y,x1,y1) in enumerate(((X-s*30,-270,s*170,-236),(X-s*30,-376,s*170,-412),(X+s*20,-322,X+s*92,-322))):d=unit(A(x1-x,y1-y,0));box(f'mountleg{n}{j}','frame',(x1*.62+x*.38,y1*.62+y*.38,-42),float(np.hypot(x1-x,y1-y))*.9,34,7,6,x=d,y=(-d[1],d[0],0),n=1,upto=2);nut(f'mountlegnut{n}{j}',(x1*.8+x*.2,y1*.8+y*.2,-35),(0,0,1),18,9,'boltzinc',deep=6)
  disc(f'mountrubber{n}','rubber',(X,-322,-92),[(50,0),(43,22),(43,36),(50,58)],(0,0,1),20,tol=1.8);slab(f'mountfoot{n}','frame',ring(130,96,14,3),8,Fr((X,-322,-98)),b=1.5);disc(f'mountstud{n}','boltzinc',(X,-322,24),[(15,-3),(15,4),(6,5),(6,37),(0,37)],(0,0,1),10,upto=2)
  # fuel rail and injectors
  box(f'rail{n}','galv',(s*134,-246,322),16,428,18,4,edge=2)
  for j in range(4):
   a=-414+j*106+s*26;o=A(s*134,a,330);d=unit(A(s*.12,0,-1));
   if lod<1:disc(f'injector{n}{j}','plastic',o+d*-4,[(9,0),(11,58)],d,12,upto=1,share='injector',tol=2)
   # the two banks' runners lie side by side over the top, half a step apart
   # intake runner: black plastic tube from the far side of the plenum, over the top, into the head
   p=[(-s*92,a,268),(-s*84,a,322),(-s*44,a,366),(s*18,a,384),(s*74,a,362),(s*104,a,318),(s*122,a+0,262)];
   with part(f'runner{n}{j}'):along('r','plasticmatt',ring(48,40,11,3),lean_path(p,20,lean=.49),(0,1,0),True,least=((99,17),(5,7),(4,5),(3,4))[lod],tol=1.4)
   if j<3:slab(f'runweb{n}{j}','plasticmatt',np.array([(0,0),(56,0),(56,14),(40,18),(16,18),(0,14),(0,0)],float),6,Fr((s*80,a+24.5,330),(0,1,0),(-s*.45,0,1)),b=1,upto=1)
 # plenum between the banks with its lumps, flange plates on the heads, the raised mouth for the throttle casting
 q=ring(190,410,25,4);f=Fr((0,-246,0));lofted('plenum','plasticmatt',[f(q[:,0]*a,q[:,1]*b,z) for a,b,z in((.8,.96,196),(1,1,230),(1,1,329),(.92,.963,339))],None,1.,(4,8))
 q=ring(128,104,24,4);f=Fr((0,-260,0));lofted('mouth','plasticmatt',[f(q[:,0]*a,q[:,1]*a,z) for a,z in((.94,336),(.94,388),(1.06,390),(1.06,400))],None,1.,(3,8));lofted('mouthseal','rubber',[f(q[:,0]*a,q[:,1]*a,z) for a,z in((1.0,400),(1.0,402.5),(.9,402.5))],None,1.,(2,8),upto=2)
 for s,n in((1,0),(-1,1)):slab(f'port{n}','plasticmatt',ring(432,56,12,3),12,Fr(B(s,-246,-66,316),(0,1,0),B(s,0,-.3,-1)-B(s,0,0,0)),b=2)
 # cast water crossover across the front, thermostat housing on the driver's end
 with part('crossover'):along('r','castalu',ring(30,34,6,2),path([(-150,-446,250),(-126,-450,276),(-88,-452,292),(0,-452,300),(76,-452,292),(112,-450,280)],15),(0,1,0),True,least=((6,7),(5,5),(4,4),(3,4))[lod],tol=.9)
 disc('crossend','castalu',(-146,-446,232),[(0,0),(30,0),(32,4),(32,26),(24,34),(0,36)],(0,0,1),18,upto=2);disc('thermohouse','castalu',(122,-450,252),[(0,0),(34,0),(36,4),(36,52),(44,56),(44,66),(0,66)],(0,0,1),24)
 for j,(x,z) in enumerate(((-88,310),(76,310))):bolt(f'crossbolt{j}',Fr((x,-452,z)),10,8,True,'boltzinc',0)
 # throttle elbow at the back, throttle body with its shaft, spring and motor cable cam, air valve, sensor
 tube('elbow','pipemouth',[(6,-256,432),(6,-196,462)]+[(-60+66*cos(t),-184+66*sin(t),464+7*t) for t in np.linspace(0,pi/2,(8,6,6,4)[lod])]+[(-112,-122,475)],46,n=16,soft=False,lean=.1);q=ring(136,112,25,4);f=Fr((0,-260,0));lofted('elbowfoot','castalu',[f(q[:,0]*a,q[:,1]*a+c,z) for a,c,z in((1,0,402),(1,0,414),(.86,0,416),(.84,2,430),(.81,4,440),(.74,6,449),(.64,8,455),(.5,10,459))],None,1.,((5,8),(5,8),(4,6),(4,5))[lod])
 for j in range(4):bolt(f'elbowbolt{j}',Fr(((58 if j%2 else -58),-260+(46 if j>1 else -46),414)),8,7,True,'boltzinc',0)
 for j in range(3):box(f'elbowrib{j}','castalu',(12,-214+j*34,488+j*4),70,6,14,2,edge=1,upto=1)
 tube('idlepipe','castalu',[(18,-190,462),(64,-148,480),(4,-104,474)],13,n=8,k=7,upto=2);d=unit(A(-.87,-.49,0));o=A(-112,-130,475)
 disc('throttle','castalu',o,[(0,0),(56,0),(56,8),(48,12),(47,40),(54,44),(54,52),(44,56),(42,84),(38,84),(38,60),(0,60)],d,32,tol=(1.,.8,.8,1.)[lod]);disc('throttlecam','plugsteel',o+d*28+A(0,0,-62),[(0,-4),(30,-4),(34,-2),(28,0),(34,4),(12,6),(0,6)],A(-d[1],d[0],0),20,upto=2);box('sensor','plastic',o+d*30+A(0,0,46),44,30,22,5,x=d,y=(-d[1],d[0],0),edge=2,n=2 if lod<3 else 1);disc('airvalve','castalu',(-36,-100,462),[(0,0),(24,0),(24,64),(20,68),(20,102),(0,104)],(-.25,1,-.55),20)
 for j in range(4):a=pi/4+j*pi/2;x=A(-d[1],d[0],0);bolt(f'throttlebolt{j}',Fr(o+x*47*cos(a)+A(0,0,47*sin(a))+d*8,x,np.cross(d,x)),8,7,False,'boltzinc',0)
 # vacuum hoses, looms, coil cable
 tube('pcvhose','hose',[B(-1,-150,-10,398),(-190,-120,372),(-150,-60,408),(-86,-70,428)],9,n=8,k=10);tube('brakehose','hose',[(8,-120,452),(66,-50,436),(118,-20,410),(170,-6,378)],10,n=8,k=10,soft=lod<3)
 for s,n in((1,0),(-1,1)):
  tube(f'loom{n}','loom',[(s*60,-60,334),(s*128,-50,342),(s*141,-200,342),(s*138,-466,338)],11,n=6,k=14,upto=2)
  for j in range(4):a=-428+j*112;g=bf(s,a,-34,398);tube(f'coilwire{n}{j}','cableblack',[g(0,0,0),(s*156,a+18,372),(s*148,a+26,350)],4,n=5,k=5,upto=1)
 tube('railhose','rubber',[(134,-64,334),(110,-2,345),(-110,-2,345),(-134,-64,334)],7,n=8,k=13,least=(2,5));disc('regulator','plugsteel',(134,-458,331),[(0,0),(16,0),(18,6),(18,26),(8,34),(0,34)],(0,-1,.0),16,upto=2)
 # timing cover: V outline, raised chain cases, bolts, seal, water neck
 q=[(118,-60),(150,-30),(150,40),(224,118),(236,150),(226,204),(290,268),(262,318),(196,336),(150,300),(112,250),(60,190),(40,176)];Q=np.array(q+[(-a,b) for a,b in q[::-1]],float);Q=rounded(Q,[14,14,14,14,14,40,40,40,50,14,14,14,10,10,14,14,14,50,40,40,40,14,14,14,14,14],5);extr('timing','castalu',Q,-524,-484,3,tol=(1,1,.6,.3)[lod])
 f=Fr((0,-524,0),(1,0,0),(0,0,1))
 for s,n in((1,0),(-1,1)):c=path([(s*30,30),(s*108,150),(s*204,262)],3);d_=unit(c[2]-c[0]);w=A(-d_[1],d_[0]);l=np.array([c[0]-w*46,c[2]-w*58,c[2]+d_*36,c[2]+w*58,c[0]+w*46]);l=l if (l[0,0]*l[1,1]-l[1,0]*l[0,1])*1>0 else l[::-1];l=rounded(l,[22,30,40,30,22],4);l=l if (l[:-1,0]*l[1:,1]-l[1:,0]*l[:-1,1]).sum()>0 else l[::-1];i=inset(l,9);lofted(f'case{n}','castalu',[f(l[:,0],l[:,1],-3),f(l[:,0],l[:,1],16),f(i[:,0],i[:,1],24)],None,1.,(3,7))
 ring_bolts('tbolt',f,Q,15,13,8,inn=9);disc('seal','rubber',(0,-524,0),[(58,-2),(58,8),(50,12),(36,10),(34,4),(0,4)],(0,-1,0),24,tol=(1,.8,.3,1)[lod],upto=2)
 # accessories and belt, all in the plane y = -590
 Y=-576;P=[(0,0,82,1),(4,168,58,-1),(212,18,68,1),(0,332,31,1),(-156,226,37,1),(-206,14,58,1),(-122,112,37,-1)]
 pulley('crankpulley',0,0,82,Y,28,24,spokes=3);pulley('steerpulley',212,18,68,Y,24,20,spokes=5);pulley('idler',-156,226,37,Y,24,14,'plastic',False,0,True);pulley('altpulley',0,332,31,Y,26,13,plain=True);pulley('tensioner',-122,112,37,Y,24,14,'plastic',False,0,True);pulley('acpulley',-206,14,58,Y,26,24);pulley('waterpulley',4,168,58,Y,24,24,'pulley',False)
 l=wrap(P,(.21,.42,.8,2.1)[lod])
 with part('belt'):along('b','belt',np.array([(-10.5,-2.3),(10.5,-2.3),(10.5,2.3),(-10.5,2.3),(-10.5,-2.3)]),np.array([(a,Y-13,b) for a,b in l]),(0,1,0),False,least=(len(l),5),tol=.95,dens=.9)
 disc('pump','castalu',(4,-524,168),[(66,-4),(66,10),(58,18),(40,30),(30,44),(22,46),(22,52),(0,52)],(0,-1,0),24,upto=2)
 for j in range(4):a=.6+j*pi/2;bolt(f'pumpbolt{j}',Fr((4+60*cos(a),-534,168+60*sin(a)),(1,0,0),(0,0,1)),10,7,False,'boltzinc',0)
 # alternator on top: ribbed case, windings behind the slots, bracket
 a=A(0,-576,332);disc('alternator','castalu',a,[(0,2),(24,2),(30,10),(62,10),(72,22),(72,44),(68,46),(68,74),(72,76),(72,96),(62,108),(0,108)],(0,1,0),32,tol=(.9,.36,.9,.9)[lod]);disc('altcore','laminate',a+A(0,46,0),[(0,-1),((70,73,73,73)[lod],-1),((70,73,73,73)[lod],29),(0,29)],(0,1,0),32,upto=2)
 for j in range(12):t=2*pi*j/12;box(f'altfin{j}','castalu',a+A(66*cos(t),98,66*sin(t)),9,8,12,1,x=(-sin(t),0,cos(t)),y=(0,1,0),n=1,low=False,upto=0)
 box('altreg','plastic',(-34,-456,316),52,18,40,4,edge=2,upto=2);tube('altwire','cablered',[(-30,-450,372),(-60,-440,396),(-110,-420,390),(-150,-330,360)],7,n=6,k=12);disc('altboot','cablered',(-30,-458,366),[(0,0),(11,0),(12,10),(8,22),(0,24)],(0,.6,1),12,upto=2)
 for s,n in((1,0),(-1,1)):box(f'altear{n}','castalu',(s*76,-530,292),34,40,50,6,edge=3,n=2 if lod<3 else 1);bolt(f'altbolt{n}',Fr((s*76,-552,318),(1,0,0),(0,0,1)),10,9,True,'boltzinc',0)
 # steering pump, compressor, tensioner arm, idler post
 disc('steerpump','castalu',(212,-576,18),[(0,4),(22,4),(22,16),(46,16),(46,88),(42,92),(0,92)],(0,1,0),20);box('steerbracket','castalu',(186,-520,46),92,60,24,8,edge=3,upto=2)
 disc('compressor','castalu',(-206,-576,14),[(0,4),(50,4),(54,10),(54,40),(62,44),(62,150),(58,154),(58,190),(50,206),(0,206)] if lod<3 else [(0,4),(62,4),(62,206),(0,206)],(0,1,0),28,tol=(1,1,.5,.7)[lod]);disc('clutch','plugsteel',(-206,-602,14),[(0,-6),(46,-6),(46,5),(20,7),(18,12),(0,12)],(0,-1,0),24,tol=(1,.8,.3,.4)[lod]);box('compbracket','castalu',(-190,-470,66),104,120,18,8,edge=3,upto=2)
 for j,y in enumerate((-520,-420)):bolt(f'compbolt{j}',Fr((-196,y,84)),10,8,True,'boltzinc',0)
 tube('tensionarm','castalu',[(-122,-560,112),(-96,-552,140),(-72,-548,196)],17,n=8,k=4,caps=True,upto=2);disc('tensionhub','castalu',(-70,-526,204),[(0,-6),(34,-6),(34,22),(28,32),(0,32)],(0,-1,0),20,upto=2);disc('idlerpost','castalu',(-156,-526,226),[(24,0),(18,30),(14,50),(0,50)],(0,-1,0),12)
 # thermostat neck, water crossover, filler, oil filter, dipstick
 tube('neck','pipemouth',[(122,-450,316),(124,-462,350),(146,-500,372),(176,-540,378)],21,n=12,k=10);bolt('neckbolt0',Fr((92,-450,318)),10,8,True,'boltzinc',0);bolt('neckbolt1',Fr((152,-450,318)),10,8,True,'boltzinc',0)
 f=bf(-1,-420,24,392);disc('fillneck','castmag',f.o,[(0,-6),(27,-6),(27,18),(0,18)],f.z,20,upto=2);disc('oilcap','capblack',f.o+f.z*18,[(0,-24),(20,-24),(20,0),(33,0),(33,15),(30,18),(0,18)],f.z,24,tol=.8,dens=1.6)
 disc('oilfilter','filter',(150,-470,-20),[(0,0),(36,0),(38,4),(38,84),(33,94),(14,97),(0,97)],(.62,-.25,-.75),24,dens=1.4);box('filterbase','castalu',(130,-456,-24),74,72,60,14,edge=4);tube('filterpipe','castalu',[(150,-440,24),(186,-430,40),(232,-440,52),(268,-470,50)],20,n=12,k=9);disc('oilsensor','brass',(150,-410,-6),[(0,0),(10,0),(10,12),(7,14),(7,34),(0,34)],(.8,.5,.2),6,upto=2)
 tube('diptube','plugsteel',[(150,-200,-40),(176,-206,40),(236,-210,170),(262,-200,330),(256,-196,396)],5,n=6,k=16,right=(0,1,0));tube('diphandle','capyellow',[(256,-196,392),(255,-195,414),(247,-180,430),(255,-160,436),(263,-178,430),(258,-192,414)],3.5,n=6,k=16,upto=2,right=(1,0,0),least=(2,4),lean=.5)
 # oil pan: shallow front, deep sump behind, drain plug, bolts
 L=ring(290,470,20,3);f=Fr((0,-249,-58))
 with part('pan'):
  dz=lambda y:np.interp(y,[-235,-60,20,190,235],[-46,-52,-128,-134,-128]);R=[]
  for d,t in((0,0),(0,-6),(14,-9),(16,-20),(22,-1),(34,-1.0001),(46,-1.02)):
   l=ring(290-2*d,470-2*d,20-.3*d,3);z=np.full(len(l),float(t)) if t in(0,-6,-9,-20) else dz(l[:,1])*{-1:.86,-1.0001:.97,-1.02:1.}[t];R.append(f(l[:,0],l[:,1],z))
  l=ring(198,378,4,3)
  for w in(.5,0.):R.append(f(l[:,0]*w,l[:,1],dz(l[:,1])))
  R=np.array(R);u_=np.linalg.norm(np.diff(R,axis=1),axis=2).mean(0);v_=np.linalg.norm(np.diff(R,axis=0),axis=2);sheet('w','panblack',R,M0,1.,'u',1.,((7,7,6,5)[lod],(10,10,8,5)[lod]),flat=np.stack([np.tile(np.r_[0,u_.cumsum()],(len(R),1)),np.r_[np.zeros((1,R.shape[1])),v_.cumsum(0)]],-1))
 ring_bolts('panbolt',Fr((0,-249,-64),(1,0,0),(0,-1,0)),L*[1,-1],16,10,6,z=0,inn=7,deep=4.);disc('drainseal','rubber',(70,-60,-176),[(13,-6),(13,3),(0,3)],(.92,0,-.38),12,upto=2);nut('drainplug',A(70,-60,-176)+unit(A(.92,0,-.38))*2.5,(.92,0,-.38),16,9,'boltzinc',True)
 for j in range(3):box(f'panrib{j}','panblack',(-70+j*70,-130,-191),11,150,14,3,upto=1)
 # starter on the passenger side
 disc('starternose','castalu',(-172,-14,-40),[(0,-10),(30,-10),(30,10),(44,30),(44,56),(48,58),(48,66),(0,66)],(0,-1,0),24);disc('starter','tankblack',(-172,-78,-40),[(0,0),(43,0),(43,96),(40,102),(20,104),(0,104)],(0,-1,0),24);disc('solenoid','galv',(-190,-60,14),[(0,0),(25,0),(27,4),(27,78),(0,78)],(0,-1,0),20);disc('solcap','plastic',(-190,-138,14),[(26,0),(26,12),(20,18),(0,18)],(0,-1,0),20,upto=2)
 for j,e in enumerate((-1,1)):box(f'starterear{j}','castalu',(-172+e*46,-40,-40+e*18),40,28,18,6,x=(e*.93,0,.37),y=(-.37,0,e*.93),upto=2);bolt(f'starterbolt{j}',Fr((-172+e*50,-58,-40+e*20),(1,0,0),(0,0,1)),10,8,True,'boltzinc',0)
 tube('startwire','cablered',[(-196,-156,16),(-214,-178,30),(-206,-240,60),(-190,-300,110)],7,n=6,k=10,upto=2)
def model():
 with group('Engine'):engine()

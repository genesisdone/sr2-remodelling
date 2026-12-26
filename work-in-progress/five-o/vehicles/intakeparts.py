"""Second pass over the small parts of the intake side, each after its own close photos: water crossover, thermostat neck, fuel rails with their cups and tabs, fuel pressure sensor, throttle position sensor, ribs and bosses of the manifold, cable bracket. Used by drivetrain.intake()."""
NECK=(126.3,-445.8);EARS=((88.2,-437.4),(161.7,-456.7)) # cup of the water crossover and its two screw ears (cast/v8intake.py)
def crossover():
 "After manifold_new.png, _b, _c (one cast body, cast/v8intake.py) and PICT7152 of a later engine: hex plug in the boss beside the cup, sensor in the boss of the passenger end, housing with the hose neck screwed on the two ears."
 castpart('crossover','castalu','v8crossover')
 bolt('crossbolt0',Fr((-156.7,-474.8,304.6),(1,0,0),(0,1,0)),10,8,True,'boltzinc',0)
 if lod<3:disc('crossplugseat','plugsteel',(90.4,-411.2,334),[(0,0),(10.4,0),(10.4,2.6),(8.6,4.2),(0,4.2)],(0,0,1),16,upto=2);bolt('crossplug',Fr((90.4,-411.2,337.6),(1,0,0),(0,1,0)),19,12,False,'boltrust',0,4)
 # sensor boss with the coolant temperature sensor
 d=unit(A(-.10,-.05,1));q=unit(np.cross((0,1,0),d));g=Fr(A(-112,-440.2,331.7)-d*30,q,np.cross(d,q))
 if lod<3:bolt('tempsensor',g.at(0,0,30),24,9,False,'brass',0,6,True);socket('templug','plasticgrey',g.at(0,0,37),14.5,17.5,31,3.6,14)
 c_=A(*NECK);E=[A(*e)-c_ for e in EARS];t=np.linspace(0,2*pi,(73,31,17,13)[lod])[:-1];dd=lambda c:np.angle(np.exp(1j*(t-c)));r=33+sum((np.linalg.norm(e)-22.6)*np.exp(-(dd(np.arctan2(e[1],e[0]))/.30)**2) for e in E);slab('neckflange','blackcast',loopz(np.stack([r*np.cos(t),r*np.sin(t)],1)),8,Fr((*NECK,334.2),(1,0,0),(0,1,0)),b=1.4 if lod<1 else 0,tol=(.18,.8,.6,1.)[lod])
 for j,e in enumerate(EARS):bolt(f'neckbolt{j}',Fr((*e,342.2),(1,0,0),(0,1,0)),10,8,True,'boltzinc',0)
 disc('neckdome','blackcast',(*NECK,341),[(0,0),(28,0),(26.6,10),(25.8,30),(22.4,42),(14.6,50.4),(0,54)] if lod<2 else [(0,0),(28,0),(25.8,30),(15.4,50),(0,54)],(0,0,1),28,tol=(.35,.8,.7,.7)[lod])
 d=unit(A(.22,-1,.10));o=A(*NECK,372);tube('neckarm','blackcast',[o,o+d*37],21.2,n=14,k=2,soft=False);disc('neck','pipemouth',o,[(19.6,30),(19.6,72),(20.6,74.5),(20.6,77),(19.6,79.5),(19.6,88),(16.4,88),(16.4,60),(0,60)] if lod<2 else [(18.6,30),(18.6,72),(20,76),(18.6,88),(16.4,88),(16.4,70),(0,70)] if lod<3 else [(18.6,30),(19,88),(0,84)],d,28,tol=(.35,.7,.6,.5)[lod])
def fuelrail(s,n):
 "After fuel_rail0.png: narrow plated pressing, stepped along one edge, a cup under it for every injector, two tabs screwed to bosses of the manifold."
 # both banks carry the same rail, the second one turned by half a turn: shop_5w7z9f792ac_1.png, where the tabs lie 40 mm beyond the last cup and half-way between the first two, as the brass bushes on the manifold do
 R_=lambda j:RUN(s,j if s>0 else 3-j);W=lambda j,d:R_(j)+s*d;w=[(-10,W(3,14))]
 for j in(2,1):w+=[(-10,W(j,16)),(-21,W(j,7)),(-21,W(j,-54)),(-10,W(j,-62))]
 L=ccw([(s*(142+x),y) for x,y in [(10,W(0,-49)),(10,W(3,14))]+w+[(-10,W(0,-49))]]);slab(f'rail{n}','raildull',rounded(L,[2.5 if lod<1 else 1.]*len(L),2 if lod<1 else 1),11,Fr((0,0,339),(1,0,0),(0,1,0)),b=1.6 if lod<1 else .8 if lod<2 else 0,tol=(.15,.6,1.15,1.)[lod])
 for j in range(4 if lod<3 else 0):disc(f'railcup{n}{j}','raildull',(s*142,RUN(s,j),322),[(0,0),(8.75,0),(8.75,.8),(7.6,2),(7.6,17.4),(0,17.4)] if lod<1 else ([(8.4,0),(8.4,17.4),(0,17.4)] if lod<2 else [(0,0),(8.4,0),(8.4,17.4),(0,17.4)]),(0,0,1),(12,8,10,10)[lod],upto=2,share='railcup')
 q=-RAILAT_(s)
 for j,(x,y) in enumerate(RAILPOST[s] if lod<3 else ()):
  f=Fr(A(x,y,356.7)+q,(1,0,0),(0,1,0));slab(f'railtab{n}{j}','raildull',rounded(ccw([(s*u,v) for u,v in((20,-9),(20,9),(-6,8),(-10,0),(-6,-8))]),[1,1,6,6,6][::1 if s>0 else -1],3 if lod<1 else 1),2.2,f,b=.4 if lod<1 else 0,upto=2);bolt(f'railbolt{n}{j}',f.at(0,0,2.2),8,6,True,'boltyellow',0,8)
  if lod<2: # the tab is folded: it drops down beside the strip and its foot is brazed under it, on the side of the cups (fuel_rail0.png, shop_5w7z9f792ac_1.png)
   Y=f.o[1];e=min(abs(a[0]+(b[0]-a[0])*(Y-a[1])/(b[1]-a[1])) for a,b in zip(L,np.roll(L,-1,0)) if (a[1]-Y)*(b[1]-Y)<0);Z=f.o[2]+2.2;slab(f'railtabfoot{n}{j}','raildull',ccw_o([(e-2.2,Z),(e-2.2,336.8),(e+13,336.8),(e+13,339),(e,339),(e,Z)] if lod<1 else [(e-2.4,Z),(e-2.4,337),(e+13,337),(e+13,339.2),(e,339.2),(e,Z)]),14,Fr((0,Y+7*s,0),(s,0,0),(0,0,1)),b=0,upto=1)
 if s<0:disc('railinlet','boltzinc',A(-142+6,-364.5+0,350+8.4),[(0,0),(7.4,0),(8.6,1.2),(8.6,17),(7.2,18.4),(7.2,22),(8,23),(8,25.4),(6.6,27.4),(4.6,33),(4.6,44),(3.8,45.4),(0,45.4)] if lod<1 else [(0,0),(8.6,0),(8.6,18),(7.4,26),(4.6,33),(4.6,45),(0,45)],(-1,0,0),(16,10,8,6)[lod],upto=2) # fuel comes in here, opposite the front tab
def ccw_o(o):o=np.array(o,float);return o if (o[:,0]*np.roll(o[:,1],-1)-np.roll(o[:,0],-1)*o[:,1]).sum()>0 else o[::-1]
def pressuresensor():
 """After ford_cm5229.png (from above), _b, _c, _d: 3F2Z-9G756-AC, a thick black moulding held by two bolts through brass bushes, a round cap with the hose nozzle, four-pin plug housing with its latch opposite.
 Scale: the bush holes are 88 pixels for the 6.6 mm of an M6 bolt, which makes it 59.4 mm wide; a shop prints 2.33 inches."""
 f=Fr((-142,-318,349.6),(0,1,0),(-1,0,0));o=[(-14.5,-15.6),(14.5,-15.6),(30.2,-4),(30.2,4),(14.5,15),(-14.5,15),(-30.2,4),(-30.2,-4)]
 slab('regulator','plastic',rounded(o,[3,3,7.9,7.9,3,3,7.9,7.9],4 if lod<1 else 1),13.6,f,b=1.2 if lod<1 else 0,tol=(.3,.7,.8,1.)[lod])
 solid('regbody','plastic',f,[(ring(21,35,1.6,1)+[-1.6,2.2],10),(ring(21,35,1.6,1)+[-1.6,2.2],16.2)],2,tol=.8)
 if lod<3:
  for j,s in enumerate((-1,1)):disc(f'regbush{j}','brassplate',f(s*20.5,0,8),[(6.9,0),(6.9,6),(0,6)],f.z,12,upto=1);bolt(f'regscrew{j}',f.at(s*20.5,0,14),8,5,True,'boltzinc',0,8)
  disc('regcap','plastic',f(-3.4,-1.7,14),[(7.4,0),(7.1,13),(6.2,14),(0,14)],f.z,16,upto=2);disc('regnozzle','plastic',f(-3.4,-4,20.5),[(0,0),(3.8,0),(3.8,19.8),(4.4,20.2),(3.9,25.6),(2.7,25.6),(2.6,19),(0,19)] if lod<2 else [(0,0),(4,0),(4,25.6),(0,25.6)],-f.y,12,upto=2)
  p=Fr(f(-2.5,18,10),f.x,-f.z);socket('regplug','plastic',p,28,17,26,5.,13);box('reglatch','plastic',f(-2.5,33.5,18),13.5,17,3.2,1.,x=f.x,y=f.y,n=1,upto=2);box('regconn','plasticgrey',p(0,0,15),24,13,26,2,x=p.x,y=p.y,n=1,upto=2)
  tube('regwire','loom',[p(0,0,38),p(0,0,50),p(6,16,50),p(20,32,24),p(26,33,14)],3.4,n=6,k=6,upto=1)
def throttlesensor():
 "After shop_f4sz9b989aa_1/_2/_4.png and plenum_4652.png, one moulding (cast/lever.py): black horseshoe on the end of the throttle shaft, its round end towards the head, two ears with cross screws one above the other, flat plug housing towards the mouth."
 f=Fr(T_(145.4,63,0),(-1,0,0),(0,0,1)) # c = to the rear
 castpart('sensorbody','plastic','sensorbody',place=lambda P:P+T_(0,0,0))
 if lod<3:
  g=Fr(f(-14,0,11.4),f.y,f.z);g=g if g.z[0]>0 else Fr(g.o,-g.x,g.y);box('sensorconnector','plasticgrey',g(0,-1.8,13),20,9.8,13.4,4.6,x=g.x,y=g.y,n=2 if lod<1 else 1,upto=1) # plug of the loom in its mouth
  for j,z in enumerate((-19.6,19.6)):screwx(f'sensorbolt{j}',f.at(5.8,z,12.4),4.4,3.)
RAILPOST={1:((148.5,-399.4),(149.1,-108.)),-1:((-149.7,-371.3),(-149.4,-80.7))} # brass bushes under the tabs of the fuel rails
RAILAT_=lambda s:A(s*33.5,s*13,13.5)
def postbushes():
 "The brass bushes pressed into the manifold's posts (manifold_new.png): four under the rails, two of the wiring, four round the mouth."
 B_=[(x,y,356.) for s in(1,-1) for x,y in RAILPOST[s]]+[(120.5,-112.7,373.8),(-121.1,-306.,374.7)]+[(sx*54.5,MY+sy*50.4,374.) for sx in(-1,1) for sy in(-1,1)]
 for j,(x,y,z) in enumerate(B_ if lod<2 else ()):disc(f'postbush{j}','brassplate',(x,y,z-9.4),[(0,3),(3.1,3),(3.1,9.7),(6.5,9.7)] if lod<1 else [(0,9.7),(6.5,9.7),(6.5,6)],(0,0,1),8 if lod<1 else 6,upto=1)
def cablebracket():
 "Throttle cable bracket, one bent pressing (cast/sheets.py): flange on two lugs of the head, plate that narrows, arm down to a stud of the manifold, upright ear for the cable, tab with two holes in front of it (head_in_car.png, front_top_in_car.png). Cables, clamps and spring come with the engine bay."
 castpart('cablebracket','bracketblack','cablebracket',place=lambda P:P+T_(0,0,0))
 for j,x in enumerate((-34.6,11.2)):bolt(f'bracketbolt{j}',Fr(T_(x,-43.2,30.9),(1,0,0),(0,1,0)),10,7,True,'boltyellow',0,8)
 bolt('bracketnut',Fr(T_(-121.1,-96.5,-53.4),(1,0,0),(0,1,0)),10,7,True,'boltyellow',0,8);tube('bracketpost','boltyellow',[T_(-121.1,-96.5,-60),T_(-121.1,-96.5,-30)],2.9,n=8,k=2,soft=False,upto=1)
def crashbracket():
 "Guard over the rear of the driver side fuel rail (cast/sheets.py): folded edges, spacer tube round one long bolt that also holds the manifold down, rear end on a stud of the cylinder head, black clip for two wires."
 castpart('crashbracket','bracketblack','crashbracket')
 bolt('crashbolt',Fr((157,-134,373.3),(1,0,0),(0,1,0)),13,9,True,'boltyellow',0,8)
 bolt('crashnut',Fr((181,17.7,266),(1,0,0),(0,0,-1)),13,9,True,'boltzinc',0,8);tube('crashstud','boltzinc',[(181,20,266),(181,42,266)],3.9,n=8,k=2,soft=False,upto=1)
 if lod<1:
  f=Fr((150,-62,356.6),unit(A(.94,.3,-.14)),unit(A(-.3,.9,-.34)));f=f if f.z[2]>0 else Fr(f.o,f.y,f.x)
  for j,x in enumerate((-9,9)):
   t=np.linspace(-.9*pi,.35*pi,9);o=np.r_[[(x+7*cos(a),7*sin(a)+8) for a in t],[(x+4.6*cos(a),4.6*sin(a)+8) for a in t[::-1]]];slab(f'crashclip{j}','plastic',o,9,Fr(f.o-f.y*4.5,f.x,f.z),b=0,upto=0)

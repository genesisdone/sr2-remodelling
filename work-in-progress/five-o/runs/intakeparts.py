"""Second pass over the small parts of the intake side, each after its own close photos: water crossover, thermostat neck, fuel rails with their cups and tabs, fuel pressure sensor, throttle position sensor, ribs and bosses of the manifold, cable bracket. Used by drivetrain.intake()."""
def crossover():
 "After crossover.png and intake_runners.png (.5 mm a pixel): square-sided cast pipe arching over the front of the manifold, two posts 112 mm apart on top (the alternator bracket is screwed on them), boss for the temperature sensor, foot with two ears on the passenger side, round thermostat seat with three ears."
 P=[(-140,-462,272),(-135.5,-461,288),(-126,-459.5,303),(-113,-458,316),(-98,-457,328),(-80,-457,342),(-52,-457,350),(0,-457,351),(52,-457,350),(77,-456,339),(93,-455,316),(101,-455,294),(112,-461,278),(127,-470,271)]
 with part('crossover'):along('r','castalu',rounded([(-15,-15),(15,-15),(15,17),(-15,17)],[4,4,9.5,9.5],3 if lod<1 else 2 if lod<2 else 1),path(P,(45,25,21,21)[lod]),(0,1,0),True,least=((9,8),(7,6),(5,4),(4,4))[lod],tol=(.35,.9,1.,1.)[lod])
 for j,x in enumerate((-56,56)):disc(f'crosspost{j}','castalu',(x,-459,350),[(0,0),(12,0),(11.5,8),(10.6,14),(9.8,19.5),(9.5,25),(9.5,36.9),(0,36.9)] if lod<2 else [(0,0),(11,0),(9.5,36.9),(0,36.9)],(0,0,1),16,upto=2,tol=(.25,.8,.8,.8)[lod])
 disc('crossend','castalu',(-138,-462,259),[(0,-2.6),(13,0),(23.8,0),(25,1.2),(25,10),(24.3,16),(22.5,22.5),(19.4,28),(15,32),(9,33.8),(0,34)] if lod<1 else [(0,-2.6),(13,0),(25,0),(25,12),(19.5,28),(0,34)] if lod<2 else [(0,-2.6),(13,0),(25,0),(25,14),(16,32),(0,34)],(0,0,1),22,tol=(.3,.8,.8,.8)[lod])
 for j,(x,y) in enumerate(((-140,-498),(-105,-477))):
  u=unit(A(x+138,y+462,0));f=Fr((x,y,259),(1,0,0),(0,1,0));lug(f'crosslug{j}','castalu',f,11,12,12,2,lead=0,shut=True);box(f'crossarm{j}','castalu',(x*.62-138*.38,y*.62-462*.38,259.4),30,17,10.6,2,x=u,y=np.cross((0,0,1),u),edge=1 if lod<1 else 0,n=1,upto=2);bolt(f'crossbolt{j}',f.at(0,0,12),10,8,True,'boltzinc',0)
 # sensor boss with the coolant temperature sensor
 g=Fr((-104,-470,322),(0,1,0),unit(np.cross((-.62,-.35,.7),(0,1,0))));d=unit(A(-.5,-.3,.81));g=Fr(A(-112,-455,306),unit(np.cross((0,1,0),d)),np.cross(d,unit(np.cross((0,1,0),d))))
 if lod<3:disc('tempboss','castalu',g.o,[(0,0),(15.5,0),(15.5,28.6),(14.5,30),(0,30)],d,18,upto=2,tol=(.3,.8,.8,.8)[lod]);bolt('tempsensor',g.at(0,0,30),24,9,False,'brass',0,6,True);socket('templug','plasticgrey',g.at(0,0,37),21,21,26,7.8,11);tube('tempwire','cableblack',[g(-3,0,38),g(-3,-2,50),g(-10,-16,62),g(-34,-20,60)],3.,n=5,k=8,upto=1) if 0 else None
 # thermostat seat, ears, neck with its steel pipe
 box('thermofoot','castalu',(130,-448,246),30,40,38,6,edge=1.5 if lod<1 else 0,n=2 if lod<1 else 1);disc('thermohouse','castalu',(134,-474,273),[(0,0),(22,0),(27,3),(30,8),(32,14),(32,31),(0,31)] if lod<2 else [(0,0),(25,0),(32,14),(32,31),(0,31)],(0,0,1),28,tol=(.4,.8,.8,.8)[lod])
 for j,a in enumerate((3.35,.21,1.78)):lug(f'thermoear{j}','castalu',Fr((134+40*cos(a),-474+40*sin(a),280),(1,0,0),(0,1,0)),10,24,12,2,lead=0,shut=True);u=A(cos(a),sin(a),0);box(f'thermoweb{j}','castalu',(134+32*cos(a),-474+32*sin(a),281),20,18,22,1,x=u,y=np.cross((0,0,1),u),n=1,upto=1)
 a=3.35;t=np.linspace(0,2*pi,(73,31,17,13)[lod])[:-1];dd=lambda c:np.angle(np.exp(1j*(t-c)));r=33+17*np.exp(-(dd(a)/.30)**2)+17*np.exp(-(dd(a-pi)/.30)**2);slab('neckflange','blackcast',loopz(np.stack([r*np.cos(t),r*np.sin(t)],1)),8,Fr((134,-474,304.2),(1,0,0),(0,1,0)),b=1.4 if lod<1 else 0,tol=(.18,.8,.6,1.)[lod])
 for j,c in enumerate((a,a-pi)):bolt(f'neckbolt{j}',Fr((134+40*cos(c),-474+40*sin(c),312.2),(1,0,0),(0,1,0)),10,8,True,'boltzinc',0)
 disc('neckdome','blackcast',(134,-474,311),[(0,0),(28,0),(26.6,10),(25.8,30),(22.4,42),(15.4,50),(7,53.4),(0,54)] if lod<2 else [(0,0),(28,0),(25.8,30),(15.4,50),(0,54)],(0,0,1),28,tol=(.35,.8,.7,.7)[lod])
 d=unit(A(.22,-1,.10));o=A(134,-474,342);tube('neckarm','blackcast',[o,o+d*37],21.2,n=14,k=2,soft=False);disc('neck','pipemouth',o,[(19.6,30),(19.6,72),(20.6,74.5),(20.6,77),(19.6,79.5),(19.6,88),(18,88.6),(16.4,87.6),(16.4,60),(0,60)] if lod<2 else [(18.6,30),(18.6,72),(20,76),(18.6,88),(16.4,88),(16.4,70),(0,70)] if lod<3 else [(18.6,30),(19,88),(0,84)],d,28,tol=(.35,.7,.6,.5)[lod])
def fuelrail(s,n):
 "After fuel_rail0.png: narrow plated pressing, stepped along one edge, a cup under it for every injector, two tabs screwed to bosses of the manifold."
 y0,y1=(RUN(s,0)-46,RUN(s,3)+13) if s>0 else (RUN(s,0)-14,RUN(s,3)+16);E=[(10,y0),(10,y1),(-10,y1)];w=[(-10,RUN(s,3)-14),(-21,RUN(s,3)-22),(-21,RUN(s,2)+42),(-10,RUN(s,2)+33),(-10,RUN(s,2)-16),(-21,RUN(s,2)-24),(-21,RUN(s,1)+42),(-10,RUN(s,1)+33),(-10,RUN(s,1)-18),(-21,RUN(s,1)-26),(-21,RUN(s,0)+42),(-10,RUN(s,0)+33)]
 L=ccw([(s*(142+x),y) for x,y in E+w+[(-10,y0)]]);slab(f'rail{n}','raildull',rounded(L,[2.5 if lod<1 else 1.]*len(L),2 if lod<1 else 1),11,Fr((0,0,339),(1,0,0),(0,1,0)),b=1.6 if lod<1 else .8 if lod<2 else 0,tol=(.15,.6,1.15,1.)[lod])
 for j in range(4 if lod<3 else 0):disc(f'railcup{n}{j}','raildull',(s*142,RUN(s,j),322),[(0,0),(8.75,0),(8.75,.8),(7.6,2),(7.6,17.4),(0,17.4)] if lod<1 else [(0,0),(8.4,0),(8.4,17.4),(0,17.4)],(0,0,1),14,upto=2,share='railcup')
 for j,y in enumerate(((-399,-96) if s>0 else (-381,-181)) if lod<3 else ()):
  f=Fr((s*(115.5 if s>0 else 118),y,343),(1,0,0),(0,1,0));lug(f'railboss{n}{j}','plasticmatt',f.at(0,0,-53),8.4,52.4,12,2,lead=0,shut=True);disc(f'railbush{n}{j}','brassplate',f.at(0,0,-1).o,[(6,-2),(6,.9),(0,.9)],(0,0,1),12,upto=1);slab(f'railtab{n}{j}','raildull',rounded(ccw([(s*q,p) for q,p in((18,-10),(18,10),(-7,8),(-12,0),(-7,-8))]),[1,1,6,6,6][::1 if s>0 else -1],3 if lod<1 else 1),2.2,f,b=.4 if lod<1 else 0,upto=2);bolt(f'railbolt{n}{j}',f.at(0,0,2.2),8,6,True,'boltyellow',0,8)
def pressuresensor():
 """After ford_cm5229.png (from above), _b, _c, _d: 3F2Z-9G756-AC, a thick black moulding held by two bolts through brass bushes, a round cap with the hose nozzle, four-pin plug housing with its latch opposite.
 Scale: the bush holes are 88 pixels for the 6.6 mm of an M6 bolt, which makes it 59.4 mm wide; a shop prints 2.33 inches."""
 f=Fr((-142,-318,349.6),(0,1,0),(-1,0,0));o=[(-14.5,-15.6),(14.5,-15.6),(30.2,-4),(30.2,4),(14.5,15),(-14.5,15),(-30.2,4),(-30.2,-4)]
 slab('regulator','plastic',rounded(o,[2,2,7,7,2,2,7,7],3 if lod<1 else 1),13.6,f,b=.8 if lod<1 else 0,tol=(.3,.7,.8,1.)[lod])
 solid('regbody','plastic',f,[(ring(21,35,1.6,1)+[-1.6,2.2],10),(ring(21,35,1.6,1)+[-1.6,2.2],16.2)],2,tol=.8)
 if lod<3:
  for j,s in enumerate((-1,1)):disc(f'regbush{j}','brassplate',f(s*20.5,0,8),[(6.9,0),(6.9,6),(0,6)],f.z,12,upto=1);bolt(f'regscrew{j}',f.at(s*20.5,0,14),8,5,True,'boltzinc',0,8)
  disc('regcap','plastic',f(-3.4,-1.7,14),[(7.4,0),(7.1,13),(6.2,14),(0,14)],f.z,16,upto=2);disc('regnozzle','plastic',f(-3.4,-4,20.5),[(0,0),(3.8,0),(3.8,19.8),(4.4,20.2),(3.9,25.6),(2.7,25.6),(2.6,19),(0,19)] if lod<2 else [(0,0),(4,0),(4,25.6),(0,25.6)],-f.y,12,upto=2)
  p=Fr(f(-2.5,18,10),f.x,-f.z);socket('regplug','plastic',p,28,17,26,5.,13);box('reglatch','plastic',f(-2.5,33.5,18),13.5,17,3.2,1.,x=f.x,y=f.y,n=1,upto=2);box('regconn','plasticgrey',p(0,0,15),24,13,26,2,x=p.x,y=p.y,n=1,upto=2)
  tube('regwire','loom',[p(0,0,38),p(0,0,50),p(6,16,50),p(20,32,24),p(26,33,14)],3.4,n=6,k=6,upto=1)
def throttlesensor():
 "After throttle_sensor.png (.11 mm a pixel): flat black block on the end of the throttle shaft with a round shoulder, two ears with cross screws, plug on one side."
 f=Fr(T_(160,46,0),(-1,0,0),(0,0,1));box('sensorboss','throttlealu',T_(160,38,-33),30,20,66,8,edge=1.5,upto=2)
 L=rounded([(-17,-15),(4,-15),(6,-25),(17,-25),(19,-13),(19,13),(17,25),(6,25),(4,15),(-17,15)],[4,2,5,5,4,4,5,5,2,4],3 if lod<1 else 1);solid('sensor','plastic',f,[(L,0),(L,5),(ring(35,29,5,3 if lod<1 else 1)+[1,0],5.2),(ring(35,29,5,3 if lod<1 else 1)+[1,0],15),(ring(32,26,5,3 if lod<1 else 1)+[1,0],17)] if 0 else [(L,0),(L,6.6),(L*[.97,.985],8)],3,tol=(.25,.7,.8,1.)[lod])
 q=ring(35,29,5,3 if lod<1 else 1)+np.array([1,0]);solid('sensorbody','plastic',f,[(q,4),(q,16),(q*.94,17.6)] if lod<2 else [(q,4),(q,17.4)],3,tol=(.3,.8,.8,1.)[lod])
 if lod<3:
  disc('sensorhub','plastic',f(6,0,16),[(0,0),(9.6,0),(9.6,3.4),(8.6,4.4),(0,4.4)],f.z,18,upto=1);g=Fr(f(-14,-1,8.6),f.y,np.cross(-f.x,f.y));socket('sensorplug','plastic',g,20,14,24,3,11);box('sensorconnector','plasticgrey',g(0,0,14),16.6,10.6,22,2,x=g.x,y=g.y,n=1,upto=1)
  for j,z in enumerate((-20,20)):screwx(f'sensorbolt{j}',f.at(11.5,z,8 if lod<1 else 7.6),4.4,3.)
def manifoldribs():
 "After intake_runners.png: two thin ribs from front to back over all pipes, joined to the raised frame of the mouth, brass-lined posts at its four corners, webs down from them."
 for s,n in((1,0),(-1,1)):
  for k,(a,b) in enumerate(((-438,-224),(-120,-52))):box(f'runrib{n}{k}','plasticmatt',(s*37,(a+b)/2,350),3 if lod<2 else 5,b-a,56,.6,n=1,upto=2,edge=.6 if lod<1 else 0)
  for k,y in enumerate((-45,45)):
   lug(f'mouthpost{n}{k}','plasticmatt',Fr((s*61,MY+y,352),(1,0,0),(0,1,0)),8.6,34.4,12,2,lead=0,shut=True)
   if lod<3:u=unit(A(s*.8,np.sign(y)*.6,0));box(f'mouthweb{n}{k}','plasticmatt',(s*49,MY+y*.8,356),24,3,29,.4,x=u,y=np.cross((0,0,1),u),n=1,upto=1)
def cablebracket():
 "After cable_bracket.jpg: long black pressing standing in front of the cast head, two large holes (the brake hose goes through one), a gutter along its lower edge at one end, a rolled lip under the other, end bent over with a hole, one tubular post to the casting, two straps bolted on top."
 f=Fr(T_(-65,-79,-14),(1,0,0),(0,0,1));f=f if f.z[1]<0 else Fr(f.o,f.x,f.y) # c = forward
 k=2 if lod<1 else 1;H=lambda x,y,r:np.stack([x+r*np.cos(np.linspace(0,2*pi,(19,11,7,5)[lod])),y+r*np.sin(np.linspace(0,2*pi,(19,11,7,5)[lod]))],1);L=[(-132,-17),(-128,-36),(-52,-36),(-22,-15),(16,-22),(52,-43),(96,-41),(108,-14),(108,27),(30,40),(-16,19),(-110,23)]
 slab('cablebracket','bracketblack',rounded(L,[4,6,10,14,14,12,12,5,5,12,12,6],k),2.6 if lod<2 else 5,f.at(0,0,0 if lod<2 else -1.2),b=.5 if lod<1 else 0,holes=[H(32,16,20),H(85,-4,18)] if lod<3 else [],tol=(.2,.8,.9,1.2)[lod])
 S=ring(74,2.6 if lod<2 else 4,.8,1)
 with part('cablegutter'):along('r','bracketblack',S,np.array([f(-90,-34.6,1.3),f(-90,-36.5,2.8),f(-90,-37,5),f(-90,-37,17),f(-90,-36.2,19.8),f(-90,-34,21.5),f(-90,-31,22),f(-90,-26,22)]),f.x,True,least=((8,4),(4,4),(3,4),(3,4))[lod],tol=(.2,.7,.7,.7)[lod])
 with part('cablelip'):along('r','bracketblack',ring(40,2.6 if lod<2 else 4,.8,1),np.array([f(74,-41,1.3),f(74,-43,5),f(74,-40,12),f(74,-33,15)]),f.x,True,least=((4,4),(3,4),(3,4),(3,4))[lod],tol=.7)
 e=Fr(f(107,6,2),f.z,f.y);slab('cableend','bracketblack',rounded([(0,-18),(17,-18),(17,18),(0,18)],[1,5,5,1],k),2.6 if lod<2 else 4,Fr(e.o,e.x,np.cross(f.x,e.x)),b=.4 if lod<1 else 0,holes=[H(9,0,3.6)[::2]] if lod<2 else [],upto=2)
 d=-f.z;disc('cablepost','bracketblack',f(4,2,0),[(0,-10),(3.6,-10),(3.6,-15.5),(5,-16),(7.4,-15.5),(7.4,36),(0,36)],d,16,upto=2)
 for j,x in enumerate((-38,14)):
  with part(f'cablestrap{j}',3):along('r','bracketblack',ring(19,2.6 if lod<2 else 4,.8,1),np.array([T_(x,-83.2,8),T_(x,-83.2,38),T_(x,-79.6,46),T_(x,-70,48.4),T_(x,-2,48.4)]),(1,0,0),True,least=((8,4),(4,4),(3,4),(3,4))[lod],tol=(.2,.7,.7,.7)[lod])
  bolt(f'bracketbolt{j}',Fr(T_(x,-12,49.8)),8,6,True,'boltyellow',0,8)

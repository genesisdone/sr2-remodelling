"""Second pass over the small parts of the intake side, each after its own close photos: water crossover, thermostat neck, fuel rails with their cups and tabs, fuel pressure sensor, throttle position sensor, ribs and bosses of the manifold, cable bracket. Used by drivetrain.intake()."""
def crossover():
 "After crossover.png and intake_runners.png (.5 mm a pixel): square-sided cast pipe arching over the front of the manifold, two posts 112 mm apart on top (the alternator bracket is screwed on them), boss for the temperature sensor, foot with two ears on the passenger side, round thermostat seat with three ears."
 P=[(-146,-474,250),(-142,-473,270),(-124,-469,292),(-100,-462,322),(-80,-458,342),(-52,-457,350),(0,-457,351),(52,-457,350),(84,-460,340),(108,-472,318),(126,-484,296),(140,-490,276)]
 with part('crossover'):along('r','castalu',rounded([(-15,-15),(15,-15),(15,11),(8,17),(-8,17),(-15,11)],[4,4,3,5,5,3],3 if lod<1 else 1),path(P,21),(0,1,0),True,least=((9,8),(7,6),(5,4),(4,4))[lod],tol=(.4,.9,1.,1.)[lod])
 for j,x in enumerate((-56,56)):disc(f'crosspost{j}','castalu',(x,-459,350),[(0,0),(12,0),(11,12),(9.5,20),(9.5,36.9),(0,36.9)] if lod<2 else [(0,0),(11,0),(9.5,36.9),(0,36.9)],(0,0,1),14,upto=2,tol=(.5,.8,.8,.8)[lod])
 disc('crossend','castalu',(-146,-474,232),[(0,-2.6),(14,0),(26,0),(27.4,1.4),(27.4,12),(24,18),(20,28),(14,33),(0,34)] if lod<2 else [(0,-2.6),(14,0),(27,0),(27,14),(16,32),(0,34)],(0,0,1),22,tol=(.5,.8,.8,.8)[lod])
 for j,(x,y) in enumerate(((-178,-488),(-112,-492))):
  u=unit(A(x+146,y+474,0));f=Fr((x,y,232),(1,0,0),(0,1,0));lug(f'crosslug{j}','castalu',f,11,12,12,2,lead=0,shut=True);box(f'crossarm{j}','castalu',(x*.62-146*.38,y*.62-474*.38,232.4),30,17,10.6,2,x=u,y=np.cross((0,0,1),u),edge=1 if lod<1 else 0,n=1,upto=2);bolt(f'crossbolt{j}',f.at(0,0,12),10,8,True,'boltzinc',0)
 # sensor boss with the coolant temperature sensor
 g=Fr((-104,-470,322),(0,1,0),unit(np.cross((-.62,-.35,.7),(0,1,0))));d=unit(A(-.5,-.3,.81));g=Fr(A(-112,-466,306),unit(np.cross((0,1,0),d)),np.cross(d,unit(np.cross((0,1,0),d))))
 if lod<3:disc('tempboss','castalu',g.o,[(0,0),(13,0),(13,18),(12,19.4),(0,19.4)],d,16,upto=2);bolt('tempsensor',g.at(0,0,19.4),19,7,False,'brass',0,6,True);socket('templug','plasticgrey',g.at(0,0,24),17,13,22,3,9);tube('tempwire','cableblack',[g(-3,0,38),g(-3,-2,50),g(-10,-16,62),g(-34,-20,60)],3.,n=5,k=8,upto=1) if 0 else None
 # thermostat seat, ears, neck with its steel pipe
 disc('thermohouse','castalu',(140,-490,238),[(0,0),(27,0),(29,3),(30,30),(32,38),(32,66),(0,66)] if lod<2 else [(0,0),(29,0),(32,40),(32,66),(0,66)],(0,0,1),28,tol=(.4,.8,.8,.8)[lod])
 for j,a in enumerate((2.75,-.39,1.18)):lug(f'thermoear{j}','castalu',Fr((140+40*cos(a),-490+40*sin(a),280),(1,0,0),(0,1,0)),10,24,12,2,lead=0,shut=True);u=A(cos(a),sin(a),0);box(f'thermoweb{j}','castalu',(140+32*cos(a),-490+32*sin(a),281),20,18,22,1,x=u,y=np.cross((0,0,1),u),n=1,upto=1)
 a=2.75;t=np.linspace(0,2*pi,(61,31,17,13)[lod])[:-1];dd=lambda c:np.angle(np.exp(1j*(t-c)));r=33+17*np.exp(-(dd(a)/.30)**2)+17*np.exp(-(dd(a-pi)/.30)**2);slab('neckflange','blackcast',loopz(np.stack([r*np.cos(t),r*np.sin(t)],1)),8,Fr((140,-490,304.2),(1,0,0),(0,1,0)),b=1.4 if lod<1 else 0,tol=(.3,.8,.6,1.)[lod])
 for j,c in enumerate((a,a-pi)):bolt(f'neckbolt{j}',Fr((140+40*cos(c),-490+40*sin(c),312.2),(1,0,0),(0,1,0)),10,8,True,'boltzinc',0)
 disc('neckdome','blackcast',(140,-490,311),[(0,0),(28,0),(26.5,8),(25.5,20),(22,31),(15,39),(7,42.4),(0,43)] if lod<2 else [(0,0),(28,0),(25.5,20),(15,39),(0,43)],(0,0,1),28,tol=(.35,.8,.7,.7)[lod])
 d=unit(A(.22,-1,.10));o=A(140,-490,333);tube('neckarm','blackcast',[o,o+d*37],20.5,n=14,k=2,soft=False);disc('neck','pipemouth',o,[(18.6,30),(18.6,72),(20,74.5),(20,77),(18.6,79.5),(18.6,88),(17,88.6),(16.4,87.6),(16.4,60),(0,60)] if lod<2 else [(18.6,30),(18.6,72),(20,76),(18.6,88),(16.4,88),(16.4,70),(0,70)] if lod<3 else [(18.6,30),(19,88),(0,84)],d,28,tol=(.35,.7,.6,.5)[lod])
def fuelrail(s,n):
 "After fuel_rail0.png: narrow plated pressing, stepped along one edge, a cup under it for every injector, two tabs screwed to bosses of the manifold."
 y0,y1=RUN(s,0)-26,RUN(s,3)+26;E=[(7,y0),(7,y1),(-7,y1)];w=[(-7,RUN(s,3)-14),(-12,RUN(s,3)-22),(-12,RUN(s,2)+26),(-7,RUN(s,2)+18),(-7,RUN(s,2)-16),(-12,RUN(s,2)-24),(-12,RUN(s,1)+24),(-7,RUN(s,1)+16),(-7,RUN(s,1)-18),(-11,RUN(s,1)-26),(-11,RUN(s,0)+22),(-7,RUN(s,0)+14)] if lod<2 else []
 L=ccw([(s*(142+x),y) for x,y in E+w+[(-7,y0)]]);slab(f'rail{n}','raildull',rounded(L,[2.5 if lod<1 else 1.]*len(L),2 if lod<1 else 1),11,Fr((0,0,320),(1,0,0),(0,1,0)),b=1.6 if lod<1 else .8 if lod<2 else 0,tol=(.15,.6,.8,1.)[lod])
 for j in range(4 if lod<3 else 0):disc(f'railcup{n}{j}','raildull',(s*142,RUN(s,j),303),[(0,0),(9.6,0),(9.6,3),(8.6,4.4),(8.6,14),(10.4,17.4),(0,17.4)] if lod<1 else [(0,0),(9.4,0),(9.4,17.4),(0,17.4)],(0,0,1),14,upto=2,share='railcup')
 for j,y in enumerate(((-316,-116) if s>0 else (-368,-168)) if lod<3 else ()):
  f=Fr((s*121,y,324),(1,0,0),(0,1,0));lug(f'railboss{n}{j}','plasticmatt',f.at(0,0,-34),8.4,33.4,12,2,lead=0,shut=True);disc(f'railbush{n}{j}','brassplate',f.at(0,0,-1).o,[(0,-2),(6,-2),(6,.9),(0,.9)],(0,0,1),12,upto=1);slab(f'railtab{n}{j}','raildull',rounded(ccw([(s*q,p) for q,p in((22,-10),(22,10),(-4,8),(-9,0),(-4,-8))]),[1,1,6,6,6][::1 if s>0 else -1],3 if lod<1 else 1),2.2,f,b=.4 if lod<1 else 0,upto=2);bolt(f'railbolt{n}{j}',f.at(0,0,2.2),8,6,True,'boltyellow',0,8)
def pressuresensor():
 "After fuel_pressure_regulator0.png: flat six-sided plate held by two screws on the passenger side rail, black moulded body with a nozzle on its side and a plug."
 f=Fr((-142,-268,331),(0,1,0),(-1,0,0));L=rounded([(-14,-15),(12,-15),(31,-5),(31,5),(14,15),(-12,15),(-31,5),(-31,-5)],[3,3,6,6,3,3,6,6],3 if lod<1 else 1);slab('regulator','raildull',L,2.6 if lod<2 else 4,f.at(0,0,.1),b=.4 if lod<1 else 0,tol=(.2,.7,.8,1.)[lod])
 for j,s in enumerate((-1,1)):screwx(f'regscrew{j}',f.at(s*25,0,2.7),4.6,3.) if lod<3 else None
 solid('regbody','plastic',f,[(ring(28,25,5,3 if lod<1 else 1),2),(ring(28,25,5,3 if lod<1 else 1),24),(ring(24,21,5,3 if lod<1 else 1),27),(ring(24,21,5,3 if lod<1 else 1),36),(ring(21,18,4,3 if lod<1 else 1),38)] if lod<2 else [(ring(28,25,5,1),2),(ring(25,22,5,1),37)],3,tol=(.4,.8,.9,1.)[lod])
 if lod<3:
  disc('regnozzle','plastic',f(13,0,16),[(0,-3),(6.4,-3),(6.4,5),(4.6,6),(4.6,14),(5.6,15.6),(4.6,22),(3,22),(3,17),(0,17)] if lod<2 else [(0,-3),(6,-3),(5.2,22),(0,22)],f.x,12,upto=2);g=Fr(f(-11,0,20),f.y,np.cross(-f.x,f.y));socket('regplug','plastic',g,17,13,19,2.5,9)
  if 1:[box(f'regrib{j}','plastic',f(e,-13.4,3),2,2.4,20,.4,x=f.x,y=f.y,n=1,upto=2) for j,e in enumerate((-8,0,8))]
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
 with part('cablegutter'):along('r','bracketblack',S,np.array([f(-90,-34.6,1.3),f(-90,-37,5),f(-90,-37,17),f(-90,-34,21),f(-90,-26,22)]),f.x,True,least=((5,4),(4,4),(3,4),(3,4))[lod],tol=.7)
 with part('cablelip'):along('r','bracketblack',ring(40,2.6 if lod<2 else 4,.8,1),np.array([f(74,-41,1.3),f(74,-43,5),f(74,-40,12),f(74,-33,15)]),f.x,True,least=((4,4),(3,4),(3,4),(3,4))[lod],tol=.7)
 e=Fr(f(107,6,2),f.z,f.y);slab('cableend','bracketblack',rounded([(0,-18),(17,-18),(17,18),(0,18)],[1,5,5,1],k),2.6 if lod<2 else 4,Fr(e.o,e.x,np.cross(f.x,e.x)),b=.4 if lod<1 else 0,holes=[H(9,0,3.6)[::2]] if lod<2 else [],upto=2)
 d=-f.z;disc('cablepost','bracketblack',f(4,2,0),[(0,-10),(3.6,-10),(3.6,-15.5),(5,-16),(7.4,-15.5),(7.4,36),(0,36)] if lod<2 else [(0,-15),(7.4,-15),(7.4,36),(0,36)],d,16,upto=2)
 for j,x in enumerate((-38,14)):
  with part(f'cablestrap{j}',3):along('r','bracketblack',ring(19,2.6 if lod<2 else 4,.8,1),np.array([T_(x,-83.2,8),T_(x,-83.2,38),T_(x,-79.6,46),T_(x,-70,48.4),T_(x,-2,48.4)]),(1,0,0),True,least=((5,4),(4,4),(3,4),(3,4))[lod],tol=.7)
  bolt(f'bracketbolt{j}',Fr(T_(x,-12,49.8)),8,6,True,'boltyellow',0,8)

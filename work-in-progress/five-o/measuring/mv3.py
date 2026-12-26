import ast,re
F={}
def g(f):return F.setdefault(f,open(f,encoding='utf8',newline='').read().replace('\r\n','\n'))
CR={f:b'\r\n' in open(f,'rb').read() for f in('drivetrain.py','engineparts.py','beltparts.py','intakeparts.py','enginetop.py','carlib.py','cast/v8manifold.py','cast/v8block.py','cast/v8cover.py')}
def r(f,a,b,c=1):
 s=g(f);assert s.count(a)==c,(f,a[:80],s.count(a));F[f]=s.replace(a,b)
def cut(f,a,b,new): # from text a up to text b
 s=g(f);i=s.index(a);j=s.index(b,i);F[f]=s[:i]+new+s[j:]
# --- carlib: a casting may be laid anywhere
r('carlib.py',"move=None,mirror=False,kinds=None):","move=None,mirror=False,kinds=None,place=None):")
r('carlib.py',"   if move is not None:P=P+np.asarray(move,float)","   if move is not None:P=P+np.asarray(move,float)\n   if place is not None:P=place(P)")
# --- engine: heads
r('enginetop.py',"RUN=lambda s,j:CYL(s,j)+s*22.","RUN=lambda s,j:CYL(s,j)+s*7.5");r('enginetop.py',"COIL=lambda s,j:CYL(s,j)-s*22.","COIL=lambda s,j:CYL(s,j)-s*31.")
cut('drivetrain.py',"  # the intake face lies flat under","  cover(s,n)","""  # one casting for both sides (cast/v8head.py), turned round on the passenger's bank
  castpart(f'head{n}','headalu','v8head',place=(lambda P:np.stack([(P[:,0]+P[:,2]+227)*S2,P[:,1],(P[:,2]+227-P[:,0])*S2],1)) if s>0 else (lambda P:np.stack([-(P[:,0]+P[:,2]+227)*S2,-479-P[:,1],(P[:,2]+227-P[:,0])*S2],1)))
  a=len(parts)
""")
r('drivetrain.py',"  cover(s,n)\n","  cover(s,n);covered(a,s)\n")
r('drivetrain.py'," timingcover();enginesensors();blockside()\n",""" castpart('timing','castalu','v8cover')
 for j,(x,y,_,k) in enumerate(((275,163,24,1),(392,272,20,0),(479,406,18,0),(583,487,17,0),(860,160,21,1),(752,274,20,0),(733,402,20,0),(1078,372,22,1),(968,483,21,1),(797,599,16,0),(766,745,19,1),(120,370,24,1),(175,487,19,0),(355,601,14,0),(378,742,19,1)) if lod<3 else ()): # the same pixels of longblock_front.png as in cast/v8cover.py
  o=A(-1.2+(x-569)*.61407,-539. if k else -535.,102.6-(y-483)*.61407);bolt(f'tbolt{j}',FW_(*o),10 if not k else 13,8,True,'boltzinc',0,10)
  if k and lod<2:disc(f'tstud{j}','boltzinc',o+A(0,-8,0),[(0,-1),(4,-1),(4,13),(3.2,14),(0,14)] if lod<1 else [(4,-1),(4,14),(0,14)],(0,-1,0),12 if lod<1 else 6,upto=1,share='tstud')
 enginesensors()
""")
r('drivetrain.py',"(0,-546,0),[(50,-2),(50,11),(42,11),(39,4),(0,4)]","(0,-536,0),[(32.5,-1),(32.5,8),(30,8.6),(27,6),(24.6,6),(24.2,3),(0,3)]")
r('drivetrain.py',"def engine():","""def covered(a,s):
 "The cam cover as read off its own photo, brought onto the edge of the real casting: 134 over the gasket, 15 mm off the middle of the bank, a little wider and flatter."
 f=bank(s);R=np.stack([f.x,f.y,f.z]);W=lambda q:np.array([q[0]-s*27.,(q[1]-27)*1.07+15,361+(q[2]-333)*.81])
 for n,i,j in parts[a:]:
  P=(np.array(V[i:j])-f.o)@R.T
  if n.startswith('coil'):continue
  if re.match(r'cover(lip)?\\d$',n):P=np.array([W(q) for q in P])
  else:o=np.array([P[:,0].mean(),P[:,1].mean(),P[:,2].min()]);P=P+(W(o)-o)
  V[i:j]=(f.o+P@R).tolist()
def engine():""")
if 'import re' not in g('drivetrain.py').split('def ')[0]:F['drivetrain.py']=g('drivetrain.py').replace("def bank(s","import re\ndef bank(s",1)
# breather, cap, dipstick
r('drivetrain.py'," g=bf(1,-252,15,420);d=unit(-g.y+g.z*.12);"," a_=len(parts);g=bf(1,-252,15,420);d=unit(-g.y+g.z*.12);")
r('drivetrain.py'," f=bf(1,-368,15,420);oilcap(Fr(f.o+f.z*21,f.x,f.y))\n"," f=bf(1,-368,15,420);oilcap(Fr(f.o+f.z*21,f.x,f.y));q=B(1,-368+27.,(15-27)*1.07+15,361+(420-333)*.81)-B(1,-368,15,420)\n for n,i,j in parts[a_:]:V[i:j]=(np.array(V[i:j])+q).tolist()\n")
r('drivetrain.py',"h=b_(-243,120,360)","h=b_(-246,117,392)");r('drivetrain.py',"b_(-246,91,190),b_(-245,94,262),b_(-244,104,306),h]","b_(-246,92.5,196),b_(-246,93.6,264),b_(-246,103,306),b_(-246,112,345),h]")
r('drivetrain.py',"w=b_(-243,126,380)","w=b_(-246,125,414)");r('drivetrain.py',"Fr(b_(-246,97,292),","Fr(b_(-250,107.4,307),");r('drivetrain.py',"b_(-246,82,280),12,2,21","b_(-248,106,296),12,2,9")
# --- coils stand upright in the wells of the inlet face
r('enginetop.py',"g=bf(s,COIL(s,j),-73,352)","g=Fr(A(s*177.,COIL(s,j)-1.,329.),(0,-s*1.,0),(s*1.,0,0))",2)
cut('enginetop.py',"  tube(f'coilwire{n}{j}'","def ironmanifold","""  y=e[1];tube(f'coilwire{n}{j}','cableblack',([e+d*5,e+d*14] if lod<2 else [e+d*5])+([(124,y-6,392),(158,y-8,404),(196,y-6,396),(232,y,358)] if s>0 else [(-225,y+16,392),(-222,y+30,384),(-209,y+38,372)]),3.6,n=6 if lod<2 else 4,k=14 if lod<2 else 7,upto=2,lean=(.5,.5,1.7,1.7)[lod])
""")
# --- exhaust manifolds: ports 41 over the gasket, bolts on the slant as the head has them
F['enginetop.py']=g('enginetop.py').replace("(112,238)","(112,238)")
s=g('enginetop.py');i=s.index("def ironmanifold");j=s.index("def intakehead");q=s[i:j]
q=q.replace("-30,112,238),(CYL(s,0),122,236),(CYL(s,1),126,232),(CYL(s,2),128,228),(CYL(s,3)-12,130,221),(-76,131,221)","-30,112,244),(CYL(s,0),122,242),(CYL(s,1),126,238),(CYL(s,2),128,233),(CYL(s,3)-12,130,225),(-76,131,223)").replace("((0,84,262),(0,96,260),(5,110,.5*(e_+262)),(8,124,e_+2))","((0,88,268),(0,99,266),(5,112,.5*(e_+268)),(8,125,e_+2))").replace("q=ring(52,40,18,","q=ring(46,42,19,")
a=q.index("L=rounded([(-49,-13)");b=q.index("\n",a);q=q[:a]+"L=stubplate_(s,2 if lod<1 else 1)"+q[b:]
q=q.replace("for i_,e in enumerate((-38,38)):bolt(f'stubnut{n}{j}{i_}',g.at(e,0,9)","for i_,e in enumerate((-1,1)):bolt(f'stubnut{n}{j}{i_}',g.at(*STUBS(s,e),9)")
F['enginetop.py']=s[:i]+"""STUBS=lambda s,e:((e*15.) if s>0 else -e*15.,-e*30.) # the two bolts of a port: upper one ahead of it, lower one behind (longblock_left.png), the other way round on the turned head
def stubplate_(s,n):
 "Slanting plate round port and bolts."
 from math import cos,sin
 P=[(27*cos(t),25.5*sin(t)) for t in np.linspace(0,2*pi,25)]+[(STUBS(s,e)[0]+10.5*cos(t),STUBS(s,e)[1]+10.5*sin(t)) for e in(-1,1) for t in np.linspace(0,2*pi,17)];L=hull(P);L=L[thin(np.concatenate([L,L[:1]])[:,None],.35 if n>1 else 1.2)[:-1]];return loopz(L)
"""+q+s[j:]
# --- sensors
r('engineparts.py',"('cranksensor',(-112,-538,-14),(.55,0,.835),5.6,[(-158,-586,-42),(-168,-580,-10),(-164,-566,24),(-161,-552,50),(-162,-549,90),(-170,-550,118),(-194,-551,146),(-204,-553,214),(-208,-553,246),(-198,-550,280),(-172,-525,306),(-171,-462,326)])","('cranksensor',(-130.5,-522,2.7),(0,0,-1),5.6,[(-166,-520,72),(-158,-522,96),(-160,-524,122),(-196,-522,150),(-222,-522,190),(-236,-522,222),(-226,-510,262),(-212,-486,320),(-206,-462,352)])")
r('engineparts.py',"('camsensor',(226,-534,196),(.8,0,-.6),8.3,[(234,-610,218),(224,-606,248),(226,-585,288),(238,-538,318),(244,-452,308)])","('camsensor',(244,-544,238),(-.38,0,-.925),8.3,[(246,-610,258),(238,-600,284),(222,-576,316),(222,-540,336),(240,-452,332)])")
r('engineparts.py',"f=Fr(A(*o),x,np.cross((0,-1,0),x))","f=Fr(A(*o),x,np.cross((-1,0,0) if k else (0,-1,0),x))",1)
# --- pump, pulley, tensioner on the places of the bare engine
r('engineparts.py',"f=FW_(10,-551,177);H=[radians(q) for q in(90,193,301,365)]","f=FW_(22,-551,170.6);H=[radians(q) for q in(184,287,395,459)]");r('engineparts.py',"for q in(118,164,247)]","for q in(212,258,341)]");r('engineparts.py'," a=radians(141);g="," a=radians(235);g=");r('engineparts.py',"f=FW_(10,Y,177)","f=FW_(22,Y,170.6)")
r('engineparts.py',"H=(-114.,60.);W_=np.deg2rad(97.2-174.3)","H=(-120.6,84.2);W_=np.deg2rad(91.5-174.3)")
r('drivetrain.py',"(0,360,30.5,1),(-174,246,38,1),(-222,-4,50,1),TP,(10,177,67,-1)]","(0,337,30.5,1),(-160,254,38,1),(-222,-4,50,1),TP,(22,170.6,67,-1)]");r('drivetrain.py',"TP=(-125,149,38,-1)","TP=(-122.9,173.9,38,-1)")
r('drivetrain.py',"(-174,-603.6,246)","(-160,-610.6,254)");r('drivetrain.py',"[(0,0),(22,0),(18,3),(15,10.6),(0,10.6)]","[(0,-4),(13,-4),(13,3.6),(0,3.6)]")
r('drivetrain.py',"(1.25,)*3,(0,-611,332),(0,0,28)","(1.17,)*3,(0,-611,332),(0,0,5)");r('drivetrain.py',"(1.125,1.125,1.),(0,-561,387),(0,12.5,41.7)","(1.053,1.136,1.),(0,-561,387),(0,8.5,14.4)")
r('drivetrain.py',"body 1.25 times what it was","body 1.17 times what it was");r('drivetrain.py',"stand 117 mm apart","stand 110 mm apart");r('drivetrain.py',"axis 97 mm over","axis 91 mm over")
# --- intake
cut('drivetrain.py',"   c=MID(s,j);p=[","# plenum between the banks","");s=g('drivetrain.py')
s=s.replace("   # the two banks' runners lie side by side over the top, half a step apart\n","").replace("   # intake runner: black plastic tube from the far side of the plenum, over the top, into the head\n","")
F['drivetrain.py']=s
r('drivetrain.py'," q=ring(190,336,25,4);f=Fr((0,-174,0));lofted('plenum'","# plenum\n q=0;lofted('plenum'") if 0 else None
cut('drivetrain.py',"# plenum between the banks"," crossover();pressuresensor()","""# the moulded body: box, eight pipes, the scalloped feet with injector sockets and bolt bosses (cast/v8manifold.py)
 castpart('intakebody','plasticmatt','v8manifold')
 for s,n in((1,0),(-1,1)):
  for j,(x,y) in enumerate(((132,-390),(155,-332),(155,-232.5),(155,-134),(131,-63)) if lod<3 else ()):bolt(f'runbolt{n}{j}',Fr((s*x,y if s>0 else -479-y,291),(1,0,0),(0,1,0)),10,8,True,'boltyellow',0)
""")
F['drivetrain.py']=g('drivetrain.py').replace("# the moulded body"," # the moulded body",1) if "\n# the moulded body" in g('drivetrain.py') else g('drivetrain.py')
r('drivetrain.py'," for s,n in((1,0),(-1,1)):\n  # fuel rail and injectors\n  fuelrail(s,n)\n"," for s,n in((1,0),(-1,1)):\n  # fuel rail and injectors\n  a_=len(parts);fuelrail(s,n)\n")
r('drivetrain.py'," crossover();pressuresensor();manifoldribs()\n"," a_=len(parts);pressuresensor()\n for n,i,j in parts[a_:]:V[i:j]=(np.array(V[i:j])+RAILAT(-1)).tolist()\n crossover();manifoldribs()\n")
r('drivetrain.py',"def intake():","RAILAT=lambda s:A(s*38,s*13,33) # rail, injectors and pressure sensor were drawn over x 142; the sockets of the real foot are at 176, half an inch behind the port\ndef intake():")
r('drivetrain.py',"[(0,-26,352),(s*60,-24,352),(s*126,-26,346)]+([(192,-30,331),(237,-60,310),(243,-120,309),(243,-300,309),(243,-424,309)] if s>0 else [(-168,-60,334),(-171,-190,330),(-172,-300,330),(-171,-400,330),(-171,-424,332)])","[(0,17,356),(s*60,17,356),(s*126,14,356)]+([(200,-6,352),(238,-50,336),(243,-120,333),(243,-300,333),(243,-424,333)] if s>0 else [(-190,-12,362),(-206,-60,364),(-207,-190,362),(-207,-300,362),(-207,-424,362)])")
r('drivetrain.py',"(238,-433,297) if s>0 else (-171,-440,316)","(239,-433,321) if s>0 else (-207,-440,346)");r('drivetrain.py',"(0,-26,330),66,34,46","(0,19,334),66,34,46")
r('drivetrain.py',"[(142,-48,354),(136,-14,362),(90,-6,372),(-90,-6,372),(-138,-30,362),(-142,-100,354)]","[(180,-35,387),(174,4,394),(116,17,398),(-116,17,398),(-174,-22,394),(-180,-113,387)]")
# crossover: casting, screws, sensor, neck
cut('intakeparts.py'," P=[(-140,-462,272)"," # sensor boss with",""" castpart('crossover','castalu','v8crossover')
 for j,(x,y) in enumerate(((-156,-475),(160,-455),(91.3,-436))):bolt(f'crossbolt{j}',Fr((x,y,288),(1,0,0),(0,1,0)),10,8,True,'boltzinc',0)
""")
s=g('intakeparts.py');a=s.index(" g=Fr((-104,-470,322)");b=s.index("  if lod<3:disc('tempboss'") if "  if lod<3:disc('tempboss'" in s else s.index(" if lod<3:disc('tempboss'");e=s.index("bolt('tempsensor',g.at(0,0,30)",b);s=s[:a]+" d=unit(A(-.35,-.55,.76));g=Fr(A(-114,-432,322)-d*14,unit(np.cross((0,1,0),d)),np.cross(d,unit(np.cross((0,1,0),d))))\n if lod<3:"+s[e:]
a=s.index(" # thermostat seat, ears");b=s.index(" a=3.35;t=np.linspace",a);s=s[:a]+s[b:]
i=s.index("def fuelrail");h=s[:i].replace("134","128").replace("-474","-457").replace("(a,a-pi)","(a,a-pi)");F['intakeparts.py']=h+s[i:]
r('intakeparts.py',"f.at(0,0,-53),8.4,52.4,12,2,lead=0,shut=True)","f.at(0,0,-34),8.4,33.4,12,2,lead=0,shut=True)")
# --- castings
r('cast/v8manifold.py',"(-144,-452,292),(-136,-440,306),(-122,-414,326),(-107,-386,351),(-90,-368,368),(-62,-362,376),(0,-361,378),(62,-362,376),(90,-370,366),(106,-392,346),(114,-418,325),(122,-442,306)]","(-143,-453,290),(-132,-446,301),(-118,-429,317),(-105,-409,335),(-90,-390,350),(-62,-371,358),(0,-370,359),(62,-371,358),(88,-378,352),(104,-396,339),(113,-420,321),(121,-442,304)]")
r('cast/v8manifold.py',"(x,-362,372),(x,-362,428-24),13,1.,10.6),9)","(x,-370,352),(x,-370,400.8),12.6,1.,10.4),9)")
r('cast/v8manifold.py',"b=[(132,-390,58),(155,-332,17),(155,-232.5,17),(155,-134,17),(131,-63,58)]","b=[(132,-390,17),(155,-332,17),(155,-232.5,17),(155,-134,17),(131,-63,17)]")
r('cast/v8manifold.py'," C.add(box((0,-172,372),(55,50,22),20),8) # raised frame that carries the cast intake\n"," for s,yy in((1,(-386,-83)),(-1,(-394,-194))): # posts of the fuel rails, each with a thin web\n  for y in yy:\n   x=s*153.;C.add(cyl((x,y,FACE+4),(x,y,342),8.8,1.2,8.),5);d=1 if y<YM else -1;q=C.hit((x-s*44,y+d*30,430),(0,0,-1))\n   if q is not None:C.add(cap((x,y,330),q-A(0,0,3),2.4),3)\n")
r('cast/v8block.py',"FR=lambda x,y:((x-571)/1.48,(652-y)/1.48)","FR=lambda x,y:(-1.2+(x-569)/1.545,102.6-(y-483)/1.545)")
r('cast/v8block.py',"cyl((10,-484,177),(8,-436,166),64,9,52),16).add(cap((8,-440,150),(0,-392,104),44,26),18);C.cut(cyl((10,-490,177),(10,-446,177),51,2),2)","cyl((22,-484,170.6),(18,-436,162),66,9,54),16).add(cap((16,-440,148),(4,-392,104),44,26),18)")
r('cast/v8block.py',"for a,b in((-55,254),(55,254)):","for a,b in((-55,246),(55,246)):")
r('cast/v8block.py'," # rear face: broad flange"," for x,y in((587,282),(685,321),(505,376),(622,477)):a,b=FR(x,y);C.add(cyl((a,-484,b),(a,-456,b),10.5,1.),6);C.cut(cyl((a,-490,b),(a,-466,b),4.3,.3),.5)\n C.cut(cyl((22,-496,170.6),(22,-446,170.6),55.2,1.),1.2);C.cut(cyl((22,-450,170.6),(22,-428,170.6),38,6),4)\n # rear face: broad flange")
r('cast/v8cover.py'," a,b=P(792,655,-520)"," e=a+A(0,0,-17.7);C.add(cyl(e,e+A(22,0,0),8,1.2),6);C.cut(cyl(e-A(5,0,0),e+A(14,0,0),3.3,.3),.5) # hole of its bolt\n a,b=P(792,655,-520)")
for f,s in F.items():ast.parse(s);open(f,'w',encoding='utf8',newline='').write(s.replace('\n','\r\n') if CR[f] else s)
print('ok')

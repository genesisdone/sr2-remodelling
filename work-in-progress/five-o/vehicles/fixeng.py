def ed(p,L):
 s=open(p,encoding='utf8').read()
 for x,y in L:
  if s.count(x)!=1:print('MISS',p,s.count(x),x[:100]);continue
  s=s.replace(x,y)
 open(p,'w',encoding='utf8').write(s);compile(s,p,'exec')
ed('engineparts.py',[
("(a+b)/2+A(0,-1.5,0),float(np.linalg.norm(b-a)),5,6,1.5","(a+b)/2+A(0,1.5,0),float(np.linalg.norm(b-a)),5,9,1.5"),
# alternator: far levels keep one body from front shell to rear cover; no strap, straight cast lugs instead of tubes
("(74.4,(109 if lod<2 else 90))]","(74.4,(109 if lod<2 else 84)),*([(0,84)] if lod>1 else [])]"),
("tube(f'altleg{n}','castalu',[f(63.5*s,-62,-35),f(70*s,-64,-50),f(100*s,-66,-58),f(150*s,-80,-64)],11,n=8,k=6,upto=2,right=(0,1,0))","tube(f'altleg{n}','castalu',[f(63.5*s,-62,-33),f(63.5*s,-62,-86)],11,n=10,k=2,upto=2,soft=False)"),
("  g=Fr(f(0,108,-78),(1,0,0),(0,0,1));k=[(0,126,-57),(0,98,-57),(0,88,-68),(0,86,-150)]\n  with part('altstrap',2):along('p','castalu',np.array([(-17,-2.5),(17,-2.5),(17,2.5),(-17,2.5),(-17,-2.5)]),np.array([f(*q) for q in k]),(1,0,0),True,least=(4,5),tol=.2)\n",""),
("solid('altreg','plasticgrey',g,[(q,-1),(q,12),(q*.94,13.5)],2)","solid('altreg','plasticgrey',g,[(q,-6),(q,12),(q*.94,13.5)],2)"),
("'altcap','altcase',b.at(34,-34,0,.5),[(rounded(q,3,2) if 0 else rounded(q,[3]*6,2),-1)","'altcap','altcase',b.at(34,-34,0,.5),[(rounded(q,3,2) if 0 else rounded(q,[3]*6,2),-6)"),
("disc('altboot','bootred',p.o,[(14,-2),","disc('altboot','bootred',p.o,[(0,-6),(14,-6),"),
("[(0,-62),(58,-62),(58,6),(27,42),(27,50),(0,50)]","[(0,-62),(58,-62),(58,6),(27,42),(27,56),(0,56)]"),
("[(17,50),(17,62),(15.5,64),(0,64)]","[(0,44),(17,44),(17,62),(15.5,64),(0,64)]"),
("[(58,0),(58,22),(50,27),(41,25),(36,3.2),(0,3.2)]","[(0,-1),(58,-1),(58,22),(50,27),(41,25),(36,3.2),(0,3.2)]"),
("f.at(a,b,-44),9.5,42,12,1,shut=True)","f.at(a*.95,b*.95,-44),9.5,42,12,1,shut=True)"),
("bolt(f'steerbolt{j}',f.at(a,b,-2)","bolt(f'steerbolt{j}',f.at(a*.95,b*.95,-2)"),
("disc('steerfit','goldzinc',t.o,[(15,-3),","disc('steerfit','goldzinc',t.o,[(0,-9),(15,-9),"),
("at(0,0,-16),6.5,18,10,1);bolt(f'compscrew","at(0,0,-16),6.5,18,10,1,shut=True);bolt(f'compscrew"),
("rounded([(-22,-15),(8,-13),(13,0),(8,13),(-22,15)],[1,9,8,9,1],k),12,f.at(c[0],c[1],-2,a)","rounded([(-32,-15),(8,-13),(13,0),(8,13),(-32,15)],[1,9,8,9,1],k),12,f.at(c[0],c[1],-2,a)"),
("disc(f'mountstud{n}','boltzinc',(X,-322,Z),[(6,-2)","disc(f'mountstud{n}','boltzinc',(X,-322,Z),[(0,-8),(6,-8)"),
("box(f'mountplate{n}','castiron',(s*160,-326,-10),18 if lod<2 else 26","box(f'mountplate{n}','castiron',(s*(160 if lod<2 else 166),-326,-10),18 if lod<2 else 44"),
("flat(f'mountarm{n}',[(40,-70),(54,-66),(66,-8),(92,26),(84,48),(62,44),(40,4)],8)","flat(f'mountarm{n}',[(40,-70),(54,-66),(66,-8),(92,26),(84,48),(62,44),(40,4)],8,3)"),
("box(f'mountrubber{n}','rubber',(X,-322,Z+11),54,88,14,8,edge=0,n=2 if lod<2 else 1,upto=2)","box(f'mountrubber{n}','rubber',(X,-322,Z+11),54,88,18 if lod<2 else 24,8,edge=0,n=2 if lod<2 else 1,upto=3)"),
("[(24,76),(24,90),(20,96),(0,96)]","[(0,70),(24,70),(24,90),(20,96),(0,96)]"),
("disc('solenoid','galv',s_.o,[(0,0),(22,0)","disc('solenoid','galv',s_.o,[(0,-8 if lod>1 else 0),(22,-8 if lod>1 else 0)"),
(",f,28,tol=.8)\n for j in range(3):\n  a=pi/2",",f,28,tol=.8)\n for j in range(3):\n  a=pi/2"),
("disc('crankpulley','pulley',f.o,[(0,-14),(r,-14)","disc('crankpulley','pulley',f.o,[(0,-56),(27,-56),(27,-14),(r,-14)"),
("disc('oilcapneck','capblack',f.o,[(20,-24),(20,1)],f.z,16,upto=1)","disc('oilcapneck','capblack',f.o,[(20,-24),(20,1)],f.z,16 if lod<3 else 8,upto=3)"),
("K=(range(18),(0,1,3,4,6,8,10,12,14,16,17),(0,3,5,8,11,14,17),(0,4,8,11,14,17))[lod]","K=(range(18),(0,1,3,4,6,8,10,12,14,16,17),(0,1,4,6,8,11,13,16,17),(0,1,4,8,11,13,16,17))[lod]"),
("(.5,1.2,2.5,4)[lod],((len(K),n+1),(len(K),6),(5,5),(4,4))[lod])","(.5,1.2,2.,3)[lod],((len(K),n+1),(len(K),6),(7,5),(6,4))[lod])"),
("ring(284,468,18,3 if lod<2 else 1),6,Fr((0,-249,-64)","ring(284 if lod<2 else 292,468 if lod<2 else 476,18,3 if lod<2 else 1),6,Fr((0,-249,-64)"),
("(R*0,)","") if 0 else ("def blockside():","def blockside():")])
ed('enginetop.py',[
("Q=[(bi,-1),(bi,hi*.5)","Q=[(bi,-6),(bi,hi*.5)"),("(bo,ho*.5),(bo,-1)]","(bo,ho*.5),(bo,-6)]"),("np.where(q[:,1]>0,q[:,1]*t,q[:,1])","np.where(q[:,1]>0,q[:,1]*t,q[:,1])"),
("T=[(1,-38),(1,16)","T=[(1,-38 if lod<2 else -60),(1,16)"),
("18,16,9,5,x=g.x,y=g.y,n=2,upto=1)","18,16,9,5,x=g.x,y=g.y,n=2 if lod<2 else 1,upto=2)"),("  if lod<2:box(f'coilear{n}{j}'","  if lod<3:box(f'coilear{n}{j}'")])
ed('drivetrain.py',[("disc('drainseal','rubber',(122.6,-60,-150),[(13,-4)","disc('drainseal','rubber',(122.6,-60,-150),[(0,-16 if lod>1 else -4),(13,-16 if lod>1 else -4)"),
("16,10,6,z=.2,inn=1.5,deep=4.)","16,10,6,z=.2,inn=1.5,deep=4. if lod<2 else 12.)"),
# round runners and arched crossover after intake_runners.png / crossover.png
("along('r','plasticmatt',ring(48,40,11,6 if lod<1 else 3),lean_path(p,20,lean=.8),(0,1,0),True,least=((14,24),(5,7),(4,5),(3,4))[lod],tol=(.3,1.6,1.6,1.6)[lod])","along('r','plasticmatt',circle(23.5*(1,1.03,1.07,1.12)[lod],n=16 if lod<1 else 12),lean_path(p,20,lean=.8),(0,1,0),True,least=((14,16),(6,8),(5,6),(4,5))[lod],tol=(.3,1.4,1.6,1.6)[lod])"),
("path([(-146,-456,262),(-122,-468,252),(-84,-476,240),(0,-478,236),(84,-478,240),(118,-482,254),(140,-488,268)],15)","path([(-146,-456,262),(-126,-468,272),(-92,-484,304),(-48,-492,326),(20,-494,330),(62,-492,318),(100,-490,290),(140,-488,272)],17)"),
("for j,(x,z) in enumerate(((-52,236.5),(52,237))):bolt(f'crossbolt{j}',Fr((x,-493,z),(1,0,0),(0,0,1)),10,8,True,'boltzinc',0)","for j,x in enumerate((-46,46)):disc(f'crosspost{j}','castalu',(x,-492,318),[(11,0),(11,38),(9.5,40),(4,40),(4,34),(0,34)],(0,0,1),14,upto=1)\n for j,(x,y,z,d) in enumerate(((-168,-446,262,(-1,.0,0)),(-146,-478,250,(0,-1,0)))):lug(f'crosslug{j}','castalu',Fr(A(x,y,z)-A(*d)*22,(0,0,1),np.cross(d,(0,0,1))),12,24,12,1,lead=8,shut=True);bolt(f'crossbolt{j}',Fr(A(x,y,z)+A(*d)*2,(0,0,1),np.cross(d,(0,0,1))),10,8,True,'boltzinc',0)")])
s=open('drivetrain.py',encoding='utf8').read()
a=" # plenum between the banks with its lumps"
if 'runlug' not in s and a in s:
 s=s.replace(a,""" # scalloped foot of the manifold: a collar at every port, five long bolts a side with brass-lined bosses between them, injector sockets above (intake_runners.png)
 for s,n in((1,0),(-1,1)):
  c_=unit(B(s,0,-.963,-.268)-B(s,0,0,0))
  for j in range(5 if lod<2 else 0):
   g=Fr(A(s*150,-470+j*106+s*26,258),(0,1,0),np.cross((0,0,1),(0,1,0)));lug(f'runlug{n}{j}','plasticmatt',g,11,40,12,1,lead=16,shut=True);bolt(f'runbolt{n}{j}',g.at(0,0,40),10,8,True,'boltyellow',0)
  for j in range(4 if lod<2 else 0):o=A(s*142,-414+j*106+s*26,262);disc(f'injcup{n}{j}','plasticmatt',o,[(0,-14),(16,-14),(16,4),(13,8),(0,8)],(0,0,1),14 if lod<1 else 10,upto=1)
 for j,(x,y) in enumerate(((-58,-108),(58,-108),(-58,-236),(58,-236))):
  if lod<2:u=unit(A(-x,(MY-y)*1.0,0));box(f'mouthrib{j}','plasticmatt',A(x*1.25,MY+(y-MY)*1.25,372),46,5,30,1.5,x=u,y=np.cross((0,0,1),u),n=1,upto=1)
"""+a);open('drivetrain.py','w',encoding='utf8').write(s);compile(s,'d','exec')

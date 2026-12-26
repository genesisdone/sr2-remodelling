"""Four-speed automatic gearbox and drive shaft: two swappable assemblies. Origin = middle of the crankshaft in the joint face between engine and gearbox; front -y, driver's side +x, up +z.
Read from the 2003-07 parts drawings (page 7 of the file: gearbox pan, mount) and the photos gearbox, gearpan, gearmount, shaft in five-o-photos/parts."""
exec((D/'../../carlib.py').read_text(encoding='utf8'))
def gearbox():
 # bell: ribbed cone with an ear at every bolt, then the case with its cast webs
 n=98;t=np.linspace(0,2*pi,n+1);ear=lambda k:29*np.exp(-(((t*7/(2*pi)+.5)%1-.5)/.10)**2)*k
 prof=[(0,214,1),(14,214,1),(14.6,207,0),(60,196,.2),(110,172,.1),(168,142,0),(178,146,0),(196,146,0),(200,134,0)];low=1-.10*np.clip(-np.sin(t),0,1)
 lofted('bell','castalu',[np.stack([(r*low+ear(k))*np.cos(t),0*t+y,(r*low+ear(k))*np.sin(t)],1) for y,r,k in prof[::-1]+[(0,199,0),(60,184,0),(110,158,0),(154,112,0),(176,40,0)]],None,(1,1,.6,.4)[lod],((9,14),(9,14),(9,15),(8,13))[lod])
 disc('converter','convertersteel',(0,100,0),[(0,88),(20,88),(20,77),(92,77),(96,64),(126,64)]+[(126+22*np.sin(a),42+22*np.cos(a)) for a in np.linspace(.3927,pi/2,4)]+[(148,-2),(138,-12),(30,-12),(30,-80),(0,-80)],(0,-1,0),40,tol=1.)
 for j in range(4):a=pi/4+j*pi/2;disc(f'stud{j}','plugsteel',(118*cos(a),36,118*sin(a)),[(8,-4),(8,28),(0,28)],(0,-1,0),8,upto=1)
 for j in range(7):a=2*pi*j/7;q=226*(1-.1*max(0,-sin(a)));bolt(f'bellbolt{j}',Fr((q*cos(a),14,q*sin(a)),(1,0,0),(0,0,-1)),13,9,False,'boltzinc',0)
 for j in range(9):
  a=.35+2*pi*j/9
  if not 3.9<a<5.5:p=[(cos(a)*r,y,sin(a)*r) for y,r in((20,200),(70,192),(120,165),(170,141))];x=(-sin(a),0,cos(a));tube(f'bellrib{j}','castalu',p,7.5,n=4,k=4,upto=1,right=x)
 q=lambda w,h,z,r:ring(w,h,r,7)+[0,z];S=[(196,250,236,-10,70),(230,246,232,-10,70),(330,236,226,-10,66),(430,226,214,-6,64),(470,206,196,0,60),(486,218,216,0,66),(498,218,216,0,66)]
 lofted('case','castalu',[np.stack([q(w,h,z,r)[:,0],0*q(w,h,z,r)[:,0]+y,q(w,h,z,r)[:,1]],1) for y,w,h,z,r in S],None,1.,(5,8))
 for j,y in enumerate((232,282,332,382,430)):
  w=126-j*3;p=[(sin(a)*w,y,-8+cos(a)*(120-j*2)) for a in np.linspace(-1.75,1.75,15)];
  with part(f'casering{j}',2):along('r','castalu',ring(9,9,2,1),p,(0,1,0),least=(6,4),tol=.8)
 for s,n in((1,0),(-1,1)):box(f'caserail{n}','castalu',(s*118,330,-60),12,230,16,3,upto=2)
 # tail housing, seal, yoke with its joint cross
 disc('tail','castalu',(0,498,0),[(0,0),(106,0),(106,12),(84,12.4),(82,17),(78,40),(64,110),(54,200),(52,232),(56,236),(56,252),(44,256),(0,256)],(0,1,0),32)
 for j in range(6):a=2*pi*j/6;bolt(f'tailbolt{j}',Fr((95.3*cos(a),510,95.3*sin(a)),(1,0,0),(0,0,-1)),13,8,False,'boltzinc',0)
 for j in range(5):a=pi/2+(j-2)*pi/3;tube(f'tailrib{j}','castalu',[(cos(a)*r,y,sin(a)*r) for y,r in((512,80),(560,68),(620,57))],5,n=4,k=3,upto=1,right=(-sin(a),0,cos(a)))
 box('tailmount','rubber',(0,650,-104),110,70,48,10,edge=4);slab('tailplate','castiron',ring(220,80,12,3),7,Fr((0,650,-112)),b=1.5)
 # fluid pan with its bolts and pressed step
 G_=[(-118,196),(118,196),(118,420),(84,456),(-118,456)];L=loop_in(G_,16);f=Fr((0,0,-130));R=[(0,8),(0,0),(16.5,0),(18,-3),(21,-11),(25,-31),(31,-36)]
 with part('gpan'):r=np.array([f(loop_in(G_,16,d)[:,0],loop_in(G_,16,d)[:,1],z) for d,z in R]);_,c=sheet('w','pansteel',r,M0,1,'u',1,(5,8),even=True);poly('b','pansteel',r[-1][c[:-1]],loop_in(G_,16,31)[c[:-1]]);poly('top','pansteel',r[0][c[:-1]],L[c[:-1]],dens=.7)
 ring_bolts('gpanbolt',Fr((0,0,-130),(1,0,0),(0,-1,0)),L*[1,-1],14,10,6,z=0,inn=8.2,deep=4.);box('gpanstep','pansteel',(-20,330,-173),120,150,9,10,low=True,edge=2)
 # shift lever, cooler lines, plug, vent, speed sensor, dipstick tube
 disc('leverhub','plugsteel',(124,300,-30),[(18,0),(18,12),(10,16),(0,16)],(1,0,0),16);slab('lever','plugsteel',np.array([(-12,-10),(12,-10),(9,70),(-9,70),(-12,-10)],float),4,Fr((138,300,-30),(0,1,0),(0,0,1)),b=.8);tube('shiftcable','cableblack',[(142,300,32),(150,250,60),(170,150,120),(190,60,190)],6,n=6,k=10,least=(2,5))
 for j,z in enumerate((20,48)):disc(f'coolerboss{j}','castalu',(-104,302+j*55,z),[(13.5,0),(13.5,18),(0,18)],(-1,0,0),18,upto=2);tube(f'cooler{j}','plugsteel',[(-135.5,302+j*55,z),(-154,292+j*55,z),(-176,220,z-10),(-214,60,z-40),(-222,-120,-60+j*22),(-214,-330,-62+j*22)],5,n=6,k=20,upto=2);nut(f'coolernut{j}',(-122,302+j*55,z),(-1,0,0),16,15,'brass')
 box('gplug','plasticgrey',(-124,410,-6),28,44,40,6,edge=2);tube('gloom','loom',[(-138,410,12),(-160,380,40),(-150,250,120),(-92,110,196),(-88,66,226),(-82,22,238)],8,n=6,k=16);tube('gdip','plugsteel',[(-110,250,-120),(-150,220,-60),(-190,90,80),(-200,-10,200),(-206,-60,330)],8,n=8,k=16)
def shaft():
 "Drive shaft from the gearbox (y = 742) back to the axle: balanced aluminium tube, two joints with their crosses."
 o=742;E=o+1656;disc('slip','plugsteel',(0,o,0),[(0,0),(27,0),(27,60),(31,64),(31,78),(0,78)],(0,1,0),24);disc('tube','brushedalu',(0,o+150,0),[(0,-6),(40,-6),(44,0),(46,10),(50,24),(50,1404),(46,1418),(44,1428),(40,1434),(0,1434)],(0,1,0),32,dens=.8)
 for i,(y,d) in enumerate(((o+112,1),(E-38,-1))):
  for k,(ya,e,ax) in enumerate(((y-34,1,(1,0,0)),(y+34,-1,(0,0,1)))): # two forks at right angles
   ax=A(*ax);z=np.cross(ax,(0,1,0))
   for s in(-1,1):tube(f'fork{i}{k}{s}','plugsteel',[A(0,ya+e*3,0)+ax*s*20,A(0,ya+e*14,0)+ax*s*36,A(0,y,0)+ax*s*42,A(0,y+e*14,0)+ax*s*42],15,n=8,k=6,right=z,upto=3)
   disc(f'cross{i}{k}','castiron',A(0,y,0)-ax*49,[(0,0),(14,0),(14,10),(9,12),(9,86),(14,88),(14,98),(0,98)],ax,12)
 disc('flangehub','castiron',(0,E-4,0),[(0,-16),(30,-16),(36,-4),(40,6),(0,6)],(0,1,0),24);t=np.linspace(0,2*pi,97);R_=37+25*np.abs(np.sin(2*t))**2.2;slab('flange','castiron',np.stack([R_*np.cos(t),R_*np.sin(t)],1),12,Fr((0,E+8,0),(1,0,0),(0,0,1)),b=2)
 for j in range(4):a=pi/4+j*pi/2;bolt(f'flangebolt{j}',Fr((50*cos(a),E-4,50*sin(a)),(1,0,0),(0,0,1)),12,9,True,'boltzinc',1,points=12)
 for j,(y,a) in enumerate(((o+210,.8),(o+1430,2.6))):box(f'balance{j}','plugsteel',(49*cos(a),y,49*sin(a)),22,30,3,1,x=(-sin(a),0,cos(a)),y=(0,1,0),upto=0)
def model():
 with group('Gearbox'):gearbox()
 with group('DriveShaft',(0,742,0)):shaft()

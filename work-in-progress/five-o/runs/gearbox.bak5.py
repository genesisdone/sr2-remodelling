"""Four-speed automatic gearbox and drive shaft: two swappable assemblies. Origin = middle of the crankshaft in the joint face between engine and gearbox; front -y, driver's side +x, up +z.
Read from the photos gear_under, gear_left, gear_right, gear_mouth, trans_pan, converter, driveshaft in five-o-photos/single and the 2003-07 parts drawings (page 7)."""
exec((D/'../../carlib.py').read_text(encoding='utf8'))
def _px(x,y):return ((x-575)*.55,(455-y)*.55) # single/gear_mouth.png: straight into the bell, .55 mm a pixel in the joint face, crank at 575,455
BASE=[_px(*p) for p in((400,95),(445,84),(575,84),(705,84),(752,100),(800,165),(880,255),(960,345),(990,400),(996,470),(985,560),(960,630),(905,705),(845,765),(790,806),(700,832),(570,838),(440,830),(340,806),(265,765),(232,728),(200,675))]+[(-222,-97),(-236,-66),(-238,-36),(-233,-10)]+[_px(*p) for p in((165,385),(200,330),(240,268),(300,195),(360,140))]
EARS=[_px(418,110),_px(735,110),_px(1008,398),_px(1018,513),_px(948,645),_px(790,793),_px(340,800),_px(157,405)];STARTER=[(-144.,-15.),(-239.,-53.),(-206.,-83.)]
def ray(L,t):
 "How far the closed outline L lies from the middle in the directions t."
 L=np.array(list(L)+[L[0]],float);o=np.zeros(len(t));d=np.stack([np.cos(t),np.sin(t)],1)
 for a,b in zip(L,L[1:]):
  e=b-a;q=d[:,0]*e[1]-d[:,1]*e[0];q=np.where(abs(q)<1e-9,1e-9,q);r=(a[0]*e[1]-a[1]*e[0])/q;u=(a[0]*d[:,1]-a[1]*d[:,0])/q;o=np.where((r>0)&(u>=-1e-6)&(u<=1+1e-6),np.maximum(o,r),o)
 return o
def ear(P,R,t):
 "The same for round ears of radius R; nothing where the direction misses them."
 o=np.zeros(len(t))
 for x,y in P:h=x*np.cos(t)+y*np.sin(t);k=R*R-(x*x+y*y-h*h);o=np.maximum(o,np.where((k>0)&(h>0),h+np.sqrt(np.maximum(k,0)),0))
 return o
CASE=[(-116,-128),(116,-128),(124,-62),(118,22),(86,92),(40,106),(-40,106),(-86,92),(-118,22),(-124,-62)]
def casing(y,out=0.):
 "Corner points of the case at length y."
 k=np.interp(y,(165,300,440,490),(1,1,.95,.9));return [(x*k+np.sign(x)*out,z*(k if z>0 else 1)+out*(z>60)) for x,z in CASE]
def side_x(y,z):"Half width of the case at this height.";return float(np.interp(z,(-128,-62,22,92),(116,124,118,86)))*float(np.interp(y,(165,300,440,490),(1,1,.95,.9)))
RAIL=[(-148,172),(148,172),(148,418),(100,482),(-100,482),(-148,418)] # single/gear_under.png: straight up at the fluid pan
def bell_r(t,y):
 b=ray(BASE,t);c=ray(rounded(casing(165),[24.]*10,3)[:-1],t);u=np.interp(y,(14,60,100,135,168),(0,.13,.36,.70,1.));return (b-7)*(1-u)+c*u
def bell():
 t=np.linspace(0,2*pi,(289,181,97,49)[lod]);b=ray(BASE,t);full=np.maximum(np.maximum(b,ear(EARS,16,t)),ear(STARTER,14,t)) if lod<3 else b;boss=np.maximum(bell_r(t,30),ear(EARS,14.5,t)) if lod<2 else None
 R=[(168,bell_r(t,168)),(135,bell_r(t,135)),(100,bell_r(t,100)),(60,bell_r(t,60))]+([(34,bell_r(t,34)),(33,boss),(15,np.maximum(boss,bell_r(t,15)))] if lod<2 else [])+[(14,full),(0,full)]
 inn=np.minimum(b-13,232);inn=np.where((abs(np.angle(np.exp(1j*(t-(pi+.17)))))<.2),np.minimum(b-13,219),inn)
 R+=[(0,inn),(14,inn-1),(60,bell_r(t,60)-9),(100,bell_r(t,100)-9),(135,bell_r(t,135)-9),(158,0*t+100)] if lod<2 else [(0,inn),(100,bell_r(t,100)-9),(158,0*t+90)]
 with zipped((.3,.6,1.2,2.)[lod]):lofted('bell','castalu',[np.stack([r*np.cos(t),0*t+y,r*np.sin(t)],1) for y,r in R],None,(.5,.7,.7,.7)[lod],(len(R),(40,26,16,12)[lod]))
 for j,(x,z) in enumerate(EARS):bolt(f'bellbolt{j}',Fr((x,33 if lod<2 else 13,z),(1,0,0),(0,0,-1)),13,9,False,'boltzinc',0)
 # ribs that run from the ears back to the case, and the two beams from the pan rail to the lowest bolts
 q=lambda a,y,o:(cos(a)*(float(bell_r(np.array([a]),y)[0])+o),y,sin(a)*(float(bell_r(np.array([a]),y)[0])+o))
 for j,(a0,a1,o) in enumerate(((1.98,1.86,2),(1.16,1.28,2),(.20,.34,3),(2.98,2.72,5),(-.62,-.50,1))):
  P=[q(a0+(a1-a0)*u,16+u*150,o) for u in np.linspace(0,1,7)];tube(f'bellrib{j}','castalu',P,8.5 if j==3 else 6.5,n=6,k=8,upto=2,right=(-sin(a0),0,cos(a0)))
 for s,n in((1,0),(-1,1)):
  with part(f'beam{n}',2):along('b','castalu',ring(15,26,4,2),[(s*138,190,-134),(s*137,120,-148),(s*(119 if s>0 else 130),16,-178)],(1,0,0),least=(3,4))
 # inspection opening with its black rubber plug, seen from below
 y0,y1=36,72;p0,p1=q(-pi/2,y0,0),q(-pi/2,y1,0);d=unit(A(0,p1[1]-p0[1],p1[2]-p0[2]));f=Fr((2,54,(p0[2]+p1[2])/2),(1,0,0),-d)
 disc('inspectboss','castalu',f.o,[(29,-9),(28,4),(26,5.5),(22,5.5),(21.5,2),(0,2)],f.z,28,upto=2);disc('inspectplug','rubber',f.o,[(21.4,1),(21.4,5),(19,6.4),(15,4.6),(0,4.2)],f.z,24,upto=2)
def converter():
 "After converter.png and PICT7482: stepped front cover with four studs, a pilot in the middle, the welded seam round the rim, the dished back with its hub."
 disc('converter','convertersteel',(0,100,0),[(0,90),(16,90),(18.5,87),(18.5,78),(35,78),(38,73),(52,73),(57,66),(91,66),(97,61),(125,59),(139,52),(148,39),(150,24),(153,20),(153,6),(149,1),(147,-12),(138,-28),(118,-46),(92,-54),(64,-52),(44,-56),(30,-58),(30,-80),(0,-80)],(0,-1,0),44,tol=1.)
 for j in range(4):a=pi/4+j*pi/2;disc(f'stud{j}','plugsteel',(118*cos(a),40,118*sin(a)),[(8,-4),(8,4),(5,5),(5,28),(0,28)],(0,-1,0),12,upto=1)
def tap(name,s,y,z,r=8,l=13,lean=0.):
 "Round pressure tap: a cast stub with a recessed plug."
 x=side_x(y,z)-6;a=unit(A(s,0,-lean));disc(name,'castalu',(s*x,y,z),[(r+1.5,0),(r,l+4),(r-1.5,l+6),(r-3,l+6),(r-3,l+3),(0,l+3)],a,14,upto=1)
def case():
 Y=(166,196,300,440,488);rows=[];n=(4,3,2,1)[lod]
 for y in Y:L=rounded(casing(y),[10,10,40,46,34,30,30,34,46,40],n);rows.append(np.stack([L[:,0],0*L[:,0]+y,L[:,1]],1))
 lofted('case','castalu',rows,None,(.6,.8,.8,.8)[lod],((5,16),(5,12),(3,10),(3,8))[lod])
 L=rounded(casing(488,9),[12,12,40,46,34,30,30,34,46,40],n);slab('caseflange','castalu',L*[1,1],17,Fr((0,506,0),(1,0,0),(0,0,1)),b=1.5)
 for j,(x,z) in enumerate(((96,-108),(-96,-108),(108,10),(-108,10),(64,94),(-64,94))):disc(f'caseboss{j}','castalu',(x,489,z),[(0,-24),(11,-24),(11,0),(0,0)],(0,1,0),14,upto=1)
 # cast ribs round the case, standing off its skin
 for j,y in enumerate((196,262,352,420)):
  L=path(np.array(rounded(casing(y,2.),[10,10,40,46,34,30,30,34,46,40],4)),80,False);k=(L[:,1]>-70);i=np.flatnonzero(k);L=np.concatenate([L[i[0]:i[-1]+1]] if (np.diff(i)==1).all() else [L[i[np.flatnonzero(np.diff(i)>1)[0]+1]:],L[:i[np.flatnonzero(np.diff(i)>1)[0]]+1]])
  with part(f'casering{j}',2):along('r','castalu',ring(8,9,2,1),np.stack([L[:,0],0*L[:,0]+y,L[:,1]],1)[thin(np.stack([L[:,0],0*L[:,0],L[:,1]],1)[:,None],(.5,1.,2.,3.)[lod])],(0,1,0),least=((8,4),(6,4),(5,3),(4,3))[lod],tol=.8)
 for s,n_ in((1,0),(-1,1)):
  for j,(ya,yb,z) in enumerate(((196,352,-22),(262,420,26))):box(f'caserail{n_}{j}','castalu',(s*(side_x((ya+yb)/2,z)-3),(ya+yb)/2,z-4),yb-ya,8,9,1.5,x=(0,1,0),y=(0,0,1) if s>0 else (0,0,-1),upto=1)
 # round housings that stand on the pan rail
 for s,j,y,z,r in((1,0,226,-52,24),(-1,1,392,-66,27),(-1,2,298,-60,27),(1,3,362,-70,22)):
  disc(f'servo{j}','castalu',(s*(side_x(y,-90)-8),y,-134),[(r+3,0),(r,6),(r,134+z-4),(r-4,134+z),(0,134+z)],(0,0,1),24,upto=2)
  if j==0:
   for i in range(5):disc(f'servofin{i}','castalu',(s*(side_x(y,-90)-8),y,-122+i*13),[(r-2,0),(r+2.4,.4),(r+2.4,2.6),(r-2,3)],(0,0,1),24,upto=0)
 for j,a in enumerate(((-1,360,-108),(-1,341,-108),(-1,322,-108),(-1,452,-100),(1,410,-108),(1,446,-104),(1,196,-112))):tap(f'tap{j}',*a,lean=.25)
 with part('lifteye',1):plate('e','castalu',rounded([(-30,-10),(30,-10),(30,14),(-30,14)],[6]*4,3),6,Fr((-104,388,56),(0,-1,0),unit(A(.45,0,.9))),b=1,holes=[circle(6,-14,3,12)[::-1],circle(6,12,3,12)[::-1]])
 disc('caseeye','castalu',(-116,296,20),[(15,0),(14.5,10),(9,10),(8.5,3),(0,3)],(-1,0,0),20,upto=1);disc('caseeye1','castalu',(116,340,8),[(13,0),(12.5,8),(8,8),(7.5,2),(0,2)],(1,0,0),20,upto=1)
 slab('caselabel','label',rounded([(-38,-26),(38,-26),(38,26),(-38,26)],[4]*4,2),1.2,Fr((-124.2,322,-32),(0,-1,0),unit(A(-.07,0,1))),b=0)
def rail():
 "Flange of the case and the pressed fluid pan under it: both rear corners cut off, a square dome over the filter, fourteen bolts."
 f=Fr((0,0,-142));slab('panrail','castalu',loop_in(RAIL,20),14,f.at(0,0,0),b=1.5);L=loop_in(RAIL,20);R=[(0,2),(0,0),(17,0),(19.5,-2.5),(21,-8),(23,-34),(26,-39),(32,-41)]
 with part('gpan'),zipped((.15,.5,1.,1.5)[lod]):r=np.array([f(loop_in(RAIL,20,d)[:,0],loop_in(RAIL,20,d)[:,1],z) for d,z in R]);_,c=sheet('w','pansteel',r,M0,1,'u',1,((8,14),(6,12),(4,10),(3,8))[lod],even=True);poly('b','pansteel',r[-1][c[:-1]],loop_in(RAIL,20,32)[c[:-1]]);poly('top','pansteel',r[0][c[:-1]],L[c[:-1]],dens=.5)
 u=lambda px,py:(172+(542-px)*.674,(py-235)*.70)
 for j,(px,py) in enumerate(((210,43),(316,37),(428,33),(518,68),(526,174),(528,307),(529,385),(437,435),(333,435),(231,432),(112,92),(95,176),(95,290),(116,380))):
  y,x=u(px,py);bolt(f'gpanbolt{j}',Fr((x,y,-142.4),(1,0,0),(0,-1,0)),10,6,True,'boltzinc',0,6.)
 q=ring(1,1,.2,4);g=Fr((4,366,-183),(1,0,0),(0,-1,0));S=[(100,104,-3),(96,100,1),(78,82,11),(70,74,14.5),(60,64,15.5)]
 with part('gpandome'):r=np.array([g(ring(w,h,min(22,w*.24),4)[:,0],ring(w,h,min(22,w*.24),4)[:,1],z) for w,h,z in S]);_,c=sheet('w','pansteel',r,M0,.6,'u',1,((5,14),(4,10),(3,8),(2,8))[lod],even=True);poly('t','pansteel',r[-1][c[:-1]],ring(60,64,14.4,4)[c[:-1]])
 disc('gpandimple','pansteel',(71,435,-182),[(8,0),(6,3),(3,3.4),(0,3.4)],(0,0,-1),14,upto=0)
def tail():
 "Rear housing: a bolted flange, a smooth cone and the seal the drive shaft slides through."
 disc('tail','castalu',(0,506,0),[(0,0),(104,0),(104,11),(90,12.5),(86,17),(80,42),(66,108),(55,190),(51,226),(55,231),(55,246),(50,249),(0,249)],(0,1,0),36)
 disc('tailseal','sealblack',(0,753,0),[(47,0),(46,4),(40,6),(33,3),(30,-2),(0,-2)],(0,1,0),28,upto=2)
 for j in range(6):a=pi/6+2*pi*j/6;x,z=95.3*cos(a),95.3*sin(a);bolt(f'tailbolt{j}',Fr((x,517,z),(1,0,0),(0,0,-1)),13,8,False,'boltzinc',0)
 tube('tailrib','castalu',[(0,522,84),(0,580,69),(0,650,57),(0,700,50)],7,n=6,k=6,upto=1,right=(1,0,0))
 box('tailfoot','castalu',(0,650,-66),72,64,22,8,upto=2,low=True);box('tailmount','rubber',(0,650,-104),110,70,40,10,edge=4);slab('tailplate','castiron',ring(220,80,12,3),7,Fr((0,650,-112)),b=1.5)
 for j,x in enumerate((-80,80)):disc(f'tailstud{j}','boltzinc',(x,650,-111),[(6,0),(6,30),(5,31.5),(0,31.5)],(0,0,-1),12,upto=1);nut(f'tailnut{j}',(x,650,-128),(0,0,-1),18,11,'boltzinc')
 # speed sensor in its socket, driver's side
 a=unit(A(1,0,-.55));o=A(52,592,-24);disc('speedboss','castalu',o,[(17,-12),(16,14),(0,14)],a,18,upto=2)
 disc('speedsensor','plasticdark',o+a*12,[(14.5,0),(14.5,3),(10.5,4),(10.5,31),(11.2,32),(11.2,41),(9,41),(8.6,37),(0,37)],a,20,upto=2) # single/gear_speed_sensor.png
 box('speedplug','plasticdark',o+a*26-unit(np.cross(a,(0,1,0)))*17,18,30,11,2,x=(0,1,0),y=a,upto=2,edge=1);v=unit(np.cross(a,(0,1,0)));g=Fr(o+a*14.2,(0,1,0),-v if np.cross((0,1,0),-v)@a>0 else v)
 slab('speedclamp','bracketgold',rounded([(-8,-9),(26,-9),(26,9),(-8,9)],[4]*4,2),2.2,g.at(8,0,0),b=.4,upto=1);bolt('speedbolt',g.at(26,0,2),8,5,True,'boltzinc',0);disc('speedear','castalu',g(26,0,-12),[(8,0),(8,12),(0,12)],g.z,14,upto=1)
def levers():
 "Driver's side: gear position sensor, its lever and pin, the cable with its bellows and the folded bracket that holds it."
 x0=side_x(285,-104);f=Fr((x0+24,285,-104),(0,1,0),(0,0,1)) # c = outwards
 disc('sensorstub','castalu',(x0-8,285,-104),[(24,0),(24,32),(0,32)],(1,0,0),24,upto=2)
 u=lambda *L:[((x-838)*.62,(207-y)*.62) for x,y in L] # single/range_sensor.png, .62 mm a pixel, hub in the middle
 O=u((750,190),(756,222),(790,238),(832,250),(872,238),(890,262),(908,268),(918,240),(921,205),(920,150),(880,124),(806,128),(764,158));slab('rangesensor','plasticdark',rounded(O,[5,6,8,12,5,5,5,4,3,7,7,7,8],(3,2,1,1)[lod]),13,f,b=1.5)
 slab('rangecover','plasticdark',rounded(u((768,185),(792,225),(832,238),(868,228),(886,196),(908,150),(878,134),(810,138),(774,162)),[5]*9,(3,2,1,1)[lod]),3,f.at(0,0,12.8),b=1,upto=2)
 disc('rangering','rangepale',f(0,0,15),[(17.5,0),(17.5,4),(10.5,4),(9,1)],f.z,24,upto=2);disc('rangeshaft','plugsteel',f(0,0,10),[(8.8,0),(8.8,19),(7,20.5),(0,20.5)],f.z,14,upto=2);nut('rangenut',f(0,0,20.2),f.z,15,6,'boltzinc')
 for j,(a_,b_) in enumerate(u((770,210),(901,216))):bolt(f'rangebolt{j}',f.at(a_,b_,13),8,5,True,'boltzinc',0)
 if lod<1:
  for j,(a_,b_) in enumerate(u((806,134),(868,130),(912,138),(790,212),(812,236),(862,236))):disc(f'rangerivet{j}','rangepale',f(a_,b_,12.6 if j not in(3,) else 15.6),[(2.4,0),(2.2,1),(0,1.5)],f.z,8,upto=0,share='rangerivet')
 box('rangeplug','plasticdark',f(*u((939,176))[0],1),25,30,14,3,x=f.x,y=f.y,upto=2,edge=1.2)
 P=[f(0,0,30),f(-24,6,31),f(-52,8,24),f(-84,2,20)]
 with part('leverarm',2):along('l','trimblack',ring(5,18,2,1),path(np.array(P),12)[thin(path(np.array(P),12)[:,None],(.3,.8,1.5,2.)[lod])],f.z,least=(3,4))
 disc('levereye','trimblack',f(0,0,26.5),[(14,0),(14,7.5),(0,7.5)],f.z,18,upto=2);disc('leverpin','boltzinc',f(-84,2,14),[(9,0),(9,4),(5,5),(5,32),(7,34),(7,38),(4,41),(0,41)],f.z,14,upto=2)
 k=f(-84,2,32);c1=A(k[0]+4,122,k[2]-4);tube('cableend','plugsteel',[k+A(0,4,0),A(k[0]+2,180,k[2]-2)],5,n=8,k=4,upto=2);tube('cablebellows','cableblack',[A(k[0]+2,184,k[2]-2),c1],15,n=14,k=20,ribs=(9,.24),upto=3)
 tube('shiftcable','cableblack',[c1+A(0,6,0),c1+A(2,-30,0),c1+A(6,-90,8),c1+A(14,-170,50),A(212,-110,60)],7,n=8,k=16)
 b=Fr((0,82,-118),(0,1,0),(0,0,1));xb=float(ray(rounded(casing(165),[24.]*10,3)[:-1],np.array([-.75]))[0])
 slab('cableplate','bracketblack',rounded([(-44,-14),(38,-14),(42,16),(-20,24),(-44,14)],[7]*5,3),5,b.at(0,0,166),b=1);box('cablefoot0','castalu',b(-28,2,153),20,20,14,4,x=b.x,y=b.y,upto=1);box('cablefoot1','castalu',b(26,4,134),20,20,34,4,x=b.x,y=b.y,upto=1)
 for j,a_ in enumerate((-28,26)):bolt(f'cablebolt{j}',b.at(a_,3,171),10,7,True,'boltzinc',0)
 slab('cablefold','bracketblack',rounded([(166,-140),(k[0]+24,-138),(k[0]+24,-84),(k[0]-4,-80),(166,-104)],[3,8,14,14,3],3),5,Fr((0,121,0),(1,0,0),(0,0,1)),b=1);disc('cableferrule','plasticdark',c1+A(0,-9,0),[(13,-2),(13,8),(17,9),(17,16),(0,16)],(0,1,0),18,upto=2)
def lines():
 "Passenger's side: cooler lines with their fittings, the wiring socket with its loom, the filler tube with its yellow handle; the speed sensor of the other side."
 for j,(y,z) in enumerate(((258,-58),(256,-88))):
  x=side_x(y,z);disc(f'coolerboss{j}','castalu',(-x+4,y,z),[(15,0),(14,16),(0,16)],(-1,0,0),18,upto=2);nut(f'coolerfit{j}',(-x-11.6,y,z),(-1,0,0),22,9,'boltzinc');nut(f'coolernut{j}',(-x-20.4,y,z),(-1,0,0),16,10,'boltzinc');tube(f'cooler{j}','plugsteel',[(-x-24,y,z),(-x-40,y-2,z),(-x-54,y-30,z-2),(-205,150,-84-j*18),(-218,40,-104-j*18),(-222,-120,-104-j*18),(-214,-330,-62+j*22)],5,n=6,k=22,upto=2)
 disc('plugsocket','castalu',(-112,440,-92),[(18,0),(17,14),(0,14)],unit(A(-1,0,.5)),20,upto=2);o=A(-112,440,-92)+unit(A(-1,0,.5))*13;disc('gplug','plasticdark',o,[(14,0),(14,22),(12.5,23),(12.5,34),(0,34)],unit(A(-1,0,.5)),20,upto=2)
 e=o+unit(A(-1,0,.5))*32;tube('gloom','loom',[e,e+unit(A(-1,0,.5))*16,(-176,400,-34),(-168,300,48),(-150,200,120),(-120,100,196),(-104,40,232)],8,n=8,k=18)
 disc('dipboss','castalu',(-104,214,-104),[(16,0),(15,36),(0,36)],unit(A(-1,0,.9)),18,upto=2);tube('gdip','trimblack',[(-126,214,-84),(-148,210,-62),(-176,180,-10),(-196,110,90),(-204,10,210),(-206,-60,330)],8,n=8,k=18)
 disc('dipcap','yellow',(-206,-59,328),[(11,0),(11,20),(8,22),(5,30),(0,30)],unit(A(0,-.55,1)),16);t=np.linspace(-pi*.5,pi*1.5,13);c=A(-206,-59,328)+unit(A(0,-.55,1))*44
 with part('dipring',2):along('r','yellow',ring(6,6,1.5,1),[c+17*cos(a)*A(1,0,0)+17*sin(a)*unit(A(0,-.55,1)) for a in t[::(1,1,2,3)[lod]]],unit(A(0,1,.55)),False,least=(((13,5),(13,5),(7,4),(5,3))[lod]))
 a=A(1,0,0);x=side_x(443,-40);disc('outsensor','plasticdark',(x-6,443,-40),[(17,0),(17,12),(12,14),(12,24),(0,24)],a,18,upto=2);box('outplug','plasticdark',(x+8,456,-30),26,18,13,3,x=(0,cos(.8),sin(.8)),y=(0,-sin(.8),cos(.8)),upto=2);box('outear','plasticdark',(x-3,426,-56),20,16,8,3,x=(0,cos(.8),sin(.8)),y=(0,-sin(.8),cos(.8)),upto=1);bolt('outbolt',Fr((x+5,424,-58),(0,1,0),(0,0,1)),8,5,True,'boltzinc',0)
def gearbox():bell();converter();case();rail();tail();levers();lines()
def shaft():
 "Drive shaft from the gearbox (y = 742) back to the axle: balanced aluminium tube, two joints with their crosses."
 o=742;E=o+1656;disc('slip','plugsteel',(0,o,0),[(0,0),(27,0),(27,60),(31,64),(31,78),(0,78)],(0,1,0),24);disc('tube','brushedalu',(0,o+150,0),[(0,-6),(40,-6),(44,0),(46,10),(50,24),(50,1404),(46,1418),(44,1428),(40,1434),(0,1434)],(0,1,0),32,dens=.8)
 for i,(y,d) in enumerate(((o+112,1),(E-38,-1))): # joints after driveshaft_yoke.png: two flat-eared forks at right angles, round bearing caps let into their eyes
  for k,(e,ax) in enumerate(((1,(1,0,0)),(-1,(0,0,1)))):
   ax=A(*ax);z=np.cross(ax,(0,1,0));n=(5,4,2,1)[lod];t=np.linspace(0,pi,2*n+1)
   disc(f'forkhub{i}{k}','castiron',(0,y-e*37,0),[(0,0),(33,0),(44,3),(46,9),(40,14),(20,16),(0,16)],(0,e,0),28)
   for s in(-1,1):
    L=[(-23,-32),(23,-32),*[(19*np.cos(a),19*np.sin(a)) for a in t]];L=loopz(L);w=Fr(A(0,y,0)+ax*s*30,z*e*(1 if s*e>0 else -1),(0,e,0));w=w if w.z@ax*s>0 else Fr(A(0,y,0)+ax*s*30,-w.x,(0,e,0))
    slab(f'fork{i}{k}{s}','castiron',L if lod<3 else L,16,w,b=2.);disc(f'jointcap{i}{k}{s}','plugsteel',A(0,y,0)+ax*s*44,[(15.5,0),(15.5,3.2),(13.6,3.2),(13.2,2.2),(0,2.2)],ax*s,20,upto=1)
   disc(f'cross{i}{k}','castiron',A(0,y,0)-ax*32,[(0,0),(13,0),(13,10),(9.5,12),(9.5,52),(13,54),(13,64),(0,64)],ax,14)
   for s in(-1,1):disc(f'jointseal{i}{k}{s}','rubber',A(0,y,0)+ax*s*21,[(13.6,0),(14.4,3),(13.6,8),(0,8)],ax*s,16,upto=1)
 disc('flangehub','castiron',(0,E-4,0),[(0,-16),(30,-16),(36,-4),(40,6),(0,6)],(0,1,0),24);t=np.linspace(0,2*pi,97);R_=37+25*np.abs(np.sin(2*t))**2.2;slab('flange','castiron',np.stack([R_*np.cos(t),R_*np.sin(t)],1),12,Fr((0,E+8,0),(1,0,0),(0,0,1)),b=2,holes=[circle(24,n=24)[::-1]])
 for j in range(4):a=pi/4+j*pi/2;bolt(f'flangebolt{j}',Fr((50*cos(a),E-4,50*sin(a)),(1,0,0),(0,0,1)),12,9,True,'boltzinc',1,points=12)
 for j,(y,a) in enumerate(((o+210,.8),(o+1430,2.6))):box(f'balance{j}','plugsteel',(49*cos(a),y,49*sin(a)),22,30,3,1,x=(-sin(a),0,cos(a)),y=(0,1,0),upto=0)
def model():
 with group('Gearbox'):gearbox()
 with group('DriveShaft',(0,742,0)):shaft()

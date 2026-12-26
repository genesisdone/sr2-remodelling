"""Four-speed automatic gearbox and drive shaft: two swappable assemblies. Origin = middle of the crankshaft in the joint face between engine and gearbox; front -y, driver's side +x, up +z.
Read from the photos gear_under, gear_left, gear_right, gear_mouth, trans_pan, converter, driveshaft in five-o-photos/single and the 2003-07 parts drawings (page 7)."""
exec((D/'../../carlib.py').read_text(encoding='utf8'))
JOINT=558.8;TAIL=266.7 # 22 + 10.5 = 32.5 in, the published length of the whole gearbox; rear housing F3LP-7A040-AA, 10.5 in long, casting mark legible in tail_top
KY=JOINT/558.8 # places along the case, read for 22 in, see cast/gearcase.py
ZR=-112. # joint face of the pan
RAIL=[(x,y*KY) for x,y in((-134,186),(120,186),(152,196),(170,222),(173,300),(171,450),(143,549),(136,557),(-136,557),(-150,520),(-172,440),(-176,300),(-172,240),(-160,205))] # single/case_under.png: the bare face the pan is bolted to
PANL=[(-138,186),(126,186),(172,222),(172,450),(142,557),(-142,557),(-172,445),(-172,222)] # the pan is pressed to a plainer outline than the face it closes: 14.5 x 13.5 in
PANB=[(x,y*KY) for x,y in((116,195),(52,195),(-57,195),(-130,199),(159,256),(161,346),(161,446),(134,533),(-127,535),(-161,446),(-166,351),(-167,258),(55,549),(-40,549))]
def bell():
 "Case and bell: one aluminium casting (cast/gearcase.py) with everything that is cast on: ribs, towers, eyes, servo housings, seats, the rail for the pan and the pump's cover inside. Here the parts that go onto it."
 castpart('case','castalu','gearcase',place=lambda P:P*[1,KY,1])
 for j,(x,z,y) in enumerate(((67,220,34),(-67,220,34),(207,75,28),(-191,76,28),(217,9,28),(194,-72,28),(-192,-67,28))):bolt(f'bellbolt{j}',Fr((x,y*KY,z),(1,0,0),(0,0,-1)),13,9,False,'boltzinc',0);disc(f'bellbolt{j}pin','boltzinc',(x,1.2,z),[(0,0),(4.6,0),(5,.4),(5,y-4.),(7.9 if j in(2,3) else 6.4,y-4.),(7.9 if j in(2,3) else 6.4,y+.6)],(0,1,0),8,upto=1)
 d=unit(A(.0,.09,-1.));o=A(-5,53*KY,-192.4);disc('inspectplug','rubber',o,[(0,-9),(20,-9),(21.8,-6),(21.4,4),(24.6,4.2),(25.4,5.6),(24.6,7.2),(22.4,8),(17.4,7.4),(15.2,5),(0,4.2)],d,(18,18,24,24)[lod],upto=2,tol=.12 if lod<1 else .3)
def converter():
 "After converter.png and PICT7482: stepped front cover with four studs on the flexplate's 11.375 in circle, 12.75 in across (published), a 1.375 in pilot in the middle, the welded seam round the rim, the dished back with its hub."
 disc('converter','convertersteel',(0,100,0),[(0,90),(15.2,90),(17.5,87),(17.5,70.5),(36,70.5),(39,69),(52,69),(57,66),(91,66),(97,61),(125,60.2),(134,59),(141,56.4),(147,52.6),(152,47),(156,38),(158.6,29),(159,24.4),(161.95,20),(161.95,5),*([tuple(q) for q in path([(158.2,.9),(156.4,-7),(153.4,-17),(148,-26),(140.8,-34),(131.7,-41),(120,-46.5),(107.5,-50.5),(92,-54)],8)]),(64,-52),(44,-56),(30,-58),(30,-80),(0,-80)],(0,-1,0),(44,48,48,48)[lod],tol=(1.,1.,.9,.6)[lod])
 for j in range(4):a=pi/4+j*pi/2;disc(f'stud{j}','plugsteel',(144.45*cos(a),45,144.45*sin(a)),[(8,-4),(8,4),(5,5),(5,38),(0,38)],(0,-1,0),12,upto=1)
def tap(name,x,y,z,r=6.6):
 "Hexagon plug in a pressure tap, single/gearbox_right.png: black, its collar on the end of the cast stub."
 d=-1 if x<0 else 1;disc(name,'boltzinc',(x,y*KY,z),[(0,-3),(5.4,-3),(5.4,0),(7.6,.1),(8.4,.8),(8.2,1.7),(7.2,2.1),(0,2.1)],(d,0,0),12,upto=1);nut(name+'h',(x+d*2.,y*KY,z),(d,0,0),11,5,'boltzinc')
def case():
 for j,(x,y,z) in enumerate(((-169,332,-97),(-168,307,-98),(-166,263,-100),(-140,521,-88))):tap(f'tap{j}',x,y,z)
 slab('caselabel','label',rounded([(-35,-26),(35,-26),(35,26),(-35,26)],[4]*4,2),1.2,Fr((-113.1,294*KY,-9),(0,-1,0),(0,0,1)),b=0);disc('labelpin','castalu',(-114.2,284*KY,-3),[(5.4,0),(5,1.6),(3,2.8),(0,3.2)],(-1,0,0),12,upto=1)
def rail():
 "Flange of the case and the pressed fluid pan under it: both rear corners cut off, a square dome over the filter, fourteen bolts."
 f=Fr((0,0,ZR-1.6));L=loop_in(PANL,20);R=[(0,1.6),(0,0),(18.5,0),(20.5,-1.5),(21.4,-4),(23,-74),(24.5,-81),(28.5,-86.6),(35,-88.9)] # upright walls, a rolled edge: shop_6l3z7a194a_1, _4
 with part('gpan'),zipped((.15,.5,1.,1.5)[lod]):r=np.array([f(loop_in(PANL,20,d)[:,0],loop_in(PANL,20,d)[:,1],z) for d,z in R]);_,c=sheet('w','pansteel',r,M0,1,'u',1,((9,14),(6,12),(4,10),(3,8))[lod],even=True);poly('b','pansteel',r[-1][c[:-1]],loop_in(PANL,20,35)[c[:-1]]);poly('top','pansteel',r[0][c[:-1]],L[c[:-1]],dens=.5)
 for j,(x,y) in enumerate(PANB):bolt(f'gpanbolt{j}',Fr((x,y,ZR-2.2),(1,0,0),(0,-1,0)),10,6,True,'boltzinc',0,6.)
 g=Fr((0,395,ZR-90.5),(1,0,0),(0,-1,0));S=[(112,128,-2),(108,124,1),(82,98,18),(76,91,23),(68,82,25)] # the square pressed down round the filter's foot: 4.5 in at its deepest
 with part('gpandome'):r=np.array([g(ring(w,h,min(26,w*.24),4)[:,0],ring(w,h,min(26,w*.24),4)[:,1],z) for w,h,z in S]);_,c=sheet('w','pansteel',r,M0,.6,'u',1,((5,14),(4,10),(3,8),(2,8))[lod],even=True);poly('t','pansteel',r[-1][c[:-1]],ring(68,82,16.3,4)[c[:-1]])
 disc('gpandimple','pansteel',(80,474,ZR-90.1),[(9,0),(7,4),(3.4,4.6),(0,4.6)],(0,0,-1),14,upto=0)
def tailfit(P):
 "The rear housing was drawn 285.75 long; the real one is 266.7, everything behind its flange is that much smaller."
 k=np.clip((P[:,1:2]-15.5)/12,0,1);k=1-(1-TAIL/285.75)*k*k*(3-2*k);y=P[:,1]*np.where(P[:,1]>15.5,TAIL/285.75+(1-TAIL/285.75)*15.5/np.maximum(P[:,1],15.5)*(1-np.clip((P[:,1]-15.5)/30,0,1)),1.);return np.stack([P[:,0]*k[:,0],y+JOINT,P[:,2]*k[:,0]],1)
def tail():
 "Rear housing: a bolted flange, a smooth cone and the seal the drive shaft slides through."
 castpart('tail','castalu','geartail',place=tailfit)
 disc('tailseal','sealblack',(0,JOINT+TAIL-6,0),[(0,-5),(29,-5),(29,1.4),(31.4,1.4),(31.4,3),(29,3.6),(28.4,8.6),(27.6,9.2),(26.6,8.8),(21.6,1.4),(20.6,-2),(0,-2)],(0,1,0),36,upto=2,tol=1.2)
 for j,(x,z) in enumerate(((72,72),(-71,72),(97,-30),(-91,-32),(70,-94),(-17,-94))):bolt(f'tailbolt{j}',Fr((x,JOINT+15.5,z),(1,0,0),(0,0,-1)),13,8,False,'boltzinc',0)
 # mount 3W1Z-6068-BA (shop_3w1z6068ba_1/2, Anchor 3038): 51.5 high, bolted up to the housing by two holes 141.2 apart, two studs 68.8 apart going down through the crossmember
 M_=JOINT+65.3;zt=-72.4;slab('tailplate','trimblack',ring(172,74,9,3),4,Fr((0,M_,zt-4)),b=.6 if lod<2 else 0)
 for nm,kd,fl in(('tailmount','rubber','mountrubber'),('tailcup','trimblack','mountcup')):castpart(nm,kd,fl,place=lambda P:P+np.array([0,M_,zt])) # rubber block and pressed channel: cast/tailmount.py
 for j,x in enumerate((-70.6,70.6)):bolt(f'tailmbolt{j}',Fr((x,M_,zt-4),(1,0,0),(0,-1,0)),15,10,True,'boltzinc',0)
 for j,x in enumerate((-34.4,34.4)):disc(f'tailstud{j}','boltzinc',(x,M_,zt-51),[(6,0),(6,30),(5,31.5),(0,31.5)],(0,0,-1),12,upto=1);nut(f'tailnut{j}',(x,M_,zt-56),(0,0,-1),18,11,'boltzinc')
 # speed sensor, driver's side: single/gear_left.png (hangs down out of the housing, clamp and bolt behind it) and single/gear_speed_sensor.png (barrel, ribbed end, plug beside the barrel)
 a=A(1.,0,0);y_=unit(A(0,23.3,-4.7));o=A(56.5,JOINT+116.7,12.1);v=unit(np.cross(y_,a))
 disc('speedsensor','plasticdark',o+a*12,[(0,-2),(14.5,-2),(14.5,4),(11,5.5),(11,34),(12.3,35),(12.3,38),(11.4,39),(11.4,41),(12.3,42),(12.3,50),(10,51),(9,47),(0,47)],a,20,upto=2,tol=1.25)
 g=Fr(o+a*30-v*7,y_,-v);g=g if np.dot(np.cross(g.x,g.y),a)>0 else Fr(g.o,-g.x,g.y);box('speedbridge','plasticdark',o+a*31-v*11,13,14,20,2,x=y_,y=v,upto=1,edge=1);socket('speedplug','plasticdark',Fr(o+a*24-v*20,-y_,v) if np.cross(-y_,v)@a>0 else Fr(o+a*24-v*20,y_,v),17,13,28,1.6,10)
 c_=Fr(o+a*13.4,y_,np.cross(a,y_));slab('speedclamp','bracketgold',rounded([(-13,-9),(20,-9),(33,-8),(33,8),(20,9),(-13,9)],[4,6,7,7,6,4],(3,2,1,1)[lod]),2.4,c_,b=.4,upto=1);bolt('speedbolt',c_.at(25,0,2.4),8,5,True,'boltzinc',0)
def levers():
 "Driver's side: gear position sensor, its lever and pin, the cable with its bellows and the folded bracket that holds it."
 f=Fr((169.4,314*KY,-106),(0,1,0),(0,0,1)) # c = outwards; the seat is cast on
 u=lambda *L:[((x-838)*.62,(207-y)*.62) for x,y in L] # single/range_sensor.png, .62 mm a pixel, hub in the middle
 O=u((750,190),(756,222),(790,238),(832,250),(872,238),(890,262),(908,268),(918,240),(921,205),(920,150),(880,124),(806,128),(764,158));slab('rangesensor','plasticdark',rounded(O,[5,6,8,12,5,5,5,4,3,7,7,7,8],(3,2,1,1)[lod]),13,f,b=2.4 if lod<2 else 1.5,holes=[rounded(u((898,238),(913,238),(906,257)),[1.6]*3,2 if lod<1 else 1)[::-1]] if lod<2 else [])
 q=rounded((lambda e:e if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(e,e[1:]+e[:1]))>0 else e[::-1])(u((768,185),(792,225),(832,238),(868,228),(886,196),(908,150),(878,134),(810,138),(774,162))),[5]*9,(3,2,1,1)[lod]);lofted('rangecover','plasticdark',[f(k[:,0],k[:,1],0*k[:,0]+c) for k,c in ([(q,12.6),(q,13.8),(q*[.985,.97],15.2),(q*[.95,.91],15.9)] if lod<1 else [(q,12.6),(q*.97,15.8)])],None,.3,(2,6),1.,2)
 disc('rangering','rangepale',f(0,0,15),[(17.5,0),(17.5,4),(10.5,4),(9,1)],f.z,24,upto=2);disc('rangeshaft','plugsteel',f(0,0,10),[(8.8,0),(8.8,24),(6,24),(6,34),(4.8,35.4),(0,35.4)],f.z,14,upto=2);nut('rangenut',f(0,0,33.9),f.z,15,6,'boltzinc')
 for j,(a_,b_) in enumerate(u((770,210),(901,216))):box(f'rangebush{j}','rangepale',f(a_,b_,12.4),15,15,1.6,.9,x=f.x,y=f.y,upto=1);bolt(f'rangebolt{j}',f.at(a_,b_,14),8,5,True,'boltzinc',0)
 if lod<3:
  for j,(a_,b_) in enumerate(u((806,134),(868,130),(899,141),(790,212),(812,236),(862,236))):disc(f'rangerivet{j}','rangepale',f(a_,b_,12.6 if j not in(3,) else 15.6),[(2.4,0),(2.2,1),(0,1.5)],f.z,8,upto=0,share='rangerivet')
 box('rangeplug','plasticdark',f(*u((939,176))[0],1),25,30,14,3,x=f.x,y=f.y,upto=2,edge=1.2)
 P=[f(0,0,30),f(-14,5,30),f(-27,14,22.5),f(-62,21,22.5),f(-74,22,26),f(-93,22,26)] # single/gear_lever.png: flat strap with a step at either end
 with part('leverarm',2):along('l','trimblack',ring(5,18,2,1),np.array(P),f.z,least=(6 if lod<2 else 3,4))
 disc('levereye','trimblack',f(0,0,26.5),[(14,0),(14,7.5),(0,7.5)],f.z,18,upto=2);disc('leverpin','boltzinc',f(-92,22,19),[(9,0),(9,3),(5,4),(5,29),(7,31),(7,34),(4,36.5),(0,36.5)],f.z,14,upto=2)
 k=f(-92,22,34);b=Fr((-6.6,38.7*KY+29,-97.2),(0,1,0),(0,0,1))
 # cable bracket F4AZ-7B229-A: folds worked out from its three shop photos and the gearbox photo together (brfit.py); X along the two bolts, Y down, Z behind the front face
 o_=b(-29,-3,202);ex=unit(b.x*67+b.y*8);ey=unit(b.x*8-b.y*67);B3=lambda x,y,z:o_+ex*x+ey*y-b.z*z
 yc=lambda x:16.1-.149*x;yj=lambda x:39.7-.03*x;zj=lambda x,y:16.85+.12*y+.075*x;yf=lambda x:74.2-.214*x;ST=np.array([(0,0),(.05,.10),(.13,.34),(.26,.62),(.44,.83),(.68,.95),(1,1)]);S0=34.;SF=lambda x:S0+yf(x)-yj(x);ss=np.concatenate([[0],np.cumsum(np.hypot(*(np.diff(ST,axis=0)*(23,21)).T))]);ss*=S0/ss[-1]
 def fold_(x,s):
  g=0.
  if s<=0:q=(yc(x)+s,0.)
  elif s<S0:u,v=(float(np.interp(s,ss,ST[:,j])) for j in(0,1));q=(yc(x)+u*(yj(x)-yc(x)),v*zj(x,yj(x)))
  else:
   k=s-SF(x);r=3.
   if k<=-r:q=(yf(x)+k,zj(x,yf(x)+k))
   elif k>=r:q=(yf(x),zj(x,yf(x))-k)
   else:w_=(k+r)/(2*r);q=(yf(x)-r*(1-w_)**2,zj(x,yf(x))-r*w_**2)
   for c_ in(10.2,33.6): # two gussets pressed across the fold
    d=min(1,(6.5-abs(x-c_))/4.5)*min(1,(9.1-abs(k))/6.1)
    if abs(x-c_)<6.5 and abs(k)<9.1:g=max(g,3.2*d)
  return B3(x,q[0]-g*.7,q[1]-g*.7)
 y_=lambda x,y:(x,y-yc(x));p_=lambda x,y:(x,S0+y-yj(x));w3=lambda x,o:(x,SF(x)+o);n_=3 if lod<1 else 1
 ar=np.linspace(-1.5,2.55,(12,8,5,4)[lod]);OUT=[y_(-9.9,17.6),y_(-13,4),y_(-9,-10),y_(3,-14.6),y_(19.5,-14.8),y_(20.4,-13.2)]+[y_(67+13.2*np.cos(a),13.2*np.sin(a)) for a in ar]+[y_(53.6,5.2),y_(51.5,9.5),p_(55.1,42.5),p_(37,48.4),p_(39.1,55.4),p_(58.5,51.4),w3(58.5,0),w3(58.6,10.4),w3(6.6,48),w3(-15.8,49),w3(-4.9,0),p_(-6.5,60),p_(-8.7,39.7)]
 RD=[2,11,10,11,1,1]+[.05]*len(ar)+[1.5,3,2,2,2,3,2,3,9,.5,.5,3,5];OUT=[tuple(q[:2]) for q in np.asarray(rounded(OUT,RD,3 if lod<1 else 2))] if lod<2 else OUT
 x0_,x1_=-30.,95.;LN=[[(x0_,0.),(x1_,0.)]]+[[(x0_,float(q)),(x1_,float(q))] for q in (ss[1:] if lod<1 else ss[[2,4,6]] if lod<2 else ss[[3,6]])]+[[(x0_,SF(x0_)+q),(x1_,SF(x1_)+q)] for q in ((-3.,-1.,1.,3.) if lod<1 else (-3.,3.) if lod<2 else (0.,))]
 if lod<2:LN+=[[(c_+u,SF(c_+u)+v),(c_+u2,SF(c_+u2)+v2)] for c_ in(10.2,33.6) for (u,v),(u2,v2) in (((-2,-9),(-2,9)),((2,-9),(2,9)),((-6.5,-9),(-6.5,9)),((6.5,-9),(6.5,9)))]
 EX=[];HO=[[y_(c_+4.6*np.cos(a),4.6*np.sin(a)) for a in np.linspace(0,2*np.pi,10 if lod<1 else 6,endpoint=False)] for c_ in(0,67)] if lod<2 else []
 bent('cableplate','bracketblack',OUT,fold_,3.6,LN,EX,upto=3,holes=HO)
 for j,a_ in enumerate(((-29,-3),(38,5))):bolt(f'cablebolt{j}',b.at(*a_,202),10,7,True,'boltzinc',0)
 f0=B3(-3.6,75.3,25.5);f1=B3(-14.5,78.5,-23.3);e_=unit(f1-f0);h_=B3(-25.6,54.4,-19.5)-f1;h_=unit(h_-e_*(h_@e_));q_=Fr(f0,e_,h_) # the end flange: a across the wall, b up
 R_=[(-9,0),(50,0),(50,17),(46.6,18.4),(46.6,20.6),(50,22),(49,27),(33.5,27),(33.5,12),(27.7,6.5),(22,12),(22,29),(17,33),(1,33),(-9,24)];slab('cablelip','bracketblack',rounded(R_[::1],[3,1,1,.8,.8,1,2,2,5,5.5,5,2,5,5,6],n_),3.6,q_,b=.5 if lod<1 else 0,holes=[circle(4,9,21,12 if lod<1 else 8)] if lod<2 else [],upto=2)
 c1=q_(27.7,13,1.8);d_=unit(c1-k);tube('cableend','plugsteel',[k+d_*4,k+d_*20],5,n=8,k=4,upto=2);tube('cablebellows','cableblack',[k+d_*17,c1-d_*16],13,n=12,k=20,ribs=(12,.24),upto=3);v_=q_.z if q_.z@d_>0 else -q_.z;disc('cableferrule','plasticdark',c1,[(0,-18),(9.6,-18),(9.6,17),(0,17)] if lod>1 else [(5.4,-1.9),(10.5,-2.1),(10.5,-6),(8,-7),(8,-18),(0,-18),(0,17),(8,17),(8,7),(10.5,6),(10.5,2.1),(5.4,1.9),(5.4,-1.9)],v_,18,upto=2)
 tube('shiftcable','cableblack',[c1+d_*8,c1+d_*26,c1+d_*44+A(22,0,4),A(252,18,-120),A(268,40,-40),A(276,54,60),A(268,92,140)],7,n=8,k=14)
def lines():
 "Passenger's side: cooler lines with their fittings, the wiring socket with its loom, the filler tube with its yellow handle; the speed sensor of the other side."
 a=unit(A(-.984,-.179,0));o0,o1=A(-150,216*KY,-8),A(-147,213*KY,-57)
 for j,(o,P) in enumerate(((o0,[(-206,196,-26),(-214,172,-62),(-216,120,-92),(-222,40,-112),(-220,-10,-113),(-190,-90,-112),(-160,-170,-114),(-152,-240,-113),(-152,-330,-108)]),(o1,[(-200,186,-78),(-209,150,-104),(-216,100,-120),(-222,40,-130),(-220,-10,-131),(-190,-90,-132),(-160,-170,-135),(-152,-240,-134),(-152,-330,-129)]))):
  nut(f'coolerfit{j}',tuple(o+a*.3),a,22,9,'boltzinc',deep=3.);nut(f'coolernut{j}',tuple(o+a*9.2),a,16,10,'boltzinc',deep=2.);tube(f'cooler{j}','plugsteel',[tuple(o+a*12),tuple(o+a*30)]+P,5,n=6,k=22,upto=2)
 a=unit(A(.09,0,1));o=A(-146.6,447*KY,-70) # wiring plug: single/gearbox_right.png, upright in its cast seat
 disc('gplug','plasticdark',o,[(0,-2),(11.8,-2),(11.8,20),(13.4,21),(13.4,25),(11.5,27),(11.5,33),(0,33)],a,20,upto=3);e=o+a*32;tube('gloom','loom',[e-a*2,e+a*14,(-158,418,14),(-160,360,42),(-152,280,86),(-142,205,140),(-118,100,198),(-104,40,232)],8,n=8,k=18)
 tube('gdip','trimblack',[(-148.6,192*KY,-106),(-148,192*KY,-78),(-152,184,-50),(-164,176,-6),(-188,130,80),(-204,113,190),(-211,99,262),(-210,86,336)],8,n=8,k=18)
 disc('dipcap','yellow',(-210,78,334),[(0,-2),(9.5,-2),(11,-.5),(11,20),(8,22),(5,30),(0,30)],unit(A(0,-.36,1)),16);t=np.linspace(-pi*.5,pi*1.5,13);c=A(-210,78,334)+unit(A(0,-.36,1))*44
 with part('dipring',2):along('r','yellow',ring(6 if lod<2 else 7.5,6 if lod<2 else 7.5,1.5,1),[c+17*cos(a)*A(1,0,0)+17*sin(a)*unit(A(0,-.36,1)) for a in t[::(1,1,1,3)[lod]]],unit(A(0,1,.36)),False,least=(((13,5),(13,5),(9,5),(5,5))[lod]))
 # output shaft sensor, single/gear_out_sensor.png: round body in a round cast seat, plug forward across it, ear with its bolt below
 f=Fr((113.2,480*KY,-5),(0,1,0),(0,0,1));disc('outsensor','plasticdark',f.o,[(15.5,-3),(15.5,6),(13.5,7.5),(13.5,17),(12,19),(0,19)] if lod<1 else [(0,3),(15.5,3),(15.5,7),(13.5,8),(13.5,18),(0,18)],f.z,20,upto=2,tol=1. if lod<1 else 1.3)
 t_=Fr(f(-9,-1,12.5),(0,0,1),(1,0,0));t_=t_ if t_.z@A(0,-1,0)>0 else Fr(t_.o,-t_.x,t_.y);socket('outplug','plasticdark',t_,20,15,17,3,9)
 slab('outear','bracketgold',rounded([(-14,8),(-14,-8),(-9.5,-22),(-9.5,-35),(9.5,-35),(9.5,-22),(14,-8),(14,8)],[5,5,6,8,8,6,5,5],(2,1,1,1)[lod]),2.6,f.at(-3,0,7.4),b=.4,upto=1);disc('outpad','castalu',f(-3,-24.3,-5),[(0,0),(11,0),(10.5,12.8),(0,12.8)],f.z,16,upto=1);bolt('outbolt',f.at(-3,-24.3,10.1),8,5,True,'boltzinc',0)
def gearbox():bell();converter();case();rail();tail();levers();lines()
def shaft():
 """Drive shaft of the police car (4W7Z-4602-AA): 64.87 in from the tip of the sliding sleeve to the flange face (Dorman 976634), aluminium tube, two joints. Its first 100 mm slide inside the rear housing.
 Places along it from the side view shop_5w7z4602a_2: sleeve 147, front joint 197, tube 244 to 1540, rear joint 1588."""
 o=744;LEN=1647.7;J0,J1=o+197,o+1588
 disc('slip','plugsteel',(0,o,0),[(18.5,8),(18.5,1.5),(20,0),(25.8,0),(27,1.2),(27,146),(30,149),(30,152)] if lod<2 else [(0,0),(27,0),(27,152),(0,152)],(0,1,0),32,tol=.6)
 if lod<3:disc('slipin','sealblack',(0,o,0),[(18.5,7),(0,7)] if lod<2 else [(18.5,-.8),(0,-.8)],(0,1,0),16,upto=2)
 disc('tube','brushedalu',(0,o,0),[(0,240),(40,240),(44,244),(45.6,249),(45,253),(46,256),(50,270),(50,1512),(46,1526),(45,1529),(45.6,1533),(44,1538),(40,1542),(0,1542)],(0,1,0),32,dens=.8)
 for i,(y,d) in enumerate(((J0,1),(J1,-1))): # joints after driveshaft_yoke.png and shop_5w7z4602a_3, _4: two flat-eared forks at right angles, round bearing caps let into their eyes; caps 1.188 in, 3.625 in from face to face (Spicer 1350)
  disc(f'crosshub{i}','castiron',(0,y-11.5,0),[(0,1.5),(9,1.5),(12.5,0),(17.5,3),(17.5,20),(12.5,23),(9,21.5),(0,21.5)],(0,1,0),20,tol=1.15) # single/joint_cross.png: round middle with a dish on either face
  for k,(e,ax) in enumerate(((1,(1,0,0)),(-1,(0,0,1)))):
   ax=A(*ax);z=np.cross(ax,(0,1,0));n=(6,4,2,1)[lod];t=np.linspace(0,pi,2*n+1);last=i==1 and e==-1;h_=46 if not last else 40
   if not last:disc(f'forkhub{i}{k}','castiron',(0,y-e*h_,0),[(0,0),(28,0),(42,4),(46,10),(45,18),(30,22),(0,22)],(0,e,0),28)
   for s in(-1,1):
    L=[(-23,-36),(23,-36),*[(20.5*np.cos(a),20.5*np.sin(a)) for a in t]];L=loopz(L);w=Fr(A(0,y,0)+ax*s*28,z*e*(1 if s*e>0 else -1),(0,e,0));w=w if w.z@ax*s>0 else Fr(A(0,y,0)+ax*s*28,-w.x,(0,e,0))
    slab(f'fork{i}{k}{s}','castiron',L,16,w,b=2.);disc(f'jointcap{i}{k}{s}','plugsteel',A(0,y,0)+ax*s*43.2,[(15.1,-17),(15.1,2.8),(13.4,2.8),(13.,2.),(0,2.)],ax*s,20,upto=1,tol=1.1)
   disc(f'cross{i}{k}','castiron',A(0,y,0)-ax*32,[(0,0),(9.5,0),(9.5,64),(0,64)],ax,12)
   for s in(-1,1):disc(f'jointseal{i}{k}{s}','rubber',A(0,y,0)+ax*s*20,[(13.6,0),(14.4,3),(13.6,8),(0,8)],ax*s,16,upto=1)
 # flange: four arms round an open middle, 5.04 in across, 0.531 in thick, 12 mm holes (Dorman 697507 is its partner on the axle)
 E=o+LEN;f=Fr((0,E,0),(1,0,0),(0,0,1));ta=np.linspace(-1.35,1.35,(7,5,3,2)[lod]);P=[]
 for j in range(4):
  a=pi/4+j*pi/2;c=A(cos(a),sin(a));q=A(-sin(a),cos(a));P+=[tuple(c*(53+11*cos(u))+q*11*sin(u)) for u in ta]
  if lod<3:P+=[tuple(39*A(cos(a+pi/4+u),sin(a+pi/4+u))) for u in ((-.42,-.14,.14,.42) if lod<1 else (-.35,.35) if lod<2 else (0,))]
 slab('flange','castiron',P,13.5,f,b=1. if lod<2 else 0,holes=[circle(23,0,0,(20,12,8,6)[lod])[::-1]] if lod<3 else []) # its front lies 13.5 mm before the face
 disc('flangehub','castiron',(0,E-13,0),[(23,0),(33,0),(36,-6),(34,-14),(23,-14),(23,0)] if lod<3 else [(0,0),(36,0),(34,-14),(0,-14)],(0,1,0),24,upto=2)
 for j in range(4):a=pi/4+j*pi/2;bolt(f'flangebolt{j}',Fr((53*cos(a),E-13.6,53*sin(a)),(1,0,0),(0,0,1)),12,9,True,'boltzinc',2,points=12)
 for j,(y,a) in enumerate(((o+300,.8),(o+1480,2.6))):box(f'balance{j}','plugsteel',(49*cos(a),y,49*sin(a)),22,30,3,1,x=(-sin(a),0,cos(a)),y=(0,1,0),upto=0)
def model():
 with group('Gearbox'):gearbox()
 with group('DriveShaft',(0,744,0)):shaft()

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
CASE=[(-116,-128),(116,-128),(124,-62),(118.6,28.5),(87,78),(31.7,106.6),(-31.7,106.6),(-87,78),(-118.6,28.5),(-124,-62)];CR=[10,10,40]+[96]*6+[40] # square below, round barrel above
def casing(y,out=0.):
 "Corner points of the case at length y."
 k=np.interp(y,(165,300,440,490),(1,1,.95,.9));return [(x*k+np.sign(x)*out,z*(k if z>0 else 1)+out*(z>60)) for x,z in CASE]
def side_x(y,z):
 "Half width of the case at this height."
 P=rounded(casing(y),CR,6);P=P[P[:,0]>50];o=np.argsort(P[:,1]);return float(np.interp(z,P[o,1],P[o,0]))
RAIL=[(-148,172),(148,172),(148,418),(100,482),(-100,482),(-148,418)] # single/gear_under.png: straight up at the fluid pan
def bell_r(t,y):
 "Radius of the bell's skin at depth y: behind the flange it runs smoothly past the corners of the joint face."
 b=np.mean([ray(BASE,np.asarray(t)+d) for d in np.linspace(-.13,.13,9)],0);c=ray(rounded(casing(165),CR,3)[:-1],t);u=np.interp(y,(14,60,100,135,168),(0,.13,.36,.70,1.)) if lod else float(path([(14,0),(60,.13*100),(100,36),(135,70),(168,100)],200)[int(np.abs(path([(14,0),(60,13),(100,36),(135,70),(168,100)],200)[:,0]-y).argmin()),1])/100;return (b-7)*(1-u)+c*u
def scallop(P,R,t):
 "Inner side of a round pocket about every point: how far the skin may reach there."
 o=np.full(len(t),1e9)
 for x,y in P:h=x*np.cos(t)+y*np.sin(t);k=R*R-(x*x+y*y-h*h);o=np.minimum(o,np.where((k>0)&(h>0),h-np.sqrt(np.maximum(k,0)),1e9))
 return o
def bell():
 t=np.linspace(0,2*pi,(865,181,97,49)[lod]);b=np.mean([ray(BASE,t+d_) for d_ in np.linspace(-.05,.05,7)],0);full=np.maximum(np.maximum(b,ear(EARS,16,t)),ear(STARTER,14,t)) if lod<3 else b
 boss=np.maximum(np.maximum(bell_r(t,33),bell_r(t,15)),ear(EARS,14.5,t)) if lod<2 else None;inn=np.minimum(b-13,232);inn=np.where((abs(np.angle(np.exp(1j*(t-(pi+.17)))))<.2),np.minimum(b-13,219),inn)
 if lod<1:sm=lambda v:np.convolve(np.r_[v[-6:-1],v,v[1:6]],np.hanning(13)[1:-1]/np.hanning(13).sum(),'valid');full,boss=sm(full),sm(boss);sw=lambda v:np.convolve(np.r_[v[-32:-1],v,v[1:32]],np.hanning(65)[1:-1]/np.hanning(65).sum(),'valid') # cast fillets where an ear runs into the rim
 S=[[(y,np.minimum(bell_r(t,y),scallop(EARS,12.5,t)) if y<61 and lod<2 else bell_r(t,y)) for y in((168,152,135,118,100,80,60,33) if lod<1 else (168,135,100,60,33) if lod<2 else (168,135,100,60,14))]] # skin; step under the ears; their sides; flange; its edge; joint face; inside
 S+=[[(33,S[0][-1][1]),(33,boss)],[(33,boss),(14,boss)],[(14,boss),(14,full)]] if lod<2 else [[(14,S[0][-1][1]),(14,full)]]
 S+=[[(14,full),(0,full)],[(0,full),(0,inn)],[(0,inn),(14,inn-1),(60,bell_r(t,60)-9)]+([(y,sw(bell_r(t,y))-9) for y in(80,100,118,135)]+[(148,.55*(sw(bell_r(t,140))-9)+45),(158,0*t+100)] if lod<1 else [(100,bell_r(t,100)-9),(135,bell_r(t,135)-9),(158,0*t+100)]) if lod<2 else [(0,inn),(100,bell_r(t,100)-9),(158,0*t+90)]]
 at=lambda q:np.stack([np.stack([r*np.cos(t),0*t+y,r*np.sin(t)],1) for y,r in q]);K=[at(q) for q in S];W=np.concatenate(K).transpose(1,0,2);c=thin(W,TOL[lod]*(.3,.7,.35,.7)[lod]);k=(40,26,28,12)[lod];c=c if lod else np.array(sorted({*map(int,c),*map(int,thin(np.stack([full*np.cos(t),full*np.sin(t)],1)[:,None],.17))}));c=c if len(c)>=k else np.unique(np.rint(np.linspace(0,len(t)-1,k)).astype(int))
 if lod<1: # near: every ring keeps only the columns its own outline needs; the flat rings between two outlines are cut to fit both
  pk=lambda P,e:thin(np.asarray(P).transpose(1,0,2),e);C=[pk(K[0],.1),None,pk(K[2],.1),None,pk(K[4],.1),None,pk(K[6],.1)]
  with zipped(.3),part('bell'):
   for i in(0,2,4,6):sheet(f's{i}','castalu',K[i],M0,.1,'u',1.,(len(K[i]),2),rows=range(len(K[i])),cols=C[i],even=len(K[i])>2)
   for i,(u,v) in {1:(4-2,0),3:(4,2),5:(4,6)}.items():
    big,sml=(K[i][1],K[i][0]) if i<5 else (K[i][0],K[i][1]);e,h_=big[C[u][:-1]],sml[C[v][:-1]]
    if i==1 or i==3:e,h_=e[::-1],h_[::-1]
    poly(f'r{i}','castalu',e,e[:,[0,2]],holes=[(h_,h_[:,[0,2]])])
   for nm,P,c_ in(('back',K[0][0],C[0]),('floor',K[-1][-1],C[6])):poly(nm,'castalu',P[c_[:-1]],P[c_[:-1]][:,[0,2]])
 else:
  with zipped((.3,.6,1.2,2.)[lod]),part('bell'):
   for i,(q,P) in enumerate(zip(S,K)):
    ring_=len(q)==2 and q[0][0]==q[1][0];rr=np.array([r for _,r in q]);sheet(f"{'r' if ring_ else 's'}{i if lod<2 else (0,3,4,5,6)[i]}",'castalu',P,M0,.1,'u',1.,(len(q),k),rows=range(len(q)),cols=c,even=len(q)>2,flat=P[:,:,[0,2]] if ring_ else None) # flat steps keep the picture as a ring, so an ear does not pull it
   for nm,P in(('back',K[0][0]),('floor',K[-1][-1])):poly(nm,'castalu',P[c[:-1]],P[c[:-1]][:,[0,2]])
 for j,(x,z) in enumerate(EARS):
  if j==4: # eight holes in gear_mouth.png, seven bolts: the smallest hole stays empty
   disc('bellhole','castalu',(x,33 if lod<2 else 14,z),[(8.5,-2),(8.5,.6),(5,.6),(5,-6),(0,-6)],(0,1,0),18 if lod<2 else 8,upto=2);continue
  bolt(f'bellbolt{j}',Fr((x,33 if lod<2 else 15,z),(1,0,0),(0,0,-1)),13,9,False,'boltzinc',0)
 # ribs that run from the ears back to the case, and the two beams from the pan rail to the lowest bolts
 q=lambda a,y,o:(cos(a)*(float(bell_r(np.array([a]),y)[0])+o),y,sin(a)*(float(bell_r(np.array([a]),y)[0])+o))
 for j,(a0,a1,o) in enumerate(((1.98,1.86,2),(1.16,1.28,2),(.20,.34,3))):
  P=[q(a0+(a1-a0)*u,56+u*110,o) for u in np.linspace(0,1,7)];tube(f'bellrib{j}','castalu',P,6.5,n=10 if lod<1 else 6,k=20,upto=2,right=(-sin(a0),0,cos(a0)))
 # single/gear_right.png: the broad rib that sweeps from the eye on the case down to the starter's ear
 a_=lambda z,y:pi-np.arcsin(z/float(bell_r(np.array([pi]),y)[0]));P=[(-side_x(262,30)+3,262,30),(-side_x(214,0)+1,214,0),(-side_x(180,-22)-1,180,-22)]+[q(a_(z,y),y,0) for y,z in((150,-38),(118,-47),(88,-52),(58,-54))];tube('bellsweep','castalu',P,9,n=8 if lod<1 else 6,k=20,upto=2,right=(0,.5,.8))
 for s,n in((1,0),(-1,1)):
  with part(f'beam{n}',2):along('b','castalu',ring(15,26,4,2),[(s*138,190,-134),(s*137,120,-148),(s*(127 if s>0 else 133),64,-163)],(1,0,0),least=(3,4))
 # inspection opening with its black rubber plug, seen from below
 y0,y1=36,72;p0,p1=q(-pi/2,y0,0),q(-pi/2,y1,0);d=unit(A(0,p1[1]-p0[1],p1[2]-p0[2]));f=Fr((2,54,(p0[2]+p1[2])/2),(1,0,0),-d)
 disc('inspectboss','castalu',f.o,[(29,-9),(28,4),(26,5.5),(22,5.5),(21.5,2),(0,2)],f.z,28,upto=2);disc('inspectplug','rubber',f.o,[(21.4,1),(21.4,5),(19,6.4),(15,4.6),(0,4.2)],f.z,24,upto=2)
def converter():
 "After converter.png and PICT7482: stepped front cover with four studs, a pilot in the middle, the welded seam round the rim, the dished back with its hub."
 disc('converter','convertersteel',(0,100,0),[(0,90),(16,90),(18.5,87),(18.5,70.5),(36,70.5),(39,69),(52,69),(57,66),(91,66),(97,61),(118,60.2),(125,59),(131,56.8),(136.5,53.4),(141.4,48.8),(145.4,43),(149.6,29),(150,24.4),(153,20),(153,5),*([tuple(q) for q in path([(149.3,.9),(147.7,-7),(145,-17),(140.5,-26),(134,-34),(126,-41),(116,-46.5),(105,-50.5),(92,-54)],8)]),(64,-52),(44,-56),(30,-58),(30,-80),(0,-80)],(0,-1,0),56,tol=(.8,1.,.9,.6)[lod])
 for j in range(4):a=pi/4+j*pi/2;disc(f'stud{j}','plugsteel',(134*cos(a),45,134*sin(a)),[(8,-4),(8,4),(5,5),(5,38),(0,38)],(0,-1,0),12,upto=1)
def tap(name,s,y,z,r=8,l=13,lean=0.,out=0.):
 "Round pressure tap: a cast stub with a recessed plug."
 x=side_x(y,z)-6;a=unit(A(s,0,-lean));disc(name,'castalu',(s*x,y,z),[(r+1.5,0),(r,l+4+out),(r-1.5,l+6+out),(r-3,l+6+out),(r-3,l+3+out),(0,l+3+out)],a,14,upto=1)
def case():
 Y=(166,196,300,440,488);rows=[];n=(4,3,2,1)[lod]
 for y in Y:L=rounded(casing(y),CR,n);rows.append(np.stack([L[:,0],0*L[:,0]+y,L[:,1]],1))
 lofted('case','castalu',rows,None,(.6,.8,.8,.8)[lod],((5,16),(5,12),(3,10),(3,8))[lod])
 L=rounded(casing(488,9),CR,n);slab('caseflange','castalu',L*[1,1],17,Fr((0,506,0),(1,0,0),(0,0,1)),b=1.5)
 for j,(x,z) in enumerate(((96,-108),(-96,-108),(108,10),(-108,10),(64,94),(-64,94))):disc(f'caseboss{j}','castalu',(x,489,z),[(0,-24),(11,-24),(11,0),(0,0)],(0,1,0),14,upto=1)
 # cast ribs round the case, standing off its skin
 for j,y in enumerate((196,262,352,420)):
  L=path(np.array(rounded(casing(y,2.),CR,4)),80,False);k=(L[:,1]>-70);i=np.flatnonzero(k);L=np.concatenate([L[i[0]:i[-1]+1]] if (np.diff(i)==1).all() else [L[i[np.flatnonzero(np.diff(i)>1)[0]+1]:],L[:i[np.flatnonzero(np.diff(i)>1)[0]]+1]])
  if lod<3:
   with part(f'casering{j}',2):along('r','castalu',ring(8,9,2,1),np.stack([L[:,0],0*L[:,0]+y,L[:,1]],1)[thin(np.stack([L[:,0],0*L[:,0],L[:,1]],1)[:,None],(.5,1.,2.,3.)[lod])],(0,1,0),least=((8,4),(6,4),(5,5),(4,5))[lod],tol=.8)
 for s,n_ in((1,0),(-1,1)):
  for j,(ya,yb,z) in enumerate(((196,352,-22),(262,420,26)) if s>0 else ((352,420,-36),(262,420,38),(352,420,4))):box(f'caserail{n_}{j}','castalu',(s*(side_x((ya+yb)/2,z)-3),(ya+yb)/2,z-4),yb-ya,8,9,1.5,x=(0,1,0),y=(0,0,1) if s>0 else (0,0,-1),upto=1)
 # round housings that stand on the pan rail
 for s,j,y,z,r in((1,0,226,-52,24),(-1,1,392,-66,27),(-1,2,298,-60,27),(1,3,362,-70,22)):
  disc(f'servo{j}','castalu',(s*(side_x(y,-90)-8),y,-134),[(r+3,0),(r,6),(r,134+z-4),(r-4,134+z),(0,134+z)],(0,0,1),24,upto=2)
  if j==0:
   for i in range(5):disc(f'servofin{i}','castalu',(s*(side_x(y,-90)-8),y,-122+i*13),[(r-2,0),(r+2.4,.4),(r+2.4,2.6),(r-2,3)],(0,0,1),24,upto=0)
 for j,a in enumerate(((-1,356,-106),(-1,337,-106),(-1,306,-104,9,36,.6),(-1,474,-104),(1,410,-108),(1,446,-104),(1,196,-112))):tap(f'tap{j}',*a,**({} if len(a)>3 else dict(lean=.45))) # single/gear_right.png: two between the round housings, the third stands out in front of the forward one
 with part('lifteye',1):plate('e','castalu',rounded([(-30,-10),(30,-10),(30,14),(-30,14)],[6]*4,3),6,Fr((-side_x(388,56)+4,388,56),(0,-1,0),unit(A(.45,0,.9))),b=1,holes=[circle(6,-14,3,12)[::-1],circle(6,12,3,12)[::-1]])
 disc('caseeye','castalu',(-116,296,20),[(15,0),(14.5,10),(9,10),(8.5,3),(0,3)],(-1,0,0),20,upto=1);disc('caseeye1','castalu',(116,340,8),[(13,0),(12.5,8),(8,8),(7.5,2),(0,2)],(1,0,0),20,upto=1)
 slab('caselabel','label',rounded([(-35,-26),(35,-26),(35,26),(-35,26)],[4]*4,2),1.2,Fr((-124.2,311,-32),(0,-1,0),unit(A(-.07,0,1))),b=0);disc('labelpin','castalu',(-122.9,306,-37),[(5.4,0),(5,5.6),(0,7)],(-1,0,0),12,upto=1);disc('caseeye2','castalu',(-117,384,18),[(10,0),(9.6,8),(6,8),(5.6,2),(0,2)],(-1,0,0),16,upto=1)
def rail():
 "Flange of the case and the pressed fluid pan under it: both rear corners cut off, a square dome over the filter, fourteen bolts."
 f=Fr((0,0,-142));slab('panrail','castalu',loop_in(RAIL,20),13,f.at(0,0,1),b=1.5);L=loop_in(RAIL,20);R=[(0,2),(0,0),(17,0),(19.5,-2.5),(21,-8),(23,-34),(26,-39),(32,-41)]
 with part('gpan'),zipped((.15,.5,1.,1.5)[lod]):r=np.array([f(loop_in(RAIL,20+d,d)[:,0],loop_in(RAIL,20+d,d)[:,1],z) for d,z in R]);_,c=sheet('w','pansteel',r,M0,1,'u',1,((8,14),(6,12),(4,10),(3,8))[lod],even=True);poly('b','pansteel',r[-1][c[:-1]],loop_in(RAIL,52,32)[c[:-1]]);poly('top','pansteel',r[0][c[:-1]],L[c[:-1]],dens=.5)
 u=lambda px,py:(172+(542-px)*.674,(py-235)*.70);GB=path(loop_in(RAIL,20,8.6),1200,False) # bolts run along the middle of the rim
 for j,(px,py) in enumerate(((210,43),(316,37),(428,33),(518,68),(526,174),(528,307),(529,385),(437,435),(333,435),(231,432),(112,92),(95,176),(95,290),(116,380))):
  y,x=u(px,py);x,y=GB[int(np.linalg.norm(GB-(x,y),axis=1).argmin())];bolt(f'gpanbolt{j}',Fr((x,y,-142.4),(1,0,0),(0,-1,0)),10,6,True,'boltzinc',0,6.)
 q=ring(1,1,.2,4);g=Fr((4,366,-183),(1,0,0),(0,-1,0));S=[(100,104,-3),(96,100,1),(78,82,11),(70,74,14.5),(60,64,15.5)]
 with part('gpandome'):r=np.array([g(ring(w,h,min(22,w*.24),4)[:,0],ring(w,h,min(22,w*.24),4)[:,1],z) for w,h,z in S]);_,c=sheet('w','pansteel',r,M0,.6,'u',1,((5,14),(4,10),(3,8),(2,8))[lod],even=True);poly('t','pansteel',r[-1][c[:-1]],ring(60,64,14.4,4)[c[:-1]])
 disc('gpandimple','pansteel',(71,435,-182),[(8,0),(6,3),(3,3.4),(0,3.4)],(0,0,-1),14,upto=0)
def tail():
 "Rear housing: a bolted flange, a smooth cone and the seal the drive shaft slides through."
 disc('tail','castalu',(0,506,0),[(0,0),(107,0),(107,11),(84,11.2),(80,18),(75,50),(67,88),(56,130),(48,172),(44.5,204),(44,219),(48.5,224),(48.5,245),(45,249),(0,249)],(0,1,0),36)
 disc('tailseal','sealblack',(0,753,0),[(0,-5),(42,-5),(42,0),(41.6,2.4),(40.4,4.4),(38.6,5.6),(36.5,6),(34.6,5.6),(33,4.4),(31.8,2.4),(31,0),(30,-2),(0,-2)],(0,1,0),36,upto=2)
 for j in range(6):a=pi/6+2*pi*j/6;x,z=95.3*cos(a),95.3*sin(a);bolt(f'tailbolt{j}',Fr((x,517,z),(1,0,0),(0,0,-1)),13,8,False,'boltzinc',0)
 tube('tailrib','castalu',[(0,540,76),(0,580,69),(0,636,54),(0,690,45)],7,n=6,k=6,upto=1,right=(1,0,0))
 box('tailfoot','castalu',(0,568,-80),72,58,40,8,upto=2,low=True);box('tailmount','rubber',(0,568,-104),110,66,40,10,edge=4);slab('tailplate','castiron',ring(220,80,12,3),7,Fr((0,568,-112)),b=1.5)
 for j,x in enumerate((-38,38)):disc(f'tailstud{j}','boltzinc',(x,568,-111),[(6,0),(6,30),(5,31.5),(0,31.5)],(0,0,-1),12,upto=1);nut(f'tailnut{j}',(x,568,-116.4),(0,0,-1),18,11,'boltzinc')
 # speed sensor, driver's side: single/gear_left.png (hangs down out of the housing, clamp and bolt behind it) and single/gear_speed_sensor.png (barrel, ribbed end, plug beside the barrel)
 a=unit(A(.62,0,-.79));y_=A(0,1.,0);o=A(47,640,-18);v=unit(np.cross(y_,a));disc('speedboss','castalu',o,[(0,-14),(18,-14),(17,13),(0,13)],a,20,upto=2)
 disc('speedsensor','plasticdark',o+a*12,[(0,-2),(14.5,-2),(14.5,4),(11,5.5),(11,34),(12.3,35),(12.3,38),(11.4,39),(11.4,41),(12.3,42),(12.3,50),(10,51),(9,47),(0,47)],a,20,upto=2)
 g=Fr(o+a*30-v*7,y_,-v);g=g if np.dot(np.cross(g.x,g.y),a)>0 else Fr(g.o,-g.x,g.y);box('speedbridge','plasticdark',o+a*31-v*11,13,14,20,2,x=y_,y=v,upto=1,edge=1);socket('speedplug','plasticdark',Fr(o+a*24-v*20,-y_,v) if np.cross(-y_,v)@a>0 else Fr(o+a*24-v*20,y_,v),17,13,28,3,10)
 c_=Fr(o+a*13.4,y_,np.cross(a,y_));slab('speedclamp','bracketgold',rounded([(-13,-9),(20,-9),(33,-8),(33,8),(20,9),(-13,9)],[4,6,7,7,6,4],(3,2,1,1)[lod]),2.4,c_,b=.4,upto=1);disc('speedear','castalu',c_(25,0,-16),[(0,0),(9.5,0),(8.5,16),(0,16)],a,14,upto=1);bolt('speedbolt',c_.at(25,0,2.4),8,5,True,'boltzinc',0)
def levers():
 "Driver's side: gear position sensor, its lever and pin, the cable with its bellows and the folded bracket that holds it."
 x0=side_x(285,-104);f=Fr((x0+24,285,-104),(0,1,0),(0,0,1)) # c = outwards
 disc('sensorstub','castalu',(x0-8,285,-104),[(24,0),(24,32),(0,32)],(1,0,0),24,upto=2)
 u=lambda *L:[((x-838)*.62,(207-y)*.62) for x,y in L] # single/range_sensor.png, .62 mm a pixel, hub in the middle
 O=u((750,190),(756,222),(790,238),(832,250),(872,238),(890,262),(908,268),(918,240),(921,205),(920,150),(880,124),(806,128),(764,158));slab('rangesensor','plasticdark',rounded(O,[5,6,8,12,5,5,5,4,3,7,7,7,8],(3,2,1,1)[lod]),13,f,b=1.5,holes=[rounded(u((898,238),(913,238),(906,257)),[1.6]*3,2 if lod<1 else 1)[::-1]] if lod<2 else [])
 slab('rangecover','plasticdark',rounded(u((768,185),(792,225),(832,238),(868,228),(886,196),(908,150),(878,134),(810,138),(774,162)),[5]*9,(3,2,1,1)[lod]),3,f.at(0,0,12.8),b=1,upto=2)
 disc('rangering','rangepale',f(0,0,15),[(17.5,0),(17.5,4),(10.5,4),(9,1)],f.z,24,upto=2);disc('rangeshaft','plugsteel',f(0,0,10),[(8.8,0),(8.8,24),(6,24),(6,34),(4.8,35.4),(0,35.4)],f.z,14,upto=2);nut('rangenut',f(0,0,33.9),f.z,15,6,'boltzinc')
 for j,(a_,b_) in enumerate(u((770,210),(901,216))):box(f'rangebush{j}','rangepale',f(a_,b_,12.4),15,15,1.6,2.5,x=f.x,y=f.y,upto=1);bolt(f'rangebolt{j}',f.at(a_,b_,14),8,5,True,'boltzinc',0)
 if lod<3:
  for j,(a_,b_) in enumerate(u((806,134),(868,130),(899,141),(790,212),(812,236),(862,236))):disc(f'rangerivet{j}','rangepale',f(a_,b_,12.6 if j not in(3,) else 15.6),[(2.4,0),(2.2,1),(0,1.5)],f.z,8,upto=0,share='rangerivet')
 box('rangeplug','plasticdark',f(*u((939,176))[0],1),25,30,14,3,x=f.x,y=f.y,upto=2,edge=1.2)
 P=[f(0,0,30),f(-14,5,30),f(-27,14,22.5),f(-62,21,22.5),f(-74,22,26),f(-93,22,26)] # single/gear_lever.png: flat strap with a step at either end
 with part('leverarm',2):along('l','trimblack',ring(5,18,2,1),np.array(P),f.z,least=(6 if lod<2 else 3,4))
 disc('levereye','trimblack',f(0,0,26.5),[(14,0),(14,7.5),(0,7.5)],f.z,18,upto=2);disc('leverpin','boltzinc',f(-92,22,19),[(9,0),(9,3),(5,4),(5,29),(7,31),(7,34),(4,36.5),(0,36.5)],f.z,14,upto=2)
 k=f(-92,22,34);b=Fr((0,82,-118),(0,1,0),(0,0,1))
 # cable bracket traced from its photo (single/gear_cable_bracket.png six times enlarged, .107 mm a pixel): strap with two round lobes on the bell, a neck under it, a plate folded in below the cable, a lip at its front end that holds the cable
 uv=lambda *P:np.array([(-29+(x-180)*.107,-3-(y-250)*.107) for x,y in P])
 slab('cableplate','bracketblack',rounded(uv((58,150),(888,38),(897,264),(745,268),(655,268),(112,385)),[8,10,10,6,4,4],3 if lod<1 else 1),5,b.at(0,0,197),b=.8)
 box('cablefoot0','castalu',b(-29,-4,176),20,20,22,4,x=b.x,y=b.y,upto=1);box('cablefoot1','castalu',b(38,5,140),20,20,58,4,x=b.x,y=b.y,edge=2 if lod<1 else 0,n=2 if lod<1 else 1,low=True)
 for j,a_ in enumerate(((-29,-3),(38,5))):bolt(f'cablebolt{j}',b.at(*a_,202),10,7,True,'boltzinc',0)
 p0,p1=uv((255,505),(590,420));e_=unit(b(*p1,0)-b(*p0,0));w_=np.cross(b.z,e_);h_=unit(w_*cos(.70)+b.z*sin(.70));o_=b(*p0,193.);g_=Fr(o_,e_,h_);dn=lambda P:np.stack([((b(*q,193.)-o_)@e_,((b(*q,193.)-o_)@w_)/cos(.70)) for q in P])
 slab('cablefold','bracketblack',rounded(dn(uv((255,500),(590,415),(760,385),(803,520),(395,800),(190,935),(160,650),(272,640)))[::-1],[2,2,4,4,8,4,3,4],1),3.5,g_,b=.8)
 slab('cableneck','bracketblack',rounded(uv((285,322),(640,247),(716,320),(592,384),(594,452),(262,540),(190,400)),[2,2,4,4,2,2,4],1),3.5,b.at(0,0,192.8),b=.8 if lod<1 else 0,upto=2)
 a0,a1=[g_(*q,0) for q in dn(uv((163,665),(188,925)))];l_=unit(a1-a0);n_=np.cross(e_,l_);n_=unit(-g_.z-l_*(-g_.z@l_));L_=float(np.linalg.norm(a1-a0));q_=Fr(a0,l_,n_);c1=q_(L_*.5,21,0)
 slab('cablelip','bracketblack',rounded([(0,0),(L_,0),(L_-3,40),(3,40)],[2,2,8,8],2),3.5,q_,b=.8 if lod<1 else 0,upto=2)
 for j in(0,1):
  m0,m1=[g_(*q,3.2) for q in dn(uv(*(((395,560),(300,745)),((585,480),(520,640)))[j]))];r_=unit(m1-m0);slab(f'cablerib{j}','bracketblack',rounded([(0,-3.4),(float(np.linalg.norm(m1-m0)),-3.4),(float(np.linalg.norm(m1-m0)),3.4),(0,3.4)],[3.3]*4,2),2.,Fr(m0,r_,np.cross(g_.z,r_)),b=.6,upto=0)
 d_=unit(c1-k);tube('cableend','plugsteel',[k+d_*4,k+d_*20],5,n=8,k=4,upto=2);tube('cablebellows','cableblack',[k+d_*17,c1-d_*10],15,n=12,k=20,ribs=(12,.24),upto=3);disc('cableferrule','plasticdark',c1-d_*12,[(13,-2),(13,8),(17,9),(17,24),(0,24)],d_,18,upto=2)
 tube('shiftcable','cableblack',[c1+d_*8,c1+d_*26,c1+d_*44+A(22,0,4),A(252,18,-120),A(268,40,-40),A(276,54,60),A(268,92,140)],7,n=8,k=14)
def lines():
 "Passenger's side: cooler lines with their fittings, the wiring socket with its loom, the filler tube with its yellow handle; the speed sensor of the other side."
 for j,(y,z) in enumerate(((258,-58),(256,-88))):
  x=side_x(y,z);disc(f'coolerboss{j}','castalu',(-x+4,y,z),[(15,0),(14,16),(0,16)],(-1,0,0),18,upto=2);nut(f'coolerfit{j}',(-x-11.6,y,z),(-1,0,0),22,9,'boltzinc',deep=3.);nut(f'coolernut{j}',(-x-20.4,y,z),(-1,0,0),16,10,'boltzinc',deep=2.);tube(f'cooler{j}','plugsteel',[(-x-24,y,z),(-x-40,y-2,z),(-x-54,y-30,z-2),(-205,150,-84-j*18),(-222,40,-112-j*18),(-220,-10,-113-j*18),(-192,-100,-104-j*20),(-154,-200,-80-j*21),(-152,-330,-80-j*21)],5,n=6,k=22,upto=2)
 a=unit(A(-.42,0,1));o=A(-side_x(440,-100)-4,440,-124);disc('plugsocket','castalu',o,[(0,-6),(17,-6),(15.5,30),(14.5,31.5),(0,31.5)],a,20,upto=3) # single/gear_right.png and gear_socket.png: upright cast stub on the pan rail with the black plug on top
 disc('gplug','plasticdark',o+a*31,[(0,-2),(12.5,-2),(12.5,20),(13.4,21),(13.4,25),(11.5,27),(11.5,33),(0,33)],a,20,upto=3);e=o+a*63;tube('gloom','loom',[e-a*2,e+a*16,(-180,410,-10),(-170,310,56),(-150,200,122),(-120,100,196),(-104,40,232)],8,n=8,k=18)
 disc('dipboss','castalu',(-104,214,-104),[(16,0),(15,36),(0,36)],unit(A(-1,0,.9)),18,upto=2);tube('gdip','trimblack',[(-126,214,-84),(-148,210,-62),(-176,180,-10),(-198,110,90),(-206,34,200),(-208,14,300),(-208,-2,345)],8,n=8,k=18)
 disc('dipcap','yellow',(-208,-1.6,343),[(0,-2),(9.5,-2),(11,-.5),(11,20),(8,22),(5,30),(0,30)],unit(A(0,-.36,1)),16);t=np.linspace(-pi*.5,pi*1.5,13);c=A(-208,-1.6,343)+unit(A(0,-.36,1))*44
 with part('dipring',2):along('r','yellow',ring(6 if lod<2 else 7.5,6 if lod<2 else 7.5,1.5,1),[c+17*cos(a)*A(1,0,0)+17*sin(a)*unit(A(0,-.36,1)) for a in t[::(1,1,1,3)[lod]]],unit(A(0,1,.36)),False,least=(((13,5),(13,5),(9,5),(5,5))[lod]))
 # output shaft sensor, single/gear_out_sensor.png: round body in a round cast seat, plug forward across it, ear with its bolt below
 x=side_x(443,-40)-3;f=Fr((x,443,-40),(0,1,0),(0,0,1));disc('outseat','castalu',f.o,[(0,-5),(20,-5),(19,4),(0,4)],f.z,20,upto=1);disc('outsensor','plasticdark',f.o,[(0,3),(15.5,3),(15.5,10),(13.5,12),(13.5,18),(12,20),(0,20)],f.z,20,upto=2)
 t_=Fr(f(-9,-1,12.5),(0,0,1),(1,0,0));t_=t_ if t_.z@A(0,-1,0)>0 else Fr(t_.o,-t_.x,t_.y);socket('outplug','plasticdark',t_,20,15,17,3,9)
 slab('outear','plasticdark',rounded([(-9,-6),(-9,-33),(9,-33),(9,-6)],[2,8.5,8.5,2],(3,2,1,1)[lod]),7,f.at(-3,0,3),b=.8,upto=1);disc('outpad','castalu',f(-3,-24.3,-5),[(0,0),(11,0),(10.5,8.4),(0,8.4)],f.z,16,upto=1);bolt('outbolt',f.at(-3,-24.3,10),8,5,True,'boltzinc',0)
def gearbox():bell();converter();case();rail();tail();levers();lines()
def shaft():
 "Drive shaft from the gearbox (y = 742) back to the axle: balanced aluminium tube, two joints with their crosses."
 o=742;E=o+1656;disc('slip','plugsteel',(0,o,0),[(0,0),(27,0),(27,60),(31,64),(31,78),(0,78)],(0,1,0),24);disc('tube','brushedalu',(0,o+150,0),[(0,-6),(40,-6),(44,0),(46,10),(50,24),(50,1404),(46,1418),(44,1428),(40,1434),(0,1434)],(0,1,0),32,dens=.8)
 for i,(y,d) in enumerate(((o+112,1),(E-38,-1))): # joints after driveshaft_yoke.png: two flat-eared forks at right angles, round bearing caps let into their eyes
  disc(f'crosshub{i}','castiron',(0,y-11.5,0),[(0,1),(8,1),(12,0),(15.5,3.5),(15.5,19.5),(12,23),(8,22),(0,22)],(0,1,0),20) # single/joint_cross.png: round middle with a dish on either face
  for k,(e,ax) in enumerate(((1,(1,0,0)),(-1,(0,0,1)))):
   ax=A(*ax);z=np.cross(ax,(0,1,0));n=(5,4,2,1)[lod];t=np.linspace(0,pi,2*n+1)
   disc(f'forkhub{i}{k}','castiron',(0,y-e*37,0),[(0,0),(33,0),(44,3),(46,9),(40,14),(20,16),(0,16)],(0,e,0),28)
   for s in(-1,1):
    L=[(-23,-32),(23,-32),*[(19*np.cos(a),19*np.sin(a)) for a in t]];L=loopz(L);w=Fr(A(0,y,0)+ax*s*30,z*e*(1 if s*e>0 else -1),(0,e,0));w=w if w.z@ax*s>0 else Fr(A(0,y,0)+ax*s*30,-w.x,(0,e,0))
    slab(f'fork{i}{k}{s}','castiron',L if lod<3 else L,16,w,b=2.);disc(f'jointcap{i}{k}{s}','plugsteel',A(0,y,0)+ax*s*44,[(15.5,0),(15.5,3.2),(13.6,3.2),(13.2,2.2),(0,2.2)],ax*s,20,upto=1)
   disc(f'cross{i}{k}','castiron',A(0,y,0)-ax*32,[(0,0),(8,0),(8,64),(0,64)],ax,12)
   for s in(-1,1):disc(f'jointseal{i}{k}{s}','rubber',A(0,y,0)+ax*s*21,[(13.6,0),(14.4,3),(13.6,8),(0,8)],ax*s,16,upto=1)
 disc('flangehub','castiron',(0,E-4,0),[(0,-16),(30,-16),(36,-4),(40,6),(0,6)],(0,1,0),24);disc('flange','castiron',(0,E-4,0),[(24,0),(60,0),(62,2),(67,3),(67,10.5),(65.5,12),(24,12),(24,0)] if lod<3 else [(0,0),(67,0),(67,12),(0,12)],(0,1,0),36) # shaft_flange.png: a round plate, bolts 76 mm from each other
 for j in range(4):a=pi/4+j*pi/2;bolt(f'flangebolt{j}',Fr((54*cos(a),E-4,54*sin(a)),(1,0,0),(0,0,1)),12,9,True,'boltzinc',2,points=12)
 for j,(y,a) in enumerate(((o+210,.8),(o+1430,2.6))):box(f'balance{j}','plugsteel',(49*cos(a),y,49*sin(a)),22,30,3,1,x=(-sin(a),0,cos(a)),y=(0,1,0),upto=0)
def model():
 with group('Gearbox'):gearbox()
 with group('DriveShaft',(0,742,0)):shaft()

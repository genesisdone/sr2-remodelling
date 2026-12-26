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
# Published: pan 14.5 x 13.5 in, 3.5 to 4.5 in deep (Dorman 265-813); whole gearbox 32.5 in with the 10.5 in rear housing (Gearstar), police version with the long 11.25 in housing. The photo's scale follows from the pan.
KC=1.173;JOINT=558.8;TAIL=285.75;Yc=lambda y:165+(y-165)*KC
CASE=[(x*KC,z*KC) for x,z in ((-116,-128),(116,-128),(124,-62),(118.6,28.5),(87,78),(31.7,106.6),(-31.7,106.6),(-87,78),(-118.6,28.5),(-124,-62))];CR=[12,12,47]+[112]*6+[47] # square below, round barrel above
def casing(y,out=0.):
 "Corner points of the case at length y."
 k=np.interp(y,(165,323,487,540),(1,1,.95,.9));return [(x*k+np.sign(x)*out,z*(k if z>0 else 1)+out*(z>60)) for x,z in CASE]
def side_x(y,z):
 "Half width of the case at this height."
 P=rounded(casing(y),CR,6);P=P[P[:,0]>50];o=np.argsort(P[:,1]);return float(np.interp(z,P[o,1],P[o,0]))
RAIL=[(-171.45,180),(171.45,180),(171.45,443),(121,548.3),(-121,548.3),(-171.45,443)] # single/gear_under.png: straight up at the fluid pan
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
 a_=lambda z,y:pi-np.arcsin(z/float(bell_r(np.array([pi]),y)[0]));P=[(-side_x(279,35)+3,279,35),(-side_x(222,0)+1,222,0),(-side_x(183,-24)-1,183,-24)]+[q(a_(z,y),y,0) for y,z in((150,-38),(118,-47),(88,-52),(58,-54))];tube('bellsweep','castalu',P,9,n=8 if lod<1 else 6,k=20,upto=2,right=(0,.5,.8))
 for s,n in((1,0),(-1,1)):
  with part(f'beam{n}',2):along('b','castalu',ring(15,26,4,2),[(s*160,196,-157),(s*152,124,-158),(s*(127 if s>0 else 133),64,-163)],(1,0,0),least=(3,4))
 # inspection opening with its black rubber plug, seen from below
 y0,y1=36,72;p0,p1=q(-pi/2,y0,0),q(-pi/2,y1,0);d=unit(A(0,p1[1]-p0[1],p1[2]-p0[2]));f=Fr((2,54,(p0[2]+p1[2])/2),(1,0,0),-d)
 disc('inspectboss','castalu',f.o,[(29,-9),(28,4),(26,5.5),(22,5.5),(21.5,2),(0,2)],f.z,28,upto=2);disc('inspectplug','rubber',f.o,[(21.4,1),(21.4,5),(19,6.4),(15,4.6),(0,4.2)],f.z,24,upto=2)
def converter():
 "After converter.png and PICT7482: stepped front cover with four studs on the flexplate's 11.375 in circle, 12.75 in across (published), a 1.375 in pilot in the middle, the welded seam round the rim, the dished back with its hub."
 disc('converter','convertersteel',(0,100,0),[(0,90),(15.2,90),(17.5,87),(17.5,70.5),(36,70.5),(39,69),(52,69),(57,66),(91,66),(97,61),(125,60.2),(134,59),(141,56.4),(147,52.6),(152,47),(156,38),(158.6,29),(159,24.4),(161.95,20),(161.95,5),*([tuple(q) for q in path([(158.2,.9),(156.4,-7),(153.4,-17),(148,-26),(140.8,-34),(131.7,-41),(120,-46.5),(107.5,-50.5),(92,-54)],7)]),(64,-52),(44,-56),(30,-58),(30,-80),(0,-80)],(0,-1,0),56,tol=(.8,1.,.9,.6)[lod])
 for j in range(4):a=pi/4+j*pi/2;disc(f'stud{j}','plugsteel',(144.45*cos(a),45,144.45*sin(a)),[(8,-4),(8,4),(5,5),(5,38),(0,38)],(0,-1,0),12,upto=1)
def tap(name,s,y,z,r=8,l=13,lean=0.,out=0.):
 "Round pressure tap: a cast stub with a recessed plug."
 x=side_x(y,z)-6;a=unit(A(s,0,-lean));disc(name,'castalu',(s*x,y,z),[(r+1.5,0),(r,l+4+out),(r-1.5,l+6+out),(r-3,l+6+out),(r-3,l+3+out),(0,l+3+out)],a,14,upto=1)
def case():
 Y=(166,201,323,487,541);rows=[];n=(4,3,2,1)[lod]
 for y in Y:L=rounded(casing(y),CR,n);rows.append(np.stack([L[:,0],0*L[:,0]+y,L[:,1]],1))
 lofted('case','castalu',rows,None,(.6,.8,.8,.8)[lod],((5,16),(5,12),(3,10),(3,8))[lod])
 L=rounded(casing(541,7),CR,n);slab('caseflange','castalu',L*[1,1],17,Fr((0,JOINT,0),(1,0,0),(0,0,1)),b=1.5)
 for j,(x,z) in enumerate(((112,-127),(-112,-127),(127,12),(-127,12),(75,109),(-75,109))):disc(f'caseboss{j}','castalu',(x,542,z),[(0,-24),(11,-24),(11,0),(0,0)],(0,1,0),14,upto=1)
 # cast ribs round the case, standing off its skin
 for j,y in enumerate((201,279,384,464)):
  L=path(np.array(rounded(casing(y,2.),CR,4)),80,False);k=(L[:,1]>-82);i=np.flatnonzero(k);L=np.concatenate([L[i[0]:i[-1]+1]] if (np.diff(i)==1).all() else [L[i[np.flatnonzero(np.diff(i)>1)[0]+1]:],L[:i[np.flatnonzero(np.diff(i)>1)[0]]+1]])
  if lod<3:
   with part(f'casering{j}',2):along('r','castalu',ring(8,9,2,1),np.stack([L[:,0],0*L[:,0]+y,L[:,1]],1)[thin(np.stack([L[:,0],0*L[:,0],L[:,1]],1)[:,None],(.5,1.,2.,3.)[lod])],(0,1,0),least=((8,4),(6,4),(5,5),(4,5))[lod],tol=.8)
 for s,n_ in((1,0),(-1,1)):
  for j,(ya,yb,z) in enumerate(((201,384,-26),(279,464,30)) if s>0 else ((384,464,-42),(279,464,45),(384,464,5))):box(f'caserail{n_}{j}','castalu',(s*(side_x((ya+yb)/2,z)-3),(ya+yb)/2,z-4),yb-ya,8,9,1.5,x=(0,1,0),y=(0,0,1) if s>0 else (0,0,-1),upto=1)
 # round housings that stand on the pan rail
 for s,j,y,z,r in((1,0,237,-61,28),(-1,1,431,-77,31.5),(-1,2,321,-70,31.5),(1,3,396,-82,26)):
  disc(f'servo{j}','castalu',(s*(side_x(y,-106)-9),y,-157),[(r+3,0),(r,6),(r,157+z-4),(r-4,157+z),(0,157+z)],(0,0,1),24,upto=2)
  if j==0:
   for i in range(5):disc(f'servofin{i}','castalu',(s*(side_x(y,-106)-9),y,-143+i*15),[(r-2,0),(r+2.4,.4),(r+2.4,2.6),(r-2,3)],(0,0,1),20,upto=0,tol=1.15)
 for j,a in enumerate(((-1,389,-124),(-1,367,-124),(-1,343,-122,9,36,.6),(-1,527,-122),(1,452,-127),(1,494,-122),(1,201,-131))):tap(f'tap{j}',*a,**({} if len(a)>3 else dict(lean=.45))) # single/gear_right.png: two between the round housings, the third stands out in front of the forward one
 with part('lifteye',1):plate('e','castalu',rounded([(-30,-10),(30,-10),(30,14),(-30,14)],[6]*4,3),6,Fr((-side_x(427,66)+4,427,66),(0,-1,0),unit(A(.45,0,.9))),b=1,holes=[circle(6,-14,3,12)[::-1],circle(6,12,3,12)[::-1]])
 disc('caseeye','castalu',(-side_x(319,23)+2.5,319,23),[(15,0),(14.5,10),(9,10),(8.5,3),(0,3)],(-1,0,0),20,upto=1);disc('caseeye1','castalu',(side_x(370,9)-2.5,370,9),[(13,0),(12.5,8),(8,8),(7.5,2),(0,2)],(1,0,0),20,upto=1)
 slab('caselabel','label',rounded([(-35,-26),(35,-26),(35,26),(-35,26)],[4]*4,2),1.2,Fr((-side_x(336,-37)-1.2,336,-37),(0,-1,0),unit(A(-.07,0,1))),b=0);disc('labelpin','castalu',(-side_x(330,-43)-.2,330,-43),[(5.4,0),(5,5.6),(0,7)],(-1,0,0),12,upto=1);disc('caseeye2','castalu',(-side_x(422,21)+2.5,422,21),[(10,0),(9.6,8),(6,8),(5.6,2),(0,2)],(-1,0,0),16,upto=1)
def rail():
 "Flange of the case and the pressed fluid pan under it: both rear corners cut off, a square dome over the filter, fourteen bolts."
 f=Fr((0,0,-166));L=loop_in(RAIL,24);slab('panrail','castalu',L,15,f.at(0,0,1),b=1.5);R=[(0,1.6),(0,0),(18.5,0),(20.5,-1.5),(21.4,-4),(23,-74),(24.5,-81),(28.5,-86.6),(35,-89)] # upright walls, a rolled edge: shop_6l3z7a194a_1, _4
 with part('gpan'),zipped((.15,.5,1.,1.5)[lod]):r=np.array([f(loop_in(RAIL,24+d,d)[:,0],loop_in(RAIL,24+d,d)[:,1],z) for d,z in R]);_,c=sheet('w','pansteel',r,M0,1,'u',1,((9,14),(6,12),(4,10),(3,8))[lod],even=True);poly('b','pansteel',r[-1][c[:-1]],loop_in(RAIL,59,35)[c[:-1]]);poly('top','pansteel',r[0][c[:-1]],L[c[:-1]],dens=.5)
 u=lambda px,py:(180+(542-px)*.811,(py-235)*.8);GB=path(loop_in(RAIL,24,9.2),1200,False) # bolts run along the middle of the rim
 for j,(px,py) in enumerate(((210,43),(316,37),(428,33),(518,68),(526,174),(528,307),(529,385),(437,435),(333,435),(231,432),(112,92),(95,176),(95,290),(116,380))):
  y,x=u(px,py);x,y=GB[int(np.linalg.norm(GB-(x,y),axis=1).argmin())];bolt(f'gpanbolt{j}',Fr((x,y,-166.4),(1,0,0),(0,-1,0)),10,6,True,'boltzinc',0,6.)
 g=Fr((0,408,-255),(1,0,0),(0,-1,0));S=[(112,128,-2),(108,124,1),(82,98,18),(76,91,23),(68,82,25)] # the square pressed down round the filter's foot: 4.5 in at its deepest
 with part('gpandome'):r=np.array([g(ring(w,h,min(26,w*.24),4)[:,0],ring(w,h,min(26,w*.24),4)[:,1],z) for w,h,z in S]);_,c=sheet('w','pansteel',r,M0,.6,'u',1,((5,14),(4,10),(3,8),(2,8))[lod],even=True);poly('t','pansteel',r[-1][c[:-1]],ring(68,82,16.3,4)[c[:-1]])
 disc('gpandimple','pansteel',(80,492,-254.6),[(9,0),(7,4),(3.4,4.6),(0,4.6)],(0,0,-1),14,upto=0)
def tail():
 "Rear housing: a bolted flange, a smooth cone and the seal the drive shaft slides through."
 k=(TAIL-5.7)/249;disc('tail','castalu',(0,JOINT,0),[(q,y*(k if y>12 else 1)) for q,y in ((0,0),(113,0),(113,11),(90,11.2),(85,18),(79,50),(70,88),(57,130),(48,172),(44.5,204),(44,219),(48.5,224),(48.5,245),(45,249),(0,249))],(0,1,0),36)
 disc('tailseal','sealblack',(0,JOINT+TAIL-6,0),[(0,-5),(42,-5),(42,0),(41.6,2.4),(40.4,4.4),(38.6,5.6),(36.5,6),(34.6,5.6),(33,4.4),(31.8,2.4),(31,0),(30,-2),(0,-2)],(0,1,0),36,upto=2)
 for j in range(6):a=pi/6+2*pi*j/6;x,z=101*cos(a),101*sin(a);bolt(f'tailbolt{j}',Fr((x,JOINT+11,z),(1,0,0),(0,0,-1)),13,8,False,'boltzinc',0)
 tube('tailrib','castalu',[(0,JOINT+34,81),(0,JOINT+78,75),(0,JOINT+144,57),(0,JOINT+204,46)],7,n=6,k=6,upto=1,right=(1,0,0))
 # mount 3W1Z-6068-BA (shop_3w1z6068ba_1/2, Anchor 3038): 51.5 high, bolted up to the housing by two holes 141.2 apart, two studs 68.8 apart going down through the crossmember
 M_=597;zt=-85.;box('tailfoot','castalu',(0,M_,-66),157,52,38,7,upto=2,low=True);slab('tailplate','trimblack',ring(172,74,9,3),4,Fr((0,M_,zt-4)),b=.6 if lod<2 else 0)
 box('tailmount','rubber',(0,M_,zt-23),106,56,38,5,edge=2 if lod<2 else 0,n=1);slab('tailcup','trimblack',ring(114,66,3,2 if lod<2 else 1),4,Fr((0,M_,zt-51.5)),b=.6 if lod<2 else 0,upto=2)
 for j,s_ in enumerate((-1,1)):slab(f'tailear{j}','trimblack',[(-33,0),(33,0),(33,8),(26,30),(-26,30),(-33,8)],3.4,Fr((s_*55.3,M_,zt-51.5),(0,s_*1.,0),(0,0,1)),b=.4 if lod<1 else 0,upto=2)
 for j,x in enumerate((-70.6,70.6)):bolt(f'tailmbolt{j}',Fr((x,M_,zt-4),(1,0,0),(0,-1,0)),15,10,True,'boltzinc',0)
 for j,x in enumerate((-34.4,34.4)):disc(f'tailstud{j}','boltzinc',(x,M_,zt-51),[(6,0),(6,30),(5,31.5),(0,31.5)],(0,0,-1),12,upto=1);nut(f'tailnut{j}',(x,M_,zt-56),(0,0,-1),18,11,'boltzinc')
 # speed sensor, driver's side: single/gear_left.png (hangs down out of the housing, clamp and bolt behind it) and single/gear_speed_sensor.png (barrel, ribbed end, plug beside the barrel)
 a=unit(A(.62,0,-.79));y_=A(0,1.,0);o=A(48,JOINT+146,-18);v=unit(np.cross(y_,a));disc('speedboss','castalu',o,[(0,-14),(18,-14),(17,13),(0,13)],a,20,upto=2)
 disc('speedsensor','plasticdark',o+a*12,[(0,-2),(14.5,-2),(14.5,4),(11,5.5),(11,34),(12.3,35),(12.3,38),(11.4,39),(11.4,41),(12.3,42),(12.3,50),(10,51),(9,47),(0,47)],a,20,upto=2)
 g=Fr(o+a*30-v*7,y_,-v);g=g if np.dot(np.cross(g.x,g.y),a)>0 else Fr(g.o,-g.x,g.y);box('speedbridge','plasticdark',o+a*31-v*11,13,14,20,2,x=y_,y=v,upto=1,edge=1);socket('speedplug','plasticdark',Fr(o+a*24-v*20,-y_,v) if np.cross(-y_,v)@a>0 else Fr(o+a*24-v*20,y_,v),17,13,28,3,10)
 c_=Fr(o+a*13.4,y_,np.cross(a,y_));slab('speedclamp','bracketgold',rounded([(-13,-9),(20,-9),(33,-8),(33,8),(20,9),(-13,9)],[4,6,7,7,6,4],(3,2,1,1)[lod]),2.4,c_,b=.4,upto=1);disc('speedear','castalu',c_(25,0,-16),[(0,0),(9.5,0),(8.5,16),(0,16)],a,14,upto=1);bolt('speedbolt',c_.at(25,0,2.4),8,5,True,'boltzinc',0)
def levers():
 "Driver's side: gear position sensor, its lever and pin, the cable with its bellows and the folded bracket that holds it."
 x0=side_x(306,-122);f=Fr((x0+24,306,-122),(0,1,0),(0,0,1)) # c = outwards
 disc('sensorstub','castalu',(x0-8,306,-122),[(24,0),(24,32),(0,32)],(1,0,0),24,upto=2)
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
 RD=[2,5,6,8,1,1]+[.05]*len(ar)+[1.5,3,2,2,2,3,2,3,9,.5,.5,3,5];OUT=[tuple(q[:2]) for q in np.asarray(rounded(OUT,RD,3 if lod<1 else 2))] if lod<2 else OUT
 x0_,x1_=-30.,95.;LN=[[(x0_,0.),(x1_,0.)]]+[[(x0_,float(q)),(x1_,float(q))] for q in (ss[1:] if lod<1 else ss[[2,4,6]] if lod<2 else ss[[3,6]])]+[[(x0_,SF(x0_)+q),(x1_,SF(x1_)+q)] for q in ((-3.,-1.,1.,3.) if lod<1 else (-3.,3.) if lod<2 else (0.,))]
 if lod<2:LN+=[[(c_+u,SF(c_+u)+v),(c_+u2,SF(c_+u2)+v2)] for c_ in(10.2,33.6) for (u,v),(u2,v2) in (((-2,-9),(-2,9)),((2,-9),(2,9)),((-6.5,-9),(-6.5,9)),((6.5,-9),(6.5,9)))]
 EX=[];HO=[[y_(c_+4.6*np.cos(a),4.6*np.sin(a)) for a in np.linspace(0,2*np.pi,10 if lod<1 else 6,endpoint=False)] for c_ in(0,67)] if lod<2 else []
 bent('cableplate','bracketblack',OUT,fold_,3.6,LN,EX,upto=3,holes=HO)
 box('cablefoot0','castalu',b(-29,-4,176),20,20,22,4,x=b.x,y=b.y,upto=1);box('cablefoot1','castalu',b(38,5,140),20,20,58,4,x=b.x,y=b.y,edge=2 if lod<1 else 0,n=2 if lod<1 else 1,low=True)
 for j,a_ in enumerate(((-29,-3),(38,5))):bolt(f'cablebolt{j}',b.at(*a_,202),10,7,True,'boltzinc',0)
 f0=B3(-3.6,75.3,25.5);f1=B3(-14.5,78.5,-23.3);e_=unit(f1-f0);h_=B3(-25.6,54.4,-19.5)-f1;h_=unit(h_-e_*(h_@e_));q_=Fr(f0,e_,h_) # the end flange: a across the wall, b up
 R_=[(-9,0),(50,0),(50,17),(46.6,18.4),(46.6,20.6),(50,22),(49,27),(33.5,27),(33.5,12),(27.7,6.5),(22,12),(22,29),(17,33),(1,33),(-9,24)];slab('cablelip','bracketblack',rounded(R_[::1],[3,1,1,.8,.8,1,2,2,5,5.5,5,2,5,5,6],n_),3.6,q_,b=.5 if lod<1 else 0,holes=[circle(4,9,21,12 if lod<1 else 8)] if lod<2 else [],upto=2)
 c1=q_(27.7,13,1.8);d_=unit(c1-k);tube('cableend','plugsteel',[k+d_*4,k+d_*20],5,n=8,k=4,upto=2);tube('cablebellows','cableblack',[k+d_*17,c1-d_*16],13,n=12,k=20,ribs=(12,.24),upto=3);v_=q_.z if q_.z@d_>0 else -q_.z;disc('cableferrule','plasticdark',c1,[(5.4,-1.9),(10.5,-2.1),(10.5,-6),(8,-7),(8,-18),(0,-18),(0,17),(8,17),(8,7),(10.5,6),(10.5,2.1),(5.4,1.9),(5.4,-1.9)],v_,18,upto=2)
 tube('shiftcable','cableblack',[c1+d_*8,c1+d_*26,c1+d_*44+A(22,0,4),A(252,18,-120),A(268,40,-40),A(276,54,60),A(268,92,140)],7,n=8,k=14)
def lines():
 "Passenger's side: cooler lines with their fittings, the wiring socket with its loom, the filler tube with its yellow handle; the speed sensor of the other side."
 for j,(y,z) in enumerate(((274,-68),(272,-103))):
  x=side_x(y,z);disc(f'coolerboss{j}','castalu',(-x+4,y,z),[(15,0),(14,16),(0,16)],(-1,0,0),18,upto=2);nut(f'coolerfit{j}',(-x-11.6,y,z),(-1,0,0),22,9,'boltzinc',deep=3.);nut(f'coolernut{j}',(-x-20.4,y,z),(-1,0,0),16,10,'boltzinc',deep=2.);tube(f'cooler{j}','plugsteel',[(-x-24,y,z),(-x-40,y-2,z),(-x-54,y-30,z-2),(-205,150,-84-j*18),(-222,40,-112-j*18),(-220,-10,-113-j*18),(-192,-100,-104-j*20),(-154,-200,-80-j*21),(-152,-330,-80-j*21)],5,n=6,k=22,upto=2)
 a=unit(A(-.42,0,1));o=A(-side_x(487,-117)-4,487,-146);disc('plugsocket','castalu',o,[(0,-6),(17,-6),(15.5,30),(14.5,31.5),(0,31.5)],a,20,upto=3) # single/gear_right.png and gear_socket.png: upright cast stub on the pan rail with the black plug on top
 disc('gplug','plasticdark',o+a*31,[(0,-2),(12.5,-2),(12.5,20),(13.4,21),(13.4,25),(11.5,27),(11.5,33),(0,33)],a,20,upto=3);e=o+a*63;tube('gloom','loom',[e-a*2,e+a*16,(-196,452,-18),(-190,330,60),(-160,205,132),(-120,100,196),(-104,40,232)],8,n=8,k=18)
 disc('dipboss','castalu',(-122,224,-124),[(16,0),(15,36),(0,36)],unit(A(-1,0,.9)),18,upto=2);tube('gdip','trimblack',[(-144,224,-104),(-164,217,-76),(-186,182,-10),(-198,110,90),(-206,34,200),(-208,14,300),(-208,-2,345)],8,n=8,k=18)
 disc('dipcap','yellow',(-208,-1.6,343),[(0,-2),(9.5,-2),(11,-.5),(11,20),(8,22),(5,30),(0,30)],unit(A(0,-.36,1)),16);t=np.linspace(-pi*.5,pi*1.5,13);c=A(-208,-1.6,343)+unit(A(0,-.36,1))*44
 with part('dipring',2):along('r','yellow',ring(6 if lod<2 else 7.5,6 if lod<2 else 7.5,1.5,1),[c+17*cos(a)*A(1,0,0)+17*sin(a)*unit(A(0,-.36,1)) for a in t[::(1,1,1,3)[lod]]],unit(A(0,1,.36)),False,least=(((13,5),(13,5),(9,5),(5,5))[lod]))
 # output shaft sensor, single/gear_out_sensor.png: round body in a round cast seat, plug forward across it, ear with its bolt below
 x=side_x(491,-47)-3;f=Fr((x,491,-47),(0,1,0),(0,0,1));disc('outseat','castalu',f.o,[(0,-5),(20,-5),(19,4),(0,4)],f.z,20,upto=1);disc('outsensor','plasticdark',f.o,[(0,3),(15.5,3),(15.5,10),(13.5,12),(13.5,18),(12,20),(0,20)],f.z,20,upto=2)
 t_=Fr(f(-9,-1,12.5),(0,0,1),(1,0,0));t_=t_ if t_.z@A(0,-1,0)>0 else Fr(t_.o,-t_.x,t_.y);socket('outplug','plasticdark',t_,20,15,17,3,9)
 slab('outear','plasticdark',rounded([(-9,-6),(-9,-33),(9,-33),(9,-6)],[2,8.5,8.5,2],(3,2,1,1)[lod]),7,f.at(-3,0,3),b=.8,upto=1);disc('outpad','castalu',f(-3,-24.3,-5),[(0,0),(11,0),(10.5,8.4),(0,8.4)],f.z,16,upto=1);bolt('outbolt',f.at(-3,-24.3,10),8,5,True,'boltzinc',0)
def gearbox():bell();converter();case();rail();tail();levers();lines()
def shaft():
 """Drive shaft of the police car (4W7Z-4602-AA): 64.87 in from the tip of the sliding sleeve to the flange face (Dorman 976634), aluminium tube, two joints. Its first 100 mm slide inside the rear housing.
 Places along it from the side view shop_5w7z4602a_2: sleeve 147, front joint 197, tube 244 to 1540, rear joint 1588."""
 o=744;LEN=1647.7;J0,J1=o+197,o+1588
 disc('slip','plugsteel',(0,o,0),[(18.5,8),(18.5,1.5),(20,0),(25.8,0),(27,1.2),(27,146),(30,149),(30,152)] if lod<2 else [(0,0),(27,0),(27,152),(0,152)],(0,1,0),32,tol=.6)
 if lod<2:disc('slipin','sealblack',(0,o,0),[(18.5,7),(0,7)],(0,1,0),16,upto=1)
 disc('tube','brushedalu',(0,o,0),[(0,240),(40,240),(44,244),(45.6,249),(45,253),(46,256),(50,270),(50,1512),(46,1526),(45,1529),(45.6,1533),(44,1538),(40,1542),(0,1542)],(0,1,0),32,dens=.8)
 for i,(y,d) in enumerate(((J0,1),(J1,-1))): # joints after driveshaft_yoke.png and shop_5w7z4602a_3, _4: two flat-eared forks at right angles, round bearing caps let into their eyes; caps 1.188 in, 3.625 in from face to face (Spicer 1350)
  disc(f'crosshub{i}','castiron',(0,y-11.5,0),[(0,1),(8,1),(12,0),(15.5,3.5),(15.5,19.5),(12,23),(8,22),(0,22)],(0,1,0),20,tol=1.15) # single/joint_cross.png: round middle with a dish on either face
  for k,(e,ax) in enumerate(((1,(1,0,0)),(-1,(0,0,1)))):
   ax=A(*ax);z=np.cross(ax,(0,1,0));n=(5,4,2,1)[lod];t=np.linspace(0,pi,2*n+1);last=i==1 and e==-1;h_=46 if not last else 40
   if not last:disc(f'forkhub{i}{k}','castiron',(0,y-e*h_,0),[(0,0),(28,0),(42,4),(46,10),(45,18),(30,22),(0,22)],(0,e,0),28)
   for s in(-1,1):
    L=[(-23,-36),(23,-36),*[(20.5*np.cos(a),20.5*np.sin(a)) for a in t]];L=loopz(L);w=Fr(A(0,y,0)+ax*s*28,z*e*(1 if s*e>0 else -1),(0,e,0));w=w if w.z@ax*s>0 else Fr(A(0,y,0)+ax*s*28,-w.x,(0,e,0))
    slab(f'fork{i}{k}{s}','castiron',L,16,w,b=2.);disc(f'jointcap{i}{k}{s}','plugsteel',A(0,y,0)+ax*s*43.2,[(15.1,0),(15.1,2.8),(13.4,2.8),(13.,2.),(0,2.)],ax*s,20,upto=1,tol=1.1)
   disc(f'cross{i}{k}','castiron',A(0,y,0)-ax*32,[(0,0),(8,0),(8,64),(0,64)],ax,12)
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

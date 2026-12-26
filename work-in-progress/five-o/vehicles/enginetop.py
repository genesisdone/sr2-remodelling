"""Upper half of the V8, read off 60 large photos of a taken-apart 2000 police car engine (idmsvcs.com/2vmod: airintakeplenum, intakemanifold/replace): cast intake head with throttle body, idle valve and
exhaust return valve, black ribbed valve covers, coils beside them, orange injectors, open-ribbed alternator, bare rusty manifolds. Used by drivetrain.engine()."""
MY=-209.5;AXZ=431. # middle of the intake mouth along the engine, height of the barrel's axis: off the brass bushes of the manifold, measured from three photos at once (cast/v8intake.py); the axis lies 54.5 above the foot (ten photos, cast/topend.py)
CYL=lambda s,j:(-378 if s>0 else -400)+j*100. # cylinders 100 mm apart (published bore spacing), the two banks 22 mm off each other (block_left/right.png); the ports lie on their middles
MID=lambda s,j:-325.+86*j+(43. if s>0 else 0.) # where the inlet pipes cross the middle: side by side, the first one behind the water pipe
RUN=lambda s,j:CYL(s,j)+s*7.5 # inlet pipes and injectors behind (driver side) or ahead of the cylinder, the coils on its other side
COIL=lambda s,j:CYL(s,j)-s*31.
CK,CA,CB_=1.22,-292.,27. # the cover's photo in true size: its bolts then stand as far apart as in engineside.png (100 mm)
cb=lambda a,b,c:(CA+(a+247)*CK,CB_+(b-19)*CK,333+(c-333)*CK) # a point of the cover as first read off the photo
T_=lambda x,y,z:A(x,MY+y,AXZ+z)
YZ=lambda x,y=0,z=0:Fr(T_(x,y,z),(0,1,0),(0,0,1)) # plane across the barrel, c = towards the throttle mouth
CBOLT=[(a_,80,0) for a_ in(-55,-137,-220,-302,-396,-458)]+[(a_,-43,1) for a_ in(-36,-117,-258,-360,-462)] # read off camcover_top.png and camcover.png: six bolts along the exhaust side, five along the inlet side
def cover(s,n):
 """Black composite cam cover after camcover_top.png (.393 mm a pixel): grooved flat top, a square-shouldered hump over the cam wheel in front, a low block beside it, and a pocket cut into the sloping side for every bolt."""
 f=bf(s,CA,CB_,333);L=ring(456*CK,138*CK,19,4)
 with part(f'coverlip{n}'):plate('p','blackcomp',L,9,f,b=1.5)
 r_=14.5;P=[p for p in CBOLT] if lod<2 else [];A0=[-473,-469,-463,-455,-428,-421,-418,-417,-383,-381,-31,-25,-21] if lod<2 else [-472,-464,-424,-416,-28,-21]
 for a_,b_,i_ in P:A0+=[a_+r_*k for k in ((-1.02,-.98,-.74,-.38,0,.38,.74,.98,1.02) if lod<1 else (-1.02,-.8,0,.8,1.02))]
 A0=sorted(a_ for a_ in set(np.round(A0,2)) if -473<=a_<=-21);rows=[];QS=[]
 for a_ in A0:
  hump=np.interp(a_,(-424,-417),(1,0));e=np.interp(a_,(-473,-469,-463,-31,-25,-21),(.80,.93,1,1,.95,.84));block=1 if -418.<a_<-382. and lod<2 else 0
  xo,co=62+8*hump,48+34*hump;xi,ci=-14-14*hump-20*block*(1-hump),62+22*hump-12*block*(1-hump);top=lambda x:np.interp(x,(-40,xi,44,xo,90),(ci,ci,62+26*hump,co,co)) # corners of the top
  def side(base,x1,c1,sg,own):
   b0=base
   for u,v,k in P:
    if k==own and abs(a_-u)<r_*.995:b0=min(b0,sg*v-0*sg-np.sqrt(r_*r_-(a_-u)**2)) if sg>0 else min(b0,-v-np.sqrt(r_*r_-(a_-u)**2))
   b0=max(b0,sg*x1-6);h=np.interp(b0,(sg*x1-6,sg*x1,base),(c1+2,c1,4));return b0*sg,h
  bo,ho=side(83.,xo,co,1,0);bi,hi=side(45.,xi,ci,-1,1);xi_=max(xi,bi);xo_=min(xo,bo);ci_=max(ci,hi) if bi>xi else ci;t=1-(1-e)*1.
  z0_=-6
  Q=[(bi,z0_),(bi,hi*.5),(bi,hi),(max(bi,-45+(xi+45)*.5),np.interp(max(bi,-45+(xi+45)*.5),(-45,xi,xi+6),(4,ci,ci+2))),((xi_-.8,ci-5) if bi<=xi-.8 else (bi+.1,hi)),(xi_+1.5,ci-1.2),(xi_+6,ci),(xi_+14,62+26*hump if hump>0 else (62 if not block else ci)),(30,62+26*hump),(41,62+26*hump),(48,top(48)),(xo_-6,top(xo_-6)),(xo_-1,co-1.5),*[(min(xo+(83.-xo)*k,bo),np.interp(min(xo+(83.-xo)*k,bo),(xo-6,xo,83.),(co+2,co,4))) for k in(.12,.55)],(bo,ho),(bo,ho*.5),(bo,z0_)]
  q=np.array(Q,float);q[:,1]=np.where(q[:,1]>0,q[:,1]*t,q[:,1]);rows.append(B(s,*cb(np.full(len(q),float(a_)),q[:,0],340+q[:,1])));QS.append(q)
 R_=np.array(rows);G_=np.array(QS);R_=np.concatenate([R_,R_[:,:1]],1);G_=np.concatenate([G_,G_[:,:1]],1);far_=np.ptp(G_[...,0],axis=1);G0=G_[far_>far_.max()-20].mean(0);x_=np.concatenate([[0],np.linalg.norm(np.diff(G0,axis=0),axis=1).cumsum()]);fl=np.stack([np.broadcast_to(x_,R_.shape[:2]),np.broadcast_to(np.array(A0)[:,None],R_.shape[:2])],-1)
 with zipped((.38,.5,.8,1.)[lod]),part(f'cover{n}'): # the picture lies as on the plain outline: the bolt pockets do not pull it together
  _,c=sheet('w','blackcomp',R_[:,:-1],M0,(.35,.9,.7,.7)[lod],'u',1.,((40,13),(20,9),(7,8),(6,7))[lod],flat=fl[:,:-1]) # open below, where it lies in its lip
  if lod>1:sheet('u','blackcomp',R_[:,[-2,-1]],M0,.7,'u',.2,(4,2),cols=(0,1)) # the lip is thinner farther away: closed there
  for nm,e in(('a',0),('b',-1)):poly(nm,'blackcomp',R_[e][c],G_[e][c]*CK)
 for j,(a_,b_,i_) in enumerate(CBOLT):
  x,y=-s*(a_+247)*CK,(b_-19)*CK
  if lod<3:disc(f'coverpad{n}{j}','blackcomp',f(x,y,2),[(11,-1),(10,16),(0,16)],f.z,(8,6,4,4)[lod],upto=1,share='coverpad',tol=.8)
  bolt(f'cbolt{n}{j}',f.at(x,y,18 if lod<2 else 10),8,7,True,'boltzinc',0,20)
 if s>0 and lod<3:
  g=bf(s,-368,15,420);disc('fillneck','blackcomp',g.o,[(26,-45),(25,-8),(24.5,19),(23,21),(0,21)],g.z,24,upto=2)
 for j in range(4):coil(s,n,j)
def coilframe(s,j):
 """Frame of a coil: its plug socket points to -y. One and the same part on both sides, the second bank turned by half a turn: the ear is screwed on the small tower at the outer edge of the manifold's foot,
 the plug looks outwards over the cam cover (coils_fitted.png, PICT0716; PICT7152 of a later engine). The ear lies flat on the tower, so the coil stands upright; its rubber boot bends to the plug well (ignition_coil1.png)."""
 T=A(s*188.4,(-386.75 if s>0 else -392.25)+j*100.,308.);h=A(s*.139,s*.99,0);a=0.;z=A(0,0,cos(a))-h*sin(a);e=h*cos(a)+A(0,0,sin(a)) # h, e = from the can to its ear, level and in the plane of the coil
 r=np.cross(z,e);w=np.arctan2(11.,33.);x=e*cos(w)-r*sin(w);y=np.cross(z,x);f=Fr(T+z*15.-x*33.-y*11.,x,y);k=radians(27.);return f,unit(f.z*sin(k)-f.y*cos(k))
def drop(r,p,r2,n):
 "Outline of a round body of radius r drawn out to a small rounded nose r2 at the point p."
 p=A(p[0],p[1]);d=np.linalg.norm(p);a=np.arctan2(p[1],p[0]);w=np.arccos((r-r2)/d);u=np.linspace(a+w,a+2*pi-w,n);v=np.linspace(a-w,a+w,max(2,int(n/2.5)));return np.concatenate([np.stack([r*np.cos(u),r*np.sin(u)],1),p+np.stack([r2*np.cos(v),r2*np.sin(v)],1)])
def coil(s,n,j):
 "After coil_on.png and ignition_coil1.png (3W7Z-12029-AA): round can cast full of resin with a rim, drawn out to a nose where the plug socket leaves it, a flat ear with the hold-down screw beside it, a narrower neck down into the spark plug well."
 f,d=coilframe(s,j);L=loopz(drop(20.5,(1.5,-24.),5.,(12,10,7,6)[lod]));castpart(f'coil{n}{j}','plastic','coilbody1',place=lambda P:f(P[:,0],P[:,1],P[:,2])) # can, shoulder, ear with its web and plug housing are one moulding: cast/sensors.py
 if lod<3:
  q=L[:-1]*(.905 if lod<1 else .925)
  with part(f'coiltop{n}{j}',2,face=f.z):poly('t','coilresin' if j in(1,2) else 'coillabel',f(q[:,0],q[:,1],0*q[:,0]+(20.55,22.3,22.6)[lod]),q,dens=1.6)
 if lod<3:w=A(s*177.,COIL(s,j),262.);d_=unit(f(0,0,-12)-w);disc(f'coilneck{n}{j}','rubber',f(0,0,-12)+d_*12,[(0,-58),(8.4,-58),(9.2,-31),(14.6,-27),(15.6,-14)] if lod<2 else [(13.5,-58),(13.5,-14)],d_,10 if lod<2 else 4,upto=2,tol=.9)
 bolt(f'coilbolt{n}{j}',f.at(33,11,-5),7,6,True,'boltzinc',0,12)
def harness(s,n):
 "Plug on every coil and the short wire from it to the loom."
 for j in range(4):
  f,d=coilframe(s,j);e=f(0,-13,10)+d*(44 if lod<3 else 18);box(f'coilplug{n}{j}','plasticgrey',e-d*9,21.6,17.6,17 if lod<3 else 24,3,x=f.x,y=np.cross(d,f.x),n=1,upto=3)
  h=unit(d*A(1,1,0));q=lambda a,z:A(*(e+h*a)[:2],z);tube(f'coilwire{n}{j}','cableblack',[e+d*3,e+d*13,q(18,e[2]+7),q(23,e[2]+2),q(24,e[2]-7),q(20,338)],3.2,n=5 if lod<1 else 4,k=10 if lod<1 else 7 if lod<2 else 5,upto=2,right=(-h[1],h[0],0),caps=False,lean=(1.,2.6,1.7,1.7)[lod]) # leaves the plug outwards, turns down and goes into the loom from outside
STUBS=lambda s,e:((e*15.) if s>0 else -e*15.,-e*30.) # the two bolts of a port: upper one ahead of it, lower one behind (longblock_left.png), the other way round on the turned head
def stubplate_(s,n):
 "Slanting plate round port and bolts."
 from math import cos,sin
 P=[(27*cos(t),25.5*sin(t)) for t in np.linspace(0,2*pi,25)]+[(STUBS(s,e)[0]+10.5*cos(t),STUBS(s,e)[1]+10.5*sin(t)) for e in(-1,1) for t in np.linspace(0,2*pi,17)];L=hull(P);L=L[thin(np.concatenate([L,L[:1]])[:,None],.35 if n>1 else 1.2)[:-1]];return loopz(L)
def ironmanifold(s,n):
 "One iron casting a side (cast/exman.py) off exhaust_manifold1, _2, shop_4w7z9430aa_1-3 and engineside_left; the driver's one wears its pressed heat shield (shop_4w7z9431aa_1). Two studs with nuts at every port."
 castpart(f'manifold{n}','ironrust','exmanl' if s>0 else 'exmanr')
 if s>0:castpart('manshield','galv','exshield')
 for j in range(4 if lod<3 else 0):
  g=Fr(B(s,CYL(s,j),0,268),B(s,1,0,0)-B(s,0,0,0),B(s,0,0,1)-B(s,0,0,0));g=g if g.z@(B(s,0,1,0)-B(s,0,0,0))>0 else Fr(g.o,-g.x,g.y)
  for i_,e in enumerate((-1,1)):bolt(f'stubnut{n}{j}{i_}',g.at(*STUBS(s,e),97.4),13,8,False,'boltrust',0,14,True)
def intakehead():
 "Cast barrel lying across the engine: foot on the manifold, exhaust return valve at its round end, throttle body towards the driver's side. Every place off ten photos solved together (cast/topend.py)."
 o_,i_=ring(85.4,67.4,25,(3,1,2,1)[lod]),ring(77.8,59.8,21,(3,1,2,1)[lod]);slab('mouthseal','sealred',o_,3.,Fr((0,MY,372.4)),b=0,holes=[i_] if lod<2 else [],upto=2) # manifold_mouth.png: a red ring let into the top round the open mouth; mouth, posts and ribs belong to the manifold's body
 put=lambda P:P+T_(0,0,0);castpart('intakehead','castalu','intakehead',place=put) # foot, bore, lugs, necks and flanges are one casting: cast/topend.py
 for j,(x,y) in enumerate(((-54.5,-50.4),(54.5,-50.4),(54.5,50.4),(-54.5,50.4))):bolt(f'elbowbolt{j}',Fr(T_(x,y,-44.2),(1,0,0),(0,1,0)),8,7,True,'boltyellow',0)
 # throttle body: square plate, ribbed bell, flap on its shaft; four bolts from its side, their ends show behind the flange of the head
 castpart('throttle','throttlealu','throttle',place=put)
 if lod<1:
  disc('flapring','throttlealu',T_(150,0,0),[(33.3,-1),(33.3,1)],(1,0,0),24,upto=0) if 0 else None
 d=unit(A(1,0,-.14));disc('butterfly','brassplate',T_(145.4,0,0),[(0,-.8),(33.,-.8),(33.,.8),(0,.8)] if lod<1 else [(0,-.6),(33.,0),(0,.6)],d,(28,20,14,12)[lod],upto=1,tol=(.4,1,.6,1)[lod])
 if lod<2:
  tube('flapshaft','plugsteel',[T_(145.4,-33,0),T_(145.4,33,0)],3.9,n=8,k=2,soft=False,caps=False,upto=1)
  for j,y in enumerate((-15,15) if lod<1 else ()):disc(f'flapscrew{j}','boltyellow',T_(138.,y,0),[(0,0),(1.7,0),(1.7,10.4),(3.4,10.5),(3.,12.8),(0,13.)],(1,0,0),8,tol=.12,upto=0) # driven in from the mouth, its end stands out of the shaft on the other side
 for j,(y,z) in enumerate(((-37.8,-33),(37.8,-33),(37.8,33),(-37.8,33))):
  bolt(f'throttlebolt{j}',YZ(138.2,y,z),8,7,True,'boltyellow',0)
  if lod<1:disc(f'throttletail{j}','boltyellow',T_(109.8,y,z),[(3.1,-1),(3.1,3.),(0,3.8)],(-1,0,0),5,upto=0)
 slab('flangelabel','label',ring(51,12,1.2,1),.5 if lod<2 else 2,Fr(T_(120.8,3.4,41.3 if lod<2 else 40),(0,-1,0),(1,0,0)),b=0,upto=2) # lies on top of the flange (plenum_4611.png)
 slab('throttlelabel','label',ring(26,13,1.2,1),.5,Fr(T_(177,-13,-33.9),(0,1,0),unit(A(1,0,0))),b=0,upto=1) if 0 else None
 throttlesensor();throttlelever()
 # exhaust return valve: iron body with an oval flange on the neck, black can standing upright on it, threaded mouth to the rear
 castpart('returnbody','castiron','returnvalve',place=put)
 for j,y in enumerate((-22,22)):bolt(f'returnbolt{j}',Fr(T_(-82.4,y,-6.6),(0,-1,0),(0,0,1)),10,7,True,'boltzinc',0)
 returnvalvetop()
 # return pipe 3W7Z-9D477-BA: its true shape in space, solved off Ford's two pictures and two of 1A Auto's (returnpipe.json, five-o-sheets/egrsolve.py; every photo within 1.6 pixels of 0.66 mm). Threaded collar with a 1 inch hexagon screwed 12 mm into the valve, 14.3 mm steel pipe with a bend right behind it, braided sleeve, tight right angle at the end, 27 mm union nut (both nuts: 1A Auto's instructions). Its end lies where the shape puts it: the down pipe has to meet it there
 import json;R_=json.loads((D/'../../returnpipe.json').read_text());P={k:[A(*q) for q in R_[k]] for k in('collar','first','sleeve','last')};w=unit(P['collar'][1]-P['collar'][0]);o=A(*R_['tip']);sd=unit(np.cross(w,(0,0,1)));E=A(*R_['end']);e=A(*R_['dir'])
 disc('returnfit','boltyellow',o+w*8,[(10.2,0),(10.2,7),(10.8,8),(10.8,24),(0,24)] if lod<1 else [(10.4,0),(10.8,24),(0,24)],w,(14,12,8,6)[lod],upto=2)
 bolt('returnnut',Fr(o+w*31,sd,np.cross(w,sd)),25.4,8,False,'boltyellow',0,4)
 for j,k_ in enumerate(('first','last') if lod<2 else ('last',)):tube(f'returnpipe{j}','returnsteel',P[k_],7.15,n=(10,7,5,3)[lod],k=((2,9)[j] if lod<1 else (1,6)[j] if lod<2 else (4,3)[lod-2]),right=(1,0,0) if k_=='first' else unit(np.cross(P['last'][0]-P['last'][1],e)),soft=False) # what lies in the sleeve is left out
 tube('returnsleeve','braid',[P['sleeve'][k] for k in((0,1,3,4,5,6,7,8,11,13,14),(0,3,5,7,10,14),(0,3,6,8,14),(0,3,6,8,14))[lod]],14.4 if lod<2 else 14.,n=(9,6,6,4)[lod],k=(4,3,3,2)[lod],right=(-0.72,-0.1,0.69),soft=False,lean=(.8,2.2,2.6,4)[lod])
 bolt('returnflare',Fr(E-e*20,unit(np.cross(P['last'][0]-P['last'][1],e)),unit(np.cross(e,unit(np.cross(P['last'][0]-P['last'][1],e))))),27,17,False,'boltzinc',1,4)
 # idle valve behind the barrel, 2W7Z-9F715-BA (shop_2w7z9f715ba_1.png; the 2000 car on plenum_4633 has a longer can with its plug folded forward and a capped port): cast body with its hose stub, plated can rolled on to a collar, black end let into the can, plug straight out of it
 castpart('idlebody','castalu','idlebody',place=put);m=T_(18,88.2,-13);dx=(1,0,0)
 disc('idlemotor','brightsteel',m,[(16.8,-1),(20.4,-.4),(20.6,3.4),(19.2,4.8),(19.,6.8),(17.4,8.2),(17.4,37),(16.4,38.2),(0,38.2)] if lod<1 else [(16.8,-1),(20.6,0),(20.4,4),(17.4,8.2),(17.4,38),(0,38.2)] if lod<2 else [(19.4,0),(19,7),(17.4,8.4),(17.4,38),(0,38)],dx,(20,14,12,8)[lod],tol=(.3,.9,.8,.8)[lod])
 if lod<3:
  a=np.linspace(-.36,1.02,7 if lod<1 else 4);q=[(17.9*sin(t),17.9*cos(t)) for t in a]+[(14*sin(t),14*cos(t)) for t in a[::-1]];slab('idlecollar','plastic',q,12.4,Fr(m+A(29.6,0,0),(0,1,0),(0,0,1)),b=0,upto=2) # black end shows through a notch of the can and stands out of its end
  box('idleneck','plastic',m+A(45.5,4.8,6),9,19,17,1.4,n=1,upto=1);socket('idleplug','plastic',Fr(m+A(45,4.8,6),(0,1,0),(0,0,1)),17.6,15,22,2.4,12);box('idlelatch','plastic',m+A(52,5.6,13.2),9,10.6,1.8,.5,n=1,upto=1)
  disc('idlenipple','brightsteel',T_(1.4,110,-4),[(9.4,-1),(9.4,17),(10.1,18.4),(10.1,20),(9.3,21.6),(8.2,21.6),(8,12),(0,12)] if lod<1 else [(9.4,-1),(9.4,17),(10.1,19.4),(8.2,21.6),(8,8),(0,8)] if lod<2 else [(9.4,-1),(9.4,21.6),(0,21.6)],(0,1,.04),18,upto=2)
 tube('idlewire','loom',[m+A(62,4.8,6),m+A(71,5.4,6),m+A(80,12,2),m+A(84,26,-12),m+A(80,38,-34),m+A(70,44,-62),(100,-63.5,322)],3.2,n=(6,5,3,3)[lod],k=(16,8,5,4)[lod],upto=3)
 for j,z in enumerate((10.8,-40.8)):bolt(f'idlebolt{j}',Fr(T_(-12.6,71.6,z),(-1,0,0),(0,0,1)),8,7,True,'boltyellow',0)
 # steel pipe with one bend out of the pointed neck, a bead near its end
 P=[T_(34.3,52,34.6),T_(34.2,92,34.2),T_(33.4,99,34),T_(29.4,103.6,33.8),T_(23,104.8,33.6),T_(-4,105,33.2)];tube('idlepipe','brightsteel',P,4.9,n=(10,7,5,4)[lod],k=14,upto=3,right=(0,0,1),lean=.4,soft=False)
 if lod<1:
  for j,(x,r) in enumerate(((15.6,6.1),(-1.4,5.5))):disc(f'idlebead{j}','brightsteel',T_(x,104.9,33.4),[(4.7,-1.3),(r,-.5),(r,.5),(4.7,1.3)],(1,0,0),10,upto=0)
 # stud on the first lug with washer and nut, nipples of the breather and the vacuum hose with their rubber sleeves
 bolt('bracketstud',Fr(T_(35,-48.6,34.6),(1,0,0),(0,1,0)),10,8,True,'boltyellow',0);tube('studthread','boltyellow',[T_(35,-48.6,41),T_(35,-48.6,56)],2.9,n=8,k=2,soft=False,upto=1)
 disc('portbig','brightsteel',T_(-33,59,16.8),[(0,-1),(4.8,-1),(4.8,11.6),(5.8,12.8),(5.8,14.6),(4.6,16),(3.9,16),(3.9,8),(0,8)] if lod<1 else [(5,-1),(5,16),(0,16)],(0,1,0),12,upto=1)
 disc('portsmall','hose',T_(-9,-55,-39),[(6.6,0),(7,1),(7,19),(5.6,21),(5.4,29),(3.8,31),(0,31)] if lod<1 else [(6.8,0),(6.6,29),(0,31)],(0,-1,.02),12,upto=2);disc('hosesleeve','hose',T_(-32.6,-55,-24.9),[(7.6,0),(8.1,1),(7.9,24),(8.2,47),(7.4,48.4),(5.6,48.4),(5.4,40),(0,40)] if lod<1 else [(8,0),(8,48.4),(0,48.4)],(0,-1,0),14,upto=2)
 cablebracket();crashbracket()
def throttlelever():
 "In front of the throttle body, places off six photos solved together (cast/lever.py): blue return spring on the shaft, gold sheet with strap, stop tab, low tab and spring hook, black moulding with the cable groove, headed pin in its cup, rubber eye in the strap, stop screw through the ear of the plate."
 if lod<1:tube('leverspring','springblue',[T_(145.4+13.4*cos(a),-49.4-17.2*a/(20*pi),13.4*sin(a)) for a in np.linspace(0,20*pi,57)],.8,n=3,k=57,upto=0,right=(0,1,0),lean=.0,soft=False);tube('leverspringend','springblue',[T_(158.6,-49.4,-1),T_(158.6,-49.2,14),T_(157.4,-48.6,26)],.8,n=3,k=3,upto=0,soft=False)
 else:disc('leverspring','springblue',T_(145.4,-49,0),[(14.2,0),(14.2,18.4),(0,18.4)],(0,-1,0),(0,12,8,6)[lod],upto=3)
 at=lambda P:P+T_(0,0,0);castpart('leverarm','bracketgold','leverplate',place=at);castpart('levercam','plastic','levercam',place=at)
 if lod<2:disc('leverhub','plastic',T_(145.4,-70.6,-1),[(11.4,0),(11.4,2.4),(10.6,3.4),(0,3.4)],(0,1,0),14 if lod<1 else 8,upto=1) # end of the moulding on the back of the plate
 c=T_(134.6,-98.9,21)
 disc('levergrommet','plastic',c,[(0,2.4),(4.3,2.4),(4.6,1.6),(4.6,-1.6),(4.3,-2.8),(2.6,-2.8),(2.2,-1.),(0,-1.)][::-1] if lod<1 else [(0,-2.8),(4.6,-2.4),(4.6,2.4),(0,2.4)][::1],(0,1,0),12 if lod<1 else 8,upto=1)
 q=lambda y:T_(143.8,y,-34.4)
 if lod<2:disc('leverpin','boltyellow',q(-95.2),[(5.3,0),(5.3,.35),(2.4,.35),(2.4,4.4),(4.,4.4),(4.2,5.2),(3.8,6.3),(0,6.3)] if lod<1 else [(2.4,0),(2.4,4.4),(4.1,4.4),(4.1,6.3),(0,6.3)],(0,-1,0),12 if lod<1 else 6,tol=.15,upto=1)
 if lod<2:tube('stopscrew','plugsteel',[T_(120.2,-54.6,28.8),T_(142.4,-54.6,28.8)],2.6,n=8,k=2,soft=False,upto=1)
def returnvalvetop():
 "What sits on the iron body of the return valve 5W7Z-9D475-AA (egrvalve_side/_below/_front/_top.png): zinc plated can with its crimped rim, black cup in it, sensor box with lid and plug, solenoid with its eight-sided cap, two hose nipples, ribbed filter, rubber hose on a steel pipe that brings the pressure up from the body."
 c=T_(-94.6,-3,0);P='plastic';up=1.066;D_=lambda *q:Fr(T_(*q[0]),q[1],q[2])
 Q=lambda L:[(r*up,z) for r,z in L]
 disc('canister','zincsheet',c,Q([(23,10.8),(32.4,11.2),(33.6,13.4),(36.6,14.2),(37.6,16.6),(41.4,17.4),(42.7,19.4),(42.7,23.6),(41.9,24.4),(34,24.4)] if lod<1 else [(23,10.8),(32.8,11.2),(37.2,16),(42.7,19),(42.7,24.4),(34,24.4)] if lod<2 else [(23,10.8),(33,11),(42.7,19),(42.7,24.4),(0,24.4)]),(0,0,1),(26,16,16,10)[lod],tol=(.45,1.,.9,.6)[lod])
 if lod<2:disc('canistercup',P,c,Q([(37.6,23.6),(37.,26.4),(31,31),(25,32.6),(0,32.6)] if lod<1 else [(37.6,24),(30,31.6),(0,32)]),(0,0,1),(26,16,12,8)[lod],tol=(.5,1.,1.,1.)[lod])
 if lod<1:
  t=np.linspace(0,2*np.pi,15)[:-1];q=np.array([(r*up*cos(a+d),r*up*sin(a+d)) for a in t for r,d in((41.9,.03),(41.9,.33),(37.8,.355),(37.8,.42))]);slab('canistercrimp','zincsheet',q,1.,Fr(c+A(0,0,24.2),(1,0,0),(0,1,0)),b=0,upto=0) # fourteen tabs bent over the cup
 box('canisterbase',P,T_(-101.7,-4,25),50.6,47,19 if lod<3 else 30,2.,n=1);box('canistersensor',P,T_(-111.5,-1.9,43.8),35,41.6,10.4,3,n=2 if lod<1 else 1,upto=2)
 if lod<2:box('canisterlid',P,T_(-111.5,-1.9,54),31.6,38,1.4,2.4,n=1,upto=1)
 f=D_((-126,-9.5,52),(0,-1,0),(0,0,1))
 if lod<1:socket('canisterplug',P,f,24,19,28,4,15);box('canisterlatch',P,T_(-143,-9.5,60.8),15,13,4.4,1.,n=1,upto=1)
 elif lod<3:box('canisterplug',P,f.o,24,19,28,3,x=f.x,y=f.y,n=1)
 box('canistercoil',P,T_(-65.4,-1,33),22.4,43,29,2.,n=1,upto=2)
 r8=lambda w,h,k:np.array([(-h/2,-w/2+k),(-h/2+k,-w/2),(h/2-k,-w/2),(h/2,-w/2+k),(h/2,w/2-k),(h/2-k,w/2),(-h/2+k,w/2),(-h/2,w/2-k),(-h/2,-w/2+k)])
 g=D_((-69.6,19.7,51.5),(0,0,1),(1,0,0))
 if lod<3:solid('canistercap',P,g,[(r8(45,37,11),0),(r8(45,37,11),9),(r8(41,33.4,10),9.8),(r8(41,33.4,10),14),(r8(39,32,9.6),15.4),(r8(33.6,27.6,8.4),27.4),(r8(31.6,25.6,8),28.4)] if lod<1 else [(r8(44,36,10.6),0),(r8(41,33.6,10),14),(r8(32.6,26.6,8),28)],1.,tol=.3)
 if lod<2:disc('canisterturret',P,T_(-70,-20.5,46),[(8.4,0),(8.4,14.6),(7.4,15.6),(0,15.6)] if lod<1 else [(8.4,0),(8.4,15.6),(0,15.6)],(0,0,1),(13,9,8,6)[lod],upto=1)
 for j,(x,y,z,l) in enumerate(((-74,-27.6,53.6,14),(-81,-27,39.9,14.8))):
  if lod<2:disc(f'canisterport{j}',P,T_(x,y,z),[(4,0),(4,2),(2.5,3),(2.5,l-5),(3.3,l-4),(2.5,l),(1.3,l),(1.3,l-5),(0,l-5)] if lod<1 else [(3.4,0),(2.9,l),(0,l)],(0,-1,0),(8,6,6,5)[lod],upto=1)
 q=ring(40,15,7.4,3 if lod<1 else 2)
 if lod<2:solid('canisterfilter','rubber',D_((-106,-27,34),(1,0,0),(0,0,1)),[(q,0),(q,3),(q*[.93,.8],3),(q*[.93,.8],4),(q*[.86,.58],4),(q*[.86,.58],5)] if lod<1 else [(q,0),(q*[.95,.86],4.6)],1.,tol=.3)
 tube('canisterhose','rubber',[T_(-122,3,35.6),T_(-137,3,35.4),T_(-149,3,29.6),T_(-153.4,2.8,18.6),T_(-148.6,2.2,7.4),T_(-131.6,1,-1.6)],6.4,n=(10,7,6,4)[lod],k=(17,9,6,3)[lod],right=(0,1,0),upto=3,lean=(.55,1.,1.5,2.4)[lod])
 if lod<1:disc('canisterferrule','returnsteel',T_(-108.8,-3.5,-7.4),[(4.8,0),(4.8,1.6),(3.7,2.8),(2.6,2.8)],(-1,0,0),9,upto=0)
 tube('canisterpipe','returnsteel',[T_(-136,1.2,1.4),T_(-129,.4,-3.8),T_(-120.6,-1.6,-7.6),T_(-108.6,-3.5,-7.4)],2.9,n=(8,6,5,3)[lod],k=(8,5,3,2)[lod],right=(0,1,0),upto=2,lean=(.25,.8,1.5,2)[lod])
def bayhoses():
 "Hoses and cables that start on the engine and end on the body: drawn by the engine bay model (engine coordinates), so that no engine part ends in the air."
 for j,(dy,dz) in enumerate(((-93,-34),(-93,20))):
  tube(f'throttlecable{j}','cableblack',[T_(74,dy+4,dz+10),T_(10,dy+2,dz+8+j*10),T_(-80,dy+8,26+j*14),T_(-160,dy+48,18+j*10),T_(-196,dy+130,-16)],4.2,n=6,k=20,upto=2);tube(f'cablewire{j}','brightsteel',[T_(74,dy+4,dz+10),T_(146,dy+2,dz+4)],1.6,n=5,k=2,soft=False,upto=1)
  disc(f'cableferrule{j}','brightsteel',T_(98,dy+3.4,dz+8),[(0,0),(7,0),(7,8),(5,9),(5,30),(0,30)],(-1,.02,.05),12,upto=1)
 tube('brakehose','hose',[T_(-33,-60,2),T_(-31,-86,4),T_(-8,-112,2),T_(60,-118,-14),T_(150,-92,-40),(206,-190,414),(226,-96,398)],12,n=10,k=22);tube('vachose','hose',[T_(-8,-62,-14),T_(-9,-84,-20),T_(-40,-108,-34),T_(-112,-108,-44),(-158,-226,408),(-176,-150,390)],8.5,n=8,k=16,upto=2)
 tube('altwire','cablered',[(-30,-450,372),(-60,-440,398),(-112,-410,410),(-158,-330,396)],7,n=8,k=12)
 tube('pcvhose','hose',[B(1,-120,8,390),B(1,-122,8,420),(262,-140,352),(222,-172,404),(214,-206,440),(228,-226,462)],12,n=10,k=18)

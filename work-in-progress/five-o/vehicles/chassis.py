"""Chassis of the Five-O: frame, front and rear suspension, steering, brakes, exhaust, fuel tank, each its own swappable assembly. Car coordinates in mm: ground z = 0, y = 0 midway between the axles, front -y, driver's side +x.
Read from the 2003-07 parts drawings: page 4 of the file (frame 002-11468, crossmember with its two towers, rear cross brace), page 5 (knuckle, hub, rotor, caliper, arms, coil over shock, bar 002-12670/12671), page 6 (rack 002-11322),
page 8 (single exhaust 002-11345), page 20 (axle, rear disc brakes, arms, Watts link, shocks, springs, bar 002-12686/12687, tank)."""
exec((D/'../../carlib.py').read_text(encoding='utf8'))
SD=((1,'L'),(-1,'R')) # driver's side is the car's left
mir=lambda s,P:np.asarray(P,float)*[s,1,1]
def rail(name,P,w,h,kind='frame',k=40,r=9,tol=2.,x=(1,0,0),dens=1.,least=(3,5)):
 with part(name):along('r',kind,ring(w,h,r,2),soft_bent(P) if len(P)>2 else path(P,k),x,mat=M0,tol=tol*(.3,.5,.5,.42)[lod],dens=dens,least=least)
def soft_bent(P,R=150,step=.15):
 "The same with the radius made to fit where two corners stand close."
 P=np.asarray(P,float);L=np.linalg.norm(np.diff(P,axis=0),axis=1);o=[]
 for i in range(1,len(P)-1):t=pi-np.arccos(np.clip(unit(P[i-1]-P[i])@unit(P[i+1]-P[i]),-1,1));o.append(min(R,.46*min(L[i-1],L[i])/max(1e-3,np.tan(t/2))))
 return bent(P,o,step)
def bent(P,R,step=.2):
 "Bent bar: straight runs with an arc of radius R at every corner."
 P=np.asarray(P,float);R=np.broadcast_to(R,len(P)-2);o=[P[0]]
 for i in range(1,len(P)-1):
  a=unit(P[i-1]-P[i]);b=unit(P[i+1]-P[i]);t=pi-np.arccos(np.clip(a@b,-1,1));q=R[i-1]*np.tan(t/2);n=max(2,int(np.ceil(t/step)));c=P[i]+unit(a+b)*R[i-1]/cos(t/2);p0=P[i]+a*q-c;p1=P[i]+b*q-c
  o+=[c+(np.sin((1-k)*t)*p0+np.sin(k*t)*p1)/np.sin(t) for k in np.linspace(0,1,n+1)]
 return np.array(o+[P[-1]])
def frame():
 for s,n in SD:
  P=[(400,-2440,352),(400,-2180,352),(402,-1950,342),(404,-1700,330),(404,-1300,318),(420,-1130,290),(520,-985,262),(640,-900,246),(690,-780,240),(696,-600,240),(696,700,240),(684,860,246),(610,1010,300),(560,1120,420),(545,1220,528),(545,1330,560),(545,1600,560),(545,1700,520),(545,1800,420),(545,1900,368),(545,2470,360)]
  rail(f'rail{n}',mir(s,P),76,100,k=60)
  for j,(x,y,z) in enumerate(((400,-2250,352),(520,-985,262),(696,-520,240),(696,120,240),(696,680,240),(564,1090,420),(545,1980,366),(545,2400,360))):
   d=62 if 1<j<6 else 0;o=(s*(x+d),y,z+(20 if d else 50));disc(f'mount{n}{j}','rubber',o,[(0,-3),(36,-3),(38,2),(38,16),(30,20),(30,26),(38,30),(38,40),(0,40)],(0,0,1),16,tol=1.2,share='mount',upto=2);bolt(f'mountbolt{n}{j}',Fr((o[0],y,z-(12 if d else 55)),(1,0,0),(0,-1,0)),18,10,True,'boltzinc',1)
   if not d:disc(f'mountpad{n}{j}','frame',(s*x,y,z-44),[(24,0),(24,11),(0,11)],(0,0,-1),20,upto=2)
   if d:box(f'mountarm{n}{j}','frame',(s*(x+50),y,z-12),104,86,30,8,edge=3)
  # front towers of the crossmember, open toward the wheel, with their cap
  f=Fr((s*452,FW,292),(0,1,0),(0,0,1));h=318
  for j,e in enumerate((-1,1)):slab(f'towerside{n}{j}','castalu',np.array([(0,0),(168,0),(150,h-60),(120,h),(20,h),(0,h-40),(0,0)],float)[::-1],6,Fr((s*438,FW+e*96+s*3,292),(s,0,0),(0,0,1)),b=1.2)
  with part(f'towerback{n}'):plate('p','castalu',ring(192,h,10,4),7,Fr((s*440,FW,292+h/2),(0,s*1.,0),(0,0,1)),b=1.2,holes=[circle(30,0,40,24)])
  L=ring(200,150,30,4);slab(f'towercap{n}','castalu',L,8,Fr((s*512,FW,292+h-4),(1,0,0),(0,1,0)),b=2);disc(f'towerhat{n}','castalu',(s*512,FW,292+h+3),[(66,0),(66,6),(46,6.4),(43,12),(39,29),(20,32),(0,32)],(0,0,1),24)
  for j in range(3):a=j*2*pi/3+.5;nut(f'hatnut{n}{j}',(s*512+56*cos(a),FW+56*sin(a),292+h+9),(0,0,1),13,9,'boltzinc',True)
  box(f'enginefoot{n}','castalu',(s*206,-1612,270),140,120,40,10,edge=4)
 # crossmembers
 rail('crossengine',kind='castalu',P=[(-420,-1600,300),(-330,-1610,268),(-200,-1615,238),(200,-1615,238),(330,-1610,268),(420,-1600,300)],w=130,h=70,k=22,x=(0,1,0))
 rail('crossfront',[(-420,-2400,322),(420,-2400,322)],90,56,k=2,x=(0,1,0));rail('crossrear',[(-545,2440,346),(545,2440,346)],80,60,k=2,x=(0,1,0));rail('crosskick',[(-560,1150,470),(-300,1160,520),(300,1160,520),(560,1150,470)],90,60,k=18,x=(0,1,0));rail('crosstank',[(-508,1932,379),(508,1932,379)],54,50,k=2,x=(0,1,0))
 gearbeam()
 for s,n in SD:tube(f'brace{n}','frame',mir(s,[(150,-2360,318),(260,-2060,300),(380,-1720,306)]),16,n=6,k=6)
 for j in range(6):
  y=-400+j*210
  for s,n in SD:
   if j%2==0:slab(f'gusset{n}{j}','frame',np.array([(0,0),(90,0),(90,4),(0,60),(0,0)],float),5,Fr((s*658,y,206),(-s,0,0),(0,0,1)),b=1,upto=1)
 # brake and fuel lines clipped inside the driver's rail
 for j in range(3):
  tube(f'line{j}',('linesteel','linegreen','linesteel')[j],soft_bent([(350-j*9,-1200,372),(372-j*9,-1080,338),(500-j*9,-930,302),(645-j*10,-740,284),(645-j*10,780,284),(600-j*10,980,340),(520-j*9,1120,470),(494-j*9,1240,592),(420,1330,600)],70,.3),4.2,n=6,k=34,tol=1.2,soft=False)
  if j<1:
   for i in range(5):box(f'clip{i}','plastic',(640,-460+i*280,276),44,22,14,3,upto=1)
def channelled(name,kind,pts,prof,z,cuts,holes=(),convex=34,concave=16,tol=1.,upto=3):
 """Pressed channel seen from above: corner points of its outline, prof = (inset, height) from the floor's underside out over the wall and flange and back inside; z(x) lifts it, bending only at the lines x = cuts.
 holes = (x, y, outline) through the floor. Closed, 4 mm thick."""
 pts=np.array(pts,float);n=(4,2,1,1)[lod];m=len(pts);a,b=pts-np.roll(pts,1,0),np.roll(pts,-1,0)-pts;out=a[:,0]*b[:,1]-a[:,1]*b[:,0]>0
 def loop(d):
  q=rounded(inset(np.concatenate([pts,pts[:1]]),d)[:-1] if d else pts,[max(convex-d,9.) if o else concave+.8*d for o in out],n);r=[q[0]]
  for u,v in zip(q,q[1:]):r+=[u+(v-u)*((c-u[0])/(v[0]-u[0])) for c in sorted((c for c in cuts if min(u[0],v[0])+1e-6<c<max(u[0],v[0])-1e-6),reverse=bool(v[0]<u[0]))]+[v]
  return np.array(r)
 at=lambda q,h:np.stack([q[:,0],q[:,1],z(q[:,0])+h],1);L=[loop(d) for d,_ in prof];assert len({len(q) for q in L})==1,[len(q) for q in L]
 with part(name,upto):
  P=np.array([at(q,h) for q,(_,h) in zip(L,prof)]);_,c=sheet('w',kind,P,M0,tol,'u',1.,(len(prof) if lod<2 else 4,3),cols=range(P.shape[1]) if lod<3 else None,even=True);E_=[-1e9,*sorted(cuts),1e9]
  for nm,q,h,sg in(('under',L[0],prof[0][1],-1),('over',L[-1],prof[-1][1],1)):
   q=q[c[:-1]] if q is not None else q
   for k,(x0,x1) in enumerate(zip(E_,E_[1:])):
    g=q[(q[:,0]>=x0-1e-6)&(q[:,0]<=x1+1e-6)]
    if len(g)<3:continue
    H=[A(x,y)+np.asarray(o)[:-1][::-1] for x,y,o in holes if x0<x<x1] if lod<2 else [];poly(f'{nm}{k}',kind,at(g,h),g,[(at(o,h),o) for o in H])
    if sg<0:
     for i,o in enumerate(H):o=np.concatenate([o,o[:1]]);sheet(f'hole{k}{i}',kind,np.array([at(o,prof[0][1]),at(o,prof[-1][1])]),M0,.3)
def gearbeam():
 "After single/gear_crossmember.png (1.02 mm a pixel off the 56 mm exhaust pipe): broad pressed channel open to the top, a tongue forward under the gearbox mount with two long holes for its studs, five holes along the middle, lapped into a bracket on either rail."
 z=lambda x:np.interp(np.abs(x),(200,552),(298,266));Y=-622;R=84.5
 T=[(-600,Y-R),(-245,Y-R),(-147,-722-3),(-113,-788),(70,-788),(113,-722-3),(238,Y-R),(600,Y-R),(600,Y+R),(-600,Y+R)]
 F_=[(32,0),(27,3),(17,31),(14,34),(0,34),(0,38),(17,38),(21,34),(31,7),(35,4)];F_=F_ if lod<2 else [(30,0),(16,34),(0,34),(0,38),(18,38),(33,4)] if lod<3 else [(30,0),(0,36),(2,38),(33,4)]
 oval=ring(42,59,17,5 if lod<1 else 2);H=[(38,-722,oval),(-38,-722,oval)]+[(x,Y,circle(r,0,0,16 if lod<1 else 8)) for x,r in((140,9),(-116,13),(-464,11),(397,8))]
 channelled('crossgear','frame',T,F_,z,(-552,-200,200,552),H)
 for s,n in SD:
  q=[(s*560,Y-92),(s*664,Y-98),(s*664,Y+98),(s*560,Y+92)];q=q if s>0 else q[::-1];channelled(f'gearend{n}','frame',q,[(d,h+4.2) for d,h in F_],lambda x:0*np.asarray(x)+266,(),(),14,16)
  for i in(-1,1):bolt(f'gearbolt{n}{i}',Fr((s*584,Y+i*32,266),(1,0,0),(0,-1,0)),15,9,True,'boltzinc',0)
def knuckle(s,n):
 "Tall steering knuckle, hub, dust shield: one cast body with ears for the caliper and the steering arm."
 o=A(s*772,FW,RT)
 p=mir(s,[(742,FW,232),(752,FW+4,280),(762,FW+4,RT),(752,FW+2,400),(722,FW,470),(688,FW,520),(676,FW,546)]);q=path(p,15);w=np.interp(np.linspace(0,1,15),[0,.12,.35,.55,.75,1],[1.,.8,1.35,.95,.72,.8])
 with part(f'knuckle{n}'):along('k','castiron',ring(44,58,16,5),q,(1,0,0),scale=lambda i,c:np.array(c)*[1 if .3<i/14<.5 else .85,w[i]],least=(5,6),tol=.9)
 disc(f'hubcarrier{n}','castiron',o-A(s*28,0,0),[(0,-4),(64,-4),(64,26),(54,34),(0,34)],(s,0,0),24,upto=2)
 box(f'steerarm{n}','castiron',(s*735,FW-84,250),40,170,34,12,x=(1,0,0),y=(-s*.14,1,0),edge=5,top=.86)
 for j,z in enumerate((RT+92,RT-62)):
  tube(f'ear{n}{j}','castiron',mir(s,[(764,FW+30,RT+(z-RT)*.5),(766,FW+92,z)]),17,n=8,k=3)
 disc(f'balllow{n}','castiron',(s*742,FW,196),[(0,0),(23,0),(26,6),(26,26),(17,34),(12,44),(0,44)],(0,0,1),16);disc(f'balllowboot{n}','rubber',(s*742,FW,224),[(24,0),(27,6),(20,14),(16,20),(0,20)],(0,0,1),16,upto=2)
 disc(f'ballup{n}','castiron',(s*674,FW,540),[(0,0),(13,0),(14,18),(23,20),(23,38),(17,42),(0,42)],(0,0,1),16,upto=2)
 # hub flange with studs hidden under the wheel's nuts
 disc(f'hub{n}','plugsteel',(s*800,FW,RT),[(0,-6),(48,-6),(48,34),(74,40),(74,51),(38,51),(38,66),(33,72),(0,72)],(s,0,0),24)
def brakes_front(s,n):
 o=A(s*798,FW,RT)
 disc(f'rotorF{n}','rotor',o,[(39 if lod<3 else 0,42),(39 if lod<3 else 0,50),(78,50),(80,46),(82,14),(156,14),(156,3),(149,3),(149,-3),(156,-3),(156,-14),(84,-14),(80,-10),(76,42),(39 if lod<3 else 0,42)],(s,0,0),48,tol=(.9,.9,.7,.62)[lod])
 dustshield(f'dust{n}',s,FW,98,.75,5.1,10,.6)
 studs(f'studF{n}',s,o,50)
 caliper(f'caliperF{n}',s,o,.12,156,66,116)
 tube(f'hoseF{n}','rubber',mir(s,[(748,FW+104,RT+66),(700,FW+140,RT+110),(600,FW+150,RT+170),(470,FW+140,RT+150)]),6.5,n=6,k=14 if lod<3 else 5,least=(2,4));tube(f'sensorwire{n}','cableblack',mir(s,[(742,FW+20,RT+20),(700,FW+70,RT+130),(590,FW+110,RT+210),(470,FW+110,RT+190)]),3.5,n=5,k=12,upto=2)
def dustshield(name,s,cy,d,t0,t1,dish,q):
 "Pressed splash shield behind the disc: two faces and the edge of the sheet all round."
 t=np.linspace(t0,t1,25);r=np.linspace(0,1,5);T,U=np.meshgrid(t,r);w=66+U*d;uv=np.stack([w*np.cos(T),w*np.sin(T)],-1);g=lambda e:np.stack([s*(772-dish*np.sin(U*pi*q))+0*T-s*e,cy+uv[...,0],RT+uv[...,1]],-1);a,b=g(0),g(-1.4);rim=lambda k:np.concatenate([k[0],k[1:-1,-1],k[-1][::-1],k[1:-1,0][::-1],k[:1,0]])
 with part(name,face=(-s,0,0)):sheet('d','shield',a,M0,1,'u',.8,(3,6),flat=uv)
 with part(name+'o',face=(s,0,0)):sheet('d','shield',b,M0,1,'u',.5,(3,6),flat=uv*[-1,1])
 if lod<2:
  with part(name+'e',1):sheet('d','shield',np.array([rim(a),rim(b)] if s<0 else [rim(b),rim(a)]),M0,1,'u',.5,(2,24))
def studs(name,s,o,x):
 for j in range(5):q=pi/2+j*2*pi/5;disc(f'{name}{j}','boltzinc',o+A(s*(x-6),57.15*cos(q),57.15*sin(q)),[(6.4,0),(6.4,32),(5,36),(0,36)],(s,0,0),8,upto=1)
def caliper(name,s,o,a0,R,w,h):
 "Floating caliper: anchor bracket, piston housing inside, bridge, fingers outside, slide pins, pads. a0 = angle behind the axle."
 c,d=cos(a0),sin(a0);e=A(0,c,d);u=A(0,-d,c);P=lambda x,r,t:o+A(s*x,0,0)+e*r+u*t;y=A(s*1.,0,0)
 q=ring(h,w,16,3)
 def blockon(nm,kind,x0,x1,r0,r1,hh,edge=6,top=1.,upto=3): # grows along the axle from x0 to x1
  f=Fr(P(x0,(r0+r1)/2,0),u,e);f=f if f.z@y>0 else Fr(f.o,-f.x,f.y);box(name+nm,kind,f.o,hh,r1-r0,x1-x0,12,x=f.x,y=f.y,edge=edge,top=top,n=3,upto=upto)
 blockon('house','caliper',-62,-22,R-66,R+14,h,8,1.);blockon('bridge','caliper',-30,28,R+2,R+22,h*.86,4);blockon('finger','caliper',18,34,R-56,R+18,h*.8,5)
 for j,k in enumerate((-1,1)):
  disc(f'{name}piston{j}','caliper',P(-60,R-26,k*h*.23),[(28,0),(28,10),(22,18),(0,18)],-y,20,upto=2);disc(f'{name}pin{j}','rubber',P(-66,R-44,k*(h/2+6)),[(0,0),(8,0),(11,3),(11,38),(0,38)],y,10,upto=2);nut(f'{name}bolt{j}',P(-65,R-44,k*(h/2+6)),-y,13,7,'boltzinc')
 blockon('padi','brakepad',-21,-15,R-54,R-4,h*.92,0,upto=2);blockon('pado','brakepad',15,20,R-54,R-4,h*.92,0,upto=2)
 L=np.array([(-h*.62,-70),(h*.62,-70),(h*.62,8),(h*.5,8),(h*.46,-30),(-h*.46,-30),(-h*.5,8),(-h*.62,8),(-h*.62,-70)],float);f=Fr(P(-38,R-4,0),u,e);f=f if f.z@y>0 else Fr(f.o,-f.x,f.y);slab(name+'anchor','castiron',L if 1 else L,14,f,b=2);disc(name+'bleed','plugsteel',P(-52,R+10,h*.2),[(5,0),(5,8),(3,10),(3,18),(0,18)],e,6,upto=1)
def arms_front(s,n):
 y0,y1=FW-40,FW+190
 # lower arm: cast aluminium L with a raised rim all round, ribs across its pocket; small front bush, large rear bush in a bolted black bracket
 L=np.array([(744,FW-30),(744,FW+30),(690,FW+58),(600,FW+96),(520,FW+176),(452,FW+216),(414,FW+206),(414,FW+168),(456,FW+128),(492,FW+34),(414,FW+34),(414,FW-34),(560,FW-56),(690,FW-46)],float);L=rounded(L,[20]*14,6);L=L*[s,1];L=L if s>0 else L[::-1];f=Fr((0,0,206));i=lambda d:inset(L,d)
 lofted(f'armlow{n}','castalu',[f(i(3)[:,0],i(3)[:,1],0),f(L[:,0],L[:,1],3),f(L[:,0],L[:,1],30),f(i(8)[:,0],i(8)[:,1],33),f(i(11)[:,0],i(11)[:,1],20)][::3 if lod>2 else 1],None,(1.1,.9,.6,.5)[lod],((5,5,5,2)[lod],(15,15,12,9)[lod]),seg='wf'[lod>2])
 for j,(x,y,q) in enumerate(((560,FW-2,0.),(500,FW+104,.7),(462,FW+172,.7))):box(f'armrib{n}{j}','castalu',(s*x,y,224),8,(92,60,52)[j],13,1.5,x=(cos(q),s*sin(q),0),y=(-s*sin(q),cos(q),0),low=False,upto=1,n=1)
 disc(f'bushlow{n}','rubber',(s*404,FW-34,222),[(0,0),(9,0),(9,-4),(20,-4),(20,0),(30,0),(30,68),(20,68),(20,72),(9,72),(0,72)],(0,1,0),16)
 disc(f'bushbig{n}','rubber',(s*404,FW+148,222),[(0,0),(9,0),(9,-4),(22,-4),(36,0),(36,78),(22,82),(9,82),(0,82)],(0,1,0),20)
 L=rounded(np.array([(-62,-30),(62,-30),(62,30),(-62,30)],float),[12]*4,2);slab(f'bushplate{n}','frame',L,7,Fr((s*404,FW+190,184),(1,0,0),(0,1,0)),b=1.2)
 for j,e in enumerate((-1,1)):bolt(f'bushplatebolt{n}{j}',Fr((s*404+e*48,FW+190,184),(1,0,0),(0,-1,0)),18,10,True,'boltzinc',0,5.)
 with part(f'springseat{n}'),on(M0):turn('t','castalu',[(0,0),(66,0),(72,6),(72,16),(62,14),(0,12)],Fr((s*606,FW,236),(1,0,0),(0,1,0)),24)
 for j,e in enumerate((-1,1)):tube(f'armup{n}{j}','frame',mir(s,bent([(478,FW+e*96,558),(590,FW+e*86,572),(662,FW+e*12,572)],90,.18)),14,n=14,soft=False,right=(0,0,1),least=(3,4),lean=(.15,None)[lod>0])
 disc(f'ballupcup{n}','frame',(s*674,FW,556),[(0,0),(26,0),(29,4),(29,28),(24,33),(0,33)],(0,0,1),20)
 for j,e in enumerate((-1,1)):disc(f'bushup{n}{j}','rubber',(s*474,FW+e*96-26,556),[(0,0),(8,0),(8,-6),(22,-6),(22,56),(8,58),(0,58)],(0,1,0),14,tol=1. if lod<3 else .5)
def coilover(s,n):
 "Black shock with its eye at the arm, a cupped seat a third of the way up, the coil, and a rubber faced top mount with three studs."
 lo,hi=A(s*606,FW,232),A(s*522,FW,612);a=unit(hi-lo)
 with group('FrontShocks'):
  disc(f'shockF{n}','shock',lo-a*4,[(0,0),(20,0),(26,6),(26,100),(34,106),(58,110),(66,122),(66,128),(56,122),(26,120),(26,206),(22,210),(9,212),(9,382),(0,382)] if lod<3 else [(0,0),(26,0),(26,112),(62,122),(0,122)],a,20,tol=(1,.8,.6,.35)[lod],seg='tf'[lod>2]);disc(f'shockeye{n}','castiron',lo-A(0,32,8),[(0,0),(9,0),(9,-3),(22,-3),(22,67),(9,67),(0,67)],(0,1,0),16,tol=(1,1,1,.7)[lod]);disc(f'bump{n}','rubber',lo+a*300,[(9,0),(20,0),(24,5),(24,55),(20,60),(9,60)],a,16,upto=2)
  disc(f'topmount{n}','rubber',lo+a*364,[(0,-6),(44,-6),(66,-6),(70,-2),(70,9),(66,13),(0,13)],a,24,tol=(1,.8,.6,.3)[lod])
  for j in range(3):q=j*2*pi/3+.5;disc(f'topstud{n}{j}','boltzinc',(s*512+56*cos(q),FW+56*sin(q),578),[(4,0),(4,58),(0,58)],(0,0,1),8,upto=2 if j else 3)
 with group('FrontSprings'):
  if lod<3:spring(f'springF{n}',lo+a*124,lo+a*356,55,7.6,(6.4,6.4,6.4)[lod],kind='springblack')
  else:disc(f'springF{n}','springblack',lo+a*116,[(0,0),(62,0),(62,246),(0,246)],a,20,tol=.5,seg='f')
def steering():
 z,y=262,-1760
 disc('racktube','castalu',(-255,y,z),[(0,0),(24,0),(26,4),(26,300),(31,306),(36,312),(36,470),(30,480),(26,488),(26,508),(0,508)],(1,0,0),24,tol=(1,1,1,.62)[lod]);tube('racktower','castalu',[(172,y,z+6),(184,y+22,z+52),(196,y+40,z+96)],27,n=12,k=5);disc('rackinput','plugsteel',(196,y+40,z+94),[(0,0),(20,0),(20,12),(11,18),(11,(44,44,48,58)[lod]),(0,(44,44,48,58)[lod])],(.2,.35,.9),14,tol=(1,1,1,.4)[lod])
 for s,n in SD:
  disc(f'rackboot{n}','rubber',(s*252,y,z),[(27,0),(31,3),(31,14)]+[(28-(i*.8)+(5 if i%2 else 0),18+i*9) for i in range(13)]+[(13,140),(13,150),(0,150)],(s,0,0),20,tol=.8)
  tube(f'tierod{n}','plugsteel',mir(s,[(385,y,z),(722,FW-146,z-3)]),8.5,n=8,soft=False);disc(f'tieadjust{n}','castiron',mir(s,[(590,y+(FW-146-y)*205/337,z-2)]).ravel(),[(0,0),(16,0),(16,60),(12,66),(0,66)],(s*337,FW-146-y,0),6,tol=(1,1,1,.7)[lod],upto=2);disc(f'tieend{n}','castiron',(s*722,FW-146,z-22),[(0,0),(19,0),(22,6),(22,22),(14,30),(9,44),(0,44)],(0,0,1),14)
  box(f'rackclamp{n}','castalu',(s*150,y,z-34),50,78,30,8,edge=3)
 tube('coltube','plugsteel',[(202,y+54,z+138),(270,-1500,470),(330,-1240,600),(366,-1050,690)],11,n=8,k=8 if lod<3 else 4);disc('coupling','castiron',(204,y+56,z+134),[(0,0),(22,0),(24,6),(24,30),(18,38),(0,38)],(.2,.5,.84),14,tol=(1,1,1,.5)[lod])
 for j,x in enumerate((-40,-8)):tube(f'rackline{j}','linesteel',[(150,y+22,z+34),(60+x,y+34,z+36),(-120+x,y+34,z+30),(-190+x,y+18,z+20)],5,n=6,k=12)
 tube('swayF','frame',bent([(-694,FW+20,300),(-684,FW-70,300),(-540,FW-388,296),(540,FW-388,296),(684,FW-70,300),(694,FW+20,300)],(90,80,80,90)),14,n=10,soft=False)
 for s,n in SD:box(f'swaybush{n}','rubber',(s*400,FW-388,278),52,46,40,8,edge=4);disc(f'swaylink{n}','castiron',(s*692,FW+6,224),[(0,0),(14,0),(14,12),(7,14),(7,74),(14,76),(14,90),(0,90)],(0,0,1),10)
def axle():
 o=A(0,RW,RT)
 disc('axletube','castiron',o-A(716,0,0),[(0,0),(66,0),(66,10),(46,16),(39,24),(39,470),(44,478),(52,500),(60,560),(60,872),(52,932),(44,954),(39,962),(39,1408),(46,1416),(66,1422),(66,1432),(0,1432)],(1,0,0),28,tol=1.)
 # centre housing: a lofted casting, wide at the cover, narrowing to the pinion
 P=[(-262,41),(-250,44),(-232,46),(-200,54),(-150,74),(-90,112),(-30,136),(30,142),(74,140),(80,146),(92,146)];t=np.linspace(0,2*pi,41);sq=lambda r,y:np.stack([r*np.cos(t)*(1.06 if y>-60 else 1),RW+y+0*t,RT+6+r*np.sin(t)*(1. if y>-60 else .92)],1)
 lofted('housing','castiron',[sq(r,y) for y,r in P],None,1.,(5,10))
 for j in range(5):a=pi/2+(j-2)*.6;tube(f'housrib{j}','castiron',[(cos(a)*52,RW-196,RT+6+sin(a)*52),(cos(a)*124,RW-60,RT+6+sin(a)*120)],7,n=4,k=3,upto=1,right=(-sin(a),0,cos(a)))
 L=np.stack([150*np.cos(t)*1.02,150*np.sin(t)],1);f=Fr((0,RW+92,RT+6),(-1,0,0),(0,0,1))
 lofted('diffcover','coversteel',[f(L[:,0]*k,L[:,1]*k,c) for k,c in((1,0),(1,4),(.88,4.4),(.855,8),(.80,18),(.72,38),(.62,51),(.5,56))],None,1.,(5,10));ring_bolts('coverbolt',f,L*.94,10,12.7,7,z=4);q=circle(13,n=16);slab('fill','plugsteel',np.concatenate([q[-1:]*0+q[:0].reshape(0,2),q]) if 0 else q,9,Fr((-134,RW-26,RT+26),(0,-1,0),(0,0,1)),b=1,holes=[9.5/2*np.array([(-1,-1),(-1,1),(1,1),(1,-1),(-1,-1)],float)[::-1]] if lod<1 else [],upto=1)
 disc('pinionflange','castiron',(0,RW-262,RT+3),[(0,-14),(30,-14),(66,-14),(67,-13),(67,-4),(65,-2),(38,1),(34,8),(0,8)],(0,1,0),24)
 for s,n in SD:
  y0,y1=1010,RW-4
  tubeplate(f'bracketR{n}',[(-34,-96),(34,-96),(48,-20),(42,34),(-42,34),(-48,-20)],6,s,RW,RT,648);tubeplate(f'bracketRi{n}',[(-34,-96),(34,-96),(48,-20),(42,34),(-42,34),(-48,-20)],6,s,RW,RT,578)
  pressed(f'armR{n}',A(s*616,y0,266),A(s*616,y1,260),50,48,29,72,'frame');pressed(f'armU{n}',A(s*330,1120,478),A(s*150,RW-6,478),36,34,23,50,'armgrey',(1,0,0) if s>0 else (-1,0,0))
  for j,x in enumerate((116,176)):tubeplate(f'upear{n}{j}',[(-27,-20),(29,-20),(44,18),(36,86),(20,104),(-20,104),(-36,86),(-42,18)],8,s,RW-6,RT+66,x,'castiron')
  for q,x,y,z,w in(('R',616,y1,260,76),('U',150,RW-6,478,68)):
   d=A(s*1.,0,0);o=A(s*(x+w/2),y,z);bolt(f'armbolt{q}{n}',Fr(o,(0,1,0),np.cross(d,(0,1,0))),(18,18)[q=='U'],11,True,'boltzinc',0,8.);nut(f'armnut{q}{n}',o-d*w,-d,18,13,'boltzinc',True)
  disc(f'springperch{n}','frame',(s*545,RW,370),[(0,0),(50,0),(70,8),(70,18),(60,16),(0,14)],(0,0,1),20)
  # Watts link: two cast bars at different heights with flattened holes, frame brackets at their outer ends
  h=s*70;x=np.linspace(-2,560,9);c=RT+6+h+(14*np.sin((x-0)/560*pi) if lod<3 else 7+0*x)*s;w=np.interp(x,(-2,30,300,530,560),(20,17,21,17,20)) if lod<3 else 0*x+21;L=np.concatenate([np.stack([x,c+w],1),np.stack([560+20*np.cos(np.linspace(pi/2,-pi/2,11)[1:-1]),c[-1]+20*np.sin(np.linspace(pi/2,-pi/2,11)[1:-1])],1),np.stack([x,c-w],1)[::-1],np.stack([-2+20*np.cos(np.linspace(-pi/2,-3*pi/2,11)[1:-1]),c[0]+20*np.sin(np.linspace(-pi/2,-3*pi/2,11)[1:-1])],1)])
  L[:,1]-=RT;H=[np.concatenate([[(q+r*np.cos(e)+(r2 if cos(e)>0 else -r2),np.interp(q,x,c)-RT+r*np.sin(e))] for e in np.linspace(0,2*pi,13)[:-1]]) for q,r,r2 in((110,7,34),(232,8,40),(350,8,40),(460,7,30))] if lod<2 else []
  M_=lambda P:(np.asarray(P)*[-s,1]) if s<0 else np.asarray(P)*[-s,1]
  fl=lambda P:P[::-1] if s>0 else P
  slab(f'watts{n}','castalu',fl(np.concatenate([M_(L),M_(L)[:1]])),22,Fr((0,RW+184,RT),(-1,0,0),(0,0,1)),b=3,holes=[fl(np.concatenate([M_(q),M_(q)[:1]])) for q in H])
  disc(f'wattsbush{n}','rubber',(s*560,RW+170,c[-1]),[(0,0),(9,0),(9,-3),(17,-3),(17,53),(9,53),(0,53)] if lod<3 else [(0,-6),(17,-6),(17,54),(0,54)],(0,1,0),14)
  for j,y in enumerate((RW+162,RW+222)):
   z=c[-1];top=560;Q=np.array([(-26,z-26),(26,z-26),(34,z+20),(46,top),(-46,top),(-34,z+20),(-26,z-26)],float);slab(f'wattsbracket{n}{j}','frame',Q,5,Fr((s*560,y+5,0),(-1,0,0),(0,0,1))if 0 else Fr((s*560,y,0),(-1,0,0),(0,0,1)),b=1)
  o=A(s*560,RW+227,c[-1]);bolt(f'wattsbolt{n}',Fr(o,(-1,0,0),(0,0,1)),18,11,True,'boltzinc',0,8.);nut(f'wattsnut{n}',(s*560,RW+162,c[-1]),(0,-1,0),18,13,'boltzinc',True)
  o=A(0,RW+206,c[0]);bolt(f'crankbolt{n}',Fr(o,(-1,0,0),(0,0,1)),18,10,True,'boltzinc',0,8.)
 slab('wattsplate','castiron',rounded(np.array([(-24,-94),(24,-94),(42,-26),(42,26),(24,94),(-24,94),(-42,26),(-42,-26)],float),[20,20,14,14,20,20,14,14],3),18,Fr((0,RW+166,RT+6),(-1,0,0),(0,0,1)),b=2.5);disc('wattspin','plugsteel',(0,RW+148,RT+6),[(0,0),(30,0),(30,4),(20,8),(20,50),(17,54),(0,54)],(0,1,0),16);nut('wattspinnut',(0,RW+200,RT+6),(0,1,0),24,14,'boltzinc',True)
 # stabilizer bar: clamped under the axle tubes, an upright link to the frame at each end
 tube('swayR','frame',bent([(-530,RW-126,300),(-530,RW+152,208),(530,RW+152,208),(530,RW-126,300)],70),10.5,n=8,soft=False);tube('ventline','linesteel',[(-300,RW+12,RT+37),(-160,RW+60,470),(-60,RW+40,520),(40,RW,540)],4,n=5,k=10 if lod<3 else 4,upto=2)
 for s,n in SD:
  box(f'swayclampR{n}','rubber',(s*530,RW-2,238),34,40,58,6,edge=3);box(f'swaybracketR{n}','frame',(s*530,RW-2,250),40,52,50,6,edge=2);disc(f'swaylinkR{n}','castiron',(s*530,RW-126,282),[(0,0),(14,0),(14,12),(7,14),(7,30),(14,32),(14,44),(5.5,46),(5.5,190),(14,192),(14,206),(7,208),(0,208)],(0,0,1),10)
  tube(f'linehub{n}','linesteel',mir(s,[(46,RW+34,RT+122),(130,RW+36,RT+90),(210,RW+38,RT+31),(420,RW+37,RT+31),(640,RW+37,RT+31),(700,RW+70,RT+44),(736,RW+104,RT+60)]),4,n=5,k=(22,22,14,7)[lod],upto=2,soft=lod<2)
  for j,x in enumerate((230,480)):box(f'lineclip{n}{j}','plugsteel',(s*x,RW+34,RT+16),12,16,20,2,upto=1)
def tubeplate(name,L,t,s,y,z,x,kind='frame'):
 "Bracket plate across the car, x = its inner face; L = (back, up) round the point y, z."
 L=rounded(np.array(L,float),[9]*len(L),3)*[s,1];L=L if s>0 else L[::-1];slab(name,kind,np.concatenate([L[:1]*0+L[-1:],L]) if np.abs(L[0]-L[-1]).max()>1e-6 else L,t,Fr((s*x,y,z),(0,s,0),(0,0,1)),b=1)
def pressed(name,p,q,w,h,r,long,kind,ax=(1,0,0)):
 "Suspension bar as pressed on the real car: channel with a groove along its top, a round eye with a rubber bush at each end."
 a=unit(q-p);ax=unit(A(*ax)-a*(A(*ax)@a));P=[p+a*r*.72,p+a*(r+26),q-a*(r+26),q-a*r*.72]
 S=np.array([(-w/2+5,-h/2),(w/2-5,-h/2),(w/2,-h/2+5),(w/2,h/2),(w/2-6,h/2),(w/2-11,h/2-11),(-w/2+11,h/2-11),(-w/2+6,h/2),(-w/2,h/2),(-w/2,-h/2+5)]);S=np.concatenate([S,S[:1]])
 with part(name):along('b',kind,S,P,ax,scale=lambda i,c:np.array(c)*[1,1.1 if i in(0,3) else .86],least=(4,(10,10,8,6)[lod]),tol=(1,.9,.8,.6)[lod])
 for j,o in enumerate((p,q)):
  disc(f'{name}eye{j}',kind,o-ax*(w*.62),[(r-9,2),(r,0),(r+2,3),(r+2,w*1.24-3),(r,w*1.24),(r-9,w*1.24-2)] if lod<2 else [(0,0),(r+2,0),(r+2,w*1.24),(0,w*1.24)],ax,20,seg='tf'[lod>1]);disc(f'{name}bush{j}','rubber',o-ax*(long/2),[(0,0),(r-6,0),(r-6,long),(0,long)] if lod>2 else [(0,0),(9,0),(9,4),(r-6,5),(r-6,long-5),(9,long-4),(9,long),(0,long)],ax,16,upto=2)
def brakes_rear(s,n):
 o=A(s*800,RW,RT);disc(f'rotorR{n}','rotor',o,[(39,42),(39,50),(98,50),(100,46),(102,9),(147,9),(147,-9),(104,-9),(97,-4),(96,42),(39,42)],(s,0,0),48,tol=(.9,.9,.7,.62)[lod]);disc(f'hubR{n}','plugsteel',o-A(s*4,0,0),[(0,0),(38,0),(38,70),(33,74),(0,74)],(s,0,0),20);studs(f'studR{n}',s,o,50)
 disc(f'axleend{n}','castiron',o-A(s*94,0,0),[(0,0),(50,0),(78,10),(78,56),(38,58),(38,94),(0,94)],(s,0,0),24)
 dustshield(f'dustR{n}',s,RW,88,.9,5.6,6,.5)
 caliper(f'caliperR{n}',s,o,.3,147,56,92);tube(f'parkcable{n}','cableblack',mir(s,[(744,RW-60,RT+30),(690,RW-150,RT+10),(660,1100,300),(600,700,276),(420,200,284),(250,0,292)]),6,n=6,k=(20,20,14,9)[lod])
def shock_rear(s,n):
 lo,hi=A(s*646,RW+96,262),A(s*632,RW+30,640);a=unit(hi-lo);disc(f'shockR{n}','shock',lo,[(0,-20),(22,-20),(25,-14),(25,150),(20,154),(20,160)]+[(29-(5 if i%2 else 0),162+i*8) for i in range(17)]+[(29,300),(29,330),(10,333),(10,338),(5.2,339),(5.2,371),(0,371)],a,18,tol=.9);disc(f'shockReye{n}','rubber',lo-A(s*30,0,0),[(0,0),(16,0),(16,3),(20,5),(20,55),(16,57),(16,60),(0,60)],(s,0,0),16,upto=2)
 tubeplate(f'shockbr{n}',[(-44,-24),(-34,46),(34,46),(62,8),(122,-44),(122,-94),(72,-98),(28,-60),(-22,-50)],7,s,RW,RT,609);o=A(s*676,RW+96,262);nut(f'shocknut{n}',o,(s,0,0),18,12,'boltzinc',True)
 slab(f'shocktop{n}','frame',rounded(np.array([(-46,-40),(46,-40),(46,40),(-46,40)],float),[12]*4,3),6,Fr((s*633,RW+34,604),(1,0,0),(0,1,0)),b=1);nut(f'shocktopnut{n}',(s*633,RW+35,610),(0,0,1),15,10,'boltzinc',True)
def exhaust():
 w=lambda n,P,r,k=26,**q:tube(n,'exhaust',P,r,n=12,k=k,**q)
 for s,n in SD:
  p=[(216,-1326,424),(230,-1304,372),(254,-1250,316),(268,-1160,272),(268,-1080,250)];w(f'down{n}',mir(s,p),28,16);slab(f'downflange{n}','ironrust',ring(96,62,20,4),10,Fr((s*216,-1328,414),(1,0,0),(0,1,.35)),b=1.5)
  f=ring(136,96,44,6);lofted(f'cat{n}','catsteel',[np.stack([s*(268-(y+1080)*.10)+f[:,0]*a,0*f[:,0]+y,246-(y+1080)*.05+f[:,1]*a],1) for y,a in((-1090,.42),(-1050,1),(-1046,1.05),(-1040,1),(-880,1),(-874,1.05),(-870,1),(-826,.42))],None,1.,(6,8))
  slab(f'catshield{n}','shield',ring(108,150,14,3),3,Fr((s*262,-960,188)),b=.8,upto=2)
  for j,y in enumerate((-1016,-904)):box(f'shieldleg{n}{j}','plugsteel',(s*262,y,190),70,10,12,2,upto=1)
  disc(f'oxygen{n}','plugsteel',(s*262,-1130,288),[(0,0),(13,0),(13,14),(9,16),(9,50),(5,54),(0,54)],(-s*.5,0,.86),6,upto=2);tube(f'oxywire{n}','cableblack',mir(s,[(236,-1130,334) if lod<3 else (262,-1130,275),(200,-1100,380),(150,-1000,470)]),3.5,n=5,k=8,upto=2)
 w('ypipe',[(-242,-832,232),(-236,-760,222),(-196,-640,196),(-60,-520,190),(110,-440,190),(214,-360,192)],28,24)
 w('pipe',[(242,-832,232),(240,-700,220),(238,-560,196),(240,-380,192),(290,-200,192),(330,0,192),(336,300,192),(336,560,196)],29,30);disc('joint','ironrust',(336,470,195),[(29,0),(56,0),(56,12),(56,24),(29,24)],(0,1,.01),20)
 f=ring(250,118,52,6);lofted('muffler','muffler',[np.stack([350+f[:,0]*a,0*f[:,0]+y,204+f[:,1]*a],1) for y,a in((553,1.),(556,1.04),(568,1.04),(574,.97),(985,.97),(991,1.04),(1003,1.04),(1006,1.))],None,1.,(6,8))
 for k in(1,-1):
  for j in range(5):box(f'mufrib{(k+1)//2}{j}','muffler',(350+(j-2)*38,781,204+k*56),15,350,5,5,x=(1,0,0),y=(0,k,0),edge=2,upto=1)
 w('over',[(420,1010,214),(432,1060,236),(440,1130,320),(438,1210,430),(424,1310,480),(410,1420,484),(410,1530,474),(420,1640,400),(436,1740,300),(440,1860,262),(440,2040,262)],27,34);disc('resonator','muffler',(440,2030,262),[(27,0),(30,2),(52,20),(54,30),(54,250),(52,260),(30,278),(27,280),(0,280)],(0,1,0),24)
 w('tail',[(440,2300,262),(448,2420,258),(500,2540,250),(560,2640,246),(596,2790,244)],27,16,caps=False)
 with part('tailin',face=(0,1,0)):q=circle(26,n=12)[:-1];poly('d','soot',np.stack([595+q[:,0],0*q[:,0]+2772,244+q[:,1]],1),q)
 for j,(x,y,z) in enumerate(((500,1010,232),(390,1330,494),(500,2080,300),(520,2520,281))):tube(f'hanger{j}','plugsteel',[(x-50,y,z-8),(x-20,y,z+12),(x+20,y,z+26)],5,n=5,k=5);box(f'hangrub{j}','rubber',(x+24,y,z+4),26,30,52,8,edge=3)
def tank():
 "Standing behind the axle: two pressed steel halves with a seam all round, raised pads, two straps, the fuel gauge sender in the rear face."
 q=ring(860,340,60,7);f=Fr((-60,1810,570),(1,0,0),(0,0,1)) # c = forward
 lofted('tank','galv',[f(q[:,0]*a,q[:,1]*b,z) for a,b,z in((.93,.86,-107),(.955,.91,-103),(.975,.95,-92),(1,1,-5),(1.036,1.085,-3),(1.036,1.085,3),(1,1,5),(.975,.95,92),(.955,.91,103),(.93,.86,107))],None,1.,(6,8))
 for k in(1,-1):
  for j,u in enumerate((-268,0,268)):
   if k<0 and j==0:continue
   slab(f'pad{(k+1)//2}{j}','galv',ring(176,212,34,4),12,Fr(f(u,0,k*100.),(k,0,0),(0,0,1)),b=5,upto=2)
 o=f(-268,18,-104.);disc('senderring','plugsteel',o,[(0,0),(66,0),(66,5),(58,9),(54,9),(52,6),(0,6)] if lod<3 else [(0,0),(66,0),(60,6),(0,6)],(0,1,0),24);disc('sender','plastic',o+A(0,5,0),[(0,0),(44,0),(44,10),(36,16),(0,16)],(0,1,0),20,tol=(1,1,1,.4)[lod]);tube('senderline','linesteel',[o+A(12,14,10),o+A(12,34,14),o+A(20,42,70),o+A(30,30,170),o+A(40,-60,205)],4.5,n=6,k=14,upto=2)
 for j,x in enumerate((-134,134)):
  with part(f'strap{j}'):along('s','plugsteel',ring(38,3,1,1),soft_bent([(x-60,1810+y,z) for y,z in((-107.8,712),(-114,432),(-98,394),(0,380.5),(98,394),(114,432),(107.8,640))],40,.3),(1,0,0),least=(4,4),tol=(1.,.4,.2,.1)[lod])
 tube('filler','galv',[(-470,1800,620),(-560,1810,640),(-680,1840,716),(-740,1870,790)],24,n=10,k=12);tube('fillervent','rubber',[(-470,1770,664),(-550,1775,690),(-660,1800,752),(-716,1850,806)],9,n=6,k=12,upto=2)
def front():
 for s,n in SD:
  with group('Knuckle_'+n,(s*742,FW,RT)):knuckle(s,n)
  with group('FrontBrake_'+n,(s*800,FW,RT)):brakes_front(s,n)
  with group('FrontArms_'+n,(s*404,FW,222)):arms_front(s,n)
  coilover(s,n)
 with group('Steering',(0,-1760,262)):steering()
def rear():
 with group('RearAxle',(0,RW,RT)):axle()
 for s,n in SD:
  with group('RearBrake_'+n,(s*800,RW,RT)):brakes_rear(s,n)
 with group('RearShocks',(0,RW,262)):
  for s,n in SD:shock_rear(s,n)
 with group('RearSprings',(0,RW,370)):
  for s,n in SD:spring(f'springR{n}',(s*545,RW,384),(s*545,RW,516),58,7.6,4.2,kind='springblue')
def standing():
 with group('Frame'):frame()
 with group('Exhaust',(0,-1304,424)):exhaust()
 with group('FuelTank',(-60,1810,570)):tank()
model=dict(FiveOFront=front,FiveORear=rear,FiveOFrame=standing)[CFG['name']]

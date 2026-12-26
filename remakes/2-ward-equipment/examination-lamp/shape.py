"""Ceiling operating lamp. Millimetres, z up from the floor of the operating place; x and y as SR2's own Hos_Ops_LightB01 (column at -833,314, tube at 903,-387, head at 1612,-387).
Sizes measured on that mesh along its own 33 degree tilt. The original's eight sides are the old polygon limit: everything that is round on the photographed Hanaulux 2000 family is round here (user, 2026-12-22)."""
exec(compile((K/'steel_file.py').read_text(encoding='utf8'),'steel_file.py','exec'))
HD='Head';SH='Shell';FR='Frame';LA='Lamp'
@contextmanager
def onto(m):
 "Turned parts go on this texture sheet."
 global M0
 a,M0=M0,m;yield;M0=a
def flat(name,kind,fr,L,z=0,mat=None,dens=1.):q=np.asarray(L,float);poly(name,kind,fr(q[:,0],q[:,1],z),q,mat=mat or M0,dens=dens)
def smooth(P,n=6):
 P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
 for i in range(1,len(Q)-2):
  a,b,c,d=Q[i-1:i+3]
  for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
 return np.array(o+[P[-1]])
def frames(G,x):
 o=[];x=A(*x)
 for i in range(len(G)):t=unit(G[min(i+1,len(G)-1)]-G[max(i-1,0)]);x=unit(x-t*(x@t));o.append(x)
 return np.array(o)
def arc(r0,z0,r1,z1,out=1,n=4):
 "Quarter round between two (radius, height) points."
 t=np.linspace(0,pi/2,n+1);return [((r0+(r1-r0)*(sin(a) if out>0 else 1-cos(a))),(z0+(z1-z0)*(1-cos(a) if out>0 else sin(a)))) for a in t]
TI=radians(33.06);CC=(1612.,-387.,2014.5);HB=Fr(CC,(1,0,0),(0,cos(TI),sin(TI)))        # head: a = x, b = up the slope, c = out of its back
HF=Fr(CC,(1,0,0),(0,-cos(TI),-sin(TI)))                                                # same place seen from the front: c = the way the light goes
COL=(-833.,314.);TUB=(903.5,-387.);DIR=unit(A(TUB[0]-COL[0],TUB[1]-COL[1],0));SIDE=A(-DIR[1],DIR[0],0)
R0=630.;RIM=.9                                                                       # head radius
LAMPS=[(431.,45.*k) for k in range(8)]+[(233.,68.),(233.,160.),(233.,-107.),(233.,-22.)]
PLUGS=[(405,22.5),(405,112.5),(405,202.5),(405,292.5),(228,114),(228,206),(228,23)]
WHICH=['A','A','B','A','A','A','C','A','A','B','A','A']                                # B two dull lamps, C one with a newer ring
dish=lambda r:116.-(np.clip(r,87,584)-584.)*(-74./497.)                               # how far out the sunk front stands at radius r
def lampframe(k):
 "Seat of one lamp on the sunk front; the light leans toward the middle as the slope does."
 return seat(*LAMPS[k])
def seat(r,an):
 a=radians(-an);u=A(cos(a),sin(a));s=74/497.;p=HF(u[0]*r,u[1]*r,float(dish(r)));z=unit(HF.z-s*(HF.x*u[0]+HF.y*u[1]));x=unit(np.cross(HF.x*-u[1]+HF.y*u[0],z));return Fr(p,x,np.cross(z,x))
def column():
 with onto(FR):
  c=W.at(*COL)
  with part('inner',3):turn('i','bare',[(0,2478),(74,2478),(74,3350.5),(0,3350.5)],c,tol=1.)
  for k,(z,n) in enumerate(((2481,208),(2703,209),(2921,208),(3142,208))):
   f=c.at(0,0,z,0 if k<3 else degrees_(DIR));e=2.
   p=([(72,0),(113,0)] if k<1 else [(72,e)])+[(115,e),(115,15),(109,18.5),(109,n-18.5),(115,n-15),(115,n-e),(113,n),(72,n)]
   with part(f'collar{k}'):turn('c','iron',p,f,tol=(.9,1.25,1.6,1.)[lod])
   side=f.x if k<3 else SIDE
   for s in(-1,1):
    for j,h in enumerate((60,147) if k<3 else (52,139)):
     g=Fr(f.o+side*s*106+A(0,0,h),(0,0,1),np.cross(side*s,(0,0,1)))
     with part(f'pad{k}{j}{s}',1):turn('p','iron',[(20,-2),(20,11.2),(18.6,12.6),(0,12.6)],g,tol=(1.,1.4,3.,1.)[lod])
     head(f'bolt{k}{j}{s}',g.at(0,0,12.6),17.,9.,'bolt')
def head(name,fr,af,h,kind):
 "Bolt head: washer and chamfered hex near, a plain hex farther off."
 if lod<3:bolt(name,fr,af,h,True,kind,0)
degrees_=lambda d:np.degrees(np.arctan2(d[1],d[0]))
def arm():
 a=A(*COL,0)+DIR*104;b=A(*TUB,0)-DIR*52;n=13;t=np.linspace(0,1,n);hh=157+(116-157)*t;top=3327-4*t
 path=np.array([a+(b-a)*s+A(0,0,T-h/2) for s,T,h in zip(t,top,hh)])
 with part('arm'):along('a','iron',ring(100,36,6,3),path,(0,0,1),caps=False,scale=lambda i,q:np.array(q)*[1,1]+np.sign(np.array(q)[:,:1])*[[(hh[i]-100)/2,0]],mat=FR,tol=.6,least=(2,5))
 # weld beads round both ends
 for q,(p,h,T,r) in enumerate(((a+DIR*9,157,3327,115),(b-DIR*11,116,3323,62))):
  if lod<3:
   L=ring(h+5,41,8,3);g=Fr(p+A(0,0,T-h/2),(0,0,1),np.cross(DIR,(0,0,1)));P=g(L[:,0],L[:,1],0);w=0
   with part(f'weld{q}',0):along('w','iron',ring(9,7,.1,0),P[:-1],np.array([g.x*l[0]+g.y*l[1] for l in L[:-1]]),caps=False,mat=FR,tol=1.,least=(9,5))
 # cover strip below, five screws
 u=np.linspace(.1,.9,2);P0=a+(b-a)*.09;P1=a+(b-a)*.91;z=lambda s:3327-4*s-(157-41*s)
 X=unit(P1+A(0,0,z(.91))-P0-A(0,0,z(.09)));L=np.linalg.norm(P1+A(0,0,z(.91))-P0-A(0,0,z(.09)));g=Fr((P0+P1)/2+A(0,0,(z(.09)+z(.91))/2-.2),X,-np.cross((0,0,1),X))
 g=g if g.z[2]<0 else Fr(g.o,g.x,-g.y)
 with part('strip',3):plate('s','iron',rr(L,24,3,2),2.2,g,.5,mat=FR)
 with onto(FR):
  for i in range(5):screw(f'cover_screw{i}',g.at((i-2)*(L/2-22)/2,0,2.2),4.,2.6,'bolt')
def tube():
 with onto(FR):
  c=W.at(*TUB)
  p=[(0,3150),(58,3150),(61,3153),(61,3313),(59.8,3314.8),(61,3316.6),(61,3338),(57,3342),(0,3342)]
  with part('bearing'):turn('b','enamel',p,c,tol=.8)
  for s in(-1,1):
   for j,h in enumerate((3206,3287)):
    g=Fr(c.o+SIDE*s*55+A(0,0,h),(0,0,1),np.cross(SIDE*s,(0,0,1)))
    with part(f'hpad{j}{s}',1):turn('p','enamel',[(14,-2),(14,9),(13,10),(0,10)],g,tol=1.4)
    head(f'hbolt{j}{s}',g.at(0,0,10),13.,7.,'bolt')
  with part('tube'):turn('t','enamel',[(35.5,1846),(35.5,3152)],c,tol=1.,cap=True)
  with part('tube_ring',1):turn('r','zinc',[(35,3136),(43,3136),(43,3147),(42,3148),(35,3148)],c,tol=1.)
  with part('tube_end',3):turn('e','black',[(0,1836)]+[(31,1836),(35,1837.6),(36.6,1841),(36.6,1849),(35,1850)],c,tol=1.)
  for j in range(3):
   g=Fr(c.o+A(cos(-1.9),sin(-1.9),0)*35+A(0,0,3108-j*34),(0,0,1),np.cross((cos(-1.9),sin(-1.9),0),(0,0,1)));screw(f'tube_screw{j}',g,4.5,3.,'bolt')
  # lower joint
  p=[(35,1932),(49,1932),(52,1935),(52,1951),(50.6,1952.8),(52,1954.6),(52,2071.6),(50.6,2073.4),(52,2075.2),(52,2091),(49,2094),(35,2094)]
  with part('joint'):turn('j','enamel',p,c,tol=1.)
  X=Fr((TUB[0],TUB[1],CC[2]),(0,0,1),(0,-1,0));X=X if X.z[0]>0 else Fr(X.o,X.x,-X.y)
  with part('neck',3):turn('n','zinc',[(33,44),(33,60)],X,tol=.8)
  with part('spacer',1):turn('w','bolt',[(33,51.6),(46,51.6),(46,54.4),(33,54.4)],X,tol=1.4)
def drums():
 "Two dark drums on the tilt axis. X looks along +x from the tilt axis."
 X=Fr(CC,HB.y,HB.z);X=X if X.z[0]>0 else Fr(X.o,X.x,-X.y)
 with onto(HD):
  p=[(0,-652),(51,-652),(55,-648),(55,-641),(53.4,-638.8),(55,-636.6),(55,-560)]
  with part('drum0'):turn('d','black',p,X,32,tol=1.)
  p=[(55,560),(55,650),(53.6,652.4),(0,652.4)]
  with part('drum1'):turn('d','black',p,X,32,tol=1.)
  with part('knob',3):turn('k','black',[(53,652),(55.6,653.6),(55.6,674),(53.4,677.4),(47.6,678.4),(46.2,674)],X,tol=(.35,1.,2.,2.)[lod],shape=(lambda t,q:1-.022*(cos(18*t)>0)*(q>53.2)) if lod<1 else None,n=(72,24,12,8)[lod])
  with part('knob_cap',3):turn('f','cap',[(46.6,674),(46.6,676.2),(45.4,677),(28.4,677),(27.4,675.8),(24.6,677),(0,677)][0 if lod<1 else 0:] if lod<1 else [(46.6,674),(46.6,676.4),(45.4,677),(0,677)],X,32,tol=(.6,1.,2.,2.)[lod])
def shell():
 with onto(SH):
  c=lambda d:d # heights are along H (out of the back)
  side=[(556,-111.4),(590,-117.8),(597,-116.9),(598.9,-116.3),(600.4,-115.2),(628.2,-87.4),(629.5,-85.5),(630,-83.1),(630,-61.6),(628.4,-60),(628.4,-57.6),(630,-56),(630,79)]+[(630-22*(1-cos(a)),79+22*sin(a)) for a in np.linspace(0,pi/2,5)[1:]]
  pass # one outline for all levels
  an=np.linspace(0,2*pi,65)
  with part('shell'):_,c=sheet('s','enamel',np.array([HB(r*np.cos(an),r*np.sin(an),z) for r,z in side]),SH,(1.,1.4,1.4,1.4)[lod],'u',1.,(2,(33,33,17,13)[lod]),even=True)
  hs=[];vent=[]
  if lod<3:
   for k in range(8):
    a=radians(22.5+45*k);q=ring(50,6,2.9,(3,2,1,1)[lod]);vent.append(np.stack([395*cos(a)+q[:,0]*cos(a)-q[:,1]*sin(a),395*sin(a)+q[:,0]*sin(a)+q[:,1]*cos(a)],1))
  # flat back, taken from the shell's own last ring so both meet
  th=an[c][:-1];B=np.stack([side[-1][0]*np.cos(th),side[-1][0]*np.sin(th)],1);zb=side[-1][1]
  with part('back',face=HB.z):
   poly('b','back',HB(B[:,0],B[:,1],zb),B,[(HB(v[:-1,0],v[:-1,1],zb),v[:-1]) for v in vent],mat=SH)
  for i,v in enumerate(vent):
   with part(f'vent{i}',1,face=HB.z):
    w=inset(v,.35);sheet('w','dark',np.array([HB(v[:,0],v[:,1],zb),HB(w[:,0],w[:,1],zb-7)]),SH,.6,'u',.6,(2,(6,6,5,5)[lod]));_,cc=None,np.arange(len(v)-1);poly('e','dark',HB(w[cc,0],w[cc,1],zb-7),w[cc],mat=SH,dens=.5)
  if 1:
   for k,(r,an) in enumerate(LAMPS):
    a=radians(an);g=HB.at(r*cos(a),r*sin(a),zb)
    with part(f'dome{k}',3):turn('d','enamel',[(90,-1.),(88.6,17),(84.6,27),(72,33),(0,35.4)],g,32,tol=(1.,2.6,1.6,1.2)[lod])
  front(th)
def front(th):
 "Sunk round front with a hole behind every lamp ring."
 O=584.;I=(87.,85.,80.,74.)[lod]
 if 1:
  hole=[np.stack([r*cos(radians(-an))+64*np.cos(t),r*sin(radians(-an))+64*np.sin(t)],1) for r,an in LAMPS for t in [np.linspace(0,2*pi,(16,14,8,6)[lod],endpoint=False)]]
 tf=-th[::-1];o=np.stack([O*np.cos(tf),O*np.sin(tf)],1);ti=np.linspace(0,2*pi,(32,16,8,8)[lod],endpoint=False);i=np.stack([I*np.cos(ti),I*np.sin(ti)],1)
 h=lambda q:HF(q[:,0],q[:,1],dish(np.hypot(q[:,0],q[:,1])))
 # rings of extra points keep the slope smooth between the holes
 with part('front',face=HF.z):
  key=island('f',2*O,2*O,'panel','u',1.,HD);from mathutils import Vector
  from mathutils.geometry import delaunay_2d_cdt
  loops_=[o,i]+hole;pts=[];ed=[]
  for q in loops_:b=len(pts);pts+=[Vector(x) for x in q];ed+=[(b+j,b+(j+1)%len(q)) for j in range(len(q))]
  if lod<3:
   for r in(170,330,540):
    for t in np.arange(0,2*pi,2*pi/(12,12,6)[lod])+.13:
     x=A(r*cos(t),r*sin(t))
     if all(np.linalg.norm(x-q.mean(0))>88 for q in hole):pts.append(Vector(x))
  v,_,f,*_=delaunay_2d_cdt(pts,ed,[],0,1e-4);v=np.array([list(x) for x in v]);keep=[]
  for t in f:
   m=v[list(t)].mean(0);r=np.hypot(*m)
   if I*cos(pi/len(i))-.5<r<O and not any(np.linalg.norm(m-q.mean(0))<63.*cos(pi/len(q)) for q in hole) and not(r<I and inside(m,i)) and inside(m,o):keep.append(tuple(t))
  add(h(v),keep,v+O,key)
 with onto(HD):
  # middle collar round the grip
  with part('hub'):turn('h','panel',[(87.6,40),(87.6,51),(85.4,53),(66,53),(64,51),(62,43),(0,43)],HF,tol=1.2)
  if lod<3:
   for k in range(8):a=radians(22.5+45*k);screw(f'panel_screw{k}',HF.at(566*cos(a),566*sin(a),float(dish(566)),k*37),5.,3.4,'bolt')
  if lod<3: # black pierced plugs over the air holes of the front
   for k,(q,an) in enumerate(PLUGS):
    with part(f'plug{k}',2,share='plug0' if k else None):turn('p','mesh',[(16,-1),(16,1.8),(14.4,3.2),(0,3.6)],seat(q,an),16,tol=(1.,1.4,.8,1.)[lod])
  with part('grip',3):
   p=[(28,48.4),(28.2,49.4),(28.2,75),(27.2,76.4),(25.4,76.4),(24.6,75.4),(24.6,57),(17.2,57),(17,58),(17,145),(15.8,146.6),(13.6,146.6),(12.8,145.6),(12.8,112),(0,112)]
   turn('g' if lod<2 else 'k','grip',p if lod<2 else [(28,48.4),(28,76.4),(17,76.4),(17,146.6),(0,146.6)],HF,28,tol=(.5,1.,1.6,1.6)[lod])
  with part('grip_ring',1):turn('r','brass',[(28.8,42.6),(28.8,48),(28,48.8),(20,48.8)],HF,28,tol=.8)
  with part('grip_ball',1):
   b=Fr(HF(28.2*cos(.6),28.2*sin(.6),61),HF.z,-HF.x*sin(.6)+HF.y*cos(.6));b=b if b.z@(HF.x*cos(.6)+HF.y*sin(.6))>0 else Fr(b.o,b.x,-b.y)
   turn('b','zinc',[(5.6,-1.4),(5.6,.4),(4.8,.8),(4.2,.5)]+[(4.2*cos(a),.5+2.6*sin(a)) for a in np.linspace(.35,pi/2,4)],b,16,tol=(.15,.5,1.,1.)[lod])
inside=lambda p,L:sum(((a[1]>p[1])!=(b[1]>p[1])) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0] for a,b in zip(L,np.roll(L,-1,0)))%2==1
def lamps():
 for k in range(12):
  g=lampframe(k);w=WHICH[k]
  with onto(LA):
   with part(f'ring{w}{k}',3):
    p=[(70,-6.6),(70,2.6),(68.7,6.2),(65.6,8.6),(61.6,8.9),(57.6,7.1),(54.,2.6)]
    turn('r','cream' if w!='C' else 'cream_new',p,g,32,tol=(.8,1.8,1.4,.6)[lod])
   if lod<3:
    for j in range(2):
     a=radians(35+180*j+(k%3)*8)
     with part(f'clip{k}{j}',0):turn('c','black',[(6,4),(6,11.4),(0,11.4)],g.at(61*cos(a),61*sin(a),0),8,tol=(.5,.9,2.,2.)[lod],least=(8,6,5,4)[lod])
   if 1:
    with part(f'bowl{w}{k}',3,face=g.z):
     t=np.sin(np.linspace(0,pi/2,6));turn('b','mirror',[(54,-3.6)]+[(12+37*np.sqrt(1-u*u*.98),-6-56*u) for u in t],g,tol=(1.2,1.8,1.4,.8)[lod],least=8)
    with part(f'hold{w}{k}',1):turn('h','white',[(20,-60),(20,-42.6),(9,-42.6)],g,tol=(1.2,1.2,2.5,1.5)[lod],least=(8,8,6,4)[lod])
   if lod<3:
    with part(f'cap{w}{k}',0):turn('c','white',[(0,-19),(11,-19),(10.6,-11.6),(0,-11.6)],g,tol=(.8,1.,2.,1.5)[lod],least=(12,8,6,4)[lod])
    for j in range(3):
     a=20+120*j+60
     with part(f'legs{w}{k}{j}',0):plate('l','white',np.array([(11,-2.6),(46.8,-1.3),(46.8,1.3),(11,2.6),(11,-2.6)]),3.,g.at(0,0,-16.6,a),0,mat=LA)
    with part(f'bulb{w}{k}',0):turn('b','bulb',[(0,-22)]+[(6.6*sin(a),-28.6+6.6*cos(a)) for a in np.linspace(0,pi/2,3)[1:]]+[(6.6,-46)],g,tol=(.9,.9,2.,1.5)[lod],least=(8,8,5,4)[lod])
   pass # one outline for all levels
  if 1:
   with onto('Clear'):
    with part(f'lens{w}{k}',3,face=g.z):t=np.linspace(0,1,4);turn('l','lens',[(55*u,3.4+9*(1-u*u)) for u in t],g,tol=(1.,1.6,1.3,1.)[lod],least=8)
def rail():
 "Round silver hand rail in two halves; each ends inside the dark drums."
 R=669.;a0=np.degrees(49/R);n=33;o=np.array([(-39,-6.2),(-38.6,-3),(-22,1.4),(0,3.2),(22,1.4),(38.6,-3),(39,-6.2),(-39,-6.2)]);o=o
 for s in(1,-1):
  t=np.linspace(radians(a0)-.004,pi-radians(a0)+.004,97)*s;k_=np.clip((radians(24.3)-(pi-np.abs(t)))/radians(20),0,1);Q_=R-24*k_*k_*(3-2*k_);P=HB(Q_*np.cos(t),Q_*np.sin(t),0);sec=np.array(o)
  with part(f'rail{"u" if s>0 else "d"}'):along('r','silver',sec if s>0 else sec*[1,-1],P,HB.z,mat=HD,tol=(.7,1.,1.,1.)[lod],least=((33,25,15,11)[lod],4),caps=lod<2)
 for k in range(8):
  a=radians(22.5+45*k);u=A(cos(a),sin(a));g=Fr(HB(u[0]*628,u[1]*628,0),-HB.x*u[1]+HB.y*u[0],HB.z);g=g if g.z@(HB.x*u[0]+HB.y*u[1])>0 else Fr(g.o,-g.x,g.y) # c = outward
  if lod<3:
   u_=HB.x*u[0]+HB.y*u[1];t_=np.cross(u_,HB.z);F=Fr(HB(u[0]*628,u[1]*628,0),t_,u_);F=F if F.z@HB.z>0 else Fr(F.o,-F.x,F.y)
   L=rounded([(-13,-1.5),(13,-1.5),(29,35.4),(-29,35.4)],[.1,.1,.1,.1],1) if lod else rounded([(-13,-1.5),(13,-1.5),(29,35.4),(-29,35.4)],[1.6,1.6,1.6,1.6],1);L=np.asarray(L)
   with part(f'foot{k}',1):
    for e in(1,-1):
     E=F if e>0 else Fr(F.o,-F.x,F.y);m=lambda d:inset(L,d) if d else L
     if lod<1:h=[(m(0),0),(m(0),22.2),(m(.8),23),(m(3.4),23),(m(4.4),9)]
     elif lod<2:h=[(m(0),0),(m(0),23),(m(3.4),23),(m(4.4),9)]
     else:h=[(m(0),0),(m(0),23)]
     loops(f'{"w" if lod<2 else "y"}{e}','foot',h,E,mat=HD,tol=(.05,.3,.5,.8)[lod],corners=False);flat(f'f{e}','foot',E,h[-1][0][:-1],h[-1][1],mat=HD)
def small():
 # rating plate with two rivets, warning sticker, light dial with two fuses, cable
 zb=101.;a1,a2=radians(157.5),radians(202.5);PL=HB.at(525*cos(a1),525*sin(a1),zb,157.5+90);ST=HB.at(525*cos(a2),525*sin(a2),zb,202.5-90)
 with part('plate',1):plate('p','plate',rr(64,34,2.5,2),.9,PL.at(0,0,-.1),.2,mat=HD)
 with onto(HD):
  for i in(-1,1):rivet(f'plate_rivet{i}',PL.at(i*28.6,0,.8),1.9,1.1,'bolt')
 with part('sticker',1,face=HB.z):L=rounded([(-13,-11),(13,-11),(0,12)],[2.5,2.5,2.5],3);poly('s','sticker',ST.at(0,0,.12)(L[:-1,0],L[:-1,1],0),L[:-1],mat=HD)
 # dial on the slanted edge of the front, beside the far drum
 a=radians(-17);s=radians(45);u=HF.x*cos(a)+HF.y*sin(a);t=-HF.x*sin(a)+HF.y*cos(a);n_=unit(HF.z*sin(s)+u*cos(s)*1.);g=Fr(HF.o+u*614.4+HF.z*101.2,t,np.cross(n_,t));
 with part('scale',1):plate('s','scale',rr(62,34,2,2),1.4,g.at(0,0,-.5),.3,mat=HD)
 with onto(HD):
  with part('dial',1):turn('d','knobw',[(8.6,.8),(8.6,2.4),(8,3),(7.4,13),(6.4,14.2),(0,14.2)],g.at(0,0,0),tol=.5,shape=(lambda t,q:1-.05*(cos(9*t)>.55)*(5<q<8.2)) if lod<1 else None,n=(36,16,10,8)[lod])
  for i in(0,1): # push fuses: small dark squares beside the plate
   b_=a+(46+17*i)/614.4;u2=HF.x*cos(b_)+HF.y*sin(b_);t2=-HF.x*sin(b_)+HF.y*cos(b_);n2=unit(HF.z*sin(s)+u2*cos(s));w_=Fr(HF.o+u2*614.4+HF.z*101.2,t2,np.cross(n2,t2))
   with part(f'fuse{i}',1):plate('f','black',rr(12,12,2,2),5.4,w_.at(0,0,-.8),.9)
 # cable: grommet in the joint, slack loop, clip and grommet on the back
 d=unit(A(.55,.83,0));p=A(TUB[0],TUB[1],2262)+d*35;q=HB(-505,95,zb);z=HB.z
 u=np.linspace(0,1,17)[:,None];G=(1-u)**3*p+3*u*(1-u)**2*(p+d*95+A(0,0,30))+3*u*u*(1-u)*(q+z*130-A(20,0,0))+u**3*(q-z*2)
 if 1:
  with part('cable',3):along('c','cable',ring(8,8,3.95,3),G,frames(G,(0,0,1)),caps=False,mat=HD,tol=.7,least=(6,4))
 with onto(HD):
  for i,(o,w) in enumerate(((p-d*1.2,d),(q,z))):
   g=Fr(o,np.cross(w,(1,.1,0)),(0,0,1));g=Fr(o,g.x,np.cross(w,g.x))
   with part(f'grommet{i}',1):turn('g','black',[(9.5,-3),(9.5,2.4),(8,4),(5.4,4.4),(3.9,3)],g,tol=.8)
def model():
 column();arm();tube();drums();shell();lamps();rail()
 small()

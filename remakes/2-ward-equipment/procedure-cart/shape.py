"""Ward procedure cart. Millimetres, origin on the floor under the middle, drawers look to -y, z up.
Not in SR2: size and place come from our ward detail pass (526 x 594 x 978); parts follow the photographed Harloff Value Line cart."""
exec(compile((K/'steel_file.py').read_text(encoding='utf8'),'steel_file.py','exec'))
@contextmanager
def onto(m):
 "These parts go on this texture sheet."
 global M0
 a,M0=M0,m;yield;M0=a
def _on(f):
 "Builders use the sheet that is current when they are called."
 def g(*a,**k):k.setdefault('mat',M0);return f(*a,**k)
 return g
along,plate=_on(along),_on(plate)
def pol(*a,**k):k.setdefault('mat',M0);return poly(*a,**k)
EN='enamel';SA='satin';ZN='zinc'
CX,Y0,Y1,Z0,Z1=243.,-270.,270.,151.,866. # case
FY=-272.;OPEN=60. # drawer faces; how far the second one stands open
DR=((1,721.,813.),(2,600.,718.),(3,447.,597.),(4,154.,444.))
front=lambda x,z,y=FY:Fr((x,y,z),(1,0,0),(0,0,1))
def flat(name,kind,L,c,z,dens=1.):q=L[c[:-1]];pol(name,kind,W(q[:,0],q[:,1],z),q,dens=dens)
def case():
 a=[(221,-256),(221,-270),(240,-270)]+([(242.1,-269.1)])+[(243,-267),(243,270),(-243,270),(-243,-267)]+([(-242.1,-269.1)])+[(-240,-270),(-221,-270),(-221,-256)]
 a=np.array(a,float);P=np.array([np.c_[a,np.full(len(a),z)] for z in(Z0,Z1+2)]);n=len(a)
 with part('case',orient=False):sheet('s',EN,P,M0,.05,'v',1.,(2,6),split=[int(np.argmin(np.hypot(*(a-q).T))) for q in((221,-270),(243,-267),(243,270),(-243,270),(-243,-267),(-221,-270))])
 with part('strip'):plate('s',EN,box(442,52),1.2,front(0,840,-268.8),0)
 b=np.array([(-221,-259),(-221,-60),(221,-60),(221,-259)],float)
 with part('cavity',3,orient=False):sheet('s','inside',np.array([np.c_[b,np.full(4,z)] for z in(Z0,Z1)]),M0,.05,'v',.35,(2,4))
 with part('drawer_over',3):
  if 1:plate('p','inside',box(441.4,202),1.2,W.at(0,-160,725),0,dens=.35)
 if lod<3:
  with part('back_sheet',1):plate('b',EN,rr(464,692,5,2),1.4,Fr((0,Y1,508.5),(-1,0,0),(0,0,1)),.5)
 for i,(x,z) in enumerate([(x,z) for x in(-215,215) for z in(-330,-110,110,330)]+[(0,-334),(0,334)]):screw(f'back_screw{i}',Fr((x,Y1+1.4,508.5+z),(-1,0,0),(0,0,1)).at(turn=(i*47)%90),4.,2.)
 for s in(-1,1):
  for i,(y,z) in enumerate([(y,z) for y in(-205,215) for z in(205,480,818)]):
   with part(f'plug{s}{i}',0,share='plug-10' if (s,i)!=(-1,0) else None):turn('p',EN,[(6.6,-.3),(6.6,.7),(5.2,1.5),(0,2.)],Fr((s*CX,y,z),(0,s,0),(0,0,1)),16,tol=.6)
def base():
 n=5;L=rr(506,560,14,n)
 with part('pan',face=None):
  c=loops('rim',EN,[(inset(L,-d) if d else L,z) for d,z in((0,128),(1.6,129.),(2,131),(2,150),(1.2,152),(0,152.6),(0,151))][::-1],W,tol=.9,corners=False,keep=None if lod<1 else (0,1,3,4,6),least=(3,6),dens=1.)
  flat('top',EN,L,c,151.,.6);flat('low','under',L,c,128.,1.)
 for i,y in enumerate((-95,95)): # stiffeners across the bottom
  with part(f'hat{i}',1):along('h','under',[(-34,0),(-34,-1.4),(-20,-1.4),(-16,-13),(16,-13),(20,-1.4),(34,-1.4),(34,0),(-34,0)],[(-245,y,128.2),(245,y,128.2)],(0,1,0),dens=1.)
 for i,(a,b) in enumerate(((1,-1),(-1,-1),(-1,1),(1,1))): # grey vinyl sleeve round each corner, two screws in each leg
  X,Y,r=253.2,280.2,12.;t=np.linspace(0,pi/2,5);P=[(X,Y-62.7),(X,Y-r)]+[(X-r+r*cos(q),Y-r+r*sin(q)) for q in t[1:-1]]+[(X-r,Y),(X-62.7,Y)];P=np.array([(a*x,b*y,139.8) for x,y in P]);R=[(a,0,0)]*2+[(a*cos(q),b*sin(q),0) for q in t[1:-1]]+[(0,b,0)]*2
  with part(f'bumper{i}'):along('b','bumper',rr(19.6,27.2,8.4,(3,2,1,1)[lod]),P,np.array(R,float),tol=(.5,1.,1.6,2.)[lod],least=((6,9),(5,8),(4,6),(3,4))[lod],dens=1.1)
  for k in(0,1): # sunk black screws, two in each leg
   screw(f'bumper_screw{i}{k}',Fr((a*263.05,b*(Y-(17.5,51)[k]),139.8),(0,a,0),(0,0,1)).at(turn=25+40*k),3.4,1.2,'black');screw(f'bumper_screw{i}{k+2}',Fr((a*(X-(17.5,51)[k]),b*290.05,139.8),(-b,0,0),(0,0,1)).at(turn=10+50*k),3.4,1.2,'black')
def drawers():
 for j,a,b in DR:
  o=OPEN if j==2 else 0;f=front(0,(a+b)/2,FY-o)
  with part(f'front{j}'):plate('f',EN,rr(438,b-a,2.2,3),14,f.at(0,0,-14),1.5,tol=.4) if j==2 else slab('f',EN,438,b-a,2.2,1.5,14,f)
  if j==2:
   y=FY-o+14
   with part('inner_front',3):plate('p',EN,box(416,88),1.2,Fr((0,y,650),(-1,0,0),(0,0,1)),0,dens=.8)
   for s in(-1,1):
    with part(f'box_side{s}',3):plate('p',EN,box(200,88),1.2,Fr((s*208,y+100,650),(0,-s,0),(0,0,1)),0,dens=.6)
   with part('box_floor',3):plate('p',EN,box(416 if lod<3 else 444,200),1.2,W.at(0,y+100,606),0,dens=.6)
   with part('box_back',1):plate('p',EN,box(416,88),1.2,Fr((0,y+200,650),(1,0,0),(0,0,1)),0,dens=.5)
   if lod<3:
    with part('liner',0):plate('p','liner',box(404,192),.4,W.at(0,y+100,607.2),0,dens=.6)
   for s in(-1,1): # ball slides: the outer rail stays, the inner one comes with the drawer
    o_=[(0,-12.5),(1.2,-15),(5,-15.9),(6.3,-17),(8.4,-17.65),(10.6,-16.9),(11.7,-15.6),(10.8,-15),(9.9,-16),(8.4,-16.4),(7,-16),(5.6,-14.8),(2,-14),(1.3,-12.2)];o_=o_+[(p,-q) for p,q in o_[::-1]];o_=o_+o_[:1]
    i_=[(12.7,-11.2),(11.7,-12.3),(10.6,-12.3),(8.5,-11.3),(6.9,-12.2),(6.1,-11.3),(8.5,-10.1),(10.6,-11.1),(11.4,-10.8)];i_=i_+[(p,-q) for p,q in i_[::-1]];i_=i_+i_[:1];i_=[(p,q*(1.29 if lod else 1.)) for p,q in i_]
    with part(f'slide_out{s}',1):along('s',ZN,o_ if lod<1 else [(0,-17.65),(10.4,-17.65),(10.4,-15),(1.2,-15.6),(1.2,15.6),(10.4,15),(10.4,17.65),(0,17.65),(0,-17.65)],[(s*220.7,-262,646),(s*220.7,-90,646)],(-s,0,0),tol=.3,dens=.9)
    with part(f'slide_in{s}',1):along('s',ZN,i_,[(s*220.7,y-4,646),(s*220.7,y+190,646)],(-s,0,0),tol=.3,dens=1.)
    with part(f'stop{s}',0):plate('p','black',rr(9,24,1.5,1),6,Fr((s*214.6,-90,646),(1,0,0),(0,0,1)),1.)
    for i in range(2):screw(f'slide_screw{s}{i}',Fr((s*206.8,y+8+30*i,646),(0,s*-1.,0),(0,0,1)),3.,1.)
   for i in(-1,1):screw(f'pull_screw{i}',Fr((i*50,y+1.2,664),(-1,0,0),(0,0,1)).at(turn=20*i),3.5,2.2)
  h=(b-a)/2;g=f.at(0,0 if j<4 else 78,0) if j!=2 else f.at(0,5,0)
  with part(f'pull{j}',3,share='pull1' if j>1 else None): # bow of flat steel strap
   t=np.linspace(-1,1,17);P=np.array([g(60*u,0,26.5*(1-abs(u)**2.3)-.6) for u in t]);along('p',SA,rr(14.5,2.2,.8,1),P,g.y,tol=(.5,.9,1.2,2.)[lod],least=((9,5),(7,4),(5,4),(4,4))[lod],dens=1.3)
  if 1:
   l=120 if j==3 else 90;k=f.at(-206+l/2,(0 if j<4 else 78)+(5 if j==2 else 0),.05)
   with part(f'card{j}',3,face=k.z):q=box(l,18)[:-1];pol('c_top',f'card{j}',k(q[:,0],q[:,1],.3),q,dens=2.)
TZ=886. # bottom of the top tray
def tray_top():
 L=rr(503,562,13,6)
 with part('tray',face=None):
  q=[(13,TZ),(10.4,TZ+1.2),(8.6,TZ+4),(7.6,894.2),(5.6,896),(2,896),(0,894),(0,868),(2,866),(14,866)]
  c=loops('rim','trayc',[(inset(L,d) if d else L,z) for d,z in q],W,tol=1.,corners=False,least=(3,6),keep=(None,(0,2,3,4,5,6,7,8,9),(0,3,5,6,7,9),(0,3,5,7,9))[lod],dens=1.1)
  flat('floor','trayc',inset(L,q[0][0]),c,q[0][1]);flat('low','trayc',inset(L,q[-1][0]),c,866.,.4)
def rail():
 "Tube round three sides, open in front with black plugs, on four flat posts screwed to the case sides."
 h=948.;X,Yf,Yb=257.,-280.,270.;n=7;C=[(-X,Yf,h),(-X,Yb,h),(X,Yb,h),(X,Yf,h)];Q=[np.array(C[0],float)]
 for a,b,c in zip(C[:-2],C[1:-1],C[2:]):
  a,b,c=(np.array(q,float) for q in(a,b,c));r=40.;u,v=unit(a-b),unit(c-b);o=b+(u+v)*r;Q+=[o-r*(v*cos(t)+u*sin(t)) for t in np.linspace(0,pi/2,n+1)]
 Q=np.vstack([Q,[C[-1]]])
 with part('rail'):along('t',SA,ring(16,16,7.99,4),Q,(0,0,1),tol=(.5,.9,1.1,1.4)[lod],least=(6,(12,8,6,5)[lod]),dens=1.2)
 for s in(-1,1):
  with part(f'rail_plug{s}',1,share='rail_plug-1' if s>0 else None):turn('p','black',[(7.9,-.2),(8.1,.2),(8.1,1.6),(7.2,2.4),(0,2.6)],Fr((s*X,Yf,h),(1,0,0),(0,0,1)),20,tol=.6)
  for i,y in enumerate((-205,205)):
   with part(f'post{s}{i}',3):along('p',SA,rr(32,3,1.,1),np.array([(s*(CX+1.6),y,845),(s*(CX+1.6),y,855),(s*(X+.2),y,866.5),(s*(X+.2),y,h-7.3)]),(0,1,0),tol=.5,least=(4,4),dens=1.2)
   with part(f'post_foot{s}{i}',1):q=[(16*sin(t),-16*cos(t)) for t in np.linspace(-pi/2,pi/2,9)];plate('f',SA,np.array(q+[(16,1.5),(-16,1.5),q[0]]),3.,Fr((s*(CX+.1),y,844),(0,s,0),(0,0,1)),.6,tol=.4)
   screw(f'post_screw{s}{i}',Fr((s*(CX+3.1),y,844),(0,s,0),(0,0,1)).at(turn=37*i+20*s),4.2,2.4,'satin')
def side_handle():
 z=792.;P=np.array([(CX+1,-165,z),(CX+45,-165,z),(CX+45,165,z),(CX+1,165,z)],float);n=6;Q=[P[0]]
 for a,b,c in zip(P,P[1:],P[2:]):r=26.;u,v=unit(a-b),unit(c-b);o=b+(u+v)*r;Q+=[o-r*(v*cos(t)+u*sin(t)) for t in np.linspace(0,pi/2,n+1)]
 with part('side_handle'):along('t',SA,ring(20,20,9.99,4),np.vstack([Q,P[-1:]]),(0,0,1),caps=False,tol=(.5,1.,1.2,1.)[lod],least=(5,(12,8,6,6)[lod]),dens=1.2)
 with part('grip',3): # moulded sleeve with finger waves
  L=[(10.02,0),(12.6,0),(14.6,1.4)]+[(15.6+1.1*cos(2*pi*(q-6)/26.),q) for q in np.arange(6,201,6.5)]+[(14.6,205.6),(12.6,207),(10.02,207)]
  turn('g','gripc',L if lod<2 else [(10.02,0),(14.6,1.4),(16.2,6),(16.2,201),(14.6,205.6),(10.02,207)],Fr((CX+45,-103.5,z),(0,0,1),(1,0,0)),(20,14,10,6)[lod],tol=(.35,.7,1.,1.5)[lod],dens=1.2)
 for s in(-1,1):
  f=Fr((CX,s*165,z),(0,1,0),(0,0,1))
  with part(f'handle_flange{s}',1):turn('f',SA,[(22.5,-.1),(22.5,2.),(21.4,3.),(12,3.4),(10.2,5.4)],f,28,tol=.8)
  for i in(-1,1):screw(f'handle_screw{s}{i}',f.at(0,i*16.4,3.,30*s+50*i),3.6,1.8,'satin')
def lock_key():
 f=front(196,841,-270)
 if lod<3:lock('lock',f,11.,5.4)
 pass # one outline for all levels
 if lod<3:
  k=f.at(0,0,2.9,4);K1=[(-3.1,-3),(-3.1,6),(-5.4,6),(-5.4,9.4)]+[(11.6*sin(t),20.5-11.6*cos(t)) for t in np.radians((-28,-54,-80,-106,-132,-156,-180,-204,-228,-254,-280,-306,-332))]+[(5.4,9.4),(5.4,6),(3.1,6),(3.1,-3),(-3.1,-3)];K1=np.array(K1,float)[::-1]
  with part('key',1):plate('k','brass',K1,2.,Fr(k(1.,0,0),k.y,k.z),.3,holes=[circle(2.8,0,27.4,14)[::-1]],dens=1.4,tol=.7)
  c=k(0,0,27.4);d_=np.array([cos(radians(30)),-sin(radians(30)),0]);w_=c+d_*0-np.array([0,0,11.1]) # the ring hangs in the hole of the first key and crosses it; both plates below hang across the wire
  hang=lambda off,hole,drop,t:Fr(w_+d_*off-np.array([0,0,(81-off*off)**.5+drop+hole])-np.array([.5,-.866,0])*t/2,(.866,.5,0),(0,0,1))
  q_=hang(-2.6,17,2.1,2.) # spare key
  K2=np.array([(-3.2,-30),(-1.2,-32.4),(1.6,-31.4),(3.2,-28.4),(2.,-26),(3.2,-23),(1.4,-20),(3.2,-17),(2.2,-13.6),(4.,-10.6),(4.,-4),(5.4,-4),(5.4,-1)]+[(11.6*sin(t),10-11.6*cos(t)) for t in np.radians((28,54,80,106,132,156,180,204,228,254,280,306,332))]+[(-5.4,-1),(-5.4,-4),(-3.2,-4),(-3.2,-30)],float)
  with part('key2',1):plate('k','brass',K2,2.,Fr(q_(0,0,0),q_.x,q_.y),.3,holes=[circle(2.8,0,17,14)[::-1]],dens=1.4,tol=.6)
  # a wire ring through both bows carries the tag
  with part('ring',1):along('r',ZN,ring(1.4,1.4,.69,1),np.array([w_+d_*9*sin(t)+np.array([0,0,9*cos(t)]) for t in np.linspace(0,2*pi,17)]),np.array([(d_[1],-d_[0],0)]*17),caps=False,tol=.25,least=(8,4))
  with part('key_tag',2):plate('t','keytag',rounded([(-9,-17),(9,-17),(9,12),(4,17),(-4,17),(-9,12)],[1,1,2,2,2,2],1),.8,hang(2.6,13.4,1.3,.8),0,holes=[circle(2.,0,13.4,10)[::-1]],dens=2.,tol=.15 if lod<1 else .6)
def plates():
 f=front(0,840,-270)
 with part('name',3):plate('n','name',rr(58,20,2,2),.8,f,.2,dens=2.2)
 if lod<3:
  for s in(-1,1):rivet(f'name_rivet{s}',f.at(s*26,0,.8),1.3,.8,'satin')
  g=Fr((-150,Y1+1.45,800),(-1,0,0),(0,0,1))
  with part('asset',1,face=g.z):q=rr(50,20,2,1)[:-1];pol('a_top','asset',g(q[:,0],q[:,1],.3),q,dens=2.2)
def caster(n,x,y,turned,brake):
 "Swivel caster to the maker's drawing (Tente 3477 100P62): plate 105 x 80, wheel 100 x 34, 41 behind the stem, 128 high, brake pedal 121 from the stem."
 f=W.at(x,y,0,turned);g=W.at(x,y);T=41.;H=22.6;wx=Fr(f(-T,0,50),-f.x,(0,0,1)) # wheel trails behind the stem
 with part(f'cplate{n}',3):plate('p',ZN,rounded([(-52.5,-40),(52.5,-40),(47.5,0),(52.5,40),(-52.5,40),(-47.5,0)],[9,9,40,9,9,40],2),2.8,g.at(0,0,125.2),.4,tol=1.)
 for i,(u,v) in enumerate(((-39.2,-30),(39.2,-30),(39.2,30),(-39.2,30))):bolt(f'cbolt{n}{i}',Fr(g(u,v,125.3),g.x,-g.y),13,5,False,ZN,0)
 with part(f'race{n}',3):turn('r',ZN,[(20,113),(36.6,113),(38.8,115.4),(38.8,121.6),(36.6,123.4),(31.5,125.6)],f,32,tol=(.6,.8,1.,1.)[lod])
 a=np.radians(np.linspace(103,0,10));w=[(-30,H),(-25,H+1.7),(-18,29.6)]+[(37.2*cos(q),37.2*sin(q)) for q in a];w=w+[(p,-q) for p,q in w[-2::-1]] # the pressing runs from one cheek round the front to the other
 lo=lambda p:max(41.4,106.6-(37.2-p)*.99-5*sin(pi*min(1,(37.2-p)/64.7)));U=np.array([(p,q) for p,q in w]);d=np.gradient(U,axis=0);N=np.c_[d[:,1],-d[:,0]];N/=np.linalg.norm(N,axis=1)[:,None];N*=np.sign((N*(U-np.array([-10.,0]))).sum(1))[:,None];V=U-2.4*N
 col=lambda A,zz:np.array([f(p,q,z) for (p,q),z in zip(A,zz)]);zl=[lo(p) for p,_ in w];zh=[112.6]*len(w)
 sl=np.r_[0,np.linalg.norm(np.diff(U,axis=0),axis=1).cumsum()];lw,hi=np.array(zl),np.array(zh);F=np.array([np.c_[sl,q] for q in(lw,hi,hi+2.4,2*hi+2.4-lw,2*hi+4.8-lw)]) # texture lies flat along the bend
 with part(f'fork{n}',3,share='fork0'):sheet('w',ZN,np.array([col(U,zl),col(U,zh),col(V,zh),col(V,zl),col(U,zl)]),M0,(.5,.9,1.3,2.)[lod],'u',1.1,(5,(9,7,6,5)[lod]),flat=F)
 arm=[(-51.6,82.4),(-54.6,86.),(-60.5,88.4),(-78,90.4),(-92,92.4),(-100,97),(-100,103),(-88,107.2),(-74,110.4),(-60,112.2)] if brake else [(-50.4,99),(-47.4,108),(-42,112.6)]
 L=[(-27.5,44.4),(-27.5,112.6)]+arm[::-1]+[(-50.4,76),(-50.4,47),(-48.8,42.6),(-45.4,39.4),(-41,38.5),(-36,39.2),(-31.4,41.3)] # cheek with the axle boss, and the long arm of the braked ones
 for s in(-1,1):
  c=np.array(L+[L[0]],float);c=c if (c[:-1,0]*c[1:,1]-c[1:,0]*c[:-1,1]).sum()>0 else c[::-1]
  with part(f'cheek{n}{s}',3,share=f'cheek{0 if brake else 2}{s}'):plate('c',ZN,c,2.4,Fr(f(0,s*(H-1.2)+1.2,0),f.x,(0,0,1)),.4,tol=.6)
  if lod<3:h=Fr(f(-T,s*H,50),f.x*s*-1.,(0,0,1));bolt(f"axle{n}{s}",h,13,5,True,ZN,0)
  if brake:rivet(f'pin{n}{s}',Fr(f(-49,s*H,98.3),f.x*s*-1.,(0,0,1)),2.6,1.2,ZN)
 K_=w[:-1][3:] if 0 else w;q=np.array([(-46 if not brake else -56,H)]+K_+[(-46 if not brake else -56,-H)]);q=np.vstack([q,q[:1]]);q=q if (q[:-1,0]*q[1:,1]-q[1:,0]*q[:-1,1]).sum()>0 else q[::-1]
 with part(f'bridge{n}',3,share='bridge0' if brake else 'bridge2'):plate('b',ZN,q,2.2,f.at(0,0,111.4),.7,tol=.8)
 with part(f'wheel{n}'): # dark tread on a paler tyre, flat disc in a groove, bearing boss
  h_=[(0,20.2),(8.6,20.2),(8.6,14.2),(31.4,13.2),(32.4,11.2),(34,11.2),(35,15.8),(44.6,16.6),(48.2,14.6),(50,9.6)];turn('w','tread',[(r,-z) for r,z in h_]+h_[::-1],wx,32,least=8,tol=(.6,2.,1.3,2.6)[lod],dens=1.2)
 if brake: # curved cover of the arm, slot with the locking lever and its red mark, black pedal
  tp=lambda p:np.interp(p,(-100,-88,-74,-60,-52),(103.6,107.8,111.,112.8,113.4))
  with part(f'cover{n}',3,share='cover0'):along('c',ZN,rr(2*H,2.2,.7,1),np.array([f(p,0,tp(p)-1.) for p in(-99,-88,-74,-60,-52)]),f.y,tol=.6,least=(3,4),dens=1.1)
  with part(f'brake{n}',2):
   P=[(-94,99.6),(-102,98.8),(-107,99.8),(-114.5,103),(-121,106.8)] if brake>1 else [(-94,99.),(-102,96.6),(-107,96.8),(-114.5,99.4),(-121,102.8)];along('b','black',rr(41,3.6,1.5,1),np.array([f(p,0,z) for p,z in P]),f.y,tol=.6,least=(4,4),dens=1.2)
  if lod<3:
   v=unit(np.array([14.,0,3.2]));fr=lambda p,l=0.:Fr(f(p,0,tp(p)+l),f.x*v[0]+np.array([0,0,v[2]]),f.y)
   with part(f'slot{n}',1):plate('s','black',rr(33,21,2,1),.7,fr(-79.5,-.1),.2)
   with part(f'lever{n}',1):plate('l','black',rounded([(-13.5,-2),(13.5,-2),(13.5,3.4),(8,7.6),(-8,7.6),(-13.5,3.4)],[.6,.6,2,3,3,2],1),6.,Fr(f(-71,0,tp(-68)+1.2),f.y,(0,0,1)),1.2,tol=.6)
   g_=fr(-84,1.25)
   with part(f'mark{n}',1,face=g_.z):q=rr(9,12,.6,1)[:-1];pol('m','red' if brake>1 else 'green',g_(q[:,0],q[:,1],0),q)
   for i in range(3):
    a_,b_=np.array(P[-1]),np.array(P[-3]);e=a_+(b_-a_)*(.16+.26*i);k=unit(a_-b_)
    with part(f'rib{n}{i}',0,share=f'rib{n}0' if i else None):plate('r','black',rr(2.6,33,1.,1),1.2,Fr(f(e[0],0,e[1]+1.7),f.x*k[0]+np.array([0,0,1.])*k[1],f.y),.4,tol=.5)
def things():
 "Steel emesis basin 9.4 x 4.8 in, box of gauze packs, roll of cloth tape 1 in x 10 yd, letter clipboard with low clip, pen."
 def bean(d): # an even band bent round a circle, its ends broad and round as in the photo
  R=135.6;a=radians(29.9);h=52.-d;m=np.linspace(-a,a,13)[1:-1];e=np.linspace(-pi/2,pi/2,13);o=[]
  o+=[((R+h)*sin(q),(R+h)*cos(q)) for q in m]
  o+=[(R*sin(a)+h*(-sin(q)*sin(a)+cos(q)*cos(a)),R*cos(a)+h*(-sin(q)*cos(a)-cos(q)*sin(a))) for q in e]
  o+=[((R-h)*sin(q),(R-h)*cos(q)) for q in m[::-1]]
  o+=[(-R*sin(a)-h*(sin(q)*sin(a)+cos(q)*cos(a)),R*cos(a)+h*(sin(q)*cos(a)-cos(q)*sin(a))) for q in e]
  o=np.array(o[::-1]);o[:,1]-=125;return np.vstack([o,o[:1]])
 L=bean(0);f=W.at(-58,158,TZ+.1,-4)
 with part('dish',3,face=None): # rolled lip, wall sloping in to a smaller floor
  q=[(29,1.4),(24.4,2.8),(21.6,8),(11.4,43.2),(8.6,47.6),(5.2,49.4),(1.8,49.2),(.1,47.2),(.6,45.2),(2.6,44.4),(6.8,43.2),(19.4,7),(23.8,1.4),(28,0)]
  c=loops('d','dishsteel',[(bean(d),z) for d,z in q],f,tol=(.6,1.,1.,1.4)[lod],corners=False,least=(4,(24,16,12,8)[lod]),dens=1.1,keep=(None,(0,2,3,5,7,9,11,13),(0,3,5,7,11,13),(0,3,6,13))[lod])
  for nm,z,d in(('in',1.4,29),('out',0,28)):p_=bean(d)[c[:-1]];pol(nm,'dishsteel',f(p_[:,0],p_[:,1],z),p_,dens=1. if z else .4)
 g=W.at(140,72,TZ+.1,14);w,d,h=122.,78.,97. # open box, the packs stand in it and look out
 B=box(w,d);I=inset(B,.9)
 with part('carton',3,orient=False):loops('w','carton',[(B,0),(B,h),(I,h),(I,18)],g,tol=.1,corners=False,least=(4,4),dens=1.6);q=I[:-1];pol('g','carton2',g(q[:,0],q[:,1],18),q,dens=.4);q=B[:-1];pol('b','carton2',g(q[:,0],q[:,1],0),q,dens=.4)
 N_=11
 for i in range(N_):
  u=i/max(1,N_-1);y=-36.2+u*54;a=radians(1+13*u);o=g(0,y,18.05+abs(sin(i*2.4))*.7) # leaning back, the last ones most
  with part(f'pack_{i}',3,share='pack_0' if i in(3,6,9) else 'pack_1' if i in(4,7,10) else 'pack_2' if i in(5,8) else None):plate('p','pack2',box(118-(i%3),119),2.6,Fr(o+np.array(g.y)*sin(a)*59.5+np.array([0,0,cos(a)*59.5]),np.array(g.x),np.array(g.y)*sin(a)+np.array([0,0,cos(a)])),0,dens=1.5 if i<1 else 1.)
 b=W.at(-100,-94,TZ+.1,4) # letter clipboard with the round sheet
 with part('board',3):plate('b','board',rr(228.6,317.5,14,3),3.2,b,.5,dens=.9)
 with part('sheet',3,face=b.z):q=box(208,277)[:-1];pol('s_top','form',b.at(1,-13,3.5,-.8)(q[:,0],q[:,1],0),q,dens=1.6)
 e=b.at(0,140,3.2) # low clip: base with rolled back edge, sprung wire jaw with rubber corners
 with part('clip',3):along('c','chrome',[(-13,0),(9.4,0),(11.6,1.2),(12.6,3.6),(11.6,6.2),(9.2,7.4),(6.8,6.4),(6,4.4),(7,4.2),(8,5.8),(9.4,6.3),(10.9,5.5),(11.6,3.6),(10.8,1.9),(9,1.),(-13,1.),(-13,0)],[e(-51,0,.4),e(51,0,.4)],np.array(e.y),tol=.3 if lod<1 else .8,least=(2,(12,8,6,4)[lod]),dens=1.6)
 ax=np.array(b.y)*.994-np.array(b.x)*.11;p=Fr(b(74,-76,8.5),(0,0,1),np.cross((0,0,1),ax)) if 0 else Fr(b(74,-76,8.5),(0,0,1),np.cross(ax,(0,0,1)));tip=lambda l:b(74,-76,8.5)+ax*l
 with part('pen',3):turn('p','pen',[(0,0),(.5,.3),(.55,2.4),(1.,2.6),(2.4,8.6),(4.1,24),(4.6,34),(4.6,117),(0,117)],p,16,tol=.4,dens=1.3)
 if lod>2:return
 t=W.at(172,-96,TZ+.1)
 with part('tape_roll',0):turn('t','tapec',[(14,0),(14.6,.0),(28.8,.0),(29.5,.7),(29.5,24.7),(28.8,25.4),(14.6,25.4),(14,25.4),(14,0)],t,48,tol=.4,dens=1.8)
 with part('tape_core',0):turn('t','core',[(12.6,.4),(14.2,.4),(14.2,25.),(12.6,25.),(12.6,.4)],t,24,tol=.5,dens=.9)
 a=np.linspace(-.5,0,4);P=[t(29.8*cos(v),29.8*sin(v),12.7) for v in a]+[t(29.9,7,12.7),t(31,15,12.7),t(34,22,12.7)]
 with part('tape_end',0):along('t','tapec',box(24.6,.4),np.array(P),(0,0,1),tol=.2,least=(5,4))
 wv=[(-52.5,7,5),(-53,2,5.4),(-53,-11,3.8),(-50,-15,2.4),(-38,-16.4,1.8),(-14,-17.6,1.9),(0,-15.6,2.),(14,-17.6,1.9),(38,-16.4,1.8),(50,-15,2.4),(53,-11,3.8),(53,2,5.4),(52.5,7,5)]
 with part('jaw',1):along('w','chrome',ring(2.4,2.4,1.19,2),np.array([e(*q) for q in wv]),(0,0,1),tol=.3,least=(7,5),dens=1.4)
 with part('jaw_b',0):along('w','chrome',ring(2.2,2.2,1.09,2),np.array([e(q[0],q[1]-2.3,q[2]-.3) for q in wv if q[1]<-14]),(0,0,1),tol=.3,least=(6,5),dens=1.4) # the wire runs double along the front
 for s in(-1,1):
  with part(f'jaw_end{s}',1,share='jaw_end-1' if s>0 else None):plate('j','black',np.array([(-3.4,-6),(5.4,-6),(5.4,8),(1.,8),(1.,-1.),(-3.4,-1.),(-3.4,-6)],float) if s>0 else np.array([(3.4,-1.),(-1.,-1.),(-1.,8),(-5.4,8),(-5.4,-6),(3.4,-6),(3.4,-1.)],float),5.,e.at(s*50.6,-12.6,.5),.6,tol=.4)
  with part(f'clip_rivet{s}',0,share='clip_rivet-1' if s>0 else None):turn('r','chrome',[(6.2,.8),(6.2,1.5),(5.2,2.3),(3.6,2.5),(3.,1.9),(2.6,3.),(1.7,3.5),(.9,3.5),(.7,2.6),(0,2.6)],e.at(s*37,-3.4,0),20,tol=.5,dens=1.6)
 with part('pen_top',0):turn('t','black',[(4.2,116.6),(4.5,117),(4.5,128),(3.9,130.4),(3.4,131),(0,131)],p,12,tol=.4)
 with part('pen_clip',0):along('c','black',rr(4.6,1.5,.5,1),np.array([tip(l)+np.array([0,0,z]) for l,z in((129.6,2.),(130.4,5.4),(128,7.2),(100,6.4),(92,5.3),(89.6,6.6))]),np.cross(ax,(0,0,1)),tol=.3,least=(5,4))
def stacks():
 "The same gauze packs lying in three stacks in the open drawer."
 for i,(x,m) in enumerate(((-138,7),(-8,4),(124,9))):
  for k in range(m) if lod<3 else (m-1,): # from afar only the top one, laid on the floor of the drawer
   a=radians(3*sin(2.1*k+i))
   with part(f'pack{i}{k}',3 if k==m-1 else 0,share=(None if i==0 and k in(0,6) else 'pack06' if k==m-1 else 'pack00')):plate('p','pack2',box(118,119),2.6,Fr((x+1.6*sin(k*1.7+i),FY-OPEN+80+1.5*cos(k*2.3),607.7+2.7*k*(lod<3)),(cos(a),sin(a),0),(-sin(a),cos(a),0)),0)
def model():
 case();base();drawers();plates();tray_top()
 with onto('Parts'):
  rail();side_handle();lock_key();things();stacks()
  for i,(x,y,t,b) in enumerate(((190,-224,94,2),(-190,-224,87,1),(190,222,98,0),(-190,222,84,0))):caster(i,x,y,t,b)

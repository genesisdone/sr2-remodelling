"""Ward oxygen trolley (SR2 O2_tankA01). Millimetres, origin on the floor under the bottle's axis, front (feet, knob) toward -y, z up (game mesh z + 100).
Outline, heights and tilts from the game mesh; joints, valve, wheels, feet and fittings from the photographed single-post cylinder carts (Mada 370C family)."""
exec(compile((K/'steel_file.py').read_text(encoding='utf8'),'steel_file.py','exec'))
TK='tank';PT='paint';CH='chrome';BK='black';RB='rubber';WH='wheel';ZN='zinc'
RT=81.;PY=99.;ZB=91.4
def az(a,r,z):a=np.radians(a);return np.array([r*cos(a),r*sin(a),z])
def tank():
 t=np.linspace(0,pi/2,9);sh=[(29+52*cos(q),688+81*sin(q)) for q in t[:-1]]+[(31.5,768.6),(29,772.5)]
 pass # one outline for all levels
 bot=[(0,ZB+9),(38,ZB+6.5),(62,ZB+.8),(65.4,ZB+.1),(69,ZB),(72.6,ZB+.7),(75.6,ZB+2.3),(78.2,ZB+4.9),(80,ZB+8.3),(80.8,ZB+11.6),(RT,ZB+15)]
 with part('tank'):turn('t',TK,bot+sh+[(29,783),(0,783)],W,48,tol=(.3,1.8,1.6,1.4)[lod],dens=1.3,least=10)
 # pin index valve CGA 870: body 22.2 x 25 mm with a 16 mm flat, 7 mm port, pin holes 4.75 mm at 14.3 mm under it, all from ISO 407 figures 1 and 3; heights from the valve photo
 z0,z1=787.,827.;c_=3.05
 with part('neck_flange',1):turn('n',CH,[(0,783),(14.9,783),(15.3,783.5),(15.3,786.4),(14.7,787),(0,787)],W,28,tol=1.)
 with part('valve'):
  O=np.array([(8.05,-12.5),(11.1,-12.5+c_),(11.1,12.5-c_),(8.05,12.5),(-8.05,12.5),(-11.1,12.5-c_),(-11.1,-12.5+c_),(-8.05,-12.5),(-8.05,-9.4),(8.05,-9.4),(8.05,-12.5)]) if lod<3 else np.array([(8.05,-12.5),(11.1,-12.5+c_),(11.1,12.5-c_),(8.05,12.5),(-8.05,12.5),(-11.1,12.5-c_),(-11.1,-12.5+c_),(-8.05,-12.5),(8.05,-12.5)])
  along('body',CH,O,[(0,0,z0),(0,0,z1)],(1,0,0),tol=.1,least=(2,9),dens=2.)
 if lod<3:
  with part('yoke_face',1):plate('y',CH,box(16.1,z1-z0),3.1,Fr((0,-9.4,(z0+z1)/2),(1,0,0),(0,0,1)),.12,holes=[circle(3.5,0,2,16)[::-1],circle(2.375,-4.42,-11.6,10)[::-1],circle(2.375,4.42,-11.6,10)[::-1]],tol=.5,dens=2.)
  with part('port_seat',1):turn('s',BK,[(0,.05),(3.3,.05),(3.3,.5),(2.2,.5),(2.2,.2),(0,.2)],Fr((0,-9.4,809),(1,0,0),(0,0,1)),14,tol=.8)
 with part('shoulder',3):loops('s',CH,[(rr(22.2,25,3.05,3),z1),(rr(21.8,21.8,10.88,3),z1+4.4)],W,tol=.4,corners=False,least=(2,9),dens=2.)
 with part('collar',3):turn('c',CH,[(0,z1+4.4),(10.3,z1+4.4),(10.7,z1+4.8),(10.7,z1+17.1),(10.6,z1+17.3),(0,z1+17.3)],W,24,tol=(.5,1.,1.,1.)[lod],dens=2.)
 bolt('pack_nut',W.at(0,0,z1+17.3),18.6,6.8,False,CH,1)
 bolt('relief',Fr((0,12.5,796),(-1,0,0),(0,0,1)),9.5,3.6,False,CH,0)
 with part('stem',1):along('s',CH,rr(7.1,7.1,.8,1),[(0,0,z1+24),(0,0,z1+33)],(cos(.4),sin(.4),0),dens=1.6,tol=.3)
 tag()
def flat_(name,kind,L,z):
 q=L[:-1] if np.allclose(L[0],L[-1]) else L;poly(name,kind,W(q[:,0],q[:,1],z),q)
def tag():
 "Three-part status tag, 2 5/8 x 5 1/4 in with two 3/4 in tear-offs (safetysign.com H3925); FULL is torn off. Hangs by its string over the shoulder."
 a=np.radians(150);n=np.array([.974*cos(a),.974*sin(a),.228]);c=np.array([79.4*cos(a),79.4*sin(a),709.]);x=np.array([-sin(a),cos(a),0.]);f=Fr(c+n*.6,x,np.cross(n,x))
 L=np.array([(-33.35,-57.15),(33.35,-57.15),(33.35,45.),(21.2,57.15),(-21.2,57.15),(-33.35,45.),(-33.35,-57.15)])
 with part('tag',2):plate('t','tag',L,.45,f.at(0,0,0,.05),0,holes=[circle(2.7,0,47.7,10)[::-1]] if lod<2 else (),tol=.4,dens=1.7)
 e=f.at(0,0,0,.05)(0,47.7,.3);t=np.linspace(a+.5,a+2*pi-.5,13);P=[e]+[np.array([30.7*cos(q),30.7*sin(q),772.2+.5*sin(3*q)]) for q in t]+[e+np.array([.5,.3,.8])]
 with part('tag_string',0):along('w','cord',ring(1.7,1.7,.84,1),P,(0,0,1),tol=.3,least=(3,4))
def frame():
 s=4
 # post with a telescoping upper half, bent back to the hand grip
 with part('post'):along('p',PT,ring(25,25,12.49,s),[(0,PY,76),(0,PY,684)],(1,0,0),tol=(.4,.9,1.2,1)[lod],least=(2,(12,8,6,4)[lod]),dens=1.2)
 d=np.array([0,cos(.349),sin(.349)]);c=np.array([0,PY,1068.]);r=62;h=r*np.tan((pi/2-.349)/2);k=8
 ce=np.array([0,PY+r,c[2]-h]);P=[(0,PY,676)]+[tuple(ce+r*np.array([0,-cos(q),sin(q)])) for q in np.linspace(0,pi/2-.349,k+1)]+[tuple(c+d*128)]
 with part('upper'):along('u',PT,ring(20.6,20.6,10.29,s),np.array(P,float),(1,0,0),tol=(.4,.7,.5,.4)[lod],least=(3,(12,8,8,4)[lod]),dens=1.2)
 if 1:
  with part('collar_post',1):turn('c',BK,[(10,-10),(13.7,-10),(14.4,-9.2),(14.4,7.6),(13.6,10),(12.4,10.6),(10,10.6)],W.at(0,PY,686),22,tol=.9)
 if 1:rivet('snap_button',Fr((0,PY+12.2,652),(1,0,0),(0,0,1)) if 0 else Fr((0,PY+12.2,652),(-1,0,0),(0,0,1)),4,3.2,ZN)
 g=Fr(c+d*36,(1,0,0),np.cross(d,(1,0,0)));M=[(10,0),(14.2,0),(15.3,1.3),(15.3,5)]
 if 1:
  M+=[(15.3,8.4),(14.7,9.2),(14.7,99.4),(15.3,100.2),(15.3,107),(15.1,110.4),(14.2,113.3),(11.8,115.2),(8.6,116.2),(0,116.6)]
 if 1:
  with part('grip'):turn('g',RB,M,g,24,tol=(.6,1.2,2,3)[lod],dens=1.4)
 # key hook and flat cylinder key
 if 1:
  z=985.;hk=[(0,PY+9,z),(0,PY+17,z),(0,PY+21,z+1.2),(0,PY+22,z+4),(0,PY+22,z+50)] # plain pin: out of the post, up, black cap on its end
  with part('hook',3):along('h',PT,ring(5.6,5.6,2.79,2),np.array(hk,float),(1,0,0),tol=(.35,.5,.35,.35)[lod],least=(5,6),dens=1.2)
  with part('hook_cap',3):turn('c',BK,[(0,32),(3.5,32),(3.8,32.5),(3.8,50.6),(2.7,52.4),(0,52.8)],W.at(0,PY+22,z),10,tol=.8)
  # wrench for the valve, Medline HCS870W: flat bar, wide end with two openings in a raised field, hang hole in the narrow end
  t=np.linspace(0,pi,(11,9,7,5)[lod]);hx,hy=-124.5,15.
  L=np.vstack([np.c_[10.7*np.cos(t),10.7*np.sin(t)-.2],np.c_[-15*np.cos(t),hx-15*np.sin(t)]]);L=np.vstack([L,L[:1]]);pl=lambda w,h,y,q:np.array([(-w/2+q,y-h/2),(w/2-q,y-h/2),(w/2,y-h/2+q),(w/2,y+h/2-q),(w/2-q,y+h/2),(-w/2+q,y+h/2),(-w/2,y+h/2-q),(-w/2,y-h/2+q),(-w/2+q,y-h/2)])[::-1]
  k_=Fr((0,PY+11.2,983.1),(-1,0,.05),(.05,0,1));op=[pl(10.8,7.2,-122,1.6),pl(7.6,12.3,-102.6,1.6)]
  with part('key',2):plate('k',BK,L,4.6,k_,.6,holes=[circle(4.7,0,0,(12,10,8,6)[lod])[::-1]]+op,tol=.4,dens=1.6)
  if lod<3:
   M=np.vstack([np.c_[-11.6*np.cos(t),hx-11.6*np.sin(t)],[(10.4,-93.),(0,-84.),(-10.4,-93.)]]);M=np.vstack([M,M[:1]])
   with part('key_field',0):plate('kf',BK,M,.7,Fr(k_(0,0,4.6),(-1,0,.05),(.05,0,1)),.3,holes=op,tol=.4,dens=1.6)
 # rings
 for n,z0,z1,w in(('cup',86,109.4,3.2),('band',572,596,3.)):
  s_=40;o=circle(RT+2.6+w,0,0,s_);i=circle(RT+2.6,0,0,s_)
  Q=[(i,z0+.8),(circle(RT+3.4,0,0,s_),z0),(circle(RT+1.8+w,0,0,s_),z0),(o,z0+.8),(o,z1-.8),(circle(RT+1.8+w,0,0,s_),z1),(circle(RT+3.4,0,0,s_),z1),(i,z1-.8),(i,z0+.8)]
  pass # one outline for all levels
  with part(n):loops(n,PT,Q,W,tol=(.05,.45,.9,1.2)[lod],corners=False,least=(5,9),dens=1.2)
  if 1:
   for sx in(-1,1):bead(f'bead_{n}{sx}',(sx*11.2,PY-13.6,z0+1),(sx*11.2,PY-13.6,z1-1),2.6)
 if 1:
  with part('strip',1):plate('s',PT,box(30,2*RT+4),3.4,W.at(0,0,ZB-3.6),.5,holes=[circle(5,0,0,12)[::-1]],tol=.5)
 # axle tube through the post, wheels
 with part('axle_tube',2):along('a',PT,ring(16,16,7.99,3),[(-(128.,128.,130.8,134)[lod],PY,110),((128.,128.,130.8,134)[lod],PY,110)],(0,1,0),tol=(.4,.8,1.2,2)[lod],least=(2,(8,6,4,4)[lod]))
 if 1:
  for sx in(-1,1):
   with part(f'weld_axle{sx}',0):turn('w',PT,[(7.6,0),(11.2,.2),(10.4,2.4),(8.6,3.8),(7.6,4)],Fr((sx*11.6,PY,110),(0,sx,0),(0,0,1)),14,tol=1.)
 for sx in(-1,1):wheel(sx)
 # front legs with rubber feet
 for sx in(-1,1):
  C=[(sx*24,-42,78.4),(sx*98,-143,76),(sx*98,-143,20)];C=[np.array(q,float) for q in C];u,v=unit(C[0]-C[1]),unit(C[2]-C[1]);g_=np.arccos(u@v);r=26;q=r/np.tan(g_/2);b=C[1];P=[C[0]]+[(1-t)**2*(b+u*q)+2*t*(1-t)*b+t*t*(b+v*q) for t in np.linspace(0,1,7+1)]+[C[2]]
  with part(f'leg{sx}'):along('l',PT,ring(15.2,15.2,7.59,3),np.array(P),unit(np.cross(u,v)),tol=(.35,.8,1.,.8)[lod],least=(3,(8,6,4,4)[lod]),dens=1.2)
  if 1:
   for e in(-1,1):n=unit(np.array([sx*64,-87,0.]));m=np.array([-n[1],n[0],0.]);o=np.array([sx*50.6,-71.6,85.]);bead(f'bead_leg{sx}{e}',o+m*e*6.4-n*5,o+m*e*6.4+n*6,2.4)
  F=[(0,5),(3.4,5),(3.8,1.6),(5.6,1.6),(6.6,3.4),(10.4,3.4),(12,0),(18.6,0),(19.6,1.4),(19.6,15.),(18.8,16.2),(17.7,16.6),(15.7,36.4),(14.9,38.6),(13.6,39),(10.8,38.6),(10.2,34.5),(5,34.)]
  with part(f'foot{sx}'):turn('f',RB,F,W.at(sx*98,-143,0,sx*20),22,tol=(.8,1.4,1.2,1.5)[lod],dens=1.4,least=(10,8,6,4)[lod])
 # clamp boss and knob on the front of the band
 f=Fr((0,-RT-5.4,584),(1,0,0),(0,0,1))
 if 1:
  with part('boss',3):turn('b',PT,[(0,-.6),(8.4,-.6),(8.4,9),(7.6,9.8),(0,9.8)],f,16,tol=.8)
 if 1:
  with part('knob_screw',3):turn('s',ZN,[(0,-7.6-6*(lod>2)),(3.4,-7.6-6*(lod>2)),(4,-6.8-6*(lod>2))]+[q for i in range(8) for q in((4,8+i*1.25),(3.3,8.6+i*1.25))]+[(4,19),(0,19)],f,12,tol=.6,least=10)
  # thumb screw E-SCREW10: eight round lobes on a plain hub, one piece with its screw
  with part('knob_hub',1):turn('h',BK,[(3.,10.2),(12.,10.2),(13.1,11.4),(13.5,20.6),(3.,20.6)],f,22,tol=.8)
  t=np.linspace(0,2*pi,65);R_=16.5+2.9*np.abs(np.cos(4*t))**.55;L=np.c_[R_*np.cos(t),R_*np.sin(t)];L[-1]=L[0]
  with part('knob',0):i=loops('k',BK,[(L*.60,20.2),(L*.93,20.6),(L,22.4),(L,31.4),(L*.93,33.8),(L*.70,34.8)],f,tol=(.12,.5,.6,.6)[lod],corners=False,least=(4,(32,24,16,10)[lod]),dens=1.5);q=L[i[:-1]];poly('kb',BK,f(q[:,0]*.60,q[:,1]*.60,20.2),-q*.60*[1,-1]);poly('kf',BK,f(q[:,0]*.70,q[:,1]*.70,34.8),q*.70)
 # raised wire bail
 e_=90.2-3*(lod>2);B=[np.array(q,float)*[e_/90.2,1,1] for q in((90.2,-16,573),(90.2,-16,602),(90.2,-91,702),(-90.2,-91,702),(-90.2,-16,602),(-90.2,-16,573))];P=[B[0]]
 for i in(1,2,3,4):
  b=B[i];u,v=unit(B[i-1]-b),unit(B[i+1]-b);q=9. if i in(1,4) else 15.
  P+=[(1-t)**2*(b+u*q)+2*t*(1-t)*b+t*t*(b+v*q) for t in np.linspace(0,1,(4 if i in(1,4) else 5)+1)]
 P.append(B[-1]);P=np.array(P)
 with part('bail'):along('b',PT,ring(10.6,10.6,5.29,3),P,(0,.52,.86),tol=(.3,.7,1,.8)[lod],least=(4,(6,4,4,4)[lod]),dens=1.4)
 if 1:
  for sx in(-1,1):bead(f'bead_bail{sx}',(sx*86.6,-11.6,576),(sx*86.6,-11.6,592),2.4)
def bead(name,a,b,r):
 "Lumpy weld bead."
 with part(name,0):a,b=np.array(a,float),np.array(b,float);n=8;t=np.linspace(0,1,n);d=unit(b-a);g=np.random.default_rng(sum(map(ord,name)));s=[.35]+list(g.uniform(.82,1.1,n-2))+[.35];along('b',PT,ring(2*r,2*r,r*.99,1),np.array([a+(b-a)*q for q in t]),(1,0,0) if abs(d[0])<.8 else (0,0,1),scale=lambda i,q:np.asarray(q)*s[i],tol=.2,least=(5,6))
def wheel(sx):
 f=Fr((sx*147.5,PY,110),(0,sx,0),(0,0,1));t=(.9,1.2,2,1.)[lod] # f.z points outward
 if 1:
  T=[(88,-9),(91.4,-12),(98,-13.4),(105,-12.6),(108.4,-9.6)]
  for a in(-6.6,-1.4,3.8):T+=[(109.8,a-1.6),(109.8,a),(108.2,a+.4),(108.2,a+1.6)]
  T+=[(109.8,8),(108.4,9.6),(105,12.6),(98,13.4),(91.4,12),(88,9)]
  D=[(4,-17),(13,-17),(14,-16),(14.6,-5),(72,-4),(79,-10),(82,-12),(90,-12),(92,-10),(92,10),(90.4,11.6),(85.4,11.2),(83.6,9),(81.4,3),(78.4,-.6),(75,-1.8),(72.8,-1),(71.4,2.4),(13,14.8),(4,14.8)] # one plain shallow cone inside a deep rounded gutter, as on the photo
 pass # one outline for all levels
 if 1:
  with part(f'tyre{sx}'):turn('t','tread',T,f,48,tol=t,dens=1.1,least=10)
  with part(f'disc{sx}'):turn('d',WH,D,f,40,tol=t*1.1,dens=1.1,least=10)
 if 1:
  for i in range(8):
   a=i*pi/4+.2
   with part(f'rib{sx}{i}',0):plate('r',WH,np.array([(13,-1),(80,-1),(80,5.4),(13,10.4),(13,-1)],float),3.2,Fr(f(0,0,-4)+(-1.6)*(f.x*-sin(a)+f.y*cos(a)),f.x*cos(a)+f.y*sin(a),-f.z) if 0 else rib(f,a),.5,tol=.4,dens=.8)
 if 1:
  with part(f'washer{sx}',1):turn('w',ZN,[(0,-19.6),(10.4,-19.6),(10.4,-17),(0,-17)],f,14,tol=1.)
  with part(f'axle_end{sx}',1):turn('p',ZN,[(0,14.8),(10.8,14.8),(11.2,15.4),(10.8,16.6),(4.9,16.6),(4.9,22.6),(4.1,23.4),(0,23.4)],f,18,tol=.9) # washer and the end of the axle
  # spring clip in the groove of the axle: open ring with two ears, each with a hole for the pliers
  t=np.linspace(-pi/2+.42,1.5*pi-.42,15);o=np.c_[7.7*np.cos(t),7.7*np.sin(t)];i=np.c_[5.*np.cos(t[::-1]),5.*np.sin(t[::-1])]
  L=np.vstack([o,[(-3.6,-10.6),(-1.,-10.6)],[(-.8,-5.)],i[1:-1],[(.8,-5.),(1.,-10.6),(3.6,-10.6)],o[:1]])
  with part(f'clip{sx}',0):plate('c',ZN,L,1.1,Fr(f(0,0,16.75),unit(f.x*cos(.5)+f.y*sin(.5)),unit(-f.x*sin(.5)+f.y*cos(.5))),.15,tol=.4,dens=1.5,holes=[circle(.75,-2.4,-9.2,8)[::-1],circle(.75,2.4,-9.2,8)[::-1]])
def rib(f,a):
 r=f.x*cos(a)+f.y*sin(a);n=np.cross(r,-f.z);return Fr(f(0,0,-4)-n*1.6,r,-f.z)
def labels():
 "Paper labels wrapped on the bottle wall, a hair above the enamel."
 for n,k,a0,z0,w,h in(('oxidizer','oxidizer',145,448,74,98),('contents','contents',-72,446,112,66)):
  m=max(3,int(w/(8)));u=np.linspace(-w/2,w/2,m);v=np.array([-h/2,h/2]);r=RT+.16
  P=np.array([[az(a0+np.degrees(x/r),r,z0+y) for x in u] for y in v])
  with part(n,1,face=tuple(az(a0,1,0))):sheet(n+'_top',k,P,grain='v',tol=.05*TOL[0]/TOL[lod],dens=1.8)
 with part('maker',1):plate('m','maker',rr(16,58,1.5,2),.2,Fr((0,PY+12.4,430),(-1,0,0),(0,0,1)),0,dens=2.4)
def model():tank();frame();labels()

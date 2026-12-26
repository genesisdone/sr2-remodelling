# What is fitted to the doors, run by cardoors.py: trim card, armrest, switches, inside handle, speaker grille, pocket, lamp, outside handle, latch.
# The front card is laid out on the photo of the same door, w1_11.jpg cut at (350,640): P(px,py) turns a point of that picture into the door's y and z.
# Switches: idmsvcs.com/2vmod/lightedswitches (driversmasteractual1-5, passengeractual1-3). Latch: idmsvcs.com/2vmod/doorlatch dcp_2202-2209. Outside handle: cd00.jpg (front), cd13.jpg (rear).
_n=lambda a,b,c:(a,b,c,c)[lod]
def flat_(name,kind,L,t,fr,mat=None,b=1.,holes=(),upto=3):
 "Like slab, for parts that lie on something: the underside nobody sees takes a thirtieth of the texture."
 L=np.asarray(L,float);mat=mat or M0
 with part(name,upto):
  b=min(b,t*.45) if lod<1 else 0;I=inset(L,b) if b else L;rows=[fr(I[:,0],I[:,1],0)]+([fr(L[:,0],L[:,1],b),fr(L[:,0],L[:,1],t-b)] if b else [])+[fr(I[:,0],I[:,1],t)];_,c=sheet('edge',kind,np.array(rows),mat,(.6,1.,1.,1.)[lod],'u',1.,(len(rows),4),even=True);H=[]
  for i,h in enumerate(holes if lod<2 else ()):h=np.asarray(h,float);_,k=sheet(f'h{i}',kind,np.array([fr(h[:,0],h[:,1],0),fr(h[:,0],h[:,1],t)]),mat,1.,'u',1.,(2,5));H.append((h,k))
  for m_,z,d in(('low',0,.18),('top',t,1.)):poly(m_,kind,fr(I[c[:-1],0],I[c[:-1],1],z),I[c[:-1]],[(fr(h[k[:-1],0],h[k[:-1],1],z),h[k[:-1]]) for h,k in H],mat,'u',d)
def homo(S,D):
 A_=[];B=[]
 for (x,y),(u,v) in zip(S,D):A_+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
 h=np.append(np.linalg.solve(np.array(A_,float),np.array(B,float)),1).reshape(3,3)
 def f(q):q=np.atleast_2d(np.asarray(q,float))[:,:2];r=np.c_[q,np.ones(len(q))]@h.T;return r[:,:2]/r[:,2:]
 return f
def face_(L,s,d,back=3.):
 "Frame on the trim card under the outline L (y,z), d mm above it, and the outline in it, turned the right way round."
 L=np.asarray(L,float);lo,hi=L.min(0),L.max(0);c=(lo+hi)/2;k=float((CARD(hi[1])-CARD(lo[1]))/max(hi[1]-lo[1],1));y=unit(A(s*k,0,1));x=A(0,-s,0);f=Fr(A(s*(float(CARD(c[1]))-9-d+back),c[0],c[1]),x,y);q=np.stack([-s*(L[:,0]-c[0]),L[:,1]-c[1]],1)
 return f,q,(lambda M:np.stack([-s*(np.asarray(M,float)[:,0]-c[0]),np.asarray(M,float)[:,1]-c[1]],1))
def ccw(L):L=np.asarray(L,float);a=L[:,0]*np.roll(L[:,1],-1)-np.roll(L[:,0],-1)*L[:,1];return L if a.sum()>0 else L[::-1]
def soft_(L,r):
 "Rounded corners on an outline: r one radius or one per corner."
 L=np.asarray(L,float);r=[r]*len(L) if np.isscalar(r) else list(r);a=L[:,0]*np.roll(L[:,1],-1)-np.roll(L[:,0],-1)*L[:,1]
 if a.sum()<0:L=L[::-1];r=r[::-1]
 return rnd(L,r,_n(8,3,1)) if lod<3 else np.concatenate([L,L[:1]])
def rnd(L,r,n):
 "Closed outline with rounded corners; a corner of radius 0 stays one point."
 o=[];m=len(L)
 for i in range(m):
  p=L[i];a=unit(L[i-1]-p);b=unit(L[(i+1)%m]-p);h=np.arccos(np.clip(a@b,-1,1))/2;R=r[i];room=.48*min(np.linalg.norm(L[i-1]-p),np.linalg.norm(L[(i+1)%m]-p))
  if R<=0 or h>1.5:o.append(p);continue
  d=min(R/np.tan(h),room);R=d*np.tan(h);c=p+unit(a+b)*R/sin(h);s=p+a*d-c;e=p+b*d-c;w=np.arccos(np.clip(s@e/(R*R),-1,1));o+=[c+(s*sin((1-v)*w)+e*sin(v*w))/sin(w) for v in np.linspace(0,1,n+1)]
 return np.array(o+o[:1])
def curve_(P,a,b,n):
 "Outline whose points a..b lie on one smooth curve: n places on it between each pair, by level."
 P=np.asarray(P,float);o=[*P[:a]]
 for i in range(a,b):
  p0,p1,p2,p3=P[max(i-1,a-1)],P[i],P[i+1],P[min(i+2,b)]
  for v in np.arange(n)/n:o.append(.5*(2*p1+(p2-p0)*v+(2*p0-5*p1+4*p2-p3)*v*v+(3*p1-p0-3*p2+p3)*v**3))
 return np.array([*o,*P[b:]])
def laidon(name,kind,L,r,d,t,s,b=1.5,holes=(),upto=3,back=3.):
 "A flat part on the trim card: outline L in (y,z), its top d+t above the card, sunk `back` below."
 f,q,g=face_(L,s,d,back);flat_(name,kind,soft_(q,r),t+back,f,mat='Trim',b=b,holes=[ccw(soft_(g(h),hr)) for h,hr in holes],upto=upto);return f,g
STAD=lambda a,b,n:np.concatenate([np.stack([a-b+b*np.cos(t),b*np.sin(t)],1) for t in[np.linspace(-pi/2,pi/2,n)]]+[np.stack([-(a-b)+b*np.cos(t),b*np.sin(t)],1) for t in[np.linspace(pi/2,3*pi/2,n)]])
def rocker(name,f,a=15.5,b=7.6,marks=2,p=None):
 "One switch key: pill shape, dished along its length, white arrows at the ends."
 o=loopz(STAD(a,b,_n(7,5,3)))
 rows=[(1,-2.),(1,3.2),(.95,4.6),(.84,5.),(.45,5.)] if lod<1 else [(1,-2.),(1,4.),(.55,4.)] if lod<2 else [(1,-2.),(1,4.6)];ztop=lambda x:4.3+1.7*np.minimum(1,np.abs(x))**1.6;xx=lambda k:o[:,0]*(k if k>.9 else 1-(1-k)*b/a*1.2)
 P=np.array([f(xx(k),o[:,1]*k,z if z<3 or lod else z-5.+ztop(xx(k)/a)) for k,z in rows])
 with part(name,2):
  _,c=sheet('w','switchblack',P,'Trim',.2 if lod<1 else 1.,'u',1.4,(len(rows),5),even=True);k,z=rows[-1];c=c[:-1];q=np.stack([o[c,0]*(k if k>.9 else 1-(1-k)*b/a*1.2),o[c,1]*k],1);poly('t','switchblack',P[-1][c],q,mat='Trim',dens=1.4)
  pass
 if marks:
  with part(name+'mark',2,face=f.z):
   for i,e in enumerate((1,-1)):t=np.array([(a*.62,0),(a*.46,-1.9),(a*.46,1.9)])*[e,e];poly(f'm{i}','markwhite',f(t[:,0],t[:,1],(ztop(t[:,0]/a)+.4,4.7,4.9,4.9)[lod]),t,mat='Trim',dens=2.)
GAP=1. # open slot round a window key, read off single/switchkey.png (8 of 145 pixels of a 19 mm key)
def well(name,f,a,b,sq=None):
 "The dark housing seen through the open slot round a key: near by a real hole in the plate, farther off its rim."
 o=loopz(STAD(a+GAP,b+GAP,_n(7,5,3))) if sq is None else rnd(np.array([(-a,-b),(a,-b),(a,b),(-a,b)],float),[sq]*4,3)
 if lod<1:
  with part(name,1,face=f.z):sheet('r','plasticdark',np.array([f(o[:,0],o[:,1],z) for z in(0.,-5.2)]),'Trim',.4,'u',1,(2,5),rows=(0,1),cols=range(len(o)),even=True);poly('f','plasticdark',f(o[:-1,0],o[:-1,1],-5.2),o[:-1],[],'Trim','u',.6)
 else:
  with part(name,1,face=f.z):sheet('r','plasticdark',np.array([f(o[:,0]*k,o[:,1]*k,z) for k,z in((1.0,.15),(.94,-2.4))]),'Trim',.4,'u',1,(2,5),rows=range(2),even=True)
 return f(o[:-1,0],o[:-1,1],0*o[:-1,0])
def mirrorpad(name,f,n):
 """Mirror control F5TZ-17B676-A, every edge read off the photo of the part alone (single/mirrorswitch.png, 3.3 times enlarged, .0478 mm a pixel; height of the knob from mirrorswitch_side.png):
 tall plate narrowing towards the slide, square knob standing 12 mm out of its rounded well, pin in a slot between two arrows. x of the frame f runs from the knob to the slide."""
 e=1. if np.cross(f.x,f.y)@f.z>0 else -1.;L_=lambda *q:np.array([((v-1445)*.0478,(407-u)*.0478*e) for u,v in q]);cl=lambda q:np.concatenate([q,q[:1]]);c_=lambda q,r,k:rnd(q,r,k)
 o=c_(L_((20,985),(795,985),(797,1340),(735,1905),(85,1905),(18,1340))[::-1],[7,16,7.5,7.5,16,7][::-1],_n(5,2,1));w=c_(L_((112,1050),(625,1050),(625,1535),(112,1535))[::-1],[5]*4,_n(5,2,1));sl=cl(L_((250,1550),(488,1550),(488,1682),(250,1682))[::-1]);fl=lambda P,z:f(P[:,0],P[:,1],z);sc=lambda P,k,c:c+(P-c)*k
 oc=o[:-1].mean(0)
 with part(f'mirrorwell{n}',2,face=f.z):
  R_=[(1.,-5.),(1.,.8),(.985,1.6),(.955,1.9)] if lod<1 else [(1,-5.),(.98,1.8)];sheet('e','switchblack',np.array([fl(sc(o,k,oc),z) for k,z in R_]),'Trim',.1,'u',1.3,(len(R_),5),rows=range(len(R_)),cols=range(len(o)),even=True);p=sc(o,R_[-1][0],oc);hs=[(fl(h[:-1],1.9),h[:-1]) for h in(w,sl)] if lod<1 else [];poly('t','switchblack',fl(p[:-1],R_[-1][1]),p[:-1],hs,'Trim','u',1.3)
  if lod<1:
   for nm,h,d in(('w',w,-2.2),('s',sl,-4.)):sheet(nm,'switchblack' if nm=='w' else 'plasticdark',np.array([fl(h,1.9),fl(h,d)]),'Trim',1.,'u',1.2,(2,5),cols=range(len(h)));poly('b'+nm,'switchblack' if nm=='w' else 'plasticdark',fl(h[:-1],d),h[:-1],[],'Trim')
 k_=c_(L_((173,1093),(563,1093),(563,1493),(173,1493))[::-1],[3.6]*4,_n(5,2,1));kc=k_[:-1].mean(0);R_=[(1.,-2.4),(1.,1.),(.975,8.6),(.95,10.8),(.88,11.8),(.80,12.)] if lod<1 else [(1.,1.),(.90,11.8)] if lod<2 else [(1.,1.),(.94,11.4)]
 with part(name,2,face=f.z):sheet('w','switchblack',np.array([fl(sc(k_,k,kc),z) for k,z in R_]),'Trim',.1,'u',1.5,(len(R_),5),rows=range(len(R_)),cols=range(len(k_)),even=True);p=sc(k_,R_[-1][0],kc);poly('t','switchblack',fl(p[:-1],R_[-1][1]),p[:-1],[],'Trim','u',1.5)
 zt=R_[-1][1]+.1
 if lod<2: # the pin: rounded, reaching over the lower edge of the slot
  a_=np.linspace(0,2*pi,13 if lod<1 else 7);pc=L_((320,1640))[0];P_=pc+np.stack([np.clip(np.cos(a_)*2.5,-9,9)+1.8*np.sign(np.round(np.cos(a_),6)),2.5*np.sin(a_)*e],1);R_=[(1.,-2.),(1.,2.2),(.82,3.2),(.45,3.8)] if lod<1 else [(1.,1.),(.6,3.7)]
  with part(f'mirrorslide{n}',1,face=f.z):sheet('w','switchblack',np.array([fl(sc(P_,k,pc),z) for k,z in R_]),'Trim',.1,'u',1.5,(len(R_),5),rows=range(len(R_)),cols=range(len(P_)),even=True);p=sc(P_,R_[-1][0],pc);poly('t','switchblack',fl(p[:-1],R_[-1][1]),p[:-1],[],'Trim')
 if lod==2:p=L_((262,1600),(378,1600),(378,1680),(262,1680))[::-1];slab(f'mirrorslide{n}','switchblack',np.concatenate([p,p[:1]]) if (p[:,0]*np.roll(p[:,1],-1)-np.roll(p[:,0],-1)*p[:,1]).sum()>0 else np.concatenate([p[::-1],p[-1:]]),3.,f.at(0,0,1.),mat='Trim',b=0,upto=2)
 with part(name+'mark',2,face=f.z):
  for i,q in enumerate((((178,1612),(232,1562),(232,1665)),((570,1620),(515,1570),(515,1672)))):q=L_(*q);poly(f'm{i}','markwhite',fl(q,2.0),q,mat='Trim',dens=2.5)
  for i,q in enumerate((((365,1163),(341,1195),(389,1195)),((365,1273),(341,1242),(389,1242)),((308,1219),(341,1195),(341,1242)),((422,1219),(389,1195),(389,1242)))):q=L_(*q);poly(f'k{i}','markwhite',fl(q,zt),q,mat='Trim',dens=2.5)
  if lod<1:
   g=c_(L_((306,1138),(425,1138),(446,1297),(285,1297))[::-1],[1.3,1.3,1.6,1.6],3);h=sc(g,.82,g[:-1].mean(0));sheet('sign','markwhite',np.array([fl(g,zt),fl(h,zt)]),'Trim',.02,'u',2.5,(2,8),cols=range(len(g)),even=True);q=L_((410,1143),(424,1150),(441,1130),(428,1122));poly('arm','markwhite',fl(q,zt),q,mat='Trim',dens=2.5)
DOR=[(35,125),(352,150),(362,310),(55,275)] # the opening in the photo of the part alone (Dorman 81732, single/inhandle.png): corners, clockwise from the hinge side
def inhandle(n,Q,s):
 """Inside handle, traced from a photo of the part by itself: frame level with the padded fields, a deep hollow of the same plastic with the collar of its screw, and the L-shaped black lever:
 a broad plate at the hinge side, from its foot the long grip that swells out and runs along the lower edge. Q = eight corners: frame, opening."""
 laidon(f'bezel{n}','trimgrey',Q[:4],5,2.4,3.6,s,1.4,[(Q[4:],[11,11,11,11])]);o=np.array(Q[4:],float);f,_,g=face_(np.array(Q[:4],float),s,0,0);H=homo([(x,-y+80) for x,y in DOR],o);at=lambda x,y,h:f(*g(H(np.stack(np.broadcast_arrays(np.asarray(x,float),-(np.asarray(y,float)-80)),-1).reshape(-1,2))).T,np.broadcast_to(np.asarray(h,float),np.broadcast(x,y).shape).ravel())
 c=o.mean(0);L=np.stack([o[:,0],o[:,1]],1);far=lod>1
 if far:laidon(f'innercup{n}','trimgrey',c+(o-c)*.97,6,0,1.,s,0,upto=2)
 else:
  with part(f'innercup{n}',2,face=f.z):
   q=lambda k,h:(lambda I:f(I[:,0],I[:,1],h))(soft_(g(c+(o-c)*k),[11,11,11,11]));R=[q(1.0,4.4),q(1.0,3.),q(.97,-12),q(.90,-19),q(.80,-21)];R=np.array(R);sheet('wall','trimgrey',R,'Trim',.4,'u',1.,(5,8),rows=range(5),cols=range(R.shape[1]),even=True);I=soft_(g(c+(o-c)*.80),[11,11,11,11]);poly('floor','trimgrey',f(I[:-1,0],I[:-1,1],-21),I[:-1],[],'Trim','u',1.)
 # collar of the fixing screw: a rounded square with a hole, the screw deep in it
 p=at([253],[222],0.)[0];e=Fr(p,f.x,f.y);r=rnd(np.array([(-11,-11),(11,-11),(11,11),(-11,11)],float),[6]*4,_n(3,2,1));t=np.linspace(-3*pi/4,5*pi/4,len(r));k=5.4*np.stack([np.cos(t),np.sin(t)],1)
 if far and lod<3:slab(f'cupplate{n}','trimgrey',r*.9,3.,e.at(0,0,-17.),mat='Trim',b=0,upto=2);disc(f'cupscrew{n}','blacksteel',e(0,0,-14.),[(5.3,-.5),(5.3,1.5),(0,1.5)],e.z,5,mat='Trim',upto=2)
 if not far:
  with part(f'cupplate{n}',1,face=f.z):sheet('r','trimgrey',np.array([e(r[:,0],r[:,1],-21.5),e(r[:,0]*.94,r[:,1]*.94,-15.),e(r[:,0]*.86,r[:,1]*.86,-14.2),e(k[:,0]*1.15,k[:,1]*1.15,-14.2),e(k[:,0],k[:,1],-15.),e(k[:,0],k[:,1],-20)]),'Trim',.3,'u',1.,(6,8),rows=range(6),cols=range(len(r)),even=True)
  stamp_(f'cupscrew{n}',e.at(0,0,-20.),5.,'blacksteel')
  with part(f'cupscrew{n}',1,face=f.z),on('Trim'):turn('h','blacksteel',[(5.3,-1),(5.3,.6),(3.4,2.2),(0,2.4)],e.at(0,0,-20.),12)
 # the lever: rows of one closed body from the hinge side to the tip of the grip
 S_=[];X=[36,39,60,100,134,138.5,143,170,220,270,310,335,341,346,350,352,353] if lod<1 else [36,60,134,143,220,320,353] if lod<2 else [36,134,143,353]
 for x in X:
  w=(x-36)/317;top=129+.075*(x-36);low=272+.105*(x-55);cr=214+.075*(x-36)+10*np.clip((x-138)/215,0,1);tip=max(.35,np.sqrt(max(0.,1-(max(x-335,0)/18.)**2)));blk=x<139;sw=(5.5+3.*np.sin(pi*np.clip(w*1.05,0,1)))*(.55+.45*tip);u_=top if blk else cr-7
  k=2.5 if x in(36,) else 0;h0=1.8
  q=[(u_+4,-3.2),(u_+k,-1.6),(u_+k,h0-1.2),(u_+3+k,h0),(cr-3,h0),(cr+3,h0+1.),(cr+14,h0+sw*.9),(cr+(low-cr)*.62,h0+sw),(low-8,h0+sw*.66),(low-3,h0+sw*.24),(low-.6,h0-1.8),(low-3,-3.5)]
  if not blk:q[1:5]=[(u_+1,-1.4),(u_+1,.2),(u_+3,1.2),(cr-2.5,h0)]
  q=np.array(q);sl=(q[:,0]-(125+.079*(x-36)))/155;S_.append(at(x+sl*((1-w)*19+w*9)+2*(1-w)-2*w,q[:,0],q[:,1]))
 lofted(f'innerlever{n}','plasticdark',np.array(S_),'Trim',(.12,.8,1.4,2.)[lod],(len(S_) if lod<2 else 3,7))
 disc(f'leverpin{n}','blacksteel',at([44],[137],-1.8)[0]+f.y*0,[(0,0),(2.2,0),(2.2,5),(0,5)],f.y,8,mat='Trim',upto=1)
KB=332. # lower edge of the trim cards: on the photos of both doors it hides all but the outermost rim of the door (rearcard_whole.png, w1_10.jpg; bare door: doorshell.png)
def band_(q):
 "The band with the inside handle and the speaker lies foreshortened in w1_11.jpg: the frame of the handle is 2:1 on its own photo (inhandle_back.png), 2.5:1 there. The band is drawn at its true height, the fields above and below it give way."
 x,y=q[...,0],q[...,1];m=513.5-.1235*(x-525);up=m-(300-.0821*(x-28));dn=945-.196*(x-148)-m;d=y-m;h,k=37.,1.22;D=np.where(d<0,up,dn);a=np.abs(d);a=np.where(a<h,a*k,h*k+(a-h)*(D-h*k)/(D-h));return np.stack([x,m+np.sign(d)*a],-1)
def cardmap(a,b,y0):
 y1=float(b(np.array(600.)))
 yt=lambda f,z,e:float(f(np.array(float(z))))+e;ins=lambda z,w0:40+(max(.62*w0,40)-40)*(lambda u:u*u*(3-2*u))(np.clip((float(z)-770)/170,0,1))
 zl=float(TOPZ(y1))-8;zr=float(TOPZ(y0+90))-8;H=homo([(28,300),(978,222),(980,782),(148,945)],[(yt(b,zl,-ins(zl,WBELT['F'][1])),zl),(yt(a,zr,ins(zr,WBELT['F'][0])),zr),(yt(a,KB,40),KB),(yt(b,KB,-40),KB)]);P=lambda *q:H(band_(np.array(q,float)))
 return P
QF=((529,475.5),(682,457),(685,530),(535,550.5),(542,488),(670,473.5),(672,518),(550,536))
def rearmap(a,b):
 "Turns a point of the photo of the rear card (single/rearcard_whole.png, three times enlarged) into y and z on the card."
 zt=lambda f,g:float(TOPZ(float(f(np.array(880.)))+g))-8;z0,z1=zt(a,60),zt(b,-60);H=homo([(180,92),(1560,108),(255,850),(1078,885)],[(float(a(np.array(z0)))+44,z0),(float(b(np.array(z1)))-44,z1),(float(a(np.array(KB)))+40,KB),(float(b(np.array(300.))),KB)]);return lambda *q:H(np.array(q,float))
def rearedges(a,b):
 "Front and rear edge of the rear card: rounded at the bottom, cut back along the wheel arch."
 P=rearmap(a,b);A_=P((430,848),(370,836),(318,812),(280,778),(255,732),(240,690),(215,450),(180,92));B_=P((838,866),(872,856),(905,825),(950,770),(1040,650),(1110,560),(1200,480),(1352,400),(1410,300),(1510,200),(1548,150),(1560,108))
 f=lambda L:(lambda z:np.interp(np.asarray(z,float),L[:,1],L[:,0]));A_[0,1]=B_[0,1]=KB;return f(A_[np.argsort(A_[:,1])]),f(B_[np.argsort(B_[:,1])])
def rearhandle(a,b):return rearmap(a,b)((640,412),(422,398),(432,494),(655,503),(612,424),(437,411),(445,478),(618,486))
def handlebox(k,a,b):
 "Corners (y,z) of the hole in the card behind the inside handle."
 return (cardmap(a,b,float(a(np.array(600.))))(*QF) if k=='F' else rearhandle(a,b))[4:]
def smooth_(X,Y,k=8):
 "The same profile without kinks at its given points: monotone cubic between them, k steps each."
 X=np.asarray(X,float);Y=np.asarray(Y,float);h=np.diff(X);d=np.diff(Y)/h;m=np.r_[d[0],[0. if a*b<=0 else 2*a*b/(a+b) for a,b in zip(d,d[1:])],d[-1]];x=[];y=[]
 for i in range(len(h)):
  t=np.arange(k)/k;x+=(X[i]+h[i]*t).tolist();y+=(Y[i]*(1+2*t)*(1-t)**2+Y[i+1]*t*t*(3-2*t)+h[i]*(m[i]*t*(1-t)**2-m[i+1]*t*t*(1-t))).tolist()
 return [*x,X[-1]],[*y,Y[-1]]
def armbody(name,kind,s,ya,yb,zs,E,H_,u0,u1,cup,m,grab=None):
 "Armrest from u0 to u1 of its length: how far it stands out (E) and its height (H_) by place; cup = pull cup sunk in the top, grab = finger recess in the lower front."
 U=np.linspace(u0,u1,m*3//2 if lod<1 else m);E=smooth_(*E);H_=smooth_(*H_);sf=lod<1 and cup and not grab;U=np.array([v for v in(0,.006,.015,.027,.042,.062,.09,.14,.22) if u0<=v<u1-.03]+[u1-.012,u1]) if sf and u0==0 else U;U=sorted({*[v for v in U if not(sf and(abs(v-cup[0])<.03 or abs(v-cup[1])<.03))],*([c+d for c,g in((cup[0],1),(cup[1],-1)) for d in(-.002*g,.006*g,.016*g,.026*g)] if sf else []),*[v for c in((grab,) if sf else (cup,grab)) if c for v in(c[0]-.004,c[0]+.004,c[1]-.004,c[1]+.004)]});S_=[];I_=0
 for u in U:
  e=float(np.interp(u,*E));t_=zs(u);u_=t_-float(np.interp(u,*H_));k=min(1,(u-u0)/.02+.75,(u1-u)/.02+(.75 if grab else .955)) if u0>0 or u1<1 else 1;e*=k;dn=21.*((lambda v:v*v*(3-2*v))(float(np.clip(min(u-cup[0],cup[1]-u)/.024,0,1))) if sf else 1) if cup and cup[0]<u<cup[1] else 0.
  q=rounded(np.array([(-6,u_),(e*.35,u_),(e,u_+14),(e,t_),(-6,t_)],float),[1,12,min(26,e*.6),min(18,e*.45),1],5 if sf else _n(6,3,1))
  if grab:
   h=t_-u_;za,zb=u_+h*.36,u_+h*.66;g=14. if grab[0]<u<grab[1] else 0.;I_=I_ or int(np.argmax(q[:,1]>za));q=np.concatenate([np.minimum(q[:I_],[1e9,za]),[(e,za),(e-g,za+g*.2),(e-g,zb),(e,zb)],np.maximum(q[I_:],[-1e9,zb])])
  i=int(np.argmax(q[:,1]>t_-.01)) if (q[:,1]>t_-.01).any() else len(q)-1;x0=max(4.,min(e-22,30.));T_=np.array([(x0+21,t_),(x0+14.5,t_-.66*dn),(x0+6,t_-dn),(x0-4,t_-dn),(x0-9,t_)] if sf else [(x0+20,t_),(x0+17,t_-dn),(x0-5,t_-dn),(x0-9,t_)]);T_[:,1]+=(3.2*np.clip(1-((T_[:,0]-e*.36)/(e*.46))**2,0,1)*k if sf else 0);T_[:,0]=np.clip(T_[:,0],-5,q[i,0]-.5);q=np.concatenate([q[:i+1],T_ if cup else T_[:0],q[i+1:]]);yy=ya+(yb-ya)*u;S_.append(np.stack([s*(float(CARD(700.))-9-q[:,0]),0*q[:,0]+yy,q[:,1]],1))
 with pruned((.14,.5,.9,1.5)[lod],turn=.93,edge=.06,thin_=.012):lofted(name,kind,np.array(S_),'Trim',(.2,1.5,2.4,3.)[lod],(6,6))
LOWD=44. # how far the hard lower panel stands out from the card
def lowpanel(s,n,P,Y,ya,ym_,yb,zs,dp,sm,u1,X0):
 """Hard lower half of the trim card, one moulding as in w1_11.jpg: it swells out under the armrest, carries the switches in front, lies under and round the front end of the soft pad behind,
 and the map pocket is a deep hollow in it with an arched upper edge, a closed rear end and a broad lip. Drawn as cross sections along the door, every line read off the photo."""
 line=lambda *q:(lambda L:(lambda y:float(np.interp(y,L[np.argsort(L[:,0]),0],L[np.argsort(L[:,0]),1]))))(P(*q))
 arch=line((289,742),(300,733),(340,724),(462,703),(629,672),(736,658),(816,653),(845,656),(868,667),(886,683),(897,698),(902,708.5),(904,710));lip=line((143,850),(289,822),(904,711),(972,700));low=line((131,850),(143,872),(160,892),(190,908),(250,920),(850,822),(900,800),(940,762),(966,715),(972,690))
 yr,yf=float(P((290,790))[0,0]),float(P((903,710))[0,0]);sg=1. if yf>yr else -1.;base=lambda z:X0-(float(CARD(z))-9)
 G=lambda px,x0,x1:float(np.clip((px-x0)/(x1-x0),0,1));back=lambda v:float(np.sqrt(max(0.,1-(1-v)**2)))
 PU=572+(915-572)*((u1-(ym_-ya)/(yb-ya))/(1-(ym_-ya)/(yb-ya)))
 full=lambda px:4+(LOWD-4)*back(G(px,129,165))*back(G(-px,-974,-908))
 px_=[130,133,139,146,154,165,215,288.5,290.5,320,450,569.6,571.4,574,PU-.4,PU+.4,700,810,845,868,884,896,902.5,905,916,928,942,954,963,970] if lod<1 else [130,136,146,166,262,288.5,290.5,320,450,569.6,571.4,PU-.4,PU+.4,700,810,860,890,902.5,905,928,945,960,970] if lod<2 else [130,140,166,288,291,450,569,572,700,810,870,902,928,955,970] if lod<3 else [130,166,569,572,810,940,970]
 U_,K_,O_,L_,Z_,pit_=[],[],[],[],[],[]
 for px in px_:
  y=Y(px);u=(y-ya)/(yb-ya);zt=zs(min(u,1.));D=full(px);pad=px<570.5;inpit=289.5<px<903.;zb=low(y);zl=min(lip(y),zt-60);za=arch(y) if inpit else zl+30.;za=max(za,zl+3.)
  if pad:e=min(30.,.5*dp(u)*1.,D);z0=zt-46;top=[(-6,z0),(e*.6,z0),(e*.8,z0-3),(e*.94,z0-9),(e,z0-20)]
  else:e=max(dp(min(u,1.)),D*.96) if u<1 else D*.96;z0=zt-sm(min(u,1.));top=[(-6,zt-.6),(e-13,zt-.6),(e-5,zt-3),(e-1.2,zt-8),(e,zt-14)] if u<u1 else [(-6,z0),(e-1.2,z0),(e-.3,z0-.4),(e,z0-1.3),(e,z0-9)]
  
  h=62*G(px,893,940) # in front of the nose the panel runs up into the card in one soft slope
  if h>1:top=[(-3,z0+h),(e*.22,z0+h*.62),(e*.55,z0+h*.3),(e*.85,z0+h*.06),(e,z0-9)]
  e1,z1=top[-1];z2=max(za+9,zl+12);z1=max(z1,z2+4);top[-1]=(e1,z1);sw=[(e1+(D-1.-e1)*v*v*(3-2*v),z1+(z2-z1)*v) for v in np.linspace(0,1,_n(5,4,3)+1)[1:]];edge=[(D-1.4,za+5),(D-2.8,za+2),(D-5.4,za+.3)]
  ff=max(zb+16,min(zl-14,KB+36));w=[(D-5.4,za+.3),(8,za-3.),(5.5,za-6.),(5.5,min(za-9,ff+14)),(6.3,ff+8),(9,ff+3.6),(13,ff+.9),(18,ff),(max(18.5,D-20),ff),(D-14,ff+1.6),(D-10,ff+5.4),(D-8,ff+13),(D-7.4,zl-2.4),(D-6,zl-.5)]
  if not inpit or D<30:w=None;edge=[(D-1.,za+5),(D-1.,za+2),(D-1.,za+.3)];lp=[(D-1.,zl-.5),(D-.6,zl-1.),(D-.3,zl-2.4),(D,zl-5)]
  else:lp=[w[-1],(D-4,zl),(D-1.4,zl-.8),(D,zl-3.6)]
  h=zl-zb;r=min(26.,h*.45,D*.7);out=[(D,zb+r+(h-r)*.45),(D,zb+r),*[(D-r*(1-np.cos(v)),zb+r*(1-np.sin(v))) for v in np.linspace(0,pi/2,_n(6,4,2)+1)[1:]],(-3,zb)]
  X=lambda q:np.stack([[s*(X0-base(z)-d) if z<zt-40 else s*(X0-d-base(z)*np.clip((zt-z)/40,0,1)) for d,z in q],[y]*len(q),[z for d,z in q]],1)
  U_.append(X([*top,*sw,*edge]));O_.append(X([*lp,*out]));L_.append(X([(D-1.,za+.3),(D-1.,zl-.5)]))
  if w:K_.append(X(w));Z_.append(np.concatenate([X([(D-1.,zl-3.5),(D-1.,za+3.5),*edge]),X(w)[1:],X(lp)[1:3]]))
  pit_.append(bool(w))
 with part(f'cardlow{n}',3,face=(-s,0,0)):
  for nm,R in(('u',U_),('o',O_)):R=np.array(R);R=R if (s*sg>0) else R[::-1];sheet(nm,'trimgrey',R,'Trim',(.35,1.2,2.2,5.)[lod],'v',1.,(7,7) if lod<3 else (4,4))
 i0=pit_.index(True);i1=len(pit_)-1-pit_[::-1].index(True)
 with part(f'cardfill{n}',3,face=(-s,0,0)):
  for nm,R in(('a',L_[:i0+1]),('b',L_[i1:])):R=np.array(R);R=R if (s*sg>0) else R[::-1];sheet(nm,'trimgrey',R,'Trim',(.25,1.2,2.2,5.)[lod],'v',1.,(3,2) if lod<3 else (2,2))
 with part(f'pocket{n}',3,face=(-s,0,0)):
  R=np.array(K_);R=R if (s*sg>0) else R[::-1];sheet('w','trimgrey',R,'Trim',(.3,1.4,2.2,5.)[lod],'v',1.,((6,7),(4,6),(3,5),(3,4))[lod])
  for nm,Q in(('a',Z_[0]),('b',Z_[-1])):poly(nm,'trimgrey',Q,np.stack([Q[:,0],Q[:,2]],1),[],'Trim')
def frontcard(s,n,a,b,y0,y1):
 P=cardmap(a,b,y0)
 # padded fields with open seams between them
 laidon(f'padA{n}','vinylgrey',P((72,416),(505,392),(517,467),(100,513)),[5,6,4,9],0,4.5,s,2.6);laidon(f'padB{n}','vinylgrey',P((108,523),(518,477),(526,550),(128,603)),[7,4,4,6],0,4.5,s,2.6)
 laidon(f'padC{n}','vinylgrey',P((512,391),(690,381),(742,396),(768,438),(523,467)),[5,30,40,4,4],0,4.5,s,2.6)
 Q8=P(*QF);GRL=P((690,464),(853,447),(900,495),(882,515),(690,529));LQ=P((219,759),(262,755),(262,826),(220,830))
 # the hard lower half of the card, its opening for the pocket left out; it carries everything below
 laidon(f'cardband{n}','trimgrey',P((128,612),(531,556),(526,474),(776,447),(972,424),(972,585),(930,585),(545,600),(131,655)),[6,3,3,30,8,20,3,3,3],0,5.,s,2.2,[(Q8[4:],[9,6,6,9]),(GRL.mean(0)+(GRL-GRL.mean(0))*1.0,[4,17,16,16,4])])
 # inside handle and speaker grille side by side
 inhandle(n,Q8,s)
 G_=P((690,464),(853,447),(900,495),(882,515),(690,529));c=G_.mean(0);laidon(f'grilleframe{n}','trimgrey',c+(G_-c)*1.05,[5,18,17,17,5],2.,3.8,s,.8,[(c+(G_-c)*.955,[3,10,9,11,3])]);laidon(f'grille{n}','speaker',c+(G_-c)*.965,[3,16,15,15,3],1.4,3.4,s,.3)
 # armrest: soft pad behind with the pull cup sunk into it, hard front part under the switches
 Y=lambda px:float(P((px,600))[0,0]);ya,ym_,yb=Y(131),Y(572),Y(915);B_=P((131,611),(545,559),(700,546),(840,532),(915,522));ub=(B_[:,0]-ya)/(yb-ya);zs=lambda u:float(np.interp(u,ub,B_[:,1]))-3
 arm=lambda name,kind,u0,u1,cup,m:armbody(name,kind,s,ya,yb,zs,([0,.03,.08,.16,.3,.55,.8,.88,.94,.975,.992,1],[16,42,62,74,80,80,79,75,64,46,28,12]),([0,.10,.5,.85,1],[92,106,106,84,44]),u0,u1,cup,m)
 um=(ym_-ya)/(yb-ya);uc=[(Y(v)-ya)/(yb-ya) for v in(398,518)];arm(f'armpad{n}','vinylgrey',0,um-.004,uc,15)
 # the switch housing is the whole top and front edge of the front half: its lower seam runs along the side, 30 mm under the top behind, rising to the front (w1_10.jpg enlarged, w1_11.jpg)
 DP=smooth_([0,.03,.08,.16,.3,.55,.8,.88,.94,.975,.992,1],[16,42,62,74,80,80,79,75,64,46,28,12]);dp=lambda u:float(np.interp(u,*DP));NOSE=[1-.14*(1-t)**1.7 for t in np.linspace(0,1,9)[1:-1]] if lod<1 else [.91,.945,.975,.992];sm=lambda u:float(np.interp(u,[um,.75,.93,1],[31,27,17,6]));u1=um+.022;X0=float(CARD(700.))-9;pt=lambda u,q:np.stack([s*(X0-q[:,0]),0*q[:,0]+ya+(yb-ya)*u,q[:,1]],1)
 with pruned((.2,.5,.9,1.5)[lod],turn=.93,edge=.06,thin_=.012):lowpanel(s,n,P,Y,ya,ym_,yb,zs,dp,sm,u1,X0)
 S_=[]
 for u in(u1+.0035,u1+.006,*np.linspace(u1+.04,.86,_n(6,4,2)),*NOSE,.998):
  k=.93 if u<u1+.004 else 1;e=dp(u);t_=zs(u);S_.append(pt(u,rounded(np.array([(-5,t_-sm(u)+1.),(e*(.5+.5*k),t_-sm(u)+1.),(e*(.5+.5*k),t_-(1-k)*12),(-5,t_-(1-k)*12)],float),[.5,.7,min(15,e*.42,(sm(u)-1)*.8),.5],_n(5,3,1))))
 PL=np.array(S_);HO=[]
 u_y=lambda px:(Y(px)-ya)/(yb-ya);top_=lambda px,w:A(s*(X0-dp(u_y(px))*w),Y(px),zs(u_y(px)))
 def loc(px,w):x_=unit(top_(px+6,w)-top_(px-6,w));w_=A(-s,0,0);f=Fr(top_(px,w),x_,unit(w_-x_*(w_@x_)));return f if f.z[2]>0 else Fr(f.o,f.x,-f.y)
 K=[(613,.38,90,19.,9.),(655,.38,90,19.,7.4),(682,.21,0,21.,10.),(727,.21,0,21.,10.),(693,.54,0,21.,10.),(738,.54,0,21.,10.)] if s>0 else [(611,.38,90,19.,9.),(700,.38,0,21.,10.)]
 for j,(px,w,an,a_,b_) in enumerate(K):
  f=loc(px,w);v=radians(an+(14 if an else -7)*(1 if f.x[1]<0 else -1));cs,sn=cos(v),sin(v);h=Fr(f.o,f.x*cs+f.y*sn,f.y*cs-f.x*sn);HO.append(well(f'switchwell{n}{j}',h,a_,b_));rocker(f'switchkey{n}{j}',h.at(0,0,-2.4),a_,b_)
 if s>0:f=loc(789,.40);print('MIRROR NORMAL',f.z.round(3).tolist()) if lod<1 else None;v=radians(-14)*(1 if f.x[1]<0 else -1)*(1 if f.y[0]*s<0 else -1);cs,sn=cos(v),sin(v);mirrorpad(f'mirrorkey{n}',(fm:=Fr(f.o,f.x*cs-f.y*sn,f.y*cs+f.x*sn)),n);e_=1. if np.cross(fm.x,fm.y)@fm.z>0 else -1.;o=rnd(np.array([((v-1445)*.0478,(407-u)*.0478*e_) for u,v in((80,1040),(735,1040),(737,1330),(672,1820),(148,1820),(78,1330))][::-1],float),[6]*6,2);HO.append(fm(o[:-1,0],o[:-1,1],0*o[:-1,0]))
 # the plate: a shell round the front, under and at both ends; its flat top is one face with the openings of the keys cut through it
 zt_=PL[:,:,2].max(1);q0=PL[0,:-1];ix=np.nonzero(q0[:,2]>zt_[0]-.01)[0];d_=np.abs(q0[ix,0]-s*X0);ia,ib=int(ix[d_.argmax()]),int(ix[d_.argmin()]);N_=len(q0);run=[(ib+k)%N_ for k in range((ia-ib)%N_+1)];run=run if len(run)>3 else [(ib-k)%N_ for k in range((ib-ia)%N_+1)]
 with part(f'switchplate{n}',3):
  _,c=sheet('w','trimgrey',PL[:,run],'Trim',(.7,1.2,2.2,3.)[lod],'u',1.,(7,6));rr=thin(PL[:,[ia,ib]],TOL[lod]*(.7,1.2,2.2,3.)[lod]);W=np.concatenate([PL[:,ia],PL[::-1,ib]]);U=np.stack([W[:,1],-s*W[:,0]],1);H=[]
  for h in HO if lod<1 else ():
   h=h.copy();h[:,2]=[zs((v-ya)/(yb-ya)) for v in h[:,1]];H.append((h,np.stack([h[:,1],-s*h[:,0]],1)))
  poly('t','trimgrey',W,U,H,'Trim')
  for i_,nm in((0,'a'),(-1,'b')):q=PL[i_][:-1];poly(nm,'trimgrey',q,np.stack([q[:,0],q[:,2]],1),[],'Trim')
 if lod<1:
  from itertools import combinations as _cb
  for (i_,p_),(j_,q_) in _cb(enumerate(HO),2):
   dd=np.linalg.norm(p_[:,None]-q_[None],axis=2).min()
   if dd<1.5:print('HOLES TOO CLOSE',n,i_,j_,round(float(dd),2))
 # raised scuff field on the outside of the pocket
 laidon(f'kickfield{n}','trimgrey',P((215,862),(449,838),(749,781),(925,729),(939,748),(919,771),(839,802),(589,861),(269,909),(232,906)),[16,60,60,10,10,24,60,60,20,16],LOWD-1.2,4.,s,1.6,upto=2)
 if s>0: # trunk release in the driver's pocket: button in its block, and the blank cover beside it
  c=P((703,732),(748,726));z_=c[:,1].mean()+6;at=lambda y,d,z:A(s*(float(CARD(z))-9-d),y,z);box(f'releaseblock{n}','trimgrey',at(c[0,0],-4,z_),30,44,20,4,mat='Trim',x=(0,-s,0),y=(0,0,1),top=.9,edge=1.5);disc(f'releasering{n}','switchblack',at(c[0,0],16,z_+4),[(12.,-1),(12.,1.4),(11.2,2.6),(9.6,3.),(8.4,2.4),(8.1,1.4),(8.1,-.6),(0,-.6)] if lod<2 else [(12.,-1),(11.2,2.6),(6.,2.6)],(-s,0,0),20,mat='Trim',tol=.6,upto=2);disc(f'releasebutton{n}','switchblack',at(c[0,0],16,z_+4),[(7.3,-.8),(7.3,4.6),(6.2,5.8),(0,5.8)],(-s,0,0),20,mat='Trim',tol=.6,upto=2);box(f'releasecover{n}','trimgrey',at(c[1,0],-6,z_),42,48,18,4,mat='Trim',x=(0,-s,0),y=(0,0,1),top=.94,edge=1.5)
 # red courtesy lamp: frame and ribbed lens
 c=LQ.mean(0);laidon(f'doorlampseal{n}','rubber',c+(LQ-c)*np.array([1.09,1.06]),3.6,LOWD-3.6,1.9,s,.2,upto=1);laidon(f'doorlamp{n}','lampred',LQ,3,LOWD-4.6,3.,s,1.1)
 y,z=P((209,300))[0];y=float(y);z=float(TOPZ(y));X_=s*(float(CARD(930))+4);disc(f'lockgrommet{n}','plastic',A(X_,y,z+2.4),([(11,-3),(11,.6),(10.4,1.2),(9.6,1.),(8.4,-1.4),(6.9,-1.4),(6.6,1.6),(6.,2.2),(5.4,1.6),(5.4,-1.),(0,-1.)] if lod<1 else [(11,-3),(10.6,1.2),(6.4,1.2),(0,1.2)]),(0,0,1),18,mat='Trim',tol=.6,upto=1);disc(f'lockknob{n}','plastic',A(X_,y,z+2.4),[(4.9,-1.),(4.8,8),(4.5,17),(4.1,20.),(2.9,22.2),(0,22.9)],(0,0,1),16,mat='Trim',tol=.5,upto=1)
def offs(L,d):
 "Closed outline moved inward, every side by its own distance: sides i to i+1 by d[i]."
 P=np.asarray(L,float)[:-1];d=np.broadcast_to(np.asarray(d,float),(len(P),));e=unitrows(np.roll(P,-1,0)-P);n=np.stack([-e[:,1],e[:,0]],1);o=[]
 for i,p in enumerate(P):
  a,b=n[i-1],n[i];c=a[0]*b[1]-a[1]*b[0];o.append(p+(np.linalg.solve([a,b],[d[i-1],d[i]]) if abs(c)>.17 else unit(a+b)*(d[i-1]+d[i])/2))
 return np.array(o+o[:1])
def rolled(name,kind,L,d,z0,z1,fr,mat,holes=(),flat=.18):
 "Moulded cover: straight wall, then rolled over into a level top, each side by its own width d. The underside takes hardly any texture."
 L=np.asarray(L,float);d=np.asarray(d,float)
 if lod:J=thin(np.c_[L,0*L[:,0]][:,None],(0,.25,.9,2.5)[lod]);d=np.array([d[a:b].max() for a,b in zip(J,J[1:])]);L=L[J]
 S=[(0,0.)]+([(.30,.55),(1,1.)] if lod<1 else [(1,1.)]);dv=np.append(np.maximum(d,np.roll(d,1)),max(d[0],d[-1]))
 R=[fr(L[:,0],L[:,1],z0)]+[fr(q[:,0],q[:,1],z1-.8*dv*(1-v)) for u,v in S for q in[offs(L,d*u) if u else L]];I=offs(L,d) if lod<3 else L
 if lod>2:R=[fr(L[:,0],L[:,1],z0),fr(L[:,0],L[:,1],z1)]
 with part(name):
  sheet('edge',kind,np.array(R),mat,1.,'u',1.,(len(R),4),rows=range(len(R)),cols=range(len(L)),even=True);H=[]
  for i,k in enumerate(holes if lod<2 else ()):k=np.asarray(k,float);sheet(f'h{i}',kind,np.array([fr(k[:,0],k[:,1],z0),fr(k[:,0],k[:,1],z1)]),mat,1.,'u',1.,(2,5),cols=range(len(k)));H.append(k[:-1])
  poly('low',kind,fr(L[:-1,0],L[:-1,1],z0),L[:-1],[(fr(k[:,0],k[:,1],z0),k) for k in H],mat,'u',flat);poly('top',kind,fr(I[:-1,0],I[:-1,1],z1),I[:-1],[(fr(k[:,0],k[:,1],z1),k) for k in H],mat,'u',1.)
def keylock(n,f,c):
 "Lock cylinder sunk in the dished hole of the handle: its face 3 mm down, a round window with the spring shutter behind it, and the slot for the key cut 5 mm deeper: level, 9.6 x 2.6 mm (blade 8.4 x 2.1), running into the crescent gap at the shutter's free edge. Place and hole from cd00.jpg, face from a pair of door cylinders of this maker."
 N=(24,16,8,8)[lod];a=np.linspace(0,2*pi,N+1);g=lambda P,z:f(c[0]+P[:,0],c[1]+P[:,1],z);ci=lambda r:r*np.stack([np.cos(a),np.sin(a)],1);far=lod>1
 with part(f'keycylinder{n}',2,face=f.z):
  W=ci(5.7);t=np.linspace(-.80,.80,9 if lod<1 else 5);q=5.4;o=q*np.stack([np.cos(t),np.sin(t)],1);i=lambda v:np.stack([q*np.cos(v)-.9*np.maximum(0,1-(v/.80)**2),q*np.sin(v)],1);v0=np.arcsin(1.3/q)
  lo=i(np.linspace(-v0,-.80,4 if lod<1 else 3))[:-1];up=i(np.linspace(.80,v0,4 if lod<1 else 3))[1:];S=np.concatenate([[(-3.9,-1.3)],lo,o,up,[(-3.9,1.3),(-4.6,.65),(-4.6,-.65)]]);S=np.concatenate([S,S[:1]])
  if far:sheet('dish','trimblack',np.array([g(ci(8.),12.4),g(ci(7.4),12.8)]),'Body',1.,'u',1.,(2,8),cols=range(N+1),even=True);poly('shutter','keysteel',g(W[:-1]*1.3,12.8),W[:-1]*1.3,[],'Body','u',2.)
  else:
   sheet('dish','trimblack',np.array([g(ci(8.),12.9),g(ci(7.1),12.4),g(ci(6.6),10.9)]),'Body',1.,'u',1.,(3,8),rows=(0,1,2),cols=range(N+1),even=True)
   poly('cap','keysteel',g(ci(6.6)[:-1],10.9),ci(6.6)[:-1],[(g(W[:-1],10.9),W[:-1])],'Body','u',2.);sheet('well','keysteel',np.array([g(W,10.9),g(W,10.4)]),'Body',1.,'u',1.,(2,8),cols=range(N+1))
   poly('shutter','keysteel',g(W[:-1],10.4),W[:-1],[(g(S[:-1],10.4),S[:-1])],'Body','u',2.);sheet('slot','keysteel',np.array([g(S,10.4),g(S,5.4)]),'Body',1.,'u',1.,(2,8),cols=range(len(S)));poly('floor','plasticdark',g(S[:-1],5.4),S[:-1],[],'Body','u',.6)
def outhandle(k,n,s):
 "Outside handle: smooth C-shaped cover, the hinged grip level with it and only a thin gap between, open below for the fingers; dished keyhole at the rear end of the front doors. Traced from cd00.jpg enlarged seven times (0.14 mm a pixel), its lean taken out."
 px,py=dict(F=(1032,613),R=(1338,608))[k];p=side(Yp(px),Zp(px,py));f=Fr(p*[s,1,1]+A(-s*2.5,0,0),(0,-1.,0),(0,0,1)) # x towards the front of the car
 q=lambda *L:np.array([((x-820)*.14,(h-171)*.14) for x,h in L]);O=q((75,0),(75,322),(400,335),(700,341),(1000,333),(1200,315),(1350,278),(1450,224),(1530,162),(1572,98),(1552,30),(1452,0));I=q((474,0),(474,206),(700,213),(900,212),(1100,200),(1250,177),(1350,138),(1420,82),(1446,0))
 nc=(4,2,1,1)[lod];O=curve_(O,2,10,nc);I_=curve_(I,2,8,nc);nr=_n(5,3,1);m=np.array([1,1.])
 if f.z[0]*s<0:f=Fr(f.o,-f.x,f.y);m=np.array([-1,1.])
 rad=lambda P,v:[next((r for q_,r in v if np.abs(np.array(q_)-p_).max()<1e-6),0) for p_ in P];ro=[(q((75,0))[0],7),(q((75,322))[0],9),(q((1552,30))[0],3)];ri=[(q((474,206))[0],6)]
 def ccw(L):L=np.asarray(L)*m;a=(L[:-1,0]*L[1:,1]-L[1:,0]*L[:-1,1]).sum();return L if a>0 else L[::-1]
 rn=lambda L,v:rnd(L,rad(L,v),nr) if lod<3 else np.concatenate([L,L[:1]]);C=np.concatenate([O,I_[::-1]]);C=ccw(rn(C,ro+ri));J=ccw(rn(I_,ri));w=J[:-1]
 near=lambda P:np.array([min(float(np.linalg.norm(x-(a_+(b_-a_)*np.clip(((x-a_)@(b_-a_))/((b_-a_)@(b_-a_)),0,1)))) for a_,b_ in zip(J[:-1],J[1:])) for x in (P[:-1]+P[1:])/2]);low=lambda P:np.abs((P[:-1,1]+P[1:,1])/2-q((0,0))[0,1])<.05
 back=ccw(rn(np.concatenate([O,q((1446,0),(1430,72),(474,72),(474,0))]),ro))
 flat_(f'handlegasket{k}{n}','rubber',offs(back,-.9),4,f,mat='Body',b=.6);cy=q((243,165))[0]*m;a_=np.linspace(0,2*pi,(24,16,8,8)[lod]+1);kh=[cy+8.*np.stack([np.cos(a_),np.sin(a_)],1)] if k=='F' else []
 rolled(f'handlepad{k}{n}','trimblack',C,np.where(near(C)<.05,.5,4.),3.8,12.5,f,'Body',kh)
 e=unitrows(np.diff(J,axis=0));F_=offs(J,np.where(low(J),0,1.+.8*np.abs(e[:,0])));rolled(f'handleflap{k}{n}','trimblack',F_,np.where(low(F_),3.,.5),5.5,12.5,f,'Body')
 if k=='F':keylock(n,f,cy)
def scoop(P,k):
 "The skin of a door with the finger room pressed in below the outside handle: extra rows and columns there, then the dip."
 px,py=dict(F=(1032,613),R=(1338,608))[k];y0,z0=float(Yp(px))-9,float(Zp(px,py))-31;zz=P[:,P.shape[1]//2,2];yy=P[np.argmin(abs(zz-z0)),:,1];R=np.interp([z0+d for d in(-31,-24,-14,0,16,30)],zz,np.arange(len(zz)));C=np.interp([y0+d for d in(-70,-62,-50,-24,24,50,62,70)],yy,np.arange(len(yy)))
 def more(P,I,ax):
  n=P.shape[ax];t=np.array(sorted({*range(n),*[round(float(v),4) for v in I if min(abs(v-round(v)),1)>.02]}));i=np.clip(t.astype(int),0,n-2);w=t-i;w=w.reshape([-1 if q==ax else 1 for q in range(3)]);return np.take(P,i,ax)*(1-w)+np.take(P,i+1,ax)*w
 P=more(more(P,R,0),C,1);h=P.shape[0]-3;Q=side(P[:h,:,1],P[:h,:,2]);P[:h]=np.where(np.isfinite(Q),Q,P[:h]);st=lambda v:np.clip(v,0,1)**2*(3-2*np.clip(v,0,1));qa=np.maximum(abs(P[...,1]-y0)-40,0);qb=np.maximum(z0-1-P[...,2],0);d=15*st((30-np.hypot(qa,qb))/19);d=np.where(P[...,2]>z0+34,0,d);P[...,0]-=d*np.clip((z0+34-P[...,2])/6,0,1);return P
def edgeplane(k,s,z0,a,b,hinge=False):
 "Flat part of the pressing on a door's edge near the height z0: its middle and the direction it faces, so that what is bolted there lies on it."
 P=scoop(doorgrid(a,b),k);full,_,cut=ringline(k,P);i,j=(0,cut[1]) if hinge else (cut[2],cut[3]);q=np.concatenate([full[2,i:j],full[3,i:j]]);q=q[abs(q[:,2]-z0)<50];c=q.mean(0);nn=np.linalg.svd(q-c)[2][2];nn=nn*np.sign(nn[1])*(-1 if hinge else 1);c=c+nn*((q-c)@nn).max();return c*[s,1,1],nn*[s,1,1]
LZ=dict(F=655.,R=828.)
MOUTH=[(130,72),(150,76),(220,92),(243,102),(252,118),(245,132),(225,143),(165,155),(128,165),(121,158),(128,148),(130,100)] # traced on the photo of the latch in the door's edge (single/latchmouth.png, .32 mm a pixel), clockwise from the cabin side
def latchframe(k,s,a,b):
 "Frame on the door's edge at the latch: x up, z out of the edge; e the side of the cabin; and the way from the photo to it."
 p,w=edgeplane(k,s,LZ[k],a,b);x=unit(A(0,0,1)-w*w[2]);f=Fr(p,x,np.cross(w,x));e=1 if f.y[0]*s<0 else -1;return f,(lambda q:np.array([((115-v)*.32,((190-u)*.32+21)*e) for u,v in q],float))
def latchhole(k,s,a,b,edge=None):
 f,g=latchframe(k,s,a,b);L=g(MOUTH);L=L if (L[:,0]*np.roll(L[:,1],-1)-np.roll(L[:,0],-1)*L[:,1]).sum()>0 else L[::-1];return f,rnd(L,[2.5]*len(L),_n(3,1,1))
def latch(k,n,s,z,a,b):
 "What shows of the latch: the gold-lined mouth sunk into the painted edge, the fork and its stop inside, three cross-slot screws in the edge."
 f,o=latchhole(k,s,a,b);g=latchframe(k,s,a,b)[1];c=o[:-1].mean(0);at=lambda q,h:f(q[:,0],q[:,1],h)
 if lod<2:
  with part(f'latch{k}{n}',face=f.z):
   R_=[(1.,.0),(1.,-2.),(.93,-3.2),(.90,-15.)] if lod<1 else [(1.,0.),(.90,-15.)];sheet('w','goldzinc',np.array([at(c+(o-c)*q,h) for q,h in R_]),'Mech',.2,'u',1.2,(len(R_),6),rows=range(len(R_)),cols=range(len(o)),even=True);poly('f','goldzinc',at((c+(o-c)*.90)[:-1],-15.),(c+(o-c)*.90)[:-1],[],'Mech')
  q=g([(139,92),(165,96),(196,108),(200,118),(178,121),(160,117),(150,126),(139,122)]);flat_(f'latchfork{k}{n}','castiron',soft_(q,[1,2,3,2,2,2,2,1]) if lod<2 else np.concatenate([q,q[:1]]),4. if lod<2 else 9.,f.at(0,0,-14. if lod<2 else -17.),mat='Mech',b=.5 if lod<2 else 0,upto=2);q=g([(136,132),(152,130),(158,138),(150,147),(136,148)]);flat_(f'latchslot{k}{n}','plastic',soft_(q,1.5) if lod<2 else np.concatenate([q,q[:1]]),7. if lod<2 else 9.,f.at(0,0,-14.5),mat='Mech',b=.6 if lod<2 else 0,upto=2)
 else:
  with part(f'latch{k}{n}',face=f.z):poly('f','plasticdark',at(o[:-1],.6),o[:-1],[],'Mech')
  if lod<3:
   for nm,kd,Q_ in(('fork','castiron',[(139,92),(196,108),(178,121),(139,122)]),('slot','plastic',[(136,132),(155,131),(150,147),(136,148)])):flat_(f'latch{nm}{k}{n}',kd,soft_(g(Q_),1.),1.2,f.at(0,0,.2),mat='Mech',b=0,upto=2)
 for j,q in enumerate(g([(183,30),(306,58),(175,238)])):torx(f'latchscrew{k}{n}{j}',f.at(q[0],q[1],0.))
def torx(name,f):
 "Flat screw head with a star socket, as in the door's edge on single/latchmouth.png."
 stamp_(name,f,8.2,'boltzinc');t=np.linspace(0,2*pi,19);st=2.9+.55*np.cos(6*t)
 with part(name,1),on('Mech'):
  if lod<1:sheet('h','boltzinc',np.array([f(r*np.cos(t),r*np.sin(t),z) for r,z in((8.2,-.4),(7.7,1.1),(st,1.1),(st*.94,-1.2))]),'Mech',.1,'u',1.4,(4,12),rows=range(4));poly('b','plasticdark',f(st[:-1]*.94*np.cos(t[:-1]),st[:-1]*.94*np.sin(t[:-1]),-1.2),np.stack([st[:-1]*np.cos(t[:-1]),st[:-1]*np.sin(t[:-1])],1),mat='Mech')
  else:turn('h','boltzinc',[(8.2,-.4),(7.7,1.1),(0,1.1)],f,12,tol=1.2)
def rearcard(s,n,a,b,y0,y1):
 """Rear door card, traced from the photo of a rear door of this car (single/rearcard_whole.png): pressed band, separate lower moulding, plate over the ashtray hole, inside handle, armrest in two parts with pull cup and finger recess,
 carpeted field, and the bare pressing where the card is cut back along the wheel arch. Police parts: plug in the key's hole, mesh plate over the carpet as on the game's door."""
 P=rearmap(a,b);cs=lambda *q:P(*q)
 laidon(f'padA{n}','vinylgrey',cs((200,284),(1118,321),(1082,364),(206,330)),[5,8,44,5],0,4.,s,2.6);laidon(f'padB{n}','vinylgrey',cs((206,297),(1088,333),(1072,352),(208,318)),[3,5,24,3],3.6,1.8,s,1.4,upto=1)
 QH=rearhandle(a,b);laidon(f'cardlow{n}','trimgrey',cs((206,386),(592,396),(640,414),(662,470),(1186,496),(1100,574),(905,812),(872,842),(832,856),(430,838),(335,808),(282,770),(248,690)),[6,30,30,10,8,30,30,25,20,40,40,40,30],0,4.2,s,1.6,[(QH[4:],[11]*4)])
 laidon(f'ashplate{n}','trimgrey',cs((228,401),(392,408),(400,477),(234,470)),6,0,5.6,s,1.2,upto=2);laidon(f'ashlid{n}','trimgrey',cs((240,411),(380,416),(388,468),(245,461)),4,4.4,2.4,s,.9,upto=1)
 inhandle(n,QH,s)
 # armrest: u from the front tip to the rear end
 TP=P((236,492),(330,498),(600,508),(660,506),(900,500),(1118,502));ya,yb=float(TP[0,0]),float(TP[-1,0]);zs=lambda u:float(np.interp(ya+(yb-ya)*u,TP[:,0],TP[:,1]))
 LO=P((236,506),(300,560),(450,625),(700,661),(960,671),(1050,625),(1118,530));LU=(LO[:,0]-ya)/(yb-ya);TU=np.interp(LO[:,0],TP[:,0],TP[:,1]);E=([0,.03,.1,.22,.42,.8,.92,.97,1],[8,26,50,68,78,76,56,34,10]);H_=(LU,np.maximum(TU-LO[:,1],10)*.86);U_=lambda px:(float(P((px,540))[0,0])-ya)/(yb-ya);um=U_(600)
 armbody(f'armfront{n}','trimgrey',s,ya,yb,zs,E,H_,0,um-.003,None,12);armbody(f'armpad{n}','vinylgrey',s,ya,yb,zs,E,H_,um+.003,1,(U_(722),U_(872)),13,(U_(690),U_(872)))
 # plug in the hole of the window key, on the sloping top of the front part
 X0=float(CARD(700.))-9;u=U_(442);f=Fr(A(s*(X0-float(np.interp(u,*E))*.45),ya+(yb-ya)*u,zs(u)),(0,1.,0),(-s,0,0));f=f if f.z[2]>0 else Fr(f.o,f.x,-f.y);o=loopz(STAD(21,10.5,_n(7,5,3)));R_=[(1,-3.),(1,1.),(.9,1.9)]
 with part(f'blank{n}',2,face=f.z):sheet('w','switchblack',np.array([f(o[:,0]*k,o[:,1]*k,z) for k,z in R_]),'Trim',.3,'u',1.2,(3,5),rows=range(3),even=True);J=thin(np.array([f(o[:,0]*.9,o[:,1]*.9,1.9)]).transpose(1,0,2),TOL[lod]*.3)[:-1];poly('t','switchblack',f(o[J,0]*.9,o[J,1]*.9,1.9),o[J]*.9,[],'Trim')
 # carpet field and the mesh plate bolted over it
 F_=cs((264,668),(885,722),(930,748),(884,812),(826,838),(432,822),(335,793),(280,745));laidon(f'kickfield{n}','carpet',F_,[14,14,22,26,24,40,34,30],0,4.4,s,1.6);c=F_.mean(0);K=c+(F_-c)*.95;laidon(f'kickplate{n}','cagemesh',K,[12,12,20,24,22,38,32,28],3.6,2.6,s,.8)
 B_=cs((290,686),(470,701),(670,718),(868,736),(872,800),(640,819),(450,810),(325,768));fr_,q_,g_=face_(K,s,5.6,0.)
 for j,p in enumerate(g_(B_)):bolt(f'kickbolt{n}{j}',fr_.at(p[0],p[1],0.),10,6,False,'boltzinc',0)
 # the bare pressing in the corner the card leaves open
 zz=np.array([KB-4,364,400,440,480,520,560,600,640,680,720,760,800,840,870]);zt=lambda f_:float(TOPZ(float(f_(np.array(880.)))))-13;ea,eb=rearedges(a,b);zb,za_=np.append(zz,zt(b)),np.append(zz,zt(a));L=np.concatenate([np.stack([b(zb)-26,zb],1),np.stack([a(za_)+22,za_],1)[::-1]]);zi=np.clip(zz,KB+28,846);h=np.concatenate([np.stack([eb(zi)-26,zi],1),np.stack([ea(zi)+18,zi],1)[::-1]]);laidon(f'cornerpress{n}','jamb',L,0,-17,3,s,0,[(h,0)],back=0.)
 y,z=P((345,92))[0];y=float(y);z=float(TOPZ(y));X_=s*(float(CARD(930))+4);disc(f'lockgrommet{n}','plastic',A(X_,y,z+2.4),([(11,-3),(11,.6),(10.4,1.2),(9.6,1.),(8.4,-1.4),(6.9,-1.4),(6.6,1.6),(6.,2.2),(5.4,1.6),(5.4,-1.),(0,-1.)] if lod<1 else [(11,-3),(10.6,1.2),(6.4,1.2),(0,1.2)]),(0,0,1),18,mat='Trim',tol=.6,upto=1);disc(f'lockknob{n}','plastic',A(X_,y,z+2.4),[(4.9,-1.),(4.8,8),(4.5,17),(4.1,20.),(2.9,22.2),(0,22.9)],(0,0,1),16,mat='Trim',tol=.5,upto=1)

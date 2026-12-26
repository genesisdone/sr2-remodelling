"""Wall diagnostic station of the ward: gauge, cuff basket and instrument transformer on one board. Millimetres; wall at y 0, front toward -y, board bottom at z 0.
Not in the original game (our ward addition). Built after a Welch Allyn 767 transformer set with a Tycos 767 wall gauge."""
exec(compile((K/'steel_file.py').read_text(encoding='utf8'),'steel_file.py','exec'))
from contextlib import contextmanager
@contextmanager
def onto(m):
 global M0
 a,M0=M0,m;yield;M0=a
def _on(f):
 "Builders use the sheet that is current when they are called."
 import inspect
 i=list(inspect.signature(f).parameters).index('mat')
 def g(*a,**k):
  if len(a)<=i:k.setdefault('mat',M0)
  return f(*a,**k)
 return g
along,sheet,plate=_on(along),_on(sheet),_on(plate)
def pol(name,kind,P,q,holes=(),dens=1.):poly(name,kind,P,q,holes,mat=M0,dens=dens)
def flat(name,kind,fr,L,z=0,holes=(),dens=1.):q=np.asarray(L,float);pol(name,kind,fr(q[:,0],q[:,1],z),q,[(fr(np.asarray(h)[:,0],np.asarray(h)[:,1],z),np.asarray(h)) for h in holes],dens)
B=Fr((0,0,0),(1,0,0),(0,0,1)) # x to the right, up, out from the wall
P3=lambda x,z,c:np.stack(np.broadcast_arrays(np.asarray(x,float),-np.asarray(c,float),np.asarray(z,float)),-1)
CR='cream';BK='black';CH='chrome';CO='cord'
nn=lambda *a:a[min(lod,len(a)-1)]
def arc(cx,cy,r,a0,a1,n):t=np.radians(np.linspace(a0,a1,n+1));return np.stack([cx+r*np.cos(t),cy+r*np.sin(t)],1)
def smooth(C,m=10):
 C=np.asarray(C,float);V_=np.vstack([2*C[0]-C[1],C,2*C[-1]-C[-2]]);Q=[]
 for i in range(1,len(V_)-2):
  a,b,c,d=V_[i-1:i+3]
  for t in np.arange(m)/m:Q.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
 return np.array(Q+[C[-1]])
def even(P,n):d=np.concatenate([[0],np.linalg.norm(np.diff(P,axis=0),axis=1).cumsum()]);t=np.linspace(0,d[-1],n);return np.stack([np.interp(t,d,P[:,k]) for k in range(3)],1),d[-1]
def wire(name,kind,P,r,n=(12,5,4,3),tol=1.,dens=1.,caps=True):P=np.asarray(P,float);along(name,kind,circle(r,n=n[0]),P,frames(P)[1],tol=tol,least=(2,nn(*n)+1),dens=dens,caps=caps)
def frames(P):
 T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];x=unit(np.cross(T[0],[.3,.9,.1]));X=[]
 for t in T:x=unit(x-t*(x@t));X.append(x)
 X=np.array(X);return T,X,np.cross(T,X)
def coil(name,P,R,deep,pitch,n=10,wr=2.3):
 "Tightly wound cord as one helical skin: ridge and valley lines run round the cord like the real turns; a few open turns of bare wire at both ends."
 L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum();Q,_=even(P,int(L)+1);T,X,Y=frames(Q);o=min(40.,.12*L) if lod<1 else 0.
 K_,n=(3,n) if lod<1 else (2,6 if name[0]=='g' else 5);pitch=pitch*(1 if lod<1 or name[0]=='g' else 1.9);o=min(40.,.12*L) if lod<2 else 0.
 at=lambda s,A:np.stack([np.interp(s,np.arange(len(Q))*L/(len(Q)-1),A[:,k]) for k in range(3)],-1)
 if lod<2:
  N=int((L-2*o)/pitch);k=np.arange(K_*N+1)[:,None];th=np.linspace(0,2*np.pi,n+1)[None];s=o+pitch*(k//K_+np.array([0,.27,.73] if K_>2 else [0,.5])[k%K_]+th/(2*np.pi))*(L-2*o)/((N+1)*pitch);r=np.where(k%K_==0,R-deep,R);r=np.where((k<1)|(k>K_*N-1),R*.12,r)
  C=at(s.ravel(),Q)+r.repeat(n+1,1).ravel()[:,None]*(np.cos(np.broadcast_to(th,s.shape)).ravel()[:,None]*at(s.ravel(),X)+np.sin(np.broadcast_to(th,s.shape)).ravel()[:,None]*at(s.ravel(),Y));C=C.reshape(len(k),n+1,3);dy=np.r_[0,np.linalg.norm(np.diff(C,axis=0),axis=2).mean(1).cumsum()];J=[K_*round(j*N/max(1,int(np.ceil(dy[-1]/380)))) for j in range(max(1,int(np.ceil(dy[-1]/380)))+1)]
  for j,(g0,g1) in enumerate(zip(J,J[1:])):sheet(f'{name}c{j}','coil',C[g0:g1+1],tol=.02,least=(g1-g0+1,n+1),dens=.9,flat=np.stack([np.broadcast_to(np.linspace(0,2*np.pi*(R-.35*deep),n+1),(g1-g0+1,n+1)),np.repeat((dy[g0:g1+1]-dy[g0])[:,None],n+1,1)],-1))
  for e,(a,b) in enumerate(((0,1),(K_*N,K_*N-1))): # close the step where the skin begins and ends
   X_=C[a:a+K_+1,0] if not e else C[a-K_:a+1,n];Y_=np.linspace(X_[0] if not e else X_[-1],C[1,n] if not e else C[K_*N-1,0],K_+1);Y_=Y_ if not e else Y_[::-1];q=np.array([X_,Y_])
   for g in(0,1):sheet(f'{name}{"ef"[lod]}{e}{g}','coil',q[:,::-1]+.12*T[0 if not e else -1] if g else q,tol=.01,least=(2,K_+1),dens=.5)
  for e,(a,b) in enumerate(((0.,o+pitch*.6),(L-o-pitch*.6,L))):
   G_=lod<1 or name[0]=='g';t=np.linspace(0,1,28 if lod<1 else 20 if G_ else 13);s=a+(b-a)*t;f=(b-s)/(b-a) if e else (s-a)/(b-a);rr_=(R-wr)*sat_((1-f)*0+np.minimum(f*4,1));w=2*np.pi*(3.1 if G_ else 1.6)*t;wire(f'{name}{"wx"[lod]}{e}',CO,at(s,Q)+(rr_*np.cos(w))[:,None]*at(s,X)+(rr_*np.sin(w))[:,None]*at(s,Y),wr,(8,4),tol=.3 if lod<1 else .9,caps=False)
 else:
  if name[0]!='g':Q=np.vstack([Q[:1]-7*unit(Q[1]-Q[0]),Q,Q[-1:]+7*unit(Q[-1]-Q[-2])])
  W_=lambda i,q:np.asarray(q)*np.clip((min(i,len(Q)-1-i)-14)/8,.3,1) if name[0]=='g' else np.asarray(q) # bare turns at both ends
  along(name+'c','coil',circle(R-deep*.25,n=8),Q,frames(Q)[1],scale=W_,tol=nn(1.,1.6,1.4,1.2),least=(6,nn(7,7,5,5)),dens=.9)
sat_=lambda a:np.clip(a,0,1)
def asclose(f,*a,**k):
 'This piece as its close level has it, holes and all.'
 global lod
 l,lod=lod,min(lod,1);f(*a,**k);lod=l
def board():
 L=lambda d:rr(822-2*d,342-2*d,12-d,4)+[0,171];F=1.2
 with part('board',orient=False):
  loops('edge','band',[(L(0),3),(L(0),19-F)]+([(L(F),19)] if F else []),B,tol=(.05,.3,.5,.8)[lod],corners=False);H=[circle(2.2,x,z,8)[::-1] for x,z in((372,214),(372,128))];flat('face','board',B,L(F)[:-1],19,[q[:-1] for q in H],.62)
  for i,q in enumerate(H):q=q[::-1];loops(f'hole{i}','dark',[(q,19),(q,12)],B,tol=(.05,.3,.5,.8)[lod],corners=False);flat(f'pit{i}','dark',B,q[:-1],12)
 for i,(x,z) in enumerate(((-389,22),(389,22),(-389,320),(389,320))):
  if i==1:screw('board_screw',B.at(x,z,19,24),4.,2.,'zinc');continue
  with part(f'cap{i}',1,share='cap0' if i else None):turn('c','cap',[(6.6,0),(6.6,1.2),(5.2,2.9),(2.6,3.9),(0,4.1)],B.at(x,z,19),14,tol=.9)
def gauge():
 g=B.at(-308,214,0,-.8);bk=g;g=B.at(-308,214,22,-.8);n=4;R=lambda w,r:rr(w,w,r,n)
 with part('gauge_arm',3,orient=False):
  # cuff holder of the wall model, open on top, screwed through its back; the gauge sits on its front
  hf=Fr(bk(0,-6,45.5),g.x,-g.z);R_=lambda w,d,r:rr(w,d,r,(3,2,1,1)[lod]);loops('a',CR,[(R_(138,51.4,4),-57),(R_(140,53,4.6),-55.4),(R_(151,53,4.6),55.6),(R_(150,52,4),57),(R_(144,46.6,2.4),57),(R_(143,45.6,2),56),(R_(136,45.6,2),-40)],hf,tol=(.05,.3,.5,.8)[lod],corners=False)
  flat('u',CR,Fr(hf(0,0,-57),-hf.x,hf.y),(R_(138,51.4,4)*[-1,1])[:-1][::-1],0,dens=.6);flat('i',CR,hf,R_(136,45.6,2)[:-1],-40,dens=.6)
 for i,(x,z) in enumerate(((-29.5,33),(29.5,-33))):screw(f'arm_screw{i}',bk.at(x,z,22.7,40*i),3.8,2.,'zinc')
 if lod<3: # raised border on both cheeks of the holder
  for e in(-1,1):
   with part(f'arm_side{(e+1)//2}',2,share='arm_side0' if e>0 else None):asclose(plate,'p',CR,rr(40,88,3,2 if lod<2 else 1),1.8,Fr(bk(e*(72.4 if lod<2 else 72.9),-4,45.5),-g.z*e,unit(np.array(g.y)+np.array(g.x)*e*.05)),.6,holes=[rr(28,74,2,2 if lod<2 else 1)[::-1]])
 with part('gauge',orient=False):
  rows=[(R(150,8),48),(R(152,8),49.5),(R(170,8),62),(R(178,8),65),(R(178,8),84.6),(R(177,7.6),86.6),(R(174.5,7),88),(R(160,4),88),(R(157.4,3),86.8),(R(156,2.4),82)]
  c_=loops('f',CR,rows,g,tol=(.05,.3,.5,.4)[lod],corners=False)
  if 1:flat('b',CR,Fr(g(0,0,48),-g.x,g.y),(R(150,8)[c_[:-1]]*[-1,1])[::-1],0,dens=.5)
  flat('dial','dial',g,(R(156,2.4))[c_[:-1]],82,dens=1.5)
 if lod<3:
  with onto('Clear'):
   with part('gauge_glass',1,face=g.z):flat('glass','glass',g,box(156.4,156.4)[:-1],86.3)
 if lod<3:
  with part('needle',0):plate('n','needle',np.array([(-1.2,-70),(1.2,-70),(1.6,8),(3.6,46),(1.8,50),(-1.8,50),(-3.6,46),(-1.6,8),(-1.2,-70)],float),.6,g.at(0,0,83.2,1.6),0,dens=2.)
  with part('needle_hub',0):turn('h',BK,[(4.6,82.2),(4.6,85),(3.6,85.4),(0,85.4)],g,14,tol=.8)
 A_=smooth([P3(-304,130,88),P3(-304,115,88),P3(-305,86,86),P3(-309,50,79),P3(-316,14,68),P3(-318,-6,64)],5)
 with onto('Soft'),part('gauge_hose',3):wire('h',CO,A_,4.)
 C=smooth([P3(-318,-6,64),P3(-319,-52,60),P3(-316,-104,56),P3(-298,-140,54),P3(-262,-153,52),P3(-226,-139,50),P3(-208,-102,50),P3(-205,-40,49),P3(-206,24,48),P3(-206,84,47)],12)
 with onto('Soft'),part('gauge_coil',orient=lod>0):coil('g',C,13.2,4.8,9.8,14,3.9)
 for i,(o,h) in enumerate(((P3(-318,8,64.6),(0,-1,0)),(P3(-206,84,47),(0,1,0)))): # metal joints at both ends of the coil
  with part(f'luer{i}',3,share='luer0' if i else None):turn('l',CH,[(0,0),(5.4,0),(5.4,6),(4.2,7),(4.2,12),(5.8,13),(5.8,18),(4.6,19),(4.6,25),(0,25)],Fr(o,(1,0,0),h),12,tol=1.)
 with onto('Soft'),part('cuff_hose',3):wire('u',CO,smooth([P3(-206,107,47),P3(-206,176,46),P3(-206,246,48),P3(-196,286,52),P3(-175,297,56),P3(-157,282,58),P3(-150,250,58)],5),4.)
BX,BC=-110.,66.5;ZT,ZF=262.,81. # 122 of 597 px on the Amico photo, board 889 mm wide
def _basket():
 top=lambda r:rr(161,81,14,4)+[BX,BC];bot=rr(138,60,12,3)+[BX,BC-5]
 def hoop(name,L,z,r):
  P=P3(L[:-1,0],z,L[:-1,1]);n=len(P);s=circle(r,n=6);k=np.arange(-1,n+1)%n
  with part(name,3,orient=True):
   T=np.array([unit(unit(P[(i+1)%n]-P[i])+unit(P[i]-P[i-1])) for i in range(n)]);O_=np.cross(T,[0,0,1.]);R_=np.array([[P[i%n]+a*O_[i%n]+b*np.array([0,0,1.]) for a,b in s] for i in range(n+1)]);sheet('h','wire',R_,tol=(.2,.5,.8,1.)[lod],least=(n+1 if lod<2 else 5,len(s)),even=True)
 hoop('basket_ring',top(0),ZT,2.);hoop('basket_foot',bot,ZF,1.6)
 if 1:V=[(x,-1) for x in(-63,-45,-27,-9,9,27,45,63)]+[(x,1) for x in(-52,-18,18,52)];S=[-20,8]
 fw=dict(face=(0,-1,0)) if lod>2 else {};strip_=lambda P:sheet('q','wire',np.stack([np.array(P)-[1.6,0,0],np.array(P)+[1.6,0,0]],1),tol=.4) # far off a rod is one flat strip
 pt=(262,185,130,98,81);K2=lambda z:np.interp(z,(81,98,130,185,262),(0,.30,.66,.90,1.))
 for i,(x,s) in enumerate(V):
  c1,c0=BC-s*40.5,BC-5-s*30.
  if s>0:P=[P3(BX+x*(.86+.14*K2(z)),z,c0+(c1-c0)*K2(z)) for z in pt]
  else:P=[P3(BX+x*(.86+.14*K2(z)),z,c0+(c1-c0)*K2(z)) for z in pt]
  if s<0:P=P+[P3(BX+x*.86,ZF-1.4,BC-34)]
  with part(f'rod{i}',3 if s<0 else 2,**fw):wire('r','wire',P,1.5,(5,3,3),tol=1.,caps=False) if lod<3 else strip_(P)
 for i,(d,s) in enumerate([(d,s) for d in S for s in(-1,1)]):
  P=[P3(BX+s*(69+11.5*K2(z)),z,BC-5+(d+5)*K2(z)+d*(1-K2(z))) for z in pt];P=P+([P3(BX,ZF-1.4,BC-5+d)] if s<0 or 1 else [])
  with part(f'srod{i}',3 if d<0 and lod!=2 else 1,**fw):wire('r','wire',P,1.5,(5,3,3),tol=1.,caps=False) if lod<3 else strip_(P)
 with part('basket_plate',3):plate('p','wire',rr(64,46,5,2),3.4,B.at(BX,226,19),.5)
 for i,x in enumerate((-22,22)):screw(f'basket_screw{i}',B.at(BX+x,226,22.4,35*i),4.,2.,'blackscrew')
def _cuff():
 "Rolled nylon cuff: one ribbon wound two and a half times with air between, tail hanging over the front ring."
 N=61;t=np.linspace(0,1,N);w=2*np.pi*2.45*t+2.2;q=2.45*t;a,b=70-8.6*q+2.*np.sin(3*w+.5),32-8.4*q+1.6*np.sin(2*w+1.);C=np.stack([BX+2+a*np.sign(np.cos(w))*np.abs(np.cos(w))**.72,BC-3+b*np.sign(np.sin(w))*np.abs(np.sin(w))**.85],1)
 T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];M=np.stack([-T[:,1],T[:,0]],1);top=272+5*np.sin(w*1.3+.4)+6*t;z=(86,112,160,215,None);O_=lambda s,k,zz:P3(C[:,0]+M[:,0]*s*1.3+1.6*np.sin(k*1.9+w*2)*(k%2),top if zz is None else zz,C[:,1]+M[:,1]*s*1.3+1.2*np.cos(k*1.4+w*3)*(k%2))
 with part('cuff',orient=False):
  tl=nn(.6,1.,1.3,.45);X=[np.array([O_(s,k,zz) for k,zz in enumerate(z)]) for s in(1,-1)];sheet('o','cloth',X[0],tol=tl);sheet('i','cloth',X[1][:,::-1],tol=tl)
  if lod<3:sheet('t','hem',np.array([X[0][-1],X[1][-1]]),tol=tl,even=True);sheet('b','hem',np.array([X[0][0],X[1][0]])[:,::-1],tol=tl,even=True)
  for e in(0,-1):sheet(f'e{e}','hem',np.array([X[1][:,e],X[0][:,e]]) if e else np.array([X[0][:,e],X[1][:,e]]),tol=tl)
 with part('cuff_tail'):
  P=smooth([P3(-92,218,88),P3(-92,246,93),P3(-92,263,101),P3(-92,268,108),P3(-92,262,115),P3(-92,240,117),P3(-92,216,115),P3(-93,196,118),P3(-94,184,124)],4);u=np.linspace(-46,46,9);S=np.vstack([np.stack([u,0*u-1.3],1),np.stack([u[::-1],0*u+1.3],1)]);S=np.vstack([S,S[:1]]);m=len(P)
  def sag(i,sec):f=max(0,(i-.45*m)/(.55*m))**1.3+.35*max(0,(.3*m-i)/(.3*m));x=sec[:,0];return np.stack([x*(1+.02*f*np.sin(i*.9)),sec[:,1]+f*(3.4*np.sin(x*.085+.6)+1.6*np.sin(x*.19+i*.12))],1)
  along('f','cloth',S,P,(1,0,0),tol=.9,least=(5,len(S)),scale=sag)
def _bulb():
 x,c,z=9.,62.,150.
 with part('bulb'):turn('b','bulb',[(0,-52),(5.6,-52),(6.8,-50.5),(7.3,-44.5),(8.4,-42.4),(12.2,-38.8),(16.4,-34.7),(19,-30.6),(21,-26.5),(22.6,-22.4),(24.4,-14.2),(25.1,-6.),(25.1,-2),(24.7,2.1),(23.2,10.3),(20.4,18.4),(18.6,22.5),(16.6,26.6),(13.7,30.7),(10.6,34.8),(8.7,38.2),(8.1,42.9),(7.9,48),(0,48)],W.at(x,-c,z),28,tol=(.3,1.2,1.2)[min(lod,2)])
 with part('valve',3):turn('v',CH,[(0,47),(7.6,47),(7.6,53),(5.6,54.5),(5.6,66),(6.4,67),(6.4,71),(4.6,72),(4.6,79),(0,79)],W.at(x,-c,z),14,tol=1.)
 if lod<3:
  f=Fr(P3(x,z+60.5,c+5),(1,0,0),(0,0,1))
  with part('valve_wheel',0):turn('w',CH,[(0,0),(2.,0),(2.,3),(6.6,3.4),(7.2,4.2),(7.2,9.),(6.4,9.8),(0,9.8)],f,16,tol=.9)
 with part('bulb_hose',3):wire('h',CO,smooth([P3(x,z+76,c),P3(x,z+104,c),P3(x-4,z+130,c),P3(x-20,z+147,c-2),P3(x-44,z+146,c-4),P3(x-60,z+126,c-6),P3(x-64,z+104,c-7)],4),3.6,(12,5,4,3),tol=1. if lod<3 else .5)
ZB=180.;XL,XM,XE=45.,187.,350.;HX=(234.,312.);HC=107. # maker's sizes: 12 x 4 x 4 in; places read off the scale drawing in manual 705219, page 3
LP=[(19,0),(113,0),(120.6,38.5),(120.6,61),(105,101.6),(19,101.6)];RP=[(19,5.5),(65,5.5),(59,44),(55,66),(52,101.6),(19,101.6)]
def profile(P,R):
 "Closed profile; the back stands on the board."
 o=[];n=(7,3,2,1)[lod]
 for k,(q,r) in enumerate(zip(P,R)):
  q=np.array(q,float);a,b=np.array(P[k-1],float),np.array(P[(k+1)%len(P)],float)
  if r==0 or n==0:o.append(np.array([q]));continue
  u,v=unit(a-q),unit(b-q);h=np.arccos(u@v)/2;d=r/np.tan(h);c=q+unit(u+v)*r/np.sin(h);s,e=q+u*d-c,q+v*d-c;w=np.arccos(np.clip(s@e/r**2,-1,1));o.append(np.array([c+(s*np.sin((1-t)*w)+e*np.sin(t*w))/np.sin(w) for t in np.linspace(0,1,n+1)]))
 return o
def step():
 "Path of the wall between the deep and the shallow half, seen from above: small round at the front edge, wide round where it meets the wall. Gives x and how far one has gone back (0 to 1)."
 P=[(-14.,0.),(0.,0.),(9.,-58.),(34.,-58.)];o=[np.array([P[0]])]
 for k,r in((1,3.),(2,(13.,13.,12.,9.)[lod])):
  q,a,b=(np.array(P[i],float) for i in(k,k-1,k+1));u,v=unit(a-q),unit(b-q);h=np.arccos(u@v)/2;d=r/np.tan(h);c=q+unit(u+v)*r/np.sin(h);e,f=q+u*d-c,q+v*d-c;w=np.arccos(np.clip(e@f/r**2,-1,1));n=((3,5),(2,3),(1,2),(1,1))[lod][k-1];o.append(np.array([c+(e*np.sin((1-t)*w)+f*np.sin(t*w))/np.sin(w) for t in np.linspace(0,1,n+1)]))
 q=np.vstack(o[1:]);return XM+q[:,0],np.clip(-q[:,1]/58,0,1)
def box_():
 e=1.4;BT=Fr((0,0,ZB),(1,0,0),(0,-1,0));A,A2=profile(LP,(0,4,9,8,5,0)),profile(RP,(0,4,3.4,8,5,0));L,R_=np.vstack(A+[A[0][:1]]),np.vstack(A2+[A2[0][:1]]);k1=len(A[1])
 S,S2=(np.vstack([q[1][-1:] if len(q[1])<2 else q[1]]+q[2:]) for q in(A,A2));X_,W_=step()
 with part('transformer',orient=False):
  xs=[(XL+e,0.)]+[(x,w) for x,w in zip(X_,W_)]+[(XE-e,1.)];P=np.array([P3(x,ZB+(S[:,1]*(1-w)+S2[:,1]*w),S[:,0]*(1-w)+S2[:,0]*w) for x,w in xs]);sheet('s',CR,P[::-1,:-1],tol=.05,least=(len(xs),len(S)-1) if lod<2 else (len(xs),3));sheet('ut',CR,P[::-1,-2:],tol=.05,least=(len(xs),2),flat=P[::-1,-2:,:2]*[1,1])
  lo,lo2=A[1][0],A2[1][0];Q=np.array([[P3(x,ZB+c0[1]*(1-w)+c1[1]*w,c0[0]*(1-w)+c1[0]*w) for c0,c1 in(((19.,0.),(19.,5.5)),(lo,lo2))] for x,w in zip(X_,W_)]);sheet('ub',CR,Q,tol=.05,least=(len(Q),2),flat=Q[...,:2])
  hs=[[],[]]
  if lod<1:hs=[[box(2.2,7,xx+3.8*i,26.5)[:-1][::-1] for xx,n in((XL+31,7),(XL+104,8)) for i in range(n)],[box(2.2,7,XL+230+3.8*i,26.5)[:-1][::-1] for i in range(7)]]
  for nm,x0,x1,l,z,h in(('l',XL+e,X_[0],lo,0.,hs[0]),('r',X_[-1],XE-e,lo2,5.5,hs[1])):
   flat('u'+nm,CR,BT,np.array([(x0,19),(x1,19),(x1,l[0]),(x0,l[0])]),-z,h,.8)
   for i,q in enumerate(h):q=np.vstack([q,q[:1]])[::-1];loops(f'v{nm}{i}','dark',[(q,-z),(q,-z-5.)],BT,tol=(.02,.3,.5,.8)[lod],corners=False);flat(f'w{nm}{i}','dark',BT,q[:-1],-z-5.)
  for sg,x,l in((-1,XL,L),(1,XE,R_)):
   f=Fr((x,0,ZB),(0,sg,0),(0,0,1));m=np.array([-sg,1.]);o=inset(l,e).copy();o[np.isclose(l[:,0],19),0]=19.;q=o[:-1]*m;k=len(q)//2
   for h,g in((0,np.vstack([q[:k+1],q[-1:]])),(1,q[k:])):g=g if sg<0 else g[::-1];flat(f'e{sg}{h}',CR,f,g)
   md=(l+o)/2+(l-o)*.21;rows=np.array([P3(x-sg*d,ZB+y[:,1],y[:,0]) for y,d in((l,e),(md,e*.3),(o,0))]);sheet(f'b{sg}',CR,rows if sg<0 else rows[:,::-1],tol=.02,least=(3,len(l)),even=True)
 # rail with two open cradles, its front in line with the band across the deep half
 n=(4,3,2,2)[lod];F=120.3;O=[(XM-1.5,46.),(XM-1.5,F)];r=11.6
 for x in HX:O+=[*arc(x-r-4,F-4,4,90,0,n),*arc(x,HC,r,180,360,(12,8,6,4)[lod]),*arc(x+r+4,F-4,4,180,90,n)]
 O+=[*arc(XE-3,F-5,5,90,0,n),(XE+2,46.),(XM-1.5,46.)];O=np.array(O)*[1,-1]
 with part('rail',3):plate('r',CR,O,22.4,W.at(0,0,ZB+38.6),2.,tol=.3)
 # power switch in the middle of the band
 f=Fr(P3(157,ZB+49.8,120.6),(1,0,0),(0,0,1))
 if lod>2:
  with part('switch',3,face=f.z):pol('w',BK,f(np.array([-15.5,15.5,15.5,-15.5]),np.array([-7.9,-7.9,7.9,7.9]),1.7),np.array([(-15.5,-7.9),(15.5,-7.9),(15.5,7.9),(-15.5,7.9)]),dens=1.7)
 if lod<3:
  with part('switch',1,orient=False):
   L=lambda w,h,r:rr(w,h,r,2);loops('r',BK,[(L(31,15.8,1.6),-.2),(L(31,15.8,1.6),1.2),(L(30,14.8,1.2),1.7),(L(22.4,11.2,1.5),1.7),(L(22.4,11.2,1.5),.2)],f,tol=(.03,.3,.5,.8)[lod],corners=False,dens=1.7);flat('w',BK,f,L(22.4,11.2,1.5)[:-1],.2)
  # the key tilts in its well: the O end stands out, the pressed end lies a little under the frame
  with part('switch_key',1,orient=False):
   L=rr(21.4,10.2,1.2,2 if lod<1 else 1)[:-1];zt=lambda x:np.interp(x,[-10.7,-1.5,10.7],[3.3,1.75,1.05]);C=np.vstack([L,L[:1]]);sheet('s',BK,np.stack([f(C[:,0],C[:,1],np.full(len(C),.2)),f(C[:,0],C[:,1],zt(C[:,0]))]),tol=.02)
   for q,g in(('a',L[L[:,0]<0]),('b',L[L[:,0]>0])):
    m=np.array([[-1.5,5.1],[-1.5,-5.1]]);k=np.argsort(np.arctan2(*(np.vstack([g,m])-np.vstack([g,m]).mean(0)).T[::-1]));T=np.vstack([g,m])[k];pol(q,BK,f(T[:,0],T[:,1],zt(T[:,0])),T,dens=1.7)
 with onto('Lamp'):
  with part('switch_lamp',3,face=f.z):
   t=np.array([[1.,-4.05],[5.4,-4.05],[5.4,4.05],[1.,4.05]]);h=np.interp(t[:,0],[-1.5,10.7],[1.75,1.05])+(.12 if lod<3 else 1.);pol('green','green',f(t[:,0],t[:,1],h),t,dens=1.5)
 # mains cord: moulded plug in the inlet under the box, cord into a rubber grommet in the board
 x,c=144.,57.
 with part('inlet',1):plate('p',BK,rr(32,23,2.5,2),1.,BT.at(x,c,0),.3)
 with part('plug',3,orient=lod<1):
  J=lambda w,h,r:rr(w,h,r,(3,2,1,1)[lod]);rows=[(J(26.6,16.4,3),1.),(J(27,16.8,3.2),13),(J(26,16,3.6),15.4),(J(22,13.4,5),16.6),(J(12.4,12,5.9),17)];flat('t',BK,Fr(BT(x,c,rows[-1][1]),BT.x,BT.y),J(12.4,12,5.9)[:-1],0)
  loops('b',BK,rows,BT.at(x,c),tol=(.05,.4,.8,1.)[lod],corners=False)
 with onto('Soft'),part('plug_relief',2,orient=False):turn('r',CO,[(0,-15),(3.7,-15),(5.4,-14.6),(6.2,-13.6),(6.4,-6),(6.4,.6),(0,.6)],W.at(x,-c,ZB-17),12,tol=nn(.4,1.6,1.6),dens=.9)
 gx,gz=116.,60.
 with onto('Soft'),part('mains',3):wire('m',CO,smooth([P3(x,ZB-(30 if lod<3 else 15),c),P3(x,ZB-46,c),P3(x-1,ZB-74,c-1),P3(x-8,ZB-101,c-6),P3(gx+7,gz+6,46),P3(gx+1,gz+.5,33),P3(gx,gz,20.)],5),3.7,(10,5,4,3))
 with part('grommet',2):turn('g','rubber',[(9.6,0),(9.6,1.2),(8.6,2.4),(6.,2.8),(4.4,2.2),(3.6,.6),(0,.6)],B.at(gx,gz,19),18,tol=nn(.3,.8,1.2))
ZG,ZN,ZD=122.,199.5,241.4 # lower end of the grip, its upper end, underside of the dimmer: 77, 42 and 17 mm in the scale drawing
def handles():
 for i,x in enumerate(HX):
  f=W.at(x,-HC,0,40*i);sh=lambda n:f'{n}0' if i else None
  with part(f'grip{i}',3,share=sh('grip')):turn('g','grip',[(0,ZG),(6.6,ZG),(7.9,ZG+1.4),(8.3,ZG+4),(9.1,ZN-3),(8.9,ZN-.6),(8.2,ZN+.1)],f,20,tol=nn(.35,.8,1.,1.),dens=1.3)
  with part(f'shank{i}',3,share=sh('shank')):turn('s',CH,[(8.2,ZN-.2),(8.5,ZN+.2),(10.1,ZN+36),(10.8,ZN+36.8),(10.8,ZN+39.6),(10.2,ZN+40.4),(10.2,ZD+.2)],f,20,tol=nn(.35,.9,1.),dens=1.3)
  with part(f'dimmer{i}',3,share=sh('dimmer')):turn('d','knurl',[(9.,ZD),(11.4,ZD),(12.1,ZD+.8),(12.1,ZD+16.2),(11.4,ZD+17),(9.8,ZD+17.2)],f,24,tol=nn(.35,.9,1.),dens=1.5)
  b,a=P3(x,ZG,HC),P3(x-7,ZB+5.5,44)
  for j,(q,z0) in enumerate(((a,ZB+5.5),(b,ZG))):
   pr=[(0,-52),(2.7,-52)]+[v for k in range(7) for v in((2.8+.26*k,-51+7.*k),(3.9+.24*k,-49.6+7.*k),(3.9+.24*k,-46.4+7.*k))]+[(5.6,-1.6),(5.6,.6),(0,.6)]
   with onto('Soft'),part(f'relief{i}{j}',3,share='relief00' if i+j else None,orient=False):turn('r',CO,pr,W.at(q[0],q[1],z0),10,tol=nn(.6,1.6),dens=.9)
  zb=(-138.,-178.)[i];sw=(-13.,15.)[i];A_=smooth([a+[0,0,-51],a+[-1,0,-62],a+[-2,-1,-72]],4);E=smooth([b+[0,0,-66],b+[.6,1,-59],b+[0,0,-51]],4)
  for j,Q in enumerate((A_,E)):
   with onto('Soft'),part(f'lead{i}{j}',3):wire('w',CO,Q,2.3,(9,4,3),caps=False)
  a2,b2=A_[-1],E[0];mx=(a2+b2)/2+[sw,0,0];D=b2-a2;D[2]=0
  C=smooth([a2,a2+[-1,-1,-40],[a2[0]+.35*sw,a2[1]-1,(a2[2]+zb)/2],[a2[0]+.8*sw,a2[1]+.05*D[1],zb+36],[mx[0]-.2*D[0],mx[1]-.27*D[1],zb+8],[mx[0],mx[1],zb],[mx[0]+.2*D[0],mx[1]+.27*D[1],zb+9],[b2[0]+.8*sw,b2[1]-.05*D[1],zb+38],[b2[0]+.35*sw,b2[1]-1,(b2[2]+zb)/2],b2],10)
  with onto('Soft'),part(f'cord{i}',orient=lod>0):coil('c',C,9.3,3.,7.8,11,2.1)
def scopes():
 "Heads after the close-up of a real pair (ward-scope0): 3.7 px to the millimetre there."
 x=HX[0];f=W.at(x,-HC,0);d=unit(np.array([.80,-.52,.25]));u=unit(np.cross([0,0,1.],d));q=Fr((x,-HC,316.5),u,np.cross(d,u));n=3
 with part('ear_neck',3):turn('n',CH,[(9.8,ZD+17),(10.3,ZD+17.6),(10.3,ZD+24.8),(9.5,ZD+25.2),(9.5,ZD+25.8),(10.7,ZD+26.2),(10.7,ZD+43.2),(10.,ZD+43.8),(8.7,ZD+44),(8.7,ZD+45.6),(10.6,ZD+46),(10.6,ZD+49.6),(12.,ZD+50),(12.,ZD+52.6),(11,ZD+53)],f,20,tol=nn(.35,.8,1.2,1.2),dens=1.4)
 with part('ear_foot',2):turn('n',BK,[(11.4,ZD+52.6),(12.5,ZD+53.2),(12.8,ZD+58),(13.4,ZD+66)],f,20,tol=nn(.35,.9,1.),dens=1.3)
 with part('ear_head',orient=lod>2):
  s=lambda w,h,r:rr(w,h,r,n);rows=[(s(25,27,2),-22.5),(s(26,28,2.4),-26.5),(s(33,34,4),-27),(s(35.6,36.6,5.4),-25.4),(s(36,37,5.6),-22),(s(34.6,36.4,6.8),-8.6),(s(33,34.8,6.4),-8.),(s(33,34.8,6.6),-7.),(s(34.2,36.2,7.),-6.4),(s(31,33,10),4),(s(25,26,11.),13),(s(19,19,9.4),19.6)]
  loops('h',BK,rows,q,tol=(.05,.3,.5,.8)[lod],corners=False,dens=1.3);flat('lens','lens',Fr(q(0,0,-22.5),-q.x,q.y),s(25,27,2)[:-1],0,dens=1.5)
 for i in(0,1): # cover plates above and below the window
  if lod<3:
   with part(f'ear_cover{i}',0,orient=lod<1):e=1-2*i;plate('p',BK,[(-15,-9),(15,-9),(15.6,-6),(15.2,4),(12.6,8.4),(-12.6,8.4),(-15.2,4),(-15.6,-6),(-15,-9)],2.5,Fr(q(0,17.2*e,-17.6),q.x,-q.z*e),.8)
 with part('ear_collar',3):turn('c',CH,[(9.,18.6),(9.8,19.4),(9.8,24),(8.6,25)],q,20,tol=nn(.35,.9))
 with part('ear_cone',3,orient=False):turn('k','cone',[(8.4,24.6),(6.6,32),(3.6,44),(2.9,52),(2.5,52.3),(2.1,51.6),(1.9,44),(0,43.6)],q,18,tol=nn(.3,.8),dens=1.5)
 x=HX[1];f=W.at(x,-HC,0);a=np.radians(-9);Z0=ZD+43.;g=Fr((x,-HC,Z0+33.2),(np.cos(a),np.sin(a),0),(0,0,1))
 with part('eye_collar',3):turn('c',CH,[(9.8,ZD+17),(10.2,ZD+17.6),(10.2,ZD+25.8),(9.3,ZD+26.4),(9.3,ZD+27.2),(10,ZD+27.6),(10,ZD+36),(9.2,ZD+36.8),(8.8,ZD+37.4)],f,20,tol=nn(.35,.8,1.2),dens=1.4)
 with part('eye_neck',3):turn('n',BK,[(8.8,ZD+37),(10,ZD+37.4),(10.2,ZD+42),(9.6,ZD+44)],f,20,tol=nn(.35,.9,1.),dens=1.4)
 with part('eye_head',orient=False):
  h=np.array([(10,0),(15.7,3),(15.7,8.4),(20,14.4),(21.6,22),(21.6,32),(20.4,48),(19.2,62.5),(17,65.8),(9,66.6)],float)-[0,33.2];o=np.vstack([h,(h*[-1,1])[::-1]])
  O=rounded(o,[4,2.5,3,14,24,40,60,3.4,3,30,30,3,3.4,60,40,24,14,3,2.5,4],(3,2,1,1)[lod]);O=np.vstack([O,O[:1]]) if np.linalg.norm(O[0]-O[-1])>1e-6 else O;I=lambda k:inset(O,k);ap=circle(5.8,0,11.8,16 if lod<1 else 8)[::-1]
  loops('h',BK,[(I(2.6),-10),(I(.7),-9.2),(O,-7),(O,6.6),(I(.7),8.6),(I(2.2),9)],g,tol=(.06,.3,.5,.8)[lod],corners=False,dens=1.5);flat('f',BK,g,(I(2.2))[:-1],9,[ap[:-1]] if lod<3 else [],dens=1.5);flat('b',BK,Fr(g(0,0,-10),-g.x,g.y),((I(2.6))*[-1,1])[:-1][::-1],0)
 if lod<3:
  with part('eye_wheel',1):turn('w','knurl',[(0,-3.),(22.8,-3.),(23.4,-2.4),(23.4,2.4),(22.8,3.),(0,3.)],g.at(0,-10.2,0),36 if lod<1 else 16,tol=nn(.2,.6),dens=1.4)
  with part('brow_rest',0):plate('b','rubber',rr(29,5.8,1.2,3),2.2,g.at(0,24.8,8.6),.7)
  with part('aperture',0,orient=False):turn('a',BK,[(5.85,0),(5.2,-.5),(2.6,-2.2),(1.6,-2.4),(1.5,-3.4),(0,-3.4)],g.at(0,11.8,9),16 if lod<1 else 8,tol=.4,dens=2.)
  with part('eye_label',0,face=g.z):plate('p','eyelabel',rr(32,11.2,1.4,3),.4,g.at(0,-7.4,8.9),0,dens=3.)
  with part('eye_screw',0):turn('s',CH,[(2.3,-.1),(2.3,.25),(1.7,.35),(1.2,-.1),(0,-.1)],g.at(0,-23.4,9),12,tol=.4,dens=2.)
def model():
 board();gauge();box_();handles();scopes()
 with onto('Soft'):_basket();_cuff();_bulb()

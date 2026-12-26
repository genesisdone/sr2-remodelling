"""Overbed table of the ward. Millimetres, origin on the floor under the middle of the top, column at -x, y across, z up.
Not in the original game: place and outer size follow our earlier ward table; parts follow the photographed Invacare 6417 and used hospital tables."""
exec(compile((K/'steel_file.py').read_text(encoding='utf8'),'steel_file.py','exec'))
T_='Top';F_='Frame';C_='Clear';E='enamel';CX=-340.;CC=-322.;BZ=67.5;TOPZ=1155. # CC: middle of the mast, its long side runs along the table (maker's sheet 1143201, figure 1)
@contextmanager
def onto(m):
 "Turned parts go on this texture sheet."
 global M0
 a,M0=M0,m;yield;M0=a
def bead(name,path,r=2.4,right=(0,0,1),upto=0):
 if lod>2:return
 with part(name,upto):along('b',E,ring(2*r,2*r,0,1),path,right,caps=np.linalg.norm(np.array(path[0])-np.array(path[-1]))>.01,least=(2,4),tol=1.4,dens=.8)
def round_(L,z,fr=W):return np.array([fr(u,v,z) for u,v in L])
def top():
 L=rr(814,411,42,10);n=len(L);a=np.arctan2(L[:,1]+206,L[:,0]-407);lift=np.exp(-(np.hypot(L[:,0]-395,L[:,1]+193)/26)**2) # molding pulled out a little at one corner
 u=L/np.linalg.norm(L,axis=1)[:,None];out=lambda d,k=1.:inset(L,d)+u*(2.*k*lift)[:,None]
 rows=[(inset(L,5.),TOPZ-.4),(out(4.6),TOPZ+.9),(out(3.4),TOPZ+1.5),(out(1.6),TOPZ+.8),(out(.4),TOPZ-1.6),(out(0),TOPZ-5),(out(0),TOPZ-19),(out(.5),TOPZ-22.6),(out(2.2),TOPZ-24.4),(out(4.),TOPZ-24.2),(inset(L,5.),TOPZ-22)]
 with part('board'):
  c=loops('edge','edge',rows,W,T_,'u',1.,1.,(3,5),(None,(0,2,4,7,9,10),(0,2,5,7,10),(0,5,10))[lod]);q=inset(L,5.)[c[:-1]]
  poly('lam','lam',W(q[:,0],q[:,1],TOPZ-.4),q,mat=T_);poly('low','board',W(q[:,0],q[:,1],TOPZ-22),q,mat=T_,dens=.5)
def bracket():
 h=[(-75,0),(-75,-2),(-37,-2),(-37,-32),(37,-32),(37,-2),(75,-2),(75,0),(35,0),(35,-30),(-35,-30),(-35,0),(-75,0)];z=TOPZ-22.1
 with part('bracket'):along('c',E,h,[(-368,0,z),(-76,0,z)],(0,1,0),tol=.01,least=(2,len(h)))
 for i,(x,y) in enumerate([(x,s*56) for s in(-1,1) for x in(-344,-223,-102)]):screw(f'top_screw{i}',Fr((x,y,z-2),(1,0,0),(0,-1,0)),4,2.4)
 bead('bracket_weld',round_(ring(56,31,5,2)+[CC,0],z-32.6),2.6)
 # height lever: pivots in the channel, comes out under the short side as a long flat paddle that hangs at about 30 degrees
 p=[(-250,0,z-14),(-358,0,z-14),(-378,0,z-18),(-400,0,z-30)]
 with part('lever',2):along('l','zinc',rr(24,4,1.2,1),p,(0,1,0),tol=.6,least=(3,4))
 with part('grip'):
  P=[(-370,0,z-16.4),(-379,0,z-18.6),(-389,0,z-24),(-466,0,z-68.6),(-474,0,z-73.2),(-478.5,0,z-75.8),(-480,0,z-76.6)];w=(.80,.88,.90,1.,.99,.86,.64);t=(.80,1.,1.,.92,.88,.80,.50)
  along('g','vinyl',rr(33,9.4,3.6,4),P,(0,1,0),scale=lambda i,q:np.array(q)*[w[i],t[i]],tol=(.6,.8,1.4,3.)[lod],least=(4,6) if lod<3 else (2,4),dens=1.4)
 with part('lever_pin',3):along('p','zinc',ring(6,6,2.99,2),[(-275,-36,z-15),(-275,36,z-15)],(1,0,0),caps=False,least=(2,5))
 for s in(-1,1):rivet(f'pin_head{s}',Fr((-275,s*37,z-15),(-s,0,0),(0,0,1)),5,2.6,'zinc',1)
def column():
 with part('inner'):along('t','chrome',ring(54,29,4,3),[(CC,0,730),(CC,0,TOPZ-54)],(1,0,0),caps=False,tol=.8,least=(2,5),dens=1.1)
 screw('stop_screw',Fr((CC-8,-14.5,1062),(1,0,0),(0,0,1)),5.2,2.6) # transport screw in the broad side
 z0,z1=800.,826.;O=rr(74,48,4.5,5)+[CC,0];H=rr(55.4,30.4,4.4,5)+[CC,0]
 with part('block'): # the cap of the lock: a low dark collar with a sharp lower lip
  c=loops('b','vinyl',[(rr(64.4,38.4,5,5)+[CC,0],z0),(inset(O,.6),z0),(O,z0+.9),(O,z1-2),(inset(O,.7),z1-.6),(inset(O,2.2),z1)],W,tol=(.8,.8,.15,.15)[lod],least=(4,5),dens=1.3)
  q=inset(O,2.2)[c[:-1]];i=loops('in','vinyl',[(H,z1),(H,z1-14)],W,tol=.15,least=(2,5),dens=.7) if lod<3 else c;h=H[i[:-1]];poly('lip','vinyl',W(q[:,0],q[:,1],z1),q,holes=[(W(h[:,0],h[:,1],z1),h)])
 for i,z in enumerate((788,763)):screw(f'block_screw{i}',Fr((CC-32,9,z),(0,-1,0),(0,0,1)),3.4,1.8)
 with part('outer'):along('t',E,ring(64,38,5,3),[(CC,0,BZ+12.5),(CC,0,806)],(1,0,0),caps=False,tol=.8,least=(2,5))
 with part('height_label',1):plate('l','height',rr(28,46,2.,3),.2,Fr((CC-32.02,0,722),(0,-1,0),(0,0,1)),0,dens=2.6)
 with part('maker',1):plate('m','foil',rr(48,14,1.4,2),.4,Fr((CC,-19.02,752),(1,0,0),(0,0,1)),.1,dens=2.4)
def base():
 for i,x in enumerate((CX,-CX)):
  with part(f'cross{i}'):along('c',E,ring(38,25,4,3),[(x,-214,BZ),(x,214,BZ)],(1,0,0),caps=False,tol=.8,least=(2,5))
  for s in(-1,1):
   tilt=4 if (i,s)==(1,-1) else 0;f=Fr((x,s*213.6,BZ),(-s,tan_(tilt),0),(0,0,1))
   if lod>2:
    with part(f'plug{i}{s}',3,face=f.z):k=np.array([(-19,-12.5),(19,-12.5),(19,12.5),(-19,12.5)]);poly('f','vinyl',f(k[:,0],k[:,1],.2),k*.92)
   else:
    with part(f'plug{i}{s}',1):R=[(rr(33,20,2.5,3),-9),(rr(33,20,2.5,3),-.2),(rr(38,25,4,3),0),(rr(38,25,4,3),1.6),(rr(35,22,3,3),2.9)];c=loops('w','vinyl',R,f,tol=.5,least=(3,5));k=R[-1][0][c[:-1]];poly('f','vinyl',f(k[:,0],k[:,1],2.9),k)
   caster('AB'[s>0] if i<1 else 'CD'[s>0],x,s*192,{(0,-1):205,(0,1):148,(1,-1):20,(1,1):318}[i,s],i==0)
  e=1 if x<0 else -1
  bead(f'bar_weld{i}',np.array([(x+e*20,v,BZ+w) for v,w in ring(39,26,6,5)]),2.6,(1,0,0))
 with part('long'):along('c',E,ring(38,25,4,3),[(-321,0,BZ),(321,0,BZ)],(0,1,0),caps=False,tol=.8,least=(2,5))
 for i,x in enumerate((-340,-301)):bolt(f'base_bolt{i}',Fr((x,0,BZ-12.5),(1,0,0),(0,-1,0)),13,5.4,upto=1)
def tan_(d):return np.tan(radians(d))
def caster(n,x,y,turned,lock):
 "Hooded twin wheel of 1 1/2 inch (catalogue sheet 11-218), trailing 14 mm behind its stem."
 f=W.at(x,y,0,turned);R=19.05
 X=Fr(f(-14,0,R),-f.x,(0,0,1)) # a backwards, b up, third direction along the axle
 with part(f'stem{n}',3):turn('s','zinc',[(0,48.6),(6.,48.6),(6.4,49.2),(6.4,51.),(5.9,51.7),(4.2,51.9),(3.9,55.2)] if lod<3 else [(6.4,38),(6.4,55.2)],f,16,tol=(.5,1.,1.4,1.4)[lod])
 with part(f'neck{n}',2):turn('k','caster',[(0,34),(8.2,34),(7.2,42),(6.4,48.6),(0,48.6)],f,18,tol=(.5,1.,1.,1.)[lod])
 for s in(-1,1):
  g=X if s>0 else Fr(X.o,X.x,-X.y)
  with part(f"wheel{n}{'l' if s<0 else 'r'}"):turn('w','caster',[(0,2.6),(17.,2.6),(R,5),(R,17.8),(18.6,18.7),(17.8,19.1),(0,19.2)],g,36,least=8,tol=(1.2,1.8,1.6,3.)[lod],dens=1.3,shape=lambda t,r:1.)
 t=np.radians(np.linspace(-26,184,17))
 with part(f'hood{n}',3): # one shell from the lip over the back of the wheels round to the front, closed at its sides by a rim
  P=np.array([X(22.*cos(a),22.*sin(a),0) for a in t])
  along('h','caster',[(-1.2,-20.4),(1.1,-20.4),(1.7,-19.4),(1.7,19.4),(1.1,20.4),(-1.2,20.4),(-1.2,-20.4)],P,np.array([unit(q-X.o) for q in P]),tol=(.45,.9,1.2,4.)[lod],least=(5,5) if lod<3 else (3,4),dens=1.3)
 if lod<3:
  with part(f'web{n}',1):L=np.array([(r*cos(a),r*sin(a)) for r,a in [(21.2,b) for b in t]]+[(-9,-7),(9,-7)]);L=np.vstack([L,L[:1]]);plate('w','caster',L,3.6,X.at(0,0,-1.8),0,tol=(.4,.9,1.4,1.4)[lod])
 if lock:
  with part(f'lock{n}',1):along('l','caster',rr(12,3.4,1.2,2),[X(21.2,8.2,0),X(24.6,8.6,0),X(27.2,7.8,0),X(29,5.8,0),X(29.8,3.,0),X(29.4,0,0),X(28,-2.6,0)],X.z,tol=.6,least=(3,4),dens=1.4) # foot brake: a small hook on the lip of the hood
def things():
 z=TOPZ-.3;p=W.at(-62,72,z,28)
 body=[(0,.2),(44.5,.2),(47,1.8),(48.4,5),(49.4,32),(51.6,36.5),(55,146),(56.4,148),(56.8,154)];inn=[(55,154),(54.6,149),(53.2,146),(49.8,37),(47.6,33),(46.6,6),(45,4),(0,3.4)]
 with onto(C_):
  with part('pitcher'):turn('p','milky',body+inn,p,48,tol=1.1,least=10 if lod<3 else 8,dens=1.)
  with part('water',2):turn('w','water',[(0,4),(44.8,4.4),(46.2,7),(47.2,33),(49.3,37.4),(50.7,82),(0,82)],p,32,tol=1.1,least=10,dens=.4)
  hd=[(-54.6,132),(-72,134),(-90,131),(-99,120),(-99,64),(-93,50),(-77,44),(-52.2,42.5)]
  with part('handle',2):along('h','milky',ring(18,10,3.6,3),smooth([p(a,0,b) for a,b in hd],5),p.y,tol=(.4,1.,1.,1.6)[lod],least=(4,5) if lod<3 else (3,4),mat=C_)
  t=W.at(150,-53,z)
  with part('tumbler'):turn('t','milky',[(0,1.6),(25,1.6),(26,0),(28,.6),(37,86.6),(37.5,87.4),(37.4,88),(36.2,88),(35.6,86.8),(26.6,5),(24.6,3.2),(0,3)],t,32,tol=1.1,least=8 if lod<3 else 6,dens=1.1)
 with part('lid'):turn('l','lid',[(0,157.6),(15,157.6),(17,156.4),(30,156.4),(33,159.8),(56,160.2),(59.6,158.6),(60.4,155),(60.4,149),(59.2,148.4),(58,149),(58,153.8),(56,154.4),(0,154.4)],p,48,tol=1.1,least=10 if lod<3 else 7)
 with part('lid_spout',1):along('s','lid',rr(26,9,3,2),[p(52,0,154.6),p(62,0,155.6),p(67.5,0,157)],p.y,scale=lambda i,q:np.array(q)*[(1,.86,.55)[i],(1,.9,.55)[i]],tol=.7,least=(3,5))
 with part('lid_flap',1):plate('f','lid',rounded([(18,-12),(58,-12),(64,-8),(64,8),(58,12),(18,12)],[2,3,3,3,3,2],4),2.4,p.at(0,0,160),.7,tol=.7)
 with part('lid_hinge',0):along('h','lid',ring(5,5,2.4,2),[p(19,-13.5,161.4),p(19,13.5,161.4)],(0,0,1),least=(2,5))
 with part('lid_tab',0):along('t','lid',rr(15,2.6,1,1),[p(-57,0,157),p(-64,0,158),p(-72,0,161)],p.y,tol=.5,least=(3,4))
 e=t.at(turn=130)
 with part('straw',2):along('s','straw',ring(5,5,2.4,2),smooth([e(-20,0,5.6),e(18,3,58),e(35.6,4,89),e(43,5,104),e(50,5.4,110),e(62,6,113),e(84,7,114)],2),e.y,tol=.8,least=(3,5))
def smooth(P,n=6):
 P=np.array(P,float);Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
 for i in range(1,len(Q)-2):
  a,b,c,d=Q[i-1:i+3]
  for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
 return np.array(o+[P[-1]])
def model():
 top();bracket();column();base();things()

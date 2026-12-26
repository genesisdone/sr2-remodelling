# Doors of the Five-O, run by carbody.py. One inner pressing runs round window and lower door without a joint, as on the real car.
# Read from: five-o-photos/w1_10.jpg (opened driver's door), w1_00.jpg, cv067.jpg (side), idmsvcs.com/2vmod/doorhinge pictures 4, 79-82, 87, 90, 91, 97 and the 2003-07 parts drawings, pages 14-16.
GI=dict(F=[[(754,574),(778,547),(808,522),(844,494),(887,467),(920,448)],[(920,448),(952,437),(1000,431.5),(1040,430.4),(1081,430)],[(1081,430),(1075,480),(1067,530),(1059,572)]],R=RI)
_sh=lambda q,d:[(a+d,b) for a,b in q]
_FC=dict(F=[[(742,577),(770,543),(800,511),(850,467),(905,436)],[(905,436),(950,425),(1000,420),(1050,418),(1106,417)],FO[2]],R=[_sh(RO[0],-1.4),[(1107.6,417)]+RO[1][1:],RO[2]])
_top=lambda q:np.array([(x,float(Yp(a)),float(Zp(a,b))) for a,b,x in q])
_BT=[(579.,1104.6,411.5),(579.,1107.4,411.5)] # top corners at the post between the doors
_tp=lambda q:np.array([[q[0],float(Yp(q[1])),float(Zp(q[1],q[2]))]])
EDGE=dict(F=[WS[::-1]+A(1,4,-2),np.concatenate([[W1+A(1,4,-2)],_top([(930,427.6,582),(950,423,583),(1000,416.5,581),(1050,413.2,580)]),_tp(_BT[0])]),np.concatenate([_tp(_BT[0]),G(_sh(FO[2],-1.2))])],
 R=[np.concatenate([G(_sh(RO[0],-1.4)),_tp(_BT[1])]),np.concatenate([_tp(_BT[1]),_top([(1160,411.4,580),(1220,413,583),(1270,416.4,594),(1300,420.4,622)]),G([(1318,426)])]),G(RO[2])])
SEAM=lambda:np.concatenate([EDGE['F'][1],EDGE['R'][1]])+A(-4,0,1) # edge of the roof beside the doors
ROOFSIDE=lambda:np.concatenate([SEAM(),[A(618,1140,1379),RT_]])
_N=(24,22,20);WBELT=dict(F=(124.,64.),R=(88.,62.))
def _join(q,soft=True):a=[path(k,n,soft) for k,n in zip(q,_N)];return np.concatenate([a[0]]+[k[1:] for k in a[1:]])
def _join3(q):a=[path(k,n,False) for k,n in zip(q,_N)];return np.concatenate([a[0]]+[k[1:] for k in a[1:]])
def band(k,f):
 "Points of a window frame's surface (left door), f from the outer edge 0 to the glass 1."
 e,c,i=_join3(EDGE[k]),G(_join(_FC[k])),G(_join(GI[k]));f=np.asarray(f,float)[:,None,None];return (1-f)**2*e+2*f*(1-f)*c+f*f*i
def outward(P):n=nrm(P);return n*np.sign(np.nanmean(n[...,0]))
SEG=(0,_N[0]-1,_N[0]+_N[1]-2,sum(_N)-3) # where the three runs of a frame meet
def laid(L,k):
 "A strip laid flat: along its first row, its width beside it. k = 2D direction across the strip."
 w=np.concatenate([0*L[:1,:,0],np.linalg.norm(np.diff(L,axis=0),axis=2).cumsum(0)]);a=L[0][:,1:];q=a[None]+k[None]*w[...,None];d=unit(a[-1]-a[0]);r=np.array([[d[0],-d[1]],[d[1],d[0]]]);return q@r
def strip(nm,kind,L,J,cuts,mat,dirs,rows=None,s=1,tol=1.):
 for a,b in zip(cuts,cuts[1:]):
  q=L[:,a:b+1];r=range(len(L)) if rows is None else rows;sheet(f'{nm}{a}',kind,q*[s,1,1],mat,tol,'u',1.,(2,2),rows=list(r),cols=sorted({0,b-a,*[v-a for v in J if a<=v<=b]}),flat=laid(q,dirs[a:b+1])*[1,s])
def across(a,b):d=(b-a)[:,1:];return d/np.maximum(np.linalg.norm(d,axis=1)[:,None],1e-6)
RF=(0,.04,.46,.54,1.);RD=np.array([.3,15.,19.,37.,41.]) 
RB=np.array([.3,20.,24.,43.,47.]) # the same at the belt, where the frame thickens into the door
# inner pressing beside the window: place across the band, depth behind the skin
def lowdepth(d):return np.stack([0*d+.3,0*d+44,0*d+47,d-3,d])
def ringline(k,P):
 "The inner pressing of a door as five closed lines: hinge edge up, round the window, latch edge down, bottom back."
 h,w=P.shape[:2];B=band(k,RF);NB=outward(band(k,np.linspace(0,1,9)))[[0,1,4,4,8]];hb=np.clip(1-(B[-1,:,2]-B[-1,0,2])/150,0,1)**1.5;W_=B-NB*(RD[:,None]*(1-hb)+RB[:,None]*hb)[...,None]
 R_=[];V=[];Zi=lambda z:371+(z-281)*(1-90/np.maximum(TOPZ(P[0,0,1])-6-281,1))
 yf=lambda c,z:np.interp(z,c[:,2],c[:,1]);corner=[yf(P[:,0],371.)+46,yf(P[:,-1],371.)-46]
 for Q,sg,wb in((P[:,0],1,WBELT[k][0]),(P[::-1,-1],-1,WBELT[k][1]),(P[0,::-1],0,0)):
  if sg:
   c=Q if sg>0 else Q[::-1];top=c[-1,2];zi=371+(Q[:,2]-281)*(top-371)/(top-281);u=np.clip((top-Q[:,2])/170,0,1);u=u*u*(3-2*u);I_=np.stack([yf(c,zi)+sg*(wb+(46-wb)*u),zi],1)
  else:u=0*Q[:,1]+1;w0=(Q[:,1]-Q[-1,1])/(Q[0,1]-Q[-1,1]);I_=np.stack([corner[0]+(corner[1]-corner[0])*w0,0*w0+371],1)
  L=[]
  for r,f in enumerate(RF):yz=Q[:,1:]+(I_-Q[:,1:])*f;x=side(yz[:,0],yz[:,1])[:,0];d=x-CARD(yz[:,1]);L.append(np.stack([x-(RB[r]*(1-u)+lowdepth(d)[r]*u if r<3 else lowdepth(d)[r]*np.minimum(1,.25+u*3)+RB[r]*np.maximum(0,.75-u*3)),yz[:,0],yz[:,1]],1))
  R_.append(np.array(L));V.append(unitrows(I_-Q[:,1:]))
 nW=W_.shape[1];full=np.concatenate([R_[0],W_,R_[1],R_[2][:,1:]],1);dirs=np.concatenate([V[0],across(band(k,[0])[0],band(k,[1])[0]),V[1],V[2][1:]]);return full,dirs,(0,h,h+nW,h+nW+h,h+nW+h+w-1)
def ringpick(k,P,R,C):
 h,w=P.shape[:2];b=band(k,(0,.3,.6,1));J=sorted({*thin(b.transpose(1,0,2),TOL[lod]*(.6 if lod<1 else .8)).tolist(),*SEG});nW=b.shape[1]
 return J,[*R]+[h+v for v in J]+[h+nW+(h-1-v) for v in R[::-1]]+[h+nW+h+(w-1-v)-1 for v in C[::-1] if v<w-1]
def frames(s,n):
 for k in'FR':
  y0,y1=(lambda z:CUTF(z)+GAP,lambda z:CUTM(z)-GAP) if k=='F' else (lambda z:CUTM(z)+GAP,lambda z:CUTR(z)-GAP)
  P=doorgrid(y0,y1);R,C=doorpick(P);full,dirs,cut_=ringline(k,P);J,cols=ringpick(k,P,R,C)
  if lod<2:cols=sorted({*cols,*[v for v in thin(full[1:].transpose(1,0,2),(1.,2.5)[lod]).tolist()]})
  # outside: painted band from the roof edge or windscreen to the window, one skin with the pressing behind it
  f=[0,.08,.2,.35,.55,.8,1] if lod<2 else [0,.35,1];b=band(k,f);nn=outward(b);L=np.concatenate([b[:1]-nn[:1]*1.,b,b[-1:]-nn[-1:]*6]);dv=across(b[0],b[-1]);low=lambda q:q+A(-2,0,-10);L=np.concatenate([low(L[:,:1]),L,low(L[:,-1:])],1);dv=np.concatenate([dv[:1],dv,dv[-1:]])
  with part(f'frame{k}{n}',face=(s,0,.2)):strip('o','pwhite',L,[0]+[v+1 for v in J]+[L.shape[1]-1],[0,*(v+1 for v in SEG[1:-1]),L.shape[1]-1],'Body',dv,s=s)
  if k=='F': # the top of the door ahead of the window: from the skin's edge in to the foot of the windscreen pillar
   e0=band(k,np.linspace(0,.55,9))[:,0];y=np.linspace(P[-1,0,1],e0[-1,1],9);e1=skin(y,0*y+5.);m=(e0+e1)/2+A(0,0,5)*np.sin(np.linspace(pi/2,0,9))[:,None]
   with part(f'shoulder{n}',face=(0,0,1)):sheet('s','pwhite',np.array([e1-A(4,0,3),e1+A(0,0,.6),m,e0+A(-2,0,1)])*[s,1,1],'Body',1.,'u',1,(3,2),even=True)
  # the pressing
  sel=(0,1,2,3,4) if lod<2 else (0,1,3,4) if lod<3 else (0,1,4)
  with part(f'doorin{k}{n}',face=(-s,0,0)):
   h=P.shape[0];cu=sorted({0,h,h+SEG[1],h+SEG[2],cut_[2],cut_[3]-1,full.shape[1]-1});strip('p','jamb',full,cols,cu,'Mech',dirs,sel,s)
  # rubber seal on the step, one closed loop with its joint at the bottom
  mid=full[1]*.55+full[2]*.45;nq=np.concatenate([0*full[0,:h]+[1,0,0],outward(band(k,(0,.3,.6)))[1],0*full[0,cut_[2]:]+[1,0,0]]);mid=mid-nq*5
  if lod<3:
   with part(f'seal{k}{n}'):
    q=np.roll(mid[cols[:-1]],-len(cols)+1+len(C)//2,0);q=np.concatenate([q,q[:1]]);along('s','rubber',ring(15,11,4,1),q*[s,1,1],(s*.94,0,.34),False,mat='Mech',tol=2,least=(12,4),dens=.8)
  # black strip round the window, outside
  if 1:
   j0,j1=(0,SEG[2]) if k=='F' else (SEG[1],SEG[3]);c=band(k,(1,))[0][j0:j1+1];N1=outward(band(k,(.6,.8,1)))[-1][j0:j1+1];d3=unitrows(band(k,(.7,))[0]-band(k,(1,))[0])[j0:j1+1];S_=[(1,-3),(1,2.2),(3.5,4),(11,4),(14,2),(14.5,-3)]
   lofted(f'winstrip{k}{n}','trimblack',mir(np.stack([c+d3*a+N1*z for a,z in S_+S_[:1]],1),s),'Body',(.7,1,1,.8)[lod],(4,5))
  # glass with its rubber channel, the rubber lips at the bottom of the window
  if k=='F':
   T_=[(819,513.4),(844,494),(887,467),(920,448),(952,437),(1000,431.5),(1040,430.4),(1081,430)];g=coons(np.linspace((819,576),(1059,572),44),path(T_,44),path([(819,576),(819,513.4)],13),path(GI['F'][2],13)[::-1]);leg=[[(819,592),(819,514.4)],T_,GI['F'][2]+[(1056.2,590)]]
  else:
   p=[path(RI[0],24),path(RI[2],24)];q=np.linspace(0,23,13).astype(int);g=coons(np.linspace(p[0][0],p[1][-1],44),path(RI[1],44),p[0][q],p[1][::-1][q]);leg=[[(1111.2,590)]+RI[0],RI[1],RI[2]+[(1397,585)]]
  g[0,:,1]+=6;pane(f'glass{k}{n}',G(g,9,s),(s,0,0),least=(4,3),tol=(1,1,.8,.4)[lod])
  a=[path(q,m,len(q)>2) for q,m in zip(leg,(14,20,14))];a=np.concatenate([a[0]]+[v[1:] for v in a[1:]]);c=G(a);t=unitrows(np.gradient(c,axis=0));xg=G(a+[0,.5])-G(a-[0,.5]);nn=unitrows(np.cross((0,1,0),xg));nn*=np.sign(nn[:,:1]);v=unitrows(np.cross(nn,t));ce=G([(960 if k=='F' else 1240,510)])[0];v*=np.sign(((ce-c)*v).sum(1))[:,None]
  J2=sorted({*thin(c[:,None],TOL[lod]*.8).tolist(),13,32})
  for nm,S_ in() if lod>2 else (('run',[(-1,-.8),(8.5,-1.2),(10,-3),(10,-8.6),(-1,-8.6)]),('runin',[(-1,-13.4),(10,-13.4),(9,-19),(3,-40),(-1,-40)])):
   q=np.stack([c+v*x+nn*z for x,z in S_+S_[:1]],1);lofted(f'{nm}{k}{n}','rubber',mir(q[J2],s),'Mech',.01,(2,6),upto=2)
  m0,m1=(744,1080.) if k=='F' else (1082.2,1411);y=Yp(np.linspace(m0,m1,16));z=TOPZ(y);sec=lambda S_:np.array([np.stack([s*(XG(z+c)-a),y,z+c],1) for a,c in S_+S_[:1]]).transpose(1,0,2)
  lofted(f'belt{k}{n}','trimblack',sec([(-15,-12),(-15,1),(-12,7),(-5,11),(7,12),(8.5,9),(8.5,-12)]),'Body',.6,(2,7));lofted(f'beltin{k}{n}','rubber',sec([(13.5,-16),(13.5,9),(17,9),(25,3),(25,-16)]),'Mech',1.,(2,5),upto=2)
 L=np.array([G([(1275,420),(1273,480),(1272,530),(1270,588)],o,s) for o in(5,5)]);L[0,:,1]-=11;L[1,:,1]+=11
 both(f'bar{n}','rubber',L,(s,0,0),4.4,'rubber','Body',dens=1,least=(2,3));L[...,0]-=s*8.6;both(f'barin{n}','rubber',L,(-s,0,0),6,'rubber','Body',dens=1,least=(2,3))
unitrows=lambda q:q/np.maximum(np.linalg.norm(q,axis=-1,keepdims=True),1e-9)
def sail(s,off):
 "Frame in the plane of the front window's lower corner, and the corner's outline in it."
 px=np.array([(747,578),(820,577),(820,513),(806,523),(790,535),(770,552)],float);p=G(px,off,1);o=p.mean(0);n=unit(np.cross(p[1]-p[0],p[2]-p[0]));n=n*np.sign(n[0]);x=unit(A(0,1,0)-n*n[1]);y=np.cross(n,x);L=np.stack([(p-o)@x,(p-o)@y],1);M=A(s,1,1)
 return Fr(o*M,x*M*s,y*M),L*[s,1]
def mirror(s,n):
 f,L=sail(s,2.);L=L if s>0 else L[::-1];L=rounded(L,[9,3,5,20,20,16] if s>0 else [16,20,20,5,3,9],5 if lod<1 else 2);slab(f'mirrorfoot{n}','trimblack',L,9,f.at(0,0,-4),mat='Body',b=2.5)
 f,L=sail(s,43.);L=np.stack([-L[:,0],L[:,1]],1);L=L if s<0 else L[::-1];L=rounded(L*[1.04,1.04],[9,3,5,20,20,16] if s<0 else [16,20,20,5,3,9],5 if lod<1 else 2);slab(f'cornercover{n}','trimgrey',L,7,Fr(f.o,-f.x,f.y),mat='Mech',b=3)
 # shell: a deep cup open to the rear, its rim, the glass set back in it
 o=A(s*1036,-441,994);f=Fr(o,(1,s*.07,0),(0,.02,1));f=f if f.z[1]<0 else Fr(o,-f.x,f.y);t=np.linspace(0,2*pi,97)+pi/4;e=lambda q:np.sign(q)*np.abs(q)**(2/3.4);a=e(np.cos(t));b=e(np.sin(t));out=np.sign(f.x[0]*s) # outer end a little lower, as on the real shell
 r=lambda k,c,g=0.:f(112*a*k,(72*b*(1-.10*(a*out+1)/2)-3*(a*out+1))*k,c);w=np.linspace(0,pi/2,16)
 base=np.stack([112*a,72*b*(1-.10*(a*out+1)/2)-3*(a*out+1)],1);J=thin(base[:,None],(.32,.9,2.6,5.)[lod])
 S0=np.array([r(1,2),r(1,30),r(.995,52)]+[r(cos(v)**.62*.995,52+96*sin(v)) for v in w[1:]])
 with part(f'mirror{n}'):sheet('s','trimblack',S0,'Body',(.8,1.,.9,.6)[lod],'u',1.,(4,8),cols=J)
 with part(f'mirrorface{n}',face=(0,1,0)):
  sheet('r','trimblack',np.array([r(1,2),r(.985,-2),r(.955,-3),r(.925,-1),r(.915,10)]),'Body',1,'u',1,(4,5),rows=(0,1,2,3,4) if lod<1 else (0,2,4) if lod<2 else (0,4),cols=J);k=J[:-1];g=base*.915;q=r(.915,10)[k];h=(g[k]*[1,1]) ;poly('m','mirror',q,h if f.x[0]*1>0 else h,mat='Body')
 # neck from the foot into the shell
 with part(f'mirrorarm{n}'):along('a','trimblack',ring(100,62,24,5 if lod<1 else 2),np.array([A(s*860,-556,956),A(s*890,-550,962),A(s*925,-538,972),A(s*962,-522,984)]),(0,1,0),mat='Body',tol=.6,scale=lambda i,q:np.array(q)*((1.22,1.12),(1.02,1.),(.92,.96),(.9,.94))[i])
def grid2(y0,y1,z0,z1,V,T):
 v=np.asarray(V)[:,None];t=np.asarray(T);y=np.repeat(((y0(500.)+(y1(500.)-y0(500.))*t))[None],len(v),0)
 for _ in range(6):z=z0(y)+(z1(y)-z0(y))*v;y=y0(z)+(y1(z)-y0(z))*t[None]
 return y,z
def door(s,n):
 F=(s,0,0)
 for k,a,b in(('F',lambda z:CUTF(z)+GAP,lambda z:CUTM(z)-GAP),('R',lambda z:CUTM(z)+GAP,lambda z:CUTR(z)-GAP)):
  P=doorgrid(a,b);R,C=doorpick(P);h,w=P.shape[:2];fr_=lambda I,m:[0]+[v+1 for v in I]+[m+1] if lod<3 else I;panel(f'door{k}{n}','pwhite',mir(P,s),F,deep=5,rows=fr_(R,h),cols=fr_(C,w))
 frames(s,n);mirror(s,n)
 for k,px,py in(('F',1032,613),('R',1338,608)):
  p=side(Yp(px),Zp(px,py));f=Fr(p*[s,1,1]+A(-s*1,0,0),(0,s*1.,0),(0,0,1));blob(f'cup{k}{n}','trimblack',f,104,30,3,back=2,least=(2,12),p=3.4,nu=96);blob(f'handle{k}{n}','trimblack',f.at(0,4,6),96,15,20,back=6,least=(4,12),p=3.2,dens=1.2,nu=96,nv=16)
  if k=='F':disc(f'lockcyl{n}','chrome',f.at(-86,-3,3)(0,0,0),[(9,0),(9,3),(7.5,4.2),(6,3.4),(0,3.4)],F,20,mat='Body',upto=1) if 0 else None
 for k,a,b in(('F',704,1066),('R',1075,1306)):
  y=np.linspace(Yp(a),Yp(b),22);z0=Zp(1000,711);P=[]
  for h,d in((-24,-1),(-22,7),(-14,10),(14,10),(22,7),(24,-1)):q=side(y,z0+h).copy();q[:,0]+=d;P.append(q)
  P=np.array(P);e=np.concatenate([P[:,:1],P,P[:,-1:]],1);e[:,0,0]-=11;e[:,-1,0]-=11;e[:,0,1]-=2;e[:,-1,1]+=2
  with part(f'mould{k}{n}',face=(s,0,0)):sheet('m','pwhite',mir(e,s),'Body',1,'u',1,(4,4))
CARD=lambda z:np.interp(z,[281,420,560,760,940],[846,850,850,846,832])
def doorgrid(a,b):
 "The skin of a door below its window, rolled over the shoulder right up to the strip under the glass."
 P=rows_between(a,b,fix(281),lambda y:TOPZ(y)-6,22,31);y=P[-1,:,1];u=u_at(y,P[-1,:,2]);return np.concatenate([P,np.array([skin(y,u+(5-u)*f) for f in(.33,.66,1)])])
def doorpick(P):
 "Rows and columns that the skin and the pressing of a door both use, so that they meet at every distance."
 h,w=P.shape[:2];return sorted({*thin(P,TOL[lod] if lod else .5).tolist(),0,1,h-2,h-1}),sorted({*thin(P.transpose(1,0,2),TOL[lod]).tolist(),0,1,w-2,w-1})
def hinge(k,n,s,j,y,x,z):
 "Upper or lower hinge, door half: two ears bolted to the door's front edge, the bracket and the pin between them."
 q=f'{k}{n}{j}';o=A(s*x,y,z)
 for i,e in enumerate((1,-1)):
  slab(f'hingeear{q}{i}','jamb',rounded(np.array([(-17,-15),(17,-15),(17,15),(-17,15)],float),[4,4,11,11] if e>0 else [11,11,4,4],3),4,Fr(o+A(0,0,e*44),(1.,0,0),(0,0,1)),mat='Mech',b=1);bolt(f'hingebolt{q}{i}',Fr(o+A(0,-4 if 0 else -4,e*46),(1.,0,0),(0,0,1)),13,8,True,'boltzinc',1)
  slab(f'hingearm{q}{i}','jamb',rounded(np.array([(-20,2),(20,2),(20,-24),(9,-44),(-9,-44),(-20,-24)],float)[::-1],[2,8,8,8,8,2],3),4,Fr(o+A(0,0,e*28-2),(1.,0,0),(0,1.,0)),mat='Mech',b=.8,upto=2)
 disc(f'hingepin{q}','boltzinc',o+A(0,-31,-34),[(0,0),(7.5,0),(7.5,4),(5,4),(5,64),(6.5,64),(6.5,68),(0,68)],(0,0,1),14,mat='Mech',upto=1)
def doorside(s,n):
 "What an open door shows: trim card with its fittings, hinges, harness boot and latch."
 up,ny,F=(0,0,1),(0,-s,0),(-s,0,0)
 for k,a,b in(('F',lambda z:CUTF(z)+GAP,lambda z:CUTM(z)-GAP),('R',lambda z:CUTM(z)+GAP,lambda z:CUTR(z)-GAP)):
  ins=lambda z,w0:40+(max(.62*w0,40)-40)*(lambda u:u*u*(3-2*u))(np.clip((np.asarray(z,float)-770)/170,0,1))
  V=np.unique(np.concatenate([np.linspace(0,1,15),[.755,.775,.795,.625,.645,.665]]));T=np.linspace(0,1,31);y,z=grid2(lambda z:a(z)+ins(z,WBELT[k][0]),lambda z:b(z)-ins(z,WBELT[k][1]),fix(364),lambda y:TOPZ(y)-8,V,T)
  relief=7*np.exp(-((V-.93)/.07)**2)[:,None]-(4.5*(np.isclose(V,.775)|np.isclose(V,.645)))[:,None]*np.clip((T-.36)/.05,0,1)[None] if k=='F' else 6*np.exp(-((V-.93)/.07)**2)[:,None]+0*T[None]
  Q=np.stack([CARD(z)-9-relief,y,z],-1);h,w=Q.shape[:2];R=sorted({0,h-1,*thin(Q,(.8,2.,3.,5.)[lod]).tolist()});C=sorted({0,w-1,*thin(Q.transpose(1,0,2),(.8,1.6,3.,5.)[lod]).tolist()});fr_=lambda I,m:[0]+[v+1 for v in I]+[m+1] if lod<3 else I
  panel(f'card{k}{n}','trimgrey',mir(Q,s),F,'Mech',24,'tblr',3,1.2,(2,2),rows=fr_(R,h),cols=fr_(C,w))
  y=np.linspace(Q[-1,0,1]+1,Q[-1,-1,1]-1,12);z=TOPZ(y)-8;c=CARD(z)-9-relief[-1].mean();g=XG(z)-26;lofted(f'cardtop{k}{n}','trimgrey',mir(np.stack([np.stack([v,y,q],1) for v,q in((c+1,z-10),(c,z),(c+2,z+6),(c+8,z+10),(g-4,z+11),(g,z+8),(g,z-10),(c+1,z-10))],1),s),'Mech',.7,(3,6))
  y0,y1=float(a(np.array(600.))),float(b(np.array(600.)));cx=lambda z,d=9.:s*(float(CARD(z))-d);at=lambda y,z,d=9.:A(cx(z,d),y,z)
  # hinge edge: hinges and the ribbed rubber boot round the wires; latch edge: latch, striker opening, screws
  face=lambda c,z,sg:float(c(np.array(float(z))))+sg*46*.5
  for j,z in enumerate((430.,790.)):hinge(k,n,s,j,face(a,z,1)-.5,896,z)
  z=612.;disc(f'boot{k}{n}','rubber',A(s*898,face(a,z,1)+2,z),[(0,0),(33,0),(33,6)]+[(24+(5 if i%2 else 0),9+i*5) for i in range(9)]+[(29,54),(29,60),(0,60)],(0,-1,0),24,mat='Mech',upto=2)
  z=760. if k=='F' else 830.;p=A(s*890,face(b,z,-1)+.5,z);f=Fr(p,(0,0,s*1.) if s>0 else (0,0,1),(1.,0,0));f=f if f.z[1]>0 else Fr(p,-f.x,f.y)
  slab(f'latch{k}{n}','boltzinc',rounded(np.array([(-46,-27),(46,-27),(46,27),(-46,27)],float),[9]*4,3),3.5,f,mat='Mech',b=1);box(f'latchslot{k}{n}','plasticdark',f(-4,6,3.3),52,20,1,8,mat='Mech',x=f.x,y=f.y,n=2,upto=2)
  tube(f'latchfork{k}{n}','castiron',[f(8,-3,3),f(8,-3,9),f(4,3,11),f(-6,9,11),f(-10,14,9),f(-10,14,3)],4.5,mat='Mech',n=8,k=9,upto=1)
  for j,(u,v) in enumerate(((36,-15),(-36,-15),(-36,15))):disc(f'latchscrew{k}{n}{j}','boltzinc',f(u,v,3.2),[(8.5,-1),(8.5,.6),(6.5,2),(3.2,2.4),(3.2,.6),(0,.6)],f.z,18,mat='Mech',upto=0)
  if k=='F':z=640.;p=A(s*925,face(b,z,-1)+26.5,z);box(f'doorlabel{n}','label',A(s*920,float(b(np.array(z)))-3.2,z),30,84,.5,1.5,mat='Mech',x=(1,0,0),y=up,edge=0,upto=1) if 0 else None
  for j,(u,z) in enumerate(((.06,378),(.5,372),(.94 if k=='F' else .8,378))):
   yy=y0+(y1-y0)*(.06+.86*u);disc(f'clip{k}{n}{j}','plastic',at(yy,z,8),[(10,-1 if lod<1 else -12),(10,1.4),(7,3),(0,3)],F,16,mat='Mech',upto=0)
  if k=='F':
   L=y1-y0;Y=lambda u:y1-46-u*(L-92) # u 0 at the latch, 1 at the hinge
   # armrest: a padded bar that starts at the latch edge and rises into the panel with handle and switches
   U=np.linspace(0,1,25);dp=np.interp(U,[0,.03,.10,.55,.75,.97,1],[14,36,58,60,50,30,8]);zt=np.interp(U,[0,.5,.8,1],[694,694,716,742]);zb=np.interp(U,[0,.10,.5,.85,1],[596,582,584,628,690]);S_=[]
   for c in range(len(U)):
    e,t_,u_=dp[c],zt[c],zb[c];q=rounded(np.array([(-6,t_),(e,t_),(e,u_+14),(e*.35,u_),(-6,u_)],float),[1,min(18,e*.45),min(26,e*.6),12,1],4);S_.append(np.stack([[cx(z_,9+7*0+d_) for d_,z_ in q],0*q[:,0]+Y(U[c]),q[:,1]],1))
   lofted(f'armrest{n}','trimgrey',np.array(S_),'Mech',(.7,1.6,2.4,3.)[lod],(6,6))
   pl=lambda u,d,up_:A(cx(700,9+d),Y(u),float(np.interp(u,U,zt))+up_);tilt=unit(pl(.80,0,0)-pl(.58,0,0));bx=(1.,0,0);f=Fr(pl(.66,28,-.6),bx,tilt if s>0 else tilt);f=f if f.z[2]>0 else Fr(f.o,-f.x,f.y)
   slab(f'switchplate{n}','plastic',rounded(np.array([(-24,-90),(24,-90),(22,90),(-22,90)],float),[12]*4,4),4,f,mat='Mech',b=1.2,upto=2)
   sw=[(-10,-62),(10,-62),(-10,-28),(10,-28),(0,14),(0,54)] if s>0 else [(0,-30)]
   for j,(u,v) in enumerate(sw):box(f'switch{n}{j}','plasticdark',f(u,v,3.8),15,24,5,3,mat='Mech',x=f.x,y=f.y,top=.84,edge=1,upto=1)
   box(f'pull{n}','plasticdark',pl(.30,30,-.4),26,150,1.2,11,mat='Mech',upto=2)
   hy=Y(.76);blob(f'innercup{n}','plasticdark',Fr(at(hy,800,8.6),ny,up),66,27,3,'Mech',back=2,p=3.4,least=(2,8),nu=64);tube(f'innerhandle{n}','plasticdark',[at(hy+s*0-50,803,10),at(hy-44,803,20),at(hy,804,24),at(hy+44,803,20),at(hy+50,803,10)],8.5,mat='Mech',n=10,k=11,upto=2)
   # map pocket: a wall standing off the card, open at the top; the red lamp at its rear end
   ya,yb=Y(.14),Y(.93);w_=rounded(np.array([(0,0),(44,8),(46,24),(40,96),(35,96),(35,26),(30,16),(0,12)],float),[1,12,8,2,2,8,6,1],3)
   lofted(f'pocket{n}','trimgrey',np.array([np.stack([[cx(384+v,9+u*e) for u,v in w_],0*w_[:,0]+q,384+w_[:,1]],1) for q,e in((ya,.05),(ya-14,.7),(ya-34,1),(ya-90,1),(yb+90,1),(yb+34,1),(yb+14,.7),(yb,.05))]),'Mech',(.7,1.4,2.,3.)[lod],(6,7))
   box(f'doorlamp{n}','lampred',at(Y(.045),440,8),24,84,7,3,mat='Mech',x=ny,y=up,edge=1.5,n=2,upto=2)
   disc(f'speaker{n}','speaker',at(Y(.80),540,8),[(80,-2),(80,3),(76,6),(72,4),(36,6),(0,7)],F,36,mat='Mech',upto=2)
   disc(f'lockgrommet{n}','plastic',A(s*(float(CARD(930))+4),Y(.18),float(TOPZ(Y(.18)))+2.4),[(11,-3),(11,1),(8,2.4),(4.4,1.2),(0,1.2)],up,16,mat='Mech',upto=1);disc(f'lockknob{n}','plastic',A(s*(float(CARD(930))+4),Y(.18),float(TOPZ(Y(.18)))+3),[(0,0),(4,0),(4,14),(6,16),(6.5,28),(4,31),(0,31)],up,14,mat='Mech',upto=1)
  else:
   ym=y0+(y1-y0)*.42;box(f'kickplate{n}','cagemesh',at(ym,560,3),600,300,10,10,mat='Mech',x=ny,y=up,edge=1)
   for j in range(8):u,v=[(-282,132),(0,132),(282,132),(282,0),(282,-132),(0,-132),(-282,-132),(-282,0)][j];bolt(f'kickbolt{n}{j}',Fr(A(cx(560,13),ym+u,560+v),ny,up),10,6,False,'boltzinc',0)
   disc(f'blank{n}','plastic',at(y0+130,800),[(30,-2 if lod<1 else -12),(30,2),(26,5),(0,5)],F,24,mat='Mech',upto=2)
   W=np.array(RI[1]+RI[2][1:]);top=lambda y:float(Zp(*[np.interp((y+WB/2)/3.0233+493,W[:,0],W[:,i]) for i in(0,1)]))-6;Y_=np.linspace(500,1040,6)
   for j,y in enumerate(Y_):z=top(y)-6;tube(f'windowbar{n}{j}','blacksteel',[(cx(900,15),y,900),(s*(float(XG(z))-54),y,z)],7,mat='Mech',n=8,k=2,soft=False)
   box(f'barrail{n}',"blacksteel",at(770,905,3),620,34,12,4,mat='Mech',x=ny,y=up,edge=1);L=[(s*(float(XG(top(y)-14))-52),y,top(y)-14) for y in np.linspace(470,1070,7)]
   tube(f'barrailtop{n}','blacksteel',L,8,mat='Mech',n=8,k=12)
   for j in(0,1,2):bolt(f'barbolt{n}{j}',Fr(at(555+j*215,905,15.0),ny,up),13,8,True,'boltzinc',0)

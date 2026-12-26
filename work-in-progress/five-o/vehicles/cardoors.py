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
_LAID={}
def flatten(L,k):
 "Rolls a bent strip out flat without leaning or squeezing its texture: least squares conformal map, then four rounds that give every triangle its true size back."
 key=(L.shape,float(np.abs(L).sum()));g=laid(L,k)
 if key in _LAID:return _LAID[key]
 h,w=L.shape[:2];P=L.reshape(-1,3);i=np.arange(h*w).reshape(h,w);q=[i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]];t=np.concatenate([np.stack([q[a].ravel() for a in f],1) for f in((0,1,2),(0,2,3),(0,1,3),(1,2,3))])
 a,b=P[t[:,1]]-P[t[:,0]],P[t[:,2]]-P[t[:,0]];l=np.linalg.norm(a,axis=1);A_=np.linalg.norm(np.cross(a,b),axis=1);ok=(l>1e-4)&(A_>1e-4);t,a,b,l,A_=t[ok],a[ok],b[ok],l[ok],A_[ok];X=np.zeros((len(t),3),complex);X[:,1]=l;X[:,2]=((a*b).sum(1)+1j*A_)/l
 n=h*w;m=len(t);M=np.zeros((m,n),complex);W=np.stack([X[:,2]-X[:,1],X[:,0]-X[:,2],X[:,1]-X[:,0]],1)/np.sqrt(A_)[:,None]
 for c in range(3):np.add.at(M,(np.arange(m),t[:,c]),W[:,c])
 z=(g[...,0]+1j*g[...,1]).ravel();H=M.conj().T@M+1e-7*np.trace((M.conj().T@M).real)/n*np.eye(n);flip=((z[t[:,1]]-z[t[:,0]]).conj()*(z[t[:,2]]-z[t[:,0]])).imag@A_<0;z=z.conj() if flip else z
 e0,e1=0,n-1;fix=[e0,e1];free=np.setdiff1d(np.arange(n),fix);u=z.copy();u[free]=np.linalg.solve(H[np.ix_(free,free)],-H[np.ix_(free,fix)]@z[fix])
 C=np.zeros((n,n));wt=[];tr=((0,1,2),(1,2,0),(2,0,1))
 for p,o,r_ in tr:
  cot=((X[:,p]-X[:,r_]).conj()*(X[:,o]-X[:,r_])).real/A_;cot=np.clip(cot,.02,50);wt.append(cot);np.add.at(C,(t[:,p],t[:,o]),-cot);np.add.at(C,(t[:,o],t[:,p]),-cot);np.add.at(C,(t[:,p],t[:,p]),cot);np.add.at(C,(t[:,o],t[:,o]),cot)
 Ci=np.linalg.inv(C+1e-6*np.trace(C)/n*np.eye(n))
 for _ in range(12):
  S=sum(c*(u[t[:,p]]-u[t[:,o]])*(X[:,p]-X[:,o]).conj() for (p,o,_r),c in zip(tr,wt));R=S/np.maximum(abs(S),1e-12);B=np.zeros(n,complex)
  for (p,o,_r),c in zip(tr,wt):d=c*R*(X[:,p]-X[:,o]);np.add.at(B,t[:,p],d);np.add.at(B,t[:,o],-d)
  u=Ci@B
 z0=z-z.mean();u=u-u.mean();rot=(z0*u.conj()).sum();u=u*rot/abs(rot);u=u.conj() if flip else u;_LAID[key]=np.stack([u.real,u.imag],-1).reshape(h,w,2);return _LAID[key]
def strip(nm,kind,L,J,cuts,mat,dirs,rows=None,s=1,tol=1.):
 for a,b in zip(cuts,cuts[1:]):
  q=L[:,a:b+1];r=range(len(L)) if rows is None else rows;sheet(f'{nm}{a}',kind,q*[s,1,1],mat,tol,'u',1.,(2,2),rows=list(r),cols=sorted({0,b-a,*[v-a for v in J if a<=v<=b]}),flat=flatten(q,dirs[a:b+1])*[1,s])
def across(a,b):d=(b-a)[:,1:];return d/np.maximum(np.linalg.norm(d,axis=1)[:,None],1e-6)
RF=(0,.04,.46,.54,1.);RD=np.array([.3,15.,19.,37.,41.]) 
RB=np.array([.3,20.,24.,43.,47.]) # the same at the belt, where the frame thickens into the door
# inner pressing beside the window: place across the band, depth behind the skin
def lowdepth(d):return np.stack([0*d+.3,0*d+44,0*d+47,d-3,d])
KR=340. # lower edge of the inner pressing's rim, about 55 mm above the bottom of the door on doorshell.png
def ringline(k,P):
 "The inner pressing of a door as five closed lines: hinge edge up, round the window, latch edge down, bottom back."
 h,w=P.shape[:2];B=band(k,RF);NB=outward(band(k,np.linspace(0,1,9)))[[0,1,4,4,8]];hb=np.clip(1-(B[-1,:,2]-B[-1,0,2])/150,0,1)**1.5;W_=B-NB*(RD[:,None]*(1-hb)+RB[:,None]*hb)[...,None]
 R_=[];V=[];Zi=lambda z:KR+(z-281)*(1-90/np.maximum(TOPZ(P[0,0,1])-6-281,1))
 yf=lambda c,z:np.interp(z,c[:,2],c[:,1]);corner=[yf(P[:,0],KR)+46,yf(P[:,-1],KR)-46]
 for Q,sg,wb in((P[:,0],1,WBELT[k][0]),(P[::-1,-1],-1,WBELT[k][1]),(P[0,::-1],0,0)):
  if sg:
   c=Q if sg>0 else Q[::-1];top=c[-1,2];zi=KR+(Q[:,2]-281)*(top-KR)/(top-281);u=np.clip((top-Q[:,2])/170,0,1);u=u*u*(3-2*u);I_=np.stack([yf(c,zi)+sg*(wb+(46-wb)*u),zi],1)
  else:u=0*Q[:,1]+1;w0=(Q[:,1]-Q[-1,1])/(Q[0,1]-Q[-1,1]);I_=np.stack([corner[0]+(corner[1]-corner[0])*w0,0*w0+KR],1)
  L=[]
  for r,f in enumerate(RF):yz=Q[:,1:]+(I_-Q[:,1:])*f;x=side(yz[:,0],yz[:,1])[:,0];d=x-CARD(yz[:,1]);L.append(np.stack([x-(RB[r]*(1-u)+lowdepth(d)[r]*u if r<3 else lowdepth(d)[r]*np.minimum(1,.25+u*3)+RB[r]*np.maximum(0,.75-u*3)),yz[:,0],yz[:,1]],1))
  R_.append(np.array(L));V.append(unitrows(I_-Q[:,1:]))
 nW=W_.shape[1];full=np.concatenate([R_[0],W_,R_[1],R_[2][:,1:]],1);dirs=np.concatenate([V[0],across(band(k,[0])[0],band(k,[1])[0]),V[1],V[2][1:]]);return full,dirs,(0,h,h+nW,h+nW+h,h+nW+h+w-1)
def ringpick(k,P,R,C):
 h,w=P.shape[:2];b=band(k,(0,.3,.6,1));J=sorted({*thin(b.transpose(1,0,2),TOL[lod]*(.2 if lod<1 else .8)).tolist(),*SEG});nW=b.shape[1]
 return J,[*R]+[h+v for v in J]+[h+nW+(h-1-v) for v in R[::-1]]+[h+nW+h+(w-1-v)-1 for v in C[::-1] if v<w-1]
def frames(s,n):
 for k in KS:
  y0,y1=(lambda z:CUTF(z)+GAP,lambda z:CUTM(z)-GAP) if k=='F' else (lambda z:CUTM(z)+GAP,lambda z:CUTR(z)-GAP)
  P=scoop(doorgrid(y0,y1),k);R,C=doorpick(P);full,dirs,cut_=ringline(k,P);J,cols=ringpick(k,P,R,C)
  if lod<2:cols=sorted({*cols,*[v for v in thin(full[1:].transpose(1,0,2),(1.,2.5)[lod]).tolist()]})
  # outside: painted band from the roof edge or windscreen to the window, one skin with the pressing behind it
  f=[0,.08,.2,.35,.55,.8,1] if lod<2 else [0,.35,1];b=band(k,f);nn=outward(b);L=np.concatenate([b[:1]-nn[:1]*1.,b,b[-1:]-nn[-1:]*6]);dv=across(b[0],b[-1]);low=lambda q:q+A(-2,0,-10);L=np.concatenate([low(L[:,:1]),L,low(L[:,-1:])],1);dv=np.concatenate([dv[:1],dv,dv[-1:]])
  with part(f'frame{k}{n}',face=(s,0,.2)):strip('o','pwhite',L,[0]+[v+1 for v in J]+[L.shape[1]-1],[0,*(v+1 for v in SEG[1:-1]),L.shape[1]-1],'Body',dv,s=s)
  if lod>2:
   q=np.stack([b[-1]-nn[-1]*9,b[1]-nn[1]*12,b[0]-nn[0]*3])
   with part(f'frame{k}{n}back',face=(-s,0,0)):strip('i','jamb',q,J,[*SEG],'Mech',across(q[0],q[-1]),s=s)
  if k=='F': # the top of the door ahead of the window: from the skin's edge in to the foot of the windscreen pillar
   e0=band(k,np.linspace(0,.55,9))[:,0];y=np.linspace(P[-1,0,1],e0[-1,1],9);e1=skin(y,0*y+5.);m=(e0+e1)/2+A(0,0,5)*np.sin(np.linspace(pi/2,0,9))[:,None]
   with part(f'shoulder{n}',face=(0,0,1)):sheet('s','pwhite',np.array([e1-A(4,0,3),e1+A(0,0,.6),m,e0+A(-2,0,1)])*[s,1,1],'Body',1.,'u',1,(3,2),even=True)
  # the pressing
  sel=(0,1,2,3,4) if lod<2 else (0,1,3,4) if lod<3 else (0,1,4)
  with part(f'doorin{k}{n}',face=(-s,0,0)):
   h=P.shape[0];cu={0,h,h+SEG[1],h+SEG[2],cut_[2],cut_[3]-1,full.shape[1]-1}
   if lod>1:strip('p','jamb',full,cols,sorted(cu),'Mech',dirs,sel,s)
   else: # round the latch the flat of the edge is one face with the mouth of the latch cut into it
    zc=full[2,:,2];I=np.arange(cut_[2]+1,cut_[3]-1);i0=int(I[np.abs(zc[I]-LZ[k]-64).argmin()]);i1=int(I[np.abs(zc[I]-LZ[k]+64).argmin()]);cols=sorted({*cols,i0,i1});cu=sorted({*cu,i0,i1});ia=cu.index(i0);strip('p','jamb',full,cols,cu[:ia+1],'Mech',dirs,sel,s);strip('q','jamb',full,cols,cu[ia+1:],'Mech',dirs,sel,s)
    strip('u','jamb',full,cols,[i0,i1],'Mech',dirs,(0,1,2),s);strip('v','jamb',full,cols,[i0,i1],'Mech',dirs,(3,4),s);J_=[v for v in cols if i0<=v<=i1];f_,o_=latchhole(k,s,y0,y1);W=np.concatenate([full[2,J_],full[3,J_][::-1]])*[s,1,1];loc=lambda W:np.stack([(W-f_.o)@f_.x,(W-f_.o)@f_.y],1);U=loc(W)
    if (U[:,0]*np.roll(U[:,1],-1)-np.roll(U[:,0],-1)*U[:,1]).sum()<0:W=W[::-1];U=U[::-1]
    with flipped(same=.999):poly('l','jamb',W,U,[(f_(o_[:-1,0],o_[:-1,1],0.),o_[:-1])],'Mech')
  # rubber seal on the step, one closed loop with its joint at the bottom
  mid=full[1]*.55+full[2]*.45;nq=np.concatenate([0*full[0,:h]+[1,0,0],outward(band(k,(0,.3,.6)))[1],0*full[0,cut_[2]:]+[1,0,0]]);mid=mid-nq*5
  if lod<3:
   with part(f'seal{k}{n}'):
    q=np.roll(mid[cols[:-1]],-len(cols)+1+len(C)//2,0);q=np.concatenate([q,q[:1]]);along('s','rubber',ring(15,11,4,1),q*[s,1,1],(s*.94,0,.34),False,mat='Mech',tol=(.6,2,2,2)[lod],least=(12,4),dens=.8)
  # black strip round the window, outside
  if 1:
   j0,j1=(0,SEG[2]) if k=='F' else (SEG[1],SEG[3]);c=band(k,(1,))[0][j0:j1+1];N1=outward(band(k,(.6,.8,1)))[-1][j0:j1+1];d3=unitrows(band(k,(.7,))[0]-band(k,(1,))[0])[j0:j1+1];S_=[(1,-3),(1,2.2),(3.5,4),(11,4),(14,2),(14.5,-3)]
   lofted(f'winstrip{k}{n}','trimblack',mir(np.stack([c+d3*a+N1*z for a,z in S_+S_[:1]],1),s),'Body',(.7,1,1,.8)[lod],(4,5))
  # glass with its rubber channel, the rubber lips at the bottom of the window
  if k=='F':
   T_=[(819,513.4),(844,494),(887,467),(920,448),(952,437),(1000,431.5),(1040,430.4),(1081,430)];g=coons(np.linspace((819,576),(1059,572),44),path(T_,44),path([(819,576),(819,513.4)],13),path(GI['F'][2],13)[::-1]);leg=[[(819,592),(819,514.4)],T_,GI['F'][2]+[(1056.2,590)]]
  else:
   p=[path(RI[0],24),path(RI[2],24)];q=np.linspace(0,23,13).astype(int);g=coons(np.linspace(p[0][0],p[1][-1],44),path(RI[1],44),p[0][q],p[1][::-1][q]);leg=[[(1111.2,590)]+RI[0],RI[1],RI[2]+[(1397,585)]]
  g[0,:,1]+=6;pane(f'glass{k}{n}',G(g,9,s),(s,0,0),least=(4,3),tol=(1,1,.4,.4)[lod])
  a=[path(q,m,len(q)>2) for q,m in zip(leg,(14,20,14))];a=np.concatenate([a[0]]+[v[1:] for v in a[1:]]);c=G(a);t=unitrows(np.gradient(c,axis=0));xg=G(a+[0,.5])-G(a-[0,.5]);nn=unitrows(np.cross((0,1,0),xg));nn*=np.sign(nn[:,:1]);v=unitrows(np.cross(nn,t));ce=G([(960 if k=='F' else 1240,510)])[0];v*=np.sign(((ce-c)*v).sum(1))[:,None]
  J2=sorted({*thin(c[:,None],TOL[lod]*(1.3 if lod<1 else .8)).tolist(),13,32})
  for nm,S_ in() if lod>2 else (('run',[(-1,-.8),(8.5,-1.2),(10,-3),(10,-8.6),(-1,-8.6)]),('runin',[(-1,-13.4),(10,-13.4),(9,-19),(3,-40),(-1,-40)])):
   q=np.stack([c+v*x+nn*z for x,z in S_+S_[:1]],1);lofted(f'{nm}{k}{n}','rubber',mir(q[J2],s),'Mech',.01,(2,6),upto=2)
  m0,m1=(744,1080.) if k=='F' else (1082.2,1411);y=Yp(np.linspace(m0,m1,16));z=TOPZ(y);sec=lambda S_:np.array([np.stack([s*(XG(z+c)-a),y,z+c],1) for a,c in S_+S_[:1]]).transpose(1,0,2)
  lofted(f'belt{k}{n}','trimblack',sec([(-15,-12),(-15,1),(-12,7),(-5,11),(7,12),(8.5,9),(8.5,-12)]),'Body',.6,(2,7));lofted(f'beltin{k}{n}','rubber',sec([(13.5,-16),(13.5,9),(17,9),(25,3),(25,-16)]),'Mech',(.4,1.,1.,1.)[lod],(2,5),upto=2)
 if 'R' in KS:
  L=np.array([G([(1275,420),(1273,480),(1272,530),(1270,588)],o,s) for o in(5,5)]);L[0,:,1]-=11;L[1,:,1]+=11
  for nm,d0,d1 in(('bar',1.5,-4.4),('barin',-8.6,-15.)):lofted(f'{nm}{n}','rubber',np.stack([L[0]+[s*d0,0,0],L[1]+[s*d0,0,0],L[1]+[s*d1,0,0],L[0]+[s*d1,0,0],L[0]+[s*d0,0,0]],1),'Body',1.,(3,5))
unitrows=lambda q:q/np.maximum(np.linalg.norm(q,axis=-1,keepdims=True),1e-9)
def sail(s,off):
 "Frame in the plane of the front window's lower corner, and the corner's outline in it."
 px=np.array([(747,578),(820,577),(820,513),(806,523),(790,535),(770,552)],float);p=G(px,off,1);o=p.mean(0);n=unit(np.cross(p[1]-p[0],p[2]-p[0]));n=n*np.sign(n[0]);x=unit(A(0,1,0)-n*n[1]);y=np.cross(n,x);L=np.stack([(p-o)@x,(p-o)@y],1);M=A(s,1,1)
 return Fr(o*M,x*M*s,y*M),L*[s,1]
def mirror(s,n):
 f,L=sail(s,2.);L=L if s>0 else L[::-1];L=rounded(L,[9,3,5,20,20,16] if s>0 else [16,20,20,5,3,9],8 if lod<1 else 2);slab(f'mirrorfoot{n}','trimblack',L,9,f.at(0,0,-4),mat='Body',b=2.5)
 f,L=sail(s,43.);L=np.stack([-L[:,0],L[:,1]],1);L=L if s<0 else L[::-1];L=rounded(L*[1.04,1.04],[9,3,5,20,20,16] if s<0 else [16,20,20,5,3,9],8 if lod<1 else 2);slab(f'cornercover{n}','trimgrey',L,7,Fr(f.o,-f.x,f.y),mat='Trim',b=3)
 # shell, rim and glass follow outlines traced from the part's own photo (single/mirror.png, 6W7Z-17682-AA, four times enlarged, .47 mm a pixel): u outwards from the car, v up
 o=A(s*1036,-441,994);f=Fr(o,(1,s*.07,0),(0,.02,1));f=f if f.z[1]<0 else Fr(o,-f.x,f.y);out=np.sign(f.x[0]*s);N=97
 def loop_(q):
  q=(np.array(q,float)-[535,360])*[.47*out,-.47];q=np.concatenate([q[-3:],q,q[:3]]);d=np.concatenate([[0],np.linalg.norm(np.diff(q,axis=0),axis=1).cumsum()]);v=np.linspace(d[2],d[-4],800);P=np.empty((800,2))
  i=np.clip(np.searchsorted(d,v,side='right')-1,1,len(q)-3);u=((v-d[i])/(d[i+1]-d[i]))[:,None];p0,p1,p2,p3=q[i-1],q[i],q[i+1],q[i+2];P=.5*(2*p1+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)
  w=np.arctan2(P[:,1]/72,P[:,0]/112);k=np.argsort(w);w=w[k];P=P[k];a=np.linspace(-pi,pi,N);return np.stack([np.interp(a,w,P[:,m],period=2*pi) for m in(0,1)],1)
 SH=loop_([(292,300),(310,232),(370,197),(480,190),(620,214),(722,256),(768,320),(777,400),(757,470),(700,508),(600,524),(480,528),(385,522),(325,490),(296,420),(288,360)]);GL=loop_([(330,300),(355,243),(405,223),(500,221),(620,241),(698,275),(721,325),(717,390),(694,447),(640,477),(540,488),(445,477),(383,440),(345,380)])
 r=lambda k,z:f(SH[:,0]*k,SH[:,1]*k,z);m_=lambda w_,z:f(*(SH+(GL-SH)*w_).T,z);w=np.linspace(0,pi/2,16);J=thin(np.c_[SH,0*SH[:,0]][:,None],(.45,1.1,2.4,9.)[lod])
 S0=np.array([r(1,7),r(1,30),r(.995,52)]+[r(cos(v)**.62*.995,52+90*sin(v)) for v in w[1:]])
 w_=len(S0);j=8;e_=np.concatenate([[0],np.linalg.norm(np.diff(S0,axis=0),axis=2).mean(1).cumsum()]);e_=(e_[-1]-e_)/90;fl=np.stack([SH[None,:,0]*e_[:,None],SH[None,:,1]*e_[:,None]*1.1],-1)
 with part(f'mirror{n}'):
  rr=thin(S0,TOL[lod]*(.7,1.,.9,1.2)[lod]);rr=sorted({0,w_-1,j,*rr.tolist()})
  with pruned((.16,.6,1.4,4.)[lod],turn=.93):sheet('s','trimblack',S0[:j+1],'Body',1.,'u',1.,(2,8),rows=[v for v in rr if v<=j],cols=J,even=True);sheet('c','trimblack',S0[j:],'Body',1.,'u',1.,(2,8),rows=[v-j for v in rr if v>=j],cols=J,flat=fl[j:]*[np.sign(f.x[0]),1])
  sheet('r','trimblack',np.array([m_(q,z) for q,z in((0,7),(.05,2.5),(.2,-1.2),(.45,-3),(.72,-2.2),(.88,.4),(.95,3.),(.95,7.),(1.06,7.))]),'Body',1,'u',1,(4,5),rows=range(9) if lod<1 else (0,2,4,6,7) if lod<2 else (0,3,7) if lod<3 else (0,7),cols=J,even=True)
 with part(f'mirrorface{n}',face=(0,1,0)):
  k=J[:-1]
  if lod<1:sheet('e','mirror',np.array([f(*(GL*q).T,z) for q,z in((1.,6.),(1.,2.4),(.985,1.8))]),'Body',.1,'u',1,(3,5),rows=range(3),cols=J,even=True)
  g=GL*(.985 if lod<1 else 1.);poly('m','mirror',f(g[k,0],g[k,1],1.8),g[k],mat='Body')
 # the arm: a tall block from the foot that runs on under the shell, on which the shell folds
 with part(f'mirrorarm{n}'):along('a','trimblack',ring(100,88,26,5 if lod<1 else 2),np.array([A(s*858,-554,957),A(s*885,-549,957),A(s*912,-540,957),A(s*940,-528,957),A(s*962,-520,956)]),(0,1,0),mat='Body',tol=.6,scale=lambda i,q:np.array(q)*((1.18,1.06),(1.04,1.),(.96,.97),(.92,.97),(.88,.97))[i])
def grid2(y0,y1,z0,z1,V,T):
 v=np.asarray(V)[:,None];t=np.asarray(T);y=np.repeat(((y0(500.)+(y1(500.)-y0(500.))*t))[None],len(v),0)
 for _ in range(6):z=z0(y)+(z1(y)-z0(y))*v;y=y0(z)+(y1(z)-y0(z))*t[None]
 return y,z
KS=dict(FiveODoors='F',FiveODoorsRear='R').get(CFG['name'],'FR')
def door(s,n):
 F=(s,0,0)
 for k,a,b in(('F',lambda z:CUTF(z)+GAP,lambda z:CUTM(z)-GAP),('R',lambda z:CUTM(z)+GAP,lambda z:CUTR(z)-GAP)):
  if k not in KS:continue
  P=scoop(doorgrid(a,b),k);R,C=doorpick(P);h,w=P.shape[:2];fr_=lambda I,m:[0]+[v+1 for v in I]+[m+1] if lod<3 else I
  with zipped((.3,.7,1.2,2.5)[lod]):panel(f'door{k}{n}','pwhite',mir(P,s),F,deep=5,rows=fr_(R,h),cols=fr_(C,w))
 frames(s,n)
 if 'F' in KS:mirror(s,n)
 for k in KS:outhandle(k,n,s)
 for k,a,b in(('F',697.9,1066.7),('R',1073,1309.5)): # cv067.jpg enlarged: 64 mm tall, square where the doors meet, a round end towards the wheel
  if k not in KS:continue
  y0,y1=float(Yp(a)),float(Yp(b));r=30.;u=r*(1-np.cos(np.linspace(.12,pi/2,(12,6,4,3)[lod])));y=np.concatenate([y0+u,np.linspace(y0+r,y1,(15,10,7,5)[lod])[1:]]) if k=='F' else np.concatenate([np.linspace(y0,y1-r,(11,8,5,4)[lod])[:-1],(y1-u)[::-1]]);q_=np.clip((y-y0 if k=='F' else y1-y)/r,0,1);w=np.sqrt(np.maximum(1-(1-q_)**2,.02));z0=Zp(1000,711);P=[]
  for h,d in((-32,-1),(-30.5,4.5),(-25,7.5),(-12,9.6),(12,9.6),(25,7.5),(30.5,4.5),(32,-1)):q=side(y,z0+h*w).copy();q[:,0]+=d if d<0 else d*np.minimum(1,.35+.65*w);P.append(q)
  P=np.array(P);e=np.concatenate([P[:,:1],P,P[:,-1:]],1);e[:,0,0]-=11;e[:,-1,0]-=11;e[:,0,1]-=2;e[:,-1,1]+=2
  with part(f'mould{k}{n}',face=(s,0,0)):sheet('m','pwhite',mir(e,s),'Body',(.25,1.,2.,3.)[lod],'u',1,(4,5))
CARD=lambda z:np.interp(z,[281,420,560,760,940],[846,850,850,846,832])
def doorgrid(a,b):
 "The skin of a door below its window, rolled over the shoulder right up to the strip under the glass."
 P=rows_between(a,b,fix(281),lambda y:TOPZ(y)-6,22,31);y=P[-1,:,1];u=u_at(y,P[-1,:,2]);return np.concatenate([P,np.array([skin(y,u+(5-u)*f) for f in(.33,.66,1)])])
def doorpick(P):
 "Rows and columns that the skin and the pressing of a door both use, so that they meet at every distance."
 h,w=P.shape[:2];return sorted({*thin(P,TOL[lod] if lod else .5).tolist(),0,1,h-2,h-1}),sorted({*thin(P.transpose(1,0,2),TOL[lod]).tolist(),0,1,w-2,w-1})
def hinge(k,n,s,j,y,x,z):
 """Upper or lower hinge, the half on the door, after single/hinge_up.png and hinge_low.png: two ears bolted flat to the front edge of the door, each bent over a round corner into the arm that holds the pin;
 behind the pin a plate with a hole joins both arms, and the arms run on past it with cut corners. The long bracket belongs to the body."""
 q=f'{k}{n}{j}';o=A(s*x,y,z);t2=(2.,2.,3.,9.)[lod]
 for i,e in enumerate((1,-1)):
  c_=[(53+10*np.cos(v),-2,0,1,7+10*np.sin(v)) for v in np.linspace(0,pi/2,_n(6,3,2))]+[(37-7*np.sin(v),-9+7*np.cos(v),-np.sin(v),np.cos(v),17.) for v in np.linspace(0,pi/2,_n(7,4,2))]+[(30,-18,-1,0,16.),(30,-34,-1,0,13.),(30,-52,-1,0,13.),(30,-60,-1,0,7.)]
  R=np.array([[o+A(u*w,yy+ny*v*t2,e*(zz+nz*v*t2)) for u,v in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))] for zz,yy,nz,ny,w in c_]);lofted(f'hingeear{q}{i}','jamb',R,'Mech',(.08,.6,1.5,3.)[lod],(3,4),upto=2)
  bolt(f'hingebolt{q}{i}',Fr(o+A(0,-4,e*51),(1.,0,0),(0,0,1)),13,8,True,'boltzinc',1)
 h=np.linspace(0,2*pi,_n(17,9,7));flat_(f'hingeweb{q}','jamb',rounded(np.array([(-12,-28.4),(12,-28.4),(12,28.4),(-12,28.4)],float),[2]*4,2),3.4,Fr(o+A(0,-44,0),(1.,0,0),(0,0,1)),mat='Mech',b=.5,holes=[5.5*np.stack([np.cos(h),np.sin(h)],1)] if lod<2 else [],upto=2)
 disc(f'hingepin{q}','boltzinc',o+A(0,-24,-36.5),[(0,0),(6.5,0),(7.8,1.2),(7.8,4),(5,4),(5,69),(7.8,69),(7.8,71.8),(6.5,73),(0,73)],(0,0,1),14,mat='Mech',upto=2)
def boot(name,o):
 "Rubber boot round the wires, after single/boot_side.png: flared collar on the door, eleven soft folds that sag a little, broad oval flange towards the body."
 N=_n(14,10,7);a=np.linspace(0,2*pi,N+1);L=66.;K=[(0,24,1.),(4.5,24,1.),(6.5,17.5,1.)];nr=(10,5,0)[min(lod,2)]
 for i in range(nr):K+=[(9+46*(i+.0)/nr,14.2,1.),(9+46*(i+.55)/nr,17.6,1.)]
 K+=[(57,16.,1.1),(60,20,1.25),(62,22,1.3),(66,22,1.3)]
 R=np.array([o+np.stack([r*np.cos(a),0*a-d,r*q*np.sin(a)-9*(d/L)**2],1) for d,r,q in K]);lofted(name,'rubber',R,'Mech',(.3,.8,1.6,3.)[lod],(5,N-1),upto=2)
def doorside(s,n):
 "What an open door shows: trim card with its fittings, hinges, harness boot and latch."
 up,ny,F=(0,0,1),(0,-s,0),(-s,0,0)
 for k,a,b in(('F',lambda z:CUTF(z)+GAP,lambda z:CUTM(z)-GAP),('R',lambda z:CUTM(z)+GAP,lambda z:CUTR(z)-GAP)):
  if k not in KS:continue
  ins=lambda z,w0:40+(max(.62*w0,40)-40)*(lambda u:u*u*(3-2*u))(np.clip((np.asarray(z,float)-770)/170,0,1));ca,cb=(lambda z:a(z)+ins(z,WBELT['F'][0]),lambda z:b(z)-ins(z,WBELT['F'][1])) if k=='F' else rearedges(a,b)
  V=np.unique(np.concatenate([np.linspace(0,1,15),[.755,.775,.795,.625,.645,.665] if k=='F' else [.006,.02,.04,.1,.17,.24,.32]]));T=np.linspace(0,1,31);y,z=grid2(ca,cb,fix(KB),lambda y:TOPZ(y)-8,V,T)
  relief=5*np.exp(-((V-.95)/.05)**2)[:,None]+0*T[None]
  if lod<2: # behind the inside handle the card has its hole: here it dips behind the hollow of the handle
   q=handlebox(k,a,b);vv=(q[:,1]-KB)/(TOPZ(q[:,0])-8-KB);l0,l1=[np.array([float(e(np.array(z_))) for z_ in q[:,1]]) for e in(ca,cb)];uu=(q[:,0]-l0)/(l1-l0);va,vb,ua,ub_=vv.min()-.001,vv.max()+.001,uu.min()-.001,uu.max()+.001
   V=np.array(sorted({*[v for v in V.tolist() if min(abs(v-va),abs(v-vb))>.018],va-.002,va,vb,vb+.002}));T=np.array(sorted({*[v for v in T.tolist() if min(abs(v-ua),abs(v-ub_))>.035],ua-.002,ua,ub_,ub_+.002}));y,z=grid2(ca,cb,fix(KB),lambda y:TOPZ(y)-8,V,T);ln=lambda p,q_,ax:(lambda v:p[1-ax]+(q_[1-ax]-p[1-ax])*(v-p[ax])/(q_[ax]-p[ax]));rs=(V>=va-.0021)&(V<=vb+.0021);cs_=(T>=ua-.0021)&(T<=ub_+.0021)
   for tv,(p,q_),g in((ua-.002,(q[1],q[2]),-3.5),(ua,(q[1],q[2]),-2.),(ub_,(q[0],q[3]),2.),(ub_+.002,(q[0],q[3]),3.5)):y[rs,np.argmin(abs(T-tv))]=ln(p,q_,1)(z[rs,np.argmin(abs(T-tv))])+g
   for vv_,(p,q_),g in((va-.002,(q[3],q[2]),-3.5),(va,(q[3],q[2]),-2.),(vb,(q[0],q[1]),2.),(vb+.002,(q[0],q[1]),3.5)):z[np.argmin(abs(V-vv_)),cs_]=ln(p,q_,0)(y[np.argmin(abs(V-vv_)),cs_])+g
   relief=5*np.exp(-((V-.95)/.05)**2)[:,None]+0*T[None]-27.*(((V>=va)&(V<=vb))[:,None]&((T>=ua)&(T<=ub_))[None])
  Q=np.stack([CARD(z)-9-relief,y,z],-1);h,w=Q.shape[:2];R=sorted({0,h-1,*thin(Q,(.8,2.,3.,5.)[lod]).tolist()});C=sorted({0,w-1,*thin(Q.transpose(1,0,2),(.8,1.6,3.,5.)[lod]).tolist()});fr_=lambda I,m:[0]+[v+1 for v in I]+[m+1] if lod<3 else I
  with zipped((.3,.7,1.2,2.5)[lod]):panel(f'card{k}{n}','trimgrey',mir(Q,s),F,'Trim',24 if lod<3 else 34,'tblr',3,1.2,(2,2),rows=[0]+[v+1 for v in R]+[h+1],cols=[0]+[v+1 for v in C]+[w+1],far=True)
  y=np.linspace(Q[-1,0,1]+1,Q[-1,-1,1]-1,12);z=TOPZ(y)-8;c=CARD(z)-9-relief[-1].mean();g=XG(z)-26;lofted(f'cardtop{k}{n}','trimgrey',mir(np.stack([np.stack([v,y,q],1) for v,q in((c+1,z-10),(c,z),(c+2,z+6),(c+8,z+10),(g-4,z+11),(g,z+8),(g,z-10),(c+1,z-10))],1),s),'Trim',.7,(3,6))
  y0,y1=float(a(np.array(600.))),float(b(np.array(600.)));cx=lambda z,d=9.:s*(float(CARD(z))-d);at=lambda y,z,d=9.:A(cx(z,d),y,z)
  # hinge edge: hinges and the ribbed rubber boot round the wires; latch edge: latch, striker opening, screws
  face=lambda c,z,sg:float(c(np.array(float(z))))+sg*46*.5
  for j,z in enumerate((430.,775.)):
   p,w=edgeplane(k,s,z,a,b,True);hinge(k,n,s,j,min(p[1]-(w[0]*(s*896-p[0])+w[2]*(z+q-p[2]))/w[1] for q in(-46,46)),896,z)
  z=612.;boot(f'boot{k}{n}',A(s*898,face(a,z,1)+2,z))
  latch(k,n,s,LZ[k],a,b)
  for j,(u,z) in enumerate(((.06,350),(.5,346),(.94 if k=='F' else .8,350))):
   yy=y0+(y1-y0)*(.06+.86*u);disc(f'clip{k}{n}{j}','plastic',at(yy,z,8),[(10,-6),(10,1.4),(7,3),(0,3)],F,16,mat='Trim',upto=0)
  if k=='F':frontcard(s,n,a,b,y0,y1)
  else:
   rearcard(s,n,a,b,y0,y1)
   W=np.array(RI[1]+RI[2][1:]);top=lambda y:float(Zp(*[np.interp((y+WB/2)/3.0233+493,W[:,0],W[:,i]) for i in(0,1)]))-6;Y_=np.linspace(500,1040,6)
   for j,y in enumerate(Y_):z=top(y)-6;tube(f'windowbar{n}{j}','blacksteel',[(cx(900,15),y,900),(s*(float(XG(z))-54),y,z)],7,mat='Trim',n=8,k=2,soft=False)
   box(f'barrail{n}',"blacksteel",at(770,905,3),620,34,12,4,mat='Trim',x=ny,y=up,edge=1);L=[(s*(float(XG(top(y)-14))-52),y,top(y)-14) for y in np.linspace(470,1070,7)]
   tube(f'barrailtop{n}','blacksteel',L,8,mat='Trim',n=8,k=12)
   for j in(0,1,2):bolt(f'barbolt{n}{j}',Fr(at(555+j*215,905,15.0),ny,up),13,8,True,'boltzinc',0)
exec((D/'../../doorfit.py').read_text(encoding='utf8'))
exec((D/'../../prune.py').read_text(encoding='utf8'))

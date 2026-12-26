"""Five-O police car. Millimetres, front -y, driver's side +x, ground z = 0. Side positions are pixels of the reference photo cv067.jpg, see PLAN.md."""
from contextlib import contextmanager as _cm
WB=2913.;RT=333.
exec((D/'../../carlib.py').read_text(encoding='utf8'))
HUB=322.
Yp=lambda px:(np.asarray(px,float)-493)*3.0233-WB/2
Zp=lambda px,py:HUB+(779+(np.asarray(px,float)-493)*.0083-np.asarray(py,float))*2.93
# ---------------------------------------------------------------- the lower body as one skin: P = skin(y, u). u 0 sill, 1 lower crease, 2 widest, 3, 4 shoulder, 5 top edge, 6, 7 centre line
WID=curve([-2330,-2150,-1800,-1456,-700,300,1000,1456,2000,2400,2580],[884,940,974,985,988,990,988,985,962,920,884])
_t=[(240,638),(280,625),(400,600),(500,588),(620,578),(700,568),(742,577),(1000,570),(1390,563),(1535,552),(1650,555),(1750,562),(1800,574)]
TOPZ=curve([float(Yp(a)) for a,_ in _t],[float(Zp(a,b)) for a,b in _t])
TOPX=curve([-2330,-2200,-1456,-1000,-800,-700,1290,1693,2100,2480,2580],[660,690,735,790,884,900,892,742,772,786,780])
MIDZ=curve([-2430,-2330,-2193,-1818,-1508,-1126,-905,-800,1690,1813,2100,2400,2540,2600],[790,828,868,952,992,1022,1026,1026,1120,1118,1096,1052,1006,960])
def knots(y):
 y=np.asarray(y,float);w,t,xt,m=WID(y),TOPZ(y),TOPX(y),MIDZ(y);o=0*y;up=np.minimum(1,(t-560)/330.);return np.stack([np.stack(q,-1) for q in((w-52,o+276),(w-13,o+387),(w+o,o+548),(w-9,t-205*up),(np.minimum(w-38,(w+xt)/2+30),t-(34+34*np.clip((w-xt)/250,0,1))),(xt,t),(xt*.52,t+(m-t)*.74),(o,m))],-2)
def skin(y,u):
 y,u=np.broadcast_arrays(np.asarray(y,float),np.asarray(u,float));K=knots(y);h=np.maximum(np.linalg.norm(np.diff(K,axis=-2),axis=-1),1.)
 d=np.diff(K,axis=-2)/h[...,None];m=np.empty_like(K);m[...,0,:]=d[...,0,:];m[...,-1,:]=np.stack([d[...,-1,0]*0-1,d[...,-1,0]*0],-1);m[...,1:-1,:]=(d[...,:-1,:]*h[...,1:,None]+d[...,1:,:]*h[...,:-1,None])/(h[...,1:]+h[...,:-1])[...,None]
 i=np.clip(np.floor(u).astype(int),0,6);t=(u-i)[...,None];g=lambda a,j:np.take_along_axis(a,j[...,None,None].repeat(2,-1),-2)[...,0,:];hh=np.take_along_axis(h,i[...,None],-1)
 q=(1+2*t)*(1-t)**2*g(K,i)+t*(1-t)**2*hh*g(m,i)+t*t*(3-2*t)*g(K,i+1)-t*t*(1-t)*hh*g(m,i+1);return np.stack([q[...,0],y,q[...,1]],-1)
_U=np.linspace(0,5,161)
def u_at(y,z):
 "Where on the skin a height lies."
 y=np.atleast_1d(np.asarray(y,float));z=np.broadcast_to(np.asarray(z,float),y.shape);Z=skin(y[:,None],_U[None])[...,2];return np.array([np.interp(b,a,_U) for a,b in zip(Z,z)])
def side(y,z):
 "Point on the car's side at length y and height z."
 y,z=np.broadcast_arrays(np.asarray(y,float),np.asarray(z,float));return skin(y.ravel(),u_at(y.ravel(),z.ravel())).reshape(*y.shape,3)
def both(name,kind,P,face,t=3.,bk='underblack',mat='Mech',tol=1.,grain='u',dens=.9,least=(2,2),bd=.4,even=False,**k):
 "Sheet metal seen from both sides: the skin P and its back t mm behind it, on the same points, so they never cross."
 P=np.asarray(P,float);n=nrm(P);n=n if np.dot(n.reshape(-1,3).mean(0),face)>0 else -n;q=np.linspace
 def pick(Q,m):
  c=thin(Q,TOL[lod]*tol);return c if len(c)>=m else np.unique(np.rint(q(0,len(Q)-1,m)).astype(int))
 r,c=pick(P,least[0]),pick(P.transpose(1,0,2),least[1])
 with part(name,face=np.asarray(face,float)):sheet('s',kind,P,mat,tol,grain,dens,least,rows=r,cols=c,even=even,**k)
 with part(name+'_b',face=-np.asarray(face,float)):sheet('s',bk,P-n*t,mat,tol,grain,bd,least,rows=r,cols=c,even=even,**k)
def pane(name,P,face,thick=4.,least=(2,2),tol=1.,share=None):
 "Glass seen from both sides, its texture laid flat."
 P=np.asarray(P,float);n=nrm(P);n=n if np.dot(n.reshape(-1,3).mean(0),face)>0 else -n;f=unit(A(*face));u=unit(np.cross((0,0,1),f));w=np.cross(f,u)
 for q,F_,Q,k in(('_o',f,P,1),('_i',-f,P-n*thick,-1)):
  with part(name+q,face=F_):sheet('g','glass',Q,'Glass',tol,'u',1,least,flat=np.stack([Q@u*k,Q@w],-1))
def blob(name,kind,fr,a,b,c,mat='Body',nu=48,nv=11,p=2.6,back=0.,least=(3,5),dens=1.,upto=3):
 "Rounded shell bulging out of the frame's plane: half sizes a and b, height c. Its texture is unrolled from the middle."
 t=np.linspace(0,2*pi,nu+1)+pi/4;v=np.linspace(0,pi/2,nv);e=lambda q:np.sign(q)*np.abs(q)**(2/p);X=np.array(([(a*e(np.cos(t)),b*e(np.sin(t)),0*t-back)] if back else [])+[(a*e(np.cos(t))*cos(w)**.6,b*e(np.sin(t))*cos(w)**.6,0*t+c*sin(w)) for w in v]);P=np.array([fr(*q) for q in X])
 l=np.concatenate([np.linalg.norm(np.diff(P[::-1],axis=0),axis=2).cumsum(0)[::-1],np.zeros((1,nu+1))]);d=np.stack([a*e(np.cos(t)),b*e(np.sin(t))],-1);d/=np.linalg.norm(d,axis=1)[:,None]
 with part(name,upto):sheet('s',kind,P,mat,1,'u',dens,least,flat=d[None]*l[...,None])
def backing(name,P,face,t=6.,kind='underblack',mat='Mech',tol=1.6,least=(2,2),dens=.4,far=1.):
 "Back of a pressed panel; far away it stands further off, because the panel's own surface wanders more."
 P=np.asarray(P,float);n=nrm(P);n=n if np.dot(n.reshape(-1,3).mean(0),face)>0 else -n
 with part(name+'_b',face=-np.asarray(face,float)):sheet('s',kind,P-n*max(t,far*(0,9,18,34)[lod]),mat,tol,'u',dens,least)
SD=((1,'L'),(-1,'R')) # driver's side is the car's left
# ---------------------------------------------------------------- joints between the panels, from the photo
line=lambda pts:curve([float(Zp(a,b)) for a,b in pts][::-1] if Zp(*pts[0])>Zp(*pts[-1]) else [float(Zp(a,b)) for a,b in pts],[float(Yp(a)) for a,_ in pts][::-1] if Zp(*pts[0])>Zp(*pts[-1]) else [float(Yp(a)) for a,_ in pts])
CUTF=line([(711,571),(701,600),(696,640),(694,700),(698,750),(709,797)]) # fender to front door
CUTM=line([(1081,571),(1077,610),(1073,650),(1070,700),(1070,750),(1077,797)]) # between the doors
CUTR=line([(1412,564),(1418,592),(1412,620),(1390,648),(1345,680),(1318,728),(1303,797)]) # rear door to quarter panel
def arch(y,c,r,top,p=2.25):
 "Height of a wheel opening at length y."
 return HUB+(top-HUB)*np.maximum(0,1-np.abs((y-c)/r)**p)**(1/p)
FW,RW=-WB/2,WB/2;ARF=lambda y:np.where(np.abs(y-FW)<416,arch(y,FW,416,694),0);ARR=lambda y:np.where(np.abs(y-RW)<424,arch(y,RW,424,668),0)
GAP=2.6
def rows_between(y0,y1,z0,z1,nz=26,ny=40,bias=None):
 "Grid on the side between two slanted joints (functions of height) and two heights (functions of length)."
 t=np.linspace(0,1,ny);v=np.linspace(0,1,nz)[:,None];y=np.repeat(((y0(500.)+(y1(500.)-y0(500.))*t))[None],nz,0)
 for _ in range(6):z=z0(y)+(z1(y)-z0(y))*v;y=y0(z)+(y1(z)-y0(z))*t[None]
 return side(y,z)
fix=lambda a:(lambda q:np.full(np.shape(q),float(a)))
def lower_body(s,n):
 F=(s,0,0);k='pblack'
 # front fender: from the corner lamp to the door, over the wheel
 y0,y1=float(Yp(337)),lambda z:CUTF(z)-GAP
 yy=np.unique(np.concatenate([np.linspace(y0,-1880,6),np.linspace(-1872.4,-1040.6,45),np.linspace(-1040,-790,9)]));top=lambda y:TOPZ(y)
 lo=np.where(np.abs(yy-FW)<416,np.maximum(278,ARF(yy)),np.where(yy<FW,560,278));V=np.linspace(0,1,24)[:,None];z=lo+(TOPZ(yy)-1-lo)*V;lim=y1(z);y=np.where(yy[None]>-1040,-1040+(yy[None]+1040)*(lim+1040)/(-790+1040),yy[None]);z=np.minimum(z,TOPZ(y)-.5)
 panel(f'fender{n}',k,mir(side(y,z),s),F,least=(4,6),tol=1.8)
 # the strip of fender above the corner lamp, running forward to a point
 yy=np.linspace(-2316,y0,14);z0=LAMPTOP(yy)+3;v=np.linspace(0,1,8)[:,None];panel(f'fendertip{n}',k,mir(side(np.repeat(yy[None],8,0),np.minimum(z0+(TOPZ(yy)-1-z0)*v,TOPZ(yy)-.5)),s),F,edge='tbl',least=(3,3))
 # quarter panel
 yy=np.linspace(0,1,44);v=np.linspace(0,1,24)[:,None];end=lambda z:np.interp(z,[640,700,985],[2452,2456,2462]);q0=lambda y:np.where(y<1780,np.maximum(ARR(y),0),0);y=1120+(2455-1120)*yy[None].repeat(24,0)
 for _ in range(14):
  zb=np.where(y<1750,np.maximum(np.maximum(ARR(y),np.interp(y,[1090,1130,1750],[560,600,600])),0),np.interp(y,[1750,2460],[645,690]));zb=np.maximum(zb,np.interp(y,[1700,1750],[0,645]));z=zb+(TOPZ(y)-1-zb)*v;a=CUTR(z)+GAP;y=a+(end(z)-a)*yy[None]
 panel(f'quarter{n}',k,mir(side(y,np.minimum(z,TOPZ(y)-.5)),s),F,least=(5,8),tol=1.8)
LAMPTOP=lambda y:np.interp(y,[-2480,-2316,-2100,-1934],[742,728,712,688])
def centre():
 # hood and trunk lid
 yy=np.concatenate([np.linspace(-2330,-2100,8),np.linspace(-2050,-830,20)]);u=np.linspace(5,7,13);h=skin(yy[:,None],u[None]);x=np.concatenate([h,mir(h[:,::-1][:,1:],-1)],1);nose=curve([0,300,600,700],[-2446,-2438,-2392,-2345]);k=np.clip((-2050-x[...,1])/280,0,1)**1.5;x[...,1]=x[...,1]*(1-k)+k*(nose(np.abs(x[...,0]))+(x[...,1]+2330)*1.)
 x[...,2]-=np.clip((-2280-x[...,1])/170,0,1)**2*38;x[...,2]+=5*np.exp(-((np.abs(x[...,0])-np.interp(x[...,1],[-2400,-900],[470,640]))/34)**2)*np.clip((-880-x[...,1])/200,0,1) # the two raised ribs
 back=np.interp(np.abs(x[...,0]),[0,500,900],[-905,-880,-800]);k=np.clip((x[...,1]+1100)/270,0,1);x[...,1]+=k*(back+830)
 HOODX['P']=x;panel('hood','pblack',x,(0,0,1),deep=24,least=(5,7))
 yy=np.concatenate([np.linspace(1700,2380,14),np.linspace(2420,2560,8)]);h=skin(yy[:,None],u[None]);x=np.concatenate([h,mir(h[:,::-1][:,1:],-1)],1);tail=curve([0,400,700,800],[2606,2592,2545,2510]);k=np.clip((x[...,1]-2100)/460,0,1)**2;x[...,1]+=k*(tail(np.abs(x[...,0]))-2560);k=np.clip((1950-x[...,1])/250,0,1);x[...,1]+=k*(np.interp(np.abs(x[...,0]),[0,400,742],[1790,1770,1706])-1700)
 LID['front']=x[0];panel('lid','pblack',x,(0,0,1),deep=14,least=(5,5),edge='tlr');e=x[-1]
 # rear face of the lid, down to the bumper, narrowing between the lamps
 v=np.linspace(0,1,14)[:,None];xb=e[:,0]*(650/780.);yb=curve([0,400,650],[2668,2652,2612])(np.abs(xb));zb=np.full(len(e),684.);B=np.stack([xb,yb,zb],1);Q=e[None]*(1-v[...,None])+B[None]*v[...,None];bow=np.sin(v*pi)[...,0];Q[...,1]+=(16*bow)[:,None];rec=np.clip((330-np.abs(Q[...,0]))/22,0,1)*np.clip((872-Q[...,2])/14,0,1)*np.clip((Q[...,2]-694)/10,0,1)
 LID['Q']=Q;panel('lidface','pblack',Q,(0,1,0),deep=14,edge='blr',least=(5,5))
LID={};HOODX={}
SWEEP={'nose':path([(0,-2478),(300,-2474),(520,-2448),(700,-2385),(820,-2285),(890,-2160),(930,-2030),(944,-1934)],80),'fb':path([(0,-2559),(300,-2553),(560,-2525),(760,-2452),(890,-2325),(955,-2160),(982,-1990),(987,-1862)],70),'rb':path([(0,2826),(300,2821),(560,2800),(760,2745),(895,2630),(955,2470),(980,2200),(987,1745)],70)}
def sweep(c,rows,taper=None):
 "Carries heights and set-backs along a plan curve and mirrors it: rows of (inward distance, height)."
 C=np.concatenate([c[::-1]*[-1,1],c[1:]]);t=np.gradient(C,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];nn=np.stack([t[:,1],-t[:,0]],1);nn*=np.sign((nn[len(nn)//2]*[0,C[len(C)//2,1]]).sum());return np.array([[(p[0]-m[0]*a,p[1]-m[1]*a,z if not callable(z) else z(p)) for p,m in zip(C,nn)] for a,z in rows]),C,nn
def section(rows,n=30):
 "Bumper section with soft corners; a height may be a function."
 q=path([(a,z if not callable(z) else z(None)) for a,z in rows],n);return q
def bumpers():
 P,C,nn=sweep(SWEEP['fb'],[tuple(q) for q in path([(74,566),(34,570),(12,560),(2,536),(0,500),(2,468),(9,458),(10,440),(3,430),(2,380),(10,320),(30,276),(70,252)],36)]);backing('bumperF',P,(0,-1,0),8,least=(4,8));panel('bumperF','pblack',P,(0,-1,0),deep=12,edge='lr',least=(6,8))
 rise=lambda p:np.interp(abs(p[1]),[1750,2300,2826],[276,300,352]);S_=path([(96,680),(40,686),(12,676),(2,650),(0,610),(2,584),(9,574),(10,556),(3,546),(2,480),(10,410),(26,378),(66,352)],36);P,C,nn=sweep(SWEEP['rb'],[(a,(lambda p,z=z:z+(rise(p)-352)*np.clip((560-z)/182,0,1))) for a,z in S_]);y=C[:,1]
 P[...,2]-=np.interp(np.abs(y),[1745,2500],[34,0])[None]*np.clip((P[...,2]-640)/40,0,1) # the shelf falls to the wheel opening
 P[...,2]=np.maximum(P[...,2],ARR(P[...,1])+1) # cut out round the wheel
 backing('bumperR',P,(0,1,0),8,least=(4,8));panel('bumperR','pblack',P,(0,1,0),deep=12,edge='lr',least=(6,8))

# ---------------------------------------------------------------- upper body
XG=curve([900,950,1010,1100,1200,1300,1375,1420],[892,884,866,824,768,703,640,585])
def G(P,off=0.,s=1):
 "Points of the photo (pixel pairs) on the tapering window side, off mm further in."
 P=np.asarray(P,float);z=Zp(P[...,0],P[...,1]);return np.stack([s*(XG(z)-off),Yp(P[...,0]),z],-1)
FO=[[(742,577),(770,543),(800,511),(850,467),(905,436),(950,425),(1000,420)],[(1000,420),(1050,418),(1106,417)],[(1106,417),(1097,480),(1088,530),(1080.5,572)]]
FI=[[(754,574),(778,552),(808,521),(855,480),(908,451),(953,437),(1000,431)],[(1000,431),(1040,430),(1083,429)],[(1083,429),(1075,480),(1067,530),(1059,572)]]
RO=[[(1083.5,572),(1091,530),(1100,480),(1109,417)],[(1109,417),(1160,417),(1220,418),(1280,420),(1318,426)],[(1318,426),(1346,447),(1372,482),(1396,528),(1411,565)]]
RI=[[(1112,571),(1115,530),(1118,480),(1122,429)],[(1122,429),(1160,430),(1220,431),(1272,433),(1304,440)],[(1304,440),(1333,463),(1358,498),(1378,540),(1390,566)]]
def chain(Q,n=(16,8,16)):
 a=[path(q,k) for q,k in zip(Q,n)];return np.concatenate([a[0]]+[k[1:] for k in a[1:]])
W1=A(575,-205,1349);RT_=A(562,1236,1346)
WS=path([W1,(622,-318,1290),(668,-440,1222),(716,-578,1138),(764,-706,1032),(800,-792,938)],40)
RS=path([RT_,(602,1335,1285),(648,1445,1208),(694,1560,1118),(735,1682,1016)],40)
FE=path([(0,-287,1420),(300,-276,1409),(480,-243,1383),W1],30);RE_=path([(0,1312,1398),(300,1300,1389),(470,1272,1372),RT_],30)
def upper():
 fe=path(FE,40,False);sd=ROOFSIDE();sd[0]=fe[-1];sd=path(sd,60);re_=path(RE_,40);half=coons(fe,re_,np.linspace(fe[0],re_[0],60),sd);v=np.linspace(0,1,60)[:,None];u=np.linspace(0,1,40)[None]
 half[...,2]+=(np.interp(v,[0,.18,.42,.7,.9,1],[0,34,62,58,26,0])*(1-u**3.2));ROOF['half']=half;full=np.concatenate([half[:,::-1][:,:-1]*[-1,1,1],half],1)
 with part('roof',face=(0,0,1)):
  sheet('top','pwhite',full,'Body',1.,'u',1,(5,6))
 backing('roof',full,(0,0,1),24,'headliner',tol=2.2,least=(4,5),dens=.9,far=1.2)
 for s,n in SD:
  with part(f'pillarC{n}',face=(s,.2,.2)):
   t=path(np.concatenate([G([(1318,426)],-1.),[A(618,1140,1379),RT_]]),20);f=G(path(RO[2],30),-1.);f[:,1]+=5;b0,b1=float(f[-1][1]),RS[-1];y=np.linspace(b0,b1[1],20);b=np.stack([TOPX(y),y,TOPZ(y)],1);b[0]=f[-1];b[-1]=b1;P=coons(t,b,f,path(RS,30));P[...,0]+=10*(np.sin(np.linspace(0,pi,30))[:,None]*np.sin(np.linspace(0,pi,20))[None]);P[...,0]*=s
   nn=nrm(P);nn=nn*(1 if nn[...,0].mean()*s>0 else -1);P=np.concatenate([P[:,:1]-nn[:,:1]*14,P,P[:,-1:]-nn[:,-1:]*14],1);sheet('c','pwhite',P,'Body',1,'v',1,(4,5))
  backing(f'pillarC{n}',P[:,1:-1],(s,.2,.2),34,'trimgrey',tol=2.,least=(3,4),dens=.9,far=1.3)
  with part(f'pillarA{n}',face=(s,-.5,.3)):
   b=G(path(FO[0][:5],40)[::-1],-1.);b[:,1]-=5;a=WS.copy();b=b*[s,1,1];a=a*[s,1,1];m=(a+b)/2;m[:,0]+=s*9;m[:,1]-=9;d=A(-s*10,14,-4);sheet('a','pwhite',np.stack([a+d,a,m,b,b+A(-s*14,0,0)],1),'Body',1,'v',1,(4,5),cols=(0,1,2,3,4) if lod<2 else (1,2,3))
  with part(f'pillarA{n}_b',face=(-s,.5,-.3)):sheet('a','trimgrey',np.stack([a+A(-s*8,34,-8),m+A(-s*34,40,-12),b+A(-s*46,10,0)],1),'Mech',1,'v',.9,(3,3))
 # windscreen and rear window
 bt=path([(0,-962,1000),(400,-938,992),(660,-868,966),(800,-792,938)],30);w=coons(FE,bt,np.stack([np.linspace(FE[0][k],bt[0][k],40) for k in range(3)],1),WS);w[...,2]+=np.sin(np.linspace(0,pi,40))[:,None]*10;f=np.concatenate([w[:,::-1][:,:-1]*[-1,1,1],w],1);f=f+A(0,8,-3);f[0]+=A(0,16,5);GL['ws']=f;pane('screenF',f,(0,-1,.6),5,(3,6))
 bt=path([(0,1772,1090),(400,1758,1078),(620,1722,1048),(735,1682,1016)],30);w=coons(RE_,bt,np.stack([np.linspace(RE_[0][k],bt[0][k],40) for k in range(3)],1),RS);w[...,2]+=np.sin(np.linspace(0,pi,40))[:,None]*14;f=np.concatenate([w[:,::-1][:,:-1]*[-1,1,1],w],1);f=f+A(0,-7,-4);f[0]+=A(0,-16,5);GL['rs']=f;pane('screenR',f,(0,1,.6),5,(3,6))
 # strip between rear window and lid
 e=LID['front'];q=np.array([np.interp(np.linspace(-742,742,33),f[-1][:,0],f[-1][:,k]) for k in range(3)]).T;p=np.stack([np.interp(q[:,0],e[:,0],e[:,k]) for k in range(3)],1)
 both('deck','pblack',np.array([q+A(0,-14,-10),q*.5+p*.5+A(0,0,-13),p+A(0,26,-15)]),(0,0,1),3,mat='Body',dens=1,least=(3,6),even=True)
 # black panel with the air slots below the windscreen, two wipers
 x=np.linspace(-800,800,41);a=np.abs(x);e=lambda *k:np.interp(a,[0,400,660,800],k);P=np.array([np.stack([x,e(-908,-896,-862,-806),e(1004,998,968,940)],1),np.stack([x,e(-930,-912,-862,-800)+0*a,e(985,978,952,930)],1),np.stack([x,e(-940,-918,-852,-782),e(1004,996,970,941)],1)])
 P[0,:,1]=e(-1010,-990,-930,-850);P[0,:,2]=e(990,985,960,934)
 both('cowl','plastic',P,(0,0,1),3,'plastic','Body',dens=1,least=(3,6))
 with part('cowlunder',face=(0,-1,-1)):sheet('c','plastic',np.array([P[0],P[0]+A(0,3,-46),np.stack([x,0*x-912,0*x+934],1)]),'Body',1,'u',.7,(3,6))
 for j,(x0,x1,z1) in enumerate(((560,-60,1.),(-90,-640,.93))):
  q=lambda x,t:GLASS(x,t,9);p=[q(x0,.03),q((x0+x1)/2,.13),q(x1,.17)];a0=q(x0,-.02)+A(0,-6,-6)
  with part(f'blade{j}'):along('b','rubber',ring(9,15,2,1),path([q(x0*.98+x1*.02,.035),q((x0+x1)/2,.075),q(x1,.105)],9),(0,-.6,.8),dens=1.4,mat='Body')
  with part(f'arm{j}'):along('a','trimblack',ring(13,7,2,1),path([a0,q(x0*.86+x1*.14,.03)+A(0,-9,9),q((x0+x1)/2,.085)+A(0,-8,8)],9),(1,0,0),dens=1.4,mat='Body',scale=lambda i,k:np.array(k)*(1.5-.08*i))
  with part(f'pivot{j}'),on('Body'):turn('p','trimblack',[(17,-14),(17,4),(12,10),(0,10)],Fr(a0,(1,0,0),(0,1,.35)),24)
GL={};ROOF={}
def GLASS(x,t,off=0):
 "Point on the windscreen: x across, t from the bottom (0) to the top (1), off mm in front of it."
 w=GL['ws'];i=np.interp(1-t,np.linspace(0,1,40),np.arange(40));u=np.interp(x,w[int(round(np.clip(i,0,39))),:,0],np.arange(w.shape[1]));a,b=int(min(i,38)),int(min(u,w.shape[1]-2));f,g=i-a,u-b;p=(w[a,b]*(1-f)*(1-g)+w[a+1,b]*f*(1-g)+w[a,b+1]*(1-f)*g+w[a+1,b+1]*f*g);p=p+(w[-1,b]-w[0,b])*(max(0,-t));return p+A(0,-.62,.78)*off
# ---------------------------------------------------------------- nose, lamps, tail
def nosept(x,z,back=0.):
 "Front of the car at x across and height z; back mm behind it."
 c=SWEEP['nose'];x=np.asarray(x,float);y=np.interp(np.abs(x),c[:,0],c[:,1]);t=np.gradient(c,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];nx=np.interp(np.abs(x),c[:,0],t[:,1]);ny=np.interp(np.abs(x),c[:,0],-t[:,0]);return np.stack([x-np.sign(x)*nx*back,y-ny*back+0*x,np.broadcast_to(z,x.shape)+0.],-1)
def lampgrid(s0,s1,nu,nv,zt,zb,back=0.):
 c=SWEEP['nose'];l=np.concatenate([[0],np.linalg.norm(np.diff(c,axis=0),axis=1).cumsum()]);q=np.linspace(s0,s1,nu);x,y=np.interp(q,l,c[:,0]),np.interp(q,l,c[:,1]);t=np.stack([np.interp(q,l,np.gradient(c[:,k],l)) for k in(0,1)],1);v=np.linspace(0,1,nv)[:,None];P=np.zeros((nv,nu,3));P[...,2]=zt(y)[None]+(zb(y)-zt(y))[None]*v
 for i in range(nv):sd=side(np.maximum(y,-2330),P[i,:,2]);w=np.clip((y+2330)/300,0,1);w=w*w*(3-2*w);P[i,:,0]=x*(1-w)+sd[:,0]*w;P[i,:,1]=y
 P[...,0]-=t[:,1][None]*back;P[...,1]+=t[:,0][None]*back;return P,l[-1]
def nose():
 zt=lambda y:LAMPTOP(y)-2;zb=lambda y:np.interp(y,[-2480,-2300,-1934],[574,576,588])
 L=[(-470,590),(-498,640),(-488,718),(-446,744),(446,744),(488,718),(498,640),(470,590),(414,572),(-414,572)][::-1];g=rounded(L,[24,60,24,30,30,24,60,24,60,60],6);o=np.array([(x,z) for z in(566,) for x in np.linspace(-521,521,17)]+[(x,z) for z in(752,) for x in np.linspace(521,-521,17)]);k=thin(np.dstack([nosept(g[:,0],g[:,1])[:,None,k_] for k_ in range(3)]),TOL[lod])
 h=g[k][:-1]
 with part('nosepanel',face=(0,-1,0)):poly('n','pblack',nosept(o[:,0],o[:,1]),o,[(nosept(h[:,0],h[:,1]),h)],'Body')
 G0=nosept(g[:,0],g[:,1]);ins=inset(g,13);G1=nosept(ins[:,0],ins[:,1],-9);G2=nosept(ins[:,0],ins[:,1],34);G_=nosept(g[:,0],g[:,1],-3)
 with part('grillering',face=(0,-1,0)):sheet('r','chrome',np.array([G0,G_,G1,G2]),'Body',1,'u',1.2,(4,8),rows=(0,1,2,3) if lod<2 else (0,2,3))
 x=np.linspace(-494,494,41);hi=ins[ins[:,1]>655];lo=ins[ins[:,1]<655];hi=hi[hi[:,0].argsort()];lo=lo[lo[:,0].argsort()];top=np.interp(x,hi[:,0],hi[:,1])+3;bot=np.interp(x,lo[:,0],lo[:,1])-3
 both('grille','honey',np.array([nosept(x,top,31),nosept(x,bot,31)]),(0,-1,0),3.,'plastic','Body',.4,'u',1.5,(2,7))
 with part('badgeF'),on('Body'):turn('b','badge',[(31,-20),(31,3),(28,6),(0,7)],Fr(nosept(np.array(0.),662.,14),(1,0,0),(0,0,1)),32,dens=2.2)
 for s,n in SD:
  f=Fr(nosept(np.array(s*205.),640.,20),(1,0,0),(0,0,1))
  with part(f'grillelamp{n}'):
   r=ring(132,52,12,3);r2=inset(r,6);sheet('w','trimblack',np.array([f(r[:,0],r[:,1],-16),f(r[:,0],r[:,1],22),f(r2[:,0],r2[:,1],24),f(r2[:,0],r2[:,1],17)]),'Lamps',1,'u',1,(4,5));k_=r2[thin(np.array(r2)[:,None],TOL[lod])][:-1];poly('l','lampred' if n=='L' else 'lampblue',f(k_[:,0],k_[:,1],17),k_,mat='Lamps',dens=1.6)
  # headlamp: bowls behind clear plastic, turning lamp round the corner
  P,l=lampgrid(526,l0:=905,16,9,zt,zb);Q,_=lampgrid(l0+5,1395,18,9,zt,zb);Q[...,1]=np.minimum(Q[...,1],-1937)
  for nm,p in(('head',P),('corner',Q)):pane(f'{nm}lens{n}',mir(p,s),(s*.4,-1,0),3,(3,4))
  for nm,a,b,kd in(('head',525,l0,'reflector'),('corner',l0+3,1398,'turnlamp')):
   B,_=lampgrid(a,b,17,9,lambda y:zt(y)+1,lambda y:zb(y)-3,0);C,_=lampgrid(a,b,17,9,lambda y:zt(y)+1,lambda y:zb(y)-3,46 if nm=='head' else 26)
   if nm=='corner':B[...,1]=np.minimum(B[...,1],-1935);C[...,1]=np.minimum(C[...,1],-1935)
   c=C.copy();h_,w_=np.meshgrid(np.linspace(-1,1,9),np.linspace(-1,1,17),indexing='ij')
   if nm=='head':
    n_=nrm(C);n_*=-np.sign(n_[...,1:2].mean());bowl=0
    for u0 in(-.47,.47):bowl=bowl+np.clip(1-((w_-u0)/.44)**2-(h_/.95)**2,0,1)
    c=C-A(0,-1,0)*(bowl*34)[...,None]
   with part(f'{nm}lamp{n}',face=(s*.3,-1,0)):
    sheet('b',kd,mir(c,s),'Lamps',.8,'u',1.3,(4,5))
   with part(f'{nm}rim{n}'):rim=lambda X:np.concatenate([X[0],X[1:,-1],X[-1,::-1][1:],X[::-1][1:,0]]);sheet('s','reflector' if nm=='head' else kd,mir(np.array([rim(C),rim(B)] if s<0 else [rim(B),rim(C)]),s),'Lamps',1,'u',1,(2,8))
def tail():
 e=LID['Q']
 for s,n in SD:
  a=e[:,-1 if e[0,-1,0]>0 else 0]*1.;z=np.linspace(975,692,14);b=side(np.interp(z,[640,700,985],[2458,2462,2468]),z);a=np.stack([np.interp(z,a[::-1,2],a[::-1,k])+(7 if k==0 else 2 if k==1 else 0) if k<2 else z for k in range(3)],1);u=np.linspace(0,1,15)[None,:,None];P=a[:,None]*(1-u)+b[:,None]*u;m=np.sin(pi*u);d=unit(A(.72,.7,0));P=P+m**.8*d*(np.interp(z,[692,760,975],[104,92,52])[:,None,None]);P[...,2]+=(m[...,0]*0);top=np.linspace(0,1,14)[:,None,None];P=P-d*(np.exp(-top/.045)*13+np.exp(-(1-top)/.04)*6)
  with part(f'taillamp{n}',face=(s,1,0)):sheet('t','taillamp',mir(P,s),'Lamps',.8,'u',1.4,(5,5))
  # white lamp beside the number plate
  f=Fr((0,2664,0),(1,0,0),(0,0,1));q=rounded(np.array([(352,872),(204,872),(204,706),(296,706),(334,770)],float)*[s,1],[16,10,10,20,60],3)[:-1];y=lambda x,z:LY(x,z);w=np.array([(p[0],y(p[0],p[1])+7,p[1]) for p in q]);w0=w-A(0,16,0)
  with part(f'reverse{n}',face=(0,1,0)):poly('l','lampwhite',w,q,mat='Lamps',dens=1.5);r=np.concatenate([w,w[:1]]),np.concatenate([w0,w0[:1]]);sheet('s','lampwhite',np.array(r),'Lamps',1,'u',1.5,(2,6))
 q=ring(392,176,14,3)+[0,790]
 q=q[::-1];lp=lambda d:np.stack([q[:,0],LY(q[:,0],q[:,1])+d,q[:,1]],1);i=inset(q,9);li=lambda d:np.stack([i[:,0],LY(i[:,0],i[:,1])+d,i[:,1]],1)
 with part('plateback',face=(0,1,0)):_,c=sheet('r','plastic',np.array([lp(-6),lp(7),li(7),li(1)]),'Body',1,'u',1,(4,5));c=c[:-1];poly('b','plastic',li(1)[c],i[c],mat='Body')
 with part('plateR'):plate('p','numberplate',ring(305,152,10,3),2.,Fr((0,2676,790),(-1,0,0),(0,0,1)),holes=(),dens=2.,mat='Body')
def LY(x,z):
 "Rear face of the lid at x across, height z."
 Q=LID['Q'];c=Q[:,Q.shape[1]//2];y=np.interp(np.asarray(z,float),c[::-1,2],c[::-1,1]);r=Q[Q.shape[0]//2];return y+np.interp(np.asarray(x,float),r[:,0] if r[0,0]<r[-1,0] else r[::-1,0],r[:,1] if r[0,0]<r[-1,0] else r[::-1,1])-r[len(r)//2,1]
# ---------------------------------------------------------------- wheels
def outfit():
 "Sills, wheel houses, aerial."
 for s,n in SD:
  y=np.linspace(-1046,1052,12);w=WID(y);P=np.array([np.stack([w+a,y,z+0*y],1) for a,z in((-60,284),(-48,274),(-46,232),(-70,222),(-170,222),(-170,304))])
  both(f'sill{n}','underblack',mir(P,s),(s,0,-.2),3,mat='Body',dens=1,least=(6,2))
  # wheel houses: liner under the panel's edge; the front one is open to the suspension below, the rear one ends above the axle
  for k,c,r,top,fn in(('F',FW,416,694,ARF),('R',RW,424,668,ARR)):
   t=np.linspace(-1,1,25);y=c+r*np.sin(t*pi/2);z=np.maximum(arch(y,c,r,top),232);z[[0,-1]]=232;q=side(np.clip(y,-1870 if k=='F' else 0,9e9),z);P=np.array([np.stack([q[:,0]-a,y,z],1) for a in(6,60,330)]);P[2,:,0]=600;P[1:,:,2]=np.maximum(P[1:,:,2],426 if k=='R' else np.where(y<c,272,303)[None])
   both(f'tub{k}{n}','underblack',mir(P,s),(0,0,-1),4,'bodyinside',tol=1.5,dens=.5,least=(2,7),even=True)
   if k=='R':
    with part(f'tubwall{k}{n}',face=(s,0,0)):kk=thin(P[2][:,None],TOL[lod]);p=P[2][kk]*[s,1,1];p[:,2]=np.maximum(p[:,2],560);poly('w','underblack',p,p[:,1:]*[s,1],mat='Mech',dens=.4);p=p[::-1]-A(s*3,0,0);poly('v','underblack',p,p[:,1:]*[-s,1],mat='Mech',dens=.4)
 f=Fr((0,1090,ROOFZ(0,1090)-2),(1,0,0),(0,1,0))
 with part('aerialbase'),on('Body'):turn('b','trimblack',[(24,-3),(24,5),(17,14),(9,26),(7,40),(0,42)],f,24)
 with part('aerial'):along('a','trimblack',circle(2.6,n=6),np.array([f(0,0,38),f(0,40,190),f(0,92,370)]),(1,0,0),mat='Body',dens=2.,least=(2,4),tol=.5)
def ROOFZ(x,y):
 h=ROOF['half'];i=int(np.abs(h[:,0,1]-y).argmin());return float(np.interp(abs(x),h[i,:,0],h[i,:,2]))

# ---------------------------------------------------------------- small helpers for machinery
# ---------------------------------------------------------------- underside
# ---------------------------------------------------------------- engine bay
# ---------------------------------------------------------------- trunk
# ---------------------------------------------------------------- door openings
def jambs():
 for s,n in SD:
  # opening for both doors: roof side, screen pillar, front edge, sill, rear edge
  up=chain([FO[0],FO[1]+RO[1][1:],RO[2]],(18,26,18));fr=[(float(ph(CUTF(z),0)),pz(z)) for z in np.linspace(900,300,14)];re=[(float(ph(CUTR(z),0)),pz(z)) for z in np.linspace(300,900,14)]
  U=G(up,0,1);F_=np.stack([side(CUTF(z),z) for z in np.linspace(920,284,16)]);R_=np.stack([side(CUTR(z),z) for z in np.linspace(284,930,18)]);B=np.stack([side(y,284.) for y in np.linspace(F_[-1][1],R_[0][1],14)[1:-1]])
  l=np.concatenate([U[::-1][::-1],R_[::-1],B[::-1],F_[::-1],U[:1]]);l=l.reshape(-1,3);l=path(l,150,False);l[-1]=l[0]
  cy,cz=np.array([250.,760.]);d=l[:,1:]-[cy,cz];t=np.gradient(l,axis=0);nn=np.stack([t[:,2],-t[:,1]],1);nn/=np.maximum(np.linalg.norm(nn,axis=1)[:,None],1e-6);nn*=np.sign((nn*(-d)).sum(1))[:,None]
  def at(off,inn):q=l.copy();q[:,0]-=off;q[:,1:]+=nn*inn;return q*[s,1,1]
  with part(f'jamb{n}'):sheet('j','jamb',np.array([at(8,-6),at(52,-4),at(56,10),at(118,14)]),'Mech',1.4,'u',.8,(3,14),even=True);
  with part(f'doorseal{n}'):along('s','rubber',ring(14,16,5,1),at(60,16),(s,0,0),False,mat='Mech',tol=3,least=(12,4),dens=.8)
  # inside: panel ahead of the front door, trim from the rear opening to the seat back
  q=np.stack([side(CUTF(z),z) for z in np.linspace(950,284,14)]);a=q-A(112,0,0);a[:,1]+=12;b=q.copy();b[:,0]=782;b[:,1]=-935
  both(f'kick{n}','trimgrey',mir(np.array([a,b]),s),(-s,.6,0),3,least=(2,4))
  q=np.stack([side(CUTR(z),z) for z in np.linspace(284,960,16)]);a=q-A(112,0,0);a[:,1]-=12;b=q.copy();b[:,0]=np.interp(q[:,2],[284,560,960],[600,604,664]);b[:,1]=np.interp(q[:,2],[284,960],[1120,1420])
  both(f'sidetrim{n}','trimgrey',mir(np.array([a,b]),s),(-s,-.6,0),3,least=(2,5))
  # striker for each latch, two screws
  for k,C,z0 in(('F',CUTM,760),('R',CUTR,850)):
   p=side(C(np.array(z0)),np.array(z0)).ravel()*[s,1,1]+A(-s*64,-4,0);f=Fr(p,(0,0,1),(s,0,0));box(f'striker{k}{n}','boltzinc',p,58,26,4,6,mat='Mech',x=(0,0,1),y=(s,0,0),edge=1);tube(f'strikerloop{k}{n}','boltzinc',[p+A(0,0,-14),p+A(0,-22,-14),p+A(0,-26,-10),p+A(0,-26,10),p+A(0,-22,14),p+A(0,0,14)],4.5,mat='Mech',n=8,k=8,soft=False,upto=1)
  # post between the doors
  z=np.linspace(284,1385,14);yc=np.interp(z,[284,900,1385],[372,330,388]);xo=np.array([float(side(CUTM(a),a)[0]) if a<930 else float(XG(a)) for a in z])-66
  P=[]
  for a,b in((-46,0),(-46,-54),(46,-54),(46,0),(-46,0)):P.append(np.stack([s*(xo+b),yc+a*np.interp(z,[284,900,1385],[1.3,1,.62]),z],1))
  with part(f'postB{n}'):sheet('p','jamb',np.array(P).transpose(1,0,2),'Mech',1,'v',.8,(3,5),cols=(0,1,2,3,4))
  P=np.array(P[1:3]);P[:,:,0]-=s*3;P=np.stack([P[0]+[s*16,0,0],P[0],P[0]*.72+P[1]*.28-[s*7,0,0],P[0]*.28+P[1]*.72-[s*7,0,0],P[1],P[1]+[s*16,0,0]]).transpose(1,0,2)
  with part(f'posttrim{n}',face=(-s,0,0)):sheet('p','trimgrey',P,'Mech',1,'v',1,(3,5))
ph=lambda y,_=0:(np.asarray(y,float)+WB/2)/3.0233+493
pz=lambda z:0.
exec((D/'../../cardoors.py').read_text(encoding='utf8'))
def doors():
 for s,n in SD[:1 if __import__('os').environ.get('ONE') else 2]:
  with pruned((.08,.25,.8,1.5)[lod]):door(s,n);doorside(s,n)
# ---------------------------------------------------------------- floor, engine bay walls, trunk walls: the sheet metal seen from below and when hood and lid stand open
FLOOR=curve([780,1000,1120,1220,1330,1395,1420,1945,1955,2500,2525],[302,390,505,610,650,745,768,768,430,430,520])
TUN=lambda y:np.interp(y,[-1000,-800,-400,300,1000],[262,232,150,112,92])
def floorz(X,Y):
 b=0
 for c in(-620,-400,-300,300,400,620):b=b+6*np.clip(1.3-np.abs(X-c)/16,0,1)*np.clip((640-np.abs(Y+20))/30,0,1)
 return np.maximum(302+TUN(Y)*np.exp(-(np.abs(X)/np.interp(Y,[-1000,-400],[205,152]))**3)+b,np.where(Y<780,0,FLOOR(Y)))
RY=[1040,1120,1220,1330,1395,1420,1680,1945,1955,1968,1982,2200,2370,2384,2500,2528]
def rearfloor(up=0.,y0=0):
 R=[]
 for y in RY:
  if y<y0:continue
  w=604 if y<1950 else 836;x=np.array([-w,-506,-492,-250,0,250,492,506,w],float);z=np.full(9,float(FLOOR(y)));
  if 1980<y<2375:z[2:7]=326
  R.append(np.stack([x,0*x+y,z+up],1))
 return np.array(R)
def floor():
 X,Y=np.meshgrid(np.linspace(-905,905,49),np.linspace(-1000,1040,44))
 Y[0]=np.where(np.abs(X[0])>590,-1046,Y[0]);Z=floorz(X,np.maximum(Y,-1000));Z[0]=np.where(np.abs(X[0])>590,302,Z[0])
 both('floorpan','underbody',np.stack([X,Y,Z],-1),(0,0,-1),6,'floormat',tol=1.4,grain='v',dens=1,least=(3,5),bd=.9)
 both('floorrear','underbody',rearfloor(),(0,0,-1),3,'floormat',tol=.9,grain='v',least=(5,3))
 for s,n in SD:
  both(f'floorear{n}','underbody',np.array([[(s*x,y,z) for y in(1880,1960)] for x,z in((838,430),(604,430),(604,769))],float),(s*.4,0,-1),3,grain='v',least=(3,2))
 # stiffeners under the floor, plugs in the drain holes
 for s,n in SD:
  for j,(y,w) in enumerate(((-560,300),(-20,320),(500,310))):box(f'floorbeam{n}{j}','underbody',(s*(400 if j else 420),y,283),w,64,24,6,mat='Mech',edge=3,upto=2)
  for j,(x,y) in enumerate(((300,-300),(520,-280),(300,260),(520,300),(690,2150),(690,2300))):disc(f'plug{n}{j}','rubber',(s*x,y,float(floorz(np.array(x),np.array(y))) if y<900 else 430),[(0,-5),(17,-5),(20,-2),(20,1),(0,1)],(0,0,1),16,mat='Mech',upto=1)
 # plastic shield under the nose, skin from the rear bumper to the floor
 c=SWEEP['fb'];C=np.concatenate([c[::-1]*[-1,1],c[1:]]);C=C[np.unique(np.r_[0:len(C):5,len(C)-1])]
 a=sweep(SWEEP['fb'],[(69,253)])[0][0][np.unique(np.r_[0:2*len(c)-1:5,2*len(c)-2])];b=np.stack([np.clip(a[:,0],-840,840),np.maximum(a[:,1]+40,-2330),0*a[:,0]+258],1);d=np.stack([b[:,0],np.where(np.abs(b[:,0])>640,-1870,-1960),0*b[:,0]+270],1)
 both('splash','plastic',np.array([a,b,d]),(0,0,-1),3,'plastic',grain='v',dens=.7,least=(3,5))
 rise=lambda y:np.interp(y,[1750,2300,2826],[276,300,352]);c=SWEEP['rb'];pass
 S,C,_=sweep(c,[(65,lambda p:float(rise(abs(p[1])))+1),(120,lambda p:float(rise(abs(p[1])))+24)]);k=np.unique(np.r_[0:len(C):4,len(C)-1]);k=k[C[k][:,1]>1880];a,b,C=S[0][k],S[1][k],C[k];d=np.stack([np.clip(C[:,0],-835,835),np.clip(C[:,1],1884,2527),0*C[:,0]+431],1);d[:,2]=np.where(C[:,1]>2527,515,431)
 both('rearskin','underblack',np.array([a,b,d]),(0,0,-1),4,grain='v',dens=.6,least=(3,7))
def baywalls():
 for s,n in SD:
  y=np.linspace(-2300,-985,24);t=TOPX(y);z=TOPZ(y);tw=np.clip(1-((y-FW)/300)**4,0,1)
  R=[(t-6,z-26),(t-40,z-34),(t-52,z-60),(590+0*y+(t-52-590)*.35,z-120-20*tw),(596-14*tw,704+0*y),(588-165*tw,690-30*(1-tw)),(562-135*tw,480+0*y),(505-78*tw,262+0*y)]
  both(f'apron{n}','baypaint',np.stack([s*np.array([a for a,_ in R]),np.broadcast_to(y,(8,24)),np.array([b for _,b in R])],-1),(-s,0,.3),4,tol=1.1,dens=.9,bd=.5,least=(5,4))
 x=np.linspace(-790,790,33);g=np.array([np.stack([x,0*x-1010+b,0*x+a],1) for a,b in((965,150),(930,96),(900,90),(700,88),(600,86),(470,60),(302,8))]);g[0,:,2]=np.interp(np.abs(x),[0,400,660,790],[978,973,948,922]);g[1,:,2]=g[0,:,2]-40;e=TUN(-1000)*np.exp(-(np.abs(x)/205)**3)
 for i,k in((4,.12),(5,.45),(6,1.)):g[i,:,2]+=e*k
 both('firewall','insulation',g,(0,-1,.1),5,'insulation',tol=1.2,dens=.9,least=(4,5))
 box('radsupport','baypaint',(0,-2330,722),1240,66,30,8,mat='Mech',edge=4)
 for s,n in SD:box(f'radpost{n}','baypaint',(s*590,-2320,300),60,60,424,8,mat='Mech')
 # black shield over the radiator and behind grille and lamps
 x=np.linspace(-640,640,17);f=nosept(x,750.,16)
 with part('sightshield',face=(0,0,1)):sheet('p','plastic',np.array([f,f*.5+np.stack([x*.98,0*x-2330,0*x+757],1)*.5,np.stack([x*.97,0*x-2300,0*x+754],1)]),'Mech',1,'u',.9,(3,4))
 for j in range(6):disc(f'shieldpin{j}','plastic',(-500+j*200,-2322,755),[(11,-2),(11,1),(7,4),(0,4)],(0,0,1),16,mat='Mech',upto=0)
 x=np.linspace(-880,880,23);y=np.array([float(nosept(np.array(min(abs(a),930.)),600.)[1]) for a in x])
 both('noseback','plastic',np.array([np.stack([x,y+d,0*x+z],1) for z,d in((768,46),(748,62),(560,62))]),(0,-1,0),3,'plastic',tol=.5,dens=.6,least=(2,7))
def hoodinside():
 yy=np.linspace(-2330,-915,22);u=np.linspace(5,7,15);h=skin(yy[:,None],u[None]);x=np.concatenate([h,mir(h[:,::-1][:,1:],-1)],1);x[...,0]*=.965;x[...,2]-=26;X,Y=x[...,0],x[...,1];rib=lambda d,w:np.clip(1.4-np.abs(d)/w,0,1)
 r=np.maximum.reduce([rib(Y+2200,70),rib(Y+1060,60),rib(np.abs(X)-600,50),rib(np.abs(X)-.25*(Y+2300)-60,46),rib(Y+1650,44)*(np.abs(X)<620)]);x[...,2]-=20*r-6 # pressed frame with three windows
 with part('hoodinner',face=(0,0,-1)):sheet('i','baypaint',x,'Mech',1.,'u',.8,(6,7))
 for s,n in SD:
  tube(f'gasstrut{n}','shock',[(s*700,-985,872),(s*672,-1500,872)],8.5,mat='Mech',n=8,k=2);tube(f'gasrod{n}','chrome',[(s*672,-1500,872),(s*664,-1650,872)],4,mat='Mech',n=6,k=2,upto=2)
  box(f'hoodhinge{n}','baypaint',(s*690,-930,880),34,120,8,6,mat='Mech',edge=2,upto=2)
  for j in(0,1):nut(f'hingebolt{n}{j}',(s*690,-965+j*62,888),(0,0,1),13,8,'boltzinc',True,mat='Mech')
 tube('hoodstriker','boltzinc',[(-34,-2372,762),(-34,-2372,728),(-22,-2372,718),(22,-2372,718),(34,-2372,728),(34,-2372,762)],5,mat='Mech',n=8,k=10,upto=2)
def trunkwalls():
 lo=[(-606,1405,773),(606,1405,773),(606,1945,773),(612,1957,435),(832,1965,435),(832,2330,435),(700,2500,435),(-700,2500,435),(-832,2330,435),(-832,1965,435),(-612,1957,435),(-606,1945,773)]
 ly=lambda y:(float(TOPX(y))-16,y,float(TOPZ(y))-24)
 hi=[(-660,1420,990),(660,1420,990),(ly(1730)),(ly(1800)),(ly(2050)),(ly(2330)),(690,2562,694),(-690,2562,694)]+[(-a,b,c) for a,b,c in(ly(2330),ly(2050),ly(1800),ly(1730))]
 def loop(Q,k=6):Q=np.array(Q,float);return np.concatenate([Q[i]+(Q[(i+1)%len(Q)]-Q[i])*np.linspace(0,1,k+1)[:-1,None] for i in range(len(Q))]+[Q[:1]])
 a,b=loop(lo),loop(hi);mid=lambda t,o:(a*(1-t)+b*t)*[1+o,1,1];R=np.array([a,a+(b-a)*[.02,.02,.06],mid(.35,.03),mid(.7,.03),b-[0,0,14],b])
 both('trunkliner','carpet',R[:,::-1],(0,0,1),4,'bodyinside',tol=1.4,dens=.9,least=(4,12),split=[24,42],even=True)
 with part('trunkfloor',face=(0,0,1)):sheet('f','carpet',rearfloor(5.,1400),'Mech',.9,'u',.9,(5,3))
 both('trunkroof','underbody',np.array([[(x*k,y,z) for k,y,z in((.95,1310,962),(.98,1400,968),(1,1700,984),(1,1722,1020),(.98,1790,1066))] for x in np.linspace(-700,700,5)],float),(0,0,-1),5,'shelf',grain='v',dens=.8,bd=1.,least=(2,5))
 g=loop([(-ly(1800)[0],1800,ly(1800)[2]),(0,1812,1064),(ly(1800))]+[ly(2050),ly(2330),ly(2470),(706,2540,712),(690,2566,690),(-690,2566,690),(-706,2540,712)]+[(-a_,b_,c_) for a_,b_,c_ in(ly(2470),ly(2330),ly(2050))],5)
 with part('trunkseal'):along('s','rubber',ring(15,20,5,2),g,(0,.1,1),False,mat='Mech',tol=2,dens=.9,least=(12,4))
 for s,n in SD:tube(f'lidarm{n}','frame',[(s*560,1500,900),(s*566,1600,934),(s*570,1700,950),(s*580,1780,980),(s*584,1830,1044),(s*584,1960,1052)],13,mat='Mech',n=8,k=24)
 yy=np.linspace(1800,2470,16);u=np.linspace(5.08,7,15);h=skin(yy[:,None],u[None]);x=np.concatenate([h,mir(h[:,::-1][:,1:],-1)],1);x[...,0]*=.95;x[...,2]-=30;X,Y=x[...,0],x[...,1];rib=lambda d,w:np.clip(1.4-np.abs(d)/w,0,1);r=np.maximum.reduce([rib(Y-1850,50),rib(Y-2430,46),rib(np.abs(X)-640,50),rib(np.abs(X)-.5*(Y-1800)-40,44)]);x[...,2]-=16*r-5
 e=x[-1];w=[]
 for t in np.linspace(0,1,8)[1:]:z=e[:,2]*(1-t)+696*t;X_=e[:,0]*(1-t)+e[:,0]*(620/max(1,np.abs(e[:,0]).max()))*t;w.append(np.stack([X_,LY(X_,z)-34+8*sin(pi*t),z],1))
 with part('lidinner',face=(0,-.3,-1)):sheet('i','lidinside',np.concatenate([x,np.array(w)]),'Mech',1.2,'u',.8,(6,6))
 box('lidlatch','castiron',(0,2590,676),70,34,52,8,mat='Mech',edge=3);tube('lidstriker','boltzinc',[(-26,2560,640),(-26,2560,676),(-18,2560,686),(18,2560,686),(26,2560,676),(26,2560,640)],5,mat='Mech',n=8,k=10,upto=2)
def shell():
 lower_body(1,'L');lower_body(-1,'R');centre();bumpers()
 upper();nose();tail();outfit();jambs();floor();baywalls();hoodinside();trunkwalls()
model=dict(FiveO=shell,FiveODoors=doors,FiveODoorsRear=doors)[CFG['name']]

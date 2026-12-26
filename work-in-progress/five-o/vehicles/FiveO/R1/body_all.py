"""Five-O police car. Millimetres, front -y, driver's side +x, ground z = 0. Side positions are pixels of the reference photo cv067.jpg, see PLAN.md."""
from contextlib import contextmanager as _cm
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
 panel(f'fender{n}',k,mir(side(y,z),s),F,least=(4,6))
 # the strip of fender above the corner lamp, running forward to a point
 yy=np.linspace(-2316,y0,14);z0=LAMPTOP(yy)+3;v=np.linspace(0,1,8)[:,None];panel(f'fendertip{n}',k,mir(side(np.repeat(yy[None],8,0),np.minimum(z0+(TOPZ(yy)-1-z0)*v,TOPZ(yy)-.5)),s),F,edge='tbl',least=(3,3))
 # doors below the windows
 panel(f'doorF{n}','pwhite',mir(rows_between(lambda z:CUTF(z)+GAP,lambda z:CUTM(z)-GAP,fix(281),lambda y:TOPZ(y)-6,30,30),s),F,least=(5,2))
 panel(f'doorR{n}','pwhite',mir(rows_between(lambda z:CUTM(z)+GAP,lambda z:CUTR(z)-GAP,fix(281),lambda y:TOPZ(y)-6,34,30),s),F,least=(7,2))
 # quarter panel
 yy=np.linspace(0,1,44);v=np.linspace(0,1,24)[:,None];end=lambda z:np.interp(z,[640,700,985],[2452,2456,2462]);q0=lambda y:np.where(y<1780,np.maximum(ARR(y),0),0);y=1120+(2455-1120)*yy[None].repeat(24,0)
 for _ in range(14):
  zb=np.where(y<1750,np.maximum(np.maximum(ARR(y),np.interp(y,[1090,1130,1750],[560,600,600])),0),np.interp(y,[1750,2460],[645,690]));zb=np.maximum(zb,np.interp(y,[1700,1750],[0,645]));z=zb+(TOPZ(y)-1-zb)*v;a=CUTR(z)+GAP;y=a+(end(z)-a)*yy[None]
 panel(f'quarter{n}',k,mir(side(y,np.minimum(z,TOPZ(y)-.5)),s),F,least=(5,8))
LAMPTOP=lambda y:np.interp(y,[-2480,-2316,-2100,-1934],[742,728,712,688])
def centre():
 # hood and trunk lid
 yy=np.concatenate([np.linspace(-2330,-2100,8),np.linspace(-2050,-830,20)]);u=np.linspace(5,7,13);h=skin(yy[:,None],u[None]);x=np.concatenate([h,mir(h[:,::-1][:,1:],-1)],1);nose=curve([0,300,600,700],[-2446,-2438,-2392,-2345]);k=np.clip((-2050-x[...,1])/280,0,1)**1.5;x[...,1]=x[...,1]*(1-k)+k*(nose(np.abs(x[...,0]))+(x[...,1]+2330)*1.)
 x[...,2]-=np.clip((-2280-x[...,1])/170,0,1)**2*38;x[...,2]+=5*np.exp(-((np.abs(x[...,0])-np.interp(x[...,1],[-2400,-900],[470,640]))/34)**2)*np.clip((-880-x[...,1])/200,0,1) # the two raised ribs
 back=np.interp(np.abs(x[...,0]),[0,500,900],[-905,-880,-800]);k=np.clip((x[...,1]+1100)/270,0,1);x[...,1]+=k*(back+830)
 panel('hood','pblack',x,(0,0,1),deep=14,least=(5,7))
 yy=np.concatenate([np.linspace(1700,2380,14),np.linspace(2420,2560,8)]);h=skin(yy[:,None],u[None]);x=np.concatenate([h,mir(h[:,::-1][:,1:],-1)],1);tail=curve([0,400,700,800],[2606,2592,2545,2510]);k=np.clip((x[...,1]-2100)/460,0,1)**2;x[...,1]+=k*(tail(np.abs(x[...,0]))-2560);k=np.clip((1950-x[...,1])/250,0,1);x[...,1]+=k*(np.interp(np.abs(x[...,0]),[0,400,742],[1790,1770,1706])-1700)
 panel('lid','pblack',x,(0,0,1),deep=14,least=(5,5),edge='tlr');e=x[-1]
 # rear face of the lid, down to the bumper, narrowing between the lamps
 v=np.linspace(0,1,14)[:,None];xb=e[:,0]*(650/780.);yb=curve([0,400,650],[2668,2652,2612])(np.abs(xb));zb=np.full(len(e),684.);B=np.stack([xb,yb,zb],1);Q=e[None]*(1-v[...,None])+B[None]*v[...,None];bow=np.sin(v*pi)[...,0];Q[...,1]+=(16*bow)[:,None];rec=np.clip((330-np.abs(Q[...,0]))/22,0,1)*np.clip((872-Q[...,2])/14,0,1)*np.clip((Q[...,2]-694)/10,0,1)
 LID['Q']=Q;panel('lidface','pblack',Q,(0,1,0),deep=14,edge='blr',least=(5,5))
LID={}
SWEEP={'nose':path([(0,-2478),(300,-2474),(520,-2448),(700,-2385),(820,-2285),(890,-2160),(930,-2030),(944,-1934)],80),'fb':path([(0,-2559),(300,-2553),(560,-2525),(760,-2452),(890,-2325),(955,-2160),(982,-1990),(987,-1862)],70),'rb':path([(0,2826),(300,2821),(560,2800),(760,2745),(895,2630),(955,2470),(980,2200),(987,1745)],70)}
def sweep(c,rows,taper=None):
 "Carries heights and set-backs along a plan curve and mirrors it: rows of (inward distance, height)."
 C=np.concatenate([c[::-1]*[-1,1],c[1:]]);t=np.gradient(C,axis=0);t/=np.linalg.norm(t,axis=1)[:,None];nn=np.stack([t[:,1],-t[:,0]],1);nn*=np.sign((nn[len(nn)//2]*[0,C[len(C)//2,1]]).sum());return np.array([[(p[0]-m[0]*a,p[1]-m[1]*a,z if not callable(z) else z(p)) for p,m in zip(C,nn)] for a,z in rows]),C,nn
def bumpers():
 P,C,nn=sweep(SWEEP['fb'],[(74,566),(34,570),(12,560),(2,536),(0,500),(2,468),(9,458),(10,440),(3,430),(2,380),(10,320),(30,276),(70,252)]);panel('bumperF','pblack',P,(0,-1,0),deep=12,edge='lr',least=(6,8))
 rise=lambda p:np.interp(abs(p[1]),[1750,2300,2826],[276,300,352]);P,C,nn=sweep(SWEEP['rb'],[(96,680),(40,686),(12,676),(2,650),(0,610),(2,584),(9,574),(10,556),(3,546),(2,480),(10,410),(26,lambda p:rise(p)+26),(66,rise)]);y=C[:,1]
 for i in range(3):P[i,:,2]-=np.interp(np.abs(y),[1745,2500],[34-10*i,0]) # the shelf falls to the wheel opening
 panel('bumperR','pblack',P,(0,1,0),deep=12,edge='lr',least=(6,8))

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
def frames(s,n):
 for k,o,i in(('F',FO,FI),('R',RO,RI)):
  a,b=chain(o),chain(i);a[[0,-1],1]+=1.5
  with part(f'frame{k}{n}'):
   for nm,kd,L in(('o','pwhite',[G(a,12,s),G(a,0,s),G(b,0,s),G(b,16,s)]),('i','trimblack',[G(b,16,s),G(b,40,s),G(a,40,s),G(a,12,s)])):sheet(nm,kd,np.array(L),'Body' if nm=='o' else 'Cabin',1.,'u',1,(4,6),rows=(0,1,2,3) if lod<3 else (1,2))
  p,q=[path(i[j],24 if j!=1 else 20) for j in(0,2)],path(i[1],20)
  if k=='F':g=coons(np.linspace(p[0][0],p[1][-1],44),path(np.concatenate([p[0][12:],q[1:]]),44),p[0][:13],p[1][::-1][np.linspace(0,23,13).astype(int)])
  else:g=coons(np.linspace(p[0][0],p[1][-1],44),q[np.round(np.linspace(0,19,44)).astype(int)] if 0 else path(q,44),p[0][np.linspace(0,23,13).astype(int)],p[1][::-1][np.linspace(0,23,13).astype(int)])
  g[0,:,1]+=6;pane(f'glass{k}{n}',G(g,9,s),(s,0,0),least=(4,3))
  # wiped rubber strip at the bottom of the window
  m=np.linspace([i[0][0][0]-6,0],[i[2][-1][0]+6,0],16);y=Yp(m[:,0]);z=TOPZ(y);sec=[(-7,-9),(-5,6),(-9,12),(-16,12)]
  with part(f'belt{k}{n}',face=(s,0,1)):sheet('b','rubber',np.array([np.stack([s*(XG(z+c)-a),y,z+c],1) for a,c in((-9+0,-8),(-8,5),(-3,11),(10,11))]),'Body',1,'u',1,(4,2))
 a,b=Yp(1271),0;L=np.array([G([(1275,434),(1273,480),(1272,530),(1270,569)],o,s) for o in(7,7)]);L[0,:,1]-=11;L[1,:,1]+=11
 with part(f'bar{n}',face=(s,0,0)):sheet('b','rubber',L,'Body',1,'v',1,(2,3))
W1=A(575,-205,1349);RT_=A(562,1236,1346)
ROOFSIDE=lambda:np.concatenate([G(FO[0][4:]+FO[1][1:]+[(1160,416.5)]+RO[1][2:],-1.),[A(618,1140,1379),RT_]])
WS=path([W1,(622,-318,1290),(668,-440,1222),(716,-578,1138),(764,-706,1032),(800,-792,938)],40)
RS=path([RT_,(602,1335,1285),(648,1445,1208),(694,1560,1118),(735,1682,1016)],40)
FE=path([(0,-287,1420),(300,-276,1409),(480,-243,1383),W1],30);RE_=path([(0,1312,1398),(300,1300,1389),(470,1272,1372),RT_],30)
def upper():
 D1=G([(905,435)],-1.)[0];fe=np.concatenate([FE,path([W1,D1],4)[1:]]);fe=path(fe,40,False);sd=path(ROOFSIDE(),60);re_=path(RE_,40);half=coons(fe,re_,np.linspace(fe[0],re_[0],60),sd);v=np.linspace(0,1,60)[:,None];u=np.linspace(0,1,40)[None]
 half[...,2]+=(np.interp(v,[0,.18,.42,.7,.9,1],[0,34,62,58,26,0])*(1-u**3.2));ROOF['half']=half;full=np.concatenate([half[:,::-1][:,:-1]*[-1,1,1],half],1)
 with part('roof',face=(0,0,1)):
  sheet('top','pwhite',full,'Body',1.,'u',1,(5,6))
 for s,n in((1,0),(-1,1)):
  with part(f'pillarC{n}',face=(s,.2,.2)):
   t=path(np.concatenate([G([(1318,426)],-1.),[A(618,1140,1379),RT_]]),20);f=G(path(RO[2],30),-1.);f[:,1]+=5;b0,b1=float(f[-1][1]),RS[-1];y=np.linspace(b0,b1[1],20);b=np.stack([TOPX(y),y,TOPZ(y)],1);b[0]=f[-1];b[-1]=b1;P=coons(t,b,f,path(RS,30));P[...,0]+=10*(np.sin(np.linspace(0,pi,30))[:,None]*np.sin(np.linspace(0,pi,20))[None]);P[...,0]*=s
   nn=nrm(P);nn=nn*(1 if nn[...,0].mean()*s>0 else -1);P=np.concatenate([P[:,:1]-nn[:,:1]*14,P,P[:,-1:]-nn[:,-1:]*14],1);sheet('c','pwhite',P,'Body',1,'v',1,(4,5))
  with part(f'pillarA{n}',face=(s,-.5,.3)):
   b=G(path(FO[0][:5],40)[::-1],-1.);b[:,1]-=5;a=WS.copy();b=b*[s,1,1];a=a*[s,1,1];m=(a+b)/2;m[:,0]+=s*9;m[:,1]-=9;d=A(-s*10,14,-4);sheet('a','pwhite',np.stack([a+d,a,m,b,b+A(-s*14,0,0)],1),'Body',1,'v',1,(4,5),cols=(0,1,2,3,4) if lod<2 else (1,2,3))
 # windscreen and rear window
 bt=path([(0,-962,1000),(400,-938,992),(660,-868,966),(800,-792,938)],30);w=coons(FE,bt,np.stack([np.linspace(FE[0][k],bt[0][k],40) for k in range(3)],1),WS);w[...,2]+=np.sin(np.linspace(0,pi,40))[:,None]*10;f=np.concatenate([w[:,::-1][:,:-1]*[-1,1,1],w],1);f=f+A(0,8,-3);GL['ws']=f;pane('screenF',f,(0,-1,.6),5,(3,6))
 bt=path([(0,1772,1090),(400,1758,1078),(620,1722,1048),(735,1682,1016)],30);w=coons(RE_,bt,np.stack([np.linspace(RE_[0][k],bt[0][k],40) for k in range(3)],1),RS);w[...,2]+=np.sin(np.linspace(0,pi,40))[:,None]*14;f=np.concatenate([w[:,::-1][:,:-1]*[-1,1,1],w],1);f=f+A(0,-7,-4);GL['rs']=f;pane('screenR',f,(0,1,.6),5,(3,6))
 # black panel with the air slots below the windscreen, two wipers
 x=np.linspace(-800,800,41);a=np.abs(x);e=lambda *k:np.interp(a,[0,400,660,800],k);P=np.array([np.stack([x,e(-908,-896,-862,-806),e(1004,998,968,940)],1),np.stack([x,e(-930,-912,-862,-800)+0*a,e(985,978,952,930)],1),np.stack([x,e(-940,-918,-852,-782),e(1004,996,970,941)],1)])
 P[0,:,1]=e(-1010,-990,-930,-850);P[0,:,2]=e(990,985,960,934)
 with part('cowl',face=(0,0,1)):sheet('c','plastic',P,'Body',1,'u',1,(3,6))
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
 L=[(-452,592),(-478,640),(-468,712),(-430,736),(430,736),(468,712),(478,640),(452,592),(400,574),(-400,574)][::-1];g=rounded(L,[24,60,24,30,30,24,60,24,60,60],6);o=np.array([(x,z) for z in(566,) for x in np.linspace(-506,506,17)]+[(x,z) for z in(752,) for x in np.linspace(506,-506,17)]);k=thin(np.dstack([nosept(g[:,0],g[:,1])[:,None,k_] for k_ in range(3)]),TOL[lod])
 h=g[k][:-1]
 with part('nosepanel',face=(0,-1,0)):poly('n','pblack',nosept(o[:,0],o[:,1]),o,[(nosept(h[:,0],h[:,1]),h)],'Body')
 G0=nosept(g[:,0],g[:,1]);ins=inset(g,13);G1=nosept(ins[:,0],ins[:,1],-9);G2=nosept(ins[:,0],ins[:,1],34);G_=nosept(g[:,0],g[:,1],-3)
 with part('grillering',face=(0,-1,0)):sheet('r','chrome',np.array([G0,G_,G1,G2]),'Body',1,'u',1.2,(4,8),rows=(0,1,2,3) if lod<2 else (0,2,3))
 k=k[:-1];q=nosept(ins[k][:,0],ins[k][:,1],32)
 with part('grille',face=(0,-1,0)):poly('g','honey',q,ins[k],mat='Body',dens=1.5)
 with part('badgeF'),on('Body'):turn('b','badge',[(31,-20),(31,3),(28,6),(0,7)],Fr(nosept(np.array(0.),662.,14),(1,0,0),(0,0,1)),32,dens=2.2)
 for s,n in((1,0),(-1,1)):
  f=Fr(nosept(np.array(s*205.),640.,20),(1,0,0),(0,0,1))
  with part(f'grillelamp{n}'):
   r=ring(132,52,12,3);r2=inset(r,6);sheet('w','trimblack',np.array([f(r[:,0],r[:,1],-16),f(r[:,0],r[:,1],22),f(r2[:,0],r2[:,1],24),f(r2[:,0],r2[:,1],17)]),'Gear',1,'u',1,(4,5));k_=r2[thin(np.array(r2)[:,None],TOL[lod])][:-1];poly('l','lampred' if n==0 else 'lampblue',f(k_[:,0],k_[:,1],17),k_,mat='Gear',dens=1.6)
  # headlamp: bowls behind clear plastic, turning lamp round the corner
  P,l=lampgrid(545,l0:=905,16,9,zt,zb);Q,_=lampgrid(l0+5,1395,18,9,zt,zb);Q[...,1]=np.minimum(Q[...,1],-1937)
  for nm,p in(('head',P),('corner',Q)):pane(f'{nm}lens{n}',mir(p,s),(s*.4,-1,0),3,(3,4))
  for nm,a,b,kd in(('head',541,l0,'reflector'),('corner',l0+3,1398,'turnlamp')):
   B,_=lampgrid(a,b,17,9,lambda y:zt(y)+1,lambda y:zb(y)-3,0);C,_=lampgrid(a,b,17,9,lambda y:zt(y)+1,lambda y:zb(y)-3,46 if nm=='head' else 26)
   if nm=='corner':B[...,1]=np.minimum(B[...,1],-1935);C[...,1]=np.minimum(C[...,1],-1935)
   c=C.copy();h_,w_=np.meshgrid(np.linspace(-1,1,9),np.linspace(-1,1,17),indexing='ij')
   if nm=='head':
    n_=nrm(C);n_*=-np.sign(n_[...,1:2].mean());bowl=0
    for u0 in(-.47,.47):bowl=bowl+np.clip(1-((w_-u0)/.44)**2-(h_/.95)**2,0,1)
    c=C-A(0,-1,0)*(bowl*34)[...,None]
   with part(f'{nm}lamp{n}',face=(s*.3,-1,0)):
    sheet('b',kd,mir(c,s),'Gear',.8,'u',1.3,(4,5));rim=lambda X:np.concatenate([X[0],X[1:,-1],X[-1,::-1][1:],X[::-1][1:,0]]);sheet('s','reflector' if nm=='head' else kd,mir(np.array([rim(B),rim(C)]),s),'Gear',1,'u',1,(2,8))
def tail():
 e=LID['Q']
 for s,n in((1,0),(-1,1)):
  a=e[:,-1 if e[0,-1,0]>0 else 0]*1.;z=np.linspace(975,692,14);b=side(np.interp(z,[640,700,985],[2458,2462,2468]),z);a=np.stack([np.interp(z,a[::-1,2],a[::-1,k])+(7 if k==0 else 2 if k==1 else 0) if k<2 else z for k in range(3)],1);u=np.linspace(0,1,15)[None,:,None];P=a[:,None]*(1-u)+b[:,None]*u;m=np.sin(pi*u);d=unit(A(.72,.7,0));P=P+m**.8*d*(np.interp(z,[692,760,975],[104,92,52])[:,None,None]);P[...,2]+=(m[...,0]*0);top=np.linspace(0,1,14)[:,None,None];P=P-d*(np.exp(-top/.045)*13+np.exp(-(1-top)/.04)*6)
  with part(f'taillamp{n}',face=(s,1,0)):sheet('t','taillamp',mir(P,s),'Gear',.8,'u',1.4,(5,5))
  # white lamp beside the number plate
  f=Fr((0,2664,0),(1,0,0),(0,0,1));q=np.array([(s*342,868),(s*200,868)]+[(s*(342-142*sin(t)),868-150*cos(t)) for t in np.linspace(pi/2,0,9)][1:-1]+[(s*338,718)]);y=lambda x,z:LY(x,z);w=np.array([(p[0],y(p[0],p[1])+7,p[1]) for p in q]);w0=w-A(0,16,0)
  with part(f'reverse{n}',face=(0,1,0)):poly('l','lampwhite',w,q,mat='Gear',dens=1.5);r=np.concatenate([w,w[:1]]),np.concatenate([w0,w0[:1]]);sheet('s','lampwhite',np.array(r),'Gear',1,'u',1.5,(2,6))
 q=ring(392,176,14,3)+[0,790]
 q=q[::-1];lp=lambda d:np.stack([q[:,0],LY(q[:,0],q[:,1])+d,q[:,1]],1);i=inset(q,9);li=lambda d:np.stack([i[:,0],LY(i[:,0],i[:,1])+d,i[:,1]],1)
 with part('plateback',face=(0,1,0)):_,c=sheet('r','plastic',np.array([lp(-6),lp(7),li(7),li(1)]),'Body',1,'u',1,(4,5));c=c[:-1];poly('b','plastic',li(1)[c],i[c],mat='Body')
 with part('plateR'):plate('p','numberplate',ring(305,152,10,3),2.,Fr((0,2676,790),(-1,0,0),(0,0,1)),holes=(),dens=2.,mat='Body')
def LY(x,z):
 "Rear face of the lid at x across, height z."
 Q=LID['Q'];c=Q[:,Q.shape[1]//2];y=np.interp(np.asarray(z,float),c[::-1,2],c[::-1,1]);r=Q[Q.shape[0]//2];return y+np.interp(np.asarray(x,float),r[:,0] if r[0,0]<r[-1,0] else r[::-1,0],r[:,1] if r[0,0]<r[-1,0] else r[::-1,1])-r[len(r)//2,1]
# ---------------------------------------------------------------- wheels
def rimshape(i,f):
 with part(f'rim{i}'),on('Wheel'):
  turn('lip','steelwheel',[(200,-90),(200,-40),(192,10),(192,84),(203,95),(212,101),(207,105),(196,99),(186,86),(181,60)],f,48,tol=.8)
  R0,R1,z0,z1=181,128,60,70;n=(48,24,16,12)[lod];o=circle(R0,n=n)[:-1];q=circle(R1,n=n)[:-1];zz=lambda P:z0+(z1-z0)*(R0-np.hypot(P[:,0],P[:,1]))/(R0-R1);H=[]
  for j in range(14 if lod<2 else 0):
   a=2*pi*j/14;t=np.linspace(0,2*pi,(9,7)[lod])[:-1];u,v=21*np.cos(t),9.5*np.sin(t);h=np.stack([(161+v)*np.cos(a+u/161),(161+v)*np.sin(a+u/161)],1);H.append(h)
  poly('disc','steelwheel',f(o[:,0],o[:,1],zz(o)),o,[(f(h[:,0],h[:,1],zz(h)),h) for h in H]+[(f(q[:,0],q[:,1],zz(q)),q)],'Wheel')
  if lod<1:
   for j,h in enumerate(H):h=np.concatenate([h,h[:1]]);sheet(f'slot{j}','steelwheel',np.array([f(h[:,0],h[:,1],zz(h)),f(h[:,0],h[:,1],zz(h)-7)]),'Wheel',.01,'u',1,(2,9))
  turn('hub','steelwheel',[(R1,z1),(112,60),(92,55),(70,57),(58,62),(56,60)],f,48,tol=.8)
TYRE=[(206,-96),(222,-104),(262,-111),(300,-104),(322,-92),(331,-76),(333,-40),(333,40),(331,76),(322,92),(300,104),(262,111),(222,104),(206,96)]
def wheel(i,x,y,s):
 f=Fr((x,y,RT),(0,s*1.,0),(0,0,1)) # c points outward
 with part(f'tyre{i}'),on('Wheel'):turn('t','tyre',TYRE,f,48,tol=.75)
 rimshape(i,f)
 with part(f'rotor{i}'),on('Wheel'):turn('r','rotor',[(198,30),(60,30)],f,48,tol=1.5)
 with part(f'cap{i}'),on('Wheel'):turn('c','chrome',[(57,60),(57,66),(53,82),(47,92),(38,97),(0,99)],f,32,tol=.8,dens=1.3)
 for j in range(5):
  a=2*pi*j/5+.3
  with part(f'lug{i}_{j}',1,share=f'lug{j}'),on('Wheel'):turn('l','chrome',[(10,54),(10,70),(7,75),(0,76)],f.at(74*cos(a),74*sin(a)),12,tol=1.2,least=6,dens=1.2)
def outfit():
 "Handles, mirrors, side mouldings, sills, floor, exhaust."
 for s,n in((1,0),(-1,1)):
  for k,px,py in(('F',1032,613),('R',1338,608)):
   p=side(Yp(px),Zp(px,py));f=Fr(p*[s,1,1]+A(-s*1,0,0),(0,s*1.,0),(0,0,1));blob(f'cup{k}{n}','trimblack',f,104,30,3,back=2,least=(2,8),p=3.4);blob(f'handle{k}{n}','trimblack',f.at(0,4,6),96,15,20,back=6,least=(3,6),p=3.2,dens=1.2)
  for k,a,b in(('F',704,1066),('R',1075,1306)):
   y=np.linspace(Yp(a),Yp(b),22);t=np.linspace(0,1,7);z0=Zp(1000,711);P=[]
   for h,d in((-24,-1),(-22,7),(-14,10),(14,10),(22,7),(24,-1)):
    q=side(y,z0+h-(y-0)*.0);q=q.copy();q[:,0]+=d;P.append(q)
   P=np.array(P);e=np.concatenate([P[:,:1]*0+P[:,:1],P,P[:,-1:]],1);e[:,0,0]-=11;e[:,-1,0]-=11;e[:,0,1]-=2;e[:,-1,1]+=2
   with part(f'mould{k}{n}',face=(s,0,0)):sheet('m','pwhite',mir(e,s),'Body',1,'u',1,(4,4),cols=None)
  y=np.linspace(-1046,1052,12);w=WID(y);P=np.array([np.stack([w+a,y,z+0*y],1) for a,z in((-60,284),(-48,274),(-46,232),(-70,222),(-170,222))])
  with part(f'sill{n}',face=(s,0,-.2)):sheet('s','underblack',mir(P,s),'Body',1,'u',1,(4,2))
  # door mirror
  o=A(s*905,-640,985);f=Fr(o+A(s*110,36,28),(s*1.,-.12,0),(0,0,1)) # c toward the rear for the driver
  f=Fr(o+A(s*118,20,30),(1,s*.10,0),(0,.04,1));f=f if f.z[1]<0 else Fr(f.o,-f.x,f.y);blob(f'mirror{n}','trimblack',f,112,68,92,back=22,p=3.4,least=(4,8))
  r=ring(222,134,44,5);r2=inset(r,9);g=Fr(f.o,-f.x,f.y);k=thin(r2[:,None],TOL[lod])[:-1]
  with part(f'mirrorface{n}'):sheet('r','trimblack',np.array([g(r[:,0],r[:,1],20),g(r2[:,0],r2[:,1],22),g(r2[:,0],r2[:,1],10)]),'Body',1,'u',1,(3,5));poly('m','mirror',g(r2[k][:,0],r2[k][:,1],10),r2[k],mat='Body')
  with part(f'mirrorarm{n}'):along('a','trimblack',ring(78,40,16,3),np.array([o+A(-s*24,-10,-8),o+A(s*20,-4,-4),o+A(s*52,6,14)]),(0,1,0),mat='Body',scale=lambda i,q:np.array(q)*(1.25,1.,.85)[i])
  with part(f'mirrorfoot{n}',face=(s,0,0)):q=np.array([(748,573),(800,572),(800,520)],float);poly('p','trimblack',G(q,6,s),np.stack([Yp(q[:,0]),Zp(q[:,0],q[:,1])],1)*[s,1],mat='Body')
  # wheel tubs: dark liners so nothing behind the wheel stays open
  for k,c,r,top,fn in(('F',FW,416,694,ARF),('R',RW,424,668,ARR)):
   t=np.linspace(-1,1,25);y=c+r*np.sign(t)*np.abs(t)**.8;y=c+r*np.sin(t*pi/2);z=np.maximum(arch(y,c,r,top),232);z[[0,-1]]=232;q=side(np.clip(y,-1870 if k=='F' else 0,9e9),z);P=np.array([np.stack([q[:,0]-a,y,z],1) for a in(6,60,330)]);d=np.stack([np.full(25,610.),y,z],1);P[2,:,0]=610
   with part(f'tub{k}{n}',face=(0,0,-1)):sheet('t','underblack',mir(P,s),'Body',1.5,'u',.5,(2,7),even=True)
   with part(f'tubwall{k}{n}',face=(s,0,0)):kk=thin(P[2][:,None],TOL[lod]);p=P[2][kk]*[s,1,1];poly('w','underblack',p,p[:,1:]*[s,1],mat='Body',dens=.4)
 f=Fr((0,1090,ROOFZ(0,1090)-2),(1,0,0),(0,1,0))
 with part('aerialbase'),on('Body'):turn('b','trimblack',[(24,-3),(24,5),(17,14),(9,26),(7,40),(0,42)],f,24)
 with part('aerial'):along('a','trimblack',circle(2.6,n=6),np.array([f(0,0,38),f(0,40,190),f(0,92,370)]),(1,0,0),mat='Body',dens=2.,least=(2,4),tol=.5)
def ROOFZ(x,y):
 h=ROOF['half'];i=int(np.abs(h[:,0,1]-y).argmin());return float(np.interp(abs(x),h[i,:,0],h[i,:,2]))
def gear():
 "Push bars, spot lamp, light bar."
 for s,n in((1,0),(-1,1)):
  x=s*262;p=path([(x,-2618,300),(x,-2624,420),(x,-2622,560),(x,-2590,700),(x,-2540,788),(x,-2500,800)],17)
  with part(f'pushbar{n}'):along('p','pushbar',ring(46,34,14,3),p,(1,0,0),mat='Gear')
  q=np.array([(-2606,300),(-2610,430),(-2606,560),(-2574,690),(-2516,776),(-2480,760),(-2510,640),(-2538,560),(-2556,440),(-2556,300)]);f=Fr((x-s*4,0,0),(0,1,0),(0,0,1))
  with part(f'pushplate{n}'):plate('p','pushbar',np.concatenate([q,q[:1]])[::-1],7.,f,b=1.,mat='Gear')
  for j,z in enumerate((330,390)):bolt(f'pushbolt{n}{j}',Fr((x+s*9,-2578,z),(0,s,0),(0,0,1)),17,8,upto=0,kind='pushbar')
 with part('pushcross'):along('c','pushbar',ring(74,30,8,2),np.array([(-262,-2596,512),(262,-2596,512)]),(0,0,1),mat='Gear',least=(2,5))
 with part('plateF'):plate('p','numberplate',ring(305,152,10,3),2.,Fr((0,-2598,392),(1,0,0),(0,0,1)),dens=1.7,mat='Gear')
 with part('platebracket'):plate('p','pushbar',ring(330,176,8,2),14.,Fr((0,-2596,392),(1,0,0),(0,0,1)).at(0,0,-14),mat='Gear')
 # spot lamp on the driver's pillar, its handle inside
 o=A(812,-700,1098);f=Fr(o+A(66,-34,62),(1,.25,0),(0,0,1));f=f if f.z[1]<0 else Fr(f.o,-f.x,f.y)
 with part('spot'),on('Gear'):turn('s','trimblack',[(84,10),(86,2),(82,-14),(70,-44),(48,-74),(22,-88),(0,-91)][::-1],f,48,tol=.9)
 with part('spotrim'),on('Gear'):turn('r','chrome',[(84,8),(88,12),(87,19),(78,21),(75,15)],f,48,tol=.9);turn('l','spotlens',[(75,15),(40,24),(0,27)],f,48,tol=.9,dens=1.4)
 with part('spotarm'):along('a','chrome',circle(11,n=12),path([f(0,-20,-52),o+A(30,-14,16),o+A(-10,4,-6),(742,-640,1066),(708,-596,1050)],12),(0,0,1),mat='Gear',least=(3,6))
 with part('spothandle'),on('Gear'):turn('h','knob',[(0,-8),(15,-6),(17,10),(15,60),(18,92),(14,104),(0,106)],Fr((706,-592,1058),(1,0,0),(0,.8,.3)),24,tol=.8)
 # light bar
 y0=float(Yp(1104))-40;zb=max(ROOFZ(0,y0),ROOFZ(560,y0))+52;f=Fr((0,y0,zb),(1,0,0),(0,1,0));L=590
 with part('bartray'):q=ring(2*L,300,60,5);r=inset(q,22);k=np.array([f(r[:,0],r[:,1],-22),f(q[:,0],q[:,1],-12),f(q[:,0],q[:,1],10),f(r[:,0],r[:,1],10)]);_,c=sheet('e','barmetal',k,'Gear',1,'u',1,(4,8),even=True);c=c[:-1];poly('low','trimblack',k[0][c],r[c],mat='Gear',dens=.6);poly('top','barmetal',k[3][c],r[c],mat='Gear')
 for s,n in((1,0),(-1,1)):
  t=np.linspace(0,1,9);prof=[(1.,8),(1.,18),(.96,40),(.86,78),(.76,96),(.5,102),(0,102)];a,b=78.,L-8
  rows=[]
  for w,h in prof:
   q=ring(2*(b-a)/2*1.,2*142*max(w,.02),min(50,142*max(w,.02)*.9),6);q=q*[1,1];x=(a+b)/2+q[:,0]-(q[:,0]>0)*(1-w)*70*(1 if 1 else 0);rows.append(f(s*x,q[:,1],h))
  D_=np.array(rows)
  with part(f'dome{n}_o'):sheet('d','domelens',D_,'Glass',1.2,'u',1,(5,10),even=True)
  for j,(xx,kd) in enumerate(((150,'flash'),(330,'rotor2'),(480,'flash'))):
   c_='lampblue' if s<0 else 'lampred';g=f.at(s*xx,0,10)
   if kd=='flash':
    with part(f'flash{n}{j}'):q=ring(124,150,14,3);r=inset(q,12);k=np.array([g(q[:,0],q[:,1],0),g(q[:,0],q[:,1],52),g(r[:,0],r[:,1],58)]);_,c=sheet('w',c_,k,'Gear',1,'u',1.1,(3,5),even=True);poly('t',c_,k[2][c[:-1]],r[c[:-1]],mat='Gear')
   else:
    with part(f'spin{n}'),on('Gear'):turn('b','barmetal',[(46,0),(46,14),(20,18),(20,30),(0,30)],g,24);
    with part(f'bulb{n}'),on('Gear'):turn('b','spotlens',[(11,28),(13,44),(9,58),(0,62)],g,16)
    with part(f'bowl{n}',face=(0,-1,0)):t_=np.linspace(-1,1,9);X,Zz=np.meshgrid(t_,t_);sheet('r',c_,g(X*58,44-46*(X**2)-14*Zz**2,48+Zz*36),'Gear',.8,'u',1.2,(3,5))
    with part(f'bowlback{n}',face=(0,1,0)):sheet('r','barmetal',g(X*58,46-46*(X**2)-14*Zz**2,48+Zz*36),'Gear',.8,'u',1,(3,5))
 with part('barmiddle'):
  q=ring(150,292,26,3);k=np.array([f(q[:,0],q[:,1]*w,h) for w,h in((1,6),(1,20),(.96,42),(.86,80),(.74,100))]);_,c=sheet('w','trimblack',k,'Gear',1,'u',1,(4,6),even=True);p=q*[1,.74];poly('t','trimblack',k[-1][c[:-1]],p[c[:-1]],mat='Gear')
 for s,n in((1,0),(-1,1)):
  zr=ROOFZ(470,y0);g=Fr((s*470,y0,zr),(1,0,0),(0,1,0));h=zb-22-zr
  with part(f'barfoot{n}'):q=ring(96,230,16,3);sheet('w','trimblack',np.array([g(q[:,0]*1.15,q[:,1]*1.1,-6-0*q[:,0]),g(q[:,0]*1.15,q[:,1]*1.1,8),g(q[:,0],q[:,1],h+2)]),'Gear',1,'u',1,(3,5),even=True)
  e=ROOFSIDE();ey=np.array([np.interp(y0,e[:,1],e[:,k]) for k in range(3)])
  with part(f'barstrap{n}'):along('s','barmetal',ring(3,38,1,1),np.array([(s*470,y0,zr+h*.6),(s*520,y0,ROOFZ(520,y0)+16),(s*(ey[0]-14),y0,ROOFZ(ey[0]-14,y0)+7),(s*(ey[0]+3),y0,ey[2]-6),(s*(ey[0]-2),y0,ey[2]-16)]),(0,0,1),mat='Gear',least=(4,4))

# ---------------------------------------------------------------- small helpers for machinery
# ---------------------------------------------------------------- underside
def under():
 # floor pan with its tunnel, ribs pressed in
 x=np.linspace(-905,905,49);y=np.linspace(-880,1090,40);X,Y=np.meshgrid(x,y);tn=150-60*np.clip((Y+300)/700,0,1);bead=0
 for c in(-620,-400,-300,300,400,620):bead=bead+6*np.clip(1.3-np.abs(X-c)/16,0,1)*np.clip((800-np.abs(Y-100))/30,0,1)
 Z=292+tn*np.exp(-(np.abs(X)/150)**3)+bead
 with part('floorpan',face=(0,0,-1)):sheet('u','underbody',np.stack([X,Y,Z],-1),'Mech',1.6,'v',1,(3,5))
 q=np.array([(-905,1090),(-905,1130),(-600,1130),(-600,1880),(600,1880),(600,1130),(905,1130),(905,1090)][::-1],float)
 x=np.linspace(-606,606,17);prof=np.array([(1090,292),(1110,300),(1250,470),(1330,560),(1700,560),(1870,540),(1885,420),(1890,312),(2480,312),(2520,330),(2528,500)],float)
 with part('floorrear',face=(0,0,-1)):sheet('u','underbody',np.array([np.stack([x*(1 if a<1880 else 1.38),0*x+a,0*x+b],1) for a,b in prof]),'Mech',1.5,'v',.8,(4,2))
 for s,n in((1,0),(-1,1)):
  P=[(s*905,1040,292),(s*905,1090,300),(s*760,1110,320),(s*606,1130,330)]
  # frame rail, one bent box from nose to tail
  p=path([(s*440,-2440,330),(s*440,-2150,330),(s*430,-1950,300),(s*430,-1100,290),(s*470,-980,262),(s*640,-820,232),(s*700,-700,228),(s*700,760,228),(s*640,900,240),(s*560,1040,300),(s*545,1200,430),(s*545,1450,470),(s*545,1700,430),(s*545,1880,356),(s*545,2470,350)],50)
  with part(f'rail{n}'):along('r','frame',ring(76,104,10,2),p,(1,0,0),mat='Mech',tol=2.2,dens=.9)
  # front lower arm, ball joint, knuckle, spring, shock, link rod
  o=FW;a=np.array([(s*400,o-150),(s*560,o-70),(s*690,o-26),(s*714,o),(s*690,o+26),(s*560,o+70),(s*400,o+170),(s*400,o+120),(s*470,o+20),(s*400,o-100)],float);a=a if s<0 else a[::-1]
  with part(f'armlow{n}'):plate('p','frame',np.concatenate([a,a[:1]]),26,Fr((0,0,206)),b=4,mat='Mech')
  with part(f'armup{n}'):plate('p','frame',(lambda q:np.concatenate([q,q[:1]]))(np.array([(s*470,o-120),(s*640,o-20),(s*640,o+20),(s*470,o+120),(s*470,o+80),(s*560,o),(s*470,o-80)],float)[::1 if s<0 else -1]),18,Fr((0,0,470)),b=3,mat='Mech')
  tube(f'knuckle{n}','castiron',[(s*704,o,214),(s*700,o+6,300),(s*690,o+8,380),(s*640,o,486)],24,n=8,k=8)
  disc(f'caliper{n}','castiron',(s*742,o+112,372),[(0,-34),(54,-34),(60,-10),(60,20),(40,36),(0,36)],(1,0,0),16)
  spring(f'springF{n}',(s*560,o,232),(s*520,o,470),58,8,5);disc(f'shockF{n}','shock',(s*560,o,226),[(0,0),(26,0),(26,170),(13,172),(13,270),(0,270)],(-s*.16,0,1),12)
  tube(f'tierod{n}','castiron',[(s*330,-1300,262),(s*670,-1340,250)],9,n=6,k=3)
  disc(f'boot{n}','rubber',(s*270,-1300,264),[(30,0),(34,12),(27,24),(32,36),(24,48),(27,60),(17,74),(10,84),(0,84)],(s,0,0),12)
  # rear springs, shocks, lower links
  spring(f'springR{n}',(s*560,RW-6,360),(s*560,RW-6,600),60,8,5);disc(f'shockR{n}','shock',(s*610,RW+90,250),[(0,0),(27,0),(27,190),(14,192),(14,330),(0,330)],(-s*.12,-.16,1),12)
  tube(f'linkR{n}','frame',[(s*650,890,232),(s*620,RW,248)],22,n=6,k=3);tube(f'linkU{n}','frame',[(s*330,1080,410),(s*300,RW-20,420)],18,n=6,k=3)
  disc(f'brakeR{n}','rotor',(s*690,RW,RT),[(60,0),(148,0),(148,22),(60,26)],(s,0,0),32,tol=1.4)
 tube('swayF','frame',[(-700,-1380,250),(-640,-1700,262),(-560,-1790,270),(560,-1790,270),(640,-1700,262),(700,-1380,250)],13,n=8,k=30)
 tube('swayR','frame',[(-600,1330,300),(-560,1620,300),(560,1620,300),(600,1330,300)],11,n=6,k=24)
 tube('rack','aluminium',[(-280,-1300,264),(280,-1300,264)],27,n=10,k=3);box('rackhousing','aluminium',(180,-1300,240),86,110,92,16)
 box('kmember','frame',(0,FW,214),880,230,66,30,edge=5);box('crossT','frame',(0,-150,196),1330,120,34,12,edge=4);box('crossR','frame',(0,2430,318),1090,90,60,10,edge=4)
 # engine sump, gearbox, shaft, axle
 with part('sump'):
  q=ring(300,560,40,4);f=Fr((0,-1660,330),(1,0,0),(0,1,0));R=np.array([f(q[:,0]*a,q[:,1]*b+c,h) for a,b,c,h in((1,1,0,40),(1.06,1.03,0,34),(1.06,1.03,0,26),(.94,.98,0,20),(.90,.62,-100,-112),(.80,.55,-100,-128))]);_,c=sheet('w','aluminium',R,'Mech',1,'u',1,(5,8),even=True);c=c[:-1];poly('b','aluminium',R[-1][c],q[c],mat='Mech')
 disc('drainplug','castiron',(60,-1760,204),[(16,0),(16,-10),(0,-10)],(0,0,1),8)
 disc('gearbox','aluminium',(0,-1330,356),[(0,-20),(214,-20),(222,0),(214,20),(196,60),(170,180),(136,230),(128,520),(104,620),(84,760),(62,880),(48,930),(0,930)],(0,1,0),24,tol=1.6)
 box('gearpan','castiron',(0,-960,212),250,400,60,24,top=1.08,edge=0)
 disc('shaft','aluminium',(0,-390,352),[(0,0),(34,0),(34,60),(50,80),(50,1600),(34,1622),(34,1700),(0,1700)],(0,1.,-.012),20,tol=1.2)
 for j,y in enumerate((-345,1290)):disc(f'joint{j}','castiron',(-52,y,352-(y+390)*.012),[(0,0),(17,0),(17,104),(0,104)],(1,0,0),8)
 with part('axle'),on('Mech'):turn('a','castiron',[(0,-706),(76,-706),(76,-694),(42,-680),(42,-190),(70,-160),(128,-92),(142,-20),(142,40),(116,100),(66,160),(42,190),(42,680),(76,694),(76,706),(0,706)],Fr((0,RW,RT),(0,1,0),(0,0,1)),24,tol=1.4)
 disc('diffcover','castiron',(0,RW+110,RT),[(128,-20),(132,0),(128,14),(96,34),(50,44),(0,46)],(0,1,0),24)
 disc('diffnose','castiron',(0,RW-240,RT),[(0,0),(48,0),(52,30),(66,90),(104,160)],(0,1,0),20)
 disc('wattsplate','frame',(0,RW+168,RT),[(0,-8),(46,-8),(46,8),(0,8)],(0,1,0),16)
 for s,n in((1,0),(-1,1)):tube(f'watts{n}','frame',[(s*22,RW+170,RT+s*34),(s*520,RW+170,RT+s*42)],14,n=6,k=3)
 # exhaust
 for s,n in((1,0),(-1,1)):tube(f'headpipe{n}','exhaust',[(s*250,-1500,430),(s*300,-1380,330),(s*290,-1160,232),(s*180,-900,206),(s*(150 if s>0 else 60),-640,200),(210,-420,200)],27,n=10,k=30);tube(f'cat{n}','exhaust',[(s*286,-1190,238),(s*276,-1150,228),(s*212,-950,212),(s*190,-910,207)],58,n=12,k=8)
 tube('pipe','exhaust',[(210,-440,200),(250,-300,198),(330,-60,200),(330,820,206),(350,1040,250),(410,1220,420),(430,1420,506),(440,1640,470),(480,1840,300),(500,1950,268)],27,n=10,k=44)
 f=ring(230,130,55,5)
 with part('muffler'):along('m','exhaust',f,np.array([(500,1930,264),(500,1970,264),(500,2290,268),(500,2330,268)]),(1,0,0),mat='Mech',dens=.8,scale=lambda i,q:np.array(q)*(.62,1,1,.62)[i],least=(4,8))
 tube('tailpipe','exhaust',[(500,2320,268),(540,2460,262),(590,2600,250),(604,2790,244)],26,n=12,k=16,caps=False)
 with part('tailpipe_in',face=(0,1,0)):q=circle(25,n=12)[:-1];poly('d','dark',np.stack([604+q[:,0],0*q[:,0]+2781,244.5+q[:,1]],1),q,mat='Mech')
 for j,(x,y,z) in enumerate(((330,300,236),(500,2350,300))):box(f'hanger{j}','rubber',(x,y,z),44,16,44,4,upto=1)
 box('tank','tank',(0,1735,318),900,190,226,34,n=4,edge=10)
 for j,s in enumerate((-280,280)):tube(f'tankstrap{j}','frame',[(s,1634,540),(s,1634,322),(s,1650,310),(s,1820,310),(s,1836,322),(s,1836,540)],7,n=4,k=14)
 for j,x in enumerate((632,652)):tube(f'line{j}','copper' if j else 'castiron',[(420+j*14,-1200,352),(520,-960,290),(x,-780,286),(x,860,286),(560+j*10,1050,350),(500,1200,470)],4.5,n=5,k=22,upto=1)
 for s,n in((1,0),(-1,1)): # splash shields under the nose
  P=np.array([[(s*x,y,z) for x in(0,240,520,780)] for y,z in((-2520,268),(-2420,250),(-2150,256),(-1890,300))],float)
  with part(f'splash{n}',face=(0,0,-1)):sheet('p','plastic',P,'Mech',1,'u',.7,(3,2))
# ---------------------------------------------------------------- engine bay
def engine():
 for s,n in((1,0),(-1,1)):
  y=np.linspace(-2300,-880,24);t=TOPX(y);z=TOPZ(y);tw=np.clip(1-((y-FW)/330)**2,0,1)
  R=[(t-6,z-26),(t-40,z-34),(t-52,z-60),(590+0*y+(t-52-590)*.35,z-120-20*tw),(596-90*tw,700+0*y),(590-110*tw,640+0*y),(560-50*tw,480+0*y),(500+0*y,300+0*y)]
  with part(f'apron{n}',face=(-s,0,.3)):sheet('a','baypaint',np.array([np.stack([s*a,y,b],1) for a,b in R]),'Mech',1.3,'u',.9,(4,4))
 x=np.linspace(-790,790,21);g=np.array([np.stack([x,0*x-1010-0*np.abs(x)*.05,0*x+a],1)+np.array([0,b,0]) for a,b in((965,150),(930,96),(900,90),(700,88),(560,86),(470,60),(300,0))]);g[0,:,2]=np.interp(np.abs(x),[0,400,660,790],[978,973,948,922]);g[1,:,2]=g[0,:,2]-40;g[4:,:,2]+=130*np.exp(-(np.abs(x)/170)**3)*np.array([.3,.7,1])[:,None]
 with part('firewall',face=(0,-1,.1)):sheet('f','insulation',g,'Mech',1.2,'u',.9,(4,3))
 box('radsupport','baypaint',(0,-2330,726),1240,70,44,8,edge=4);box('radiator','radiator',(0,-2262,330),760,56,372,10,edge=3)
 for s,n in((1,0),(-1,1)):box(f'radtank{n}','plastic',(s*396,-2262,326),52,70,384,12,edge=4);box(f'radpost{n}','baypaint',(s*560,-2320,330),60,60,400,8)
 # fan shroud with its fan
 with part('shroud',face=(0,1,0)):
  o=ring(700,356,30,4);q=circle(168,n=(24,16,12,12)[lod]);f=Fr((0,-2200,516),(-1,0,0),(0,0,1));o=o[thin(o[:,None],TOL[lod])];poly('p','plastic',f(o[:-1,0],o[:-1,1],0),o[:-1],[(f(q[:-1,0],q[:-1,1],0),q[:-1])],'Mech');sheet('s','plastic',np.array([f(o[:,0],o[:,1],-34),f(o[:,0],o[:,1],0)]),'Mech',1,'u',.8,(2,5));sheet('i','plastic',np.array([f(q[:,0],q[:,1],0),f(q[:,0],q[:,1],-34)]),'Mech',1,'u',.8,(2,9))
 disc('fan','fanblade',(0,-2230,516),[(166,0),(60,6),(58,20),(0,20)],(0,1,0),24,tol=1.4)
 # engine
 box('block','castiron',(0,-1660,360),330,620,300,24,edge=0);box('frontcover','aluminium',(0,-1990,400),470,64,330,40,n=4,edge=8)
 for s,n in((1,0),(-1,1)):
  a=radians(30)*s;box(f'cover{n}','plasticmatt',(s*196,-1650,640),164,560,104,30,x=(cos(a),0,-sin(a)),n=4,edge=12,top=.92)
  box(f'head{n}','aluminium',(s*158,-1650,556),176,560,92,10,x=(cos(a),0,-sin(a)),low=False)
  for j in range(4):disc(f'coil{n}{j}','plastic',(s*152,-1860+j*140,712),[(0,0),(17,0),(17,34),(12,44),(0,44)],(s*.42,0,.9),8,upto=1)
  tube(f'manifold{n}','rust',[(s*262,-1880,560),(s*292,-1840,530),(s*296,-1560,520),(s*262,-1490,440)],34,n=8,k=14)
 box('plenum','plasticmatt',(0,-1640,742),232,470,84,46,n=4,edge=20,top=.9);box('throttle','aluminium',(20,-1370,752),120,120,84,20,edge=6)
 with part('engineplate'):plate('p','engineplate',ring(210,96,12,3),3.,Fr((0,-1660,827),(-1,0,0),(0,-1,0)),mat='Mech',dens=2.)
 for nm,x,z,r in(('crank',0,430,78),('water',0,600,62),('alt',-150,640,34),('steer',178,500,60),('idle',86,652,36)):disc('pulley'+nm,'pulley',(x,-2028,z),[(0,-14),(r,-14),(r,-8),(r*.94,-5),(r*.94,5),(r,8),(r,14),(r*.8,14),(r*.74,4),(18,4),(18,16),(0,16)],(0,-1,0),20,tol=1.4)
 B=np.array([(-86,430),(-60,380),(0,350),(60,380),(150,440),(238,478),(236,530),(190,560),(122,640),(100,686),(70,684),(40,600),(0,540),(-60,560),(-118,660),(-160,676),(-188,640),(-150,560)],float)
 with part('belt'):along('b','rubber',ring(22,5,1,1),np.array([(a,-2028,b) for a,b in np.concatenate([B,B[:2]])]),(0,1,0),False,mat='Mech',least=(8,4))
 disc('alternator','aluminium',(-168,-1900,640),[(0,-90),(66,-90),(72,-78),(72,70),(62,86),(20,90),(20,110),(0,110)],(0,-1,0),20)
 box('oilcapbase','plastic',(-196,-1860,742),44,44,26,14,n=4);disc('oilcap','capyellow',(-196,-1860,768),[(27,0),(27,16),(0,18)],(0,0,1),16,dens=1.5)
 tube('dipstick','capyellow',[(258,-1500,560),(262,-1500,756),(262,-1486,782),(262,-1470,760)],5,n=5,k=10,upto=1)
 # intake: filter box, ribbed duct
 box('airbox','plastic',(-470,-2120,590),270,250,190,20,n=3,edge=8);box('airlid','plastic',(-470,-2120,784),282,262,34,22,n=3,edge=10,top=.9)
 tube('duct','rubber',[(-350,-2080,800),(-240,-2060,848),(-120,-1960,868),(-40,-1820,872),(10,-1560,868),(20,-1420,836)],50,n=12,k=30,ribs=(22,.10),least=(5,7))
 tube('hosetop','rubber',[(330,-2220,676),(330,-2140,706),(250,-2060,730),(120,-2040,700),(60,-1990,664)],24,n=10,k=20);tube('hoselow','rubber',[(-350,-2230,380),(-330,-2130,370),(-180,-2060,420),(-60,-2020,560)],24,n=8,k=18)
 # tanks, battery, brakes, boxes
 box('expansion','tankwhite',(110,-2150,640),250,120,120,26,n=4,edge=12,x=(1,.16,0),y=(-.16,1,0));disc('expcap','capyellow',(70,-2156,760),[(26,0),(26,16),(0,18)],(0,0,1),16,dens=1.5)
 box('battery','battery',(480,-2130,560),176,250,180,8,edge=3,topkind='batterytop')
 for j,(y,k) in enumerate(((-2200,'cablered'),(-2060,'cableblack'))):box(f'post{j}',k,(500,y,740),34,40,22,8,upto=2);tube(f'battcable{j}',k,[(490,y,752),(420,y+30,760),(360,-1990+60*j,700),(300,-1960+80*j,560)],8,n=6,k=14)
 box('washer','tankwhite',(640,-1880,560),110,210,170,24,n=3,edge=10);disc('washcap','capblue',(650,-1920,730),[(28,0),(28,14),(0,18)],(0,0,1),16)
 box('computer','aluminium',(610,-1260,720),190,240,44,8,edge=4,x=(.94,.0,-.34),y=(0,1,0));box('fusebox','plastic',(-600,-1300,720),170,260,70,14,edge=6,n=3)
 disc('booster','enginepaint',(430,-960,700),[(0,-20),(128,-20),(132,0),(132,36),(120,62),(96,96),(52,120),(0,122)],(0,-1,0),32,tol=1.3)
 tube('master','aluminium',[(430,-1070,700),(430,-1250,700)],25,n=10,k=3);box('brakefluid','fluid',(430,-1170,722),64,130,54,14,n=3,edge=5);disc('brakecap','plastic',(430,-1190,776),[(24,0),(24,16),(0,18)],(0,0,1),12)
 disc('accumulator','aluminium',(-520,-1020,560),[(0,0),(44,0),(46,8),(46,180),(36,196),(0,200)],(0,0,1),16);tube('acline','aluminium',[(-520,-1030,750),(-480,-1150,780),(-420,-1500,770),(-440,-1800,740),(-300,-2160,700)],10,n=6,k=24)
 for j,p in enumerate(([(-560,-1260,790),(-420,-1120,840),(-160,-1100,850),(100,-1110,846),(330,-1080,850),(560,-1140,790)],[(560,-1340,770),(420,-1420,790),(250,-1430,770)],[(-560,-1420,770),(-380,-1500,790),(-240,-1450,760)],[(420,-1240,760),(300,-1160,790),(120,-1240,800),(60,-1330,820)])):tube(f'loom{j}','loom',p,(17,13,12,11)[j],n=6,k=18,ribs=(16,.12) if j<1 else None,upto=2)
 for s,n in((1,0),(-1,1)):tube(f'gasstrut{n}','shock',[(s*700,-960,880),(s*660,-1500,878)],8,n=6,k=2)
 # inside of the hood: pressed frame below the outer skin
 yy=np.linspace(-2330,-960,18);u=np.linspace(5,7,13);h=skin(yy[:,None],u[None]);x=np.concatenate([h,mir(h[:,::-1][:,1:],-1)],1);x[...,0]*=.965;x[...,2]-=26;X,Y=x[...,0],x[...,1];rib=lambda d,w:np.clip(1.4-np.abs(d)/w,0,1);r=np.maximum.reduce([rib(Y+2200,70),rib(Y+1060,60),rib(np.abs(X)-600,50),rib(np.abs(X)-.42*(Y+2300)*.6-60,46),rib(Y+1650,44)*(np.abs(X)<620)]);x[...,2]-=16*r-6
 with part('hoodinner',face=(0,0,-1)):sheet('i','baypaint',x,'Mech',1.4,'u',.8,(4,5))
 with part('hoodlatch'):box('hoodlatch_','castiron',(0,-2330,700),70,30,30,4) if 0 else tube('hooklatch','castiron',[(0,-2380,750),(0,-2384,716),(0,-2360,706)],6,n=5,k=6) if 0 else poly('k','castiron',[(-24,-2392,744),(24,-2392,744),(24,-2392,712),(-24,-2392,712)],[(0,0),(48,0),(48,32),(0,32)],mat='Mech')
# ---------------------------------------------------------------- trunk
def trunk():
 lo=[(-600,1400,560),(600,1400,560),(600,1868,560),(606,1890,320),(790,1960,320),(800,2330,320),(690,2490,320),(-690,2490,320),(-800,2330,320),(-790,1960,320),(-606,1890,320),(-600,1868,560)]
 ly=lambda y:(float(TOPX(y))-16,y,float(TOPZ(y))-24)
 hi=[(-640,1420,930),(640,1420,930),(ly(1730)),(ly(1800)),(ly(2050)),(ly(2330)),(690,2562,694),(-690,2562,694)]+[(-a,b,c) for a,b,c in(ly(2330),ly(2050),ly(1800),ly(1730))]
 def loop(Q,k=6):Q=np.array(Q,float);return np.concatenate([Q[i]+(Q[(i+1)%len(Q)]-Q[i])*np.linspace(0,1,k+1)[:-1,None] for i in range(len(Q))]+[Q[:1]])
 a,b=loop(lo),loop(hi);c=np.array([0,0,1.]);mid=lambda t,o:(a*(1-t)+b*t)*[1+o,1,1];R=np.array([a,a+(b-a)*[.02,.02,.06],mid(.35,.03),mid(.7,.03),b-[0,0,14],b])
 with part('trunkliner'):sheet('l','carpet',R,'Mech',1.6,'u',.9,(4,12),split=[24,42])
 with part('trunkshelf',face=(0,0,1)):sheet('s','carpet',np.array([[(x,y,z) for x in np.linspace(-1,1,5)*w] for y,z,w in((1400,561,600),(1866,561,600),(1890,322,606))],float),'Mech',1,'u',.9,(3,2))
 with part('trunkfloor',face=(0,0,1)):q=np.array([(-606,1890),(606,1890),(790,1960),(800,2330),(690,2490),(-690,2490),(-800,2330),(-790,1960)],float);poly('f','carpet',np.concatenate([q,np.full((8,1),321.)],1),q,mat='Mech')
 with part('trunkroof',face=(0,0,-1)):sheet('r','underbody',np.array([[(x,1400,931),(x,1720,958),(x,1790,1066)] for x in np.linspace(-700,700,5)],float),'Mech',1,'v',.8,(2,3))
 # lip and rubber seal round the opening
 g=loop([(-ly(1800)[0],1800,ly(1800)[2]),(0,1812,1064),(ly(1800))]+[ly(2050),ly(2330),ly(2470),(706,2540,712),(690,2566,690),(-690,2566,690),(-706,2540,712)]+[(-a_,b_,c_) for a_,b_,c_ in(ly(2470),ly(2330),ly(2050))],5)
 with part('trunkseal'):along('s','rubber',ring(15,20,5,2),g,(0,.1,1),False,mat='Mech',tol=2,dens=.9,least=(12,4))
 # moulded police trunk pack: open bin in front, two loose lids behind
 f=Fr((0,2195,330),(1,0,0),(0,1,0));L=ring(1120,560,26,4)
 M=globals();o_=M['M0'];M['M0']='Mech'
 with part('bin'):
  I=inset(L,16);R=[(L,0),(L,214),(inset(L,-12),220),(inset(L,-12),228),(inset(L,2),232),(I,228),(inset(L,30),8)];_,c_=sheet('w','abs',np.array([f(l[:,0],l[:,1],z) for l,z in R]),'Mech',1,'u',.9,(6,8),even=True);k=c_[:-1];poly('floor','absfloor',f(R[-1][0][k,0],R[-1][0][k,1],8),R[-1][0][k],mat='Mech')
 M['M0']=o_
 box('binwall','abs',(0,2210,338),1070,16,206,3)
 for j,(x,w) in enumerate(((-312,440),(214,600))):
  with part(f'binlid{j}'):plate('p','abs',ring(w,262,20,3),12.,Fr((x,2348,540-j*4),(1,0,0),(0,1,0)).at(turn=(-1.2,.5)[j]),b=3,mat='Mech')
 for j in range(5):box(f'binrib{j}','abs',(-430+j*215,1932,338),26,18,190,4,top=.8,upto=1,low=False)
 with part('binlabel'):plate('p','trunklabel',ring(150,96,4,2),1.,Fr((-400,1939,500),(1,0,0),(0,.1,1)),mat='Mech',dens=2)
 # spare wheel lying on the shelf, on edge of the bin like the photographed one
 a=radians(9);f=Fr((60,1700,672),(1,0,0),(0,cos(a),-sin(a)))
 WHEELPARTS('S',f)
 # police kit
 disc('extinguisher','red',(-520,1960,372),[(0,0),(44,0),(50,8),(50,300),(38,334),(16,346),(16,366),(0,366)],(.02,.99,.12),20);box('extvalve','plastic',(-512,2322,420),34,54,40,6);tube('exthose','rubber',[(-512,2320,440),(-470,2300,452),(-450,2200,420),(-456,2060,398)],8,n=6,k=14)
 with part('extlabel',2):t=np.linspace(-1.1,1.1,7);x=-519+0*t;sheet('l','extlabel',np.array([np.stack([-519.+51*np.sin(t),0*t+y,378+(y-1960)*.12+51*np.cos(t)],1) for y in(2050,2190)]),'Mech',1,'u',2.,(2,4))
 box('firstaid','firstaid',(330,2045,338),300,190,104,14,n=3,edge=6,topkind='firstaidtop');tube('aidgrip','plastic',[(270,1949,392),(276,1930,398),(384,1930,398),(390,1949,392)],6,n=6,k=10,upto=1)
 box('flares','cardboard',(-60,2030,338),230,150,84,3,topkind='cardboardtop')
 for j,(x,z) in enumerate(((-520,752),(-300,742))):box(f'transceiver{j}','barmetal' if 0 else 'aluminium',(x,1470,z-60),180,210,58,5,edge=3,topkind='radiotop');tube(f'trxcable{j}','cableblack',[(x,1576,z-30),(x+20,1650,z-60),(x+90,1700,z-170)],8,n=6,k=10)
 for s,n in((1,0),(-1,1)):tube(f'lidarm{n}','frame',[(s*560,1500,900),(s*566,1600,934),(s*570,1700,950),(s*580,1780,980),(s*584,1830,1044),(s*584,1960,1052)],13,n=8,k=24)
 # inside of the lid
 yy=np.linspace(1800,2470,14);u=np.linspace(5.08,7,13);h=skin(yy[:,None],u[None]);x=np.concatenate([h,mir(h[:,::-1][:,1:],-1)],1);x[...,0]*=.95;x[...,2]-=30;X,Y=x[...,0],x[...,1];rib=lambda d,w:np.clip(1.4-np.abs(d)/w,0,1);r=np.maximum.reduce([rib(Y-1850,50),rib(Y-2430,46),rib(np.abs(X)-640,50),rib(np.abs(X)-.5*(Y-1800)-40,44)]);x[...,2]-=14*r-5
 q=LID['Q'];v=np.linspace(0,1,8)[:,None,None];e=x[-1];w=[]
 for t in np.linspace(0,1,8)[1:]:z=e[:,2]*(1-t)+696*t;X_=e[:,0]*(1-t)+e[:,0]*(620/ max(1,np.abs(e[:,0]).max()))*t;w.append(np.stack([X_,LY(X_,z)-34+8*sin(pi*t),z],1))
 x=np.concatenate([x,np.array(w)])
 with part('lidinner',face=(0,-.3,-1)):sheet('i','lidinside',x,'Mech',1.4,'u',.8,(5,5))
 box('lidlatch','castiron',(0,2590,690),70,30,46,5)
def WHEELPARTS(i,f):
 "Tire and rim of the shared wheel lying in the frame f (the spare)."
 with part(f'tyre{i}'),on('Wheel'):turn('t','tyre',TYRE,f,48,tol=.75 if lod else 1.1)
 rimshape(i,f)
# ---------------------------------------------------------------- door openings
def jambs():
 for s,n in((1,0),(-1,1)):
  # opening for both doors: roof side, screen pillar, front edge, sill, rear edge
  up=chain([FO[0],FO[1]+RO[1][1:],RO[2]],(18,26,18));fr=[(float(ph(CUTF(z),0)),pz(z)) for z in np.linspace(900,300,14)];re=[(float(ph(CUTR(z),0)),pz(z)) for z in np.linspace(300,900,14)]
  U=G(up,0,1);F_=np.stack([side(CUTF(z),z) for z in np.linspace(920,284,16)]);R_=np.stack([side(CUTR(z),z) for z in np.linspace(284,930,18)]);B=np.stack([side(y,284.) for y in np.linspace(F_[-1][1],R_[0][1],14)[1:-1]])
  l=np.concatenate([U[::-1][::-1],R_[::-1],B[::-1],F_[::-1],U[:1]]);l=l.reshape(-1,3);l=path(l,150,False);l[-1]=l[0]
  cy,cz=np.array([250.,760.]);d=l[:,1:]-[cy,cz];t=np.gradient(l,axis=0);nn=np.stack([t[:,2],-t[:,1]],1);nn/=np.maximum(np.linalg.norm(nn,axis=1)[:,None],1e-6);nn*=np.sign((nn*(-d)).sum(1))[:,None]
  def at(off,inn):q=l.copy();q[:,0]-=off;q[:,1:]+=nn*inn;return q*[s,1,1]
  with part(f'jamb{n}'):sheet('j','jamb',np.array([at(8,-6),at(52,-4),at(56,10),at(118,14)]),'Cabin',1.4,'u',.8,(3,14),even=True);
  with part(f'doorseal{n}'):along('s','rubber',ring(14,16,5,2),at(60,16),(s,0,0),False,mat='Cabin',tol=2,least=(12,4),dens=.8)
  # post between the doors
  z=np.linspace(284,1385,14);yc=np.interp(z,[284,900,1385],[372,330,388]);xo=np.array([float(side(CUTM(a),a)[0]) if a<930 else float(XG(a)) for a in z])-66
  P=[]
  for a,b in((-46,0),(-46,-54),(46,-54),(46,0),(-46,0)):P.append(np.stack([s*(xo+b),yc+a*np.interp(z,[284,900,1385],[1.3,1,.62]),z],1))
  with part(f'postB{n}'):sheet('p','jamb',np.array(P).transpose(1,0,2),'Cabin',1,'v',.8,(3,5),cols=(0,1,2,3,4))
  P=np.array(P[1:3]);P[:,:,0]-=s*3;P=np.stack([P[0]+[s*16,0,0],P[0],P[0]*.72+P[1]*.28-[s*7,0,0],P[0]*.28+P[1]*.72-[s*7,0,0],P[1],P[1]+[s*16,0,0]]).transpose(1,0,2)
  with part(f'posttrim{n}',face=(-s,0,0)):sheet('p','trimgrey',P,'Cabin',1,'v',1,(3,5))
ph=lambda y,_=0:(np.asarray(y,float)+WB/2)/3.0233+493
pz=lambda z:0.
def model():
 lower_body(1,0);lower_body(-1,1);centre();bumpers()
 for s,n in((1,0),(-1,1)):frames(s,n)
 upper();nose();tail()
 for i,(x,y,s) in enumerate(((803,FW,1),(-803,FW,-1),(805,RW,1),(-805,RW,-1))):wheel(i,x,y,s)
 outfit();gear();under();engine();trunk();jambs()

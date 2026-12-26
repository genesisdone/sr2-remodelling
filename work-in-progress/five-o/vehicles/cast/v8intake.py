"""python cast/v8intake.py [step] [--save] : moulded black intake manifold of the 4.6 V8, one body, after five close-ups of a new one (idmsvcs.com PICT0852, 0876, 0899, 0893, 0895).
Places are not judged by eye: the cameras of three of those photos were solved together (scale: published 100 mm between cylinders), every bush, sleeve, well and pipe edge below was then worked out from two or three photos at once, true to about 1.5 mm.
Own axes while shaping: x driver's left, y back from the middle of the manifold, z up from the tops of the coil towers. In the engine: y - 239.5, z + 308, foot on the heads at z -34 (274)."""
import sys,json;sys.stdout.reconfigure(line_buffering=True);sys.path.insert(0,'.')
from castlib import *
from scipy.interpolate import CubicSpline,RBFInterpolator
from scipy.spatial import ConvexHull
FOOT,DY,DZ=-34.,-239.5,308.
TOWER=[(s*188.4,s*2.75+(j-1.5)*100) for s in(1,-1) for j in range(4)]
WELL=[(s*175.5,y+s*30.3) for s,y in((1 if x>0 else -1,y) for x,y in TOWER)]
SLEEVE=[(156.3,-94.6),(156.3,6.6),(156.8,104.7),(156.8,234.1),(-156.7,-107.),(-156.7,-7.),(-156.7,93.9),(-159.9,219.7)]
RAILPOST=[(149.1,131.5,47.6),(148.5,-159.9,48.5),(-149.7,-131.8,48.6),(-149.4,158.8,48.5)] # brass bushes the fuel rails are screwed on
BUSH=RAILPOST+[(120.5,126.8,65.6),(-121.1,-66.5,66.5)]+[(sx*54.5,30+sy*50.4,66.) for sx in(-1,1) for sy in(-1,1)]
MOUTH=(0.,30.)
PIPES={int(k):v for k,v in json.load(open('cast/data/manifold_pipes.json')).items()}
F0=Fr3((0,0,0),(1,0,0),(0,1,0))
def circ(x,y,r,n=24):t=np.linspace(0,2*np.pi,n,endpoint=False);return np.c_[x+r*np.cos(t),y+r*np.sin(t)]
def hull(*C):P=np.concatenate([circ(*c) if len(c)==3 else np.array([c],float) for c in C]);return P[ConvexHull(P).vertices]
def rrect(cx,cy,a,b,r,n=8):
 o=[]
 for sx,sy,t0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):t=np.radians(np.linspace(t0,t0+90,n));o.append(np.c_[cx+sx*(a-r)+r*np.cos(t),cy+sy*(b-r)+r*np.sin(t)])
 return np.concatenate(o)
def web(a,b,lo,w=1.1,e=.5):
 "Thin upright rib from a to b, its top edge running from one height to the other, down to lo."
 a,b=A(*a),A(*b);d=unit(A(*(b-a)[:2],0));L=np.hypot(*(b-a)[:2]);n=A(-d[1],d[0],0);m=(b[2]-a[2])/L
 def f(P):
  u=lin(P,d,a);v=np.abs(lin(P,n,a))-w;z=P[2];t=(z-(a[2]+m*np.clip(u,0,L)))/np.sqrt(1+m*m);h=np.maximum(np.maximum(t,lo-z),np.maximum(-u,u-L));return capt(v,h,e)
 return f,bbp([(a[0],a[1],lo),(b[0],b[1],lo),a,b],w)
ANC=[(-80,-143,45),(0,-143,46),(52,-141,45),(-100,-143,40),(-115,-151,32),(-131,-172,15),(-150,-188,-5),(85,-138,30),(109,-130,11),
 (0,206,28),(60,206,28),(-60,206,28),(105,206,18),(130,205,3),(-95,190,20)]+[(s*x,30+d,z) for s in(1,-1) for d in(-22,0,22) for x,z in((45,25),(75,20),(98,14),(115,7),(135,-2),(152,-12))]+[(x,y,z) for y in(-105,-69,-34,94,128,163) for x,z in((0,37),(-50,36),(50,36),(75,30),(-75,30),(95,20),(-95,20),(115,8),(-115,8),(135,-2),(-135,-2),(152,-12),(-152,-12))]
_h=RBFInterpolator(np.array(ANC,float)[:,:2],np.array(ANC,float)[:,2],kernel='thin_plate_spline',smoothing=60)
_gx,_gy=np.arange(-200,201,4.),np.arange(-230,251,4.);_g=np.stack(np.meshgrid(_gx,_gy,indexing='ij'),-1);HT=np.clip(_h(_g.reshape(-1,2)).reshape(_g.shape[:2]),-13,46);HS=np.sqrt(1+sum(g**2 for g in np.gradient(HT,4.)))
def hgt(x,y,T=HT):return map_coordinates(T,[(np.asarray(x,float)+200)/4,(np.asarray(y,float)+230)/4],order=1,mode='nearest')
def sheet(Q,t,e=1.4):
 "The curved wall the two shells of the manifold are welded along: outline Q from above, t thick, its top on the height field."
 Q=np.asarray(Q,float)
 def f(P):
  X,Y=np.broadcast_arrays(P[0],P[1]);x,y=X[:,:,0],Y[:,:,0];h=hgt(x,y)[:,:,None];s=hgt(x,y,HS)[:,:,None];return capt(poly2(P[0],P[1],Q),(np.abs(P[2]-h+t/2)-t/2)/s,e)
 return f,(A(Q[:,0].min(),Q[:,1].min(),-22-t),A(Q[:,0].max(),Q[:,1].max(),48))
def run(k,n=46):
 *P,r=PIPES[k];P=np.array(P,float);t=np.r_[0,np.linalg.norm(np.diff(P,axis=0),axis=1).cumsum()];return CubicSpline(t,P)(np.linspace(0,t[-1],n))
def spline(P,n):P=np.array(P,float);t=np.r_[0,np.linalg.norm(np.diff(P,axis=0),axis=1).cumsum()];return CubicSpline(t,P)(np.linspace(0,t[-1],n))
def manifold(h=1.):
 C=Cast((-214,-262,-100),(214,262,72),h);cyl_=lambda x,y,z0,z1,r,e=1.,r2=None:cyl((x,y,z0),(x,y,z1),r,e,r2)
 # chamber under the pipes: narrow beside the two windows, a nose at each end
 for c,q in(((0,-52,-22),(72,62,38)),((0,112,-22),(72,56,38)),((0,30,-20),(43,60,40))):C.add(box(c,q,9),8)
 C.add(prism([(-44,-163),(76,-152),(97,-128),(94,-100),(-52,-100)],F0,-86,-34,9,8),12);C.add(prism([(46,150),(44,209),(-15,213),(-66,199),(-78,186),(-60,150)],F0,-90,-34,9,8),12)
 # wall between the pipes
 C.add(sheet([(-56,-143),(56,-142),(84,-139),(104,-131),(112,-112),(152,-104),(152,192),(112,206),(-86,206),(-104,190),(-112,172),(-152,150),(-152,-190),(-122,-162),(-104,-147)],7.),4)
 for s,W in((1,rrect(72,30,26,20,7)),(-1,rrect(-72,30,26,20,7))):
  C.add(sheet(rrect(s*72,30,28.6,22.6,9),9.),1);z=0
 # feet: flange 21 mm thick, a lobe for every port, wells for the injectors, skirts down to the head
 for s in(1,-1):
  T=[t for t in TOWER if t[0]*s>0];W=[w for w in WELL if w[0]*s>0];S=[q for q in SLEEVE if q[0]*s>0]
  C.add(prism([(s*118,T[0][1]-22),(s*150,T[0][1]-22),(s*150,T[3][1]+22),(s*118,T[3][1]+22)],F0,FOOT,-13,1.6,3),0)
  for (tx,ty),(wx,wy) in zip(T,W):
   C.add(prism(hull((wx,wy,15.2),(tx,ty,5.6),(s*152,ty+s*14,26.5)),F0,FOOT,-13,1.4),1.2)
   C.add(cyl_(s*151,ty+s*14,FOOT+2,-5,26.,1.),1.5);C.add(prism(hull((s*151,ty+s*14,25.4),(s*124,ty+s*4,20),(s*124,ty+s*22,16)),F0,FOOT+4,-5.6,1.2),2)
   C.add(cyl_(wx,wy,FOOT,-12.6,13.6,1.),.8)
  for wx,wy in W:
   n=[q for q in S if abs(q[1]-wy-s*23.6)<8]
   for q in n:C.add(prism(hull((wx,wy,14.4),(q[0],q[1],9.6),(s*132,q[1]+s*4,12)),F0,FOOT,-13,1.4),1.2)
 C.add(prism(hull((156.8,234.1,12.),(128,222),(118,196),(150,188),(178,193)),F0,FOOT,-13,1.6),2) # ear at the back, driver side
 C.add(prism(hull((-159.9,219.7,12.),(-112,181,4),(-112,212,4),(-150,231,4),(-166,192,6)),F0,FOOT,-13,1.8),2) # block of the heater hose
 for x,y in SLEEVE:C.add(cyl_(x,y,FOOT,-11.4,8.9,.8),1.2)
 # pads in front that the water crossover is bolted on
 for q in(((-156.7,-235.3,12.4),(-168,-212,4),(-143,-212,4)),((-186.5,-211.4,6.4),(-166,-205,9),(-172,-186,9)),((-115.9,-229,7),(-140,-220,6),(-124,-206,9)),((-157,-205,12),(-124,-202,12),(-168,-184,10),(-134,-180,10)),((126.3,-206.3,33.8),(150,-172,9),(112,-166,9)),((161.7,-217.2,10),(140,-206,14)),((88.2,-197.9,9.8),(110,-203,14))):C.add(prism(hull(*q),F0,FOOT,-14.6,1.2),3)
 # eight pipes
 for k in PIPES:
  P=run(k);u=np.linspace(0,1,len(P));r=16.2+3.2*np.clip(1-u/.16,0,1);C.add(pipe(P,r),5.5)
 # towers of the coils: small post, thin wall along the outer edge to the well
 for (x,y),(wx,wy) in zip(TOWER,WELL):
  s=np.sign(x);C.add(cyl_(x,y,FOOT+5,0,5.3,.6,4.9),1.);C.add(web((x+s*3.4,y,-.4),(wx+s*13.4,wy-s*6,-9.5),FOOT+6,1.1),1.);C.add(box((x-s*4,y-s*2.4,-10),(4,1.1,9.4),.5),.8)
 # posts with brass bushes and the webs that hold them
 for i,(x,y,z) in enumerate(BUSH[:6]):C.add(cyl_(x,y,-9,z,9.8,.7,8.2),3)
 for i,(x,y,z) in enumerate(BUSH[6:]):C.add(cyl_(x,y,30,z,9.4,.7,8.7),2.5)
 for a,b,lo in(((-149.7,-131.8,46),(-121.1,-66.5,60),4),((-121.1,-66.5,62),(-68.9,-88.5,39),4),((-121.1,-66.5,60),(-111,-46,20),4),((-149.7,-131.8,44),(-136,-139,38),20),
  ((-149.4,158.8,45),(-151,130,4),-4),((-149.4,158.8,45),(-136.5,147.4,36.4),4),((-149.4,158.8,30),(-150,178,-6),-12),
  ((149.1,131.5,45),(139.7,97.2,42),4),((149.1,131.5,44),(120.5,126.8,60),2),((120.5,126.8,60),(108.5,149.4,34),2),((149.1,131.5,40),(150,156,2),-4),
  ((148.5,-159.9,46),(119.5,-116.4,37),2),((148.5,-159.9,46),(141,-146,43),10)):C.add(web(a,b,lo),1.6)
 # two long ribs over the pipes
 for x in(-56.4,54.4):
  C.add(web((x,82,56.5),(x,196,49.5),30,1.3),1.5);C.add(web((x,-20,56.5),(x,-57,53),30,1.3),1.5);C.add(web((x,-67 if x<0 else -93,52.5),(x,-138.5,48),34,1.3),1.5)
 # two plain posts
 for x,y,z,W in((-23.1,162.9,63.5,(((-23.1,162.9,61),(-22.7,119.2,51),30),((-23.1,162.9,61),(4.9,167.7,45),30),((-23.1,162.9,60),(-44,170,42),30),((-23.1,162.9,61),(-23.4,186,53),30))),(-109.1,121.3,49.2,(((-109.1,121.3,46),(-94.3,107.1,20),2),((-109.1,121.3,44),(-116,134,34),4)))):
  C.add(cyl_(x,y,8 if z<60 else 34,z,6.4,.5,5.4),2);[C.add(web(*w),1.4) for w in W]
 # mouth: oval ring, four posts tied to it by two ribs each, two small tubes in the corners
 mx,my=MOUTH;C.add(prism(rrect(mx,my,46.4,37.4,27),F0,6,66,.7),2.5)
 for sx in(-1,1):
  for sy in(-1,1):
   p=(sx*54.5,my+sy*50.4);C.add(web((*p,65.6),(sx*24,my+sy*36.4,65.6),46,1.25),1.4);C.add(web((*p,65.6),(sx*45.6,my+sy*9,65.6),46,1.25),1.4)
   if sx*sy>0:q=(sx*40.4,my+sy*34.6);C.add(cyl_(*q,40,63.6,4.,.5),1.2);C.add(web((*p,62),(*q,62),46,1.1),1);C.cut(cyl_(*q,44,70,2.1,.2),.3)
 # hose neck
 a,b=A(-145.6,192.5,-13),A(-144.7,187.7,41);d=unit(b-a);C.add(cyl(a-d*4,a+d*16,13.4,1.),2.5);C.add(cyl(a,b,9.3,.7),1.);C.add(cyl(b-d*7,b-d*3,10.2,1.6),.8);C.cut(cyl(b-d*46,b+d*4,7.2,.4),.5)
 # tabs at the back, clip in front
 for x,y,z,l in((-40.7,211,29,9),(100,206,-9,9),(-78,220,-6,12)):
  C.add(prism(hull((x,y,7.4),(x*.96-7,y-l-16),(x*.96+7,y-l-16)),F0,z-4,z,.6),1.2);C.add(box((x*.95,y-l-14,z-6),(5,8,7),1),3);C.cut(cyl_(x,y,z-9,z+5,3.5,.2),.3)
 C.add(box((-17.1,-144.4,35),(6.5,3.4,4.4),.8),1.);C.cut(box((-17.1,-144.8,36),(4.2,1.6,5),.4),.3)
 # -- taken out
 C.cut(prism(rrect(mx,my,38.8,29.8,21),F0,2,80,.5),1.)
 for s in(1,-1):C.cut(prism(rrect(s*72,30,25.6,19.6,7),F0,-75,40,.4),1.) # windows down to the valley
 for x,y,r in((108.5,-128,5),(125,-62,7),(-119,87,7),(-115,164,6.5),(-126,66,6)):C.cut(cyl_(x,y,-30,30,r,.4),1.4) # openings between the ends of the pipes and the feet
 for x,y in WELL:
  C.cut(cyl_(x,y,-22.6,-6,9.9,.3),.5) # what lies deeper is under the injector
 for x,y in TOWER:C.cut(cyl_(x,y,-12,4,2.9,.1),.2)
 for x,y in SLEEVE:C.cut(cyl_(x,y,-44,0,6.3,.1),.2)
 for x,y,z in BUSH:C.cut(cyl_(x,y,z-9,z+4,6.4,.1),.2)
 for (x,y) in TOWER: # thin gap between the port's lobe and the rim round it
  s=np.sign(x);t=np.radians(np.linspace(196,318,26) if s>0 else np.linspace(16,138,26));C.cut(pipe(np.c_[s*151+26.6*np.cos(t),y+s*14+26.6*np.sin(t),np.full(26,-7.)],1.),.3)
 for s in(1,-1): # the boss of the timing cover stands up beside the outermost bolts: the foot is hollow over it
  C.cut(box((s*169,s*221,FOOT),(10,8,11.5),1.),.6);C.cut(box((s*183,s*238,FOOT+4),(23,10,12),1.),.8);C.cut(box((s*175,s*238,FOOT),(23,10,9),1.),.8);C.cut(box((s*160,-s*235,FOOT),(24,8.5,10),1.),.8) # and over the web of the head's end
 C.cut(box((-116,172,FOOT-35),(14,46,35),.3),.4);C.cut(box((-160,-262,FOOT+22),(26,18.4,26),.6),.5) # the hose block lies on the head too; room for the timing cover
 C.cut(box((0,0,FOOT-30),(300,300,30),.4),.4) if 0 else [C.cut(box((s*154,0,FOOT-32.7),(62,300,35),.3),.4) for s in(1,-1)] # the feet are planed level, with room for the gasket
 return C
def beam(P,w,k,r):
 "Upright rounded bar along P: half widths w, half heights k, edges rounded with r."
 def f(Q):
  X,Y,Z=np.broadcast_arrays(*Q);x,y=X[:,:,0].ravel(),Y[:,:,0].ravel();best=np.full(x.shape,1e9);zc,hw,hk=(np.zeros(x.shape) for _ in range(3))
  for i in range(len(P)-1):
   a,b=P[i],P[i+1];d=(b-a)[:2];s=np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d),0,1);q=np.hypot(x-a[0]-s*d[0],y-a[1]-s*d[1]);m=q<best;best=np.where(m,q,best);zc,hw,hk=(np.where(m,g[i]+s*(g[i+1]-g[i]),o) for g,o in((P[:,2],zc),(w,hw),(k,hk)))
  S=X.shape[:2]+(1,);best,zc,hw,hk=(q.reshape(S) for q in(best,zc,hw,hk));u=best-(hw-r);v=np.abs(Z-zc)-(hk-r)
  if LEVEL.get() is not None:return np.maximum(np.maximum(u,v)-r,(u+v-.8*r)*.70711)                     # one flat across each edge
  return np.hypot(np.maximum(u,0),np.maximum(v,0))+np.minimum(np.maximum(u,v),0)-r
 return f,bbp(P,float(max(w.max(),k.max()))+1)
def crossover(h=1.):
 "Cast aluminium water pipe over the front of the manifold: tall cup of the thermostat with its two screw ears, threaded boss beside it, squared pipe deeper than wide, two posts, boss of the sensor, hollow foot with one screw ear and two tabs."
 C=Cast((-198,-254,-20),(176,-128,60),h);cyl_=lambda x,y,z0,z1,r,e=1.,r2=None:cyl((x,y,z0),(x,y,z1),r,e,r2);B=-14.4
 P=spline([(-151,-202,3),(-134,-201,3.5),(-118,-196,5),(-103,-183,8),(-88,-163,11.5),(-68,-151.5,13),(-40,-150.6,13),(0,-150.6,13),(45,-150.6,13),(66,-151,12),(82,-158.5,8),(97,-177,3),(108,-190,1)],40);u=np.linspace(0,1,40)
 k=np.interp(u,(0,.18,.34,.82,1),(6.5,7.5,13.5,13.5,8)) # half of what it is deeper than wide
 w=np.interp(u,(0,.2,.29,.8,1),(12.2,12,10.3,10.3,12));C.add(beam(P,w,k+8.6,8.),1.5);C.add(cap(A(-151,-202,4),A(-150,-202,4),11,11),4)
 for x,y in((-70.2,-154.6),(60.,-152.4)):C.add(cyl_(x,y,18,54.3,8.4,.7,7.5),3.4);C.cut(cyl_(x,y,38,60,3.4,.2),.2)
 for x,w in((-44,12),(33,9)):C.add(cap((x-w,-158.6,24),(x+w,-158.6,24),4,4),6) # swellings on the front face
 C.add(box((-2,-153,33.6),(46,7,2),1.2),4)
 # foot
 C.add(prism(hull((-157,-207,11),(-124,-204,10),(-157,-200,11),(-126,-196,9)),F0,B,16,5,6),4)
 C.add(prism(hull((-156.7,-235.3,11.4),(-168,-212,3),(-143,-212,3)),F0,B,-3.4,1.2),2);C.cut(cyl_(-156.7,-235.3,-30,4,4.6,.2),.5)
 C.add(prism(hull((-186.5,-211.4,5.4),(-166,-205,8)),F0,B,-1.4,1.6),3);C.add(prism(hull((-115.9,-229,6),(-140,-220,5),(-124,-206,8)),F0,B,-3,1.6),3)
 d=unit(A(-.10,-.05,1));o=A(-112,-200.7,23.7);C.add(cyl(o-d*26,o,11.4,.9),3.4);C.cut(cyl(o-d*18,o+d*3,7.9,.4),.5);C.cut(cyl(o-d*1.6,o+d*3,8.6,.3,10.),.2)
 # cup, ears, boss beside it, all planed at one height
 T=A(126.3,-206.3);C.add(cyl_(*T,B,26.2,31.4,1.,32.6),3)
 for x,y,q in((88.2,-197.9,8.6),(161.7,-217.2,8.8)):C.add(prism(hull((x,y,q),(*(T+unit(A(*T)-A(x,y))*-22),6)),F0,B,26.2,.9),4)
 C.add(prism(hull((90.4,-171.7,11.2),(112,-186,12)),F0,-6,26.2,.9),4);C.add(cyl_(152,-180,B,10,6,1.5),4)
 C.cut(cyl_(*T,13,40,27.6,.4),.3);C.cut(cyl_(*T,-6,40,23.5,.8),.5);C.add(cyl_(129.4,-222,-8,11,9.6,.8),1.);C.cut(cyl_(129.4,-222,-4,14,4.2,.2),.3);C.cut(box((134,-198,-6),(13,8,6.4),2.),.5)
 C.cut(cyl_(90.4,-171.7,6,40,7.6,.3),.4)
 for x,y in((88.2,-197.9),(161.7,-217.2)):C.cut(cyl_(x,y,-30,40,4.1,.2),.4)
 C.cut(box((10,-168.2,22),(74,10,17),.5),5.) # planed clear of the alternator's back
 C.cut(box((0,-190,B-20),(300,120,20),.3),.3);return C
def place(C):C.lo=C.lo+A(0,DY,DZ);return C
if __name__=='__main__':
 import time;t=time.time();w=[a for a in sys.argv[1:] if a[0]!='-'];n,h=w[0],float(w[1]) if len(w)>1 else 1.;C=place(globals()[n](h));print(n,round(time.time()-t,1),'s')
 if '--save' in sys.argv:save('v8'+n,C,*dict(manifold=((7000,3620,1450,440),(.25,.8,2.2,4.5)),crossover=((1880,800,420,150),(.2,.7,2.,4.5)))[n],small=60.)
 else:V,F=C.mesh();np.savez(f'@SHEETS@/_{n}.npz',V0=V,F0=F);print(len(F),'raw',round(time.time()-t,1),'s')

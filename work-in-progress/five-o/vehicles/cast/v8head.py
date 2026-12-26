"""python cast/v8head.py [step] [--save] : cylinder head of the 4.6 V8 with two valves (casting F5AE-6090). One casting for both sides, turned round on the other bank, as longblock_top.png shows.
Axes of the part: b outward across the bank (exhaust side positive), y along the engine as it lies on the driver's side, c up from the gasket. Shape off longblock_left (exhaust side), _rear (both ends) and _top (intake face)."""
import sys;sys.path.insert(0,'.')
from castlib import *
R2=2**-.5;DECK=227.;YM=-239.5;Y0,Y1=YM-246,YM+246;TOP=134.
L=lambda x,y,z:A((x-z)*R2,y,(x+z)*R2-DECK) # engine axes -> part
LD=lambda x,y,z:A((x-z)*R2,y,(x+z)*R2)
BC=Fr3((0,0,0),(1,0,0),(0,0,1)) # plane b, c; w = -y
CAM=A(1200,-276,89)
def ray(x,y):x,y=60+x/1.5,120+y/1.5;return L(*CAM),LD(-1635,x-567,-(y-483)) # pixel of the enlarged crop of longblock_left.png
def on(C,x,y):o,d=ray(x,y);return C.hit(o+unit(d)*700,d)
def at(x,y,b=88.):o,d=ray(x,y);return o+d*((b-o[0])/d[0])
def end(x,y,k): # pixel of longblock_rear.png -> b, c; k=0 driver's rear end, 1 the other head's
 X=((569-x) if not k else (x-569))/1.611+(3.7 if not k else -3.7);Z=74.4+(483-y)/1.611;return A((X-Z)*R2*.978,(X+Z)*R2*.978*(1. if not k else 1.02)-DECK)
def top(x,y,z=274.): # pixel of longblock_top.png on the height z
 s=1.533*(1067/(1067+274-z));return A((567-x)/s,-277.4+(y-483)/s,z)
def head(h=2.):
 C=Cast((-146,Y0-4,-6),(134,Y1+4,142),h)
 body=[(-80,0),(76,0),(74,48),(79,66),(92,84),(94,122),(-58,122),(-59.4,101),(-112,48),(-98,30),(-84,24)]
 C.add(prism(body,BC,-(Y1),-(Y0),2,5),0)
 C.add(prism([(-77,TOP-9),(104,TOP-9),(104,TOP),(-77,TOP)],BC,-Y1,-Y0,1.2,2),9) # rail of the cam cover
 for y in np.arange(Y0+60,Y1-20,100):C.add(cyl((100,y,TOP-15),(100,y,TOP),9,2),5)
 # both ends: wide frame round a hollow
 for k,(q,w) in enumerate((([(250,75),(22,293),(28,335),(140,440),(172,470),(385,262),(415,222),(385,196),(290,118)],0),([(893,78),(1108,298),(1092,340),(985,445),(955,462),(745,262),(728,222),(760,196),(845,120)],1))):
  Q=[end(*p,k) for p in q];a,b=(Y1-14,Y1) if k==0 else (Y0,Y0+14);C.add(prism(Q,BC,-b,-a,1.5,5),8)
  hole=[(240,112),(62,284),(205,424),(376,258),(343,226)] if k==0 else [(897,120),(1072,290),(928,424),(850,345),(764,258),(856,162)];a,b=(Y1-24,Y1+6) if k==0 else (Y0-6,Y0+24);C.cut(prism([end(*p,k) for p in hole],BC,-b,-a,3,8),4)
  yo,yi=(Y1,Y1-30) if k==0 else (Y0,Y0+30);P=lambda x,y,d=0.:(lambda e:A(e[0],yo+(yi-yo)/30*d,e[1]))(end(x,y,k));S=1.611
  def boss(x,y,r,hole_=0,d=.4,deep=16):
   C.add(cyl(P(x,y,29),P(x,y,d),r/S,1.2),4)
   if hole_:C.cut(cyl(P(x,y,deep),P(x,y,-3),hole_/S,.3),.6)
  if k==0:
   pts=[(262,295,46,0),(197,202,26,0),(222,229,19,0),(250,220,14,6),(322,297,15,6)];links=[((262,295),(322,297),9),((197,202),(222,229),14),((222,229),(250,220),12),((250,225),(262,262),10)];pad=[(140,350),(160,318),(207,324),(258,372),(213,424),(142,368)];pit=[(167,352),(203,340),(207,356),(187,378),(172,370)];ph_=[(171,335,6),(229,380,6),(195,388,9)]
   ears=[(270,100,19),(385,215,17),(48,317,21),(160,437,21)];lines=[((215,140),(255,185),5),((150,165),(175,190),6),((120,300),(190,235),8),((270,170),(300,140),5)]
  else:
   pts=[(888,310,46,0),(883,232,24,0),(940,206,25,0),(915,235,15,0),(891,370,15,6),(981,295,13,5)];links=[((888,310),(891,370),9),((883,232),(915,235),12),((915,235),(940,206),13)];pad=[(752,256),(836,184),(868,205),(866,238),(816,302)];pit=[(822,220),(846,218),(845,240),(826,262),(811,246)];ph_=[(850,219,7),(804,274,7),(795,244,9)]
   ears=[(870,100,20),(758,215,17),(1088,315,21),(975,430,21)];lines=[((981,300),(948,408),5),((900,150),(935,180),7),((960,240),(1010,250),8),((930,330),(960,400),4),((1010,200),(1040,235),6)]
  for (a,b),(c,d),w in links:C.add(cap(P(a,b,8),P(c,d,8),w/S),5)
  for (a,b),(c,d),w in lines:C.add(cap(P(a,b,24),P(c,d,24),w/S),5)
  for p in pts:boss(*p)
  a,b=(Y1-30,Y1-.4) if k==0 else (Y0+.4,Y0+30);C.add(prism([end(*p,k) for p in pad],BC,-b,-a,1.2,4),4);a,b=(Y1-14,Y1+6) if k==0 else (Y0-6,Y0+14);C.cut(prism([end(*p,k) for p in pit],BC,-b,-a,2,3),2)
  for x,y,r in ph_:C.cut(cyl(P(x,y,14),P(x,y,-3),r/S,.3),.6)
  x,y=pts[0][:2];C.cut(cyl(P(x,y,12),P(x,y,-3),19.3,.4),.8);PLUG.append((k,P(x,y,0)))
  for x,y,r in ears:C.add(cyl(P(x,y,13),P(x,y,0),r/S,1.2),5);C.cut(cyl(P(x,y,20),P(x,y,-3),4.2,.3),.6)
 # exhaust side: machined flange with four ports and three pockets
 F=Fr3((0,0,0),(0,1,0),(0,0,1)) # u=y, v=c, w=b
 fl=[(430,398),(440,378),(462,370),(485,382),(692,386),(708,369),(730,369),(748,382),(952,386),(970,368),(995,369),(1012,381),(1212,383),(1230,364),(1254,364),(1268,380),(1338,392),(1340,486),(1322,512),(1285,514),(1270,500),(1070,503),(1060,518),(1038,518),(1025,503),(952,503),(946,520),(916,518),(910,500),(818,503),(808,518),(784,518),(770,501),(566,504),(556,520),(532,519),(520,503),(432,480)]
 C.add(prism([(p[1],p[2]) for p in(at(*q) for q in fl)],F,70,88,.8,1.5),3)
 for x0,x1,y0,y1 in((582,684,408,486),(838,940,406,484),(1093,1196,404,482)):
  q=[at(*p) for p in((x0,y0),(x1,y0),(x1,y1),(x0,y1))];C.cut(prism([(p[1],p[2]) for p in q],F,76,96,3,6),2.5)
 for x,y in((502,446),(760,446),(1016,444),(1271,442)):p=at(x,y);C.add(cap(p-A(18,0,-6),p-A(52,0,-26),24,26),10);C.cut(cap(p+A(8,0,0),p-A(26,0,-9),17.2,16.4),1);C.cut(cyl(p-A(3,0,0),p+A(6,0,0),17.4,.2),.4)
 for x,y in((455,388),(720,388),(982,386),(1242,384),(545,503),(797,503),(1050,501),(1299,498)):p=at(x,y);C.cut(cyl(p-A(16,0,0),p+A(4,0,0),4.2,.3),.6)
 # wall over it: cast bosses, the swelling over the ports, small lugs
 def wall(x,y,r,out,hole=0,back=16,e=1.6,k=5):
  p=on(C,x,y);C.add(cyl(p-A(back,0,0),p+A(out,0,0),r,e),k)
  if hole:C.cut(cyl(p-A(18,0,0),p+A(out+4,0,0),hole,.4),.8)
 S=[(x,y) for x,y in((850,372),(905,352),(962,336),(1010,318),(1050,312),(1092,330),(1140,348),(1200,362))];X=[on(C,*p) for p in S]
 C.add(pipe(np.array(X)-A(9,0,2),13),7)
 for q in([(500,372),(505,352),(560,360)],[(725,372),(790,352),(850,365)],[(600,372),(640,358),(690,366)]):
  X=[on(C,*p) for p in q]
  C.add(pipe(np.array(X)-A(6,0,0),9),6)
 wall(290,335,24,5,7);wall(490,319,21,5,6.);wall(755,316,21,4);wall(821,320,10.5,15,3.6,k=4);wall(1506,364,13,9,5);wall(1541,296,13,6)
 for x in(462,890,1310):p=on(C,x,275);C.add(cap(p-A(2,0,4),p-A(4,0,16),9,5),5)
 for a,b in(((200,330),(210,470)),((1420,300),(1440,470)),((215,480),(390,495))):X=on(C,*a),on(C,*b);None if X[0] is None or X[1] is None else C.add(cap(X[0]-A(4,0,0),X[1]-A(4,0,0),7),6)
 # intake face: level in the car, a flat plate with four ports (injector notch), plug wells, water and bolt holes
 G=Fr3(L(0,0,0),LD(1,0,0),LD(0,1,0)) # u = x, v = y, w = z of the engine
 pl=[(276,262),(292,236),(306,226),(304,206),(326,196),(352,206),(428,214),(446,232),(442,252),(424,262),(404,262),(398,300),(392,560),(386,812),(386,858),(352,890),(346,910),(328,920),(312,908),(312,890),(322,872),(300,838),(276,812)]
 C.add(prism([top(*p)[:2] for p in pl],G,252,274,1,3),6)
 P=lambda x,y,z=274.:L(*top(x,y)[:2],z)
 for y in(340,492,646,800):
  C.cut(cap(P(326,y,288),P(326,y,262),19.5),1);C.cut(cap(P(326,y,274),P(312,y+3,240),19.5,19),2);C.cut(cap(P(303,y+18,288),P(306,y+14,262),6.5),2);C.add(cap(P(330,y,246),P(300,y+4,222),25,24),8);C.cut(cap(P(326,y,288),P(318,y+1,246),19.5,19),1)
 for y in(282,432,585,740):C.cut(cyl(P(296,y,300),P(296,y,238),12.4,.4),1)
 for q,z in(([(336,253),(378,252),(382,264),(380,280),(338,278)],248),([(320,852),(368,850),(370,866),(344,878),(326,876)],250)):C.cut(prism([top(*p)[:2] for p in q],G,z,282,2,2),1)
 for x,y,r in((374,227,7.4),(322,211,3.2),(427,240,3.6),(364,311,3.),(329,399,3.2),(329,552,3.2),(329,702,3.2),(366,811,3.),(328,902,3.6)):C.cut(cyl(P(x,y,250),P(x,y,284),r,.3),.6)
 for y in(434,588,744):C.cut(box(P(345,y,274),(3.6,4.,3.),1,LD(1,0,0),LD(0,1,0)),.6)
 C.add(box(L(top(404,590)[0],top(404,590)[1],246),(9,11,14),2,LD(1,0,0),LD(0,1,0)),4) # cast lug on the valley side
 C.cut(box((46,-480,-12),(42,18,11.9),.3),.3);C.cut(box((-52,-239.5,-12),(24,262,11.7),.3),.3) # nothing hangs below the joint on the inner side
 return C
PLUG=[]
if __name__=='__main__':
 if '--save' in sys.argv:shot=lambda *a,**k:None # pictures only while shaping
 import time,pickle;h=float(sys.argv[1]) if len(sys.argv)>1 else 2.;t=time.time();C=head(h);V,F=C.mesh();print(len(F),'raw',round(time.time()-t,1),'s')
 W=np.stack([(V[:,0]+V[:,2]+DECK)*R2,V[:,1],(V[:,2]+DECK-V[:,0])*R2],1);O='@SHEETS@/';m=[(W,F,'#a9abad')];U=W.copy();U[:,0]*=-1;U[:,1]=2*YM-U[:,1];m2=[(W,F,'#a9abad'),(U,F,'#a9abad')]
 shot(m,O+'ch_l.png',CAM,CAM-A(1200,0,0),1635,(1138,966));shot(m2,O+'ch_b.png',(3.7,1022,74.4),(3.7,0,74.4),1635,(1138,966));shot(m2,O+'ch_t.png',(0,-277.4,1341),(0,-277.4,0),1635,(1138,966),up=(0,-1,0))
 pickle.dump(dict(plug=PLUG),open('cast/v8head.pkl','wb'))
 if '--save' in sys.argv:save('v8head',C,(5560,2700,1200,420),(.3,.9,2.2,4.5),small=160.)
 print(round(time.time()-t,1),'s')

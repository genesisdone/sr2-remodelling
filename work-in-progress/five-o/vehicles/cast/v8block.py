"""python cast/v8block.py [step] : iron block of the 4.6 V8 (casting XW7E-6015-AA). Shape off three square-on photos of the bare block (block_left, block_right, longblock_rear.png), sizes: deck height 227, bore 90.2, bores 100 apart (Ford's own table).
Places are read off a photo pixel by pixel: the camera of each photo is known, a line through the pixel is followed until it meets the body made so far."""
import sys;sys.path.insert(0,'.')
from castlib import *
RAIL=-81.;DECK=227.
def cylinder(s,j):return (-378. if s>0 else -400.)+j*100. # off the exhaust ports on the side photos; the two sides are one rod apart
class Photo:
 "block_left/right.png: straight from the side, 1.2 m off the crank, 1635 pixels per unit."
 def __init__(s,side):s.s=side;s.c=A(side*1200,-276 if side>0 else -273,89 if side>0 else 97);s.p=(419,53) if side>0 else (479,43)
 def ray(s,x,y):return A(-s.s*1635,(x-s.p[0])*s.s,-(y-s.p[1]))
 def on(s,C,x,y):return C.hit(s.c+unit(s.ray(x,y))*700,s.ray(x,y))
 def at(s,x,y,X):d=s.ray(x,y);return s.c+d*((s.s*X-s.c[0])/d[0])
REAR=lambda x,y:((575-x)/1.6,(602-y)/1.6) # longblock_rear.png, crank at 575,602
XZ=Fr3((0,0,0),(1,0,0),(0,0,1)) # w = -y
def bankframe(s,y=0.):r=2**-.5;return Fr3((0,y,0),(s*r,0,-r),(s*r,0,r)) # u = outward across the bank, v = along the bore
OUT=[(462,235),(688,235),(697,262),(845,395),(866,418),(897,470),(893,494),(868,512),(822,565),(801,605),(806,650),(832,692),(885,694),(901,708),(893,726),(780,729),(780,731),(383,731),(362,731),(275,735),(250,730),(246,700),(230,606),(211,592),(212,577),(230,566),(228,512),(224,482),(243,461),(262,460),(300,425),(452,262)]
def block(h=2.,parts=True):
 C=Cast((-236,-500,-92),(236,14,290),h)
 case=[(-130,RAIL),(130,RAIL),(134,-60),(138,-38),(145,10),(145,24),(118,62),(60,96),(0,104),(-60,96),(-118,62),(-145,24),(-145,10),(-138,-38),(-134,-60)]
 C.add(prism(case,XZ,12,484,3,8),0)
 for s in(1,-1):
  g=bankframe(s);J=[(-60,70),(-60,DECK),(79,DECK),(79,DECK-13),(60,DECK-30),(58,118),(40,90)];sg=1 if g.w[1]>0 else -1;y0,y1=(-484,-12) if s>0 else (-484,-12);C.add(prism(J,g,*sorted((y0*sg,y1*sg)),2,3),16)
  for j in range(4): # water jacket bulges round every cylinder
   y=cylinder(s,j);c=bankframe(s,y);C.add(cyl(c(0,96),c(0,DECK-6),65.5,5),9)
 for s in(1,-1): # valley side: walls of the cylinders and the slanting cast ribs over the floor
  for j in range(6):y=-400+j*62;X=[C.hit((s*x,y-s*x*.17,400),(0,0,-1)) for x in(2,26,55,84)];[C.add(cap(a-A(0,0,1),b-A(0,0,1),4.6,4.6 if i<2 else 2.5),4) for i,(a,b) in enumerate(zip(X,X[1:]))]
 C.add(cyl((0,-250,90),(0,-250,110),13,1.5),4);C.cut(cyl((0,-250,140),(0,-250,70),6.5,1),1)
 C.add(box((0,-40,130),(64,30,46),4),8).add(box((66,-46,150),(3.5,34,46),1.5),5).add(box((-66,-46,150),(3.5,34,46),1.5),5) # stepped tray at the rear end of the valley
 C.add(cyl((0,-88,96),(0,-88,122),24,3,20),10);C.cut(cyl((0,-88,140),(0,-88,80),13,1),1.5)
 # front of the valley: plate between the banks with the round housing of the water pump
 FR=lambda x,y:(-1.2+(x-569)/1.545,102.6-(y-483)/1.545);C.add(prism([FR(*p) for p in((425,300),(470,247),(512,245),(545,261),(590,266),(625,261),(650,245),(692,264),(707,300),(700,420),(470,420))],XZ,464,484,2,5),8)
 C.add(cyl((22,-484,170.6),(18,-436,162),66,9,54),16).add(cap((16,-440,148),(4,-392,104),44,26),18)
 for a,b in((-55,246),(55,246)):C.add(cyl((a,-491,b),(a,-458,b),11,1.),4);C.cut(cyl((a,-496,b),(a,-470,b),4.2,.3),.5) # the hooks of the alternator lie against these two
 for q in([(500,285),(540,285),(500,320),(462,330)],[(640,285),(668,285),(690,310),(672,318)]):C.cut(prism([FR(*p) for p in q],XZ,476,492,1,4),3)
 for x,z in((207.2,67.8),(148.9,9.5)): # the pump's two rear bolts
  d=A(2**-.5,0,-2**-.5);e=A(x,-477.4,z);C.add(cyl(e-d*34,e,9.8,1.),7);C.cut(cyl(e+d*.2,e+d*44,12.4,.4),.5);C.cut(cyl(e-d*16,e+d*4,3.6,.3),.5)
 for x,y in((587,282),(685,321),(505,376),(622,477)):a,b=FR(x,y);C.add(cyl((a,-484,b),(a,-456,b),10.5,1.),6);C.cut(cyl((a,-490,b),(a,-466,b),4.3,.3),.5)
 C.cut(cyl((22,-496,170.6),(22,-446,170.6),55.2,1.),1.2);C.cut(cyl((22,-450,170.6),(22,-428,170.6),38,6),4)
 C.cut(box((0,-534.2,50),(400,50,152),.4),.4);C.cut(cyl((22,-484.4,170.6),(22,-540,170.6),76,.4),.4) # planed joint for cover and pump
 for s_ in(1,-1):C.cut(prism([(-58,DECK+.2),(90,DECK+.2),(90,DECK+60),(-58,DECK+60)],bankframe(s_),-20,500,.3) if bankframe(s_).w[1]<0 else prism([(-58,DECK+.2),(90,DECK+.2),(90,DECK+60),(-58,DECK+60)],bankframe(s_),-500,20,.3),.3) # nothing of the block above the joint with the heads
 # rear face: broad flange for the gearbox, hollow between its rim and ribs
 Q=np.array([REAR(*p) for p in OUT]);C.add(prism(Q,XZ,0,16,1.5,4),5)
 hole=lambda x,y:REAR(x,y)
 IN=[(500,254),(646,254),(690,280),(838,412),(850,440),(862,470),(858,498),(812,555),(792,600),(795,655),(818,700),(770,714),(385,714),(272,718),(262,690),(246,605),(243,520),(262,480),(300,445),(455,280)]
 C.cut(prism([REAR(*p) for p in IN],XZ,-6,10.5,1,5),3)
 for a,b,w in(((505,256),(526,392),5),((645,256),(622,392),5),((573,250),(573,322),4),((437,318),(520,395),6),((408,352),(470,415),5),((330,462),(395,520),5.5),((296,482),(352,528),4.5),((245,532),(395,532),5),((742,350),(690,388),5.5),((770,545),(858,494),5.5),((765,505),(815,440),4.5),((480,262),(446,300),5),((672,262),(715,305),5)):
  a,b=REAR(*a),REAR(*b);C.add(cap((a[0],-8,a[1]),(b[0],-8,b[1]),w/1.6+2.2),5)
 for x,y in((383,413),(766,411)):a,b=REAR(x,y);C.add(cyl((a,-14,b),(a,0,b),25,1),3);C.cut(cyl((a,-7,b),(a,4,b),19.3,.5),.8)
 a,b=REAR(573,352);C.add(cyl((a,-14,b),(a,-2,b),27,1),3);C.cut(cyl((a,-60,b),(a,4,b),19,.5),1)
 a,b=REAR(332,630);C.add(cyl((a,-16,b),(a,-4,b),39,1),3);C.cut(cap((a+4,-52,b+2),(a+2,-30,b),30),9);C.cut(cyl((a,-40,b),(a,8,b),33.4,.5),1.2) # round opening on the driver's side
 for x,y,r,q in((466,250,11,5.2),(680,250,11,5.2),(243,482,13,8.),(881,480,13,8.),(227,588,11,5.2),(265,717,11,5.2),(882,710,11,5.2)):a,b=REAR(x,y);C.add(cyl((a,-22,b),(a,0,b),r,1),4);C.cut(cyl((a,-26,b),(a,4,b),q,.3),.6)
 for x0,x1 in((198,232),(925,952)):a,b=REAR((x0+x1)/2,506);C.add(box((a,-9,b),(abs(x1-x0)/3.2,8.5,10),1.5),3) # ears at both ends of the flange
 a,b=REAR(905,470),REAR(935,498);C.add(prism([(a[0]+6,a[1]+4),(b[0]-1,b[1]),(b[0]-1,b[1]-14),(a[0]+8,a[1]-20)],XZ,1,16,1.5),4)
 # rail for the oil pan
 for s in(1,-1):
  C.add(box((s*126,-250,RAIL+7.5),(14.5,232,7.5),1.2),2)
  for y in(-424,-322,-224,-125,-43):C.add(cyl((s*130,y,RAIL),(s*131,y,RAIL+25),12,2.,10),3)
 # both flanks, off their photo
 for s in(1,-1):
  ph=Photo(s)
  for pts in(([(357,60),(357,130),(357,200),(357,262)],[(512,60),(512,130),(512,200),(512,258)],[(660,60),(660,130),(660,200),(660,262)]) if s>0 else ([(300,60),(300,130),(302,200),(305,250)],[(455,60),(458,130),(460,200),(462,262)],[(610,60),(612,130),(614,200),(614,258)],[(118,60),(120,100),(122,140)])): # columns between two cylinders
   pts=[(np.interp(q,[p[1] for p in pts],[p[0] for p in pts]),q) for q in np.arange(pts[0][1],pts[-1][1]+1,14)];X=[ph.on(C,*p) for p in pts];X=[x-A(s*6.5,0,0) for x in X if x is not None]
   C.add(pipe(X,13.5),4.5)
  for x,y in(((418,90),(575,103),(735,102)) if s>0 else ((199,88),(360,104),(520,87))):
   n=unit((s,0,-1));p=ph.on(C,x,y);C.add(cyl(p-n*14,p+n*4.4,27,1.4),3);C.cut(cyl(p-n*2.4,p+n*9,19.3,.6),1)
   PLUG.append((s,p,n))
  def boss(x,y,r,out=9.,hole=0.,up=None,k=6.,ru=None):
   p=ph.on(C,x,y);q=p+A(s*out,0,0)
   if up is not None: # a sloping spine runs up from the boss into the wall
    t=ph.on(C,*up);C.add(cap(q-A(s*(r+1.5),0,0),t-A(s*4,0,0),r-.5,ru or r*.7),7)
   C.add(cyl(p-A(s*16,0,0),q,r,1.2),k)
   if hole:C.cut(cyl(q-A(s*16,0,0),q+A(s*4,0,0),hole,.4),.8)
   BOSS.append((s,x,y,q))
  L=((634,142,10.5,11,4.4),(727,150,8.5,8,0)) if s>0 else ((331,193,12.5,12,4.4,(338,152)),(519,134,8.5,9,0),(690,228,12.5,10,4.4,(690,180)))
  for q in L:boss(*q[:3],out=q[3],hole=q[4],up=q[5] if len(q)>5 else None)
  if s>0:
   a,b=ph.on(C,642,100),ph.on(C,634,142);C.add(cap(a+A(-2,0,0),b+A(-2,0,0),7),5)
   e=A(150.5,-173.8,-33.);u=unit((.5,-.08,.86));n=unit((.7,0,.71));C.add(cap(A(141,-173.8,-32),A(141,-173.8,-58),11.7),6).add(cyl(e-n*22,e,11.9,1.4),4);C.add(box((139,-173.8,-66),(12,11.7,14),3),5) # boss with a round head for the oil dipstick tube, column down to the pan rail (longblock_left)
   C.cut(cyl(e-n*1.2,e+n*30,9.4,.4),.6);C.cut(cyl(e-u*24,e+u*8,5.9,.4),.8) # turned seat and the hole along the tube
   a=ph.on(C,268,222);b=ph.at(268,304,136);C.add(cap(a-A(4,0,0),b+A(-4,0,0),8,19),8) # sloping tower that ends on the pan rail
   pad=[ph.at(x,y,150) for x,y in((106,74),(140,55),(185,60),(206,82),(217,106),(240,112),(238,125),(206,131),(176,142),(166,166),(178,186),(168,214),(150,220),(140,197),(122,182),(116,140),(124,110),(105,92))];g=Fr3((0,0,0),(0,1,0),(0,0,1));C.add(prism([(p[1],p[2]) for p in pad],g,120,163,1.5,3),6) # seat of the filter adapter
   C.cut(prism([(p[1],p[2]) for p in(ph.at(x,y,160) for x,y in((148,88),(180,86),(198,100),(197,122),(170,128),(150,112)))],g,140,170,1,4),1)
   for x,y in((144,146),(150,185)):p=ph.at(x,y,163);C.cut(cyl(p-A(20,0,0),p+A(4,0,0),7.5,.5),1)
   for x,y in((116,84),(127,122),(226,117),(157,213)):p=ph.at(x,y,163);C.cut(cyl(p-A(14,0,0),p+A(4,0,0),4.2,.4),.6)
  else:
   a,b=ph.on(C,519,100),ph.on(C,519,140);C.add(cap(a-A(-2,0,0),b-A(-2,0,0),9),5)
   for x,y in((800,135),(800,180),(795,225),(800,280)):p=ph.on(C,x,y);C.add(cyl(A(p[0],-484,p[2]),A(p[0],-446,p[2]),9,2),7) # bosses for the bolts of the front cover
  if s>0:
   for x,y in((88,93),(105,183),(115,283)):p=ph.on(C,x+12,y);C.add(cyl(A(p[0],-484,p[2]),A(p[0],-448,p[2]),9,2),7)
  # seats of the engine mount: faces on a slope of 40 degrees, seen round both from the side (longblock_left) and from below (longblock_under); two in front, one behind
  mn=A(s*.764,0,-.645)
  for x,y,z,r in((195,-341,61,14.5),(146,-339,2,14),(195,-131,62.5,13.5)):
   q=A(s*x,y,z);C.add(cap(q-mn*(r+3),q-mn*(r+3)+A(-s*34,0,16),r-1,r+4),9);C.add(cyl(q-mn*26,q,r,1.4),5);C.cut(cyl(q-mn*20,q+mn*4,4.4,.4),.6)
  # arm that stands out at the front, with its web up to the deck
  y=-371 if s>0 else -369;C.add(box((s*172,y,64),(42,12.5,12),2),5);C.add(box((s*180,y,88),(22,3.5,24),1.5),6);C.cut(box((s*210,y,70),(12,20,1.6),.5),1);C.cut(box((s*210,y,60),(12,20,1.2),.5),1)
  # low steps between the feet of the columns and the pan rail
  for x0,x1 in(((372,420),(520,560)) if s>0 else ((330,366),(462,520),(618,668))):
   a,b=ph.at(x0,276,140),ph.at(x1,276,140);C.add(box(((a[0]+b[0])/2-s*1,(a[1]+b[1])/2,-62),(8,abs(a[1]-b[1])/2,11),5),7)
  for x in((157,325,477,626,790) if s>0 else (99,269,424,577,744)): # side bolts of the main bearing caps on flat seats
   p=ph.on(C,x,252);C.cut(cyl(p-A(s*2.4,0,0),p+A(s*30,0,0),13.8,.6),1.2);q=ph.on(C,x,252);SIDE.append((s,q))
 d=A(2**-.5,0,-2**-.5)
 for x,z in((207.2,67.8),(148.9,9.5)):e=A(x,-477.4,z);C.cut(cyl(e+d*.2,e+d*44,12.4,.4),.5);C.cut(cyl(e-d*16,e+d*4,3.6,.3),.5)
 C.cut(box((162,-471,22),(17,9.6,26),.4),.4);C.cut(cap((137,-479,180),(166,-479,152),10),.4) # clear of the steering pump and the head's corner
 return C
PLUG=[];BOSS=[];SIDE=[]
if __name__=='__main__':
 if '--save' in sys.argv:shot=lambda *a,**k:None # pictures only while shaping
 import time;h=float(sys.argv[1]) if len(sys.argv)>1 else 2.;t=time.time();C=block(h);print('body',round(time.time()-t,1),'s');V,F=C.mesh();print(len(F),'raw')
 O='@SHEETS@/';m=[(V,F,'#8a8c90')]
 for s,k in((1,'l'),(-1,'r')):
  ph=Photo(s);w=1138;hh=966;off=(150,430) if s>0 else (90,440);cx,cy=ph.p[0]+off[0],ph.p[1]+off[1];shot(m,O+f'cb_{k}.png',ph.c,ph.c-A(s*1200,0,0),1635,(w,hh))
 shot(m,O+'cb_b.png',(0,1200,40),(0,0,40),1920,(900,800));shot(m,O+'cb_t.png',(0,-250,1400),(0,-250,0),1900,(900,900),up=(0,-1,0));shot(m,O+'cb_q.png',(900,-1000,250),(0,-240,60),2000,(1100,850))
 import pickle;pickle.dump(dict(plug=PLUG,side=SIDE,boss=BOSS),open('cast/v8block.pkl','wb'))
 if '--save' in sys.argv:save('v8block',C,(10900,4000,2000,820),(.3,1.1,3.2,6.),small=220.)
 print(round(time.time()-t,1),'s')

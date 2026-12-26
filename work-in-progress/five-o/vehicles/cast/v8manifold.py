"""python cast/v8manifold.py [step] [--save] : moulded black intake manifold of the 4.6 V8, off intake_runners and intake_bare (idmsvcs.com), sitting on the inlet faces of cast/v8head.py (level at 274 over the crank).
Eight pipes over a low box, each from the far side over the top into a round lobe of the foot; every lobe has an injector socket and a little clip tower outside; bolts between the lobes. Also cast/v8crossover: the aluminium water pipe in front of it with the cup of the thermostat."""
import sys;sys.path.insert(0,'.')
from castlib import *
YM=-239.5;FACE=274.
RUN=lambda s,j:(-378 if s>0 else -400)+j*100.+s*7.5
MID=lambda s,j:-322.+86*j+(43. if s>0 else 0.)
def bolts(s):
 b=[(132,-390,17),(155,-332,17),(155,-232.5,17),(155,-134,17),(131,-63,17)];return b if s>0 else [(-x,2*YM-y,h) for x,y,h in b[::-1]]
def spline(P,n):
 from scipy.interpolate import CubicSpline
 P=np.array(P,float);t=np.r_[0,np.linalg.norm(np.diff(P,axis=0),axis=1).cumsum()];return CubicSpline(t,P)(np.linspace(0,t[-1],n))
def runner(s,j):
 a,c=RUN(s,j),MID(s,j);return spline([(-s*92,c,300),(-s*89,c,330),(-s*74,c,359),(-s*46,c,374),(0,c,378),(s*46,c*.95+a*.05,379),(s*84,c*.72+a*.28,376),(s*116,c*.32+a*.68,360),(s*140,c*.07+a*.93,331),(s*153,a,300),(s*157,a,276)],40)
def manifold(h=2.):
 C=Cast((-206,-440,196),(206,-20,412),h)
 C.add(box((0,-192,272),(90,146,58),20),0).add(box((0,-352,238),(76,32,34),12),14) # box under the pipes, its low nose in front
 for s in(1,-1):
  for j in range(4):
   P=runner(s,j)
   C.add(pipe(P,21.4+2.8*np.clip((np.arange(40)-28)/11,0,1)),6)
  ya,yb=RUN(s,0),RUN(s,3);C.add(box((s*108,(ya+yb)/2+s*4,FACE+9),(30,(yb-ya)/2+18,4),2),10) # floor between the box and the foot
  C.add(box((s*146,(ya+yb)/2,FACE+6),(23,(yb-ya)/2+31,6),2),7)
  for j in range(4):
   a=RUN(s,j);C.add(cyl((s*157,a,FACE),(s*157,a,FACE+17),33,2.4,31),7)
   o=A(s*176,a+s*13,FACE+8);d=unit(A(s*.12,0,1));C.add(cyl(o-A(0,0,6),o+d*26,15,1.4,13.6),6);C.add(cyl(o+d*22,o+d*30,13.4,1),2) # socket of the injector
   C.add(box((s*190,a-s*12,FACE+17),(3.6,9,17),1.2),4);C.add(box((s*187,a-s*12,FACE+9.5),(8,11,4.5),1.6),5) # clip tower of the wiring
   for z in(FACE+24,):C.cut(box((s*190,a-s*12,z),(8,5,4),1),.6)
  for x,y,H in bolts(s):
   C.add(cyl((x,y,FACE),(x,y,FACE+H),9.6,1,8.8),4)
   if H>30:
    q=C.hit((x-s*46,y+(24 if y<YM else -24),420),(0,0,-1));C.add(cap(A(x,y,FACE+H-9),(q if q is not None else A(x-s*40,y,340))-A(0,0,2),2.4),3) # thin web from the tall post to the pipe
 for s in(1,-1):
  for j in range(4):
   a=RUN(s,j);o=A(s*176,a+s*13,FACE+8);d=unit(A(s*.12,0,1));C.cut(cyl(o+d*6,o+d*40,8.6,.5),.8)
   C.cut(cap((s*157,a,FACE-8),(s*157,a,FACE+4),17.5),1)
  for x,y,H in bolts(s):C.cut(cyl((x,y,FACE+H-10),(x,y,FACE+H+6),5.4,.3),.6)
 C.cut(box((0,0,FACE-40),(300,1000,40),.5),.5) if 0 else None
 for s in(1,-1):
  for j in range(4):y=(-378-31 if s>0 else -400+31)+j*100-1;C.cut(cyl((s*177,y,FACE-4),(s*177,y,FACE+70),18,.6),1.2) # room for the plug wells and coils
 for s in(1,-1):C.cut(box((s*160,YM,FACE-30.6),(45,260,32),.6),.6) # the foot is planed level
 for s,yy in((1,(-386,-83)),(-1,(-394,-194))): # posts of the fuel rails, each with a thin web
  for y in yy:
   x=s*153.;C.add(cyl((x,y,FACE+4),(x,y,342),8.8,1.2,8.),5);d=1 if y<YM else -1;q=C.hit((x-s*44,y+d*30,430),(0,0,-1))
   if q is not None:C.add(cap((x,y,330),q-A(0,0,3),2.4),3)
 [C.cut(cap((s*195,-425,274),(s*195,-262,274),8),.6) for s in(1,-1)] # clear of the head's edge
 return C
TH=A(128,-457,0)
def crossover(h=1.6):
 C=Cast((-186,-512,266),(186,-336,412),h)
 P=spline([(-143,-453,290),(-132,-446,301),(-118,-429,317),(-111,-407,336),(-98,-386,349),(-66,-367,358),(0,-366,359),(62,-367,358),(92,-376,351),(106,-396,338),(113,-420,321),(121,-442,304)],26)
 k_=np.clip(np.minimum(np.arange(26)/5,(25-np.arange(26))/5),0,1)[:,None]
 for y,z in((-5.5,7),(5.5,7),(-5.5,-13),(5.5,-13)):C.add(pipe(P+k_*A(0,y,z),11.6),0 if (y,z)==(-5.5,7) else 9) # squared beam, deeper than wide: 34 x 43 mm on the straight (intake_runners)
 C.add(box((0,-366,372),(56,11,3.4),2.6),4) # flat top between the posts
 for s in(-1,1):C.add(box((s*30,-384,352),(13,3,6),2.4),3) # cast pads on its front
 for x in(-60,60):C.add(cyl((x,-366,352),(x,-366,400.8),12.6,1.,10.4),9);C.add(cyl((x,-366,360),(x,-366,378),16,2,14),6)
 # passenger foot: hollow block on the head, round end, ear in front, small tab
 C.add(prism([(-164,-468),(-150,-478),(-122,-474),(-112,-452),(-118,-420),(-138,-412),(-158,-420),(-168,-444)],Fr3((0,0,0),(1,0,0),(0,1,0)),FACE,FACE+27,5,6),9)
 for x,y,r,z in((-156,-474,10,13),(-170,-458,10,10),(-114,-474,9,8)):C.add(cyl((x,y,FACE),(x,y,FACE+z),r,1.4),7)
 C.cut(cyl((-156,-475,FACE-4),(-156,-475,FACE+20),4.3,.3),.6)
 C.add(cap((-150,-440,290),(-150,-474,284),9,7),6)
 d=unit(A(-.35,-.55,.76));o=A(-114,-432,322);C.add(cyl(o-d*12,o+d*16,15.4,1.4),7) # boss of the temperature sensor
 # cup of the thermostat, ears, foot
 C.add(cyl(TH+A(0,0,FACE),TH+A(0,0,FACE+30),30,2,33),6)
 for a in(3.35,.21,1.9):e=TH+A(40*np.cos(a),40*np.sin(a),0);C.add(cyl(e+A(0,0,FACE+2),e+A(0,0,FACE+30),7.8,1.2,10.4),6);C.cut(cyl(e+A(0,0,FACE+14),e+A(0,0,FACE+36),4.2,.3),.6)
 C.add(prism([(112,-446),(160,-446),(158,-402),(116,-402)],Fr3((0,0,0),(1,0,0),(0,1,0)),FACE,FACE+22,4,8),9)
 for x,y in((160,-455),(91.3,-436)):C.add(cyl((x,y,FACE),(x,y,FACE+14),11,1.4),7);C.cut(cyl((x,y,FACE+8),(x,y,FACE+20),4.3,.3),.6)
 C.cut(box((0,-430,FACE-20),(300,200,20),.4),.4);return C
if __name__=='__main__':
 if '--save' in sys.argv:shot=lambda *a,**k:None # pictures only while shaping
 import time;w=[a for a in sys.argv[1:] if a[0]!='-'];h=float(w[0]) if w else 2.;t=time.time();O='@SHEETS@/';M=[]
 for nm,f,k,n,c in(('v8manifold',manifold,1.,(7650,3900,1380,490),'#3a3a3c'),('v8crossover',crossover,.75,(2500,900,370,150),'#b4b6b8')):
  if len(w)>1 and nm!=w[1]:continue
  C=f(h*k);V,F=C.mesh();M.append((V,F,c));print(nm,len(F),'raw',round(time.time()-t,1),'s')
  if '--save' in sys.argv:save(nm,C,n,(.3,.9,2.2,4.5),small=160.)
 shot(M,O+'cm_f.png',(-60,-1040,1150),(0,-260,300),2150,(1100,1000));shot(M,O+'cm_t.png',(0,-260,1700),(0,-260,300),2600,(1100,1000),up=(0,-1,0));print(round(time.time()-t,1),'s')

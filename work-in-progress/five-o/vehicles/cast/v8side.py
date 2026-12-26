"""python cast/v8side.py [step] [name] [--save] : the two castings on the engine's lower driver corner.
v8pump: body of the power steering pump (3W1Z-3A674-AA) after power_steering_pump0-1.png and PICT1420/1426 (idmsvcs.com, pump off the engine, with its 143 mm pulley as the measure); axes a along the slanting mounting face, b out from the engine, c back; shaft at 0, 0.
 The face: two bosses of the timing cover cut at 45 degrees (longblock_front.png, 110 mm apart; front holes in PICT1426 111) and two tapped holes in the block (longblock_left.png, 82 apart; rear holes in PICT1426 80); 'the front two bolts attach to the aluminum timing cover, the two rear bolts to the cast iron block' (idmsvcs.com).
v8adapter: filter adapter with oil cooler ports (F8AZ-6881-AA) on the black milled seat of longblock_left.png, after the workshop manual's drawing: water neck from the big D-shaped opening, round filter seat under it, block with two ports at the bottom."""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'cast')
from castlib import *
R2=2**-.5
BOLTS=((54.8,-58.6),(-54.8,-58.6),(46.7,-14.),(-35.8,-14.)) # a, c ; front two in the cover, rear two in the block
FACE=-25.9
def pump(h=1.2):
 "After shop_5w1z3a674aa_1-3.png (front and both sides, about .41 mm a point, the four bolt holes as the measure): round body, two tall bolt blocks in front, two barrels behind, squared valve housing with a bore across, stem leaning to the back, web over the shaft."
 C=Cast((-70,-38,-84),(70,74,6),h)
 C.add(cyl((0,0,-72),(0,0,-3),30.4,2.4),0).add(cyl((0,0,-20),(0,0,-3),34,2.4),4).add(cyl((0,0,-10),(0,0,0),33,1.2,34),2)
 C.add(cyl((0,-4,-47),(0,-4,-19),29.6,5),5).add(cyl((0,0,-79),(0,0,-66),22.6,1.2,24),3)                     # bulge below, collar round the shaft
 for a,c in BOLTS:
  s=1 if a>0 else -1;front=c<-40;r=8. if front else 7.6;t=17.4 if front else 21.;C.add(cyl((a,FACE+(0 if front else 3),c),(a,t,c),r,1.3),0)
  if front:C.add(box((s*(abs(a)-19),-4.6,c),(19,18.6,7.),2.6),4.5);C.cut(box((s*(abs(a)-13),-4.5,c-9.4),(11.5,8.6,3.2),1.6),1.4) # tall block to the body, its face sunk between two bands
  else:C.add(cyl((a,FACE,c),(a,FACE+5,c),6.,.8),1);C.add(box((s*(abs(a)-12),-4,c),(12,14.5,4.6),2.4),5)
  C.add(cyl((a,FACE+15,c),(a,FACE+17.4,c),r+.9,1.),1.6);C.add(cyl((a,t-1.6,c),(a,t+.4,c),8.8,.5),1)
 C.add(box((1.5,34,-27),(30,21.5,19.6),4.4),4)                                                                # housing behind the bore
 C.add(box((2,41,-61),(35.4,12.6,12.6),5.6),4.5)                                                              # bore across, squared with round edges
 C.add(prism([(-27,37),(29,37),(15,15),(-13,15)],Fr3((0,0,0)),-77,-52,2.6,5),5)                             # web down to the shaft
 C.add(box((-13,54,-59),(12.4,11,12),7.),4)                                                                   # raised pad beside the stem
 S0,SD=A(11,48,-44.5),unit(A(0,.88,.47));C.add(cyl(S0,S0+SD*19,11.4,1.),5)                                  # stem of the return fitting leans back 28 degrees
 C.add(cyl((-32,41,-61),(-37.4,41,-61),13.6,.6),1);C.cut(cyl((-30,41,-61),(-44,41,-61),7.,.5,9.),.6)       # turned port on the inner side
 C.add(cyl((36,41,-61),(38.4,41,-61),13.,.6),1)                                                               # seat of the hex plug
 C.add(cyl((22,37,-20),(22,37,-6),10.8,1.4),3);C.cut(cyl((22,37,-7.4),(22,37,0),6.6,.4),.8)
 C.add(box((-14,31,-7),(7,2,1.6),.8),1.2)                       # cast mark and sunk-in frame lines of the housing
 C.cut(cyl((0,0,-8),(0,0,6),27.4,.6),1);C.cut(cyl((0,0,-90),(0,0,-72),11.4,.6),.8)
 for a,c in BOLTS:C.cut(cyl((a,FACE-6,c),(a,34,c),4.6,.4),.5)
 for s in(1,-1):C.cut(box((s*66,FACE-20,-36),(28,20,80),.5),.5) # planed feet; between them the round body reaches into the hollow of the cover
 return C
FO,FD=A(196,-417,-14),unit(A(.94,-.03,-.34)) # filter seat and the way the can points
def adapter(h=1.5):
 from v8block import Photo
 ph=Photo(1);C=Cast((156,-512,-92),(290,-366,112),h);X=163.
 pad=[ph.at(x,y,X) for x,y in((106,74),(140,55),(185,60),(206,82),(217,106),(240,112),(238,125),(206,131),(176,142),(166,166),(178,186),(168,214),(150,220),(140,197),(122,182),(116,140),(124,110),(105,92))]
 g=Fr3((0,0,0),(0,1,0),(0,0,1));C.add(prism([(p[1],p[2]) for p in pad],g,X,X+9,1.4,3),0)
 q=lambda x,y:ph.at(150+(180+x/4)-150-150+150-150,0,X) if 0 else A(X,*(lambda k:(k[1],k[2]))(ph.at(180+x/4-150,470+y/4-430,X)))
 H=[q(*p) for p in((350,175),(790,315),(395,335),(505,690))];H[0]=H[0]+A(0,4.5,1);H[2]=H[2]+A(0,6,1);D=q(570,265);O1,O2=q(455,430),q(480,580)
 N=[D+A(2,0,0),D+A(18,-1,0),(203,D[1]-4,D[2]),(226,D[1]-13,D[2]-2),(246,-452,D[2]+1),(260,-463,D[2]+2)]
 def sp(P,n):
  from scipy.interpolate import CubicSpline
  P=np.array(P,float);t=np.r_[0,np.linalg.norm(np.diff(P,axis=0),axis=1).cumsum()];return CubicSpline(t,P)(np.linspace(0,t[-1],n))
 W=sp(N,22);C.add(pipe(W,np.linspace(25,18.6,22)),7);e=unit(W[-1]-W[-2]);C.add(cyl(W[-1]-e*7,W[-1]-e*1.5,20.8,2.6),1.5)
 C.add(cap(O1+A(6,0,0),FO-FD*16,13,18),8);C.add(cap(O2+A(6,0,0),FO-FD*18,12,18),8) # oil passages to the seat
 C.add(cyl(FO-FD*15,FO,24,1.4,37.6),6);C.add(cyl(FO-FD*5,FO,38,1.2),2);C.cut(cyl(FO-FD*4,FO+FD*4,30,.8),1);C.add(cyl(FO-FD*9,FO+FD*12,9.4,.8),1) # sunk seat with the threaded stub
 for a in(.4,2.5,4.6):
  u=unit(np.cross(FD,(0,1,0)));v=np.cross(FD,u);d=u*np.cos(a)+v*np.sin(a);C.add(cap(FO-FD*4+d*33,A(X+7,FO[1],FO[2]+2)+d*20*A(0,1,1),3.6,4.6),4) # ribs behind the seat
 C.add(box((182,-452,-57),(21,16.5,16),5),0+6);C.add(cap(O2+A(6,0,-6),(172,-452,-50),13,14),7) # block of the cooler ports
 C.add(cyl((200,-452,-60),(213,-453,-69),13,1.4),4) # boss of the pressure switch
 for p in H:C.add(cyl(p,p+A(14,0,0),9.6,1.2),4)
 for p in H:C.cut(cyl(p+A(14,0,0),p+A(25,0,0),10.4,.6),.8);C.cut(cyl(p+A(5,0,0),p+A(20,0,0),4.4,.3),.5)
 for x in(173,193):C.cut(cyl((x,-480,-57),(x,-455,-57),7.6,.5),.7)
 C.cut(cyl(W[-1],W[-1]+e*40,30,.2),.4);C.cut(cyl(W[-1]-e*26,W[-1]+e*8,15.4,.6),.8);C.cut(cyl((207,-453,-64.8),(220,-453,-73.8),9.6,.4),.6)
 for a,c in BOLTS[2:]:
  o=A(192.5,-463.4,16.5)+A(R2,0,R2)*a+A(0,c,0);d=A(R2,0,-R2);C.cut(cyl(o+d*(FACE-1),o+d*46,12.2,.4),.5) # room for the pump's rear bolts
 C.cut(cyl((192.5,-480,16.5),(192.5,-461,16.5),37,.4),.5)
 C.cut(box((X-20,-430,0),(20,120,140),.4),.4);C.H=H;return C
if __name__=='__main__':
 if '--save' in sys.argv:shot=lambda *a,**k:None # pictures only while shaping
 import time;w=[a for a in sys.argv[1:] if a[0]!='-'];h=float(w[0]) if w else 1.8;t=time.time();O='@SHEETS@/'
 for nm,f,k,n,c in(('v8pump',pump,.75,(2160,760,410,190),'#3c3d40'),('v8adapter',adapter,.9,(2600,950,400,150),'#a9abad')):
  if len(w)>1 and nm!=w[1]:continue
  C=f(h*k);V,F=C.mesh();print(nm,len(F),'raw',round(time.time()-t,1),'s')
  if nm=='v8pump':shot([(V,F,c)],O+'cp_0.png',(60,240,420),(0,10,-30),2600,(800,700),up=(1,0,0));shot([(V,F,c)],O+'cp_1.png',(0,520,-40),(0,10,-36),2300,(800,700),up=(0,0,-1))
  else:
   print([p.round(1).tolist() for p in C.H]);shot([(V,F,c)],O+'ca_0.png',(760,-900,120),(200,-430,0),3000,(800,700));shot([(V,F,c)],O+'ca_1.png',(900,-440,0),(200,-440,0),2700,(800,700))
  if '--save' in sys.argv:save(nm,C,n,(.25,.8,2.,4.),small=110.)
 print(round(time.time()-t,1),'s')

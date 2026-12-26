"""Rear housing of the gearbox, two-wheel drive (F3LP-7A040), aluminium casting. y = 0 in its joint face to the case, + to the rear; x driver's side; z up.
Read from tail_side (square on, driver's side), tail_top and tail_end; drawn 285.75 long and brought to its real 10.5 in by gearbox.py tailfit(), its bolts are the case's own six (cast/gearcase.py); the two holes for the mount 141.2 apart (Anchor 3038)."""
import sys;sys.path.insert(0,'.')
from castlib import *
L=285.75;BOLT=((72,72),(-71,72),(97,-30),(-91,-32),(70,-94),(-17,-94))
def tail(h=1.6):
 C=Cast((-118,-4,-114),(118,292,98),h);F=Fr3((0,0,0),(-1,0,0),(0,0,1)) # w = +y, x turned
 Y=np.array([0,20,60,89,120,150,180,205,221,235,256.]);T=[78,77.5,76,74.5,64,54,43.5,34.5,28.5,27,27];n=360;t=2*np.pi*np.arange(n)/n;S=np.abs(np.cos(t))
 B=[77,77,75,60,40,31,28,27,27,27,27];d=np.clip(-np.sin(t),0,1)**1.4 # the underside climbs sooner than the top falls
 rows=[(r*(1-d)+b*d)*(1+.05*S*(20<y<200)) for y,r,b in zip(Y,T,B)];C.add(polar((0,0,0),'y',Y,rows,1.),0)
 C.add(prism([(90,91),(40,83),(0,88),(-40,83),(-90,91),(-91,20),(-108,-14),(-112,-44),(-86,-52),(-86,-106),(-54,-109),(-40,-82),(-4,-82),(4,-108),(32,-108),(46,-80),(82,-48),(106,-46),(106,-18),(91,20)],F,0,12.5,1.4,7),6)
 for x,z in BOLT:C.add(cyl((x,0,z),(x,15.5,z),12.4,1.2),5)
 C.add(cap((78,14,78),(62,44,46),9,5),9);C.add(cap((-78,14,78),(-62,44,46),9,5),9)
 for s in(1,-1):C.add(box((s*92,15,31),(8,16,10),2),4) # stops on the edge of the flange
 # ring that holds the seal
 C.add(cyl((0,249,0),(0,L-4,0),36.6,2.4),7);C.add(box((0,262,34),(9,10,5),2),4);C.cut(cyl((0,L-14,0),(0,L+4,0),31.2,.6),1);C.cut(cyl((0,200,0),(0,L,0),21,.6),1)
 for a in(-.32,.32):C.add(cap((27*np.cos(a),224,27*np.sin(a)),(27*np.cos(a),252,27*np.sin(a)),2.2),2)
 # driver's side: seat of the speed sensor with the swelling behind it
 C.add(cyl((30,125,13),(74,125,13),25,3,22),9);C.add(cap((56,150,10),(30,214,2),14,6),12);C.add(cap((60,128,-10),(38,196,-14),10,5),12);C.cut(cyl((50,125,13),(78,125,13),11,.6),1);C.add(cyl((62,150,8),(71.5,150,8),9,1.4),4);C.cut(cyl((60,150,8),(75,150,8),3.4,.3),.5)
 C.add(cap((52,104,40),(58,96,-16),5,6),9);C.cut(cap((60,176,-6),(44,206,-6),9,5),6)
 # hanging plate with three holes and two long hollows that holds the wiring
 C.add(prism([(104,-40),(128,-55),(150,-53),(222,-53),(256,-34),(256,-14),(104,-14)],Fr3((4,0,0),(0,1,0),(0,0,1)),-3.6,3.6,1,4),5)
 for y in(145,184,221):C.cut(cyl((-4,y,-39),(12,y,-39),4.4,.4),.7)
 for y in(164.5,202.5):
  for s in(1,-1):C.cut(box((4+s*4.6,y,-39),(2.4,11.5,4.6),1.4),.8)
 # foot for the mount: a plate across, two webs up to the body, the open box in front of them
 C.add(box((0,70,-71),(89,23,6.4),3),5)
 for y in(54,86):C.add(prism([(-80,-70),(80,-70),(62,-30),(-62,-30)],F,y-3.4,y+3.4,1.2,4),6)
 for s in(1,-1):
  C.add(cyl((s*75.6,70,-77),(s*75.6,70,-56),13.4,1.4),6);C.cut(cyl((s*75.6,70,-80),(s*75.6,70,-52),5.8,.4),.7);C.add(prism([(12,-64),(52,-74),(52,-60),(12,-46)],Fr3((s*52,0,0),(0,1,0),(0,0,1)),-3,3,1,3),4)
 C.add(cap((-60,96,-14),(-24,196,-10),6,4),9);C.cut(box((0,70,-90),(120,60,12.6),.3),.3)
 C.cut(box((0,-20,0),(200,20,200),.3),.3)
 for x,z in BOLT:C.cut(cyl((x,-4,z),(x,22,z),4.6,.3),.6);C.cut(cyl((x,15.4,z),(x,34,z),10.2,.4),.6)
 return C
if __name__=='__main__':
 import time;h=float(sys.argv[1]) if len(sys.argv)>1 else 1.6;t0=time.time();C=tail(h);V,F=C.mesh();print('body',len(F),round(time.time()-t0,1),'s')
 if '--save' in sys.argv:save('geartail',C,(3800,1800,780,280),(.3,.95,2.6,5.6),small=60.)
 else:
  O='@SHEETS@/';m=[(V,F,'#a9adb0')];shot(m,O+'gt_a.png',(700,140,0),(0,140,0),1330,(593,591));shot(m,O+'gt_b.png',(-520,560,220),(0,110,-10),1500,(593,591),up=(.0,.5,1));shot(m,O+'gt_c.png',(200,650,-330),(0,130,-20),1450,(593,591))
 print(round(time.time()-t0,1),'s')

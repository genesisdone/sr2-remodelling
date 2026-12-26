"""python cast/topend.py [step] head|throttle|idle|valve --save : what sits on the mouth of the intake manifold, each one casting: the intake head with all its lugs and necks, the throttle body, the body of the idle valve, the iron body of the exhaust return valve.
Measured on ten photos of one set of parts solved together (plenum_4611 ... plenum_4644, idmsvcs.com; the holes of the foot, 109 x 100.8 mm off the manifold, give the scale; middle error 1.2 points = .4 mm). Local axes of enginetop.T_: x along the bore towards the throttle's mouth, y to the rear, z up; the foot stands on z = -54.5."""
import sys;sys.path.insert(0,'.')
from castlib import *
from altcase import rev
X,Y,Z=np.eye(3)
def rc(a0,b0,a1,b1):return [(a0,b0),(a1,b0),(a1,b1),(a0,b1)]
FOOT=[(64.5,-59.6),(46,-59.6),(24,-42.4),(-21,-42.4),(-45,-59.6),(-64.8,-59.6),(-64.8,59.6),(-45,59.6),(-21,42.4),(24,42.4),(46,59.6),(64.5,59.6)]
PAD=[(-23,-9.),(-10,-35.5),(10,-35.5),(26,-15),(26,14),(8,35.5),(-9,35.5),(-23,11)] # face of the idle valve, u towards -x
def arc(r,a0,a1,n):return [(r*np.cos(t),r*np.sin(t)) for t in np.linspace(a0,a1,n)]
def head(h=1.5):
 C=Cast((-74,-68,-60),(130,110,48),h);P0=Fr3((0,0,0),X,Y)
 C.add(cyl((14,0,0),(118,0,0),40.4,1),0);C.add(cap((14,0,0),(2,0,-16),40.4,39),6)                       # bore, rounded where it turns down
 C.add(prism([(47,-38),(47,38),(-42,38),(-47,26),(-47,-26),(-42,-38)],P0,-50,-14,3,12),9)              # the elbow down to the foot
 C.add(prism(FOOT,P0,-54.5,-44.4,1.6,8.5),5)
 for x,y in((-54.5,-50.4),(54.5,-50.4),(54.5,50.4),(-54.5,50.4)):C.add(cyl((x,y,-52),(x,y,-44.2),9.4,.6),1.)
 g=Fr3((0,0,0),Y,Z);C.add(prism(rc(-46,-41.5,46,41.5),g,109.4,126.6,1.5,10),6);C.add(prism(rc(40,-6,51.8,13),g,110,126.6,1.2,2.5),2) # flange of the throttle body
 C.add(prism([(0,-59),(0,-41),(44,-41),(47,-20),(80,-46),(90,-46),(90,-59)],g,116.5,126.6,1.4,2),3)   # arm to the rear with a web up to the flange
 C.add(cyl((120.2,95.1,-59),(120.2,95.1,-45),9.3,1.2),3)
 # three lugs in front with upright holes
 def lug(x,w,y0,y1,z0,z1,k):C.add(prism(rc(x-w,y0,x+w,y1)[0:0]+[(x-w,y0+w),(x-w*.72,y0+w*.28),(x,y0),(x+w*.72,y0+w*.28),(x+w,y0+w),(x+w,y1),(x-w,y1)],P0,z0,z1,1.2),k)
 lug(35,10,-58,-4,13,34.6,4);C.add(box((35,-15,30),(10,17,10.2),2),3)                                # lug of the stud with the higher block behind it
 lug(11.2,8.7,-52,-14,14.5,28.2,4);lug(-34.6,8.9,-52,-6,9.5,28.4,3);C.add(box((-34.6,-12,20),(8.9,12,10.2),1.6),2)
 # pointed neck behind the stud carries the bent pipe; round boss behind the third lug carries a steel nipple
 C.add(cap((35,6,30),(34.4,30,34.4),9.5,10.4),7);C.add(rev2((34.3,20,34.6),(0,1,0),[(0,0),(9.6,0),(8.5,36),(0,36)],1.2),4)
 C.add(cap((-34,2,18),(-33.2,26,17),9.6,10),5);C.add(rev2((-33,14,16.8),(0,1,0),[(0,0),(9.6,0),(9.,46),(0,46)],1.2),3)
 # two necks in front for the breather hoses, ribs up to the lugs
 C.add(cap((-32.6,-12,-24),(-32.6,-44,-24.6),11,9.6),7);C.add(cyl((-32.6,-30,-24.8),(-32.6,-56,-24.8),9.4,1),3);C.add(cap((-34.4,-40,12),(-33,-40,-20),8,9),5)
 C.add(cap((-9,-24,-36),(-9,-42,-38.6),11,9),8);C.add(cyl((-9,-34,-39),(-9,-56,-39),8.8,1),3);C.add(cap((9.6,-40,18),(-6,-38,-32),6.6,8),7)
 # pad of the idle valve with its passage, neck and oval flange of the exhaust return valve
 C.add(prism(PAD,Fr3((-12.5,0,-15),-X,Z),20,64.5,1.2,5),8);C.add(cap((-36,20,-24),(-40,30,-48),13,14),10)
 C.add(prism(rc(-30,-21,30,5),g,-64,-34,3,7),6);f=[(-34.4,-14.6),(-24,-21),(0,-21.8),(24,-21),(34.4,-14.6),(34.4,1.6),(24,7.2),(0,8),(-24,7.2),(-34.4,1.6)];C.add(prism(f,g,-69,-63.4,1.,6),1.5)
 C.cut(box((-52,-20,-34),(12,24,11),5),3)
 # openings
 C.cut((lambda P:np.maximum(np.maximum(radius(P,(0,0,0),Z,40)-40,np.abs(P[1])-30.5),np.maximum(P[2]+26,-70-P[2])),(A(-41,-31,-71),A(41,31,-26))),1.2)
 C.cut(cyl((30,0,0),(140,0,0),35.4,.5),1);C.cut(cap((30,0,0),(6,0,-26),33,30),3)
 for s in(1,-1):C.cut(prism([(s*x,y) for x,y in arc(52.4,-.78,.78,9)+[(37,44.6),(45,42),(46.4,39.4),(59.6,39.4),(59.6,-39.4),(46.4,-39.4),(45,-42),(37,-44.6)]],P0,-60,-49.5,.6,1.5),.8)
 for x,y in((-54.5,-50.4),(54.5,-50.4),(54.5,50.4),(-54.5,50.4)):C.cut(cyl((x,y,-60),(x,y,-40),3.9,.2),.4)
 C.cut(cyl((120.2,95.1,-62),(120.2,95.1,-40),3.7,.2),.4)
 for x,y,z in((11.4,-43,28.2),(-34.7,-42.8,28.4)):C.cut(cyl((x,y,z-12),(x,y,z+4),3.7,.2),.6)
 C.cut(cyl((-24.8,48,-15),(-24.8,70,-15),8.6,.3),.5)
 for a,b,r in(((4.4,-7),(4.4,-22),4.8),((-5,.6),(-12,-4.4),5.),((-5,-30.6),(-12,-25.6),5.)):C.cut(cap((a[0],64.5,a[1]),(b[0],64.5,b[1]),r),.5)
 for y,r in((0,7.6),(22,3.8),(-22,3.8)):C.cut(cyl((-74,y,-6.6),(-58,y,-6.6),r,.2),.5)
 return C
rev2=turned # round the axis through o along w, outline (length, radius)
def throttle(h=.95):
 C=Cast((122,-68,-50),(198,70,48),h);g=Fr3((0,0,0),Y,Z)
 C.add(prism(rc(-46,-41.5,46,41.5),g,126.6,138.2,1.6,10),0)
 C.add(prism([(-61,18),(-40,18),(-40,41.5),(-58,41.5),(-61,38)],g,127,138,1.4,2),2)                  # ear with the stop screw
 C.add(rev2((130,0,0),X,[(0,0),(39.6,0),(39.6,33),(36.4,36),(35.8,58),(37.4,59),(37.4,62),(0,62)],.8),2)
 for j in range(5):C.cut((lambda P,x=142.+j*4.1:np.maximum(np.abs(P[0]-x)-1.05,36.6-radius(P,(0,0,0),X,39.6)),(A(140.5+j*4.1,-48,-48),A(143.5+j*4.1,48,48))),.3)
 C.add(prism(rc(-50,-15,-34,24),g,138,169,1.6,3),2.5);C.add(prism(rc(-54,12,-34,25),g,158,172,1.2,2),2) # wall of the shaft with its machined lug
 C.add(cyl((145.4,-44,0),(145.4,-51.6,0),14.6,1.2),2)
 C.add(prism(rc(34,-16,48,16),g,138,163,1.6,4),2.5);C.add(cyl((145.4,44,0),(145.4,53,0),13.4,1),2)       # boss of the position sensor
 C.add(cyl((143.4,52,0),(143.4,63,0),14.4,1),2)
 for z in(-19.6,19.6):C.add(cap((139.6,53.,z),(139.6,62.2,z),0+6.2),2);C.add(prism([(139.6-6.2,z),(145-6,0),(145+9,0),(139.6+6.2,z)],Fr3((0,0,0),X,Z),-63,-52.6,.8),1.5)
 C.add(box((165,47,-20),(8,14,13),2.4),3);C.cut(cyl((165,50,-40),(165,50,0),4.3,.2),.5)                  # lug with an upright hole
 C.add(box((166,0,-37.4),(4,6,3),1),1.5);C.cut(box((166,0,-41.6),(6,8,1),.1),.3)                          # small machined seat below
 for y,z in((-37.8,-33),(37.8,-33),(37.8,33),(-37.8,33)):C.cut(cyl((138.3,y,z),(158,y,z),7.8,.8),1.2);C.cut(cyl((120,y,z),(139,y,z),3.6,.2),.4)
 C.cut(cyl((120,0,0),(200,0,0),33.4,.3),.6);C.cut(rev2((183,0,0),X,[(0,0),(33.4,0),(35.8,6),(35.8,20),(0,20)],0),1)
 return C
def idle(h=.75):
 C=Cast((-46,62,-58),(32,118,32),h);S=(1.4,0,-3)
 C.add(prism(PAD,Fr3((-12.5,0,-15),-X,Z),65.6,71.6,1.2,5),0)
 C.add(prism(rc(-28,-14,18,13),Fr3((0,0,-12),X,Z),-99,-68,2.4,3),2.2) if 0 else C.add(box((-14,84,-12),(20,15,13.6),2.6),2.2)
 C.cut(prism([(-40,80),(-40,104),(-22,104)],Fr3((0,0,0),X,Y),-40,20,.5),2)                                  # its far end slopes away
 C.add(rev2((S[0],70,-8.4),(0,1,.1),[(0,0),(14.4,0),(14.4,27),(13.2,28.4),(13,40.8),(11.8,42.2),(0,42.2)],1),3) # one turned barrel; two nearly equal ones crossed each other in a ragged line
 C.add(cyl((8,88.2,-13),(18,88.2,-13),16.6,1.4),3)                                                           # collar the can is rolled on to
 for z in(10.8,-40.8):C.cut(cyl((-12.6,71.5,z),(-12.6,96,z),7.6,.6),1);C.cut(cyl((-12.6,60,z),(-12.6,80,z),3.5,.2),.4)
 return C
def valve(h=.95):
 "Iron body of the exhaust return valve 5W7Z-9D475-AA (2003-2011). Places off four photos solved together (egrvalve_side/_below/_front/_top.png, valvesolve.py), M8 thread as scale: neck plate under the can, round-topped bar that bends in one casting into the threaded socket, thicker collar at its mouth, narrow pad for the steel pipe, flange with two thick round ears."
 C=Cast((-124,-42,-56),(-66,42,16),h);g=Fr3((0,0,0),Y,Z)
 C.add(prism([(cx+12*np.cos(a),-2.5+12*np.sin(a)) for cx,L in((-106.6,(270,235,200,160,125,90)),(-82,(90,45,0,-45,-90))) for a in np.radians(L)],Fr3((0,0,0),X,Y),3,11,1.2),0)
 C.add(pipe([(-90.6,-1.5,8),(-90.6,-1.5,-28.4),(-90.7,-.8,-31),(-90.9,1.4,-32.3),(-91,6,-32.4),(-91,24,-32.4)],[12.6,12.6,12.9,13.5,14,14.2]),2.4) # one bend, no seam between bar and socket
 C.add(box((-86,2,-14),(15,8.4,18.6),3.5),3.4) # solid iron from the bar down to its flange
 C.add(box((-100,-3.9,-9.4),(9.2,5.7,10.4),1.2),2.2)
 E=[(y*22+12.8*np.cos(a),-6.6+12.8*np.sin(a)) for y,L in((1,np.linspace(-np.pi/2,np.pi/2,11)),(-1,np.linspace(np.pi/2,1.5*np.pi,11))) for a in L]
 C.add(prism(E,g,-81.6,-70.2,1.6,2),4.5)
 C.add(cyl((-91.8,20.6,-34),(-91.8,36,-34),15.8,1.2),1.)
 for y in(22,-22):C.add(cyl((-82.4,y,-6.6),(-71,y,-6.6),12.8,1.2),2);C.cut(cyl((-60,y,-6.6),(-92,y,-6.6),4.2,.2),.4)
 C.cut(cyl((-60,0,-6.6),(-80,0,-6.6),7.6,.2),.4);C.cut(cyl((-91.8,10,-34),(-91.8,60,-34),10.6,.4),.8);return C
if __name__=='__main__':
 h=float(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1][0].isdigit() else 0
 if 'head' in sys.argv:save('intakehead',head(h or 1.4),(2380,940,420,140),(.28,1.,2.6,5.5),small=60.)
 if 'throttle' in sys.argv:save('throttle',throttle(h or .9),(1720,740,270,100),(.2,.8,2.2,4.5),small=45.)
 if 'idle' in sys.argv:save('idlebody',idle(h or .7),(560,235,100,40),(.24,.8,1.9,3.8),small=30.)
 if 'valve' in sys.argv:save('returnvalve',valve(h or .8),(860,300,120,46),(.24,.8,1.9,3.8),small=30.)

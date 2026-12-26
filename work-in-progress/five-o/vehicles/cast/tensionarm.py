"""python cast/tensionarm.py [step] --save : arm of the belt tensioner 2W7Z-6B209-AA with its drum cover, ribs, wrench boss and fan-shaped tail in one die casting. Outlines read off tensioner2_front (.518 mm a pixel by the 76 mm pulley), thickness off tensioner2_side, back off tensioner2_back, _back2.
Local axes: z towards the front of the car, middle of the drum at 0,0."""
import sys;sys.path.insert(0,'.')
from castlib import *
W=np.deg2rad(91.5-174.3);R=np.array([[np.cos(W),-np.sin(W)],[np.sin(W),np.cos(W)]]);E=lambda q:(np.array(q,float)-[285.5,109])*[.518,-.518]@R.T
O=[(250,36),(280,38),(310,47),(330,53),(343,64),(349,85),(352,105),(349,128),(338,150),(322,168),(300,181),(282,186),(268,186),(240,174),(210,163),(165,146),(137,132),(120,128),(106,122),(98,128),(95,140),(88,160),(80,172),(74,177),(55,167),(38,148),(26,128),(20,108),(19,90),(22,72),(28,57),(34,56),(60,63),(75,71),(84,65),(97,55),(115,51),(133,55),(143,51),(156,51),(210,41)]
BIG=[([(158,58),(224,46),(229,52),(178,87),(160,68)],2),([(223,69),(186,96),(214,126),(219,126),(217,92)],2),([(150,121),(178,102),(222,147),(218,152),(152,126)],2)]
TAIL=[([(28,80),(42,76),(47,70),(64,77),(65,108),(34,118),(30,112)],2),([(38,122),(66,113),(85,133),(83,150),(66,153),(60,158),(52,152),(37,132)],2),([(71,83),(80,78),(93,76),(95,88),(90,97),(76,100),(72,96)],2),([(79,110),(84,104),(92,104),(96,112),(90,121),(82,119)],1.6)]
def arm(h=1.):
 P=E(O);C=Cast(A(*P.min(0)-6,-16),A(*P.max(0)+6,44),h);g=Fr3((0,0,0),(1,0,0),(0,1,0));z=A(0,0,1)
 C.add(prism(P,g,26,36.4,1.6,3),0)
 T=[q for q in O if q[0]<=104]+[(104,60),(104,121)]
 C.cut(prism(E([(8,30),(101,30),(101,190),(8,190)]),g,35.4,50,.4,2),.6)                          # the tail lies a little lower
 C.cut(prism(E([(104,54),(133,58),(148,75),(163,94),(143,112),(132,125),(120,124),(104,118)]),g,33.6,50,1,6),1.2) # and the round boss of the axle lower still
 for q,r in BIG:C.cut(prism(E(q),g,29,50,1.6,r+1),1.4)
 for q,r in TAIL:C.cut(prism(E(q),g,29,50,1.4,r+.8),1.2)
 C.cut(prism(E([(107,79),(127,81),(125,101),(105,99)]),g,28.5,50,.4,.6),.6)                       # square hole for the wrench
 C.add(cyl(z*13,z*30,39.6,2),4);C.add(cyl(z*26,z*36.8,35.2,1.4),1.5);C.cut(cyl(z*34,z*50,31.6,.5),.6) # rim round the black dial
 for x,y,r in((144,61,3.6),(137,122,4.),(232,155,3.4)):c=E([(x,y)])[0];C.add(cyl(A(*c,33),A(*c,38.6),r,.8),1.2)
 c=E([(115,91)])[0];C.add(cyl(A(*c,18),A(*c,30),20.5,1.5),4)                                      # boss behind, that the pulley runs on
 b=E([(150,60),(158,124),(236,150),(244,62)]);C.add(prism(b,g,20,28,2,8),6)                        # the arm is deep near the drum
 # drum on the engine side: five sunk fields round the bolt's hole and the pin
 C.add(cyl(z*-7.6,z*7.6,38,1.4),0);C.add(cyl(z*5,z*15,34.4,.6),0)
 n=5
 for q in range(n):
  m=.35+q*2*np.pi/n;s=[(-r_*np.cos(t),r_*np.sin(t)) for r_,ts in((19.5,np.linspace(m-.44,m+.44,4)),(31.5,np.linspace(m+.42,m-.42,6))) for t in ts];C.cut(prism(s,g,-12,-5.2,.7,2.4),.8)
 C.cut(cyl(z*-12,z*2,6.6,.6,5),1.6);C.cut(cyl(z*-9,z*-6.4,12,.6),1);p=A(-27*np.cos(5.),27*np.sin(5.),0);C.add(cyl(p-z*13.6,p-z*4,5,1),1)
 return C
if __name__=='__main__':save('tensionarm',arm(float(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1][0]!='-' else 1.),(1580,690,230,110),(.18,.6,1.8,4.),small=35.)

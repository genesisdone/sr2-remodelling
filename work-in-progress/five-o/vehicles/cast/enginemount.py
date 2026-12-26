"""python cast/enginemount.py [step] --save : engine mount 3W1Z-6038-BA, left hand, in its place on the engine; off shop_3w1z6038ba_1 to _4 and engine_mount0, 1. The stud points down, the dented face outwards.
Scale: stud M12 (RockAuto 1015567). Bolt holes: the block's sloping seats at (195,-341,61), (146,-339,2), (195,-131,62.5)."""
import sys;sys.path.insert(0,'.')
from castlib import *
Y=-237.;N=A(.764,0,-.645);UPN=A(.645,0,.764)
def plate(pts,o,u,v,t,e=1.,r=6,**k):return prism(pts,Fr3(o,u,v),0,t,e,r,**k)
def mount(h=1.2):
 C=Cast((90,-372,-172),(262,-104,84),h);ay=A(0,1,0);ax=A(1,0,0);az=A(0,0,1)
 C.add(prism([(174,-92),(240,-92),(240,-20),(230,-9),(174,-9)],Fr3((0,Y,0),ax,az),-47,47,5,9),0)                                                     # pressed inner box round the rubber
 C.add(box((241,Y,-46),(3,21,15),2.9),6);C.cut(box((246,Y,-46),(2.6,14,8),2.4),4)              # its dent
 C.cut(box((225,Y,-84),(26,60,5),2),2)                                                      # gap where the rubber shows, between box and tray
 for s in(1,-1):                                                                             # cheeks folded over both sides
  g=Fr3((0,Y+s*50,0),ax,az);C.add(prism([(176,-100),(236,-100),(252,-84),(252,-58),(243,-12),(226,-6),(182,-6),(172,-30)],g,-3,3,1.2,7),2)
 T=lambda z:A(0,0,z)
 g=Fr3((0,Y,0),ax,ay);C.add(prism([(164,-39),(252,-46),(252,46),(164,39)],g,-107,-101,1.6,7),1) # tray with the stud
 C.add(box((250.5,Y,-91),(2.6,45,15),2.4),4)                                                # its rim turned up at the outer edge
 C.add(cyl((213,Y,-108.6),(213,Y,-100),28,1.2),2);C.cut(cyl((213,Y,-111),(213,Y,-107.2),25,.6),.8) # ring pressed round the stud
 C.add(cyl((213,Y,-111),(213,Y,-100),9,1),2)
 u=A(.866,0,.5);o=A(163,Y,-92);w=np.cross(u,ay);w=w if w[2]<0 else -w                        # long bar with a rivet at each end
 g=Fr3(o,ay,u);sg=1 if np.dot(np.cross(ay,u),w)>0 else -1
 C.add(prism([(-80,-16),(80,-16),(80,18),(42,24),(-42,24),(-80,18)],g,*sorted((0,sg*6)),1.4,15),2)
 for s in(1,-1):q=o+ay*s*63+w*6;C.add(cyl(q-w*4,q+w*3.4,10.5,1.6),.8)
 t=A(.42,0,.906);o=A(176,Y,-12);w=A(.906,0,-.42);g=Fr3(o,ay,t);sg=1 if np.dot(np.cross(ay,t),w)>0 else -1 # tab on top: a hole between two rivets
 C.add(prism([(-41,-14),(41,-14),(41,48),(-41,48)],g,*sorted((0,sg*6)),1.4,11),5)
 for s in(1,-1):q=o+ay*s*25+t*28+w*6;C.add(cyl(q-w*4,q+w*3.2,10.5,1.6),.8)
 q=o+t*30;C.cut(cyl(q-w*8,q+w*12,5.6,.3),.4)
 # leg with two bolts, from the front side of the box onto the block's slope
 P0=A(146,0,2);g=Fr3(P0,ay,UPN);sg=1 if np.dot(np.cross(ay,UPN),N)>0 else -1
 C.add(prism([(-360,-24),(-313,-24),(-300,-6),(-284,8),(-284,72),(-306,86),(-318,97),(-360,97)],g,*sorted((0,sg*5)),1.,6),1)
 C.add(box(P0+UPN*98+N*5+A(0,-339,0),(2.4,20,6),1.6,UPN,ay),3)                              # its turned-up edge
 G=[]
 for i in range(17):                                                                         # and the swept wall that joins it to the box
  t=i/16;a=P0+ay*-312+UPN*(-14+t*100)+N*3;b=A(188+t*22,-289,-66+t*62);m=(a+b)/2+N*7+ay*4;G.append([bez([a,m,b],k/5) for k in range(6)])
 C.add(skin(G,3.4),4)
 # curved arm behind, a channel, one bolt
 Q=A(195,-131,62.5);b=[A(204,-186,-34),A(212,-176,-4),A(214,-164,26),A(205,-150,50),Q+N*4+A(0,-4,0)]
 b=[bez(b,k/14) for k in range(15)]
 C.add(pipe(b,16.5),3);C.cut(pipe(np.array(b)+A(13,8,-6),13.5),2.5)
 C.add(cyl(Q,Q+N*5,15.5,1),4)
 C.cut(cyl(Q-N*60,Q,40,.3),.3)                                                               # flat on its seat
 C.cut(prism([(-372,-60),(-306,-60),(-306,120),(-372,120)],g,*sorted((0,-sg*50)),.3,1),.3)
 for q in(A(195,-341,61),A(146,-339,2),Q):C.cut(cyl(q-N*8,q+N*24,6.4,.3),.4);C.cut(cyl(q+N*5,q+N*40,13,.4),.6)
 return C
def bez(P,t):
 P=[p for p in P]
 while len(P)>1:P=[a*(1-t)+b*t for a,b in zip(P,P[1:])]
 return P[0]
if __name__=='__main__':save('enginemount',mount(float(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1][0]!='-' else 1.2),(1800,600,360,140),(.25,.8,2.2,4.5),small=60.)

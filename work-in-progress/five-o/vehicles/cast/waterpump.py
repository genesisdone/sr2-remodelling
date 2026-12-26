"""python cast/waterpump.py [h] : body of the short water pump 5W7Z-8501-AA, one casting, after waterpump_new (PICT1161), water_pump2, _0 and _1. Axis in the origin, z out of the engine, z 0 on the mounting face.
Places of bosses, plug and tabs worked out from PICT1161 with the circle through its four bolt bosses (64 mm radius) as the measure."""
import sys;sys.path.insert(0,'.')
from castlib import *
from math import cos,sin,pi,radians
H=[radians(q) for q in(184,287,395,459)];rl=9.5
def edge(a):
 r=59.
 for h in H:
  d=abs((a-h+pi)%(2*pi)-pi);r=max(r,64*cos(d)+(rl**2-(64*sin(d))**2)**.5 if d<.146 else 59+4.6*max(0,1-(d-.14)/.17)**1.5)
 return r
def rev(Q,e=1.):return turned((0,0,0),(0,0,1),Q,e)
def body(h=1.):
 C=Cast((-80,-80,-20),(80,80,64),h);F=Fr3((0,0,0));P=lambda a,r,z:(r*cos(a),r*sin(a),z)
 th=np.linspace(0,2*pi,140,endpoint=False);C.add(prism([(edge(q)*cos(q),edge(q)*sin(q)) for q in th],F,-1,7.6,1.6),0)
 C.add(rev([(0,-17),(54,-17),(54,-9.5),(51.6,-9.5),(51.6,-5.5),(54,-5.5),(54,2),(0,2)],.2),0);C.cut(rev([(0,2.6),(49,2.6),(49,30),(0,30)],2.),1.2)                     # insert in the block; ring sunk inside the rim
 C.add(rev([(0,0),(46,0),(44,2.2),(38,4.2),(33.6,8),(29.6,16),(26.4,28),(23.6,42),(22.6,52),(22.5,58.6),(0,58.6)],.2),1.5) # bell of the neck, flaring out into the floor
 for a,far in [(h_,1) for h_ in H]+[(radians(212),0),(radians(340),0)]: # ribs: the long ones run into the bolt bosses, the short ones down on the rim
  g=Fr3((0,0,0),(cos(a),sin(a),0),(0,0,1));C.add(prism([(16,57.6),(25.6,57.6),(56,21),(60,19),(60,0),(16,0)] if far else [(16,57.6),(25.6,57.6),(51,10),(54,7),(54,0),(16,0)],g,-2.6 if far else -2.9,2.6 if far else 2.9,1.3),5)
 for a in H:C.add(cyl(P(a,64,-1),P(a,64,22),rl,.9),3.5)
 a=radians(256);C.add(cyl(P(a,43.5,0),P(a,43.5,24),16,1.2),3.5);C.cut(cyl(P(a,43.5,19.6),P(a,43.5,40),11.1,.2),.5)
 for t,s in((171,-1),(406,1)): # two square tabs beside bolt bosses
  a=radians(t);g=Fr3((0,0,0),(cos(a),sin(a),0),(-sin(a),cos(a),0));C.add(prism([(48,-7),(67,-6),(67,6),(48,7)],g,-1,9.4,1.4,2),3)
 C.cut(cyl((0,0,-30),(0,0,-9),28,1),1);C.add(cyl((0,0,-17),(0,0,-6),7.5,.8),1)
 return C
if __name__=='__main__':save('waterpump',body(float(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1][0]!='-' else 1.),(1900,820,330,120),(.25,.8,2.2,4.5),small=40.)

"""python cast/startercase.py [step] --save : drive end of the starter 6W1T-11000-AA in one casting: cone, flange with three bolt lobes, barrel, seat of the solenoid with the lever's boss. Local axes: z from the flange backwards along the shaft.
Off full_starter2007, full_starter, full_solenoid, starter1; drum 78 mm (workshop manual)."""
import sys;sys.path.insert(0,'.')
from castlib import *
import numpy as np
r_=np.radians;EA=(92.5,175,249.4)
def case(h=1.):
 t=r_(-160);u=A(np.cos(t),np.sin(t),0);z=A(0,0,1);v=np.cross(z,u);S=u*65
 C=Cast((-102,-68,-52),(56,68,66),h)
 C.add(cyl(A(0,0,2),A(0,0,61),39.4,1.),0)                                                      # barrel
 C.add(cyl(A(0,0,0),A(0,0,5.6),43,1.6),3)
 for c in EA:
  a=r_(c);w=A(np.cos(a),np.sin(a),0);q=w*51;C.add(cap(q*.62+z*3,q+z*3,13,8.5),6);C.add(cyl(q,q+z*24,9.6,1.6),5);C.add(cap(w*38+z*5,w*38+z*30,9,3),8) # bolt lobes run back into the barrel
 C.cut(cyl(A(0,0,-9),A(0,0,-.0),200,.1),0) if 0 else None
 g=Fr3(S,u,v)
 C.add(prism([(-34,-17),(8,-22),(24,-14),(24,14),(8,22),(-34,17)],g,8,46,3.5,9),8)               # seat of the solenoid
 C.add(cap(S+z*12+u*2,S+z*30+u*2,13,18),7)                                                      # rounded tip that covers the lever
 C.add(cyl(S+z*34,S+z*46,25,2),5)
 for s in(1,-1):C.add(cap(S+u*4*s+v*s*19+z*12,S+u*4*s+v*s*19+z*42,5,6),4)                      # ribs of the two screws
 q=S+u*6+z*24;C.add(cyl(q+v*8,q-v*24,9.6,1.4),5);C.cut(cyl(q-v*18,q-v*30,6,.5),.6)              # boss of the lever's pin
 C.add(box(u*36+z*30,(10,13,24),3,u,v),9)                                                       # neck between seat and barrel
 C.cut(box(A(0,0,-50),(200,200,50),.3),.3)                                                     # the flange bears flat on the bell; only the cone goes in
 for a,b,r0,r1 in((0,-12,31.5,29.),(-9,-41,29.4,12.5)):C.add(cyl(A(0,0,a),A(0,0,b),r0,3,r1),7)  # cone that reaches into the bell
 C.add(cyl(A(0,0,-30),A(0,0,-48),11,2.2),5)                                                    # nose with the shaft's bearing
 for j in range(9):
  a=.2+j*2*np.pi/9;w=A(np.cos(a),np.sin(a),0);n=np.cross(z,w);C.add(prism([(20,3),(38.5,3),(38.5,-7),(34.5,-12),(21,-36),(12,-36)],Fr3((0,0,0),w,z),-1.7,1.7,1.,2),1.2) # ribs
 for c in EA:a=r_(c);q=A(np.cos(a),np.sin(a),0)*51;C.cut(cyl(q-z*9,q+z*40,5.,.3),.4)
 return C
if __name__=='__main__':save('startercase',case(float(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1][0]!='-' else 1.),(2300,750,360,140),(.22,.7,2.,4.5),small=45.)

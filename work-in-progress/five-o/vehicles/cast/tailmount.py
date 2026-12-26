"""python cast/tailmount.py --save : gearbox mount 3W1Z-6068-BA (shop_3w1z6068ba_1, _2; 51.5 high, holes 141.22 and studs 68.83 apart: Anchor 3038). The pressed channel with its bent skirts and the rubber block vulcanised between it and the flat plate. Local: z = 0 at the housing, going down negative."""
import sys;sys.path.insert(0,'.')
from castlib import *
def cup(h=.8):
 C=Cast((-67,-39,-54),(67,39,-10),h);X,Y,Z=np.eye(3)
 q=[(-33.6,-51.5),(33.6,-51.5),(34.4,-13),(-34.4,-13)];g=Fr3((0,0,0),Y,Z);C.add(prism(q,g,-62.5,62.5,.7,6),0)
 q=[(-30.6,-48.3),(30.6,-48.3),(31.6,0),(-31.6,0)];C.cut(prism(q,g,-80,80,.2,3.4),.4)
 for s in(-1,1):
  for t in(-1,1):C.cut(prism([(s*42,-32),(s*42,0),(s*70,0),(s*70,-32)] if s*1>0 else [(s*70,-32),(s*70,0),(s*42,0),(s*42,-32)],Fr3((0,t*33,0),X,Z),-9,9,.2,.1) if 0 else box((s*66,t*34,-14),(20,8,11),1,unit((1,0,-s*.75)),Y),.6) # skirts are cut back at the four corners
 for x in(-34.4,34.4):C.add(cyl((x,0,-52.6),(x,0,-49),9.6,.6),2.2)                                  # raised rings the studs are pressed into
 return C
def rubber(h=1.2):
 C=Cast((-64,-36,-52),(64,36,-1),h);C.add(box((0,0,-26.5),(58,29.6,23.2),4.5),0);C.add(box((0,0,-6),(66*.92,31,2.6),2),5) # spreads out where it is bonded to the plate
 for s in(-1,1):C.cut(cap((s*70,-40,-24),(s*70,40,-24),15,15),4)                                     # sides drawn in between the two steels
 C.cut(box((0,0,-25),(15,60,5),4.4),1.6)                                                             # slot through the middle
 return C
if __name__=='__main__':
 save('mountcup',cup(),(560,240,110,60),(.15,.4,.8,1.),small=30.);save('mountrubber',rubber(),(420,180,80,36),(.25,.8,2.,4.),small=30.)

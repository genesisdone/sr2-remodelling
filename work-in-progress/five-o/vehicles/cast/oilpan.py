"""python cast/oilpan.py [step] --save : pressed oil pan 3W7Z-6675-BC with its flange, tabs and drain pocket, off shop_3w7z6675bc_1, _4, bb_1, bb_2 and oil_pan1; 540 x 279 x 163 mm (Spectra FP47A).
Engine axes, y to the rear, driver's side x+. Joint face at z = -81."""
import sys;sys.path.insert(0,'.')
from castlib import *
RAIL=-81.;Y0=-272.
DY=[-251,-224,-190,-70,-52,-24,-16,40,50,80,94,110,160,236,251];DD=[54,60,62,66,70,73,75,101,110,152,160,162,163,163,161] # depth of the floor along the pan
YS=np.linspace(-262,262,400);k=np.hanning(15)[1:-1];k/=k.sum();DS=np.convolve(np.pad(np.interp(YS,DY,DD),7-1,mode='edge'),k,'valid')
WALL=[(-64,-251),(64,-251),(78,-237),(100,-237),(116,-222),(117,-90),(119,60),(119,196),(116,232),(104,246),(-104,246),(-116,232),(-119,196),(-119,60),(-117,-90),(-116,-222),(-100,-237),(-78,-237)] # upright wall seen from below: the corners stand back so that the bolts can be reached
FL=[(-122,-262),(122,-262),(132,-252),(132,232),(122,262),(-122,262),(-132,232),(-132,-252)]
PB=[(s*128,y) for s in(1,-1) for y in(-424,-322,-224,-125,-43)]+[(105,-514),(57,-522),(51,-11),(-105,-514),(-57,-522),(-51,-11)]
def tub(lean=.075,r0=11.,r1=30.):
 "Inside of the walls and above the floor; walls lean inwards going down, the floor runs into them over a radius that grows with the depth."
 W=np.array(WALL,float)
 def f(P):
  x,y,z=P;y=y-Y0;d=poly2(x,y,shrink(W,9.))-9.;dep=RAIL-z;wall=(d+lean*np.maximum(dep,0))/np.sqrt(1+lean**2)
  D=np.interp(y,YS,DS);sl=np.interp(y,YS,np.gradient(DS,YS))
  rise=np.clip((y-120)/110,0,1);step=6.*rise*(1/(1+np.exp(-np.clip(x/3.,-30,30))))                       # the sump's floor is folded lengthwise: one half lies lower towards the rear
  D=D+step-2.2*np.exp(-((y+128)/7.)**2)*0+4.*np.exp(-((y+118)/8.)**2)                                       # pressed ridge across the shallow half
  fl=(dep-D)/np.sqrt(1+sl**2);r=np.clip(r0+(D-70)/90*(r1-r0),r0,r1);a,b=wall+r,fl+r
  return np.minimum(np.maximum(a,b),0)+np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2)-r
 return f,(A(-122,-530,-256),A(122,-20,-76))
def pan(h=1.8):
 C=Cast((-144,-542,-256),(144,-2,-78),h);g=Fr3((0,Y0,0));C.add(tub(),0)
 C.cut(box((0,Y0,-70),(200,300,RAIL+70+0. if 0 else 11.),.1),0)                                            # flat on top
 C.add(prism(FL,g,RAIL-5,RAIL,1.2,9),2.6)                                                                   # flange
 for x,y in PB:C.add(cyl((x,y,RAIL-5.6),(x,y,RAIL),9.8,1.),5)                                               # an eye for every bolt
 for x,y in((-131,-470),(-131,-376),(-131,-172),(131,-470),(131,-274),(131,-84)):C.add(box((x,y,RAIL-4),(4.5,9,4),1.4),2) # small tabs between them
 C.cut(box((116,-100,-240),(26,28,74),9,(1,0,0),(0,1,0)),9)                                                                 # pocket of the drain plug in the side of the sump
 C.add(cyl((78,-100,-219),(92.5,-100,-219),16,2),4)                                                        # raised seat round its hole
 for s in(1,-1):C.cut(cap((s*66,-13,-104),(s*66,-30,-226),14,14),12)                                        # upright grooves in the rear wall
 return C
if __name__=='__main__':save('oilpan',pan(float(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1][0]!='-' else 1.8),(2500,850,400,150),(.28,.9,2.6,5.5),small=80.)

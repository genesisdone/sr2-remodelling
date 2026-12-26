"""python cast/altshell.py blocks|plug|boot : the cast and moulded bodies of the 200 A police alternator 4W7Z-10346-AA after alternator200_back (.587 mm a point, by the 145 mm shell), _grille (.206), _plug, _boot, _hooks.
plug and boot in the rear face's own frame (x to the right seen from behind, y up, z out of the shell); blocks in the front frame of the alternator (z forward)."""
import sys;sys.path.insert(0,'.')
from castlib import *
from math import cos,sin,pi
D=np.deg2rad
def blocks(h=.8):
 C=Cast((-80,-96,-67),(80,60,-20),h);g=Fr3((0,0,0));arc=lambda r,a0,a1,n=13:[(r*sin(a),-r*cos(a)) for a in np.linspace(a0,a1,n)]
 C.add(prism([(-47,-50)]+[(x,y-5.5) for x,y in arc(65.2,-.76,.76)]+[(47,-50),(30,-44),(-30,-44)],g,-36,-23.3,1.8,1.5),0)   # web between the hooks follows the shell
 for s in(1,-1):
  L=A((48,45.4),(48,28),(58,8),(64,-6),(69,9),(73,29),(73,45.4))*(s,1);C.add(prism(L,g,-64,-24,2.4,3),0);C.cut(cap((s*76,34,-44),(s*76,8,-44),6.4,4),3)
  C.add(prism(A((18,-62),(44,-46),(63.4,-28),(62.4,-46),(59,-79),(36,-79))*(s,1),g,-46,-26.2,2.6,3),4);C.add(cyl((s*47,-78,-47.9),(s*47,-78,-24.7),12.6,1.5),5)  # leg and the round hook
  C.cut(prism(A((33,-62),(47,-52.5),(57,-43),(56.4,-61),(52,-64),(40,-65))*(s,1),g,-30.4,-10,1.6,3.4),2.4)                     # sunk panel of the leg
  C.cut(cyl((s*47,-78,-60),(s*47,-78,-10),5.9,.2),.8);C.cut(prism(A((41.1,-78),(52.9,-78),(53.6,-99),(40.4,-99))*(s,1),g,-60,-10,.2),.8)
 return C
def plug(h=.55):
 "Black seat of the plug: round-cornered shroud, wide mouth to the back, a key across the middle (alternator200_plug.png). z = 0 on the wall."
 C=Cast((-16,-13,-2),(16,13,34),h);g=Fr3((0,0,0));q=lambda a,b:[(-a,-b),(a,-b),(a,b),(-a,b)]
 C.add(prism(q(13.6,10),g,0,31,1.4,4.2),0);C.add(prism(q(14.8,11.2),g,0,7,1.4,4.6),2);C.cut(prism(q(10.9,7.3),g,15.6,50,1.,3),1.2);C.add(box((0,-.4,20),(7.6,2.6,6),1.7),1.4)
 for s in(-1,1):C.cut(cap((s*7,11.4,18),(s*7,11.4,33),1.8),.8)                                              # two grooves for the latch
 return C
def boot(h=.7):
 "Black rubber boot of the battery cable: round foot on the post, flat neck with two cross ridges, thick collar with its groove. Foot in the origin, neck along y."
 C=Cast((-18,-16,-5),(18,52,26),h);C.add(cyl((0,0,-3),(0,0,20.6),12.2,2.4),0);C.add(prism([(-10.6,0),(10.6,0),(10.6,31),(-10.6,31)],Fr3((0,0,0)),2.4,18.8,2.6,1.5),4)
 for y in(15.6,20.4):C.add(box((0,y,10.6),(11.3,1.,8.9),.9),1.)
 Y=lambda y0,y1,r,e,r2=None:cyl((0,y0,10.6),(0,y1,10.6),r,e,r2);C.add(Y(25.6,36,13.2,1.),1.);C.add(Y(34,39.6,14.9,1.8,14.4),1.4);C.add(Y(38,47.6,11.8,2,11),1.4);C.cut(Y(45.4,60,6.4,.3),1)
 return C
def tri(h=.42):
 "Three-cornered field between the grille and the rivet, its rounded ridge running round the hole (alternator200_grille.png). z = 0 at the level of the grille frame."
 C=Cast((-34,-22,-5),(-4,22,8),h);g=Fr3((0,0,0));C.add(prism([(-29,-3),(-12,-16.5),(-7.6,-16.5),(-7.6,16.5),(-12,16.5),(-29,3)],g,-3.4,3.2,.6,2.5),0)
 Q=[(-7.8,-17.6,4),(-24.6,-6,4)]+[(-24-6.2*cos(t),-6.2*sin(t),4) for t in np.linspace(-1.1,1.1,7)][::1 if 0 else 1]+[(-24.6,6,4),(-7.8,17.6,4)];Q[2:-2]=sorted(Q[2:-2],key=lambda q:q[1]);C.add(pipe(Q,1.15),1.6)
 C.cut(cyl((-24,0,-1.6),(-24,0,20),2.9,.2),.7);return C
if __name__=='__main__':
 {'tri':lambda:save('altregtri',tri(),(300,130,56,24),(.12,.4,1.,2.),small=14.),'blocks':lambda:save('altblocks',blocks(),(860,430,120,60),(.3,.8,2.,4.),small=40.),'plug':lambda:save('altplug',plug(),(330,130,56,24),(.2,.5,1.,2.),small=20.),'boot':lambda:save('altboot',boot(),(560,260,110,50),(.25,.6,1.4,3.),small=20.)}[sys.argv[1]]()

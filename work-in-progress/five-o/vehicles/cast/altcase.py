"""python cast/altcase.py front|rear [h] : the two cast housings of the 200 A police alternator 4W7Z-10346-AA, each one body, after alternator200_front, _side, _ears, _back, _plug, _grille.
Envelope by the published sizes (209 long, 180 over the ears, hooks 74 apart by the bracket page, pulley 61); inside it off the photos: front .26 mm, side .285 mm, back .269 mm a point of the pictures drawn 760 high.
front: a = x, b = up, c = forward, c 0 where the core begins (y -509.3). rear: a = -x, b = up, c = to the back, c 0 where the core ends (y -466)."""
import sys;sys.path.insert(0,'.')
from castlib import *
from math import cos,sin,pi
D=np.deg2rad;T0=D(4.5) # the four long screws stand turned by 4.5 degrees against ears and hooks (alternator200_front)
def cylc(P):a,b,c=np.broadcast_arrays(*P);return np.hypot(a,b),np.arctan2(b,a),c
def rev(Q,e=1.):return turned((0,0,0),(0,0,1),Q,e)
def ring_(f,m,c0,c1):return f,(A(-m,-m,c0),A(m,m,c1))
wrap=lambda t:(t+pi)%(2*pi)-pi
F0=Fr3((0,0,0));at=lambda t:Fr3((0,0,0),(cos(t),sin(t),0),(-sin(t),cos(t),0)) # u outward, v round, w along
def front(h=1.):
 C=Cast((-92,-124,-36),(92,92,38),h)
 C.add(rev([(77,-1),(77,15),(75.4,21.5),(71.6,28),(65.6,33.4),(63.6,34.5),(52.6,34.5),(52.6,28.4),(62,27.6),(67.6,21),(70.9,13),(70.9,-1)],.6),0)
 for k in range(4):
  t=T0+k*pi/2;g=at(t);L=[(56,-15.5),(74,-13),(84,-10),(89.6,-4.6),(89.6,4.6),(84,10),(74,13),(56,15.5)]                    # eye of a long screw, its flanks run out into the shoulder
  C.add(prism(L,g,-1,30.5,1.6,2.4),5);C.add(prism([(17,-9.8),(57,-9.8),(57,9.8),(17,9.8)],g,25.4,34.3,1.2),1.4)            # one of the four spokes
 C.add(cyl((0,0,22),(0,0,33.4),26.5,1.),2)
 for k in range(4):
  for j in range(4):t=T0+k*pi/2+D(18+18*j);C.add(prism([(25,-1.25),(55,-1.25),(55,1.25),(25,1.25)],at(t),22.6,31.6,.7),1.2) # thin vanes in the openings
 # slanted louvres round the shoulder, seven between two eyes; cut before the blocks stand on it, which are solid (alternator200_front)
 def louvre(P):
  r,t,c=cylc(P);q=np.mod(t-T0+(33-c)*.0105,pi/2);n=np.clip(np.round((q-.40)/.128),0,6);w=np.abs(q-.40-.128*n)*r*.86-2.05;return capt(np.maximum(w,64.6-r),np.maximum(10.5-c,c-60),1.4)
 C.cut(ring_(louvre,80,9,40),.7)
 # blocks for the bracket, legs with their hooks for the long bolts, the web between them (made for the earlier shell 1.17 times smaller)
 s_=1.17;z=lambda q:q*s_+41.06;arc=lambda r,a0,a1,n=13:[(r*sin(a),-r*cos(a)) for a in np.linspace(a0,a1,n)];M=lambda q:np.asarray(q,float)*s_
 C.add(prism([(-55,-58.5)]+[(x,y-6.4) for x,y in arc(76.3,-.76,.76)]+[(55,-58.5),(35,-51.5),(-35,-51.5)],F0,z(-36),z(-23.3),2.,1.8),1)
 for s in(1,-1):
  L=M(A((48,45.4),(48,28),(58,8),(64,-6),(69,9),(73,29),(73,45.4))*(s,1));C.add(prism(L,F0,z(-64),z(-24),2.8,3.5),2.5);C.cut(cap((s*89,39.8,z(-44)),(s*89,9.4,z(-44)),7.5,4.7),3.5)
  C.add(prism(M(A((18,-62),(44,-46),(63.4,-28),(62.4,-46),(59,-79),(36,-79))*(s,1)),F0,z(-46),z(-26.2),3,3.5),4.7);C.add(prism([(s*55+15.*cos(q),-91.3+15.*sin(q)) for q in np.arange(16)*pi/8],F0,z(-47.9),z(-24.7),.5),4)
  C.cut(prism(M(A((33,-62),(47,-52.5),(57,-43),(56.4,-61),(52,-64),(40,-65))*(s,1)),F0,z(-30.4),z(-10),1.8,4),2.8)
 C.cut(cyl((0,0,-60),(0,0,13),70.9,.2),.4);C.cut(rev([(0,-40),(70.9,-40),(70.9,13),(67.6,21),(62,27.6),(56,28.6),(56,24),(0,24)],.2),.4) # room for core and fan
 for s in(1,-1):C.cut(prism([(s*55+s*x,y) for x,y in [(7.2,-120)]+[(7*cos(q),-91.3+7*sin(q)) for q in np.arange(9)*pi/8]+[(-7.2,-120)]],F0,z(-60),z(-10),.1),.2);C.cut(cyl((s*71.1,30,-23.3),(s*71.1,60,-23.3),4.2,.2),.4)
 for k in range(4):
  t=T0+k*pi/2;g=at(t);C.cut(prism([(37.6,-4.6),(53,-4.6),(53,4.6),(37.6,4.6)],g,31.2,50,.6,3.4),.4);C.cut(cyl(g(44,0,20),g(44,0,40),2.9,.1),.2);C.cut(prism([(66,-6),(75,-6),(75,6),(66,6)],g,17,50,.8,1.6),.8);C.cut(cyl(g(80.6,0,28.8),g(80.6,0,50),6.6,.2),.4)
 C.add(cyl((33*cos(D(236)),33*sin(D(236)),22),(33*cos(D(236)),33*sin(D(236)),33.4),5.4,.8),2);C.cut(cyl((0,0,10),(0,0,50),9.5,.3),.5);return C
WIN=((126.6,.135),(149,.135),(171,.15),(201.5,.2),(231.5,.2),(260.7,.19),(284,.15),(309.4,.14)) # windows: direction and half their width, alternator200_back
KID=((86,.52),(155,.27),(201,.27),(243,.27),(283,.27),(326,.27))
SEAT=((-47.1,-35.,9.7,66.8),(43,-35.5,9.7,66.8),(32.3,37.7,7.2,67.4))
def rear(h=1.,fins=True):
 C=Cast((-92,-92,-10),(92,92,70),h);pn=lambda x,y:(13.6+x*cos(.223)+(y+0)*sin(.223),60-x*sin(.223)+(y+0)*cos(.223)) # the niche of the plug stands along the radius, 12.8 degrees over (alternator200_back)
 full=[(77,0),(77,9),(75.8,10.4),(75.8,34),(74,37),(74,51),(71.4,57.6),(65.6,62.6),(60,64),(0,64),(0,0)];C.add(rev(full,.4),0)
 half=lambda t,m,w:np.abs(wrap(t-m))-w                                        # sector round the direction m
 # finned half: between the fins the shell lies deeper
 low=np.array([(0,64),(46.6,64),(50,59.4),(62,55.4),(67,50),(69.6,42),(70,34),(80,33),(80,-9),(0,-9)],float)
 def gaps(P):
  r,t,c=cylc(P);x=np.mod(t-D(112)+D(3.7),D(7.4))-D(3.7);w=1.5-np.abs(x)*r;F=poly2(r,c,low);w=w if fins else -9.;return np.maximum(np.maximum(w,-F),np.maximum(half(t,D(208),D(97))*r,33.5-c))
 C.cut(ring_(gaps,78,33,70),.9)
 C.cut(ring_(lambda P:-poly2(radius(P,(0,0,0),(0,0,1),77.2),P[2],np.array([(0,65.2),(57,65.2),(66,62),(73,55.5),(76.4,46),(77.2,34),(77.2,-5),(0,-5)])),80,33,72),.4)
 # slots with the winding behind, all the way round; the bars between them stand on in the fins
 def slots(P):
  r,t,c=cylc(P);p=D(7.4);x=np.abs(np.mod(t-D(112),p)-p/2);return capt(np.maximum((x-p/2)*r+2.1,64-r),np.maximum(10.2-c,c-32.6),1.2)
 C.cut(ring_(slots,79,9,34),.7)
 # smooth raised field of the regulator with its rounded shoulder
 A_=[(66*cos(t),66*sin(t)) for t in np.linspace(D(-50),D(110),24)]+[(25*cos(t),25*sin(t)) for t in np.linspace(D(104),D(-40),10)];C.add(prism(A_,F0,50,65.4,1.6,2),1)
 for k in range(4):
  t=pi-T0-k*pi/2;g=at(t);x=cos(t)>.7;C.add(prism([(60,-13),(76,-10),(83,-8.6),(88,-4),(88,4),(83,8.6),(76,10),(60,13)],g,-8 if not x else -8,9.5 if not x else 30,1.2,2),3.5)
 for m,w in KID:C.add(prism([(q*cos(t),q*sin(t)) for q,s in((14.6,1),(24.4,-1)) for t in D(m)+s*np.linspace(-w-.08,w+.08,7)],F0,60,65.,.5,1.4),.6)
 for t in(114,138,160,186,217,246,272,297,322):C.add(pipe([(q*cos(D(t)),q*sin(D(t)),64.3) for q in(23.5,36,47.4)],1.35),.8)      # ridges between the windows
 C.add(pipe([(47.4*cos(t),47.4*sin(t),64.2) for t in np.linspace(D(114),D(322),40)],1.3),.8)
 for x,y,r,c in SEAT:C.add(cyl((x,y,54),(x,y,c),r,1.),2.5)
 C.add(cyl((48,-14.3,56),(48,-14.3,66.6),4.6,.8),1.5);C.add(cyl((-25.4,60.7,34),(-25.4,60.7,62),14.6,1.2),2.5);[C.add(prism([pn(s*18.8+x,y) for x,y in((-2.4,-10),(2.4,-10),(2.4,13),(-2.4,13))],F0,42.4,65.6,1.2,1.6),1.6) for s in(-1,1)]
 e=unit(A(-sin(.25),cos(.25)));q=lambda a,b:(38.7+a*e[1]+b*e[0],11.6-a*e[0]+b*e[1]) # frame of the grille window: b along it, a towards the edge
 R_=[q(-7.2,-15.4),q(-25,-4.4),q(-29.4,0),q(-25,4.4),q(-7.2,15.4)];R_=[(x,y,65.4) for x,y in path_(R_)];C.add(pipe(R_,1.25),1.)                       # ridge round the rivet, open to the window
 # taken out
 C.cut(rev([(0,-20),(70.9,-20),(70.9,34),(65,36.5),(62,50),(56,55),(0,55)],.4),.4)
 for m,w in WIN:C.cut(prism([(q_*cos(t),q_*sin(t)) for q_,s in((32,1),(45,-1)) for t in D(m)+s*np.linspace(-w,w,5)],F0,52,80,.3,1.4),.5)
 for m,w in KID:C.cut(prism([(q_*cos(t),q_*sin(t)) for q_,s in((16.4,1),(22.4,-1)) for t in D(m)+s*np.linspace(-w,w,5 if w>.4 else 3)],F0,61.6,80,.3,2.),.4)
 C.cut(prism([q(-6,-15.8),q(6,-15.8),q(6,15.8),q(-6,15.8)],F0,58.6,80,.3,1.),.5);C.cut(cyl((*q(-24,0),62.6),(*q(-24,0),80),2.5,.2),.4)
 C.cut(prism([pn(x,y) for x,y in((-16.4,-21),(16.4,-21),(16.4,21),(-16.4,21))],F0,43,79,1.6,2.4),.8)                                 # niche of the plug, open to the top
 for x,y,r,c in SEAT:C.cut(cyl((x,y,c-2.2),(x,y,80),5.2,.2),.3)
 C.cut(cyl((48,-14.3,62),(48,-14.3,80),2.2,.2),.3)
 for k in range(4):g=at(pi-T0-k*pi/2);C.cut(cyl(g(80.6,0,-20),g(80.6,0,6),3.1,.1),.2)
 return C
def path_(Q,n=7):
 "Corners of a run rounded off."
 Q=np.asarray(Q,float);o=[Q[0]]
 for a,b,c in zip(Q,Q[1:],Q[2:]):
  for t in np.linspace(0,1,n):p0=b+(a-b)*.45;p1=b+(c-b)*.45;o.append((1-t)**2*p0+2*t*(1-t)*b+t*t*p1)
 return np.array(o+[Q[-1]])
if __name__=='__main__':
 w=sys.argv[1];h=float(sys.argv[2]) if len(sys.argv)>2 else 1.1
 if w=='front':save('altfront',front(h),(4150,1300,680,240),(.25,.8,2.2,4.5),small=40.)
 elif w=='rear':save('altrear',rear(h),(4640,2000,800,260),(.25,.8,2.2,4.5),small=40.)      # with its fins, for the two far levels
 else:save('altrear1',rear(h,False),(3900,1450,700,260),(.25,.8,2.2,4.5),small=40.)          # the two near levels: the fins are pieces of their own, clean blades (beltparts altfins)

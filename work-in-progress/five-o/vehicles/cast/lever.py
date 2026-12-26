"""python cast/lever.py plate|cam : cable lever on the front end of the throttle shaft, local axes of enginetop.T_ (x to the mouth, y to the rear, z up).
Every place is off six photos solved together (plenum_4611, _4713, _4617, _4647, _4649, _4633; scratch levsolve.py), which agree within about 1.5 mm.
plate = one gold passivated sheet, 2.2 mm: upright plate on the shaft, strap bent over the front with a round eye, stop tab, low tab and the hook of the return spring.
cam = one black moulding: two discs with the cable groove between them, boss for the end of the cable, cup on ribs for the pin of the cruise control cable."""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'cast')
from castlib import *
from sheets import soft
X,Y,Z=np.eye(3);T=2.2;YP=-71.6
def leaf(P,t=T,r=1.,e=.5):
 "Flat piece of sheet through the corners P (points in space, all in one plane)."
 P=np.asarray(P,float);c=P.mean(0);n=np.linalg.svd(P-c)[2][2];u=unit(P[1]-P[0]);u=unit(u-n*(u@n));g=Fr3(c,u,np.cross(n,u));Q=np.array([((p-c)@g.u,(p-c)@g.v) for p in P])
 a=(Q[:,0]*np.roll(Q[:,1],-1)-np.roll(Q[:,0],-1)*Q[:,1]).sum();return prism(soft(Q if a>0 else Q[::-1],np.array(r) if np.ndim(r)==0 else (np.array(r) if a>0 else np.array(r)[::-1]),4),g,-t/2,t/2,e,.0)
flat=lambda Q,y=YP:[(x,y,z) for x,z in Q]
def plate(h=.5):
 C=Cast((102,-106,-39),(172,-48,48),h)
 C.add(leaf(flat([(113.8,-21),(115.8,-8),(120.6,0),(118.4,12),(112.9,24.4),(124.8,28.4),(136,10.8),(140.5,11.4),(151,25),(145.4,29.5),(144.2,39),(151,36.6),(157,36.8),(162.5,34),(166,27.5),(166,-15),(160,-23),(146,-26),(128,-25)]),r=[2,4,6,8,.4,.4,8,8,3,3,.6,5,8,8,8,3,10,14,10]),0)
 S1l,S1h,S2h,S2l=A(112.9,YP,25.2),A(124.8,YP,29.4),A(136.0,-98.9,37.0),A(124.4,-98.9,31.0)
 C.add(leaf([S1l,S1h,S2h,S2l],r=.3),2.6)                                                                                                                                    # strap over the front
 a=np.linspace(0,1,9);c=A(134.6,-98.9,21.);w=unit(S2h-S2l);d=unit(A(.36,0,-.93));C.add(leaf([S2l,S2h,*[c+7.*(w*np.cos(np.pi*k)+d*np.sin(np.pi*k)) for k in a]],r=[.3,.3]+[2.4]*9),2.6)      # its end hangs down, round about the eye
 C.add(leaf([(144.2,YP,27.4),(144.2,YP,38.6),(143.4,-59,38.6),(143.4,-54.2,33.6),(143.4,-54.2,27.4)],r=[.3,.3,3,3,2.4]),3.4)                                                  # stop tab
 C.add(leaf([(115.2,YP,-9.4),(115.0,YP,-20.6),(111.8,-57.2,-20.6),(111.8,-57.2,-10.2)],r=[.3,.3,3,3]),3.)                                                                     # low tab
 C.add(leaf([(165,y,z) for y,z in((-71.6,-7.4),(-66.4,-7),(-64,-9.4),(-64,-15.4),(-65.4,-17),(-67,-15.6),(-67.2,-13),(-69,-11.8),(-71.6,-14.6))],r=[.3,3,2.6,1.4,.8,.8,1.2,1.4,.3]),1.6)  # hook of the spring
 C.cut(cyl(c-Y*4,c+Y*4,3.5,.1),.25);return C
FR=Fr3((0,0,0),X,Z) # w points to the front, so w = -y
def cam(h=.55):
 C=Cast((98,-102,-52),(170,-68,20),h)
 Of=[(104,-36),(122,-38.8),(133,-41),(152,-39.5),(153.8,-32),(163,0),(163,7),(157,12.4),(150.5,9),(146.4,-7.6),(139,-11.5),(121,-12),(110,-15)];Ob=[(104,-37),(122,-40),(133,-42),(152.5,-40.5),(154.4,-33),(163.6,0),(163.6,7),(157,12.6),(149.5,10),(142,-2.5),(121,-3.5),(112,-11)]
 C.add(prism(soft(Ob,[2.4,6,6,5,8,6,6,6,6,8,5,5]),FR,72.8,79.4,.9),0);C.add(prism(soft(Of,[2.4,6,6,5,8,6,6,6,6,8,8,5,5]),FR,77.6,84.8,.9),0)
 core=soft([(118.6,-15),(118.6,-24),(138,-29),(150,-29),(155,-20),(160,-1),(160,8),(153,9),(146,-7),(138,-13)],2.)
 def groove(P):q=poly2(P[0]+0*P[1],P[2]+0*P[1],core);y=-P[1];return np.maximum(np.abs(y-78.4)-(.35+.17*np.clip(q,0,14)),-q)
 C.cut((groove,(A(98,-86,-50),A(170,-71,20))),.6)
 C.add(cyl((157,-72.8,6),(157,-85.2,6),6.2,.8),1.2)                                                        # boss that takes the end of the cable
 C.add(prism(soft([(135.2,-27),(135.2,-37),(140,-44),(148,-44),(152,-39),(152,-27)],[2.4,6,6,6,6,1.6]),FR,82,95.4,.8),.7) # cup for the pin
 C.add(prism([(124,-83.6),(137,-83.6),(137,-95.2)],Fr3((0,0,0),X,Y),-40.6,-28.4,.6),.6)                # rib down one side of it
 C.add(prism([(-83.6,-11.6),(-83.6,-29),(-95.2,-29),(-95.2,-27)][::-1],Fr3((0,0,0),Y,Z),148.6,152,.6),.6)       # and up to the discs on the other
 C.cut(cyl((157,-80.4,6),(157,-88,6),3.6,.3),.3);return C
FS=Fr3((145.4,63,0),-X,Z) # position sensor: u to the head, v up, w to the rear, from the face it is screwed to
def sensor(h=.5):
 "Throttle position sensor F4SZ-9B989-AA, one moulding (shop_f4sz9b989aa_1/_2/_4.png, plenum_4652.png): housing with a round end over the shaft, two long ears with their bushes, plug of an oval section with two ribs and the catch on top. Scale: its two screws, 39.2 mm apart."
 if FS.w[1]<0:raise SystemExit('frame')
 C=Cast((100,55,-34),(200,92,34),h);t=np.linspace(-np.pi/2,np.pi/2,13);D=np.array([(3+14*np.cos(a),14*np.sin(a)) for a in t]+[(-16,14),(-19,11),(-19,-11),(-16,-14)])
 C.add(prism(D,FS,0,21.8,1.5),0)
 for s in(1,-1):
  E=[(5+5.4*np.cos(a),s*19.6+5.4*np.sin(a)) for a in np.linspace(-np.pi/2,np.pi/2,9)]+[(-5+5.4*np.cos(a),s*19.6+5.4*np.sin(a)) for a in np.linspace(np.pi/2,1.5*np.pi,9)]
  C.add(prism(np.array(E)+[4.,0],FS,0,12.4,.8),1.);C.add(prism(np.array([(-3,s*12),(12,s*12),(12,s*17),(-3,s*17)])[::s],FS,0,11,.6),1.4);C.cut(cyl(FS(5.8,s*19.6,20),FS(5.8,s*19.6,-4),3.4,.1),.2)
 G=Fr3(FS(0,0,9.6),FS.v,FS.w);s=1 if G.w@(-FS.u)>0 else -1
 oval=lambda w,q:np.array([((w/2-q/2)*np.sign(np.cos(a))+q/2*np.cos(a),q/2*np.sin(a)) for a in np.linspace(.08,2*np.pi+.08,25)[:-1]])
 w=sorted((s*13,s*39));C.add(prism(oval(24.6,14.4),G,*w,.7),1.2);w=sorted((s*26,s*46));C.cut(prism(oval(20.8,10.6),G,*w,.3),.3)
 for y in(-7,7):C.add(box(FS(-25.5,y,17.2),(9,.8,1.2),.4),.6)
 C.add(box(FS(-29,0,17.2),(2.6,2.,1.3),.4),.5);return C
if __name__=='__main__':
 if 'sensor' in sys.argv:save('sensorbody',sensor(),(560,220,84,34),(.25,.8,1.8,3.),small=30.)
 if 'plate' in sys.argv:save('leverplate',plate(),(600,240,96,44),(.25,.8,1.8,3.),small=30.)
 if 'cam' in sys.argv:save('levercam',cam(),(680,260,96,40),(.25,.8,1.8,3.),small=30.)

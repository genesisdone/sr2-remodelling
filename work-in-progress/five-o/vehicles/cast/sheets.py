"""python cast/sheets.py cable|crash --save : pressed steel brackets as one bent sheet each.
cable = throttle cable bracket (throttle_cable_bracket.png, front_top_in_car.png, head_in_car_left.png; places off the solved camera of head_in_car.png), local axes of enginetop.T_.
crash = guard over the rear of the driver side fuel rail (crash_bracket_top/_side/_on/_rear_on.png; places off the solved camera of manifold_in_car.png), engine axes."""
import sys;sys.path.insert(0,'.')
from castlib import *
X,Y,Z=np.eye(3)
def bends(Q,r,n=5):
 "Bent line through the points Q, corners rounded by r (one or one per corner)."
 Q=np.asarray(Q,float);r=np.broadcast_to(np.asarray(r,float),(len(Q),));o=[Q[0]]
 for i in range(1,len(Q)-1):
  a,b=unit(Q[i-1]-Q[i]),unit(Q[i+1]-Q[i]);h=np.arccos(np.clip(a@b,-1,1))/2;t=min(r[i]/np.tan(h),.48*np.linalg.norm(Q[i-1]-Q[i]),.48*np.linalg.norm(Q[i+1]-Q[i]));p,q=Q[i]+a*t,Q[i]+b*t
  for k in np.linspace(0,1,n):o.append((1-k)**2*p+2*k*(1-k)*Q[i]+k*k*q)
 return np.array(o+[Q[-1]])
def span(L):return np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]
def along_(L,P):
 "For every point: distance along the bent line L in the y-z plane and height over it (left of its run is +)."
 S=span(L);y,z=P[1],P[2];b=s=h=None
 for i,(a,c) in enumerate(zip(L[:-1],L[1:])):
  d=c-a;l=np.linalg.norm(d);d=d/l;u=(y-a[0])*d[0]+(z-a[1])*d[1];v=(z-a[1])*d[0]-(y-a[0])*d[1];t=np.clip(u,-1e9 if i==0 else 0,1e9 if i==len(L)-2 else l);D=(u-t)**2+v*v
  if b is None:b,s,h=D,S[i]+t,np.sign(v+1e-9)*np.sqrt(D)
  else:m=D<b;s=np.where(m,S[i]+t,s);h=np.where(m,np.sign(v+1e-9)*np.sqrt(D),h);b=np.where(m,D,b)
 return s,h
def bbL(L,x0,x1,g=20):return A(x0,L[:,0].min()-g,L[:,1].min()-g),A(x1,L[:,0].max()+g,L[:,1].max()+g)
def sheet(L,O,t,e=.5):
 "Sheet t thick bent along L; O = outline (x, distance along L)."
 q=shrink(ccw_(O),e);x=[o[0] for o in O]
 def f(P):s,h=along_(L,P);return capt(poly2(P[0]+0*s,s,q)-e,np.abs(h)-t/2,e*.9)
 return f,bbL(L,min(x)-2,max(x)+2)
def lip(L,E,side,t,deep,r=3.):
 "Edge of the sheet folded over: E = (distance along L, x of the edge, how far it hangs over there); side = +1 folds over towards +x of the sheet's inside."
 E=np.asarray(E,float)
 def f(P):
  s,h=along_(L,P);x=np.interp(s,E[:,0],E[:,1]);w=np.interp(s,E[:,0],E[:,2]);n=deep*h;return np.maximum(np.maximum(np.abs(P[0]-x)-t/2,np.maximum(-n,n-w)),np.maximum(E[0,0]-s,s-E[-1,0]))
 return f,bbL(L,E[:,1].min()-4,E[:,1].max()+4,30)
def ccw_(O):O=np.asarray(O,float);a=(O[:,0]*np.roll(O[:,1],-1)-np.roll(O[:,0],-1)*O[:,1]).sum();return O if a>0 else O[::-1]
def soft(O,r,n=4):
 "Outline with rounded corners."
 O=np.asarray(O,float);r=np.broadcast_to(np.asarray(r,float),(len(O),));o=[]
 for i in range(len(O)):
  p,c,q=O[i-1],O[i],O[(i+1)%len(O)];a,b=unit(p-c),unit(q-c);h=np.arccos(np.clip(a@b,-1,1))/2;t=min(r[i]/np.tan(h),.48*np.linalg.norm(p-c),.48*np.linalg.norm(q-c))
  for k in np.linspace(0,1,n):o.append((1-k)**2*(c+a*t)+2*k*(1-k)*c+k*k*(c+b*t))
 return np.array(o)
def hole(L,x,s,r,t=8):
 S=span(L);p=A(np.interp(s,S,L[:,0]),np.interp(s,S,L[:,1]));q=A(np.interp(s+1,S,L[:,0]),np.interp(s+1,S,L[:,1]));d=unit(q-p);n=A(0,-d[1],d[0]);c=A(x,*p);return cyl(c-n*t,c+n*t,r,.1)
def cable(h=.8):
 t=2.4;L=bends([(-31,29.7),(-54.5,29.7),(-62,-8),(-88,-54.6),(-111,-54.6)],[0,4,16,5,0]);S=span(L);B=S[-1]-22 # flange on the lugs, plate, arm forward and down, foot on the stud of the manifold
 C=Cast((-140,-116,-64),(44,-26,38),h)
 O=soft([(-47,0),(19,0),(22,20),(19,34),(5,60),(5,72),(-14,76),(-30,80),(-84,B-3),(-104,B+22),(-130,B+22),(-133,B-3),(-49,42),(-47,20)],[7,7,3,8,8,3,8,14,4,9,9,5,12,3])
 C.add(sheet(L,O,t),0)
 C.add(box((6.2,-69,-10),(1.3,11,17),.6),2.);C.add(cyl((4.9,-70,8),(7.5,-70,8),9,.4),1.5)              # ear at right angles for the holder of the cable, round at the top
 L2=np.array([(-78,-14),(-78,-57)],float);C.add(sheet(L2,soft([(5,0),(35,0),(35,36),(29,43),(11,43),(5,36)],[1,7,5,5,5,5]),t),1.8) # tab with two holes, folded forward off the ear
 C.add(lip(L,[(26,-48+1.4,3),(42,-49+1.4,7),(B-12,-49-84*(B-54)/(B-45)+1.6,7),(B-5,-49-84*(B-47)/(B-45)+1.6,3)],1,t,-1),4)              # outer edge of plate and arm folded back
 C.add(cyl((-14,-51,24.5),(-14,-60.5,30),3.2,1.),2)                                                      # dimple pressed into the bend
 for x in(-34.6,11.2):C.cut(hole(L,x,12.2,4.4),.3)
 C.cut(hole(L,-121.1,S[-1]-14.5,4.2),.3);C.cut(hole(L,-92,B-12,3.6),.3);C.cut(hole(L2,21,14,4.),.3);C.cut(hole(L2,19,32,3.4),.3);C.cut(cyl((0,-70.5,8),(14,-70.5,8),4.4,.1),.3)
 return C
def crash(h=1.):
 t=2.6;L=bends([(-232,372),(-104,372),(-46,354),(7,325),(16.4,310),(16.4,252)],[0,70,80,14,7,0]);S=span(L);n=S[-1];C=Cast((108,-240,240),(232,24,382),h)
 K=[(0,130,176),(34,131,177),(98,136,180),(128,134,184),(170,139,193),(206,143,196),(n-44,148,196),(n-34,156,197),(n,163,197)] # inner and outer edge along the run
 K=[(s,a,b) for s,a,b in K];O=soft([(a,s) for s,a,b in K]+[(b,s) for s,a,b in K[::-1]],[1,20,20,20,20,12,4,4,9]+[9,4,4,12,20,20,20,20,1]);C.add(sheet(L,O,t),0)
 C.add(lip(L,[(0,177-1.3,20),(40,177-1.3,19),(100,180-1.3,14),(128,184-1.3,13),(150,190-1.3,18),(178,194.6-1.3,7),(200,196-1.3,5),(n-46,196-1.3,6)],1,t,-1),9)
 C.add(lip(L,[(0,130+1.3,16),(60,133+1.3,14),(98,136+1.3,8),(118,134.6+1.3,3)],-1,t,-1),7)
 C.cut(prism([(142,-250),(142,-222),(150,-211),(164,-208),(182,-206),(182,-250)],Fr3((0,0,0),X,Y),340,390,.2,3),.4)                         # end cut back where the sensor plug stands
 C.cut(hole(L,157,98,4.6),.3);C.cut(hole(L,157,118,5.6),.3)
 C.cut(hole(L,166,150,14.5,14),.4);C.cut(hole(L,172,193,14.,14),.4);C.cut(hole(L,163,n-52,3),.3);C.cut(hole(L,181,n-16,5.2),.3)
 C.add(cyl((157,-134,371),(157,-134,299),8,.4),1.4);C.cut(cyl((157,-134,380),(157,-134,290),4.7,.2),.4)                                       # spacer tube round the long bolt
 return C
def altplate(h=.9):
 """Ford's own top bracket of the alternator, F8AE-10153-AF (left one of alt_brackets_oem.png, laid flat over its four bolt holes, which are 142.2 and 130.2 mm apart; round hump of the shield off alternator_bracket_drawing.png, the parts catalogue). Engine axes with the belt drive in its place.
 x and s of the outline are read off that flattened photo; s = 0 at the bolts of the alternator."""
 t=2.6;y0=-485.9;L=bends([(y0-30,391.3),(y0+7.9,391.3),(-400,363.1),(-380,363.1),(-369,396),(-337,393),(-319,363)],[0,40,40,7,13,16,0]);S=span(L)
 sy=lambda y:float(np.interp(y,L[:,0],S));q=lambda s:float(np.interp(s,[-30,0,98.3,109,123,162],[0,sy(y0),sy(-392),sy(-381),sy(-365),S[-1]])) # photo -> along the sheet
 O=[(77,-27),(69.5,-27),(68.6,-9),(63,-6),(60,3),(55,25),(50.5,42),(49,50),(44,68),(38,76),(28,81.5),(20,84.5),(13,86.5),(9,86.5),(3.5,84),(-20,85),(-27,87.5),(-33,87.5),(-44,85),(-52,81),(-58,74),(-59.5,64),(-59.5,10),(-60,0),(-62,-6),(-66.5,-10),(-64.5,-25),(-67.5,-28.5),(-71,-28),(-73.4,-10),(-78,-6.5),(-81,-1),(-81.5,6),(-84,8.5),(-90,8),(-96,10),(-99,16),(-96,22),(-90,24.5),(-82,23),(-80.5,27),(-80.5,90),(-82.5,99),(-81,106),(-77,109),(-71.5,112),(-70,118),(-72.5,126),(-80,131),(-90,136),(-97,143),(-100,152),(-101,162),(-97,164),(60,158),(64,156),(66.5,152),(69,141),(69,130),(67,126),(61,121),(59.5,112),(61,109),(67.5,106),(71,100),(71,93),(68.5,87),(65,75),(62.5,60),(62.5,48),(66,33),(71,19),(79,5),(80,-2),(78,-6),(75.6,-9)]
 C=Cast((-106,-518,350),(84,-314,400),h);C.add(sheet(L,soft([(x,q(s)) for x,s in O],2.4,3),t),0)
 at=lambda x,s,u=0:A(x,np.interp(q(s),S,L[:,0]),np.interp(q(s),S,L[:,1])+u)
 C.add(cyl(at(-70.6,17,-.6),at(-70.6,77,-.6),4.9,2.4),1.6);C.add(cyl(at(41,95.5,-.8),at(-49,97.,-.8),4.7,2.2),1.6) # two pressed ribs
 for x,s,r in((71.1,0,5.6),(-71.1,0,5.6),(60,98.3,3.5),(-70.2,98.3,3.5),(-90.5,16,3.2)):C.cut(hole(L,x,q(s),r),.3)
 return C
if __name__=='__main__':
 if 'alt' in sys.argv:save('altbracket',altplate(),(1500,640,240,80),(.3,.9,2.2,4.),small=40.)
 if 'cable' in sys.argv:save('cablebracket',cable(),(660,300,130,50),(.25,.8,1.8,3.),small=40.)
 if 'crash' in sys.argv:save('crashbracket',crash(),(700,340,150,60),(.3,.9,2.2,4.),small=40.)

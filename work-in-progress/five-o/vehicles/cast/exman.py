"""python cast/exman.py [step] --save : exhaust manifolds 4W7Z-9431-AA (driver) and -9430-AA (passenger), each one iron casting, and the pressed heat shield of the driver's one. In place on the engine.
Off exhaust_manifold1, _2, shop_4w7z9430aa_1 to _3, shop_4w7z9431aa_1; how they hang: engineside_left. Ports 100 mm apart (published bore spacing)."""
import sys;sys.path.insert(0,'.')
from castlib import *
S2=2**-.5;CYL=lambda s,j:(-378 if s>0 else -400)+j*100.
def B(s,a,b,c):return A(s*(b+c)*S2,a,(c-b)*S2)
def path(P,n=60):
 "Smooth line through the points (Catmull-Rom)."
 P=np.asarray(P,float);Q=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]];o=[]
 m=max(2,n//(len(P)-1))
 for i in range(1,len(Q)-2):
  for t in np.arange(m)/m:o.append(.5*((2*Q[i])+(Q[i+1]-Q[i-1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(3*Q[i]-Q[i-1]-3*Q[i+1]+Q[i+2])*t**3))
 return np.array(o+[P[-1]])
D=lambda s:unit((s*.12,.34,-.93))
def line(s):
 L=[B(s,CYL(s,0)-6,119,258)]
 for j in range(4):L.append(B(s,CYL(s,j)+14,131+j*1.5,244-j*3.));L.append(B(s,CYL(s,j)+58,130+j*2,251-j*3.)) if j<3 else None
 M=A(s*252,-54,50);return path(L+[M-D(s)*34+A(0,-12,0),M-D(s)*6],72),M
def man(s,h=1.6):
 P,M=line(s);lo=np.minimum(A(s*175,-450,-2),A(s*325,10,170));hi=np.maximum(A(s*175,-450,-2),A(s*325,10,170));C=Cast(lo,hi,h);d=D(s)
 u,v,w=A(0,1,0),A(s*S2,0,S2),A(s*S2,0,-S2)
 k=len(P);R=32.+1.8*np.sin((P[:,1]-CYL(s,0)-14)/100*2*np.pi+np.pi/2);R[:4]=np.linspace(25,R[4],4)
 C.add(pipe(P,R),1.2)
 for j in range(4):
  o=B(s,CYL(s,j),0,268);Q=lambda b:o+w*b;i=int(np.argmin(np.abs(P[:,1]-CYL(s,j)-10)))
  a,b,c=Q(94),Q(112)+v*-3+u*4,P[i];C.add(pipe([a,b,c],[21.5,24,26]),9)                 # branch that bends down into the log
  g=Fr3(Q(0),u,v);sg=1 if np.dot(np.cross(u,v),w)>0 else -1;e=[(15*s*q,-q*30.) for q in(-1,1)]       # bolts: the upper one ahead, the lower one behind on this side
  t=np.linspace(0,2*np.pi,33)[:-1];pts=np.concatenate([np.stack([27*np.cos(t),25.5*np.sin(t)],1)]+[np.stack([x+11*np.cos(t),y+11*np.sin(t)],1) for x,y in e])
  from scipy.spatial import ConvexHull;H=pts[ConvexHull(pts).vertices]
  C.add(prism(H,g,*sorted((sg*88.,sg*97.5)),1.,0),3.5)
  x=-e[0][0] if e[0][1]>0 else -e[1][0];C.add(box(Q(92.8)+u*(np.sign(x)*17)+v*31,(6.5,12,4.7),1.4,u,v),4)                              # square ear beside the upper bolt
  C.cut(box(Q(92.8)+u*(np.sign(x)*4.5)+v*39,(5.5,9,12),2.2,u,v),1.2)                                   # and the notch between ear and bolt
  C.cut(box(Q(68),(48,48,20),.4,u,v),0) if 0 else C.cut(cyl(Q(60),Q(88),52,.2),.2)
  for x,y in e:C.cut(cyl(Q(97.4)+u*x+v*y,Q(125)+u*x+v*y,10.4,1),2)                                    # flat seats of the nuts
 x_=unit(A(1,0,0)-d*d[0]);y_=np.cross(d,x_);g=Fr3(M,x_,y_)                                            # outlet: thick two-bolt block, square outside, pointed inside
 out=[(-58,-7),(-40,-24),(-22,-36),(20,-36),(44,-22),(63,-17),(63,17),(44,22),(20,36),(-22,36),(-40,24),(-58,7)];out=[(q[0]*s,q[1]) for q in out]
 C.add(prism(out,g,-14,9,2.4,7),6)
 C.add(cyl(M+d*6,M+d*23,37,2.4,31),3)                                                                # cone the pipe's flare sits on
 C.cut(cyl(M-d*26,M+d*40,27,2),1.5)
 for q in(-49,51):b=M+x_*q*s;C.cut(cyl(b-d*4,b+d*20,5.2,.4),.8)
 C.add(cap(P[0]+w*18+u*-8,P[-20]+w*24+v*2,2.2,2.2),0) if 0 else None                                 # parting line: kept for the paint
 return C
def shield(h=1.3):
 "Pressed aluminium cover over the outer half of the log, wavy where it is folded round the branches."
 s=1;P,M=line(s);v,w=A(S2,0,S2),A(S2,0,-S2);k=int(np.argmin(np.abs(P[:,1]+112)));C=Cast((205,-430,20),(330,-95,150),h);R=34.6
 W=2.2*np.sin(P[1:k+1,1]/100*2*np.pi*1.5);C.add(pipe(P[1:k+1]+w*1.5,R+W),2)
 for j in range(3):C.add(cap(P[1]*0+B(s,CYL(s,j)+52,150,262),B(s,CYL(s,j)+50,166,236),5),7)           # pressed beads across
 C.cut(pipe(P[1:k+1]+w*1.5,R-1.7+W,R+W),0)
 m=(P[1]+P[k])/2;y=A(0,1,0);C.cut(box(m-w*34+v*2,(300,60,30),1,y,v),0);n=unit(v*-1-w*.35);C.cut(box(m+n*46,(300,60,26),1,y,np.cross(y,n)),0)
 for q,d in((P[1],-1),(P[k-1],1)):C.cut(box(q+y*d*42,(70,30,70),1),0)
 return C
if __name__=='__main__':
 h=float(sys.argv[1]) if len(sys.argv)>1 and sys.argv[1][0]!='-' else 1.6;o=[a for a in sys.argv if a in('l','r','sh')] or ['l','r','sh']
 if 'l' in o:save('exmanl',man(1,h),(2110,690,215,95),(.35,1.,2.6,5.),small=70.)
 if 'r' in o:save('exmanr',man(-1,h),(2110,690,215,95),(.35,1.,2.6,5.),small=70.)
 if 'sh' in o:save('exshield',shield(),(700,260,90,40),(.3,1.,2.5,5.),small=70.)

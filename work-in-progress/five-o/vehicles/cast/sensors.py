"""python cast/sensors.py crank|cam|coil1|coil0|oil : the one-piece plastic mouldings on top of the engine, each in the frame of its own fitting (x towards the ear, z out of the engine).
crank after shop_1w7z6c315ab_1-3, cam after shop_1w7z6b288ab_1-4, coils after shop_3w7z12029aa_1-4, oil switch body after shop_6u5z9278d_2/3."""
import sys;sys.path.insert(0,'.')
from castlib import *
from math import cos,sin,pi,radians
g=Fr3((0,0,0));Z=lambda a,b,r,e=.6,r2=None:cyl((0,0,a),(0,0,b),r,e,r2)
def drop(r,p,r2,n=24):
 p=A(p[0],p[1]);d=np.linalg.norm(p);a=np.arctan2(p[1],p[0]);w=np.arccos((r-r2)/d);u=np.linspace(a+w,a+2*pi-w,n);v=np.linspace(a-w,a+w,10);return np.concatenate([np.stack([r*np.cos(u),r*np.sin(u)],1),p+np.stack([r2*np.cos(v),r2*np.sin(v)],1)])
R=lambda w,h:[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
def plug(C,o,d,y,w,h,l,deep,base):
 "Plug housing along d from o: rounded square with an open mouth, on the side y two rails with the latch wedge between them."
 d=unit(d);u=np.cross(y,d);k=Fr3(o,u,y);C.add(prism(R(w,h),k,-base,l,.7,2.8),2.6);C.cut(prism(R(w-3.4,h-3.4),k,l-deep,l+9,.4,1.8),.6)
 for s in(-1,1):C.add(prism([(s*w*.36-1.1,h/2-1),(s*w*.36+1.1,h/2-1),(s*w*.36+1.1,h/2+2.3),(s*w*.36-1.1,h/2+2.3)],k,l*.12,l-.4,.5,.3),.8)
 C.add(prism(R(3.4,2.6)+A(0,h/2+.5),k,l*.42,l*.62,.5,.2),.6)
def crank(h=.42):
 K=.93;C=Cast((-46,-13,-42),(31,13,38),h)
 for a,b,r in((-42,-14.6,5.4),(-15.4,-7.2,6.5),(-8,-3.6,5.1),(-4.4,2,6.7)):C.add(Z(a*K,b*K,r*K,.5),.7)
 C.add(prism(drop(8.6*K,(20*K,0),9.8*K),g,0,6.5*K,.8),1.6)
 d=unit(A(-cos(.63),0,sin(.63)));p=A(0,0,9.4*K);q=p-A(21*K,0,0);C.add(pipe([p+A(1.5,0,0),p-A(8,0,0),q],6.3*K),3.4);C.add(pipe([q,q+d*9*K],6.2*K),1.6);C.add(cap(A(0,0,2),p,7.2*K,6.5*K),2.4)
 plug(C,q+d*6,d,np.cross(d,(0,1,0))*1.,13.6*K,15*K,20*K,9.*K,2);C.cut(cyl((19*K,0,-3),(19*K,0,20),4.4*K,.2),.5);return C
def cam(h=.36):
 K=.8;r=8.3;C=Cast((-13,-12,-22),(26,12,30),h)
 for a,b,q in((-25,-3.4,r),(-4.2,-1.6,r-1.7),(-2.4,1.5,r-.2)):C.add(Z(a*K,b*K,q*K,.6),.6)
 C.add(prism(drop((r+2)*K,(18.6*K,0),9.9*K),g,0,6.5*K,.8),1.4);C.add(Z(3*K,14.4*K,8.9*K,1.4,8.2*K),2.8);plug(C,A(0,0,13*K),A(0,0,1.),A(-1.,0,0),15*K,16*K,19.6*K,9.*K,6*K)
 C.cut(cyl((19*K,0,-3),(19*K,0,20),4.4*K,.2),.5);return C
def coil(k,h=.8):
 "Can cast full of resin, drawn out to a nose where the plug leaves it; the shoulder runs down round into the neck, the ear hangs on the shoulder by a sloping web. k = angle of the plug."
 C=Cast((-23,-74,-32),(43,23,58),h);L=drop(20.5,(1.5,-24.),5.);C.add(prism(L,g,-14.5,22,1.4),0);C.cut(prism(L*.915,g,20.4,30,.3),.5) # the rim stands over the resin
 C.add(prism(L*.8,g,-19,-8,3.),5);C.add(cap((0,0,-12),(0,0,-24.5),16.8,14.6),5);C.add(Z(-31,-20,14.9,1.4),2)                             # shoulder down to the neck
 C.add(prism(drop(13,(33.,11.),7.8),g,-14,-5,1.2),3.4);w=unit(A(33.,11,0));C.add(prism([(12,-14),(27,-14),(25,-6),(16.6,9),(12,9)],Fr3((0,0,0),w,(0,0,1)),-1.9,1.9,.7,1.),2.4) # ear and its web
 C.add(cyl((33,11,-14.6),(33,11,-4.4),5.9,.5),1.2);C.cut(cyl((33,11,-30),(33,11,9),3.2,.2),.4)
 d=A(0,-cos(k),sin(k));o=A(0,-13,10.);x=A(1.,0,0);y=np.cross(d,x);b=Fr3(o,x,y);C.add(prism(R(19,15),b,0,43,.8,3.2),2.8);C.add(prism(R(13,4)+A(0,5),b,2,20,1.,1.),2)          # plug housing with the block of its latch
 return C
def oil(h=.32):
 "White body of the switch: round root on the collar, square housing with an open mouth, a raised key rail with two grooves on one side and a thin lip along both flanks."
 C=Cast((-11,-12,-1),(11,11,33),h);C.add(Z(-.5,6,6.5,.7),0);C.add(prism(R(14.6,13.2),g,3.4,30.6,.8,2.8),1.6);C.cut(prism(R(11.4,10),g,17,40,.3,1.8),.5)
 C.add(prism(R(9.6,4)+A(0,-6.8),g,8.6,30.6,.7,.6),.6)
 for s in(-1,1):C.cut(prism(R(1.4,3)+A(s*1.9,-9.2),g,13,40,.2),.3);C.add(prism(R(2.2,1.5)+A(s*7.6,1.6),g,6,27.4,.4),.6)
 C.cut(prism(R(4,3.2)+A(0,7.6),g,16,21.5,.2),.3);return C # window for the latch
if __name__=='__main__':
 n=sys.argv[1];t=dict(crank=('cranksensor',crank,(370,146,60,30)),cam=('camsensor',cam,(380,150,64,34)),coil1=('coilbody1',lambda:coil(radians(27)),(336,120,46,22)),coil0=('coilbody0',lambda:coil(radians(54)),(336,120,46,22)),oil=('oilsensorbody',oil,(240,110,40,20)))[n]
 save(t[0],t[1](),t[2],(.15,.4,1.,2.4) if n[:4]!='coil' else (.3,.7,1.6,3.),small=8.)

from math import *
def L(P):
 n=len(P);T=[];tot=0
 for i in range(n):
  (x0,y0,r0,s0),(x1,y1,r1,s1)=P[i],P[(i+1)%n];D=hypot(x1-x0,y1-y0);k=(s0*r0-s1*r1)/D;T.append((atan2(y1-y0,x1-x0)+asin(k),sqrt(D*D-(s0*r0-s1*r1)**2)))
 A=[]
 for i in range(n):t=((T[i][0]-T[i-1][0])*P[i][3])%(2*pi);tot+=T[i][1]+t*P[i][2];A.append(round(degrees(t)))
 return tot,A
for ang in(105,115,125,144):
 t=(-114+90*cos(radians(ang)),62+90*sin(radians(ang)))
 for y in(320,332,345,360):
  P=[(0,0,83.5,1),(188,43,71.5,1),(0,y,30.5,1),(-174,246,38,1),(-227,14,50,1),(*t,38,-1),(12,179,70,-1)];l,a=L(P);print(ang,y,[round(v) for v in t],round(l),a)
print('compressor')
t=(-114+90*cos(radians(115)),62+90*sin(radians(115)))
for x in(-227,-235,-245):
 for y in(0,-10,-16,-22):
  l,a=L([(0,0,83.5,1),(188,43,71.5,1),(0,332,30.5,1),(-174,246,38,1),(x,y,50,1),(*t,38,-1),(12,179,70,-1)]);print(x,y,round(l))

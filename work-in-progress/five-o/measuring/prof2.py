import sys,time;sys.path[:0]=['.','cast'];import castlib as c,topend,numpy as np
C=topend.idle();h,b,C0=c.even(C);C.off=getattr(C,'off',C.lo-c.A(*[x[0] for x in C.ax]));C0.off=C.off
for p in(0,1,2,3):
 K=C0.sided(0,C.h,p);V,F=K.crisp();m=c.lower(K,V,F,6000);print('plain',p,len(F),'skew raw',round(c.skew(K,V,F),4),'at 6000',round(c.skew(K,*m),4),'err',round(c.error(K,*m,.997),3))
 for k in(1500,1000,700,500,430,350):q=c.lower(K,*m,k);print('  ',len(q[1]),'skew',round(c.skew(K,*q),4),'err',round(c.error(K,*q,.997),2))

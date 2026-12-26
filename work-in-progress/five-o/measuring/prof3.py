import sys,time;sys.path[:0]=['.','cast'];import castlib as c,sensors,numpy as np
C=getattr(sensors,sys.argv[1])();h,b,C0=c.even(C);C.off=getattr(C,'off',C.lo-c.A(*[x[0] for x in C.ax]));C0.off=C.off;print([len(q) for q in h],len(b))
for l,p in((0,0),(0,3),(0,4),(1,3),(1,5)):
 K=C0.sided(l,C.h,p);V,F=K.crisp();m=c.lower(K,V,F,6000);print('level',l,'plain',p,len(F),'folds',c.folds(m[1]),'skew at 6000',round(c.skew(K,*m),4),'err',round(c.error(K,*m,.997),3))
 for k in(1000,700,450,350,250,150):q=c.lower(K,*m,k);print('  ',len(q[1]),'skew',round(c.skew(K,*q),3),'err',round(c.error(K,*q,.997),2),round(c.error(K,*q,.98),2))

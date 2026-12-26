import sys,time;sys.path[:0]=['.','cast'];import castlib as c,numpy as np,startercase as m
C=m.case(.9);h,b,C0=c.even(C);C.off=C0.off=C.lo-c.A(*[x[0] for x in C.ax]);C.size=C0.size=200.
def T(n,f):t=time.time();x=f();print(n,round(time.time()-t,2),flush=True);return x
K=T('sided',lambda:C0.sided(0,C.h,1));V,F=T('crisp',K.crisp);print(len(F));m=T('lower',lambda:c.lower(K,V,F,20000));T('err',lambda:c.error(K,*m,.997));T('skew',lambda:c.skew(K,*m));q=T('lower2',lambda:c.lower(K,*m,2500));T('skew2',lambda:c.skew(K,*q));T('err2',lambda:c.error(K,*q));T('folds',lambda:c.folds(q[1]))

import sys,time;sys.path[:0]=['.','cast'];import castlib as c,numpy as np,importlib
sys.argv,av=sys.argv[:1],sys.argv;M=importlib.import_module(av[1]);C=eval('M.'+av[2]);h,b,C0=c.even(C);C.off=C0.off=C.lo-c.A(*[x[0] for x in C.ax]);C.size=C0.size=float(np.max(C.h*(C.n-1)));print([len(q) for q in h],'holes add',sum(3.4*c.bored(max(q[2:4]),0) for q in sum(h,[])))
sys.path.insert(0,'@TOOL@/checks');import round_check as r
for p in map(int,av[3].split(',')):
 K=C0.sided(0,C.h,p);V,F=K.crisp();m=c.lower(K,V,F,60000)
 for k in map(int,av[4].split(',')):q=c.lower(K,*m,k);b,_=r.study(*q,1.);print('plain',p,len(q[1]),'skew',round(c.skew(K,*q),3),'err',round(c.error(K,*q,.997),2),'folds',c.folds(q[1]),'mangled',len(b),'ragged',len(r.ragged(*q,1.)[0]),flush=True)

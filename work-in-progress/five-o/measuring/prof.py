import sys,time;sys.path[:0]=['.','cast'];import castlib as c,topend
t=time.time();C=topend.throttle();print('shape',time.time()-t,C.n,len(C.ops));t=time.time();h,b,C0=c.even(C);print('even',time.time()-t,[len(q) for q in h],len(b))
for l,p in((0,3),(0,5),(1,3)):
 t=time.time();K=C0.sided(l,C.h,p);print(l,p,'sided',time.time()-t);t=time.time();V,F=K.crisp();print('crisp',time.time()-t,len(F),'folds',c.folds(F));t=time.time();m=c.lower(K,V,F,min(len(F)-1,90000));print('lower',time.time()-t,'folds',c.folds(m[1]));t=time.time();e=c.error(K,*m,.997);print('error',time.time()-t,e)
 for k in(8000,4000,2000,1400):t=time.time();q=c.lower(K,*m,k);print(k,len(q[1]),'err',round(c.error(K,*q,.997),2),round(c.error(K,*q,.99),2),'folds',c.folds(q[1]),round(time.time()-t,2))

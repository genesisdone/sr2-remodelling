import sys,time,importlib.util as u;sys.path[:0]=['.','cast'];import castlib as c,numpy as np
s=u.spec_from_file_location('old','@SHEETS@/bak/castlib_presp.py');o=u.module_from_spec(s);s.loader.exec_module(o)
import v8block;f=[n for n in dir(v8block) if callable(getattr(v8block,n))];C=v8block.body(6.) if hasattr(v8block,'body') else v8block.block(2.5)
h,b,C0=c.even(C);C0.off=C.lo-c.A(*[x[0] for x in C.ax]);C0.size=600.;K=C0.sided(0,2.5,2);print(len(K.ops),K.n)
rng=np.random.default_rng(1);X=K.lo+rng.random((30000,3))*K.h*(K.n-1)
o.LEVEL,o.PLAINER=c.LEVEL,c.PLAINER
t=time.time();a=c.Cast.true(K,X);t1=time.time();b=o.Cast.true(K,X);t2=time.time();print('new',round(t1-t,2),'old',round(t2-t1,2),'same',np.abs(a-b).max())
g=np.argwhere(np.abs(K.D)<1.5);P=K.lo+g*K.h;P=P[:200000:2]
for nm,X in(('surface',P),('surface 8000',P[rng.integers(len(P),size=8000)]),('surface 2000',P[rng.integers(len(P),size=2000)])):
 t=time.time();a=c.Cast.true(K,X);t1=time.time();b=o.Cast.true(K,X);t2=time.time();print(nm,'new',round(t1-t,2),'old',round(t2-t1,2),'same',np.abs(a-b).max())

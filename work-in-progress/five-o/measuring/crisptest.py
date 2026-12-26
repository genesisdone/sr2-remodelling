import sys,time,numpy as np;sys.path.insert(0,'.');import castlib as c
from castlib import *
C=Cast((-30,-30,-10),(40,30,45),1.)
C.add(box((0,0,0),(20,14,6),1.5),0);C.add(cyl((0,0,0),(0,0,25),9,1.),4);C.add(pipe([(12,0,0)]+[(12+16-16*np.cos(t),0,10+16*np.sin(t)) for t in np.linspace(0,np.pi/2,12)],5.),3);C.cut(cyl((0,0,8),(0,0,40),5,.3),.5)
for l in range(4):
 t=time.time();B=C.sided(l);V,F=B.crisp();V2,F2=lower(B,V,F,(330,200,90,60)[l]);print(l,len(F),folds(F),'->',len(F2),folds(F2),'err',error(B,V2,F2),round(time.time()-t,1),'s')
 np.savez(f'@TEMP@/chk/crisp_{l}.npz',T=V2[F2],N=np.array(['t']*len(F2)))

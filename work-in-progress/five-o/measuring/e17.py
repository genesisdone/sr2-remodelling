import sys,re
sys.path.insert(0,"@TEMP@")
from edx import ed
import numpy as np
d=np.load('@TEMP@/chk/V8Drive_0.npz');T,N=d['T']*1000,d['N'];q=T[N=='pumpflange'].reshape(-1,3);c=(q.min(0)+q.max(0))/2;print(c)
f='partfin/V8Drive.py';s=open(f,encoding='utf8',newline='').read();x,z=round(float(c[0]),1),round(float(c[2]),1)
s=s.replace('np.hypot(p.x-4,p.z-168)',f'np.hypot(p.x-{x},p.z-{z})').replace('np.arctan2(p.z-168,p.x-4)',f'np.arctan2(p.z-{z},p.x-{x})').replace('die(p,w,(168,168,167),.37,1.,1.2,oil=.5','die(p,w,(172,172,171),.34,1.,1.2,oil=.4');open(f,'w',encoding='utf8',newline='').write(s)
ed('partfin.py',[("def rings(R,mm,seed):","def rings(R,mm,seed,wide=.08):"),("t=a/a.std()+.22*b/b.std()","t=a/a.std()+wide*b/b.std()")])
s=open('partfin/V8Engine.py',encoding='utf8',newline='').read()
s=s.replace(" t=onplane(p,words([('ULTOR',22,5,6.5)"," t=0*z if not p.key.endswith('/w') else onplane(p,words([('ULTOR',22,5,6.5)");open('partfin/V8Engine.py','w',encoding='utf8',newline='').write(s)

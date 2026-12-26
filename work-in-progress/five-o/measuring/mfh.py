import io,contextlib,numpy as np
with contextlib.redirect_stdout(io.StringIO()):exec(open('mfsolve.py').read())
def px(X,v):k='ABC'.index(v);return proj(best.x[nq+9*k:nq+9*k+9],np.array([X],float)+[0,0,zt],v)[0]
if __name__=='__main__':
 for nm,X in dict(towerR3=(188.4,152.7,0),wellL3=(-175.5-19,117,-13),wellR3=(195,117,-13),front=(0,-200,0)).items():
  for v in 'ABC':print(nm,v,px(X,v).round(1),'px per 10 mm: up',((px(np.add(X,(0,0,10)),v)-px(X,v))).round(1),'x',((px(np.add(X,(10,0,0)),v)-px(X,v))).round(1),'y',((px(np.add(X,(0,10,0)),v)-px(X,v))).round(1))

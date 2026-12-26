import numpy as np
P=np.array([(590,690),(625,310),(200,155),(1000,600)],float);Q=np.array([(0,0),(4,168),(-156,226),(212,18)],float)
A=np.c_[P,np.ones(4)];M,r,_,_=np.linalg.lstsq(A,Q,rcond=None);print(np.round(A@M-Q));print(np.array([(330,555,1),(170,435,1)])@M)
P=np.array([(754,487),(796,318),(594,221),(958,464),(790,138),(535,482)],float);Q=np.array([(0,0),(4,168),(-156,226),(212,18),(0,332),(-206,14)],float)
A=np.c_[P,np.ones(6)];M,r,_,_=np.linalg.lstsq(A,Q,rcond=None);print(np.round(A@M-Q));print(np.array([(607,319,1)])@M)
